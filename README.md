# Meeting Minutes ASR

Trợ lý biên bản họp tiếng Việt chạy trên máy của bạn. Tải bản ghi để xem **ai nói gì, vào lúc nào**, nghe lại các lượt cần soát và sửa bản chép lời. Khi bật dịch vụ LLM, bạn có thể tạo biên bản và hỏi đáp với dẫn chứng mở được đến đoạn ghi âm tương ứng.

[Chạy thử](#chạy-thử) · [Tài liệu](#tài-liệu) · [English](README.en.md)

![Giao diện Meeting Minutes ASR với bản chép lời, biên bản và các mốc dẫn chứng](web/design/workspace.png)

*Giao diện chạy với dữ liệu minh họa.*

## Một cuộc họp từ bản ghi đến biên bản

1. **Tải bản ghi.** Chọn tệp WAV, MP3 hoặc M4A và theo dõi tiến độ phiên âm.
2. **Soát bản chép lời.** Nghe lại từng lượt và ưu tiên các đoạn được đánh dấu. Sửa nội dung, đổi tên hoặc gộp người nói. Ứng dụng lưu bản sửa và giữ lại kết quả nhận dạng gốc.
3. **Kiểm tra biên bản.** Mở dẫn chứng cho các quyết định và việc cần làm. Cập nhật người phụ trách, hạn chót và trạng thái hoàn thành. Tạo lại biên bản từ bản chép lời đã sửa nếu cần.
4. **Xuất kết quả.** Tải Markdown hoặc PDF để chia sẻ, hoặc SRT để dùng làm phụ đề.

## Chạy thử

### Cài đặt trên Linux

Cần Python 3.11 hoặc 3.12, uv, Git, FFmpeg và Node.js 24. Để nhận dạng, cần `HF_TOKEN` có quyền đọc các checkpoint, gồm WeSpeaker. Lần đầu cần tải trọng số mô hình. GPU NVIDIA giúp xử lý nhanh hơn.

```bash
test -f .env || cp .env.example .env
```

Điền `HF_TOKEN` trong `.env`, rồi chạy từ thư mục gốc của repo.

```bash
uv sync --locked --extra api
uv run --no-sync python scripts/setup_dicow.py
uv run --no-sync meeting-asr doctor
(cd web && npm ci)
./scripts/dev.sh
```

Mở `http://127.0.0.1:3000` và tải một bản ghi. Bạn cũng có thể [tạo audio demo](docs/TESTING.md#audio-demo-tổng-hợp-không-cần-tự-thu-âm). Lệnh `doctor` kiểm tra runtime DiCoW. Quyền tải checkpoint được kiểm tra khi chạy nhận dạng.

### Docker Compose

Sau khi cấu hình `.env`, chạy bản CPU bằng các lệnh sau. Bản GPU cần NVIDIA Container Toolkit và tệp cấu hình bổ sung. [Hướng dẫn Docker CPU và GPU](docs/DICOW.md#docker)

```bash
mkdir -p data results .cache "$HOME/.cache/huggingface"
DOCKER_UID=$(id -u) DOCKER_GID=$(id -g) docker compose up --build -d
```

Web mở ở `http://127.0.0.1:3000`. Xem tình trạng API tại `http://127.0.0.1:3000/api/health`.

### Bật biên bản và hỏi đáp

Bản chép lời, soát sửa và xuất kết quả chạy với cấu hình mặc định. Để thêm biên bản và hỏi đáp, đặt `MEETING_LLM_ENABLED=true` và điền `MEETING_LLM_BASE_URL`, `MEETING_LLM_API_KEY`, `MEETING_LLM_MODEL` trong `.env`. Khi bật, ứng dụng gửi nội dung bản chép lời cần thiết tới endpoint LLM đã cấu hình. [Hướng dẫn cấu hình LLM](docs/TESTING.md#3-tóm-tắt)

## Cách hệ thống xử lý

DiariZen xác định khoảng thời gian hoạt động của từng người. DiCoW dùng các khoảng này để phiên âm theo người nói mục tiêu. Ứng dụng kết hợp tín hiệu nhận dạng và phân người nói để ưu tiên các lượt cần soát. Next.js phục vụ giao diện, FastAPI xử lý yêu cầu và SQLite lưu trạng thái cùng bản sửa. Phiên bản hiện tại chạy local với một worker và chưa có đăng nhập. [Kiến trúc](docs/ARCHITECTURE.md)

## Tài liệu

- [Chạy thử, kiểm thử và nghiệm thu](docs/TESTING.md)
- [API](docs/architecture/api-reference.md) · [Runtime DiCoW](docs/DICOW.md) · [Hỏi đáp có dẫn chứng](docs/ASKMEETING.md)
- [Báo cáo và tài liệu thiết kế](docs/submission/README.md) · [Kết quả đánh giá DiCoW](docs/experiments/RQ_DICOW_2026-11-23.md) · [So sánh với hai hệ đối chứng](docs/experiments/BASELINE_CASCADED_2026-11-30.md)

Lỗ Anh Việt và Phan Anh phát triển Meeting Minutes ASR trong khuôn khổ CSE457.
