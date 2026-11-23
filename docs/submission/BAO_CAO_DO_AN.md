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

# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Bài toán và phạm vi hệ thống

Hệ thống Trợ lý biên bản họp hỗ trợ chuyển bản ghi cuộc họp tiếng Việt thành bản chép lời có nhãn người nói và mốc thời gian. Bên cạnh nhận dạng, hệ thống đánh dấu các lượt nói cần kiểm tra để người sử dụng ưu tiên nghe lại, sửa nội dung và xuất kết quả. Mục tiêu của thiết kế là kết nối xử lý tự động với bước soát của con người, đồng thời giữ được kết quả gốc để đối chiếu.

Đầu vào là tệp WAV, MP3 hoặc M4A. Phạm vi đề tài hướng tới cuộc họp 2–6 người nói, khoảng 3–30 phút, xử lý sau khi đã có bản ghi. Âm thanh được chuẩn hóa về mono 16 kHz trước khi nhận dạng. Nhãn SPEAKER_XX biểu diễn các giọng nói phân biệt được trong bản ghi; tên hiển thị do người dùng đặt không phải kết quả nhận diện danh tính thật.

Hệ chính sử dụng DiariZen kết hợp DiCoW; hệ đối chứng sử dụng Pyannote hoặc ECAPA-TDNN kết hợp PhoWhisper. Chức năng tóm tắt, trích quyết định và việc cần làm bằng mô hình ngôn ngữ lớn (LLM) được thiết kế như phần mở rộng theo mô tả đăng ký. Transcript vẫn được xem, sửa và xuất khi không sử dụng LLM.

Hai nhóm tác nhân được xác định theo công việc: người sử dụng làm việc với ghi âm và kết quả trên website; người thực hiện nghiên cứu chuẩn bị dữ liệu và chạy đánh giá bằng công cụ dòng lệnh. Một thành viên có thể đảm nhiệm cả hai vai trò. Phiên bản demo hiện tại không có tài khoản hoặc cơ chế phân quyền tương ứng với các vai trò này.

Phạm vi thiết kế không bao gồm nhận dạng thời gian thực, nhận diện danh tính thật, huấn luyện lại mô hình hoặc quản lý nhiều tổ chức. Các chức năng hỏi đáp và đề xuất sửa tự động có trong mã nguồn mở rộng được tách khỏi luồng phân tích chính để giữ trọng tâm vào phân người nói, phiên âm và đánh dấu đoạn cần soát.

## 3.2. Phân tích yêu cầu

### 3.2.1. Yêu cầu chức năng

Bảng 3.1 trình bày các yêu cầu theo nhóm hành vi. ID YC được dùng trong chương để truy vết từ nhu cầu đến ca sử dụng và tiêu chí kiểm tra; chức năng tóm tắt được phân biệt với các chức năng cốt lõi.

Bảng 3.1. Yêu cầu chức năng của hệ thống

| ID | Yêu cầu | Điều kiện đáp ứng |
|---|---|---|
| YC01 | Tiếp nhận ghi âm và theo dõi xử lý | Nhận tệp hợp lệ; cấp mã phiên; hiển thị trạng thái, tiến trình hoặc lỗi |
| YC02 | Phân người nói và phiên âm | Kết quả có nội dung, nhãn người nói và thời gian từng lượt |
| YC03 | Đánh dấu đoạn cần soát | Có điểm heuristic, cờ và lý do để hỗ trợ ưu tiên nghe lại |
| YC04 | Nghe và soát sửa | Lưu được nội dung sửa, trạng thái đã soát và thông tin người nói; giữ kết quả gốc |
| YC05 | Tạo tóm tắt và việc cần làm, thuộc phần mở rộng | Khi bật LLM, sinh kết quả có mã lượt nguồn và phiên bản transcript tương ứng |
| YC06 | Xuất kết quả | Markdown, SRT và PDF phản ánh bản đã sửa theo nội dung phù hợp từng định dạng |
| YC07 | Chuẩn bị dữ liệu nghiên cứu | Có dữ liệu, tham chiếu, nguồn gốc và cấu hình tạo dữ liệu |
| YC08 | Đánh giá hệ thống | Tính thước đo theo bộ tham chiếu, cấu hình và quy ước chấm xác định |

### 3.2.2. Yêu cầu phi chức năng

Bảng 3.2. Yêu cầu phi chức năng và cách kiểm chứng

| Nhóm | Yêu cầu thiết kế | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | Mục tiêu RTF không quá 2 trên T4; GPU không quá 15 GB | Đo trên phần cứng và dữ liệu công bố, ghi cấu hình; đây là mục tiêu, chưa phải kết quả đạt được |
| Khả năng sử dụng | Đọc được người nói, thời gian, cờ và lý do; nghe lại trước khi sửa | Thực hiện kịch bản soát một đoạn và xuất bản sửa |
| Bền vững dữ liệu | Trạng thái và bản sửa được lưu; kết quả gốc được tách riêng | Khởi động lại ứng dụng, đọc lại phiên và đối chiếu artifact |
| Nhất quán | Phát hiện cập nhật dựa trên phiên bản cũ; nhận biết tóm tắt lỗi thời | Gửi hai bản sửa cùng phiên bản; sửa transcript sau khi tạo tóm tắt |
| Tái lập | Ghi cấu hình, phiên bản mô hình và nguồn dữ liệu; tách tập hiệu chỉnh với tập kiểm tra | Đối chiếu manifest và kết quả chạy; kiểm tra cách chia dữ liệu |
| Bảo trì | Pipeline có thể chạy bằng CLI và được gọi qua API | Kiểm tra cùng hợp đồng dữ liệu ở pipeline, API và lớp xuất |

API giới hạn một tệp upload ở mức 200 MiB và kiểm tra đuôi tệp, kích thước rỗng. Nội dung âm thanh tiếp tục được kiểm tra khi tiền xử lý. Mốc 30 phút là phạm vi nghiên cứu và mốc cảnh báo cấu hình, không được coi là giới hạn upload cứng đã được API thực thi. Việc tách hai loại ràng buộc giúp giao diện thông báo đúng nguyên nhân khi tiếp nhận hoặc xử lý thất bại.

## 3.3. Mô hình ca sử dụng

Hình 3.1 thể hiện sáu ca sử dụng ở mức mục tiêu của tác nhân. Phân người nói, nhận dạng và tính độ tin cậy là các bước nội bộ của xử lý ghi âm. Người sử dụng không cần gọi riêng từng mô hình. UC03 thể hiện phần mở rộng LLM, còn UC05 và UC06 thuộc công cụ phục vụ nghiên cứu.

![Hình 3.1. Biểu đồ ca sử dụng tổng quát](diagrams/01-use-case.png)

### 3.3.1. UC01 — Tải ghi âm và theo dõi xử lý

Tác nhân chính là người sử dụng. Mục tiêu là gửi một bản ghi để nhận bản chép lời có người nói, thời gian và cờ cần soát. Tiền điều kiện là ứng dụng hoạt động và môi trường inference được chuẩn bị; hệ thống không yêu cầu người dùng đăng nhập trong phạm vi demo.

- Bước 1: Người sử dụng chọn tệp ghi âm; giao diện gửi tệp đến API.
- Bước 2: API kiểm tra điều kiện upload, lưu tệp và tạo phiên có trạng thái queued; trả mã phiên cho giao diện.
- Bước 3: Worker nhận phiên, chuyển sang running và thực hiện tiền xử lý, phân người nói, phiên âm, gộp lượt và tính cờ cần soát.
- Bước 4: Giao diện đọc trạng thái trong thời gian xử lý. Khi kết quả sẵn sàng, hệ thống hiển thị transcript để soát.

Nếu sai định dạng, rỗng hoặc vượt kích thước, yêu cầu bị từ chối với lý do phù hợp. Nếu nội dung audio hỏng hoặc inference gặp lỗi sau khi đã tạo phiên, phiên chuyển failed và lưu thông báo lỗi. Người sử dụng có thể thử lại phiên failed sau khi nguyên nhân được khắc phục. Hậu điều kiện thành công là kết quả gốc được lưu và có thể mở để kiểm tra; thành công về xử lý không đồng nghĩa nội dung nhận dạng đã đúng hoàn toàn.

### 3.3.2. UC02 — Xem, nghe và soát sửa transcript

Tác nhân chính là người sử dụng. Tiền điều kiện là phiên đã có kết quả nhận dạng. Mục tiêu là kiểm tra nội dung, đặc biệt các đoạn được gắn cờ, và lưu bản sửa có thể dùng lại khi xuất hoặc tạo biên bản.

- Bước 1: Mở kết quả của phiên, xem nhãn người nói, thời gian, nội dung và các lý do cần soát.
- Bước 2: Chọn lượt nói và nghe đoạn ghi âm tương ứng; có thể kiểm tra cả lượt chưa bị đánh dấu.
- Bước 3: Sửa văn bản, đổi tên hiển thị, gán lại nhãn người nói hợp lệ hoặc xác nhận lượt đã được soát.
- Bước 4: Giao diện gửi bản sửa cùng phiên bản nội dung đang xem. Backend kiểm tra và lưu các thay đổi, tăng revision rồi trả kết quả hợp nhất.

Nếu phiên bản gửi lên đã cũ, hệ thống báo xung đột và yêu cầu tải lại trước khi sửa tiếp. Nếu nhãn người nói không tồn tại trong kết quả gốc hoặc dữ liệu sửa không hợp lệ, yêu cầu bị từ chối. Bản gốc được giữ riêng; kết quả hiển thị được ghép từ bản gốc và các thay đổi trong SQLite. Chỉ xác nhận đã soát được phân biệt với thay đổi nội dung, để không làm tóm tắt đang phù hợp trở thành lỗi thời một cách không cần thiết.

### 3.3.3. UC03 — Tạo tóm tắt và việc cần làm

Tác nhân chính là người sử dụng; dịch vụ LLM hỗ trợ xử lý. Tiền điều kiện là phiên có transcript, LLM đã bật và được cấu hình, đồng thời phiên không đang chạy một công việc khác. Mục tiêu là tạo biên bản dựa trên bản chép lời hiện hành.

- Bước 1: Người sử dụng yêu cầu tạo hoặc tạo lại tóm tắt; API đưa công việc loại summary vào hàng chờ.
- Bước 2: Worker đọc transcript đã hợp nhất với các bản sửa và ghi nhận revision nguồn.
- Bước 3: Bộ tóm tắt gửi nội dung cùng mã lượt nói tới LLM để trích ý chính, quyết định và công việc.
- Bước 4: Hệ thống kiểm tra cấu trúc kết quả và mã lượt nguồn, lưu biên bản kèm summary_revision; giao diện đọc và hiển thị kết quả.

Người phụ trách hoặc thời hạn chưa được nêu phải được thể hiện là chưa rõ, thay vì tự bổ sung như một thông tin chắc chắn. Nếu cấu hình LLM thiếu, yêu cầu không được tiếp nhận. Nếu lỗi provider hoặc dữ liệu đầu ra không hợp lệ, hệ thống báo lỗi và giữ transcript. Nếu transcript đổi trong khi tạo tóm tắt, revision nguồn cho phép nhận biết kết quả cần cập nhật. Kiểm tra mã nguồn bảo đảm tham chiếu tồn tại, còn tính đúng về nghĩa cần được người sử dụng kiểm tra.

Ngoài thao tác chủ động này, pipeline có thể tạo tóm tắt ban đầu khi LLM được bật. Luồng tạo lại được tách riêng vì nó phải dùng nội dung đã sửa thay cho bản nhận dạng ban đầu.

### 3.3.4. UC04 — Xuất kết quả

Tác nhân chính là người sử dụng; tiền điều kiện là có kết quả nhận dạng. Người dùng chọn định dạng, API lấy kết quả đã hợp nhất với bản sửa và trả tệp tải xuống. Markdown và PDF trình bày transcript, cùng tóm tắt và công việc khi có kết quả phù hợp; SRT trình bày các đoạn phụ đề theo thời gian và nhãn người nói.

Nếu tóm tắt đã lỗi thời, Markdown/PDF có cảnh báo và không trình bày phần tóm tắt cũ như kết quả hiện hành. Nếu định dạng không được hỗ trợ hoặc kết quả chưa sẵn sàng, hệ thống trả thông báo phù hợp. Hậu điều kiện là nội dung xuất phản ánh bản sửa đã lưu, không chỉ đầu ra thô của mô hình.

### 3.3.5. UC05 — Chuẩn bị dữ liệu đánh giá

Tác nhân là người thực hiện nghiên cứu. Đầu vào gồm clip tiếng nói hoặc bản ghi có thông tin nguồn và quyền sử dụng phù hợp. Tác nhân chuẩn bị lời và nhãn người nói tham chiếu, sinh hội thoại theo cấu hình, kiểm tra âm thanh và nhãn, rồi chia tập phát triển với tập kiểm tra. Các điều kiện mô phỏng thay đổi chồng lấn và nhiễu nhưng giữ được thông tin đối chiếu giữa các cấu hình.

Kết quả gồm tệp audio, nhãn tham chiếu và metadata nguồn, seed, điều kiện tạo. Dữ liệu có nhãn tự động chưa được nghe soát phải giữ trạng thái đó, không được trình bày như nhãn chuẩn đã xác nhận. Dữ liệu thiếu tham chiếu phù hợp không được dùng để tính các thước đo yêu cầu nhãn đó.

### 3.3.6. UC06 — Đánh giá hệ thống

Tác nhân là người thực hiện nghiên cứu. Tiền điều kiện là có đầu ra dự đoán và bộ tham chiếu tương ứng. Tác nhân chọn cấu hình, chạy hệ chính hoặc đối chứng, tính thước đo và tổng hợp theo điều kiện dữ liệu. DER đánh giá phân người nói; WER/cpWER đánh giá phiên âm; Precision, Recall, F1 và mức lỗi theo tỷ lệ soát đánh giá cơ chế đánh dấu.

Đầu ra là bảng kết quả gắn với dữ liệu, phiên bản cấu hình và quy ước chấm. Mục tiêu thiết kế là cho phép phân tích ảnh hưởng của nhiễu/chồng lấn, ảnh hưởng lỗi phân người nói lên ASR và hiệu quả kết hợp tín hiệu độ tin cậy. Việc so sánh được thực hiện trên cùng dữ liệu, có phân biệt tín hiệu khả dụng của mỗi hệ.

## 3.4. Quy trình nghiệp vụ

Hình 3.2 mô tả hành trình từ tải ghi âm đến xuất kết quả. Kiểm tra tệp và lỗi xử lý được đặt ở các nhánh riêng. Phần tạo biên bản là một lựa chọn sau bước soát sửa, vì kết quả nhận dạng vẫn có thể sử dụng độc lập với LLM.

![Hình 3.2. Biểu đồ hoạt động của quy trình sử dụng](diagrams/02-activity.png)

Sau khi có transcript, người sử dụng xem các đoạn được đánh dấu và nghe lại trước khi sửa. Việc đánh dấu nhằm phân bổ sự chú ý, không khóa quyền sửa các đoạn khác. Khi đã lưu bản sửa, người dùng có thể xuất ngay hoặc yêu cầu tạo lại biên bản. Nếu tóm tắt thất bại, dữ liệu nhận dạng và bản sửa vẫn phục vụ quá trình soát và xuất. Các thao tác thử lại bắt đầu một lần xử lý phù hợp với trạng thái phiên, không tự tạo vòng lặp gọi mô hình không giới hạn.

## 3.5. Thiết kế kiến trúc tổng thể

Hình 3.3 phân chia ứng dụng thành giao diện, API, xử lý nền và lưu trữ. Đây là kiến trúc logic: worker là thread trong backend; khối xử lý nền không biểu diễn một dịch vụ triển khai độc lập.

![Hình 3.3. Kiến trúc tổng thể của ứng dụng](diagrams/03-components.png)

Giao diện Next.js tiếp nhận thao tác và hiển thị trạng thái, transcript, bản sửa và biên bản. FastAPI là điểm truy cập dữ liệu và chức năng của website: nhận tệp, trả trạng thái/kết quả, lưu chỉnh sửa và xuất tệp. Tách yêu cầu upload khỏi inference giúp trình duyệt nhận mã phiên sớm và tiếp tục theo dõi công việc nền.

JobWorker lấy phiên queued trong SQLite theo thứ tự tạo và thực hiện tuần tự. Pipeline đảm nhiệm các bước nhận dạng và đánh dấu; công việc summary chỉ thực hiện tóm tắt từ transcript đã sửa. Chọn một worker phù hợp với demo có tài nguyên suy luận hạn chế. File lock bảo đảm quyền chạy worker theo thư mục lưu trữ; thiết kế hiện tại chưa đặt mục tiêu điều phối nhiều worker phân tán.

SQLite lưu trạng thái, phiên bản và các thay đổi có cấu trúc. Kho tệp lưu ghi âm và đầu ra nhận dạng gốc. Cách tách này giữ được dữ liệu đối chiếu mà không đưa toàn bộ transcript vào một mô hình bảng mới. Dịch vụ LLM chỉ tham gia khi chức năng mở rộng được bật. Công cụ CLI sử dụng lại pipeline cho nghiên cứu, nên quá trình đánh giá không phụ thuộc vào thao tác trên website.

Bảng 3.3. Trách nhiệm và đầu ra của các khối xử lý

| Khối | Trách nhiệm | Đầu ra chính |
|---|---|---|
| M1 | Đọc và chuẩn hóa âm thanh | Audio mono 16 kHz và thông tin nguồn |
| M2–M3 | Phân người nói và phiên âm bằng engine được cấu hình | Phân đoạn, lời nhận dạng và tín hiệu khả dụng |
| M4 | Gộp, tổ chức các đoạn thành lượt nói | Lượt có ID, thời gian, người nói, nội dung |
| M5 | Tổng hợp độ tin cậy, chọn lượt cần soát | Điểm, cờ, lý do và tỷ lệ soát thực tế |
| M6 | Tạo tóm tắt và công việc khi bật LLM | Biên bản có tham chiếu tới lượt nguồn |

M2–M3 được nhóm ở mức trách nhiệm vì hệ DiCoW sử dụng thông tin phân người nói để điều kiện hóa nhận dạng. Thiết kế không áp đặt việc cắt audio giống nhau cho hệ chính và hệ đối chứng. Sự khác nhau về engine được giữ trong cấu hình và hợp đồng đầu ra, giúp phần website sử dụng kết quả thống nhất.

## 3.6. Mô hình lớp phân tích

Mô hình lớp phân tích thể hiện những đối tượng nghiệp vụ hệ thống quản lý và quan hệ của chúng. Hình 3.4 gồm năm đối tượng: phiên xử lý, bản chép lời, lượt nói, biên bản và việc cần làm. Các lớp được dùng để giải thích dữ liệu và hành vi; chúng không bắt buộc ánh xạ một-một với bảng SQLite.

![Hình 3.4. Mô hình lớp ở mức phân tích](diagrams/04-domain.png)

Phiên xử lý định danh một yêu cầu và theo dõi trạng thái của yêu cầu đó. Quan hệ với bản chép lời có số lượng 0..1: phiên đang chờ hoặc lỗi có thể chưa tạo được transcript. Bản chép lời mô tả nội dung của bản ghi và gồm các lượt nói; số lượng 0..* cho phép biểu diễn kết quả không có lượt được nhận dạng. Từ bản chép lời có thể tạo một biên bản hiện hành; biên bản có thể có nhiều công việc hoặc không trích được công việc nào.

Ví dụ, khi tải “Họp nhóm.wav”, hệ thống tạo một phiên xử lý. Kết quả có lượt “[00:12–00:18] SPEAKER_00: Việt làm phần giao diện”. Khi tạo biên bản, hệ thống có thể trích công việc “Việt làm phần giao diện” và giữ mã lượt nói này làm nguồn. Bản chép lời là toàn bộ nội dung, lượt nói là một phần của nội dung, còn công việc là thông tin được trích ra từ nội dung đó.

Bảng 3.4. Ý nghĩa và ánh xạ của các đối tượng nghiệp vụ

| Đối tượng | Dữ liệu quan trọng | Biểu diễn trong triển khai |
|---|---|---|
| Phiên xử lý | ID, tệp nguồn, trạng thái, phiên bản | Metadata của JobStore và bảng jobs |
| Bản chép lời | Thời lượng, số người nói, danh sách lượt | TranscriptDocument, MeetingMinutes và JSON |
| Lượt nói | ID, bắt đầu/kết thúc, người nói, nội dung, cờ | Turn và dữ liệu JSON; bản sửa trong SQLite |
| Biên bản | Ý tóm tắt, quyết định, phiên bản nguồn | Cấu trúc kết quả tóm tắt và summary_json |
| Việc cần làm | Nội dung, người phụ trách, thời hạn, nguồn | Các phần tử action_items trong biên bản |

Người phụ trách và thời hạn của công việc có thể thiếu. Nhãn người nói trên lượt không tự khẳng định danh tính thật. Lớp Lượt nói tồn tại trong mô hình phân tích dù cơ sở dữ liệu hiện tại không có bảng turns; đây là sự khác biệt về mức mô tả giữa mô hình nghiệp vụ và thiết kế lưu trữ.

## 3.7. Thiết kế tương tác

### 3.7.1. Tiếp nhận và xử lý ghi âm

Hình 3.5 mô tả luồng thành công với bốn thành phần: giao diện, API, kho dữ liệu và worker/pipeline. Kho dữ liệu trong biểu đồ tuần tự gom SQLite và kho tệp để tập trung vào thứ tự trao đổi; cách tách lưu trữ đã thể hiện ở Hình 3.3.

![Hình 3.5. Biểu đồ tuần tự tải và xử lý ghi âm](diagrams/05-sequence-processing.png)

Sau khi API lưu tệp và phiên chờ, giao diện nhận mã phiên. Hai hoạt động diễn ra đồng thời: worker thực hiện nhận dạng và ghi kết quả; giao diện đọc tiến trình qua API. Khi nhận dạng hoàn thành, API lấy kết quả gốc và các thay đổi đã lưu để trả một kết quả thống nhất. Bước tóm tắt ban đầu nếu bật là chi tiết tùy cấu hình bên trong pipeline; không làm thay đổi hợp đồng nhận mã phiên và theo dõi trạng thái.

### 3.7.2. Soát sửa và kiểm tra phiên bản

Hình 3.6 tách riêng luồng lưu chỉnh sửa. Giao diện gửi nội dung và expected_revision; backend so sánh với revision hiện có trong giao dịch cập nhật. Hai nhánh biểu diễn chấp nhận bản sửa và từ chối cập nhật dựa trên nội dung cũ.

![Hình 3.6. Biểu đồ tuần tự soát sửa bản chép lời](diagrams/06-sequence-review.png)

Ví dụ, hai yêu cầu cùng đọc revision 4. Yêu cầu đầu lưu thành công và đưa phiên lên revision 5; yêu cầu thứ hai vẫn gửi 4 phải nhận xung đột thay vì ghi đè âm thầm. Sau khi tải lại, người sử dụng so sánh nội dung mới trước khi sửa tiếp. API hiện cho phép thiếu expected_revision, nhưng luồng giao diện gửi trường này để áp dụng kiểm tra xung đột.

### 3.7.3. Tạo lại biên bản từ bản đã sửa

Hình 3.7 mô tả công việc tóm tắt riêng. API tiếp nhận yêu cầu và trả phản hồi trước khi worker gọi LLM. Worker lấy transcript hiện hành cùng revision, kiểm tra dữ liệu trả về và lưu biên bản gắn với phiên bản nguồn.

![Hình 3.7. Biểu đồ tuần tự tạo lại biên bản](diagrams/07-sequence-summary.png)

Nếu biên bản được tạo từ revision 5 nhưng transcript đã chuyển sang revision 6, kết quả tóm tắt phải được nhận biết là lỗi thời. Cơ chế này vẫn hữu ích khi thay đổi xảy ra trong thời gian LLM đang trả lời. Các lỗi provider hoặc đầu ra sai cấu trúc không được thể hiện thành nhiều nhánh trong hình; chúng được xử lý theo đặc tả UC03 và trạng thái lỗi của công việc.

## 3.8. Thiết kế dữ liệu và lưu trữ

### 3.8.1. Mô hình lưu trữ

Hình 3.8 thể hiện bốn bảng trực tiếp phục vụ luồng xử lý và soát sửa. Các cột chỉ giữ phần cần giải thích trên sơ đồ; nhóm cột bổ sung được mô tả trong từ điển dữ liệu. Quan hệ job_id do ứng dụng quản lý: DDL hiện tại không khai báo FOREIGN KEY hoặc xóa dây chuyền.

![Hình 3.8. Mô hình dữ liệu lưu trữ phục vụ luồng chính](diagrams/08-data.png)

Tệp minutes.json giữ đầu ra gốc của pipeline. Khi đọc kết quả, JobStore hợp nhất bản gốc với edits, speaker_assignments, speakers và phần tóm tắt mới trong jobs. Do đó, thao tác soát không ghi đè trực tiếp lên nội dung nhận dạng gốc. turn_id trong các bảng sửa trỏ đến lượt nói trong JSON, không trỏ đến một bảng turns trong SQLite.

### 3.8.2. Từ điển dữ liệu phục vụ luồng chính

Bảng 3.5. Các nhóm thuộc tính của bảng jobs

| Thuộc tính | Kiểu lưu trữ | Ý nghĩa |
|---|---|---|
| id | TEXT, khóa chính | Định danh duy nhất của phiên |
| filename, source | TEXT | Tên tệp và đường dẫn ghi âm |
| status, stage, kind | TEXT | Trạng thái, bước xử lý và loại pipeline/summary |
| progress, error | REAL; TEXT có thể thiếu | Mức tiến trình và thông báo lỗi |
| created, started, finished | REAL; hai mốc sau có thể thiếu | Thời điểm tạo, bắt đầu và kết thúc xử lý |
| revision | INTEGER | Phiên bản nội dung hiện hành |
| summary_revision | INTEGER có thể thiếu | Phiên bản transcript đã dùng để tạo tóm tắt |
| summary_json, summary_error, summary_template | TEXT có thể thiếu | Biên bản, lỗi tóm tắt và mẫu tóm tắt |
| title, participants, duration | TEXT; TEXT JSON; REAL | Tiêu đề, danh sách người tham gia nhập vào và thời lượng; có thể thiếu |
| finalized_revision, action_state | INTEGER; TEXT JSON | Phiên bản được chốt và thay đổi trạng thái công việc; có thể thiếu |

Bảng 3.6. Cấu trúc các bảng lưu bản sửa

| Bảng | Khóa chính | Thuộc tính còn lại và ý nghĩa |
|---|---|---|
| edits | (job_id, turn_id) | text là nội dung sửa có thể thiếu; reviewed biểu diễn đã soát |
| speaker_assignments | (job_id, turn_id) | speaker là nhãn được gán lại cho lượt |
| speakers | (job_id, speaker) | name là tên hiển thị do người dùng đặt |

Hai bảng phụ hỗ trợ các chức năng khác của triển khai. edit_events gồm id, job_id, revision, kind, created và changes để lưu lịch sử chỉnh sửa. ask_answers gồm id, job_id, revision, created, request_key và payload để lưu kết quả hỏi đáp; có ràng buộc duy nhất trên (job_id, request_key). Bảng hỏi đáp không mở rộng phạm vi ca sử dụng của chương này.

Các trường JSON ở trên là nội dung tuần tự hóa trong cột TEXT của SQLite, không phải kiểu cột JSON độc lập. Bảng speakers có thể chưa có bản ghi khi người dùng chưa đặt tên; gán người nói dựa trên nhãn trong kết quả gốc không đòi hỏi phải có tên hiển thị.

### 3.8.3. Dữ liệu lưu dạng tệp

Bảng 3.7. Dữ liệu gốc và artifact của phiên

| Nhóm tệp | Nội dung | Vai trò |
|---|---|---|
| audio.wav, audio.mp3 hoặc audio.m4a | Ghi âm đã tải lên | Đầu vào nhận dạng và nguồn để nghe lại |
| transcript.json, minutes.json | Kết quả nhận dạng và bản gốc tổ chức theo lượt | Đối chiếu với bản sửa và dựng kết quả hiển thị |
| diarization.rttm | Phân đoạn người nói | Đánh giá phân người nói và đối chiếu thời gian |
| run.json, summary_status.json | Thông tin lần chạy, trạng thái tóm tắt | Truy vết cấu hình và phân biệt lỗi của các bước |

Các artifact riêng của DiCoW và cache trung gian được quản lý trong khối pipeline. Chúng hỗ trợ tái lập và tối ưu chạy lại, không phải các thực thể nghiệp vụ mới cần thêm vào mô hình lớp hoặc ERD chính.

## 3.9. Quy tắc xử lý và tính nhất quán

### 3.9.1. Trạng thái công việc

Bảng 3.8. Trạng thái và chuyển tiếp chính

| Trạng thái | Ý nghĩa | Chuyển tiếp |
|---|---|---|
| queued | Đã tiếp nhận, chờ worker | running khi được nhận xử lý |
| running | Đang thực hiện pipeline hoặc tóm tắt | complete khi hoàn tất; failed khi lỗi |
| complete | Công việc kết thúc thành công | queued khi yêu cầu tạo lại biên bản hợp lệ |
| failed | Công việc lỗi, có thông báo | queued khi thử lại hoặc yêu cầu tạo lại biên bản nếu đã có kết quả phù hợp |

status biểu diễn vòng đời của công việc; stage và progress biểu diễn mức tiến triển bên trong. Khi worker khởi động lại, các phiên running được đưa về queued để có thể tiếp tục xử lý. Retry giữ loại công việc của phiên; việc sử dụng lại cache phụ thuộc dữ liệu, cấu hình và artifact hợp lệ.

complete không phải xác nhận độ đúng của transcript. Tóm tắt ban đầu có thể ghi lỗi riêng trong khi kết quả nhận dạng vẫn được giữ và phiên hoàn tất. Giao diện cần phân biệt lỗi xử lý chính, lỗi tóm tắt và trạng thái tóm tắt lỗi thời.

### 3.9.2. Điểm tin cậy và ngân sách soát

Điểm heuristic được tổng hợp từ các tín hiệu khả dụng: tín hiệu ASR khi engine cung cấp, dấu hiệu không có tiếng nói, lặp văn bản, chồng lấn, độ phân biệt người nói và thời lượng. Tín hiệu thiếu được loại khỏi phép tổng hợp và trọng số còn lại được chuẩn hóa. Điểm số dùng để xếp mức ưu tiên soát; nó không phải xác suất đúng đã được hiệu chỉnh.

Cấu hình hiện hành đặt ngân sách soát mục tiêu bằng 20% tổng thời lượng các lượt nói dự đoán. Các lượt được chọn theo điểm từ thấp đến cao trong ngân sách, loại trừ lượt backchannel khỏi danh sách ứng viên thông thường. Các lượt có dấu hiệu lặp hoặc cụm ảo giác đã biết có thể bị buộc đánh dấu, làm tỷ lệ soát thực tế vượt mục tiêu. Do đó, đánh giá phải ghi tỷ lệ thực tế và không khẳng định mọi tệp đều được chọn đúng 20%.

DiCoW không cung cấp đầy đủ cùng nhóm tín hiệu như baseline. Việc dùng chung hợp đồng đầu ra không làm cho điểm của hai engine tự động trở thành cùng một thang đã hiệu chỉnh. Kết quả nghiên cứu cần phân biệt cấu hình, tín hiệu khả dụng và tập hiệu chỉnh.

### 3.9.3. Bản sửa, phiên bản và biên bản lỗi thời

Thay đổi transcript hoặc trạng thái đã soát được lưu cùng việc tăng revision và lịch sử chỉnh sửa phù hợp. Khi nội dung hoặc thông tin người nói thay đổi, biên bản dựa trên phiên bản cũ cần được tạo lại. Khi chỉ xác nhận đã soát, hệ thống có thể đồng bộ summary_revision nếu tóm tắt đang phù hợp; thao tác này không được làm sống lại một tóm tắt vốn đã lỗi thời.

Kết quả xuất và yêu cầu tạo lại biên bản đều sử dụng transcript đã hợp nhất bản sửa. Các dẫn chiếu của tóm tắt gắn với mã lượt nguồn để tra lại thời gian, người nói và nội dung. Tính hợp lệ về cấu trúc và sự tồn tại của lượt nguồn là điều kiện cần; người dùng vẫn kiểm tra xem kết luận có được nội dung nguồn hỗ trợ hay không.

## 3.10. Thiết kế giao diện và hợp đồng API

### 3.10.1. Các khu vực giao diện

Giao diện được tổ chức theo ba nhóm công việc trong Bảng 3.9. Các nhóm này mô tả chức năng và dữ liệu cần hiển thị, không bắt buộc mỗi nhóm là một trang web riêng biệt.

Bảng 3.9. Chức năng của các khu vực giao diện

| Khu vực | Thông tin hiển thị | Thao tác chính |
|---|---|---|
| Danh sách và tải ghi âm | Tệp, tiêu đề, trạng thái, tiến trình, lỗi | Chọn tệp, tải lên, chọn phiên, thử lại khi phù hợp |
| Transcript và soát sửa | Audio, thời gian, người nói, nội dung, cờ và lý do | Nghe, sửa, đặt tên/gán người nói, xác nhận đã soát, lưu |
| Biên bản và xuất | Ý chính, quyết định, công việc, nguồn, trạng thái cập nhật | Tạo lại khi bật LLM, kiểm tra nguồn, chọn định dạng xuất |

Thông báo trạng thái cần hướng tới thao tác tiếp theo: chọn tệp khác khi upload không hợp lệ, tải lại khi xung đột phiên bản, tạo lại khi biên bản lỗi thời. Mã kỹ thuật nội bộ của runtime hoặc callback tiến trình không cần trở thành thao tác mà người sử dụng phải hiểu để hoàn thành công việc.

### 3.10.2. Các API phục vụ luồng chính

Bảng 3.10. Hợp đồng API ở mức chức năng

| Phương thức và đường dẫn | Trách nhiệm | Ca sử dụng |
|---|---|---|
| POST /api/jobs | Nhận tệp multipart và trả mã phiên | UC01 |
| GET /api/jobs | Đọc danh sách phiên | UC01, UC02 |
| GET /api/jobs/{id} | Đọc trạng thái và tiến trình | UC01 |
| GET /api/jobs/{id}/result | Đọc kết quả hợp nhất và phiên bản | UC02, UC03 |
| GET /api/jobs/{id}/audio | Phục vụ ghi âm để nghe lại | UC02 |
| PATCH /api/jobs/{id}/turns/{turn_id} | Lưu văn bản, trạng thái soát hoặc người nói | UC02 |
| POST /api/jobs/{id}/summary | Đưa yêu cầu tạo biên bản vào hàng chờ | UC03 |
| GET /api/jobs/{id}/export | Xuất tệp theo tham số fmt | UC04 |
| POST /api/jobs/{id}/retry | Đưa phiên failed về hàng chờ khi hợp lệ | UC01 |

Upload và yêu cầu tạo lại tóm tắt trả HTTP 202 khi được tiếp nhận. Các trường hợp chưa có kết quả hoặc xung đột trả phản hồi phù hợp để giao diện yêu cầu chờ/tải lại. Danh mục trên chỉ giữ API liên quan luồng chính; các route metadata, lịch sử, gộp người nói và hỏi đáp bổ trợ không làm tăng số ca sử dụng tổng quát. UC05–UC06 sử dụng công cụ dòng lệnh và đầu ra dữ liệu nghiên cứu.

## 3.11. Truy vết yêu cầu và tiêu chí kiểm tra thiết kế

Bảng 3.11 liên kết yêu cầu với mô hình và kịch bản kiểm tra. Các kịch bản là tiêu chí xác nhận thiết kế khi kiểm thử; bảng không thay thế kết quả chạy thực tế hoặc khẳng định các chỉ tiêu chất lượng đã đạt.

Bảng 3.11. Truy vết yêu cầu, thiết kế và kiểm tra

| Yêu cầu | Mô hình liên quan | Kịch bản kiểm tra |
|---|---|---|
| YC01 | UC01, Hình 3.2, 3.3, 3.5 | Tệp hợp lệ/rỗng/sai định dạng/quá giới hạn; lỗi xử lý; thử lại |
| YC02 | Lượt nói, M2–M4, Hình 3.4–3.5 | Kết quả có ID, người nói, thời gian và nội dung; đánh giá bằng tham chiếu |
| YC03 | M5, thuộc tính cờ trên lượt | Có lý do; xử lý tín hiệu thiếu; ghi tỷ lệ soát thực tế |
| YC04 | UC02, Hình 3.6, 3.8 | Sửa và đọc lại; xung đột phiên bản; giữ bản gốc |
| YC05 | UC03, Hình 3.7 | Dùng bản đã sửa; lỗi LLM; nguồn không hợp lệ; kết quả lỗi thời |
| YC06 | UC04, hợp đồng xuất | Xuất sau sửa; khác biệt SRT với biên bản; cảnh báo tóm tắt lỗi thời |
| YC07 | UC05, dữ liệu nghiên cứu | Có nguồn, nhãn phù hợp, cấu hình sinh và chia tập |
| YC08 | UC06, thước đo nghiên cứu | Đúng quy ước chấm; so sánh cùng dữ liệu và phân biệt engine |

Thiết kế tập trung vào một luồng làm việc có thể theo dõi và kiểm tra: nhận ghi âm, tạo transcript, ưu tiên đoạn cần soát, lưu sửa và xuất kết quả. Tám sơ đồ trình bày các góc nhìn bổ sung cho nhau; các trường dữ liệu, điều kiện lỗi và quy tắc nhất quán được mô tả trong văn bản để sơ đồ giữ được độ rõ ràng khi đưa vào báo cáo.

# CHƯƠNG 4. TRIỂN KHAI VÀ ĐÁNH GIÁ

## 4.1. Môi trường triển khai

Hệ thống được phát triển và đo trên máy tính xách tay dùng GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, hệ điều hành Linux. Lõi xử lý dùng Python 3.12; DiCoW chạy trong môi trường Python riêng với transformers 4.42.4 và mã tác giả ghim theo commit. Máy chủ API dùng FastAPI và SQLite, giao diện dùng Next.js. Hệ thống đóng gói bằng Docker Compose với hai bản CPU và GPU. Mô hình ngôn ngữ lớn được gọi qua giao diện HTTP tương thích OpenAI, mặc định là `gemini-3-flash`.

Bảng 4.1. Thành phần mô hình của hệ chính và hệ đối chứng

| Bước | Hệ chính | Hệ đối chứng |
|---|---|---|
| Phân người nói | DiariZen (WavLM + EEND cục bộ + phân cụm) | pyannote.audio hoặc ECAPA-TDNN + phân cụm |
| Nhận dạng | DiCoW_v3_MLC (Whisper + STNO/FDDT), greedy, `no_repeat_ngram_size = 6` | PhoWhisper trên từng đoạn cắt |
| Biên bản, hỏi đáp | LLM qua HTTP, kiểm tra mã nguồn | Như hệ chính |

## 4.2. Triển khai các khối chức năng

Luồng xử lý gồm sáu bước M1–M6 như thiết kế ở Chương 3. M1 chuẩn hóa âm thanh về một kênh 16 kHz và kiểm tra tệp hỏng, im lặng hoặc quá ngắn. M2–M3 gọi DiariZen rồi DiCoW trong một tiến trình con; DiariZen được giải phóng khỏi GPU trước khi nạp DiCoW, và từng người nói được giải mã lần lượt để vừa 4 GB bộ nhớ GPU. M4 gộp các đoạn thành lượt nói; tiếng đệm ngắn ("ừ", "dạ") của người khác chen giữa lời một người được tách riêng, không cắt vụn lượt chính. M5 tính điểm tin cậy và chọn lượt cần soát. M6 gọi LLM tạo biên bản khi được bật.

Trong quá trình triển khai, nhóm bổ sung hai tín hiệu cho M5 để đánh giá được RQ3 trên hệ chính:

- **Logprob của DiCoW.** Mã tác giả chỉ trả về chuỗi token. Bộ chạy của đề tài giữ lại điểm của từng bước giải mã trong mỗi cửa sổ 30 giây, ghép với từng đoạn có mốc thời gian, rồi tính trung bình và giá trị nhỏ nhất của log-xác suất các token văn bản. Kiểm tra trên cùng một bản ghi cho thấy văn bản đầu ra giữ nguyên so với trước khi thêm.
- **Tín hiệu STNO.** DiariZen không có độ phân tách cụm như ECAPA. Thay vào đó, với mỗi lượt, hệ thống tính tỷ lệ thời gian mà RTTM xác nhận người nói đó đang nói, tương ứng trạng thái T hoặc O trong mặt nạ STNO mà DiCoW dùng.

Website cho phép tải tệp, hiển thị tiến độ và thời gian còn lại ước tính, thông báo khi xong. Trang cuộc họp đặt biên bản lên đầu; transcript hiển thị theo người nói, tô nổi bật lượt cần soát kèm lý do, cho nghe lại từng lượt, sửa chữ, đổi tên và gộp người nói. Mỗi lần sửa tăng số phiên bản transcript; biên bản tạo từ phiên bản cũ được đánh dấu lỗi thời. Việc cần làm sửa được người nhận và thời hạn. Kết quả xuất ra Markdown, SRT và PDF. Bộ thiết kế giao diện tương ứng được dựng trên Figma, gồm hệ thống màu, kiểu chữ và 40 thành phần giao diện dùng lại, 15 màn hình máy tính, 4 màn hình điện thoại và sơ đồ luồng người dùng theo các ca sử dụng UC01–UC04.

## 4.3. Kiểm thử chức năng

Bảng 4.2. Kết quả kiểm thử tự động

| Nhóm kiểm thử | Số ca | Kết quả |
|---|---|---|
| Kiểm thử Python (pytest): tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, M5, API, biên bản, hỏi đáp, xuất tệp | 186 | 183 đạt, 3 bỏ qua (cần mô hình/khóa API) |
| Kiểm thử giao diện (Playwright): tải tệp, mở cuộc họp, sửa, đổi tên, chốt biên bản, xuất, hỏi đáp, giao diện điện thoại, lỗi và thử lại | 12 | 12 đạt |
| Kiểm tra mã nguồn (Ruff, TypeScript) | — | Đạt |

Các kiểm thử Python dùng mô hình giả để kiểm tra luồng dữ liệu và hợp đồng định dạng; chúng không chứng minh chất lượng nhận dạng. Chất lượng được đánh giá riêng ở mục 4.4–4.7.

## 4.4. Thiết kế thực nghiệm

**Dữ liệu mô phỏng (RQ1, RQ2, RQ3).** Câu nói đơn lẻ có lời tham chiếu từ VIVOS [9] được ghép thành hội thoại ba người. Mỗi hội thoại gốc sinh 9 phiên theo ma trận chồng tiếng {0%, 15%, 30%} × nhiễu {sạch, SNR 15 dB, SNR 5 dB}; cùng hạt giống thì cùng thứ tự lượt nói, chỉ đổi lịch chồng tiếng và nhiễu, nên các điều kiện so sánh ghép cặp được. Tập pilot gồm 2 hội thoại × 9 điều kiện, dùng làm tập kiểm tra; tập dev gồm 30 phiên từ 4 hội thoại khác, dùng để hiệu chỉnh. Hai tập không dùng chung người nói hay câu nói.

**Cuộc họp tổng hợp.** Ba kịch bản họp (lớp 3 người, sprint 4 người, đồ án 5 người) được đọc bằng Kokoro TTS tiếng Việt với giọng khác nhau cho mỗi vai, ở 4 điều kiện: sạch, chồng tiếng, nhiễu SNR 5 dB, chồng tiếng + nhiễu. Kịch bản có quyết định và giao việc nên kiểm tra được cả biên bản.

**Cuộc họp thật.** Tám bản ghi tiếng Việt công khai dài 10–47 phút: họp nhóm môn học, họp phụ huynh, phiên họp, hội thoại nhóm COSV. Chỉ bản COSV Đức–Ly 46,9 phút có transcript do người chép; các bản khác dùng chỉ số không cần đáp án.

Tất cả phép đo dùng cấu hình mặc định của hệ thống, LLM tắt khi đo nhận dạng. RQ2 dùng cùng mô hình với RTTM tham chiếu (oracle) thay cho RTTM dự đoán; với DiCoW, RTTM oracle thay luôn mặt nạ STNO.

## 4.5. Kết quả RQ1 và RQ2: ảnh hưởng của chồng tiếng, nhiễu và lỗi phân người nói

Bảng 4.3 trình bày kết quả trên tập dev (30 phiên, 4 hội thoại gốc), tập có nhiều hội thoại nhất. Tập pilot (18 phiên, 2 hội thoại) cho xu hướng tương tự. Cột "cpWER oracle" dùng cùng mô hình nhưng thay RTTM dự đoán bằng RTTM tham chiếu; Δ cpWER là phần lỗi do phân người nói gây ra.

Bảng 4.3. Kết quả DiariZen + DiCoW trên dữ liệu mô phỏng (tập dev)

| Chồng tiếng | Nhiễu | DER nới | Gán nhầm người nói | WER | cpWER | cpWER oracle | Δ cpWER |
|---|---|---|---|---|---|---|---|
| 0% | sạch | 0,143 | 0,033 | 0,163 | 0,211 | 0,163 | +0,049 |
| 0% | SNR 15 dB | 0,292 | 0,152 | 0,169 | 0,531 | 0,164 | +0,366 |
| 0% | SNR 5 dB | 0,422 | 0,274 | 0,279 | 0,859 | 0,252 | +0,606 |
| 15% | sạch | 0,135 | 0,042 | 0,184 | 0,276 | 0,188 | +0,088 |
| 15% | SNR 15 dB | 0,221 | 0,090 | 0,210 | 0,426 | 0,198 | +0,229 |
| 15% | SNR 5 dB | 0,378 | 0,215 | 0,379 | 0,798 | 0,355 | +0,443 |
| 30% | sạch | 0,107 | 0,019 | 0,211 | 0,262 | 0,210 | +0,052 |
| 30% | SNR 15 dB | 0,141 | 0,019 | 0,244 | 0,289 | 0,275 | +0,014 |
| 30% | SNR 5 dB | 0,284 | 0,123 | 0,487 | 0,691 | 0,434 | +0,257 |

Ba nhận xét chính. Thứ nhất, khi có nhãn người nói đúng, DiCoW giảm chất lượng chậm theo mức chồng tiếng: cpWER oracle ở điều kiện sạch tăng từ 0,163 (0%) lên 0,210 (30%). Đây là ưu điểm của cách nhận dạng theo người nói mục tiêu so với cắt đoạn, vì đoạn chồng tiếng vẫn được nhận đúng người. Thứ hai, nhiễu ảnh hưởng mạnh hơn chồng tiếng: ở SNR 5 dB, WER tăng thêm 0,1–0,3. Thứ ba, lỗi phân người nói là nguồn lỗi lớn nhất. Khi nhiễu, DiariZen gán nhầm người nói nhiều hơn và đếm thiếu người, nên cpWER tăng tới 0,86 dù WER chỉ 0,28. Trung bình trên tập dev, dùng RTTM dự đoán làm cpWER tăng 0,258 so với oracle (khoảng tin cậy 95% bằng bootstrap ghép cặp theo hội thoại: 0,210–0,306). Trong điều kiện sạch, khoảng cách chỉ 0,05–0,09.

RTTM tham chiếu của hai tập này tính theo cả câu nói, gồm khoảng lặng đầu và cuối câu, nên phần bỏ sót của DER gần như không đổi (khoảng 0,18 ở dev) và DER chỉ dùng để so sánh tương đối giữa các điều kiện. Nhóm chạy thêm tập pilot-speech (18 phiên) có nhãn theo khoảng tiếng nói do bộ phát hiện tiếng nói tự động tạo. Nhãn này vẫn rộng hơn tiếng nói thật khoảng 0,2–0,5 giây mỗi đầu, nên phần bỏ sót vẫn ở mức 0,23–0,25 và báo nhầm bằng 0 ở mọi điều kiện. Vì vậy, thành phần gán nhầm người nói là chỉ số đáng tin cậy nhất của DER trong đề tài: trên pilot-speech, gán nhầm chỉ 0–0,06, cao nhất ở điều kiện SNR 5 dB; F1 phát hiện vùng chồng tiếng đạt 0,46–0,60; cpWER trung bình 0,260 so với 0,227 khi dùng nhãn oracle.

Trên ba cuộc họp tổng hợp bằng Kokoro TTS (Bảng 4.4), xu hướng giống dữ liệu mô phỏng: ở điều kiện sạch hệ thống đếm đúng số người trong họp 3 và 4 người, còn khi thêm nhiễu SNR 5 dB, DiariZen chỉ còn phân biệt được 2 người, DER tăng lên 27–42% và cpWER lên 51–88%.

Bảng 4.4. Kết quả trên cuộc họp tổng hợp

| Cuộc họp | Điều kiện | Người nói dự đoán / thật | WER | cpWER | DER chặt |
|---|---|---|---|---|---|
| Họp lớp | sạch | 3 / 3 | 0,057 | 0,312 | 0,192 |
| Họp lớp | chồng tiếng | 3 / 3 | 0,010 | 0,334 | 0,210 |
| Họp lớp | SNR 5 dB | 2 / 3 | 0,067 | 0,513 | 0,271 |
| Họp sprint | sạch | 4 / 4 | 0,244 | 0,269 | 0,051 |
| Họp sprint | chồng tiếng | 4 / 4 | 0,450 | 0,490 | 0,063 |
| Họp sprint | SNR 5 dB | 2 / 4 | 0,141 | 0,884 | 0,416 |
| Họp đồ án | sạch | 4 / 5 | 0,233 | 0,491 | 0,188 |
| Họp đồ án | SNR 5 dB | 2 / 5 | 0,090 | 0,789 | 0,403 |

WER ở đây nối lời theo thời gian nên phạt cả lỗi lặp: ở họp sprint, DiCoW chép một câu cho cả hai người nói và sinh vòng lặp ngắn "p ừ ừ…", làm WER lên 0,45 dù phần lớn câu được nhận đúng.

## 4.6. Kết quả RQ3: đánh dấu lượt cần soát

Với ngân sách soát 20% thời lượng nói, một lượt được coi là sai khi WER của lượt vượt 0,3. Bảng 4.5 so sánh bốn biến thể với trọng số mặc định.

Bảng 4.5. Chất lượng đánh dấu lượt cần soát

| Biến thể | F1 (pilot, 18 phiên) | AUC rủi ro (pilot) | F1 (họp tổng hợp, 12 phiên) | AUC rủi ro (họp tổng hợp) |
|---|---|---|---|---|
| Chọn ngẫu nhiên | 0,430 | 0,240 | 0,263 | 0,390 |
| Chỉ tín hiệu ASR | 0,514 | 0,212 | 0,398 | 0,377 |
| Không dùng tín hiệu người nói | 0,560 | 0,207 | 0,496 | 0,383 |
| Đầy đủ | 0,558 | 0,211 | 0,507 | 0,363 |

Logprob của DiCoW giúp biến thể chỉ ASR vượt rõ chọn ngẫu nhiên; trước khi bổ sung, hai biến thể này cho kết quả như nhau. Kết hợp thêm nghi lặp, thời lượng và tín hiệu người nói tăng F1 thêm 0,04 trên pilot và 0,11 trên họp tổng hợp. Tuy nhiên, tín hiệu người nói chỉ có tác dụng rõ trên họp tổng hợp, nơi lỗi lọt lời và đếm thiếu người phổ biến; trên hội thoại ghép từ câu ngắn, bỏ tín hiệu này gần như không đổi kết quả. Tiêu chí đặt ra trong đặc tả, bản đầy đủ tốt hơn rõ rệt bản chỉ ASR ở ít nhất 6/9 điều kiện, không đạt: bản đầy đủ có F1 cao hơn ở cả hai phiên trong 2/9 điều kiện và một phiên trong 5/9 điều kiện.

Nhóm cũng thử hiệu chỉnh trọng số trên tập dev (256 bộ trọng số ngẫu nhiên, chọn theo F1). Trọng số tìm được đặt nặng logprob (0,49) nhưng khi áp lên pilot cho F1 0,547, không tốt hơn trọng số mặc định, nên hệ thống giữ trọng số mặc định. Với số hội thoại gốc nhỏ (2–4 mỗi tập), các khác biệt dưới 0,02 không có ý nghĩa thống kê.

## 4.7. Thử nghiệm trên cuộc họp thật, biên bản và hiệu năng

Trên bản ghi hội thoại nhóm COSV Đức–Ly dài 46,9 phút có transcript người chép, DiCoW đạt WER 29,17%, thấp hơn PhoWhisper chạy trên cùng RTTM (36,48%). Trên bảy cuộc họp thật khác không có đáp án, tỷ lệ chồng tiếng theo RTTM dự đoán là 0–14,7% thời gian nói, cao hơn nhiều so với dữ liệu podcast. Lỗi nghiêm trọng nhất quan sát được là vòng lặp giải mã của DiCoW (một cụm từ lặp hàng trăm lần) ở 3/7 cuộc họp; ràng buộc không lặp 6-gram loại bỏ được hiện tượng này với chi phí tăng WER 0,15 điểm phần trăm, và lượt có tỷ số nén lớn hơn 2,4 luôn được đánh dấu. Các lỗi còn lại gồm đếm thiếu người nói (nhóm 6–7 người còn 4) và nhận sai tên riêng, thuật ngữ ("phai" thay cho file, "report" thay cho repo).

Biên bản do `gemini-3-flash` tạo trên năm cuộc họp thật, do một thành viên chấm, bắt đúng các quyết định và việc cần làm chính, đúng người nhận và thời hạn ở cuộc họp có giao việc rõ ràng, không bịa người phụ trách hay thời hạn. Lỗi của biên bản chủ yếu đến từ lỗi nhận dạng (tên, thuật ngữ), không phải từ LLM. Với hỏi đáp, khi đưa toàn bộ transcript vào ngữ cảnh, câu hỏi về thời hạn được trả lời đúng; câu hỏi nối tiếp chưa được hỗ trợ.

Thời gian xử lý trên RTX 3050 Laptop có RTF 0,22–0,26, tức cuộc họp 15 phút xử lý trong khoảng 3,5–4 phút, đạt mục tiêu RTF ≤ 2 của đặc tả; phân người nói chiếm khoảng 60–70% thời gian. Bộ nhớ GPU đỉnh khoảng 2,2 GB nhờ giải phóng DiariZen trước khi nạp DiCoW.

# CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết quả đạt được

Đề tài đã xây dựng hoàn chỉnh trợ lý biên bản họp tiếng Việt gồm luồng xử lý DiariZen + DiCoW, cơ chế đánh dấu lượt cần soát, website soát sửa và tạo biên bản bằng LLM có trích nguồn, đóng gói Docker và bộ công cụ đánh giá tái lập được. Về nghiên cứu, đề tài trả lời được ba câu hỏi đặt ra trên dữ liệu có tham chiếu: nhận dạng theo người nói mục tiêu chịu được chồng tiếng tốt (RQ1); lỗi phân người nói, đặc biệt khi nhiễu, là nguồn lỗi lớn nhất của bản chép lời theo người nói (RQ2); và cơ chế đánh dấu kết hợp nhiều tín hiệu tốt hơn chọn ngẫu nhiên và tốt hơn chỉ dùng tín hiệu ASR, dù phần đóng góp riêng của tín hiệu người nói chưa ổn định giữa các bộ dữ liệu (RQ3). Đề tài cũng bổ sung hai tín hiệu tin cậy cho DiCoW mà mã gốc không cung cấp: logprob theo từng đoạn và tỷ lệ hoạt động người nói theo STNO.

## 5.2. Hạn chế

- Dữ liệu có tham chiếu chủ yếu là mô phỏng và giọng tổng hợp; mỗi tập chỉ có 2–4 hội thoại gốc nên khoảng tin cậy rộng. Nhãn tiếng nói của dữ liệu mô phỏng chưa được người nghe kiểm tra.
- Phân người nói đếm thiếu người khi nhiễu hoặc khi nhóm đông, kéo theo gán nhầm người nói trong biên bản.
- Mô hình được dùng nguyên bản, chưa tinh chỉnh cho tiếng Việt hội họp; tên riêng và thuật ngữ còn nhận sai.
- Logprob chỉ có cho bản ghi dài hơn 30 giây; một số người nói phải giải mã lại không có logprob do lỗi của thư viện.
- Chưa chạy hệ đối chứng cascaded trên cùng ma trận thí nghiệm, và chưa đo công sức soát sửa của người dùng thật.
- Đánh giá biên bản mới dựa trên một người chấm; ứng dụng là bản demo một tiến trình, chưa có đăng nhập.

## 5.3. Hướng phát triển

- Thu thập bộ họp tiếng Việt thật có nhãn đã nghe kiểm, chia dev/test theo cuộc họp, để đánh giá RQ1–RQ3 ngoài mô phỏng.
- Cho người dùng nhập số người dự và danh sách tên, thuật ngữ trước khi xử lý để giảm đếm thiếu người và nhận sai tên.
- Thử SE-DiCoW của cùng nhóm tác giả, dùng mẫu giọng để tách người nói tốt hơn trong đoạn chồng tiếng.
- Hiệu chỉnh trọng số đánh dấu trên dữ liệu thật và đo thời gian soát sửa có và không có cờ.
- Hỗ trợ hỏi đáp nối tiếp và triển khai nhiều người dùng với hàng đợi xử lý GPU.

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
