# Meeting Minutes ASR

Hệ thống tạo biên bản họp tiếng Việt từ file ghi âm. Hệ thống trả lời các câu hỏi: **ai nói, nói gì, lúc nào**, đoạn nào cần nghe lại, và cuộc họp đã **quyết định gì, giao việc gì cho ai**.

Đồ án CSE457 — Nhóm 004: Lỗ Anh Việt (2351260695), Phan Anh (2351260639).

## Bài toán

Họp nhóm thường có 2–6 người, nói chồng lên nhau, thu bằng micro laptop hoặc điện thoại. Bộ nhận dạng tiếng nói một người (cắt theo người nói rồi phiên âm) dễ sai ở đoạn chồng tiếng và gán nhầm người nói. Người dùng cũng không biết nên tin đoạn nào.

Hướng giải quyết:

1. **Phân người nói và phiên âm theo từng người nói mục tiêu** bằng DiariZen → STNO/FDDT → DiCoW (checkpoint pretrained của tác giả, không fine-tune). DiCoW nhận cả audio cùng mặt nạ hoạt động của người nói nên xử lý đoạn chồng tiếng tốt hơn cách cắt audio.
2. **Đánh dấu lượt nói cần soát** từ tín hiệu ASR (logprob, lặp chữ) và tín hiệu người nói (chồng tiếng). Đây là đóng góp riêng của đề tài (RQ3).
3. **Soát sửa trên web**, rồi dùng LLM **tạo biên bản và trả lời câu hỏi có trích nguồn** từ transcript đã sửa.

Câu hỏi nghiên cứu: RQ1/RQ2 — chất lượng phân người nói và nhận dạng khi tăng chồng tiếng/nhiễu, so với hệ cascaded Pyannote/ECAPA + PhoWhisper; RQ3 — cờ "cần soát" có tìm lỗi tốt hơn chỉ dùng tín hiệu ASR hoặc chọn ngẫu nhiên không.

## Tính năng

- Tải WAV/MP3/M4A; theo dõi tiến độ, thời gian còn lại, thông báo khi xong.
- Transcript theo người nói và mốc thời gian; nghe lại từng lượt, sửa chữ, đổi tên/gộp người nói; lượt cần soát được tô nổi bật.
- Biên bản theo mẫu: tóm tắt, quyết định, việc cần làm (sửa được, sao chép được), danh sách người dự. Mỗi ý kèm ID lượt nói làm nguồn.
- Hỏi đáp về cuộc họp, trả lời kèm nguồn hoặc từ chối khi thiếu dữ kiện.
- Xuất Markdown, SRT, PDF.

## Luồng xử lý

| Bước | Nội dung |
|---|---|
| M1 | Chuẩn hóa audio mono 16 kHz, kiểm tra file, cache |
| M2 | DiariZen: ai nói lúc nào (RTTM) |
| M3 | DiCoW: phiên âm từng người nói với mặt nạ STNO |
| M4 | Gộp thành lượt nói, timestamp từ model |
| M5 | Tính độ tin cậy, chọn lượt cần soát |
| M6 | LLM tạo biên bản (tùy chọn) |

Mỗi bước có cache, chạy lại sẽ tiếp tục từ bước đã xong. FastAPI + SQLite lưu job và bản sửa; website Next.js gọi API qua `/api`. Chi tiết: [ARCHITECTURE.md](ARCHITECTURE.md), [DICOW.md](DICOW.md).

## Chạy local

Cần Python 3.11/3.12, [uv](https://docs.astral.sh/uv/), FFmpeg, Node.js và `HF_TOKEN` có quyền đọc các checkpoint (gồm WeSpeaker). Nên có GPU NVIDIA; đã chạy trên RTX 3050 Laptop 4 GB.

```bash
cp .env.example .env            # điền HF_TOKEN; LLM tùy chọn, xem bên dưới
uv sync --locked --extra dev --extra api
uv run --no-sync python scripts/setup_dicow.py   # cài runtime tác giả vào .cache/dicow
uv run --no-sync meeting-asr doctor              # dicow_runtime.ready phải là true
(cd web && npm ci)
./scripts/dev.sh                                 # API :8000 + web :3000
```

Mở `http://127.0.0.1:3000`. Chạy một file không cần web:

```bash
uv run --no-sync meeting-asr run data/real/meeting.wav --out results/demo
```

**LLM:** endpoint HTTP định dạng OpenAI, mặc định `gemini-3-flash`. Điền `MEETING_LLM_BASE_URL`, `MEETING_LLM_API_KEY` và bật LLM trong `.env`; đổi model bằng `MEETING_LLM_MODEL` (với DeepSeek trên Alibaba giữ `MEETING_LLM_ENABLE_THINKING=false`). Kiểm tra bằng `meeting-asr llm-check --probe`. Tắt LLM thì vẫn có transcript, không có biên bản/hỏi đáp.

## Chạy bằng Docker

```bash
test -f .env || cp .env.example .env
mkdir -p data results .cache ~/.cache/huggingface
docker compose up --build -d                                         # CPU
docker compose -f compose.yaml -f compose.gpu.yaml up --build -d     # GPU (NVIDIA Container Toolkit)
```

Image tự cài runtime DiCoW đã pin tại `/opt/dicow`. CPU chỉ phù hợp kiểm tra chức năng. `data/`, `results/`, `.cache/` và cache Hugging Face (`HF_CACHE_PATH`) được gắn từ host. Nếu UID máy khác 1000, đặt `DOCKER_UID=$(id -u) DOCKER_GID=$(id -g)`. Kiểm tra: `http://127.0.0.1:3000/api/health`, `docker compose exec api meeting-asr doctor`.

## Đánh giá và thí nghiệm

- **Dữ liệu mô phỏng:** `meeting-asr simulate` ghép clip một người nói thành 9 điều kiện (chồng tiếng 0/15/30% × sạch/SNR 15/SNR 5 dB) kèm RTTM và lời tham chiếu. `scripts/synth/` sinh họp tổng hợp 3–5 người bằng Kokoro TTS và chấm DER/WER/cpWER.
- **RQ1/RQ2:** `meeting-asr experiments`; **RQ3:** `meeting-asr evaluate-confidence`; **tốc độ/VRAM:** `meeting-asr benchmark`.
- **Baseline cascaded:** cài thêm `--extra inference`, chạy với `--config configs/baseline-phowhisper.yaml` (Pyannote) hoặc `configs/improved-ecapa.yaml` (ECAPA). Hai cấu hình này chỉ dùng cho đối chứng.
- **Nghiệm thu biên bản/họp thật:** [ACCEPTANCE.md](ACCEPTANCE.md). Hướng dẫn chi tiết từng lệnh: [TESTING.md](TESTING.md).

Kết quả đã có: [benchmark họp tiếng Việt thật](document/AUDIT_BENCHMARK_HOP_THAT_2026-11-03.md), [so sánh DiCoW](DICOW_COMPARISON.md), [vòng cải thiện decoding](document/ASR_IMPROVEMENT_ROUND1_2026-10-26.md), [chọn model LLM](document/LLM_MODEL_SELECTION_2026-11-03.md).

## Trạng thái và giới hạn

- Dùng checkpoint pretrained, không tái lập kết quả của bài báo DiCoW và không fine-tune.
- Độ tin cậy chưa được hiệu chỉnh trên dữ liệu có nhãn; RQ3 trên DiCoW đang hoàn thiện.
- Dữ liệu mô phỏng và giọng tổng hợp không thay thế cuộc họp thật; bộ họp thật có nhãn còn nhỏ.
- Biên bản có ID nguồn hợp lệ chưa có nghĩa là đúng về nội dung; cần người đọc soát.
- Demo local, một worker, chưa có đăng nhập/phân quyền.

## Cấu trúc

- `src/meeting_asr/`: pipeline, model, độ tin cậy, API, công cụ đánh giá.
- `configs/`: `default.yaml` (DiCoW, mặc định) và các cấu hình baseline.
- `web/`: website Next.js + kiểm thử Playwright.
- `tests/`: kiểm thử Python (`uv run --no-sync pytest -q`).
- `scripts/`: chạy local, cài runtime DiCoW, sinh họp tổng hợp.
- `docs/architecture/`, `docs/submission/`: tài liệu kiến trúc và hồ sơ nộp (Chương 3, 8 sơ đồ).
- `document/`: báo cáo thí nghiệm và audit.
- `data/`, `results/`, `.cache/`: dữ liệu, kết quả, model — lưu local, không theo dõi Git.

[English README](README.en.md)
