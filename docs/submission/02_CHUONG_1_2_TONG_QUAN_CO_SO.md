# CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI

## 1.1. Lý do chọn đề tài

Họp là hình thức làm việc phổ biến của nhóm sinh viên, nhóm dự án và tổ chức. Sau cuộc họp, người ghi biên bản phải nghe lại bản ghi để xác định ai đã nói gì, nhóm đã thống nhất điều gì và ai nhận việc gì. Với cuộc họp 30 phút có bốn đến năm người, việc nghe lại và ghi chép thường mất nhiều thời gian hơn chính cuộc họp, trong khi các chi tiết quan trọng như người phụ trách hay thời hạn rất dễ bị bỏ sót.

Các dịch vụ chép lời tự động hiện nay hỗ trợ tốt bản ghi một người nói rõ ràng. Họp nhóm khó hơn ở ba điểm. Thứ nhất, nhiều người nói xen kẽ và đôi khi nói chồng lên nhau. Thứ hai, ghi âm thường dùng micro laptop hoặc điện thoại đặt giữa bàn nên có nhiễu và tiếng vọng. Thứ ba, tiếng Việt trong môi trường học tập và công nghệ hay xen thuật ngữ tiếng Anh. Kết quả nhận dạng vì vậy luôn có lỗi, và người dùng không biết nên tin đoạn nào.

Đề tài xây dựng một trợ lý biên bản họp tiếng Việt. Hệ thống trả lời câu hỏi "ai nói, nói gì, lúc nào", chủ động chỉ ra những lượt nói có khả năng sai để người dùng ưu tiên nghe lại, sau đó dùng mô hình ngôn ngữ lớn (LLM) soạn biên bản có trích dẫn nguồn. Người dùng vẫn là người xác nhận cuối cùng; hệ thống giúp rút ngắn thời gian soát thay vì thay thế việc soát.

## 1.2. Mục tiêu đề tài

- Xây dựng hệ thống phiên âm bản ghi cuộc họp tiếng Việt, gắn nhãn người nói và mốc thời gian cho từng lượt nói.
- Thiết kế cơ chế đánh dấu lượt nói cần soát, kèm lý do, kết hợp tín hiệu từ nhận dạng tiếng nói và từ phân người nói. Đây là đóng góp riêng của đề tài.
- Xây dựng một hệ đối chứng theo hướng cắt đoạn (cascaded) gồm trích embedding ECAPA, phân cụm và gán vùng chồng tiếng do nhóm tự cài đặt, để so sánh với hướng nhận dạng theo người nói mục tiêu của bài báo tham chiếu trên cùng dữ liệu tiếng Việt.
- Xây dựng website cho phép tải tệp, theo dõi tiến độ, nghe lại, sửa nội dung, đổi tên hoặc gộp người nói và xuất kết quả.
- Mở rộng chức năng tạo biên bản gồm tóm tắt, quyết định, việc cần làm, và hỏi đáp về cuộc họp; mọi ý đều kèm mã lượt nói làm nguồn.
- Đánh giá chất lượng nhận dạng và hiệu quả của cơ chế đánh dấu trên dữ liệu có tham chiếu.

## 1.3. Đối tượng và phạm vi

Đối tượng là bản ghi cuộc họp tiếng Việt nhiều người nói, xử lý sau khi cuộc họp kết thúc. Phạm vi hướng tới cuộc họp 2–6 người, dài khoảng 3–30 phút, định dạng WAV, MP3 hoặc M4A; âm thanh được chuẩn hóa về một kênh, 16 kHz. Mốc 30 phút là phạm vi đánh giá và ngưỡng cảnh báo, không phải giới hạn tải lên.

Đề tài không đặt mục tiêu nhận dạng thời gian thực, nhận diện danh tính thật của người nói, huấn luyện lại mô hình hay quản lý tài khoản nhiều người dùng. Nhãn SPEAKER_XX chỉ phân biệt các giọng trong cùng một bản ghi; tên hiển thị do người dùng đặt.

## 1.4. Phương pháp và câu hỏi nghiên cứu

Đề tài không huấn luyện lại mô hình. Mô hình đã huấn luyện sẵn (pretrained) được dùng làm khối thành phần. Phần việc của đề tài gồm: cài đặt một hệ phân người nói theo hướng cắt đoạn làm đối chứng, thiết kế tín hiệu tin cậy để chọn lượt cần soát, xây dựng bộ sinh dữ liệu có kiểm soát mức chồng tiếng và nhiễu, đánh giá hai hướng tiếp cận trên cùng dữ liệu, và xây dựng ứng dụng. Ba câu hỏi nghiên cứu được đặt ra:

- **RQ1:** Chất lượng phân người nói và phiên âm thay đổi thế nào khi tăng mức chồng tiếng và nhiễu, ở hệ cắt đoạn và hệ nhận dạng theo người nói mục tiêu? Thước đo: DER, WER, cpWER.
- **RQ2:** Lỗi phân người nói ảnh hưởng bao nhiêu đến kết quả phiên âm? So sánh cpWER khi dùng nhãn người nói tham chiếu (oracle) và nhãn dự đoán.
- **RQ3:** Kết hợp tín hiệu nhận dạng và tín hiệu phân người nói có giúp chọn đúng lượt cần soát hơn chỉ dùng tín hiệu nhận dạng hay chọn ngẫu nhiên không? Thước đo: Precision, Recall, F1 và đường rủi ro theo tỷ lệ soát.

Dữ liệu đánh giá gồm hội thoại mô phỏng ghép từ các câu nói đơn lẻ có tham chiếu, cuộc họp tổng hợp bằng giọng đọc TTS theo kịch bản, và một số cuộc họp tiếng Việt thật dùng cho đánh giá không cần đáp án.

## 1.5. Đóng góp của đề tài

- **Hệ đối chứng cắt đoạn do nhóm cài đặt.** Tiếng nói được phát hiện bằng VAD, chia cửa sổ 1,5 giây, trích embedding ECAPA-TDNN, phân cụm phân cấp theo khoảng cách cosine; vùng chồng tiếng do bộ phát hiện dự đoán được gán thêm người nói thứ hai dựa trên cửa sổ đơn giọng lân cận. Đoạn của từng người được cắt và đưa vào PhoWhisper.
- **So sánh hai hướng tiếp cận trên tiếng Việt.** Hệ cắt đoạn và hệ DiariZen + DiCoW của bài báo tham chiếu được đánh giá trên cùng ma trận 9 điều kiện chồng tiếng × nhiễu, cùng thước đo và cùng cách tính oracle. Kết quả chỉ ra điều kiện mà mỗi hướng có lợi thế thay vì chỉ báo cáo một hệ.
- **Cơ chế đánh dấu lượt cần soát.** Điểm tin cậy kết hợp tín hiệu nhận dạng và tín hiệu phân người nói, chọn lượt theo ngân sách thời lượng soát. Nhóm bổ sung cho DiCoW hai tín hiệu mà mã tác giả không cung cấp: log-xác suất token theo từng đoạn và tỷ lệ hoạt động của người nói mục tiêu theo mặt nạ STNO.
- **Bộ sinh dữ liệu và giao thức đánh giá.** Hội thoại được ghép theo thiết kế cặp: cùng hạt giống thì cùng nội dung, chỉ đổi lịch chồng tiếng và mức nhiễu, nên so sánh giữa các điều kiện là so sánh ghép cặp. Khoảng tin cậy được ước lượng bằng bootstrap theo hội thoại gốc.
- **Ứng dụng soát sửa biên bản** có trích nguồn tới từng lượt nói, giữ kết quả gốc tách khỏi bản sửa.

## 1.6. Cấu trúc báo cáo

Chương 1 giới thiệu bài toán, mục tiêu, câu hỏi nghiên cứu và đóng góp. Chương 2 trình bày cơ sở lý thuyết theo các nội dung của học phần Xử lý âm thanh và tiếng nói: xử lý tín hiệu, đặc trưng tiếng nói, nhận dạng tiếng nói, nhận dạng người nói, bền vững với nhiễu và các thước đo. Chương 3 phân tích và thiết kế hệ thống. Chương 4 mô tả triển khai và kết quả đánh giá. Chương 5 tổng kết kết quả, hạn chế và hướng phát triển.

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ

Chương này trình bày các khối lý thuyết mà hệ thống sử dụng, theo thứ tự xử lý của tín hiệu: từ âm thanh số, qua đặc trưng, đến nhận dạng nội dung và nhận dạng người nói, rồi tới cách đo chất lượng. Bảng 2.1 liên hệ từng phần với nội dung học phần và giáo trình [10].

Bảng 2.1. Liên hệ giữa nội dung học phần và các khối của hệ thống

| Nội dung học phần | Giáo trình [10] | Thực hành | Sử dụng trong đề tài |
|---|---|---|---|
| Tín hiệu số, lấy mẫu, STFT | Chương 5 | Lab 1 | Chuẩn hóa audio về 16 kHz một kênh (M1) |
| Biểu diễn tiếng nói, thang Mel, MFCC | Chương 6 | Lab 2 | Đặc trưng log-Mel của Whisper, Fbank của ECAPA |
| HMM, mô hình âm học, mô hình ngôn ngữ | Chương 8, 9, 11 | Lab 3 | Bối cảnh của mô hình đầu-cuối; ràng buộc lặp n-gram |
| Thuật toán tìm kiếm khi giải mã | Chương 12, 13 | Lab 3 | Giải mã tham lam và beam search của Whisper |
| Bền vững với môi trường, nhiễu cộng | Chương 10 | Lab 5 | Trộn nhiễu theo SNR khi sinh dữ liệu; phân tích lỗi khi nhiễu |
| Nhận dạng mẫu, phân cụm; nhận dạng người nói | Chương 4; Mục 18.2.7 | Lab 5 | Embedding ECAPA, khoảng cách cosine, ngưỡng phân cụm |
| Tách nguồn khi nói chồng | — | Lab 5 (ICA) | Xử lý chồng tiếng: cắt đoạn so với điều kiện hóa theo người mục tiêu |
| Tổng hợp tiếng nói | Chương 14–16 | Lab 4 | Sinh cuộc họp tổng hợp bằng TTS để có đáp án |
| Quy hoạch động, DTW | Mục 8.2.1 | Lab 2 | Khoảng cách Levenshtein để tính WER |

## 2.1. Tín hiệu tiếng nói số và tiền xử lý

Tín hiệu âm thanh liên tục được lấy mẫu với tần số fs và lượng tử hóa thành dãy x[n]. Theo định lý lấy mẫu, fs phải lớn hơn hai lần tần số cao nhất cần giữ. Năng lượng tiếng nói hữu ích cho nhận dạng tập trung dưới 8 kHz, nên các mô hình nhận dạng hiện đại đều dùng fs = 16 kHz [10]. Bản ghi cuộc họp thường ở 44,1 hoặc 48 kHz, hai kênh, nên bước M1 chuyển về một kênh rồi lấy mẫu lại về 16 kHz. Việc hạ tần số lấy mẫu phải lọc thông thấp chống chồng phổ (anti-aliasing) trước khi bỏ mẫu; hệ thống dùng bộ lấy mẫu lại soxr của FFmpeg với độ chính xác 28 bit, cùng nguyên lý với bài thực hành resampling ở Lab 1.

Mức âm lượng giữa các bản ghi chênh nhau nhiều. M1 chuẩn hóa độ to cảm nhận về −23 LUFS theo khuyến nghị EBU R128; nếu bản ghi quá ngắn để đo độ to thì chuẩn hóa theo biên độ đỉnh, và luôn giới hạn đỉnh ở −1 dBFS để tránh méo do tràn.

## 2.2. Biểu diễn đặc trưng: STFT và log-Mel

Tiếng nói là tín hiệu không dừng nhưng có thể coi là dừng trong khoảng 20–30 ms. Biến đổi Fourier thời gian ngắn (STFT) cắt tín hiệu thành các khung chồng nhau, nhân với cửa sổ w[n] và tính phổ của từng khung [10, Chương 6]:

$$X(m,k) = \sum_{n=0}^{N-1} x[n + mH]\, w[n]\, e^{-j 2\pi k n / N}$$ (2.1)

trong đó m là chỉ số khung, k là chỉ số tần số, N là độ dài cửa sổ và H là bước nhảy. Whisper dùng N = 400 mẫu (25 ms) và H = 160 mẫu (10 ms), tức 100 khung mỗi giây.

Tai người phân biệt tần số thấp tốt hơn tần số cao. Thang Mel mô phỏng đặc tính này:

$$\mathrm{mel}(f) = 2595 \log_{10}\left(1 + \frac{f}{700}\right)$$ (2.2)

Phổ công suất được nhân với B bộ lọc tam giác Hb(k) đặt đều trên thang Mel, rồi lấy logarit để nén dải động:

$$E(m,b) = \log \left( \sum_{k} \left|X(m,k)\right|^2 H_b(k) \right), \quad b = 1, \dots, B$$ (2.3)

Ma trận E là log-Mel spectrogram. PhoWhisper-medium dùng B = 80 bộ lọc, DiCoW (dựa trên Whisper large-v3-turbo) dùng B = 128. Lấy biến đổi cosine rời rạc (DCT) của E và giữ 12–13 hệ số đầu cho ra MFCC, đặc trưng đã dùng ở Lab 2 với DTW. Mô hình mạng nơ-ron sâu hiện nay thường nhận thẳng log-Mel vì các lớp tích chập và attention tự học được phép biến đổi tương đương DCT. ECAPA-TDNN cũng nhận 80 hệ số Fbank (log-Mel) làm đầu vào.

## 2.3. Nhận dạng tiếng nói: từ HMM đến mô hình đầu-cuối

Bài toán nhận dạng được phát biểu theo quy tắc quyết định Bayes [10, Chương 9]: với chuỗi đặc trưng quan sát được X, tìm chuỗi từ W có xác suất hậu nghiệm lớn nhất,

$$\hat{W} = \arg\max_{W} P(W \mid X) = \arg\max_{W} P(X \mid W)\, P(W)$$ (2.4)

Hệ nhận dạng cổ điển tách công thức này thành mô hình âm học P(X|W), thường là HMM với phân phối phát xạ GMM, và mô hình ngôn ngữ P(W), thường là n-gram. Bộ giải mã dùng thuật toán Viterbi kết hợp tìm kiếm chùm (beam search) để tìm Ŵ [10, Mục 8.2, 12.4]. Lab 3 đã cài đặt cấu trúc này cho 5 lệnh tiếng Việt với Gaussian HMM và mô hình bigram.

Whisper [3] mô hình hóa trực tiếp P(W|X) bằng một mạng Transformer mã hóa–giải mã, huấn luyện trên khoảng 680 nghìn giờ dữ liệu đa ngôn ngữ. Bộ mã hóa biến log-Mel của một cửa sổ 30 giây thành dãy vector ẩn Z; bộ giải mã sinh lần lượt từng token văn bản yt dựa trên các token đã sinh và Z:

$$P(y_1, \dots, y_L \mid X) = \prod_{t=1}^{L} P(y_t \mid y_{1:t-1}, Z)$$ (2.5)

Cơ chế cốt lõi của cả hai khối là attention, cho mỗi vị trí truy vấn tổng hợp thông tin từ mọi vị trí khác theo độ tương đồng:

$$\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\left(\frac{Q K^{\top}}{\sqrt{d_k}}\right) V$$ (2.6)

Ở đây Q, K, V là các phép chiếu tuyến tính của dãy vector ẩn và dk là số chiều của K. Như vậy, vai trò của mô hình âm học và mô hình ngôn ngữ trong (2.4) được gộp vào một mạng duy nhất: bộ giải mã đồng thời là một mô hình ngôn ngữ có điều kiện theo âm thanh. PhoWhisper [4] là Whisper được tinh chỉnh trên khoảng 844 giờ tiếng Việt nhiều giọng vùng miền.

**Giải mã.** Tìm chuỗi tối ưu theo (2.5) là bài toán tìm kiếm trên không gian rất lớn. Giải mã tham lam chọn token có xác suất cao nhất ở mỗi bước; beam search giữ b giả thuyết tốt nhất ở mỗi bước, cùng tư tưởng với Viterbi beam search trong HMM [10, Mục 12.4]. Đề tài so sánh b = 1, 3, 5 và giữ b = 1 (Mục 4.7). Mô hình dạng Whisper có lỗi đặc trưng là vòng lặp: ở đoạn khó, mô hình sinh lặp lại một cụm từ hàng trăm lần. Đề tài cấm lặp lại bất kỳ chuỗi 6 token nào đã sinh (ràng buộc n-gram, n = 6) và phát hiện lặp bằng tỷ số nén văn bản:

$$\mathrm{CR} = \frac{\left|\text{văn bản}\right|}{\left|\mathrm{zlib}(\text{văn bản})\right|}$$ (2.7)

Văn bản lặp nén được nhiều nên CR lớn. Theo Whisper, lượt có CR > 2,4 bị coi là nghi lặp.

**Hai cách ghép phân người nói với nhận dạng.** Cách cắt đoạn (cascaded) chạy phân người nói trước, cắt âm thanh theo đoạn của từng người rồi nhận dạng từng đoạn. Cách này có hai điểm yếu: ở vùng chồng tiếng, đoạn cắt chứa giọng của cả hai người và bộ nhận dạng không biết phải chép giọng nào; đoạn cắt ngắn làm mất ngữ cảnh. Cách thứ hai là nhận dạng theo người nói mục tiêu, trình bày ở Mục 2.6.

## 2.4. Nhận dạng người nói và phân người nói

**Embedding người nói.** Nhận dạng người nói dùng một hàm ánh xạ đoạn tiếng nói thành vector có số chiều cố định, gọi là embedding, sao cho các đoạn của cùng một người nằm gần nhau. Lab 5 dùng vector thống kê MFCC; đề tài dùng ECAPA-TDNN [6], mạng TDNN có cơ chế attention theo kênh, huấn luyện trên VoxCeleb, cho embedding 192 chiều. Độ tương đồng giữa hai embedding đo bằng cosine:

$$\cos(\mathbf{e}_i, \mathbf{e}_j) = \frac{\mathbf{e}_i^{\top} \mathbf{e}_j}{\lVert \mathbf{e}_i \rVert\, \lVert \mathbf{e}_j \rVert}, \qquad d_{ij} = 1 - \cos(\mathbf{e}_i, \mathbf{e}_j)$$ (2.8)

Trong bài toán xác minh người nói ở Lab 5, hai đoạn được coi là cùng một người khi cos lớn hơn ngưỡng θ chọn trên tập dev. Phân người nói mở rộng ý tưởng này khi không biết trước số người.

**Phân người nói bằng phân cụm.** Phân người nói (speaker diarization) trả lời câu hỏi "ai nói khi nào". Hệ đối chứng của đề tài làm theo các bước sau:

- Phát hiện tiếng nói bằng Silero VAD.
- Chia vùng có tiếng nói thành cửa sổ 1,5 giây, bước 0,75 giây, và trích embedding ECAPA cho mỗi cửa sổ.
- Phân cụm phân cấp gộp (agglomerative) với liên kết trung bình: ban đầu mỗi cửa sổ là một cụm; lặp lại việc gộp hai cụm có khoảng cách trung bình nhỏ nhất cho tới khi khoảng cách này vượt ngưỡng τ = 0,7, với khoảng cách giữa hai cụm A, B là

$$D(A, B) = \frac{1}{\left|A\right| \cdot \left|B\right|} \sum_{i \in A} \sum_{j \in B} d_{ij}$$ (2.9)

- Gán vùng chồng tiếng: bộ phát hiện chồng tiếng pretrained (pyannote/segmentation-3.0) chỉ ra vùng có từ hai người nói; người thứ hai là nhãn của cửa sổ đơn giọng gần nhất (trong phạm vi 10 giây, nằm ngoài mọi vùng chồng tiếng) có nhãn khác người đang được gán. Vùng không có cửa sổ nào như vậy được để nguyên thay vì đoán.

Ngưỡng τ đóng vai trò giống ngưỡng θ của bài toán xác minh: τ quá nhỏ làm một người bị tách thành nhiều cụm, τ quá lớn làm nhiều người bị gộp. Với mỗi cửa sổ, độ phân tách giữa cụm của nó và cụm gần thứ hai được dùng làm tín hiệu tin cậy:

$$m = \min_{j \neq k} \left(1 - \cos(\mathbf{e}, \mathbf{c}_j)\right) - \left(1 - \cos(\mathbf{e}, \mathbf{c}_k)\right)$$ (2.10)

trong đó ck là tâm cụm được gán. Biên m nhỏ nghĩa là cửa sổ nằm gần ranh giới giữa hai người.

**Hướng đầu-cuối cục bộ.** DiariZen [2] thay VAD và cửa sổ cố định bằng một mạng phân người nói đầu-cuối (EEND) xây trên biểu diễn tự giám sát WavLM. Trong mỗi cửa sổ vài giây, mạng dự đoán trực tiếp xác suất hoạt động d(s, t) của từng người nói s tại từng khung t, kể cả khi hai người cùng nói; sau đó embedding được phân cụm để nối nhãn giữa các cửa sổ. pyannote.audio [5] theo cùng hướng và được dùng làm một cấu hình đối chứng khác.

## 2.5. Nhiễu và chồng tiếng

Mô hình nhiễu cộng [10, Chương 10] coi tín hiệu thu được là tổng của tiếng nói s[n] và nhiễu v[n]. Để sinh dữ liệu ở mức nhiễu mong muốn, nhiễu được nhân với hệ số α:

$$y[n] = s[n] + \alpha\, v[n], \qquad \mathrm{SNR} = 10 \log_{10} \frac{P_s}{\alpha^2 P_v}$$ (2.11)

Giải ra α cho một giá trị SNR cho trước:

$$\alpha = \sqrt{\frac{P_s}{P_v \cdot 10^{\mathrm{SNR}/10}}}$$ (2.12)

Ps và Pv là công suất trung bình của tiếng nói và nhiễu. Đề tài tính Ps chỉ trên các mẫu có tiếng nói để khoảng lặng không làm sai mức nhiễu; đây cũng là công thức đã dùng ở Lab 5 để tạo tiếng nói nhiễu 0, 5 và 10 dB. Mức chồng tiếng được đo bằng tỷ lệ thời gian có từ hai người nói trên tổng thời gian có tiếng nói.

Khi hai người nói cùng lúc, Lab 5 tách nguồn bằng FastICA, nhưng ICA cần ít nhất số micro bằng số nguồn. Bản ghi cuộc họp chỉ có một kênh nên không tách được theo cách này. Có hai lựa chọn: tách nguồn đơn kênh bằng mạng nơ-ron, hoặc không tách mà cho mô hình nhận dạng biết người nào đang nói để chỉ chép lời của người đó. DiCoW theo lựa chọn thứ hai.

## 2.6. DiCoW: nhận dạng có điều kiện theo phân người nói

DiCoW [1] giữ nguyên âm thanh đầy đủ và giải mã riêng cho từng người nói mục tiêu sk. Từ đầu ra d(s, t) của bộ phân người nói, mỗi khung t được mô tả bằng phân phối trên bốn trạng thái loại trừ nhau: im lặng (S), chỉ người mục tiêu nói (T), chỉ người khác nói (N), và người mục tiêu nói chồng với người khác (O):

$$p_t^{S} = \prod_{s=1}^{S} \left(1 - d(s,t)\right), \qquad p_t^{T} = d(s_k,t) \prod_{s \neq s_k} \left(1 - d(s,t)\right)$$ (2.13)

$$p_t^{N} = 1 - p_t^{S} - d(s_k,t), \qquad p_t^{O} = d(s_k,t) - p_t^{T}$$ (2.14)

Vector bốn xác suất này là mặt nạ STNO. Ở mỗi lớp l của bộ mã hóa, phép biến đổi phụ thuộc phân người nói theo khung (FDDT) thay vector ẩn z bằng tổ hợp của bốn phép biến đổi affine, có trọng số là xác suất STNO:

$$\hat{\mathbf{z}}_t^{l} = \sum_{c \in \{S,T,N,O\}} p_t^{c} \left( \mathbf{W}_c^{l} \mathbf{z}_t^{l} + \mathbf{b}_c^{l} \right)$$ (2.15)

Nhờ vậy mô hình "nghe" toàn bộ âm thanh nhưng học cách làm mờ phần không thuộc người mục tiêu. Đề tài dùng checkpoint đa ngôn ngữ DiCoW_v3_MLC của tác giả, chỉ suy luận, không huấn luyện lại.

## 2.7. Độ tin cậy và chọn lượt cần soát

Mỗi lượt nói được gán một điểm tin cậy trong [0, 1] tổng hợp từ các tín hiệu dưới đây. Mỗi tín hiệu được chuẩn hóa sao cho giá trị cao nghĩa là đáng tin.

- **Xác suất ASR.** Trung bình log-xác suất của L token văn bản do mô hình sinh, chuẩn hóa tuyến tính và cắt về [0, 1]:

$$\bar{\ell} = \frac{1}{L} \sum_{t=1}^{L} \log P(y_t \mid y_{1:t-1}, Z), \qquad s_{\mathrm{asr}} = \mathrm{clip}\left(\frac{\bar{\ell} + 1}{0{,}9}\right)$$ (2.16)

- **Nghi lặp.** srep = min(1; 2,4 / CR), với CR theo (2.7).
- **Chồng tiếng.** sovl = 1 − rovl, với rovl là tỷ lệ thời gian lượt bị chồng với lượt của người khác.
- **Khớp người nói.** Với hệ đối chứng là biên m ở (2.10) chia cho phân vị 90% của m trên tập dev. Với DiCoW là tỷ lệ thời gian của lượt mà bộ phân người nói xác nhận người đó đang nói (trạng thái T hoặc O). Nếu DiCoW sinh chữ ở vùng mặt nạ báo người mục tiêu im lặng, nhiều khả năng đó là lời người khác bị lọt sang hoặc lời ảo giác.
- **Thời lượng.** sdur = clip(d / 1,5 s); lượt quá ngắn khó nhận dạng đúng.

Điểm tin cậy là trung bình có trọng số trên tập A các tín hiệu có mặt; tín hiệu không có bị bỏ qua thay vì coi là 0:

$$c = \frac{\sum_{i \in A} w_i\, s_i}{\sum_{i \in A} w_i}$$ (2.17)

Trọng số mặc định là 0,3 cho ASR; 0,25 cho chồng tiếng; 0,15 cho khớp người nói; 0,1 cho mỗi tín hiệu lặp, thời lượng và xác suất không có tiếng nói. Hệ thống xếp các lượt theo c tăng dần và chọn cho tới khi tổng thời lượng đạt ngân sách soát, mặc định 20% tổng thời lượng nói. Lượt có CR > 2,4 luôn được đánh dấu. Điểm c là heuristic để xếp hạng, không phải xác suất đúng đã hiệu chỉnh. RQ3 so sánh bốn biến thể: chọn ngẫu nhiên, chỉ tín hiệu ASR, không dùng tín hiệu người nói (bỏ chồng tiếng và khớp người nói), và đầy đủ.

## 2.8. Thước đo đánh giá

**WER.** Tỷ lệ lỗi từ được tính từ khoảng cách sửa (Levenshtein) giữa chuỗi tham chiếu r1…rN và chuỗi nhận dạng h1…hM. Bảng quy hoạch động D có công thức truy hồi

$$D(i,j) = \min\{ D(i-1,j) + 1,\; D(i,j-1) + 1,\; D(i-1,j-1) + [r_i \neq h_j] \}$$ (2.18)

với D(i, 0) = i và D(0, j) = j. Đây là cùng một cấu trúc quy hoạch động với DTW [10, Mục 8.2.1] ở Lab 2, chỉ khác chi phí cục bộ là 0/1 thay vì khoảng cách giữa hai vector đặc trưng. Truy vết đường đi tối ưu cho số lỗi thay thế S, xóa D và chèn I:

$$\mathrm{WER} = \frac{S + D + I}{N}$$ (2.19)

Văn bản được chuyển về chữ thường và bỏ dấu câu trước khi tính. Tiếng Việt viết tách âm tiết bằng dấu cách nên "từ" ở đây gần với âm tiết.

**cpWER** [8]. Nối toàn bộ lời của từng người nói thành một chuỗi, rồi tìm cách ghép nhãn dự đoán với nhãn tham chiếu sao cho tổng lỗi nhỏ nhất. Gọi Π là tập các song ánh giữa người nói tham chiếu và dự đoán (người thiếu được ghép với chuỗi rỗng):

$$\mathrm{cpWER} = \min_{\pi \in \Pi} \frac{\sum_{s} \mathrm{Lev}(R_s, H_{\pi(s)})}{\sum_{s} \left|R_s\right|}$$ (2.20)

cpWER phạt cả lỗi nhận dạng lẫn lỗi gán người nói: một câu chép đúng nhưng gán nhầm người bị tính là xóa ở người này và chèn ở người kia. Đề tài tính bằng MeetEval [7].

**DER.** Tỷ lệ lỗi phân người nói tính theo thời gian:

$$\mathrm{DER} = \frac{T_{\mathrm{miss}} + T_{\mathrm{FA}} + T_{\mathrm{conf}}}{T_{\mathrm{speech}}}$$ (2.21)

trong đó Tmiss là thời gian tiếng nói bị bỏ sót, TFA là thời gian báo nhầm có tiếng nói, Tconf là thời gian gán nhầm người nói (sau khi ghép nhãn tối ưu) và Tspeech là tổng thời gian nói theo tham chiếu. Chế độ chặt không bỏ vùng chồng tiếng và không có dung sai biên; chế độ nới bỏ qua vùng dung sai 0,25 giây quanh mỗi biên đoạn tham chiếu và bỏ vùng chồng tiếng.

**Precision, Recall, F1.** Một lượt được coi là sai khi WER riêng của lượt vượt ngưỡng 0,3 (báo cáo thêm 0,2 và 0,5). Với TP là số lượt sai được đánh dấu, FP là lượt đúng bị đánh dấu, FN là lượt sai bị bỏ sót:

$$P = \frac{TP}{TP + FP}, \qquad R = \frac{TP}{TP + FN}, \qquad F_1 = \frac{2PR}{P + R}$$ (2.22)

**Đường rủi ro theo tỷ lệ soát.** Với mỗi ngân sách soát từ 0 đến 100%, giả sử người dùng sửa hết các lượt được chọn, tính tỷ lệ từ tham chiếu còn sai. Diện tích dưới đường (AUC) càng nhỏ thì cơ chế đánh dấu càng tốt. Đây không phải WER cả tệp.

**Khoảng tin cậy.** Các phiên sinh từ cùng một hội thoại gốc không độc lập với nhau, nên khoảng tin cậy 95% được ước lượng bằng bootstrap theo hội thoại gốc: lấy mẫu có hoàn lại các hội thoại, tính lại trung bình, lặp 2000 lần và lấy phân vị 2,5% và 97,5%.

**RTF.** Tỷ số thời gian thực RTF = thời gian xử lý / thời lượng âm thanh. RTF < 1 nghĩa là xử lý nhanh hơn thời gian thực.

## 2.9. Tóm tắt và trích xuất việc cần làm

Biên bản được tạo bằng mô hình ngôn ngữ lớn (LLM) qua giao diện HTTP tương thích OpenAI. Đầu vào là transcript đã sửa, mỗi lượt có mã, người nói và thời gian. Đầu ra là JSON có cấu trúc gồm tóm tắt, chủ đề, ý chính, quyết định và việc cần làm (người nhận việc, nội dung, thời hạn). Mỗi mục phải kèm mã lượt nói làm nguồn. Hệ thống kiểm tra mã nguồn có tồn tại, lấy thời gian và người nói từ transcript thay vì tin LLM, và đánh dấu mục dựa trên lượt chưa soát. Kiểm tra mã nguồn chỉ bảo đảm tham chiếu hợp lệ; tính đúng về nghĩa vẫn cần người đọc xác nhận.

## 2.10. Công nghệ sử dụng

Lõi xử lý viết bằng Python, dùng PyTorch và Transformers để chạy mô hình, SpeechBrain cho ECAPA-TDNN và pyannote.audio cho bộ phát hiện chồng tiếng. DiCoW chạy trong một môi trường Python riêng, cố định phiên bản mã tác giả, giao tiếp với ứng dụng qua tệp JSON để không lẫn thư viện của hệ đối chứng. Máy chủ API dùng FastAPI với một tiến trình xử lý nền tuần tự và cơ sở dữ liệu SQLite. Giao diện dùng Next.js (React, TypeScript). Hệ thống đóng gói bằng Docker Compose với hai bản CPU và GPU. Mỗi bước xử lý có bộ nhớ đệm theo nội dung âm thanh và cấu hình, nên chạy lại sẽ tiếp tục từ bước đã xong.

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

[10] X. Huang, A. Acero, and H.-W. Hon, Spoken Language Processing: A Guide to Theory, Algorithm, and System Development. Upper Saddle River, NJ: Prentice Hall, 2001.
