# GIỚI THIỆU ĐỀ TÀI ĐỒ ÁN CUỐI KỲ

**Đề tài 004 — Trợ lý biên bản họp: phân người nói + phiên âm + đánh dấu đoạn cần xem lại**

Tên tiếng Anh: Meeting Minutes Assistant: Speaker Diarization, Transcription, and Low-Confidence Segment Flagging.

Nhóm thực hiện: Lỗ Anh Việt — 2351260695; Phan Anh — 2351260639.

## 1. Bài toán và mục tiêu

Việc nghe lại bản ghi cuộc họp để xác định ai nói, ghi nội dung và lập biên bản tốn nhiều thời gian. Với cuộc họp tiếng Việt nhiều người tham gia, nhiễu và giọng nói chồng lấn còn làm tăng lỗi nhận dạng. Đề tài xây dựng hệ thống hỗ trợ tự động phân người nói, phiên âm và chỉ ra những đoạn cần người dùng kiểm tra lại.

- Tạo bản chép lời có nhãn người nói và mốc thời gian.
- Ước lượng độ tin cậy, đánh dấu đoạn cần soát và giải thích lý do.
- Xây dựng website để tải ghi âm, theo dõi xử lý, nghe lại, sửa và xuất kết quả.
- Đánh giá hệ chính với hệ đối chứng dưới các điều kiện sạch, chồng lấn và nhiễu.

## 2. Đầu vào, đầu ra và phạm vi

Đầu vào là tệp ghi âm cuộc họp tiếng Việt dạng WAV, MP3 hoặc M4A. Phạm vi dự kiến là cuộc họp 2–6 người nói, khoảng 3–30 phút; xử lý sau khi có bản ghi. Âm thanh được chuẩn hóa về mono 16 kHz.

Đầu ra chính gồm bản chép lời gắn nhãn SPEAKER_XX và thời gian, các đoạn cần soát kèm lý do, cùng bản sửa do người dùng lưu. Kết quả có thể xuất dưới dạng Markdown, SRT hoặc PDF.

Phần mở rộng dùng LLM tạo tóm tắt, quyết định và danh sách việc cần làm có dẫn chiếu về lượt nói gốc. Hệ thống không đặt mục tiêu nhận diện danh tính thật, xử lý thời gian thực hoặc huấn luyện lại mô hình trong phạm vi hiện tại.

<!-- PAGEBREAK -->

## 3. Phương pháp và kiến trúc dự kiến

Hệ chính sử dụng DiariZen để phân người nói và DiCoW để phiên âm có điều kiện theo người nói, khai thác thông tin phân người nói để xử lý các đoạn chồng lấn. Hệ đối chứng sử dụng Pyannote/ECAPA-TDNN kết hợp PhoWhisper. Đề tài sử dụng các mô hình pretrained và tham khảo phương pháp trong bài báo DiCoW [1].

Điểm tin cậy kết hợp các tín hiệu khả dụng từ ASR và phân người nói, dấu hiệu lặp văn bản, chồng lấn và thời lượng; các tham số cần được hiệu chỉnh trên tập phát triển. Tín hiệu không được mô hình cung cấp sẽ được ghi nhận là thiếu. Người dùng nghe lại và xác nhận trước khi chấp nhận bản sửa.

Ứng dụng dùng Next.js cho giao diện, FastAPI cho API, worker xử lý nền và SQLite kết hợp kho tệp để lưu trạng thái, kết quả gốc và bản sửa.

## 4. Kế hoạch đánh giá

Sử dụng hội thoại ghép từ tiếng đọc tiếng Việt VIVOS trong các điều kiện sạch, chồng lấn và có nhiễu, kèm một số đoạn họp thật có tham chiếu. Đánh giá phân người nói bằng DER, phiên âm bằng WER/cpWER; so sánh hệ chính và hệ đối chứng trên cùng dữ liệu.

Đánh giá cơ chế đánh dấu bằng Precision, Recall, F1 và mức lỗi còn lại theo tỷ lệ nội dung được soát; đối chiếu với chọn ngẫu nhiên và chỉ dùng tín hiệu ASR. Báo cáo rõ cấu hình, nguồn dữ liệu và giới hạn; chỉ kết luận cải thiện khi có số đo thực nghiệm.

## 5. Tiến độ và sản phẩm bàn giao

Hiện đã có mã nguồn pipeline, API, website và công cụ đánh giá; đã xây dựng khung báo cáo và tám sơ đồ phân tích thiết kế. Công việc tiếp theo tập trung vào kiểm tra dữ liệu tham chiếu, hoàn thiện thí nghiệm đối chứng, tổng hợp kết quả và chuẩn bị demo.

Sản phẩm bàn giao gồm mã nguồn và hướng dẫn chạy; website demo; sơ đồ thiết kế; kết quả thực nghiệm kèm cấu hình và dữ liệu tham chiếu phù hợp; báo cáo cuối kỳ.

## Tài liệu tham khảo

[1] A. Polok et al., “DiCoW: Diarization-Conditioned Whisper for Target Speaker Automatic Speech Recognition,” arXiv:2501.00114, phiên bản v1, 2024. https://arxiv.org/abs/2501.00114
