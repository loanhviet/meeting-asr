// Renders per-turn WAVs with the local Vietnamese Kokoro model (open-dubber frontend).
// Usage: KOKORO_TURNS=turns.json KOKORO_OUT=outdir npx vitest run kokoro_tts.test.ts
// turns.json: [{"id": "t001", "voice": "diem_trinh", "text": "..."}]
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import * as ort from 'onnxruntime-web';
import { it } from 'vitest';
import { phonemizeChunks, SeaDictionary } from '/home/viet/projects/open-dubber/apps/browser/src/providers/tts/kokoro/frontend';
import { voiceTensor } from '/home/viet/projects/open-dubber/apps/browser/src/providers/tts/kokoro/model';
import { encodeWav, trimEdgePadding } from '/home/viet/projects/open-dubber/apps/browser/src/audio/pcm';

const D = '/home/viet/research/kokoro-voices-2026-11-07/assets';
const MODEL = '/home/viet/projects/open-dubber/models/kokoro/kokoro_vi.fp16.onnx';

it('renders turns', { timeout: 3_600_000 }, async () => {
  const turns = JSON.parse(readFileSync(process.env.KOKORO_TURNS!, 'utf8')) as { id: string; voice: string; text: string }[];
  const out = process.env.KOKORO_OUT!;
  mkdirSync(out, { recursive: true });
  ort.env.wasm.numThreads = 4;
  const vocab = JSON.parse(readFileSync(D + '/config.json', 'utf8')).vocab;
  const dictionary = new SeaDictionary(new Uint8Array(readFileSync(D + '/sea-g2p.bin')));
  const session = await ort.InferenceSession.create(readFileSync(MODEL), { executionProviders: ['wasm'] });
  const styles = new Map<string, Float32Array>();
  const gap = new Float32Array(24000 * 0.12);
  for (const turn of turns) {
    if (!styles.has(turn.voice)) {
      const pt = readFileSync(D + '/voicepacks/' + turn.voice + '.pt');
      styles.set(turn.voice, voiceTensor(pt.buffer.slice(pt.byteOffset, pt.byteOffset + pt.byteLength), turn.voice as never));
    }
    const style = styles.get(turn.voice)!;
    const parts: Float32Array[] = [];
    for (const chunk of phonemizeChunks(turn.text, dictionary, vocab).chunks) {
      const index = Math.min(chunk.tokens.length - 2, 510) - 1;
      const res = await session.run({
        input_ids: new ort.Tensor('int64', BigInt64Array.from(chunk.tokens, BigInt), [1, chunk.tokens.length]),
        ref_s: new ort.Tensor('float32', style.slice(index * 256, (index + 1) * 256), [1, 256]),
        speed: new ort.Tensor('float32', new Float32Array([1]), []),
      });
      parts.push(trimEdgePadding(new Float32Array(res['waveform']!.data as Float32Array), 24000), gap);
    }
    const samples = new Float32Array(parts.reduce((n, p) => n + p.length, 0));
    let at = 0;
    for (const p of parts) { samples.set(p, at); at += p.length; }
    writeFileSync(`${out}/${turn.id}.wav`, Buffer.from(encodeWav({ samples, sampleRate: 24000 })));
    console.log(turn.id, turn.voice, (samples.length / 24000).toFixed(1) + 's');
  }
});
