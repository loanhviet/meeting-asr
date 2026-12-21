# Audit phạm vi phân tích và thiết kế

Ngày rà soát: 12/11/2026. Căn cứ: đặc tả CSE457 v2.1 và phần cập nhật DiCoW ngày 12/10; README, cấu hình mặc định, mã nguồn API/job/pipeline/model/confidence/export và bộ kiến trúc hiện có. Người dùng xác nhận không có yêu cầu bắt buộc về loại sơ đồ, sau đó cung cấp mẫu trình bày ĐATN của Thủy Lợi. Phạm vi bàn giao được chốt là outline có đầy đủ tám sơ đồ, chưa viết báo cáo hoàn chỉnh.

## Kết luận

Bộ 17 sơ đồ phù hợp tra cứu triển khai nhưng quá chi tiết cho chương phân tích thiết kế của bài tập. Vấn đề là chọn mức trừu tượng và phạm vi trình bày, không phải cứ nhiều hình là thiết kế tốt hơn. Bộ nộp mới có tám hình, yêu cầu truy vết được và đặc tả các ca sử dụng chính.

Điểm đóng góp riêng phải giữ: đánh dấu đoạn cần soát và đánh giá heuristic. Nếu chỉ vẽ upload → ASR → tóm tắt thì vẫn lệch đề tài dù hình đã gọn.

## Phát hiện

| Phát hiện | Bằng chứng | Cách xử lý |
|---|---|---|
| 17 hình trải rộng nhiều cấp, có hình trùng luồng nghiệp vụ | `DIAGRAM_CATALOG.md`, các trang `views/` | Chọn tám góc nhìn cần cho báo cáo; không đưa cả catalog vào bài nộp |
| Use case lẫn nhu cầu cốt lõi với Q&A, sửa tự động bằng CLI và thao tác speaker chi tiết | Hình 01 cũ, `ask.py`, `correction.py` | Giữ sáu ca chính; các thao tác đổi tên nằm trong soát sửa; Q&A và correction là mở rộng |
| Sequence chứa polling 1500 ms, mã HTTP, callback, cache và revision dày đặc | Hình 07–09, 15–16 cũ | Mỗi hình mới trả lời một kịch bản; ngoại lệ viết trong bảng ca sử dụng |
| Mô hình runtime tác giả lấn át thiết kế ứng dụng | Hình 11, 12, 16 cũ | Một khối pipeline; tên engine và baseline giải thích bằng văn bản |
| Lớp dataclass và ERD vật lý khó dùng như mô hình nghiệp vụ | Hình 10, 13 cũ | Tách lớp phân tích khỏi mô hình lưu trữ, ghi rõ mức độ giản lược |
| Audit 30/10 ghi 14 route, schema chưa có các cột mới | `api.py` có cập nhật job/action; `jobs.py` thêm title, finalized_revision, action_state, participants, duration, started, finished | Kiểm API và DB sống lại bằng `tools/verify.py`; không kế thừa con số cũ |
| Đặc tả ban đầu dùng PhoWhisper/ECAPA, triển khai mặc định đã chuyển DiCoW | Spec v2.1, phụ lục cập nhật 12/10, `configs/default.yaml` | Giữ yêu cầu nghiệp vụ; ghi thay đổi engine tường minh, baseline phục vụ RQ |
| Mục tiêu nghiên cứu dễ bị hiểu là kết quả đã đạt | Ngưỡng RTF/VRAM và bảng RQ trong spec | Tách mục tiêu, kịch bản nghiệm thu và bằng chứng kiểm tra; không tạo số đo |

## Ánh xạ 17 hình sang bộ nộp

| Hình cũ | Quyết định |
|---|---|
| 01 Use Case | Viết lại thành hình 1; sáu ca chính và hai tác nhân con người |
| 02 Activity | Viết lại hình 2 theo hành trình upload, nhận dạng, soát, tạo biên bản, xuất |
| 03 Context, 04 Container, 05 Backend, 17 Frontend | Gộp mức trình bày vào hình 3; chỉ giữ thành phần có trách nhiệm rõ |
| 06 DFD | Bỏ khỏi bài nộp để tránh lặp; dữ liệu trao đổi có trong hình 3 và bảng dữ liệu |
| 07 Sequence xử lý | Rút thành hình 5, tách xử lý nền và đọc trạng thái |
| 08 Summary, 15 Review | Tách hình 6 soát sửa và hình 7 tạo lại biên bản; giữ worker cho tóm tắt |
| 09 Q&A | Tham khảo mở rộng, không là yêu cầu cốt lõi |
| 10 ERD | Hình 8 giản lược cột và bốn bảng chính, mô tả hai bảng phụ bằng lời |
| 11 Pipeline | Diễn giải M1–M6 bằng bảng, tránh thêm hình trùng |
| 12 Deployment | Mô tả demo local bằng lời; dùng phụ lục kỹ thuật khi cần |
| 13 Class | Hình 4 là mô hình phân tích, không sao chép toàn bộ dataclass |
| 14 State | Bốn trạng thái mô tả bằng bảng chuyển trạng thái |
| 16 DiCoW inference | Tham khảo kỹ thuật, không đưa vào luồng báo cáo chính |

## Ranh giới kiểm chứng

`validation.json` ghi hash nguồn và artifact, cú pháp/render, cấu trúc Word, schema SQLite và danh sách route lấy từ ứng dụng. Tệp log test riêng ghi kết quả test sẵn có. Có thể kiểm chứng chương phân tích thiết kế mà không chạy inference thật.

Chưa đo lại WER/DER/cpWER, chưa chạy model hoặc gọi LLM thật trong đợt này. Test dùng mock không chứng minh chất lượng nhận dạng hoặc tính đúng về nghĩa của tóm tắt. Audit này không thay đổi mã ứng dụng.

## Quyết định trình bày theo mẫu

Dùng mẫu Word do người dùng cung cấp để kế thừa styles, đặt lại nội dung thành khung năm chương và tám hình ở chương 3. Giữ các thông số A4/lề/font/giãn dòng theo hướng dẫn. Không nhập lại nội dung báo cáo mẫu hoặc tạo lời cam đoan thay tác giả. Không ghi số liệu nghiên cứu khi chưa có kết quả đo. Các tệp nguồn ứng dụng và bộ 17 hình cũ được giữ nguyên.

## Cập nhật thông tin đăng ký nhóm

Theo ảnh đăng ký mới do người dùng cung cấp, nhóm 004 gồm Lỗ Anh Việt (2351260695) và Phan Anh (2351260639). Bìa outline, metadata Word và bản giới thiệu hai trang đã được cập nhật theo nhóm; không giữ giả định làm cá nhân của đặc tả lịch sử. Phần LLM được ghi rõ là mở rộng theo mô tả đăng ký trong ảnh. Không tự đặt phân công hoặc ghi nhận đóng góp riêng của từng thành viên.
