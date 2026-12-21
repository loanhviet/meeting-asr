# API Reference

Đối chiếu trực tiếp [api.py](../../src/meeting_asr/api.py), [jobs.py](../../src/meeting_asr/jobs.py), [HTTP client](../../web/lib/api.ts) và [OpenAPI được trích xuất](validation/api-openapi.json). Có 14 route theo cặp method/path dưới `/api`.

| Method | Path | Hành vi chính |
|---|---|---|
| GET | `/api/health` | Trả cờ LLM/Ask và tên engine/model từ cấu hình; không load hoặc probe model/provider |
| GET | `/api/jobs` | Tối đa 50 job, mới nhất trước |
| POST | `/api/jobs` | Multipart `file`; lưu audio và tạo queued job; trả 202 `{job_id}` |
| GET | `/api/jobs/{job_id}` | Trạng thái, stage, progress, revision, lỗi |
| GET | `/api/jobs/{job_id}/result` | Bản gốc và bản đã hợp nhất overlay; stale, evidence và summary metadata |
| GET | `/api/jobs/{job_id}/audio` | File audio gốc dùng bởi player |
| PATCH | `/api/jobs/{job_id}/turns/{turn_id}` | Sửa text, speaker assignment/name hoặc reviewed; trả result mới |
| GET | `/api/jobs/{job_id}/history` | Tối đa 100 sự kiện sửa, revision giảm dần |
| GET | `/api/jobs/{job_id}/questions` | Tối đa 20 câu trả lời gần nhất; gắn stale theo revision hiện tại |
| POST | `/api/jobs/{job_id}/questions` | Hỏi đáp đồng bộ theo snapshot và expected_revision; lưu answer nếu revision còn khớp |
| POST | `/api/jobs/{job_id}/speakers/merge` | Gộp source vào target bằng assignments của turn; giữ dữ liệu model gốc |
| POST | `/api/jobs/{job_id}/retry` | Chỉ failed; xếp lại queued, giữ nguyên kind; trả 202 |
| POST | `/api/jobs/{job_id}/summary` | Require result, status complete/failed và LLM enabled; đặt kind=summary; trả 202 |
| GET | `/api/jobs/{job_id}/export?fmt=md` | `fmt=md|srt|pdf`; xuất edited view, không lưu file xuất thành bảng DB |

## Request Contracts

- Upload chỉ kiểm suffix `.wav`, `.mp3`, `.m4a`, tối đa **200 MiB** (`200 * 1024 * 1024` byte), không rỗng. Kiểm audio hỏng, im lặng, ngắn hơn 5 giây nằm ở M1 trong worker. File trên 1800 giây được cảnh báo, không tự bị từ chối vì dài.
- PATCH: `text` tối đa 50000 ký tự; `speaker_name`/`speaker_id` 1–100; `reviewed` mặc định true; `expected_revision` là số nguyên không âm **tùy chọn tại API**, UI gửi trường này. JobStore còn kiểm ID và tên không trắng.
- Merge: `source_speaker`, `target_speaker`, `expected_revision` bắt buộc. Hai speaker phải khác nhau và tồn tại trong dữ liệu gốc; source phải còn lượt đang được gán.
- Questions: `question` 1–1000 ký tự, không chỉ khoảng trắng; `expected_revision` bắt buộc. Không yêu cầu đã tạo biên bản. Câu hỏi gửi độc lập; không gửi toàn bộ lịch sử hội thoại cho LLM.
- Summary: body có thể thiếu; mặc định template `project`. Các template được chấp nhận: `project`, `standup`, `customer`. Kiểm cấu hình provider sâu hơn xảy ra trong worker, nên nhận 202 không chứng minh provider sẵn sàng.

## Error Semantics

| Mã | Trường hợp chính |
|---|---|
| 400 | Upload rỗng hoặc định dạng export không hỗ trợ |
| 404 | Job/turn không tồn tại (KeyError) |
| 409 | Result chưa có, revision xung đột, trạng thái retry/regenerate không hợp lệ hoặc LLM chưa bật/cấu hình thiếu tại Ask |
| 413 | File upload vượt 200 MiB |
| 415 | Suffix upload không được hỗ trợ |
| 422 | Request schema sai hoặc dữ liệu edit/merge/question không hợp lệ |
| 502 | Lỗi provider/JSON/evidence trong Ask được chuyển thành thông báo chung |

Ngoại lệ pipeline được worker ghi vào job `failed`, không biến POST upload đã trả 202 thành HTTP 5xx. Lỗi M6 ban đầu thuộc nhóm được bắt có thể để job complete kèm summary_error. Lỗi tạo lại biên bản khiến job failed; chi tiết nằm trong job.error, không nhất thiết trong summary_error.

## Access and Transport

Ứng dụng không có login, session validation, JWT, API key người dùng hoặc kiểm job ownership. Key của provider LLM dùng cho request đi ra ngoài, không xác thực người gọi API. CORS cho `http://localhost:3000` và `http://127.0.0.1:3000`, các method GET/POST/PATCH, header Content-Type; CORS không phải phân quyền.

Compose đặt API base rỗng cho browser, Next rewrite `/api/*` tới `http://api:8000`. Với `web/.env.example`, browser gọi trực tiếp `http://127.0.0.1:8000`. Fetch client không tự thêm Authorization header. Proxy Next cho body khoảng 201 MiB để chứa file 200 MiB và multipart overhead.
