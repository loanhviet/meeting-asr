"""Score pipeline output on synthetic Kokoro meetings: DER, WER, cpWER, speaker count.

Usage: uv run --no-sync python scripts/synth/score_meeting.py DATA_ROOT RESULTS_ROOT OUT.json
DATA_ROOT has <meeting>/<stem>.{rttm,ref.json}; RESULTS_ROOT has <stem>/{transcript.json,diarization.rttm}.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from meeting_asr.evaluation.metrics import cp_word_error_rate, score_diarization, word_error_rate
from meeting_asr.io import read_rttm


def score(ref_path: Path, run_dir: Path) -> dict:
    ref = json.loads(ref_path.read_text())
    ref_segments = read_rttm(ref_path.with_name(ref["id"] + ".rttm"))
    hyp_segments = read_rttm(run_dir / "diarization.rttm")
    hyp = json.loads((run_dir / "transcript.json").read_text())["utterances"]
    ref_by_speaker, hyp_by_speaker = defaultdict(list), defaultdict(list)
    for turn in ref["turns"]:
        ref_by_speaker[turn["speaker"]].append(turn["text"])
    for utt in sorted(hyp, key=lambda u: u["start"]):
        hyp_by_speaker[utt["speaker"]].append(utt["text"])
    ref_text = " ".join(t["text"] for t in ref["turns"])
    hyp_text = " ".join(u["text"] for u in sorted(hyp, key=lambda u: u["start"]))
    der = score_diarization(ref_segments, hyp_segments)
    return {
        "id": ref["id"],
        "snr_db": ref["snr_db"],
        "overlap_ratio": round(ref["overlap_ratio"], 3),
        "speakers_ref": len(ref_by_speaker),
        "speakers_hyp": len(hyp_by_speaker),
        "wer": round(word_error_rate(ref_text, hyp_text), 4),
        "cpwer": round(
            cp_word_error_rate(
                {k: " ".join(v) for k, v in ref_by_speaker.items()},
                {k: " ".join(v) for k, v in hyp_by_speaker.items()},
            ),
            4,
        ),
        "der_strict": round(der["strict"].der, 4),
        "der_relaxed": round(der["relaxed"].der, 4),
        "confusion_strict": round(der["strict"].confusion, 4),
        "miss_strict": round(der["strict"].miss, 4),
        "false_alarm_strict": round(der["strict"].false_alarm, 4),
    }


if __name__ == "__main__":
    data, results, out = map(Path, sys.argv[1:4])
    rows = []
    for ref_path in sorted(data.glob("*/*.ref.json")):
        run_dir = results / ref_path.name.removesuffix(".ref.json")
        if (run_dir / "transcript.json").exists():
            rows.append(score(ref_path, run_dir))
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    for r in rows:
        print(
            f"{r['id']:34s} spk {r['speakers_hyp']}/{r['speakers_ref']}  WER {r['wer']:.1%}  "
            f"cpWER {r['cpwer']:.1%}  DER strict {r['der_strict']:.1%} relaxed {r['der_relaxed']:.1%}"
        )
