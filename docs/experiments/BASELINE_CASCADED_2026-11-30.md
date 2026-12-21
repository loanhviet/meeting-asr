# Hệ cắt đoạn ECAPA/Pyannote + PhoWhisper trên cùng ma trận với DiCoW — 30/11/2026

Chạy lại hai hệ đối chứng bằng code hiện tại (commit `cde955c`) trên đúng dữ liệu của
[RQ_DICOW_2026-11-23.md](RQ_DICOW_2026-11-23.md), để so hai hướng tiếp cận trong Chương 4.
GPU RTX 3050 Laptop 4 GB, LLM tắt, giải mã tham lam. Môi trường riêng `.cache/baseline-venv`
(`uv sync --locked --extra dev --extra api --extra inference`), không dùng chung với DiCoW.

- ECAPA: `configs/improved-ecapa.yaml` (Silero VAD, cửa sổ 1,5 s / bước 0,75 s, AHC average-cosine
  τ = 0,7, ≤ 6 người, overlap detector pyannote/segmentation-3.0, nối đoạn cùng người ≤ 0,3 s chọn trên dev).
- Pyannote: `configs/baseline-phowhisper.yaml` (pyannote/speaker-diarization-3.1).
- Số pilot của ECAPA và Pyannote trùng khớp lần chạy 02/10/2026 (`results/improvement-2026-10-02/recommended`).

## RQ1/RQ2 — trung bình theo tập

| Hệ | Tập | DER nới | DER chặt | Gán nhầm | WER | cpWER | cpWER oracle | Δ | Đếm đúng người |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DiCoW | pilot | 0,300 | 0,371 | 0,075 | 0,221 | 0,399 | 0,235 | +0,164 | 13/18 |
| ECAPA | pilot | 0,244 | 0,330 | 0,053 | 0,177 | 0,270 | 0,211 | +0,058 | 7/18 |
| Pyannote | pilot | 0,322 | 0,393 | 0,132 | 0,163 | 0,443 | 0,211 | +0,232 | 11/18 |
| DiCoW | dev | 0,241 | 0,290 | 0,127 | 0,253 | 0,488 | 0,243 | +0,244 | 29/30 |
| ECAPA | dev | 0,399 | 0,453 | 0,286 | 0,258 | 0,845 | 0,235 | +0,609 | 7/30 |
| Pyannote | dev | 0,465 | 0,501 | 0,362 | 0,247 | 0,928 | 0,235 | +0,693 | 5/30 |

ECAPA trên dev gộp 2 người thành 1 ở 13/30 phiên: ngưỡng phân cụm cố định không tổng quát.

Bootstrap ghép cặp theo hội thoại, pilot + dev gộp (6 hội thoại, 2000 lần, seed 42), hiệu baseline − DiCoW:

| Thước đo | ECAPA − DiCoW | Pyannote − DiCoW |
|---|---|---|
| cpWER | +0,175 [−0,034; +0,361] | +0,292 [+0,133; +0,452] |
| cpWER oracle | −0,014 [−0,028; −0,003] | −0,014 [−0,028; −0,003] |
| WER | −0,014 [−0,040; +0,008] | −0,025 [−0,053; −0,002] |

cpWER oracle gộp theo mức chồng tiếng (PhoWhisper / DiCoW): 0% 0,105 / 0,195; 15% 0,231 / 0,242; 30% 0,367 / 0,292.

## Họp tổng hợp Kokoro (12 phiên)

| Hệ | Đếm đúng người | WER | cpWER | DER chặt |
|---|---:|---:|---:|---:|
| DiCoW | 4/12 | 0,139 | 0,551 | 0,258 |
| ECAPA | 3/12 | 0,118 | 0,930 | 0,507 |
| Pyannote | 2/12 | 0,124 | 0,681 | 0,367 |

## RQ3 — pilot, ngưỡng lượt sai WER > 0,3, ngân sách 20%

| Biến thể | ECAPA F1 | Pyannote F1 |
|---|---:|---:|
| Ngẫu nhiên | 0,284 | 0,257 |
| Chỉ ASR | 0,523 | 0,525 |
| Không tín hiệu người nói | 0,647 | 0,629 |
| Đầy đủ | 0,584 | 0,562 |

Với hệ cắt đoạn, thêm chồng tiếng + biên phân cụm làm F1 giảm; với DiCoW (STNO) thì không.
Tỷ lệ từ còn sai @20% (đầu → hệ thống chọn → ngẫu nhiên): DiCoW pilot 0,401 → 0,295 / 0,331;
DiCoW Kokoro 0,568 → 0,462 / 0,505; ECAPA pilot 0,279 → 0,172 / 0,221; Pyannote pilot 0,459 → 0,345 / 0,400.

## Artifact và lệnh

`results/baseline-2026-11-30/{ecapa,pyannote}/{pilot,dev}/` (rows.json, rq1_rq2.csv, paired_summary.json),
`*/pilot/rq3-default/`, `*/kokoro/`, `*/kokoro-scores.json`, `ecapa/kokoro-rq3/`.

```bash
PY=.cache/baseline-venv/bin; export MEETING_LLM_ENABLED=false
$PY/meeting-asr experiments data/simulated/pilot/sessions.json --config configs/improved-ecapa.yaml --backend ecapa --out results/baseline-2026-11-30/ecapa/pilot
$PY/meeting-asr experiments data/simulated/pilot/sessions.json --config configs/baseline-phowhisper.yaml --backend pyannote --out results/baseline-2026-11-30/pyannote/pilot
# tương tự cho dev; Kokoro: meeting-asr run <wav> --config ... --backend ... --out .../kokoro/<stem>
$PY/meeting-asr evaluate-confidence results/baseline-2026-11-30/ecapa/pilot/confidence_test.json --config configs/improved-ecapa.yaml --out results/baseline-2026-11-30/ecapa/pilot/rq3-default
$PY/python scripts/synth/score_meeting.py data/synthetic_kokoro results/baseline-2026-11-30/ecapa/kokoro results/baseline-2026-11-30/ecapa/kokoro-scores.json
```

Hình Chương 4: `.venv/bin/python docs/submission/tools/build_figures.py`.
