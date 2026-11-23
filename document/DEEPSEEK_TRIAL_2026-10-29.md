# Thử DeepSeek V4.1 Flash — 29/10/2026

Đã gọi thật model `deepseek-v4.1-flash` qua endpoint Alibaba Cloud đang cấu
hình trong project, dùng credential hiện có. Model truy cập được; lượt thử
này không gặp lỗi quota của lần gọi Qwen trước. Lượt thử ban đầu chỉ ghi đè
biến môi trường của tiến trình; sau đó đã lưu cấu hình theo yêu cầu người dùng
như mô tả bên dưới. Không khởi động server.

## Kết quả tích hợp

Giữ nguyên prompt production và giới hạn output 1.800 token. Dùng hai bộ
transcript hư cấu có sẵn trong `tests/fixtures/askmeeting*.json`; không gửi
đáp án chuẩn vào model, không chạy lại ASR hoặc tuning prompt trong lượt này.
Timestamp là placeholder của kịch bản, không phải căn chỉnh audio.

| Phép thử | Chế độ suy luận mặc định | `enable_thinking=false` |
|---|---:|---:|
| Đúng status trên bộ chính | 14/14 | 14/14 |
| Đúng status trên bộ độc lập | 6/6 | 6/6 |
| Từ chối đúng câu thiếu dữ kiện | 9/9 | 9/9 |
| Biên bản hợp lệ JSON và ID nguồn, ba mẫu | 0/3 | 3/3 |

Ba mẫu là `project`, `standup`, `customer`, chạy trên cùng transcript bộ chính.
Một câu không có context phù hợp được retrieval trả `not_found` ngay tại local;
không tính đó thành một lượt model trả lời. Với chế độ tắt suy luận, 19 request
hỏi đáp và 3 request biên bản hoàn tất, không cần retry JSON. Các câu có đáp án
đều trích đủ các ID tham chiếu mong đợi trong lần chạy này.

Đọc đối chiếu text cho thấy hệ giữ thời hạn kiểm thử cuối là thứ Sáu trước
17 giờ, báo cáo gửi An; bộ độc lập giữ thời hạn trước 10 giờ sáng thứ Sáu.
Không biến dự kiến phát hành thứ Hai thành quyết định đã chốt. Các trường
người phụ trách/thời hạn còn thiếu được giữ null trong biên bản. Tuy vậy,
một số vấn đề mở vẫn được liệt kê thành việc chưa giao người phụ trách;
cần đánh giá độ phù hợp và tính đầy đủ trên bộ nghiệm thu thực tế.

Các điểm status/ID không phải điểm đúng semantic. Chưa chấm độc lập độ đầy đủ,
chất lượng tóm tắt hoặc độ đúng trên transcript ASR/cuộc họp người thật.

## Nguyên nhân phản hồi biên bản rỗng

Đối chứng cùng prompt mẫu project, cùng giới hạn 1.800 token:

- Mặc định: `finish_reason=length`, 1.800 reasoning tokens, 0 text tokens.
- Tắt suy luận: `finish_reason=stop`, 1.300 output tokens, JSON hợp lệ.

Chỉ lưu usage/finish reason và nội dung trả lời cuối; không lưu nội dung suy luận.
Alibaba mô tả model này bật thinking mặc định và cho điều khiển bằng
`enable_thinking`: [tài liệu API chính thức](https://www.alibabacloud.com/help/en/model-studio/deepseek-api).

Lần chạy hoàn chỉnh với thinking tắt mất 37,49 giây cho 22 request. Trung vị
request hỏi đáp là 0,915 giây; ba request biên bản lần lượt 6,961 / 5,937 /
6,243 giây. Đây là một lượt trên input nhỏ, có thể chịu ảnh hưởng cache phía
provider và điều kiện mạng; không phải benchmark latency sản phẩm.

Toàn bộ phép thử gồm 51 request: hai canary, 25 request của lượt mặc định,
hai request chẩn đoán và 22 request của lượt tắt suy luận. Chỉ phép chẩn đoán
lưu usage; không suy ra tổng token hoặc chi phí hóa đơn từ dữ liệu này.

## Thay đổi phần mềm

- HTTP adapter hỗ trợ tùy chọn boolean `llm.enable_thinking` và override
  `MEETING_LLM_ENABLE_THINKING=true|false|1|0`. Khi không cấu hình, request giữ
  hành vi cũ. Tùy chọn này dành cho provider HTTP hỗ trợ tham số tương ứng.
- Cache identity, metadata đánh giá và canary giữ chế độ thinking để phân
  biệt kết quả của các cấu hình.
- Không thay ASR, diarization hoặc prompt. Model mặc định được cập nhật sau
  lượt thử theo yêu cầu người dùng.

Kiểm chứng sau thay đổi: **176 tests đạt, 3 skip** do app venv không cài Torch;
Ruff check/format đạt. Test kiểm tra payload, override cấu hình, cache identity,
metadata và loại bỏ giá trị thinking sai kiểu.

## Chạy lại với endpoint/key hiện có

```sh
MEETING_LLM_MODEL=deepseek-v4.1-flash MEETING_LLM_ENABLE_THINKING=false \
  .venv/bin/meeting-asr llm-check --probe

MEETING_LLM_ENABLED=true MEETING_LLM_MODEL=deepseek-v4.1-flash \
  MEETING_LLM_ENABLE_THINKING=false .venv/bin/meeting-asr serve
```

## Cấu hình đã lưu theo yêu cầu người dùng

Sau lượt thử, người dùng yêu cầu lưu `.env` thật và mặc định không thinking.
Đã đặt trong `.env` local:

```dotenv
MEETING_LLM_ENABLED=true
MEETING_LLM_PROVIDER=http
MEETING_LLM_MODEL=deepseek-v4.1-flash
MEETING_LLM_ENABLE_THINKING=false
```

Giữ endpoint/key hiện có và các thiết lập khác; `.env` có quyền 0600, bị Git
ignore. `configs/default.yaml` cũng lưu provider HTTP, model DeepSeek và
`enable_thinking: false`; `.env.example` có model/thinking tương ứng nhưng
để LLM tắt cho đến khi cấu hình đủ endpoint/key. Với `.env` local đã lưu,
chạy backend và giao diện trong hai terminal:

```sh
# Terminal 1, từ gốc repo: API tại cổng 8000.
.venv/bin/meeting-asr serve

# Terminal 2, từ gốc repo: giao diện tại cổng 3000.
cd web
npm run dev
```

Mở `http://127.0.0.1:3000` để dùng ứng dụng. Cổng 8000 phục vụ API;
`http://127.0.0.1:8000/api/health` kiểm tra backend, `/docs` xem API docs.
Đường dẫn `/` tại cổng 8000 không có trang giao diện và trả 404.
Canary xác nhận cấu hình đã lưu được ghi tại `persisted-config-probe.json`
trong thư mục artifact bên dưới.

## Artifact local

- `results/deepseek-v4.1-flash-trial-20261029/probe.json`: canary đầu tiên.
- `report.json`, `calls.json`, `askmeeting*-questions.json` ở cùng thư mục:
  lượt mặc định, bao gồm thất bại tạo biên bản.
- `diagnostic-default.json`, `diagnostic-thinking-disabled.json`: đối chứng
  usage/finish reason cùng prompt.
- `thinking-disabled/report.json`, `thinking-disabled/calls.json`,
  `thinking-disabled/askmeeting*-questions.json`,
  `thinking-disabled/summary-*.json`: lượt hoàn chỉnh sau khi tắt thinking.
- `thinking-disabled/probe.json`: canary qua adapter đã hỗ trợ tùy chọn mới.
- `run_trial.py`: script tái chạy local; chạy với
  `MEETING_LLM_ENABLE_THINKING=false` để dùng cấu hình đạt trong lượt này.

Artifact không chứa credential; dữ liệu trong `results/` chủ yếu được giữ local
theo quy ước của repo. Code nền là commit `56551a8` cộng thay đổi adapter,
metadata, tests và tài liệu của phiên này, chưa commit.
