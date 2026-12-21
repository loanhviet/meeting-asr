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
