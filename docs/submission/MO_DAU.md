# MỞ ĐẦU

## 1. Lý do chọn đề tài

Họp là hình thức làm việc thường xuyên của nhóm sinh viên, nhóm dự án và tổ chức. Sau cuộc họp, người ghi biên bản phải nghe lại bản ghi để xác định ai đã nói gì, nhóm đã thống nhất điều gì và ai nhận việc gì. Với cuộc họp 30 phút có bốn đến năm người, người ghi biên bản thường phải nghe lại phần lớn bản ghi, và những chi tiết như người phụ trách hay thời hạn rất dễ bị bỏ sót. Các mô hình chép lời tự động hiện nay làm tốt với bản ghi một người nói rõ ràng. Với cuộc họp nhiều người, bài toán khó hơn ở hai điểm: phải biết ai nói câu nào, và lời bị lẫn ở những đoạn nói chồng [1]. Ngoài ra, người dùng thường không biết đoạn nào trong bản chép lời đáng tin. Đề tài xây dựng một trợ lý biên bản họp tiếng Việt: hệ thống chép lời theo từng người nói, chỉ ra những đoạn có khả năng sai để người dùng ưu tiên nghe lại, rồi soạn biên bản có dẫn chứng tới lời nói gốc. Người dùng vẫn là người xác nhận cuối cùng; hệ thống giúp rút ngắn thời gian soát chứ không thay thế việc soát.

## 2. Mục tiêu

Đề tài đặt bốn mục tiêu:

- Xây dựng hệ thống phiên âm bản ghi cuộc họp tiếng Việt, gắn nhãn người nói và mốc thời gian cho từng lượt nói, dựa trên mô hình DiCoW (Whisper có điều kiện theo kết quả phân người nói).
- Thiết kế cơ chế đánh dấu lượt nói cần soát, kết hợp tín hiệu từ khâu nhận dạng và khâu phân người nói.
- Tự cài đặt một hệ đối chứng theo hướng cắt đoạn để so sánh với DiCoW trên cùng dữ liệu tiếng Việt.
- Xây dựng sản phẩm web cho phép tải bản ghi, soát sửa, đặt tên người nói, tạo biên bản có dẫn chứng, hỏi đáp và xuất kết quả.

## 3. Đối tượng và phạm vi

Đối tượng là bản ghi cuộc họp tiếng Việt nhiều người nói, xử lý sau khi cuộc họp kết thúc. Phạm vi hướng tới cuộc họp 2–6 người, dài khoảng 3–30 phút, định dạng WAV, MP3 hoặc M4A. Đề tài không nhận dạng thời gian thực, không xác định danh tính thật của người nói và không huấn luyện lại mô hình: các mô hình đã huấn luyện sẵn được dùng làm khối thành phần, phần việc của đề tài là ghép, mở rộng, đánh giá và đưa chúng vào sản phẩm.

## 4. Phương pháp và câu hỏi nghiên cứu

Đề tài kết hợp nghiên cứu lý thuyết (xử lý tín hiệu tiếng nói, nhận dạng tiếng nói, phân người nói và mô hình DiCoW), xây dựng hệ thống và thực nghiệm có đối chứng. Ba câu hỏi nghiên cứu được đặt ra:

- RQ1. Chất lượng phân người nói và phiên âm thay đổi thế nào khi tăng mức nói chồng và nhiễu, ở hướng cắt đoạn và hướng nhận dạng có điều kiện theo người nói?
- RQ2. Lỗi của khâu phân người nói ảnh hưởng bao nhiêu đến kết quả phiên âm theo người nói?
- RQ3. Kết hợp tín hiệu nhận dạng và tín hiệu phân người nói có giúp chọn đúng lượt cần soát hơn chỉ dùng tín hiệu nhận dạng hoặc chọn ngẫu nhiên không?

## 5. Đóng góp

Đề tài mang tính ứng dụng: không đề xuất mô hình mới và không huấn luyện lại mô hình. Đóng góp của đề tài nằm ở việc đưa các mô hình nghiên cứu mới vào một bài toán thực tế của tiếng Việt, đánh giá chúng có đối chứng, và xây dựng sản phẩm hoàn chỉnh:

- Tích hợp và mở rộng mô hình. Đưa DiCoW, một mô hình công bố cuối năm 2024 và được đánh giá chủ yếu trên tiếng Anh, vào bài toán biên bản họp tiếng Việt, kết hợp với bộ phân người nói DiariZen và chạy được trên máy tính cá nhân. Mã nguồn của tác giả được mở rộng để phục vụ việc đánh dấu lượt cần soát và hạn chế lỗi giải mã lặp gặp trên cuộc họp thật.
- Dữ liệu và phương pháp đánh giá. Xây dựng bộ sinh hội thoại tiếng Việt có sẵn đáp án từ kho VIVOS, với nhiều mức nói chồng và nhiễu khác nhau. Tự cài đặt hệ đối chứng theo hướng cắt đoạn, so sánh hai hướng tiếp cận trên cùng dữ liệu, và tách riêng phần lỗi do khâu phân người nói gây ra.
- Cơ chế đánh dấu lượt cần soát. Kết hợp tín hiệu nhận dạng và tín hiệu người nói để chỉ ra lượt có khả năng sai: soát 20% thời lượng do hệ thống chọn giảm tỷ lệ từ còn sai từ 40,1% xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên.
- Sản phẩm. Ứng dụng web cho phép tải bản ghi, soát sửa, đặt tên người nói, tạo biên bản có dẫn chứng tới lượt nói gốc, hỏi đáp và xuất kết quả; được kiểm thử tự động và đóng gói bằng Docker.

## 6. Bố cục báo cáo

Chương 1 trình bày cơ sở lý thuyết, từ tín hiệu tiếng nói, nhận dạng tiếng nói, phân người nói đến mô hình DiCoW và các thước đo. Chương 2 trình bày giải pháp nhận dạng của đề tài: lựa chọn hướng tiếp cận, luồng xử lý, hệ đối chứng và cơ chế đánh dấu lượt cần soát. Chương 3 trình bày thiết kế hệ thống, giao diện, triển khai, kiểm thử và kết quả thực nghiệm. Phần Kết luận tổng kết kết quả, hạn chế và hướng phát triển.
