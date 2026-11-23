# CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI

## 1.1. Lý do chọn đề tài

Họp là hình thức làm việc phổ biến của nhóm sinh viên, nhóm dự án và tổ chức. Sau cuộc họp, người ghi biên bản phải nghe lại bản ghi để xác định ai đã nói gì, nhóm đã thống nhất điều gì và ai nhận việc gì. Với cuộc họp 30 phút có bốn đến năm người, việc nghe lại và ghi chép thường mất nhiều thời gian hơn chính cuộc họp, trong khi các chi tiết quan trọng như người phụ trách hay thời hạn rất dễ bị bỏ sót.

Các dịch vụ chép lời tự động hiện nay hỗ trợ tốt bản ghi một người nói rõ ràng. Họp nhóm khó hơn ở ba điểm. Thứ nhất, nhiều người nói xen kẽ và đôi khi nói chồng lên nhau. Thứ hai, ghi âm thường dùng micro laptop hoặc điện thoại đặt giữa bàn nên có nhiễu và tiếng vọng. Thứ ba, tiếng Việt trong môi trường học tập và công nghệ hay xen thuật ngữ tiếng Anh. Kết quả nhận dạng vì vậy luôn có lỗi, và người dùng không biết nên tin đoạn nào.

Đề tài xây dựng một trợ lý biên bản họp tiếng Việt. Hệ thống trả lời câu hỏi "ai nói, nói gì, lúc nào", chủ động chỉ ra những lượt nói có khả năng sai để người dùng ưu tiên nghe lại, sau đó dùng mô hình ngôn ngữ lớn (LLM) soạn biên bản có trích dẫn nguồn. Người dùng vẫn là người xác nhận cuối cùng; hệ thống giúp rút ngắn thời gian soát thay vì thay thế việc soát.

## 1.2. Mục tiêu đề tài

- Xây dựng hệ thống phiên âm bản ghi cuộc họp tiếng Việt, gắn nhãn người nói và mốc thời gian cho từng lượt nói.
- Thiết kế cơ chế đánh dấu lượt nói cần soát, kèm lý do, kết hợp tín hiệu từ nhận dạng tiếng nói và từ phân người nói. Đây là đóng góp riêng của đề tài.
- Xây dựng website cho phép tải tệp, theo dõi tiến độ, nghe lại, sửa nội dung, đổi tên hoặc gộp người nói và xuất kết quả.
- Mở rộng chức năng tạo biên bản gồm tóm tắt, quyết định, việc cần làm, và hỏi đáp về cuộc họp; mọi ý đều kèm mã lượt nói làm nguồn.
- Đánh giá chất lượng nhận dạng và hiệu quả của cơ chế đánh dấu trên dữ liệu có tham chiếu.

## 1.3. Đối tượng và phạm vi

Đối tượng là bản ghi cuộc họp tiếng Việt nhiều người nói, xử lý sau khi cuộc họp kết thúc. Phạm vi hướng tới cuộc họp 2–6 người, dài khoảng 3–30 phút, định dạng WAV, MP3 hoặc M4A; âm thanh được chuẩn hóa về một kênh, 16 kHz. Mốc 30 phút là phạm vi đánh giá và ngưỡng cảnh báo, không phải giới hạn tải lên.

Đề tài không đặt mục tiêu nhận dạng thời gian thực, nhận diện danh tính thật của người nói, huấn luyện lại mô hình hay quản lý tài khoản nhiều người dùng. Nhãn SPEAKER_XX chỉ phân biệt các giọng trong cùng một bản ghi; tên hiển thị do người dùng đặt.

## 1.4. Phương pháp và câu hỏi nghiên cứu

Đề tài sử dụng mô hình đã huấn luyện sẵn (pretrained) cho phân người nói và nhận dạng tiếng nói, tập trung vào tích hợp, thiết kế tín hiệu tin cậy, xây dựng ứng dụng và đánh giá đối chứng. Ba câu hỏi nghiên cứu được đặt ra:

- **RQ1:** Chất lượng phân người nói và phiên âm thay đổi thế nào khi tăng mức chồng tiếng và nhiễu? Thước đo: DER, WER, cpWER.
- **RQ2:** Lỗi phân người nói ảnh hưởng bao nhiêu đến kết quả phiên âm? So sánh cpWER khi dùng nhãn người nói tham chiếu (oracle) và nhãn dự đoán.
- **RQ3:** Kết hợp tín hiệu nhận dạng và tín hiệu phân người nói có giúp chọn đúng lượt cần soát hơn chỉ dùng tín hiệu nhận dạng hay chọn ngẫu nhiên không? Thước đo: Precision, Recall, F1 và đường rủi ro theo tỷ lệ soát.

Dữ liệu đánh giá gồm hội thoại mô phỏng ghép từ các câu nói đơn lẻ có tham chiếu, cuộc họp tổng hợp bằng giọng đọc TTS theo kịch bản, và một số cuộc họp tiếng Việt thật dùng cho đánh giá không cần đáp án.

## 1.5. Cấu trúc báo cáo

Chương 1 giới thiệu bài toán, mục tiêu, phạm vi và câu hỏi nghiên cứu. Chương 2 trình bày cơ sở lý thuyết về phân người nói, nhận dạng tiếng nói, độ tin cậy, tóm tắt và các thước đo. Chương 3 phân tích và thiết kế hệ thống. Chương 4 mô tả triển khai và kết quả đánh giá. Chương 5 tổng kết kết quả, hạn chế và hướng phát triển.

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ

## 2.1. Phân người nói

Phân người nói (speaker diarization) trả lời câu hỏi "ai nói khi nào": chia bản ghi thành các đoạn và gán mỗi đoạn một nhãn người nói, không cần biết danh tính thật. Kết quả thường lưu ở định dạng RTTM, mỗi dòng gồm thời điểm bắt đầu, thời lượng và nhãn. Khi hai người nói cùng lúc, hai đoạn của hai nhãn chồng lên nhau theo thời gian.

Cách tiếp cận cổ điển gồm ba bước: phát hiện tiếng nói (VAD), trích vector đặc trưng người nói (embedding) cho từng cửa sổ ngắn, rồi phân cụm các vector. ECAPA-TDNN [6] là một mạng trích embedding phổ biến; pyannote.audio [5] kết hợp mô hình phân đoạn thần kinh với embedding và phân cụm, có xử lý chồng tiếng. Hai cấu hình này được dùng làm hệ đối chứng (baseline) của đề tài.

DiariZen [2] theo hướng lai: một mô hình phân người nói đầu-cuối (EEND) cục bộ, xây trên biểu diễn tự giám sát WavLM, dự đoán hoạt động của vài người nói trong từng cửa sổ, sau đó phân cụm embedding để nối nhãn giữa các cửa sổ. Cách này xử lý chồng tiếng tốt hơn phân cụm thuần túy và được nhóm tác giả DiCoW sử dụng làm đầu vào [1]. Đề tài dùng DiariZen làm bộ phân người nói mặc định.

## 2.2. Nhận dạng tiếng nói tiếng Việt

Whisper [3] là mô hình nhận dạng tiếng nói (ASR) dạng mã hóa – giải mã Transformer, huấn luyện trên khoảng 680 nghìn giờ dữ liệu đa ngôn ngữ. Mô hình nhận cửa sổ âm thanh 30 giây và sinh chuỗi token văn bản xen token thời gian. Với âm thanh dài hơn, Whisper giải mã lần lượt từng cửa sổ và dịch cửa sổ theo token thời gian cuối cùng. PhoWhisper [4] là Whisper được tinh chỉnh trên khoảng 844 giờ tiếng Việt nhiều giọng vùng miền, cho kết quả tốt trên dữ liệu đọc và hội thoại một người.

Trong cuộc họp, cách ghép phổ biến là "phân người nói rồi nhận dạng" (cascaded): cắt âm thanh theo đoạn của từng người rồi đưa từng đoạn vào ASR. Cách này có hai điểm yếu. Ở đoạn chồng tiếng, đoạn cắt chứa giọng của cả hai người và ASR không biết phải chép giọng nào. Đồng thời, đoạn cắt ngắn làm mất ngữ cảnh.

DiCoW (Diarization-Conditioned Whisper) [1] giải quyết bằng nhận dạng theo người nói mục tiêu. Với mỗi người nói, DiariZen tạo mặt nạ STNO theo từng khung thời gian, gồm bốn trạng thái: im lặng (S), chỉ người mục tiêu nói (T), chỉ người khác nói (N) và chồng tiếng có người mục tiêu (O). Lớp biến đổi phụ thuộc diarization (FDDT) dùng mặt nạ này điều chỉnh biểu diễn trong bộ mã hóa, để mô hình nhận toàn bộ âm thanh nhưng chỉ chép lời của người mục tiêu. Đề tài dùng checkpoint đa ngôn ngữ DiCoW_v3_MLC của tác giả, chỉ suy luận, không huấn luyện lại. Đây là thay đổi so với đặc tả ban đầu: DiariZen + DiCoW là hệ chính, còn Pyannote/ECAPA + PhoWhisper giữ vai trò đối chứng.

Một lỗi đặc trưng của mô hình dạng Whisper là vòng lặp khi giải mã: mô hình sinh lặp lại một cụm từ hàng trăm lần ở đoạn khó. Đề tài dùng ràng buộc không lặp n-gram khi giải mã và tỷ số nén văn bản để phát hiện lỗi này.

## 2.3. Độ tin cậy và chọn lượt cần soát

Người dùng không thể nghe lại toàn bộ bản ghi, nên hệ thống cần xếp hạng các lượt nói theo khả năng sai và đề xuất một phần để soát. Đề tài tính điểm tin cậy cho mỗi lượt từ các tín hiệu sau, chuẩn hóa về khoảng [0, 1]:

- **Xác suất ASR:** trung bình log-xác suất của các token văn bản do mô hình sinh. Giá trị thấp cho thấy mô hình không chắc chắn.
- **Nghi lặp:** tỷ số nén văn bản. Văn bản lặp nén được nhiều; ngưỡng 2,4 lấy theo Whisper.
- **Chồng tiếng:** tỷ lệ thời gian lượt nói trùng với lượt của người khác.
- **Khớp người nói (STNO):** tỷ lệ thời gian của lượt mà bộ phân người nói xác nhận người đó đang nói (T hoặc O). Nếu DiCoW sinh chữ ở vùng mà mặt nạ báo người mục tiêu im lặng, nhiều khả năng đó là lời của người khác bị lọt sang hoặc lời ảo giác.
- **Thời lượng:** lượt quá ngắn thường khó nhận dạng đúng.

Điểm tin cậy là trung bình có trọng số của các tín hiệu có mặt; tín hiệu không có được bỏ qua, không coi là 0. Hệ thống chọn các lượt điểm thấp nhất cho đến khi đạt ngân sách soát, mặc định 20% tổng thời lượng nói. Lượt nghi lặp hoặc chứa cụm ảo giác đã biết luôn được đánh dấu, kể cả khi vượt ngân sách. Điểm này là heuristic để xếp hạng, không phải xác suất đúng đã hiệu chỉnh. RQ3 so sánh bốn biến thể: chọn ngẫu nhiên, chỉ tín hiệu ASR, không dùng tín hiệu phân người nói, và đầy đủ.

## 2.4. Tóm tắt và trích xuất việc cần làm

Biên bản được tạo bằng LLM qua giao diện HTTP tương thích OpenAI. Đầu vào là transcript đã sửa, mỗi lượt có mã, người nói và thời gian. Đầu ra là JSON có cấu trúc gồm tóm tắt, chủ đề, ý chính, quyết định và việc cần làm (người nhận việc, nội dung, thời hạn). Mỗi mục phải kèm mã lượt nói làm nguồn. Hệ thống kiểm tra mã nguồn có tồn tại, lấy thời gian và người nói từ transcript thay vì tin LLM, và đánh dấu mục dựa trên lượt chưa soát. Kiểm tra mã nguồn chỉ bảo đảm tham chiếu hợp lệ; tính đúng về nghĩa vẫn cần người đọc xác nhận. Chức năng hỏi đáp dùng cùng nguyên tắc và được yêu cầu từ chối khi transcript không đủ dữ kiện.

## 2.5. Thước đo đánh giá

- **WER (Word Error Rate):** tỷ lệ lỗi từ = (thay thế + xóa + chèn) / số từ tham chiếu. Đề tài chuẩn hóa chữ thường, bỏ dấu câu trước khi tính. Càng thấp càng tốt.
- **cpWER (concatenated minimum-permutation WER)** [8]: nối toàn bộ lời của từng người nói, tìm cách ghép nhãn dự đoán với nhãn tham chiếu cho tổng lỗi nhỏ nhất. cpWER phạt cả lỗi nhận dạng lẫn lỗi gán người nói. Đề tài tính bằng MeetEval [7].
- **DER (Diarization Error Rate):** tỷ lệ thời gian bị bỏ sót, báo nhầm tiếng nói hoặc gán nhầm người nói. Chế độ chặt không bỏ vùng chồng tiếng, không dung sai biên; chế độ nới dùng dung sai 0,25 giây và bỏ vùng chồng tiếng.
- **Precision, Recall, F1:** đánh giá tập lượt được đánh dấu so với tập lượt thực sự sai (WER của lượt vượt ngưỡng 0,2, 0,3 hoặc 0,5).
- **Đường rủi ro theo tỷ lệ soát:** với mỗi ngân sách soát, tính tỷ lệ từ tham chiếu vẫn còn lỗi sau khi người dùng sửa hết các lượt được chọn. Diện tích dưới đường (AUC) càng nhỏ thì cơ chế đánh dấu càng tốt.
- **RTF (Real-Time Factor):** thời gian xử lý / thời lượng âm thanh. RTF nhỏ hơn 1 nghĩa là xử lý nhanh hơn thời gian thực.

## 2.6. Công nghệ sử dụng

Lõi xử lý viết bằng Python, dùng PyTorch và Transformers để chạy mô hình. DiCoW chạy trong một môi trường Python riêng, cố định phiên bản mã tác giả, giao tiếp với ứng dụng qua tệp JSON để không lẫn thư viện của hệ đối chứng. Máy chủ API dùng FastAPI với một tiến trình xử lý nền tuần tự và cơ sở dữ liệu SQLite lưu phiên, bản sửa và biên bản. Giao diện dùng Next.js (React, TypeScript), gọi API qua đường dẫn `/api`. Hệ thống đóng gói bằng Docker Compose với hai bản CPU và GPU. Mỗi bước xử lý có bộ nhớ đệm theo nội dung âm thanh và cấu hình, nên chạy lại sẽ tiếp tục từ bước đã xong.

# TÀI LIỆU THAM KHẢO

[1] A. Polok, D. Klement, M. Kocour, J. Han, F. Landini, B. Yusuf, M. Wiesner, S. Khudanpur, J. Černocký, and L. Burget, "DiCoW: Diarization-conditioned Whisper for target speaker automatic speech recognition," arXiv preprint arXiv:2501.00114, 2024.

[2] J. Han, F. Landini, J. Rohdin, A. Silnova, M. Diez, and L. Burget, "Leveraging self-supervised learning for speaker diarization," arXiv preprint arXiv:2409.09408, 2024.

[3] A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, and I. Sutskever, "Robust speech recognition via large-scale weak supervision," in Proc. ICML, 2023, pp. 28492–28518.

[4] T.-T. Le, L. T. Nguyen, and D. Q. Nguyen, "PhoWhisper: Automatic speech recognition for Vietnamese," arXiv preprint arXiv:2406.02555, 2024.

[5] H. Bredin, "pyannote.audio 2.1 speaker diarization pipeline: principle, benchmark, and recipe," in Proc. Interspeech, 2023, pp. 1983–1987.

[6] B. Desplanques, J. Thienpondt, and K. Demuynck, "ECAPA-TDNN: Emphasized channel attention, propagation and aggregation in TDNN based speaker verification," in Proc. Interspeech, 2020, pp. 3830–3834.

[7] T. von Neumann, C. Boeddeker, M. Delcroix, and R. Haeb-Umbach, "MeetEval: A toolkit for computation of word error rates for meeting transcription systems," in Proc. CHiME Workshop, 2023, pp. 27–32.

[8] S. Watanabe et al., "CHiME-6 challenge: Tackling multispeaker speech recognition for unsegmented recordings," arXiv preprint arXiv:2004.09249, 2020.

[9] H. T. Luong and H. Q. Vu, "A non-expert Kaldi recipe for Vietnamese speech recognition system," in Proc. WLSI/OIAF4HLT, 2016, pp. 51–55.
