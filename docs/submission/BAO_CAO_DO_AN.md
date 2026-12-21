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

# CHƯƠNG 1. CƠ SỞ LÝ THUYẾT

Chương này trình bày cơ sở lý thuyết của đề tài: bài toán phiên âm cuộc họp, tín hiệu tiếng nói, nhận dạng tiếng nói, phân người nói, mô hình DiCoW [1] và các thước đo đánh giá.

## 1.1. Bài toán phiên âm cuộc họp

Bài toán của đề tài là phiên âm có gán người nói: với một bản ghi cuộc họp, hệ thống phải trả lời cùng lúc ba câu hỏi "ai nói", "nói gì" và "lúc nào". Bài toán này khó hơn nhận dạng tiếng nói của một người ở bốn điểm.

- Nói chồng. Người nghe thường chen vào ("ừ", "đúng rồi") hoặc hai người cùng tranh lời. Trên các bộ dữ liệu họp thật như AMI và NOTSOFAR-1, khoảng 11–27% thời gian có từ hai người cùng nói [1]. Ở những đoạn này, âm thanh thu được là tổng của nhiều giọng.
- Chỉ có một micro. Cuộc họp thường được thu bằng một điện thoại hoặc laptop đặt giữa bàn. Các phương pháp tách nguồn cổ điển như ICA cần số micro ít nhất bằng số người nói, nên không dùng được.
- Nhiễu và tiếng vọng. Micro đặt xa người nói thu thêm tiếng quạt, tiếng gõ phím và tiếng vọng của phòng [2]. Với cuộc họp, loại "nhiễu" khó xử lý nhất lại chính là giọng của những người cùng họp.
- Đặc thù tiếng Việt. Tiếng Việt có thanh điệu, người nói hay xen thuật ngữ tiếng Anh ("deploy", "repo", "deadline"), và dữ liệu họp tiếng Việt có nhãn người nói gần như không có sẵn.

Có hai cách chính để giải bài toán này [1]. Cách thứ nhất là cắt đoạn: xác định ai nói lúc nào, cắt âm thanh theo kết quả đó rồi nhận dạng từng đoạn. Cách thứ hai là nhận dạng theo người nói mục tiêu: mô hình nghe toàn bộ bản ghi, được cho biết cần chép lời ai, và chỉ chép lời người đó. Đề tài xây dựng cả hai cách để so sánh, trong đó cách thứ hai được hiện thực bằng DiCoW.

## 1.2. Tín hiệu tiếng nói và đặc trưng

Máy tính chỉ xử lý được âm thanh đã số hóa, tức một dãy mẫu lấy cách đều theo thời gian. Theo định lý lấy mẫu, tần số lấy mẫu phải lớn hơn hai lần tần số cao nhất của tín hiệu, nếu không phần tần số cao sẽ bị chồng phổ xuống dải thấp. Thông tin có ích cho nhận dạng tiếng nói nằm chủ yếu dưới 8 kHz, nên các mô hình hiện nay đều dùng tần số lấy mẫu 16 kHz. Bản ghi cuộc họp thường ở 44,1 hoặc 48 kHz và có hai kênh, nên trước khi nhận dạng phải trộn về một kênh và lấy mẫu lại về 16 kHz, có lọc chống chồng phổ [2].

Tiếng nói thay đổi liên tục, nhưng trong khoảng 20–30 ms có thể coi là ổn định. Vì vậy tín hiệu được cắt thành các khung ngắn chồng lên nhau và tính phổ của từng khung, gọi là biến đổi Fourier thời gian ngắn (STFT). Tai người phân biệt tần số thấp tốt hơn tần số cao, nên phổ được gom lại theo thang Mel rồi lấy logarit, được log-Mel spectrogram [2]. Đây là đầu vào chung của các mô hình dùng trong đề tài, gồm Whisper, PhoWhisper và ECAPA-TDNN.

![Hình 1.1. Ba cách biểu diễn một đoạn hội thoại dài 6 giây](figures/1-1-log-mel.png)

Hình 1.1 biểu diễn cùng một đoạn âm thanh theo ba cách: (a) dạng sóng theo thời gian, (b) phổ công suất STFT và (c) phổ log-Mel 80 băng. Vùng sáng là nơi năng lượng lớn; khoảng tối ở giữa là lúc không ai nói.

## 1.3. Nhận dạng tiếng nói và Whisper

Hệ nhận dạng cổ điển tách bài toán thành mô hình âm học (thường là mô hình Markov ẩn) và mô hình ngôn ngữ, rồi tìm chuỗi từ có xác suất lớn nhất theo quy tắc quyết định Bayes [2]. Các hệ hiện nay dùng một mạng nơ-ron đầu-cuối duy nhất, đi thẳng từ âm thanh ra chữ.

Whisper [3] là mô hình đầu-cuối gồm hai phần. Bộ mã hóa đọc log-Mel của một cửa sổ 30 giây và biến nó thành các vector biểu diễn nội dung âm thanh. Bộ giải mã sinh lần lượt từng token văn bản, mỗi token dựa trên âm thanh và các token đã sinh trước đó; bản ghi dài hơn 30 giây được xử lý tuần tự từng cửa sổ. Phiên bản large-v3-turbo, nền của DiCoW, rút gọn bộ giải mã nên chạy nhanh hơn nhiều mà gần như không giảm độ chính xác [1]. PhoWhisper [4] là Whisper được tinh chỉnh trên khoảng 844 giờ tiếng Việt nhiều vùng miền.

Ở mỗi bước, bộ giải mã có thể giữ vài giả thuyết tốt nhất (tìm kiếm beam [2]) hoặc chỉ giữ một (giải mã tham lam). Lỗi đặc trưng của Whisper là vòng lặp: ở đoạn khó, mô hình sinh lặp một cụm từ hàng trăm lần. Hiện tượng này được phát hiện bằng tỷ số nén CR, tức độ dài văn bản chia cho độ dài sau khi nén. Văn bản lặp nén được nhiều nên CR lớn, và CR > 2,4 được coi là dấu hiệu lặp.

Kết quả nhận dạng luôn có lỗi, nên hệ thống thực tế cần biết đoạn nào đáng tin. Theo giáo trình, cách thực tế là gộp nhiều đặc trưng như điểm âm học, điểm ngôn ngữ và thời lượng thành một độ đo tin cậy, giúp giảm đáng kể lỗi chấp nhận nhầm so với dùng một đặc trưng [2]. Cơ chế đánh dấu lượt cần soát của đề tài (Mục 2.4) theo ý tưởng này, bổ sung thêm các tín hiệu riêng của cuộc họp nhiều người.

## 1.4. Phân người nói

Phân người nói (speaker diarization) trả lời câu hỏi "ai nói lúc nào" khi không biết trước có bao nhiêu người. Kết quả được lưu thành tệp RTTM, mỗi dòng gồm thời điểm bắt đầu, thời lượng và nhãn người nói.

### 1.4.1. Phân cụm embedding

Cách truyền thống dựa trên embedding người nói: một mạng nơ-ron biến mỗi đoạn tiếng nói thành một vector có số chiều cố định, sao cho các đoạn của cùng một người nằm gần nhau [2]. Đề tài dùng ECAPA-TDNN [5], cho embedding 192 chiều. Hai embedding được so bằng khoảng cách cosine.

Hệ thống tìm các đoạn có tiếng nói, chia thành cửa sổ ngắn, trích embedding cho từng cửa sổ rồi phân cụm. Phân cụm phân cấp gộp (AHC) bắt đầu với mỗi cửa sổ là một cụm, rồi lặp lại việc gộp hai cụm gần nhất cho đến khi khoảng cách vượt ngưỡng τ. Ngưỡng τ quyết định số người: τ quá nhỏ làm một người bị tách thành nhiều cụm, τ quá lớn làm nhiều người bị gộp làm một. Biên phân cụm m của một cửa sổ là khoảng cách tới cụm gần thứ hai trừ khoảng cách tới cụm được gán; m nhỏ nghĩa là cửa sổ nằm sát ranh giới giữa hai người. Hạn chế lớn của cách này là mỗi cửa sổ chỉ nhận một nhãn, nên vùng nói chồng phải xử lý bằng một bộ phát hiện riêng.

### 1.4.2. Phân người nói đầu-cuối và DiariZen

Phân người nói đầu-cuối dùng một mạng nơ-ron đoán trực tiếp, ở từng khung thời gian, người nào đang nói, nên đoán được cả lúc nhiều người nói cùng lúc. DiariZen [6] theo hướng này: mô hình tự giám sát WavLM trích đặc trưng, các lớp Conformer đoán ai đang nói trong từng cửa sổ ngắn, rồi embedding của từng người được phân cụm để nối nhãn giữa các cửa sổ. Vì không phụ thuộc một ngưỡng phân cụm duy nhất cho mọi khung, DiariZen ổn định hơn khi đổi sang tập người nói khác.

### 1.4.3. Nhiễu cộng

Mô hình nhiễu cộng coi tín hiệu thu được là tổng của tiếng nói s[n] và nhiễu v[n] nhân với hệ số α [2]. Mức nhiễu được đo bằng tỷ số tín hiệu trên nhiễu (SNR):

$$y[n] = s[n] + \alpha\, v[n], \qquad \mathrm{SNR} = 10 \log_{10} \frac{P_s}{\alpha^2 P_v}$$ (1-1)

với P_s, P_v là công suất trung bình của tiếng nói và nhiễu. Giải (1-1) theo α cho phép trộn nhiễu ở đúng mức SNR mong muốn; bộ sinh dữ liệu thử nghiệm của đề tài dùng công thức này (Mục 3.6). SNR càng nhỏ thì nhiễu càng mạnh.

## 1.5. Mô hình DiCoW

### 1.5.1. Ý tưởng

Cách thông thường để chỉ chép lời một người là đưa giọng mẫu (embedding) của người đó vào mô hình nhận dạng. Theo nhóm tác giả DiCoW [1], cách này cần dữ liệu huấn luyện có rất nhiều người nói thì mới dùng được cho người lạ. DiCoW (Diarization-Conditioned Whisper) thay giọng mẫu bằng chính kết quả phân người nói: ở mỗi khung, mô hình được cho biết người cần chép có đang nói hay không và có ai khác nói cùng hay không. Thông tin này không phụ thuộc giọng của ai, nên dùng tốt cho người chưa gặp. Mỗi người trong cuộc họp được giải mã một lượt riêng, với mặt nạ của chính người đó.

### 1.5.2. Mặt nạ STNO

Với người cần chép (người mục tiêu), mỗi khung thời gian được xếp vào một trong bốn trạng thái: im lặng (S – silence), chỉ người mục tiêu nói (T – target), chỉ người khác nói (N – non-target), và người mục tiêu nói chồng với người khác (O – overlap). Dãy trạng thái này gọi là mặt nạ STNO. Mặt nạ luôn có bốn trạng thái bất kể cuộc họp có bao nhiêu người, và cùng một bản ghi sẽ cho mỗi người một mặt nạ khác nhau. Đề tài dựng mặt nạ từ quyết định có/không của bộ phân người nói, giống thiết lập của bài báo; khi bộ phân người nói cho xác suất, bài báo tính được xác suất của từng trạng thái theo cùng nguyên tắc [1].

![Hình 1.2. Mặt nạ STNO của người A khi A và B nói chồng](figures/1-2-stno.png)

Hai hàng trên là thời gian nói của A (0–5 giây) và B (4–7 giây). Bốn hàng dưới là mặt nạ của A: T khi chỉ A nói, O ở đoạn 4–5 giây hai người nói chồng, N khi chỉ B nói và S khi im lặng. Nhờ trạng thái O, khi giải mã cho A, mô hình biết A vẫn đang nói dù có giọng B chen vào.

### 1.5.3. Đưa mặt nạ vào mô hình bằng FDDT

Cách đơn giản nhất là xóa hẳn âm thanh ở những khung không phải của người mục tiêu. Cách này không cần huấn luyện nhưng vẫn chép lẫn lời người khác ở vùng nói chồng. DiCoW dùng cách tốt hơn, gọi là FDDT (Frame-level Diarization-Dependent Transformation): trước mỗi lớp của bộ mã hóa Whisper, biểu diễn của mỗi khung được biến đổi theo trạng thái của khung đó. Mỗi lớp l có bốn phép biến đổi tuyến tính, ứng với bốn trạng thái, và biểu diễn z_t của khung t được thay bằng tổ hợp của chúng, có trọng số là xác suất của từng trạng thái [1]:

$$\hat{\mathbf{z}}_t^{l} = \sum_{c \in \{S,T,N,O\}} p_t^{c} \left( \mathbf{W}_c^{l} \mathbf{z}_t^{l} + \mathbf{b}_c^{l} \right)$$ (1-2)

Với mặt nạ có/không, công thức này chỉ còn là chọn một trong bốn phép biến đổi cho mỗi khung. Lúc khởi tạo, phép biến đổi của T và O giữ nguyên khung, còn của S và N xóa khung, nên mô hình ban đầu hoạt động như cách xóa âm thanh và không bị phá vỡ. Sau đó tác giả tinh chỉnh để mô hình tự học cách dùng từng trạng thái, ví dụ giữ lại một phần vùng N để hiểu ngữ cảnh hội thoại.

Kiến trúc tổng thể của DiCoW được minh họa ở Hình 1.3, lấy từ bài báo gốc.

![Hình 1.3. Kiến trúc DiCoW trong bài báo gốc (nguồn: Polok và cộng sự [1])](figures/1-3-dicow-bai-bao.png)

Hình 1.3 được đọc từ dưới lên. Dưới cùng là phổ của đoạn hội thoại "Hey! / Hi / How are you? / Good. You?" giữa hai người, kết quả phân người nói của Spk 1 và Spk 2, rồi bảng mặt nạ STNO của từng người theo từng đoạn thời gian. Mặt nạ được đưa vào khối FDDT trước mỗi lớp Transformer của bộ mã hóa Whisper. Bộ giải mã nhận đầu ra của bộ mã hóa và sinh lời của người đang được chép; trên cùng là kết quả cho Spk 1, "Hey! How are you?". Trong hình, mặt nạ của Spk 1 ở đoạn "Hi" là N vì chỉ người khác nói, còn ở cuối câu "How are you?" trùng với "Good." của Spk 2 thì là O. Cùng đoạn âm thanh đó, mặt nạ của Spk 2 lại khác, nên hai lượt giải mã cho ra hai bản lời khác nhau. Khối màu xanh lá bên trái là nhánh CTC phụ, chỉ dùng khi huấn luyện.

### 1.5.4. Huấn luyện, kết quả trong bài báo và phiên bản sử dụng

Bài báo gắn thêm vào đầu ra bộ mã hóa một nhánh CTC nhỏ (khối xanh lá ở Hình 1.3). Nhánh này buộc biểu diễn của bộ mã hóa khớp theo thứ tự với chuỗi chữ, giúp giảm hiện tượng bộ giải mã sinh ra lời không có trong âm thanh. Mô hình được huấn luyện qua ba giai đoạn: huấn luyện trước nhánh CTC trên LibriSpeech; huấn luyện CTC cùng các khối FDDT trên dữ liệu nhiều người nói; rồi tinh chỉnh toàn bộ mô hình. Khi huấn luyện, mặt nạ được dựng từ nhãn người nói đúng; khi dùng thực tế, mặt nạ đến từ DiariZen.

Bảng 1.1. Tỷ lệ lỗi tcpWER (%) trong bài báo DiCoW [1], càng thấp càng tốt

| Cấu hình | AMI | NOTSOFAR-1 |
|---|---|---|
| Whisper gốc, không có mặt nạ | 220,0 | 260,1 |
| Xóa âm thanh ngoài vùng người mục tiêu, không huấn luyện | 52,8 | 61,6 |
| DiCoW (FDDT), nhãn người nói đúng | 17,6 | 19,7 |
| DiCoW (FDDT), nhãn người nói từ DiariZen | 25,0 | 33,5 |

Bảng 1.1 cho thấy Whisper gốc có tỷ lệ lỗi trên 200% vì nó chép lời của mọi người cho mỗi người. Chỉ xóa âm thanh đã giảm lỗi rất nhiều, nhưng FDDT giảm tiếp xuống dưới 20% khi biết đúng ai nói lúc nào. Khi nhãn người nói lấy từ DiariZen thay vì nhãn đúng, lỗi tăng thêm 7–14 điểm. Nghĩa là trong thực tế, chất lượng phân người nói quyết định phần lớn kết quả. Bài báo cũng nêu hai hạn chế: lời bị bộ phân người nói bỏ sót thì khó khôi phục, và ở vùng nói chồng hoàn toàn, hai lượt giải mã có thể cùng chép lời của một người.

Đề tài dùng checkpoint đa ngôn ngữ DiCoW_v3_MLC do nhóm tác giả công bố, nền Whisper large-v3-turbo, kết hợp với DiariZen bản đa miền. Mô hình chỉ được dùng để suy luận, không huấn luyện lại, giải mã tham lam theo lựa chọn của tác giả. Cách ghép các khối thành hệ thống được trình bày ở Chương 2.

## 1.6. Thước đo đánh giá

Thước đo cơ bản của nhận dạng tiếng nói là tỷ lệ lỗi từ (WER). Lỗi nhận dạng gồm ba loại: thay một từ bằng từ khác, xóa mất từ và chèn thêm từ [2]. Số lỗi được đếm sau khi căn hai chuỗi sao cho ít lỗi nhất. Với N là số từ của đáp án và S, D, I là số lỗi thay, xóa, chèn:

$$\mathrm{WER} = \frac{S + D + I}{N}$$ (1-3)

Văn bản được chuyển về chữ thường và bỏ dấu câu trước khi chấm; với tiếng Việt, "từ" ở đây là âm tiết. Ví dụ, đáp án "chốt bản thử nghiệm vào thứ Sáu" có 7 âm tiết, nếu chép thành "thứ Năm" thì có 1 lỗi thay, WER ≈ 14%.

WER không quan tâm ai nói, nên với bài toán nhiều người nói cần thêm cpWER. Thước đo này nối lời của từng người thành một chuỗi, ghép mỗi người hệ thống đoán ra với một người thật sao cho tổng lỗi ít nhất, rồi tính tỷ lệ lỗi như WER [7]. Vì vậy một câu chép đúng chữ nhưng gán nhầm người vẫn bị phạt hai lần: thiếu ở người đúng và thừa ở người sai. Bài báo DiCoW dùng thêm tcpWER, là cpWER có xét thêm thời điểm của từng từ.

Riêng khâu phân người nói được đo bằng DER, tức tỷ lệ lỗi tính theo thời gian: tổng thời gian bị bỏ sót, thời gian báo nhầm có tiếng nói và thời gian gán nhầm người, chia cho tổng thời gian nói của đáp án.

Tốc độ xử lý được đo bằng RTF, là thời gian xử lý chia cho thời lượng âm thanh; RTF < 1 nghĩa là xử lý nhanh hơn thời gian thực.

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

# CHƯƠNG 3. THIẾT KẾ HỆ THỐNG VÀ THỬ NGHIỆM

Chương này trình bày việc xây dựng sản phẩm từ giải pháp ở Chương 2, gồm yêu cầu, thiết kế, giao diện, triển khai, kiểm thử và kết quả thực nghiệm.

## 3.1. Yêu cầu của sản phẩm

### 3.1.1. User story

Người dùng của sản phẩm là người cần biên bản sau một cuộc họp nhóm: thư ký, trưởng nhóm hoặc một thành viên được giao ghi chép. Họ không quan tâm mô hình nào được dùng, mà cần biết ai đã nói gì, nhóm đã quyết định gì, ai nhận việc gì, và đoạn nào nên nghe lại trước khi gửi biên bản. Yêu cầu được viết thành user story theo mẫu "Là …, tôi muốn …, để …", mỗi story kèm tiêu chí chấp nhận dùng để kiểm thử ở Mục 3.5. Bảng 3.1 liệt kê chín user story của sản phẩm.

Bảng 3.1. User story và tiêu chí chấp nhận

| ID | User story | Tiêu chí chấp nhận | Ưu tiên |
|---|---|---|---|
| US01 | Là người ghi biên bản, tôi muốn tải bản ghi cuộc họp lên và biết khi nào xử lý xong, để không phải ngồi chờ trước màn hình. | Nhận WAV, MP3, M4A đến 200 MB; từ chối tệp khác kèm lý do. Hiển thị bước đang chạy, phần trăm và thời gian còn lại. Khi lỗi, báo lý do và cho thử lại. | Bắt buộc |
| US02 | Là người ghi biên bản, tôi muốn đọc bản chép lời theo người nói và bấm vào một lượt để nghe lại, để đối chiếu lời với âm thanh. | Mỗi lượt có người nói, mốc thời gian và nội dung. Bấm lượt thì phát đúng đoạn đó; lượt đang phát được tô nổi bật. Tìm được lượt theo từ khóa. | Bắt buộc |
| US03 | Là người ghi biên bản, tôi muốn hệ thống chỉ ra những đoạn có khả năng sai, để chỉ nghe lại một phần thay vì cả cuộc họp. | Lượt cần soát được đánh dấu kèm lý do. Chế độ soát đi lần lượt qua các đoạn mà biên bản dựa vào, phát kèm 1 giây trước và sau, cho chọn "Đúng rồi", "Sửa lời" hoặc "Bỏ qua". | Bắt buộc |
| US04 | Là người ghi biên bản, tôi muốn sửa lời và gán lại người nói của một lượt, để bản chép lời đúng trước khi gửi đi. | Lưu được nội dung và người nói mới; vẫn xem được bản ban đầu của mô hình. Nếu người khác đã sửa trước, hệ thống báo xung đột thay vì ghi đè. | Bắt buộc |
| US05 | Là người ghi biên bản, tôi muốn nghe thử từng giọng rồi đặt tên, và gộp hai giọng của cùng một người, để biên bản ghi đúng tên người nhận việc thay vì "SPEAKER_00". | Mỗi giọng có mẫu nghe thử, tỷ lệ thời lượng nói và câu tiêu biểu. Đổi tên áp dụng cho mọi lượt; gộp giọng chuyển toàn bộ lượt sang người được chọn và ghi vào lịch sử. | Bắt buộc |
| US06 | Là trưởng nhóm, tôi muốn có biên bản gồm quyết định, việc cần làm và tóm tắt, mỗi ý có dẫn chứng tới lời nói gốc, để kiểm tra nhanh biên bản có đúng không. | Mỗi ý kèm mốc thời gian nguồn; bấm mốc thì nhảy tới lượt và phát âm thanh. Nguồn chưa được soát mang nhãn "Nguồn chưa rõ". Khi bản chép lời đổi sau khi tạo, biên bản bị báo là cũ và tạo lại được theo mẫu họp dự án, standup hoặc họp khách hàng. | Bắt buộc |
| US07 | Là trưởng nhóm, tôi muốn gán người làm, hạn chót, đánh dấu hoàn thành cho từng việc và chốt biên bản, để cả nhóm có một danh sách việc thống nhất. | Sửa được người làm và hạn chót; người làm hoặc hạn chót không được nêu trong cuộc họp thì để trống, không đoán. Biên bản đã chốt hiển thị trạng thái "Đã chốt" trong thư viện. | Nên có |
| US08 | Là thành viên vắng họp, tôi muốn hỏi bằng câu tự nhiên về nội dung cuộc họp và nhận câu trả lời có trích dẫn, để không phải nghe lại toàn bộ. | Câu trả lời kèm lượt nguồn nghe lại được. Khi không có bằng chứng, hệ thống nói không tìm thấy thay vì bịa. Câu trả lời cũ được đánh dấu khi bản chép lời đã thay đổi. | Nên có |
| US09 | Là người ghi biên bản, tôi muốn xuất kết quả ra PDF, Markdown hoặc phụ đề SRT, để gửi cho nhóm hoặc gắn vào video. | Tệp xuất phản ánh bản đã sửa. Biên bản cũ không được xuất như nội dung hiện hành. Sao chép được danh sách việc cần làm. | Bắt buộc |

US06 và US08 cần một dịch vụ LLM. Khi LLM chưa được cấu hình, US01–US05 và US09 vẫn hoạt động đầy đủ trên bản chép lời. Hình 3.1 tổng hợp các user story dưới dạng biểu đồ ca sử dụng.

![Hình 3.1. Các chức năng chính của sản phẩm](diagrams/01-use-case.png)

Hình 3.1 cho thấy chín chức năng của người dùng, ứng với các user story US01–US09; dịch vụ LLM bên ngoài tham gia tạo biên bản và hỏi đáp.

### 3.1.2. Yêu cầu phi chức năng

Ngoài chức năng, sản phẩm phải đáp ứng bốn nhóm yêu cầu phi chức năng ở Bảng 3.2; cột cuối nêu cách kiểm chứng từng yêu cầu.

Bảng 3.2. Yêu cầu phi chức năng

| Nhóm | Yêu cầu | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | Xử lý nhanh hơn thời gian thực (RTF < 1) trên GPU 4 GB; bộ nhớ GPU vừa 4 GB | Đo thời gian và bộ nhớ đỉnh trên cuộc họp thật (Mục 3.9) |
| Toàn vẹn dữ liệu | Kết quả gốc của mô hình không bị ghi đè; mọi sửa đổi có lịch sử | Sửa, tải lại trang, khởi động lại ứng dụng rồi đối chiếu bản gốc |
| Dễ dùng | Người dùng biết nên nghe lại đoạn nào và vì sao; hoạt động được trên điện thoại | Kịch bản soát trên giao diện máy tính và điện thoại (Mục 3.5) |
| Triển khai | Chạy được bằng một lệnh trên máy có Docker, có bản CPU và GPU | Dựng và kiểm tra Docker Compose (Mục 3.4) |

## 3.2. Thiết kế hệ thống

### 3.2.1. Luồng sử dụng

Hình 3.2 thể hiện các bước người dùng đi qua, từ khi tải bản ghi đến khi xuất biên bản.

![Hình 3.2. Luồng sử dụng sản phẩm](figures/3-2-luong-su-dung.png)

Sau khi tải bản ghi lên và chờ hệ thống xử lý, người dùng đặt tên cho từng người nói trước, vì tên này được dùng trong biên bản và danh sách việc. Tiếp theo là vòng soát: hệ thống lần lượt đưa ra các đoạn cần nghe lại để người dùng xác nhận hoặc sửa. Nếu bản chép lời thay đổi sau khi biên bản đã được tạo, người dùng tạo lại biên bản từ bản đã sửa rồi mới chốt và xuất.

### 3.2.2. Kiến trúc

Kiến trúc của hệ thống được thể hiện ở Hình 3.3.

![Hình 3.3. Kiến trúc hệ thống](diagrams/03-components.png)

Hệ thống gồm ba phần chính. Giao diện web viết bằng Next.js gọi tới API viết bằng FastAPI. Khi nhận tệp, API trả về mã phiên ngay rồi đưa phiên vào hàng chờ, còn một worker chạy nền lần lượt lấy từng phiên ra xử lý qua các bước ở Mục 2.2. Vì mỗi lúc chỉ xử lý một phiên, GPU chỉ phải chứa một mô hình lớn tại một thời điểm, phù hợp với GPU 4 GB của máy thử nghiệm.

Dữ liệu được lưu ở hai nơi. Bản ghi và kết quả gốc của mô hình nằm trong kho tệp, còn trạng thái phiên, các bản sửa, tên người nói và lịch sử chỉnh sửa nằm trong SQLite. Khi hiển thị, hệ thống ghép kết quả gốc với các bản sửa, nên thao tác của người dùng không ghi đè lên đầu ra của mô hình. Mỗi lần người dùng sửa, bản chép lời được tăng số phiên bản. Biên bản và câu trả lời hỏi đáp ghi lại phiên bản mà chúng dựa vào, nhờ đó hệ thống biết khi nào chúng đã cũ. Cách này cũng giúp phát hiện hai người cùng sửa một lượt: bản sửa gửi lên từ một phiên bản đã cũ sẽ bị từ chối thay vì ghi đè.

### 3.2.3. Luồng xử lý một bản ghi

Hình 3.4 thể hiện trình tự xử lý một bản ghi, từ khi tải lên đến khi có biên bản.

![Hình 3.4. Trình tự xử lý một bản ghi](diagrams/05-sequence-processing.png)

Sau khi tải lên, giao diện định kỳ hỏi API về trạng thái phiên và hiển thị bước đang chạy, nên người dùng có thể rời trang trong lúc chờ. Trong worker, bước phân người nói tạo ra khoảng thời gian nói của từng người; bước phiên âm dựa vào đó dựng mặt nạ và cho DiCoW chép lời lần lượt từng người; bước đánh dấu chấm điểm và chọn lượt cần soát; bước tạo biên bản chỉ chạy khi có cấu hình LLM.

## 3.3. Giao diện sản phẩm

Các hình dưới đây được chụp từ ứng dụng khi xử lý một cuộc họp mẫu dài 2 phút có ba người nói. Hình 3.5 và Hình 3.6 là hai màn hình người dùng gặp đầu tiên.

![Hình 3.5. Màn hình tải bản ghi](figures/3-ui-01-upload.png)

Màn hình đầu liệt kê các cuộc họp đã xử lý và có vùng kéo thả để tải bản ghi mới, kèm ba bước người dùng sẽ đi qua.

![Hình 3.6. Màn hình theo dõi tiến trình xử lý](figures/3-ui-02-processing.png)

Trong lúc xử lý, thanh tiến trình cho biết bước nào đang chạy và thời gian còn lại ước tính (US01).

Sau khi xử lý xong, người dùng làm việc chủ yếu trên màn hình ở Hình 3.7.

![Hình 3.7. Màn hình làm việc chính](figures/3-ui-03-workspace.png)

Bên trái là biên bản, gồm quyết định và việc cần làm. Mỗi ý có mốc thời gian nguồn để bấm nghe lại, và ý nào dựa trên đoạn chưa soát thì mang nhãn "Nguồn chưa rõ" (US06, US07). Bên phải là bản chép lời theo người nói, trong đó lượt cần soát được gạch chân chấm (US02, US03). Phía dưới là trình phát có dải màu cho biết ai nói lúc nào.

Bấm "Soát ngay" sẽ mở chế độ soát ở Hình 3.8.

![Hình 3.8. Chế độ soát các đoạn cần nghe lại](figures/3-ui-04-review.png)

Chế độ soát lần lượt hiện từng đoạn được đánh dấu, ưu tiên những đoạn mà biên bản dựa vào, và cho biết đoạn đó ảnh hưởng tới mục nào của biên bản. Đoạn được phát kèm một chút âm thanh trước và sau cùng câu liền kề để người dùng nắm ngữ cảnh. Người dùng xác nhận hoặc sửa chỉ bằng một phím (US03).

Hình 3.9 và Hình 3.10 là hai thao tác chỉnh sửa.

![Hình 3.9. Sửa một lượt nói](figures/3-ui-05-edit.png)

Người dùng sửa chữ hoặc đổi người nói của một lượt ngay trong bản chép lời (US04).

![Hình 3.10. Đặt tên và gộp người nói](figures/3-ui-06-speakers.png)

Ở bước đặt tên, mỗi giọng có nút nghe thử, tỷ lệ thời lượng nói và một câu tiêu biểu để người dùng nhận ra. Nếu một người bị tách nhầm thành hai giọng, người dùng gộp lại bằng mục "Cùng một người với giọng khác?" (US05).

Cuối cùng là hỏi đáp và xuất kết quả (Hình 3.11 và Hình 3.12).

![Hình 3.11. Hỏi đáp về nội dung cuộc họp](figures/3-ui-07-ask.png)

Câu trả lời kèm các lượt nói nguồn có thể bấm để nghe lại; câu trả lời dựa trên đoạn chưa soát mang nhãn "Cần xác nhận" (US08).

![Hình 3.12. Xuất kết quả và tạo lại biên bản](figures/3-ui-08-export.png)

Menu cho phép xuất PDF, Markdown, phụ đề SRT, sao chép danh sách việc, chọn mẫu và tạo lại biên bản (US06, US09).

## 3.4. Đóng gói và triển khai

### 3.4.1. Cơ sở

Hệ thống được đóng gói bằng container. Mỗi container chứa ứng dụng cùng các thư viện nó cần và chạy như một tiến trình riêng, nhẹ hơn máy ảo vì dùng chung nhân hệ điều hành với máy chủ. Docker Compose cho phép mô tả nhiều container trong một tệp cấu hình và để chúng gọi nhau qua mạng nội bộ. Khi đưa ra Internet, ứng dụng đứng sau một reverse proxy (Caddy) lo việc kết nối HTTPS.

### 3.4.2. Đóng gói của hệ thống

Hệ thống được đóng gói thành hai dịch vụ (Bảng 3.3). Dịch vụ api chứa API, worker và các mô hình, cùng một môi trường Python riêng cho DiCoW để tránh xung đột thư viện; dịch vụ này có hai bản dựng, một cho máy chỉ có CPU và một dùng GPU. Dịch vụ web chứa giao diện Next.js.

Bảng 3.3. Các dịch vụ trong Docker Compose

| Dịch vụ | Nội dung | Cổng | Ghi chú |
|---|---|---|---|
| api | FastAPI, worker, DiariZen, DiCoW | 8000, chỉ trong mạng nội bộ | Lưu dữ liệu, kết quả và mô hình đã tải; tự kiểm tra trạng thái định kỳ |
| web | Giao diện Next.js | 3000, chỉ mở trong máy chủ | Chạy sau khi api sẵn sàng; chuyển các yêu cầu /api sang api |

Mô hình triển khai được thể hiện ở Hình 3.13.

![Hình 3.13. Mô hình triển khai bằng Docker Compose](diagrams/09-deployment.png)

Hai dịch vụ api và web chạy trong container và nối với nhau qua mạng nội bộ. Container api dùng được GPU của máy chủ, còn trình duyệt truy cập qua reverse proxy có HTTPS.

Ở lần chạy đầu, mô hình DiariZen và DiCoW được tải về và lưu lại, nên các lần sau không phải tải lại. Khóa truy cập dịch vụ ngoài được đọc từ tệp cấu hình riêng, không đóng gói vào image. Cổng web chỉ mở trong máy chủ, nên mọi truy cập từ Internet đều phải đi qua reverse proxy.

Bản CPU đã được dựng và chạy thử qua Docker Compose, với API, giao diện và trang triển khai đều hoạt động. Bản GPU chưa được kiểm tra trong container, nên các số đo ở Mục 3.7–3.9 được lấy khi chạy trực tiếp trên máy phát triển.

### 3.4.3. Môi trường thử nghiệm

Hệ thống được phát triển và đo trên máy tính xách tay có GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, chạy Linux. DiCoW chạy trong môi trường Python riêng, với mã nguồn của tác giả được giữ cố định ở một phiên bản. Bước tạo biên bản dùng mô hình gemini-3-flash qua giao diện tương thích OpenAI.

## 3.5. Kiểm thử chức năng

Bảng 3.4 liệt kê các bộ kiểm thử tự động và user story mà chúng kiểm tra. Kiểm thử giao diện chạy trên trình duyệt thật với API mô phỏng và tệp âm thanh mẫu, đi theo đúng các bước trong tiêu chí chấp nhận ở Bảng 3.1.

Bảng 3.4. Kết quả kiểm thử tự động (chạy ngày 30/11/2026)

| Nhóm kiểm thử | Nội dung chính | User story | Kết quả |
|---|---|---|---|
| Giao diện (Playwright) | Tải tệp, tệp sai định dạng, đang xử lý, lỗi và thử lại | US01 | Đạt |
| Giao diện (Playwright) | Nhảy tới lượt nguồn và phát, tìm kiếm, lặp đoạn, phím tắt | US02, US06 | Đạt |
| Giao diện (Playwright) | Chế độ soát: xác nhận, sửa, cập nhật biên bản theo bản sửa | US03, US06 | Đạt |
| Giao diện (Playwright) | Sửa lời và người nói, xung đột phiên bản, bản ban đầu | US04 | Đạt |
| Giao diện (Playwright) | Nghe thử giọng, đặt tên, gộp người nói, lịch sử | US05 | Đạt |
| Giao diện (Playwright) | Việc cần làm: hoàn thành, người làm, hạn chót; chốt biên bản | US07 | Đạt |
| Giao diện (Playwright) | Hỏi đáp có nguồn, không có bằng chứng, câu trả lời cũ, LLM tắt | US08 | Đạt |
| Giao diện (Playwright) | Xuất Markdown, sao chép danh sách việc; bố cục điện thoại | US09 | Đạt |
| Python (pytest), 187 ca | Tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, đánh dấu lượt cần soát, API, biên bản, hỏi đáp, xuất tệp | Tất cả | 184 đạt, 3 bỏ qua |
| Kiểm tra mã (Ruff, TypeScript) | Định dạng và kiểu | — | Đạt |

Tám nhóm kiểm thử giao diện gồm 12 kịch bản, tất cả đều đạt. Ba ca pytest bị bỏ qua vì cần môi trường chấm điểm riêng. Các kiểm thử dùng mô hình giả để kiểm tra luồng dữ liệu, không đo chất lượng nhận dạng; chất lượng được đánh giá ở các mục sau.

## 3.6. Thiết kế thực nghiệm

Thực nghiệm so sánh ba hệ: hệ chính DiariZen + DiCoW và hai hệ cắt đoạn cùng dùng PhoWhisper để chép lời, một hệ phân người nói bằng ECAPA tự cài đặt, một hệ dùng Pyannote. Cả ba chạy trên cùng tệp âm thanh, tắt bước tạo biên bản và được chấm bằng cùng thước đo. Trong các bảng, "DiCoW" chỉ hệ chính, "ECAPA" và "Pyannote" chỉ hai hệ cắt đoạn. Ràng buộc chống lặp của hai mô hình nhận dạng không hoàn toàn giống nhau, nên cần lưu ý điểm này khi so sánh chất lượng chép chữ.

Dữ liệu chính là các hội thoại ghép từ câu đọc của bộ VIVOS [10]. Mỗi hội thoại gồm 18 câu của ba người. Vì biết trước câu nào của ai và được đặt ở đâu, ta có sẵn cả lời tham chiếu lẫn nhãn người nói tham chiếu. Mỗi hội thoại được dựng ở ba mức chồng tiếng (0%, 15%, 30%) và ba mức nhiễu (sạch, SNR 15 dB, SNR 5 dB), tạo thành 9 điều kiện trên cùng một nội dung. Nhiễu được trộn theo công thức (1-1), trong đó công suất tiếng nói chỉ tính trên phần có tiếng để khoảng lặng không làm lệch mức nhiễu.

Dữ liệu ghép được chia thành hai tập với những người nói khác nhau. Tập pilot gồm 2 hội thoại (18 phiên). Tập dev gồm 4 hội thoại (30 phiên, do giới hạn thời gian chạy nên hội thoại cuối chỉ dựng ở 3 điều kiện). Mỗi phiên dài khoảng một phút. Tập dev chỉ dùng để chọn một tham số của hệ cắt đoạn và thử hiệu chỉnh trọng số đánh dấu, còn DiariZen và DiCoW giữ nguyên cấu hình gốc. Kết quả được báo cáo riêng cho từng tập. Khi so sánh ba hệ trên cả 6 hội thoại, khoảng tin cậy được ước lượng bằng bootstrap theo hội thoại, vì các điều kiện của cùng một hội thoại dùng chung nội dung.

Để kiểm tra trên dữ liệu gần với cuộc họp hơn, em dùng mô hình tổng hợp tiếng nói Kokoro [11] đọc ba kịch bản họp có từ ba đến năm người, mỗi kịch bản dựng ở bốn điều kiện: sạch, chồng tiếng, nhiễu SNR 5 dB và chồng tiếng kèm nhiễu. Ngoài ra còn có tám bản ghi cuộc họp thật dài 10–47 phút, trong đó một bản (ký hiệu COSV) có bản chép tay đầy đủ để tính WER. Các bản ghi thật chỉ dùng để đánh giá nội bộ, không công bố kèm báo cáo, và người nói được gọi bằng nhãn thay vì tên thật. Khi bật tạo biên bản, bản chép lời được gửi tới dịch vụ LLM bên ngoài, nên người dùng có thể tắt tính năng này hoặc thay bằng một mô hình chạy cục bộ.

Để trả lời RQ2, mỗi phiên được chạy hai lần với cùng mô hình nhận dạng: một lần dùng nhãn người nói do hệ thống dự đoán, một lần dùng nhãn tham chiếu (gọi là oracle). Phần cpWER giảm đi khi chuyển sang nhãn tham chiếu, ký hiệu Δ cpWER, cho biết bao nhiêu lỗi đến từ khâu phân người nói.

## 3.7. Kết quả RQ1 và RQ2: so sánh hai hướng tiếp cận

Bảng 3.5 tổng hợp kết quả trung bình của ba hệ trên hai tập. Cột "Gán nhầm" là thành phần gán nhầm người nói của DER tính ở chế độ nới (dung sai 0,25 giây, bỏ vùng nói chồng). Hình 3.14 biểu diễn cpWER theo từng điều kiện, gộp cả hai tập.

Bảng 3.5. Kết quả trung bình của ba hệ trên dữ liệu ghép từ VIVOS

| Hệ | Tập | DER chặt | Gán nhầm (nới) | WER | cpWER | cpWER oracle | Δ cpWER | Đếm đúng người |
|---|---|---|---|---|---|---|---|---|
| DiCoW | pilot | 0,371 | 0,075 | 0,221 | 0,399 | 0,235 | +0,164 | 13/18 |
| ECAPA | pilot | 0,330 | 0,053 | 0,177 | 0,270 | 0,211 | +0,058 | 7/18 |
| Pyannote | pilot | 0,393 | 0,132 | 0,163 | 0,443 | 0,211 | +0,232 | 11/18 |
| DiCoW | dev | 0,290 | 0,127 | 0,253 | 0,488 | 0,243 | +0,244 | 29/30 |
| ECAPA | dev | 0,453 | 0,286 | 0,258 | 0,845 | 0,235 | +0,609 | 7/30 |
| Pyannote | dev | 0,501 | 0,362 | 0,247 | 0,928 | 0,235 | +0,693 | 5/30 |

Về chất lượng chép chữ, mỗi hướng mạnh ở một vùng. Khi dùng nhãn người nói tham chiếu để loại bỏ lỗi phân người nói (Hình 3.15), PhoWhisper chép đúng hơn DiCoW ở hội thoại không chồng tiếng, với cpWER 0,105 so với 0,195. Điều này hợp lý vì PhoWhisper được tinh chỉnh riêng cho tiếng Việt. Khi mức chồng tiếng tăng lên 30%, thứ tự đảo ngược: cpWER của PhoWhisper tăng lên 0,367, còn DiCoW chỉ lên 0,292. Nguyên nhân là đoạn cắt đưa cho PhoWhisper chứa cả hai giọng, trong khi DiCoW nghe toàn bộ âm thanh cùng mặt nạ nên vẫn tách được lời người mục tiêu. Kết quả này phù hợp với nhận định của bài báo DiCoW [1].

![Hình 3.14. cpWER của ba hệ ở 9 điều kiện chồng tiếng và nhiễu](figures/4-1-cpwer-dieu-kien.png)

Mỗi nhóm cột là một điều kiện, cột càng thấp càng tốt. DiCoW (xanh dương) thấp nhất ở 7/9 điều kiện; số liệu gộp 48 phiên của hai tập pilot và dev.

![Hình 3.15. cpWER khi biết đúng người nói, theo mức chồng tiếng](figures/4-2-oracle-chong-tieng.png)

Khi không chồng tiếng, PhoWhisper sai ít hơn; khi chồng tiếng 30%, DiCoW sai ít hơn.

Về phân người nói, DiCoW ổn định nhất giữa hai tập. Trên pilot, ECAPA có cpWER thấp nhất (0,270). Sang tập dev, cả hai hệ cắt đoạn đều kém hẳn: ECAPA chỉ đếm đúng số người ở 7/30 phiên và thường gộp hai người thành một, Pyannote đếm đúng 5/30 phiên. Lúc này WER vẫn khoảng 0,25 nhưng cpWER lên tới 0,85–0,93, nghĩa là lời được chép đúng nhưng bị gán sai người. ECAPA dùng cùng một ngưỡng phân cụm cho cả hai tập, cho thấy ngưỡng cố định khó dùng chung cho những nhóm người nói khác nhau. DiariZen không phụ thuộc ngưỡng phân cụm và đếm đúng số người ở 42/48 phiên.

Xét theo từng điều kiện (Hình 3.14), DiCoW tốt nhất ở 7/9 điều kiện, hai ngoại lệ đều ở mức nhiễu SNR 5 dB. Gộp cả 6 hội thoại, DiCoW tốt hơn Pyannote một cách có ý nghĩa thống kê, với cpWER thấp hơn 0,292 (khoảng tin cậy 95% từ 0,133 đến 0,452). So với ECAPA, cpWER của DiCoW thấp hơn 0,175 nhưng khoảng tin cậy chứa 0, nên với 6 hội thoại chưa thể khẳng định DiCoW tốt hơn. Vì vậy, đề tài chọn DiCoW làm hệ chính vì kết quả ổn định giữa các nhóm người nói và xử lý nói chồng tốt hơn, chứ không phải vì nó tốt nhất ở mọi điều kiện.

Nhiễu mạnh là điểm yếu rõ nhất của cả ba hệ. Ở SNR 5 dB, WER tăng thêm 0,1–0,3 và khâu phân người nói gán nhầm nhiều hơn; cpWER của DiCoW tăng từ khoảng 0,25 ở điều kiện sạch lên 0,63–0,75. Khi có nhiễu, DiariZen hay gộp người, còn ECAPA lại hay tách một người thành nhiều cụm.

Với RQ2, trên tập dev, Δ cpWER của DiCoW là 0,244, còn của hai hệ cắt đoạn là 0,61–0,69. Như vậy ở cả ba hệ, phần lớn lỗi của bản chép lời theo người nói đến từ khâu phân người nói chứ không phải từ khâu chép chữ. Nhãn tham chiếu tính cả khoảng lặng đầu và cuối câu, nên DER luôn có một phần bỏ sót gần như cố định; vì vậy DER chỉ nên dùng để so sánh tương đối giữa các hệ.

Trên 12 phiên họp tổng hợp, xu hướng cũng tương tự (Bảng 3.6).

Bảng 3.6. Kết quả trung bình trên cuộc họp tổng hợp (12 phiên)

| Hệ | Đếm đúng người | WER | cpWER | DER chặt |
|---|---|---|---|---|
| DiCoW | 4/12 | 0,139 | 0,551 | 0,258 |
| ECAPA | 3/12 | 0,118 | 0,930 | 0,507 |
| Pyannote | 2/12 | 0,124 | 0,681 | 0,367 |

Xu hướng giống dữ liệu VIVOS: PhoWhisper chép chữ tốt hơn, nhưng DiCoW có cpWER thấp nhất nhờ phân người nói tốt hơn. Ở điều kiện sạch, DiariZen đếm đúng người ở họp 3 và 4 người; khi thêm nhiễu SNR 5 dB, cả ba hệ đều đếm sai ở mọi cuộc họp và cpWER tăng lên 0,73–0,97.

## 3.8. Kết quả RQ3: đánh dấu lượt cần soát

Với ngân sách soát 20% thời lượng nói, một lượt được coi là sai khi WER của lượt vượt 0,3. Precision P là tỷ lệ lượt sai trong các lượt được chọn, Recall R là tỷ lệ lượt sai được chọn trong toàn bộ lượt sai:

$$F_1 = \frac{2PR}{P+R}$$ (3-1)

Bảng 3.7 so sánh bốn biến thể. Cột "còn sai" là tỷ lệ từ tham chiếu vẫn sai sau khi các lượt được chọn đã được sửa đúng.

Bảng 3.7. Chất lượng đánh dấu lượt cần soát ở ngân sách 20%

| Biến thể | DiCoW pilot F1 | DiCoW pilot còn sai | DiCoW họp tổng hợp F1 | DiCoW họp tổng hợp còn sai | ECAPA pilot F1 | Pyannote pilot F1 |
|---|---|---|---|---|---|---|
| Chọn ngẫu nhiên | 0,430 | 0,331 | 0,263 | 0,505 | 0,284 | 0,257 |
| Chỉ tín hiệu ASR | 0,514 | 0,305 | 0,398 | 0,491 | 0,523 | 0,525 |
| Không dùng tín hiệu người nói | 0,560 | 0,296 | 0,496 | 0,491 | 0,647 | 0,629 |
| Đầy đủ | 0,558 | 0,295 | 0,507 | 0,462 | 0,584 | 0,562 |

Trên pilot, trước khi soát có 40,1% từ tham chiếu bị sai. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ này xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Trên họp tổng hợp, tỷ lệ giảm từ 56,8% xuống 46,2%, so với 50,5% khi chọn ngẫu nhiên. Hình 3.16 biểu diễn kết quả theo ngân sách soát.

Xác suất từng từ mà em bổ sung cho DiCoW là tín hiệu giúp biến thể chỉ dùng ASR vượt rõ chọn ngẫu nhiên; trước khi bổ sung, hai biến thể này cho kết quả như nhau. Nhóm tín hiệu người nói thì cho kết quả khác nhau giữa hai hướng. Ở hệ cắt đoạn, thêm biên phân cụm làm F1 giảm (ECAPA từ 0,647 xuống 0,584), vì khi phân cụm sai thì biên cũng không phản ánh đúng lỗi. Ở DiCoW, tín hiệu lấy từ mặt nạ STNO không làm giảm F1 trên pilot và làm F1 tăng trên họp tổng hợp, nơi lỗi lọt lời và đếm thiếu người khá phổ biến. Tuy vậy, tiêu chí đặt ra từ đầu là bản đầy đủ phải tốt hơn rõ rệt bản chỉ dùng ASR ở ít nhất 6/9 điều kiện, và kết quả chỉ đạt ở 2/9 điều kiện. Thử hiệu chỉnh trọng số trên dev cũng không cải thiện kết quả, nên hệ thống giữ trọng số mặc định. Tóm lại, cơ chế đánh dấu chọn lượt cần soát tốt hơn rõ rệt so với chọn ngẫu nhiên ở cả ba hệ, còn đóng góp riêng của tín hiệu người nói cần thêm dữ liệu để khẳng định.

![Hình 3.16. Tỷ lệ từ còn sai theo phần thời lượng được soát](figures/4-3-rui-ro-ty-le-soat.png)

Trục ngang là phần thời lượng được nghe lại, trục dọc là tỷ lệ từ còn sai. Các đường chọn theo tín hiệu tin cậy nằm dưới đường chọn ngẫu nhiên, nhất là quanh mức 20%.

## 3.9. Cuộc họp thật, biên bản và hiệu năng

Trên bản ghi COSV dài 46,9 phút có bản chép tay, DiCoW đạt WER 29,17%, thấp hơn PhoWhisper chạy trên cùng nhãn người nói (36,48%). Với bảy cuộc họp thật còn lại, lỗi nghiêm trọng nhất là DiCoW lặp đi lặp lại một cụm từ hàng trăm lần, gặp ở 3/7 cuộc họp. Ràng buộc chống lặp nêu ở Mục 2.2 đã loại bỏ hiện tượng này mà gần như không làm tăng WER. Các lỗi còn lại là đếm thiếu người ở cuộc họp đông người và nhận sai tên riêng, thuật ngữ, ví dụ "phai" thay cho "file", "report" thay cho "repo". Đây cũng là lý do giao diện cho phép nhập trước danh sách người dự họp để gợi ý tên.

Biên bản được tạo bằng gemini-3-flash trên năm cuộc họp thật và được em đối chiếu thủ công với bản ghi. Các biên bản nắm được những quyết định và việc cần làm chính, và em không thấy trường hợp nào bịa ra người phụ trách hay thời hạn. Đây mới là đánh giá định tính, chưa có thang chấm. Lỗi trong biên bản chủ yếu bắt nguồn từ lỗi nhận dạng tên và thuật ngữ chứ không phải do LLM.

Về hiệu năng, trên RTX 3050 Laptop 4 GB, hệ chính xử lý một cuộc họp 15 phút trong khoảng 3,5–4 phút (RTF 0,22–0,26), trong đó phân người nói chiếm phần lớn thời gian. Bộ nhớ GPU dùng tối đa khoảng 2,2 GB. Cả hai chỉ số đều đạt yêu cầu ở Bảng 3.2.

# KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 1. Kết quả đạt được

Đề tài đã xây dựng được hệ thống phiên âm cuộc họp tiếng Việt theo người nói dựa trên DiariZen và DiCoW, có cơ chế đánh dấu lượt cần soát và giao diện web đáp ứng chín user story, từ tải bản ghi, soát sửa, đặt tên người nói đến tạo biên bản có dẫn chứng, hỏi đáp và xuất kết quả. Sản phẩm được đóng gói bằng Docker Compose và xử lý một cuộc họp 15 phút trong khoảng 4 phút trên GPU máy tính xách tay 4 GB. Để đánh giá, đề tài tự tạo bộ hội thoại tiếng Việt có đáp án và so sánh hệ chính với hai hệ cắt đoạn trên cùng dữ liệu. Ba câu hỏi nghiên cứu được trả lời như sau:

- RQ1. Khi biết đúng ai nói lúc nào, PhoWhisper chép tốt hơn DiCoW ở hội thoại không nói chồng, còn DiCoW tốt hơn khi mức nói chồng tăng lên. Điều này phù hợp với nhận định của bài báo DiCoW, nay được kiểm tra trên dữ liệu tiếng Việt mô phỏng. Nhiễu mạnh là điều kiện khó nhất với cả ba hệ.
- RQ2. Phân người nói là nguồn lỗi lớn nhất của bản chép lời theo người nói. DiariZen ổn định hơn hai hệ phân cụm, đếm đúng số người ở 42/48 phiên, trong khi hai hệ cắt đoạn kém hẳn khi chuyển sang tập người nói khác. DiCoW tốt nhất ở 7/9 điều kiện; chênh lệch so với Pyannote có ý nghĩa thống kê, còn so với ECAPA thì chưa khẳng định được.
- RQ3. Cơ chế đánh dấu chọn lượt cần soát tốt hơn chọn ngẫu nhiên ở cả ba hệ. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ từ còn sai từ 40,1% xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Tín hiệu khớp người nói do đề tài đề xuất không làm giảm chất lượng đánh dấu, nhưng chưa đạt tiêu chí đặt ra nên đóng góp riêng của nó chưa được khẳng định.

## 2. Hạn chế

- Dữ liệu có đáp án chủ yếu là hội thoại ghép và giọng tổng hợp, số hội thoại gốc ít nên khoảng tin cậy còn rộng.
- Câu đọc trong VIVOS gần với dữ liệu PhoWhisper được tinh chỉnh, nên lợi thế của PhoWhisper ở vùng không nói chồng có thể không giữ nguyên trên họp thật.
- Phân người nói còn đếm thiếu người khi nhiễu mạnh hoặc khi cuộc họp đông người, và DiCoW khó khôi phục lời mà bộ phân người nói bỏ sót.
- Mô hình chưa được tinh chỉnh cho tiếng Việt hội họp, nên tên riêng và thuật ngữ còn nhận sai.
- Chưa đo công sức soát sửa của người dùng thật; chất lượng biên bản mới được đánh giá định tính; ứng dụng chưa có tài khoản người dùng.

## 3. Hướng phát triển

- Thu thập dữ liệu họp tiếng Việt thật có nhãn để đánh giá lại các câu hỏi nghiên cứu ngoài dữ liệu mô phỏng.
- Tinh chỉnh DiCoW cho tiếng Việt, hoặc chọn bộ nhận dạng theo mức nói chồng để tận dụng điểm mạnh của cả hai hướng.
- Cho người dùng nhập trước số người dự họp, danh sách tên và thuật ngữ để giảm lỗi đếm người và nhận sai tên.
- Hiệu chỉnh trọng số đánh dấu trên dữ liệu thật và đo thời gian soát sửa khi có và không có đánh dấu.

# TÀI LIỆU THAM KHẢO

[1] A. Polok et al., "DiCoW: Diarization-conditioned Whisper for target speaker automatic speech recognition," *arXiv preprint arXiv:2501.00114*, 2024.

[2] X. Huang et al., *Spoken Language Processing: A Guide to Theory, Algorithm, and System Development*. Upper Saddle River, NJ: Prentice Hall, 2001.

[3] A. Radford et al., "Robust speech recognition via large-scale weak supervision," in *Proc. ICML*, 2023, pp. 28492–28518.

[4] T.-T. Le et al., "PhoWhisper: Automatic speech recognition for Vietnamese," *arXiv preprint arXiv:2406.02555*, 2024.

[5] B. Desplanques et al., "ECAPA-TDNN: Emphasized channel attention, propagation and aggregation in TDNN based speaker verification," in *Proc. Interspeech*, 2020, pp. 3830–3834.

[6] J. Han et al., "Leveraging self-supervised learning for speaker diarization," *arXiv preprint arXiv:2409.09408*, 2024.

[7] S. Watanabe et al., "CHiME-6 challenge: Tackling multispeaker speech recognition for unsegmented recordings," *arXiv preprint arXiv:2004.09249*, 2020.

[8] Silero Team, "Silero VAD: Pre-trained enterprise-grade voice activity detector," *GitHub repository*, 2024. [Online]. Available: https://github.com/snakers4/silero-vad. [Accessed: 30/11/2026].

[9] H. Bredin, "pyannote.audio 2.1 speaker diarization pipeline: principle, benchmark, and recipe," in *Proc. Interspeech*, 2023, pp. 1983–1987.

[10] H. T. Luong and H. Q. Vu, "A non-expert Kaldi recipe for Vietnamese speech recognition system," in *Proc. WLSI/OIAF4HLT*, 2016, pp. 51–55.

[11] hexgrad, "Kokoro-82M," *Hugging Face model card*, 2025. [Online]. Available: https://huggingface.co/hexgrad/Kokoro-82M. [Accessed: 30/11/2026].
