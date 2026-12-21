# CHƯƠNG 2. GIẢI PHÁP NHẬN DẠNG GIỌNG NÓI

Chương này trình bày giải pháp nhận dạng cho cuộc họp tiếng Việt: hướng tiếp cận được chọn, luồng xử lý, hệ đối chứng, cách đánh dấu lượt cần soát và bước tạo biên bản.

## 2.1. Lựa chọn hướng tiếp cận

Để phiên âm theo người nói, đề tài xây dựng hai hướng và so sánh chúng trên cùng dữ liệu (Hình 2.1).

![Hình 2.1. Hai hướng phiên âm theo người nói được xây dựng trong đề tài](diagrams/10-approaches.png)

Hình 2.1 mô tả hai hướng. Cả hai đều bắt đầu bằng phân người nói. Hướng 1 cắt âm thanh theo nhãn người nói rồi nhận dạng từng đoạn bằng PhoWhisper. Hướng 2 giữ nguyên bản ghi, dựng mặt nạ STNO cho từng người và để DiCoW nghe toàn bộ âm thanh cùng mặt nạ đó.

Bảng 2.1 so sánh hai hướng theo cách xử lý nói chồng, mô hình nhận dạng và mức phụ thuộc vào khâu phân người nói.

Bảng 2.1. So sánh hai hướng tiếp cận

| Tiêu chí | Hướng 1: cắt đoạn | Hướng 2: DiCoW |
|---|---|---|
| Vùng nói chồng | Đoạn cắt chứa hai giọng; bộ nhận dạng không biết chép giọng nào | Mặt nạ cho biết khung nào có người mục tiêu, khung nào là người khác |
| Ngữ cảnh | Đoạn cắt ngắn, mất ngữ cảnh câu trước và sau | Giữ cửa sổ 30 giây và ngữ cảnh văn bản của Whisper |
| Lỗi biên đoạn | Cắt sai biên làm mất hoặc thừa âm tiết | Mô hình vẫn nghe vùng lân cận, ít nhạy với biên |
| Mô hình tiếng Việt | PhoWhisper tinh chỉnh riêng cho tiếng Việt | Checkpoint đa ngôn ngữ, chưa tinh chỉnh riêng cho tiếng Việt |
| Chi phí | Một lần nhận dạng cho mỗi đoạn | Một lần giải mã toàn bản ghi cho mỗi người nói |
| Phụ thuộc phân người nói | Hoàn toàn | Hoàn toàn (bài báo: tcpWER tăng 7–14 điểm khi dùng nhãn dự đoán) |

Hai hướng có điểm mạnh bù trừ nhau: hướng 1 có mô hình tiếng Việt tốt hơn, hướng 2 xử lý nói chồng tốt hơn. Đề tài chọn hướng 2 làm hệ chính vì cuộc họp nhóm thường có nói chồng, và vì DiariZen, bộ phân người nói đi kèm DiCoW, dự đoán được nhiều người cùng nói tại một khung. Hướng 1 được giữ làm hệ đối chứng để trả lời RQ1 và RQ2 bằng số liệu thay vì giả định; kết quả ở Mục 3.7 cho thấy sự bù trừ này trên dữ liệu thử nghiệm.

## 2.2. Luồng xử lý

Luồng xử lý gồm sáu bước (Bảng 2.2). Một bản ghi đi qua các khối theo thứ tự; mỗi khối lưu kết quả vào bộ nhớ đệm theo nội dung âm thanh và cấu hình, nên khi chạy lại, hệ thống tiếp tục từ khối đã xong.

Bảng 2.2. Các khối xử lý

| Bước | Nhiệm vụ | Đầu ra |
|---|---|---|
| 1. Chuẩn hóa âm thanh | Đọc, kiểm tra và chuẩn hóa tệp ghi âm | Âm thanh một kênh 16 kHz |
| 2. Phân người nói | Xác định ai nói lúc nào bằng DiariZen | RTTM: khoảng thời gian của từng người |
| 3. Phiên âm theo người nói | Dựng mặt nạ STNO, chép lời bằng DiCoW cho từng người | Các đoạn lời có mốc thời gian và độ tin cậy |
| 4. Gộp lượt nói | Gộp các đoạn liền nhau thành lượt nói | Lượt có mã, người nói, thời gian, nội dung |
| 5. Đánh dấu lượt cần soát | Tính điểm tin cậy, chọn lượt cần người kiểm tra | Điểm, cờ và lý do cho từng lượt |
| 6. Tạo biên bản | Tạo biên bản bằng LLM (khi được bật) | Quyết định, việc cần làm, tóm tắt kèm mã lượt nguồn |

Bước 1 – Chuẩn hóa âm thanh. Tệp ghi âm được giải mã bằng FFmpeg, trộn về một kênh và lấy mẫu lại về 16 kHz, có lọc chống chồng phổ như đã nêu ở Mục 1.2. Âm lượng cũng được đưa về cùng một mức để các bản ghi to nhỏ khác nhau không ảnh hưởng tới mô hình. Tệp hỏng, im lặng hoặc quá ngắn bị từ chối ngay ở bước này.

Bước 2 – Phân người nói. Đề tài dùng bản đa miền của DiariZen (Mục 1.4.2) vì cuộc họp thường có từ ba đến sáu người, trong khi bản còn lại được huấn luyện chủ yếu trên hội thoại hai người. Kết quả là danh sách khoảng thời gian nói của từng người, lưu dưới dạng RTTM.

Bước 3 – Phiên âm theo người nói. Với mỗi người nói tìm được ở bước 2, hệ thống dựng mặt nạ STNO (Mục 1.5.2) rồi cho DiCoW chép lời trên toàn bộ bản ghi. Để chạy được trên máy tính cá nhân có GPU nhỏ, DiariZen được giải phóng khỏi bộ nhớ trước khi nạp DiCoW và các người nói được xử lý lần lượt. Khi thử trên cuộc họp thật, mô hình đôi khi lặp lại một cụm từ rất nhiều lần, nên em thêm ràng buộc không cho lặp lại chuỗi đã sinh. Ngoài ra, mã của tác giả được bổ sung để trả về xác suất mà mô hình gán cho từng đoạn chép được. Đây là tín hiệu chính cho bước đánh dấu ở Mục 2.4, và việc bổ sung này không làm thay đổi văn bản đầu ra.

Bước 4 – Gộp lượt nói. Các đoạn liền nhau của cùng một người được gộp thành một lượt nói. Trên cuộc họp thật, người nghe hay chen những tiếng đệm ngắn như "ừ", "dạ" vào giữa lời người đang nói, làm lượt chính bị cắt vụn. Vì vậy những tiếng đệm như vậy được tách thành lượt phụ để lượt chính vẫn liền mạch.

## 2.3. Hệ đối chứng cắt đoạn

Hệ đối chứng được em tự cài đặt theo cách phân cụm embedding đã trình bày ở Mục 1.4.1. Silero VAD [8] tìm các đoạn có tiếng nói; mỗi đoạn được cắt thành các cửa sổ ngắn và biến thành embedding giọng nói bằng ECAPA-TDNN. Các embedding được phân cụm phân cấp theo khoảng cách cosine với ngưỡng τ = 0,7, mỗi cụm ứng với một người nói. Ở vùng nói chồng do pyannote [9] phát hiện, người thứ hai được gán theo nhãn của đoạn một giọng gần nhất; nếu không tìm được thì vùng đó được để nguyên thay vì đoán. Cuối cùng, các đoạn của cùng một người được cắt ra và nhận dạng bằng PhoWhisper-medium.

Cấu hình đối chứng thứ hai giữ nguyên các bước trên nhưng thay phần phân người nói bằng pipeline pyannote 3.1 [9]. Cả hai cấu hình trả về kết quả cùng định dạng với hệ chính, nên các bước sau dùng chung được.

## 2.4. Đánh dấu lượt cần soát

### 2.4.1. Tín hiệu tin cậy

Mỗi đoạn lời được gán một số tín hiệu cho biết mức đáng tin của nó. Mỗi tín hiệu được đưa về khoảng từ 0 đến 1, giá trị càng cao càng đáng tin:

- Xác suất nhận dạng: mức chắc chắn trung bình của mô hình khi sinh các từ trong đoạn.
- Nghi lặp: dựa trên tỷ số nén văn bản (Mục 1.3); đoạn có tỷ số nén vượt 2,4 nhiều khả năng bị lặp.
- Xác suất có tiếng nói: mức chắc chắn rằng đoạn đó thực sự có người nói, khi mô hình cung cấp.
- Nói chồng: đoạn càng chồng nhiều với lời người khác thì điểm càng thấp.
- Khớp người nói: ở hệ đối chứng, tín hiệu này lấy từ biên phân cụm (Mục 1.4.1). DiCoW không có biên phân cụm, nên em đề xuất dùng tỷ lệ thời gian của đoạn mà mặt nạ STNO xác nhận người đó đang nói. Nếu DiCoW sinh chữ ở chỗ mặt nạ báo người đó im lặng, nhiều khả năng đó là lời người khác bị lọt sang hoặc chữ bịa.
- Thời lượng: lượt quá ngắn thường khó nhận dạng đúng.

### 2.4.2. Điểm tin cậy và chọn lượt

Tín hiệu của một lượt là trung bình của các đoạn trong lượt, có trọng số theo thời lượng đoạn. Điểm tin cậy của lượt là trung bình có trọng số trên tập A các tín hiệu có mặt; tín hiệu không có được bỏ qua thay vì coi là 0:

$$q = \frac{\sum_{i \in A} w_i\, s_i}{\sum_{i \in A} w_i}$$ (2-1)

Trọng số mặc định của từng tín hiệu cho ở Bảng 2.3; tín hiệu nhận dạng và tín hiệu nói chồng có trọng số lớn nhất vì liên quan trực tiếp nhất tới lỗi.

Bảng 2.3. Trọng số mặc định của các tín hiệu

| Tín hiệu | asr | ovl | spk | rep | dur | speech |
|---|---|---|---|---|---|---|
| Trọng số w_i | 0,30 | 0,25 | 0,15 | 0,10 | 0,10 | 0,10 |

Người soát thường không có thời gian nghe lại cả cuộc họp, nên hệ thống chỉ chọn các lượt có điểm thấp nhất sao cho tổng thời lượng không quá 20% thời lượng nói. Riêng các lượt nghi lặp và các lượt chứa câu ảo giác quen thuộc của Whisper, như "cảm ơn các bạn đã xem", luôn được đánh dấu. Mỗi lượt được đánh dấu kèm lý do để người dùng biết vì sao cần nghe lại, ví dụ xác suất thấp, nói chồng hay đoạn quá ngắn. Điểm q là heuristic để xếp hạng, không phải xác suất đúng đã hiệu chỉnh.

Để trả lời RQ3, bước đánh dấu có bốn biến thể: chọn ngẫu nhiên; chỉ tín hiệu nhận dạng (w_asr = 1); không dùng tín hiệu người nói (bỏ ovl và spk); và đầy đủ. Kết quả so sánh ở Mục 3.8.

## 2.5. Tạo biên bản có dẫn chứng

Bước tạo biên bản gửi bản chép lời đã hợp nhất bản sửa tới LLM qua giao diện HTTP tương thích OpenAI. Mỗi lượt được gửi kèm mã, người nói và thời gian. LLM phải trả về JSON có cấu trúc gồm tóm tắt, quyết định và việc cần làm (nội dung, người làm, hạn chót), mỗi mục kèm danh sách mã lượt nguồn. Hệ thống kiểm tra mã nguồn có tồn tại trong bản chép lời, lấy mốc thời gian và người nói từ bản chép lời thay vì tin LLM, và gắn nhãn "nguồn chưa rõ" cho mục dựa trên lượt bị đánh dấu nhưng chưa soát. Người làm hoặc hạn chót không được nêu trong cuộc họp được để trống. Có ba mẫu biên bản (họp dự án, standup, họp khách hàng). Kiểm tra mã nguồn chỉ bảo đảm tham chiếu hợp lệ; nội dung có được nguồn hỗ trợ về nghĩa hay không vẫn cần người đọc xác nhận, và đây chính là lý do sản phẩm đặt bước soát trước bước chốt biên bản.
