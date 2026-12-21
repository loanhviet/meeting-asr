# Chọn model LLM qua CLIProxyAPI — 03/11/2026

**Kết luận:** dùng `gemini-3-flash` cho biên bản và hỏi đáp. **Giữ nguyên prompt hiện tại.**
Endpoint là CLIProxyAPI định dạng OpenAI (`<host>/v1`). Key nằm trong `.env`, không commit.
Theo yêu cầu, chỉ thử các model Gemini.

## Vòng 1: bộ thử tổng hợp có sẵn (`tests/fixtures/askmeeting*.json`)

Mỗi model chạy 20 câu hỏi và 3 mẫu biên bản, prompt production, giới hạn output 1.800 token.

| Model | Đúng trả lời/từ chối | Từ chối đúng câu thiếu dữ kiện | Biên bản hợp lệ | Lỗi request | Trung vị / tối đa |
|---|---:|---:|---:|---:|---:|
| gemini-3.5-flash-lite | 20/20 | 9/9 | 3/3 | 0 | 1,9 / 3,1 s |
| gemini-3.1-flash-lite | 19/20 | 8/9 | 3/3 | 0 | 2,1 / 3,9 s |
| **gemini-3-flash** | **20/20** | **9/9** | **3/3** | **0** | **1,9 / 3,9 s** |
| gemini-3.8-flash-high | 14/20 | 5/9 | 1/3 | 7 (hết 60 s) | 8,4 / 59 s |

`gemini-3.8-flash-high` là model suy luận: chậm và nhiều request vượt timeout 60 giây,
nên không phù hợp cho chat hay xử lý nền. Bộ thử này quá dễ để phân biệt hai model tốt nhất.

## Vòng 2: biên bản trên transcript ASR thật

Đầu vào là transcript DiCoW **chưa soát**, nhãn `SPEAKER_xx`, đúng như lượt M6 đầu tiên của
pipeline, trên 5 cuộc họp tiếng Việt thật (nhóm đồ án, họp phụ huynh; xem
`results/audit-2026-11-03/`). Đáp án do người đọc transcript lập; cuộc họp có giao việc rõ nhất
là QLDA nhóm 2, đoạn phút 55 đến hết:

| Biến thể | Quyết định (3) | Viết thuyết minh: đúng người + "trước ngày 17" | Gửi phiếu đánh giá "Chủ nhật" |
|---|---:|---|---|
| Prompt hiện tại + 3.5-flash-lite | 2/3 | Đúng | Bỏ sót |
| **Prompt hiện tại + 3-flash** | **3/3** | **Đúng, tách đúng việc "anh Thắng gửi demo"** | **Đúng** |
| Prompt thử v2 + 3.5-flash-lite | 2/3 (+1 thừa) | Sai người, mất hạn | Đúng |
| Prompt thử v2 + 3-flash | 3/3 (+1 thừa) | Sai người, mất hạn | Đúng |

Ở các cuộc họp khác hai model gần như ngang nhau và không bịa người phụ trách hay hạn.
`3.5-flash-lite` có một lỗi diễn đạt ("Đạt *hoặc* Chung") và một quyết định bị lặp.

**Prompt v2** (báo transcript là ASR, định nghĩa chặt "người nhận việc", luật đính chính)
làm **tệ hơn** đúng ở người nhận việc và hạn. Vì vậy không áp dụng; script và kết quả được giữ
ở `results/llm-model-trial-20261103/real_minutes_v2.py` và `real-v2/`.

## Lỗi phát hiện và đã sửa

Qua proxy, Gemini đôi khi bỏ qua `response_format` và bọc JSON trong rào markdown
` ```json … ``` `. Parser cũ gọi `json.loads` trực tiếp nên coi là JSON hỏng; trong vòng thử,
4/8 lượt biên bản thất bại vì lỗi này. Đã thêm `parse_json_reply` trong `summarize.py`, dùng
cho cả biên bản và hỏi đáp, kèm test `test_fenced_json_replies_are_accepted_for_minutes_and_answers`.

## Hạn chế chung, không phụ thuộc model

- Lỗi nhận chữ đi thẳng vào biên bản: "Trung" thành "Chung", "repo" thành "report".
  LLM không sửa được khi thiếu danh sách người dự.
- Người nhận việc chỉ đúng khi tên được gọi trong lời nói hoặc người nói tự nhận việc;
  `SPEAKER_xx` vẫn cần người dùng đặt tên.
- Đánh giá do một người đọc trên 5 cuộc họp; chưa phải nghiệm thu thống kê.

## Artifact

`results/llm-model-trial-20261103/`: `run_trial.py` (vòng 1), `real_minutes.py` (vòng 2),
`real_minutes_v2.py` (prompt thử). Mỗi model một thư mục `report.json` / `calls.json`.
