"""Build an RQ3 (evaluate-confidence) manifest for synthetic Kokoro meetings.

Usage: uv run --no-sync python scripts/synth/rq3_manifest.py DATA_ROOT RESULTS_ROOT OUT_DIR
Writes OUT_DIR/references/<stem>.json (reference transcripts) and OUT_DIR/manifest.json.
Then: uv run --no-sync meeting-asr evaluate-confidence OUT_DIR/manifest.json --out OUT_DIR/rq3
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from meeting_asr.io import write_transcript_json
from meeting_asr.models import ASRSignals, TranscriptDocument, Utterance


def main(data: Path, results: Path, out: Path):
    (out / "references").mkdir(parents=True, exist_ok=True)
    sessions = []
    for ref_path in sorted(data.glob("*/*.ref.json")):
        stem = ref_path.name.removesuffix(".ref.json")
        minutes = results / stem / "minutes.json"
        if not minutes.exists():
            continue
        ref = json.loads(ref_path.read_text())
        duration = json.loads(minutes.read_text())["duration"]
        utterances = [
            Utterance(t["start"], t["end"], t["speaker"], t["text"], ASRSignals())
            for t in ref["turns"]
        ]
        reference = out / "references" / f"{stem}.json"
        write_transcript_json(reference, TranscriptDocument(stem, duration, 16000, "", utterances))
        meeting, condition = stem.split(".", 1)
        sessions.append(
            {
                "conversation_id": meeting,
                "condition": condition,
                "backend": "diarizen-dicow",
                "split": "test",
                "minutes": str(minutes.resolve()),
                "reference_json": str(reference.resolve()),
            }
        )
    (out / "manifest.json").write_text(json.dumps({"sessions": sessions}, indent=1))
    print(f"{len(sessions)} sessions -> {out / 'manifest.json'}")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:4]))
