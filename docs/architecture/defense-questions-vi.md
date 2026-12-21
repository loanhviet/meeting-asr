# Architecture Defense Questions

Các câu trả lời dưới đây nói về code hiện tại; không suy diễn thành nghiệm thu chất lượng model.

| Câu hỏi | Câu trả lời ngắn | Sơ đồ |
|---|---|---|
| Ai dùng hệ thống? | Reviewer qua web và research operator qua CLI; đây không phải vai trò phân quyền | [01](views/01-use-case-diagram.md) |
| Có ghi âm trực tiếp không? | Không; đầu vào sản phẩm là file WAV/MP3/M4A | [02](views/02-activity-meeting-processing.md) |
| API trả kết quả ngay sau upload? | Trả 202 với job_id; AI xử lý nền, UI poll | [07](views/07-sequence-meeting-processing.md) |
| DiCoW và DiariZen chạy ở đâu? | Subprocess của backend với Python environment riêng, không phải Docker service thứ ba | [12](views/12-deployment-diagram.md) |
| Có bao nhiêu worker? | Một thread xử lý job tuần tự, giữ file lock theo store root; Q&A nằm ngoài worker | [05](views/05-component-backend.md) |
| Mặc định nhận dạng ra sao? | DiariZen trước, DiCoW full audio và target STNO; không phải PhoWhisper | [11](views/11-ai-processing-pipeline.md) |
| Model có được huấn luyện lại không? | Không có training pipeline trong repo; dùng pretrained checkpoint và decode/config experiments | [16](views/16-sequence-dicow-inference.md) |
| Timestamp lấy từ đâu? | DiCoW từ timestamp tokens được model sinh; baseline dựa trên segment/cut | [16](views/16-sequence-dicow-inference.md) |
| Confidence có phải xác suất đúng? | Không; DiCoW thiếu logprob và margin, điểm chưa hiệu chỉnh | [11](views/11-ai-processing-pipeline.md) |
| 20% cần soát là 20% gì? | Ngân sách tổng thời lượng turn dự đoán; greedy selection có thể không dùng hết | [11](views/11-ai-processing-pipeline.md) |
| Có SQL foreign key không? | Không khai báo FK; quan hệ job_id do ứng dụng quản lý | [10](views/10-entity-relationship-diagram.md) |
| Transcript lưu thành bảng SQL? | Không; JSON chứa transcript, SQL chỉ giữ metadata và overlay | [10](views/10-entity-relationship-diagram.md) |
| Class diagram có phải ERD? | Không; mô tả dataclass và quan hệ tham chiếu trong bộ nhớ | [13](views/13-class-domain-model.md) |
| Sửa transcript có ghi đè model output? | Không; edit lưu SQL và được hợp nhất khi đọc | [15](views/15-sequence-transcript-review.md) |
| Mọi edit đều làm summary stale? | Không; reviewed-only có thể giữ summary hiện hành, nhưng Q&A vẫn stale theo revision | [15](views/15-sequence-transcript-review.md) |
| PATCH luôn chặn lost update? | UI gửi expected_revision; schema API vẫn cho phép bỏ trường này | [15](views/15-sequence-transcript-review.md) |
| LLM lỗi có làm mất transcript? | Nhóm lỗi M6 được bắt trong pipeline giữ transcript; regenerate lỗi làm job failed | [08](views/08-sequence-ai-summarization.md) |
| Retry summary có chạy lại ASR? | Không; retry giữ kind=summary | [14](views/14-state-job-lifecycle.md) |
| Tóm tắt dài có gọi model reduce lần nữa? | Không; từng chunk được tóm tắt rồi ghép item bằng code | [08](views/08-sequence-ai-summarization.md) |
| AskMeeting có vector DB không? | Không; dùng BM25 và ngữ cảnh lân cận | [09](views/09-sequence-meeting-questions.md) |
| Câu hỏi có cần summary trước không? | Không; dùng edited transcript trực tiếp | [09](views/09-sequence-meeting-questions.md) |
| ID nguồn đúng có chứng minh ý đúng? | Không; còn cần rà semantic trên dữ liệu đã có nhãn | [08](views/08-sequence-ai-summarization.md) |
| Có auth không? | Không có user auth/ownership; CORS và provider key không thay thế auth | [API](api-reference.md) |
| Compose publish những port nào? | Chỉ web mặc định loopback :3000; api :8000 nội bộ | [12](views/12-deployment-diagram.md) |
| /health chứng minh model sẵn sàng? | Không; chỉ trả trạng thái/cấu hình, không load model | [API](api-reference.md) |
| Đã nghiệm thu production chưa? | Chưa; bộ tài liệu chỉ xác nhận kiến trúc và các kiểm tra được ghi rõ | [Audit](ARCHITECTURE_AUDIT_VI.md) |
