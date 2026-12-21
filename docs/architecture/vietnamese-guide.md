# Architecture Reading Guide

Đọc [Context](views/03-system-context-diagram.md), [Container](views/04-container-diagram.md) và [Pipeline](views/11-ai-processing-pipeline.md) trước. Sau đó chọn sơ đồ phù hợp câu hỏi; không cần đưa toàn bộ vào một slide.

## System and Processing

Người dùng upload file lên FastAPI từ giao diện Next.js. API lưu audio và tạo job queued trong SQLite, trả 202. Một thread JobWorker lấy job cũ nhất, chạy pipeline, ghi artifact và cập nhật trạng thái. Browser poll mỗi 1500 ms khi job còn được chọn; không dùng WebSocket. CLI `run` gọi pipeline trực tiếp và ghi vào `--out`, không qua bảng job.

M1 dùng FFmpeg/soxr, mono 16 kHz float32 và normalization. Audio dưới 5 giây, im lặng hoặc hỏng bị từ chối; quá 30 phút cảnh báo. Mặc định M2–M3 chạy ở subprocess: DiariZen dự đoán người nói, giải phóng diarizer rồi DiCoW decode từng target bằng full audio/STNO. Model sinh timestamp; bridge không bịa span cho text thiếu timestamp. Oracle RTTM là đầu vào nghiên cứu tùy chọn. Baseline tường minh dùng Pyannote hoặc ECAPA rồi PhoWhisper trên cuts; không phải mặc định Docker.

M4 gom utterance thành turn và chuẩn hóa chữ hiển thị. M5 chấm theo tín hiệu khả dụng rồi chọn lượt theo ngân sách thời lượng dự đoán. M6 chỉ chạy nếu bật LLM; ghi JSON có ID nguồn. Cache M1, joint M2–M3 DiCoW hoặc cache riêng baseline cho phép dùng lại kết quả đúng khóa; không phải checkpoint tiếp tục từ giữa một lần decode.

## Review and Language Features

`minutes.json` là đầu ra pipeline; SQL giữ text edits, assignments, tên người nói và lịch sử. GET result tạo bản edited từ các nguồn này trong snapshot revision. Thay text/speaker/name làm summary cũ stale. Chỉ thay reviewed tăng revision và giữ summary hiện hành còn hiệu lực; summary đã stale không được làm mới bằng thao tác này. Q&A cũ luôn stale khi revision đổi.

Lần tóm tắt đầu nằm trong pipeline; nhóm lỗi được bắt vẫn giữ transcript và summary_error. Tạo lại biên bản đặt job kind=summary, chỉ chạy M6 trên bản chữ đã sửa; kết quả ở jobs.summary_json, không ghi đè minutes.json. Lỗi regeneration làm failed; retry giữ kind nên vẫn chỉ chạy M6. Khi transcript đổi trong lúc model chạy, summary_revision giữ snapshot cũ và GET result đánh dấu stale.

AskMeeting chạy đồng bộ trong API request. BM25 chọn passage cùng lượt lân cận, giới hạn ngữ cảnh; không có embedding server hoặc vector DB. Không có ngữ cảnh thì trả not_found tại local. Có ngữ cảnh thì gọi LLM, kiểm schema và ID, gắn nguồn và kiểm revision lại khi lưu. ID hợp lệ chỉ chứng minh nguồn tồn tại; con người vẫn cần kiểm tra nội dung.

Markdown/PDF dùng edited transcript và bỏ phần summary stale kèm ghi chú. SRT chỉ xuất lượt nói và speaker theo thời gian; không chứa biên bản hay Q&A. Audio player luôn nghe file nguồn.

## Boundaries and Presentation

Use case dùng ký pháp actor/ellipse; activity dùng initial/final node, action và decision; sequence mô tả lời gọi theo lifeline; state chỉ mô tả status. Class là dataclass Python, ERD là sáu bảng SQLite. Component là module phần mềm, deployment là node/process/container thực thi. C4 dùng các cấp context/container theo vai trò, được vẽ bằng Mermaid có nhãn rõ. DFD là dòng dữ liệu có tên, không phải control flow. Pipeline là flowchart xử lý, không gắn nhãn UML.

Cấu hình YAML mặc định tắt LLM, nhưng biến môi trường có thể bật lại. Health chỉ phản ánh cấu hình. Ứng dụng không có đăng nhập hoặc phân quyền; provider key không phải user token. Không mô tả hệ thống như SaaS hoặc công cụ ghi âm họp trực tiếp.

Khi bảo vệ, dùng [danh mục](DIAGRAM_CATALOG.md) để chọn hình SVG; dùng PNG khi phần mềm không hỗ trợ SVG. Các hình có nhiều tương tác nên để một trang riêng hoặc phóng lớn. Xem [quy ước và cách render lại](diagram-conventions.md) và [câu hỏi bảo vệ](defense-questions-vi.md).
