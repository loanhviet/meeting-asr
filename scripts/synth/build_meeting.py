"""Build synthetic Vietnamese meetings from a script with local Kokoro voices.

Ground truth is exact by construction: text and speaker come from the script, turn timing from
the assembly. RTTM intervals are *turn level* (the trimmed span of each rendered turn, including
short pauses inside it), not word level. Synthetic TTS, never a substitute for real meetings.

Usage:
    uv run --no-sync python scripts/synth/build_meeting.py scripts/synth/meetings/X.json OUT_DIR
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from meeting_asr.data_gen.simulate import mix_at_snr, write_mono_wav
from meeting_asr.evaluation.overlap import measure_overlap_ratio
from meeting_asr.io import write_rttm
from meeting_asr.models import Segment

SR = 16000
SEED = 20261109
TARGET_RMS = 0.08
HERE = Path(__file__).resolve().parent
# (name, apply overlap to turns marked "ov", SNR dB or None)
VARIANTS = [("clean", False, None), ("overlap", True, None), ("snr5", False, 5.0), ("overlap_snr5", True, 5.0)]


def render_turns(meeting: dict, out: Path) -> list[Path]:
    turns = [
        {"id": f"t{i:03d}", "voice": meeting["speakers"][t["s"]], "text": t["t"]}
        for i, t in enumerate(meeting["turns"])
    ]
    folder = out / "turns"
    todo = [t for t in turns if not (folder / f"{t['id']}.wav").exists()]
    if todo:
        out.mkdir(parents=True, exist_ok=True)
        request = out / "turns_request.json"
        request.write_text(json.dumps(todo, ensure_ascii=False))
        env = {**os.environ, "KOKORO_TURNS": str(request), "KOKORO_OUT": str(folder)}
        subprocess.run(
            ["npx", "vitest", "run", "kokoro_tts.test.ts"], cwd=HERE, env=env, check=True
        )
    return [folder / f"{t['id']}.wav" for t in turns]


def load_turn(path: Path) -> np.ndarray:
    with wave.open(str(path)) as handle:
        raw = np.frombuffer(handle.readframes(handle.getnframes()), dtype="<i2")
        rate = handle.getframerate()
    audio = resample_poly(raw.astype(np.float32) / 32768.0, SR, rate).astype(np.float32)
    active = np.flatnonzero(np.abs(audio) > 0.01 * np.abs(audio).max())
    audio = audio[active[0] : active[-1] + 1]  # trim edge silence so RTTM spans are tight
    return audio * (TARGET_RMS / np.sqrt(np.mean(np.square(audio))))


def assemble(meeting, clips, overlap: bool, snr_db, seed):
    rng = np.random.default_rng(seed)
    starts, segments = [], []
    cursor = 0.0
    for turn, clip in zip(meeting["turns"], clips, strict=True):
        duration = len(clip) / SR
        if overlap and turn.get("ov") and segments:
            # Back-channel / interjection lands on the tail of the previous turn.
            start = max(segments[-1].start + 0.5, segments[-1].end - rng.uniform(0.4, 1.0))
        else:
            start = cursor + rng.uniform(0.25, 0.7)
        starts.append(start)
        segments.append(Segment(start, start + duration, turn["s"]))
        cursor = max(cursor, start + duration)
    total = int((cursor + 0.5) * SR)
    mix = np.zeros(total, dtype=np.float32)
    active = np.zeros(total, dtype=bool)
    for start, clip in zip(starts, clips, strict=True):
        i = int(start * SR)
        mix[i : i + len(clip)] += clip
        active[i : i + len(clip)] = True
    if snr_db is not None:
        noise = rng.standard_normal(total).astype(np.float32)
        mix = mix_at_snr(mix, noise, snr_db, active)
    peak = float(np.abs(mix).max())
    if peak > 0.95:
        mix *= 0.95 / peak
    return mix, segments


def main(script: str, out_dir: str) -> None:
    meeting = json.loads(Path(script).read_text())
    out = Path(out_dir).resolve()
    clips = [load_turn(p) for p in render_turns(meeting, out)]
    for index, (name, overlap, snr) in enumerate(VARIANTS):
        stem = f"{meeting['id']}.{name}"
        mix, segments = assemble(meeting, clips, overlap, snr, SEED + index)
        write_mono_wav(out / f"{stem}.wav", mix, SR)
        write_rttm(out / f"{stem}.rttm", stem, segments)
        reference = {
            "id": stem,
            "source": "synthetic: Kokoro-vi TTS, text and speakers from script",
            "speakers": meeting["speakers"],
            "snr_db": snr,
            "overlap_ratio": measure_overlap_ratio(segments),
            "turns": [
                {"speaker": s.speaker, "start": round(s.start, 3), "end": round(s.end, 3), "text": t["t"]}
                for s, t in zip(segments, meeting["turns"], strict=True)
            ],
        }
        (out / f"{stem}.ref.json").write_text(json.dumps(reference, ensure_ascii=False, indent=1))
        print(f"{stem}: {len(mix) / SR:.0f}s overlap {reference['overlap_ratio']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
