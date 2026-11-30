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

# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Bài toán và phạm vi hệ thống

Hệ thống chuyển bản ghi cuộc họp tiếng Việt thành bản chép lời có nhãn người nói và mốc thời gian, đánh dấu các lượt nói cần kiểm tra, cho người dùng nghe lại, sửa và xuất kết quả. Kết quả gốc của mô hình luôn được giữ riêng với bản sửa để đối chiếu.

Đầu vào là tệp WAV, MP3 hoặc M4A của cuộc họp 2–6 người, dài khoảng 3–30 phút, được chuẩn hóa về mono 16 kHz. Hệ chính dùng DiariZen + DiCoW; hệ đối chứng dùng ECAPA-TDNN hoặc Pyannote kết hợp PhoWhisper. Tóm tắt và trích việc cần làm bằng LLM là phần mở rộng: transcript vẫn xem, sửa và xuất được khi tắt LLM. Nhãn SPEAKER_XX chỉ phân biệt các giọng trong một bản ghi; tên hiển thị do người dùng đặt.

Hệ thống có hai nhóm tác nhân: người sử dụng làm việc trên website, và người nghiên cứu chuẩn bị dữ liệu, chạy đánh giá bằng công cụ dòng lệnh. Bản demo không có tài khoản hay phân quyền.

## 3.2. Phân tích yêu cầu

### 3.2.1. Yêu cầu chức năng

Bảng 3.1. Yêu cầu chức năng của hệ thống

| ID | Yêu cầu | Điều kiện đáp ứng |
|---|---|---|
| YC01 | Tiếp nhận ghi âm và theo dõi xử lý | Nhận tệp hợp lệ; cấp mã phiên; hiển thị trạng thái, tiến trình hoặc lỗi |
| YC02 | Phân người nói và phiên âm | Kết quả có nội dung, nhãn người nói và thời gian từng lượt |
| YC03 | Đánh dấu đoạn cần soát | Có điểm tin cậy, cờ và lý do để ưu tiên nghe lại |
| YC04 | Nghe và soát sửa | Lưu nội dung sửa, trạng thái đã soát và người nói; giữ kết quả gốc |
| YC05 | Tạo tóm tắt và việc cần làm (mở rộng) | Khi bật LLM, sinh kết quả có mã lượt nguồn và phiên bản transcript tương ứng |
| YC06 | Xuất kết quả | Markdown, SRT và PDF phản ánh bản đã sửa |
| YC07 | Chuẩn bị dữ liệu nghiên cứu | Có dữ liệu, tham chiếu, nguồn gốc và cấu hình sinh dữ liệu |
| YC08 | Đánh giá hệ thống | Tính thước đo theo bộ tham chiếu, cấu hình và quy ước chấm xác định |

### 3.2.2. Yêu cầu phi chức năng

Bảng 3.2. Yêu cầu phi chức năng và cách kiểm chứng

| Nhóm | Yêu cầu thiết kế | Cách kiểm chứng |
|---|---|---|
| Hiệu năng | RTF không quá 2; bộ nhớ GPU không quá 15 GB | Đo thời gian xử lý và bộ nhớ đỉnh trên phần cứng thử nghiệm (Mục 4.8) |
| Khả năng sử dụng | Đọc được người nói, thời gian, cờ và lý do; nghe lại trước khi sửa | Thực hiện kịch bản soát một đoạn và xuất bản sửa |
| Bền vững dữ liệu | Trạng thái và bản sửa được lưu; kết quả gốc tách riêng | Khởi động lại ứng dụng, đọc lại phiên |
| Nhất quán | Phát hiện cập nhật dựa trên phiên bản cũ; nhận biết tóm tắt lỗi thời | Gửi hai bản sửa cùng phiên bản; sửa transcript sau khi tạo tóm tắt |
| Tái lập | Ghi cấu hình, phiên bản mô hình, nguồn dữ liệu; tách tập hiệu chỉnh và tập kiểm tra | Đối chiếu manifest và kết quả chạy |
| Bảo trì | Cùng pipeline chạy được bằng CLI và qua API | Kiểm tra cùng hợp đồng dữ liệu ở pipeline, API và lớp xuất |

## 3.3. Mô hình ca sử dụng

Hình 3.1 thể hiện sáu ca sử dụng. Phân người nói, nhận dạng và tính độ tin cậy là các bước nội bộ của UC01, người dùng không gọi riêng. UC03 là phần mở rộng LLM; UC05 và UC06 thuộc công cụ nghiên cứu.

![Hình 3.1. Biểu đồ ca sử dụng tổng quát](diagrams/01-use-case.png)

### 3.3.1. UC01 — Tải ghi âm và theo dõi xử lý

Tác nhân: người sử dụng. Mục tiêu: nhận bản chép lời có người nói, thời gian và cờ cần soát.

- Bước 1: Người dùng chọn tệp; giao diện gửi tệp đến API.
- Bước 2: API kiểm tra định dạng và kích thước, lưu tệp, tạo phiên ở trạng thái queued và trả mã phiên.
- Bước 3: Worker chuyển phiên sang running và chạy tiền xử lý, phân người nói, phiên âm, gộp lượt, tính cờ cần soát.
- Bước 4: Giao diện theo dõi tiến trình; khi xong thì hiển thị transcript để soát.

Ngoại lệ: tệp sai định dạng, rỗng hoặc quá lớn bị từ chối ngay. Lỗi xảy ra sau khi đã tạo phiên (audio hỏng, lỗi suy luận) chuyển phiên sang failed kèm thông báo; người dùng có thể thử lại.

### 3.3.2. UC02 — Xem, nghe và soát sửa transcript

Tác nhân: người sử dụng. Tiền điều kiện: phiên đã có kết quả.

- Bước 1: Mở kết quả, xem nhãn người nói, thời gian, nội dung và lý do cần soát.
- Bước 2: Chọn lượt nói và nghe đoạn ghi âm tương ứng.
- Bước 3: Sửa văn bản, đổi tên hoặc gán lại người nói, hoặc xác nhận lượt đã soát.
- Bước 4: Giao diện gửi bản sửa kèm số phiên bản đang xem; backend kiểm tra, lưu, tăng phiên bản và trả kết quả mới.

Ngoại lệ: nếu phiên bản gửi lên đã cũ, hệ thống báo xung đột và yêu cầu tải lại. Nhãn người nói không tồn tại hoặc dữ liệu sửa không hợp lệ bị từ chối. Chỉ xác nhận đã soát không làm biên bản trở thành lỗi thời.

### 3.3.3. UC03 — Tạo tóm tắt và việc cần làm

Tác nhân: người sử dụng; dịch vụ LLM hỗ trợ. Tiền điều kiện: phiên có transcript và LLM đã được cấu hình.

- Bước 1: Người dùng yêu cầu tạo lại biên bản; API đưa công việc summary vào hàng chờ.
- Bước 2: Worker đọc transcript đã hợp nhất bản sửa và ghi nhận phiên bản nguồn.
- Bước 3: Bộ tóm tắt gửi nội dung kèm mã lượt nói tới LLM để trích ý chính, quyết định và việc cần làm.
- Bước 4: Hệ thống kiểm tra cấu trúc và mã lượt nguồn, lưu biên bản kèm phiên bản nguồn.

Người phụ trách hoặc thời hạn không được nêu trong cuộc họp được để trống, không suy đoán. Lỗi của LLM không làm mất transcript. Nếu transcript thay đổi trong lúc tạo, biên bản được đánh dấu lỗi thời.

### 3.3.4. UC04 — Xuất kết quả

Người dùng chọn định dạng; API trả tệp dựng từ kết quả đã hợp nhất bản sửa. Markdown và PDF gồm transcript cùng biên bản nếu còn hiện hành; SRT gồm các đoạn phụ đề theo thời gian và người nói. Biên bản lỗi thời không được xuất như nội dung hiện hành.

### 3.3.5. UC05 — Chuẩn bị dữ liệu đánh giá

Người nghiên cứu chuẩn bị clip có lời và nhãn người nói tham chiếu, sinh hội thoại theo cấu hình chồng tiếng và nhiễu, kiểm tra âm thanh và nhãn, rồi chia tập dev và tập kiểm tra. Đầu ra gồm audio, nhãn tham chiếu và metadata nguồn, hạt giống, điều kiện sinh. Nhãn tự động chưa được nghe soát giữ nguyên trạng thái đó.

### 3.3.6. UC06 — Đánh giá hệ thống

Người nghiên cứu chọn cấu hình, chạy hệ chính hoặc hệ đối chứng trên cùng dữ liệu, tính DER, WER, cpWER cho nhận dạng và Precision, Recall, F1, đường rủi ro cho cơ chế đánh dấu. Đầu ra là bảng kết quả gắn với dữ liệu, cấu hình và quy ước chấm.

## 3.4. Quy trình nghiệp vụ

Hình 3.2 mô tả hành trình từ tải ghi âm đến xuất kết quả. Sau khi có transcript, người dùng xem các đoạn được đánh dấu, nghe lại và sửa; cờ chỉ định hướng sự chú ý, không khóa việc sửa các đoạn khác. Tạo biên bản là bước tùy chọn sau soát sửa; nếu bước này lỗi, transcript và bản sửa vẫn dùng và xuất được.

![Hình 3.2. Biểu đồ hoạt động của quy trình sử dụng](diagrams/02-activity.png)

## 3.5. Thiết kế kiến trúc tổng thể

Hình 3.3 chia ứng dụng thành bốn khối: giao diện Next.js, API FastAPI, worker xử lý nền và lưu trữ. Upload được tách khỏi suy luận: API trả mã phiên ngay, worker xử lý sau, giao diện theo dõi tiến trình. Worker là một luồng trong backend, lấy các phiên queued theo thứ tự và xử lý tuần tự, phù hợp với GPU 4 GB của bản demo.

![Hình 3.3. Kiến trúc tổng thể của ứng dụng](diagrams/03-components.png)

SQLite lưu trạng thái, phiên bản và các thay đổi; kho tệp lưu ghi âm và đầu ra gốc của mô hình. LLM chỉ được gọi khi bật phần mở rộng. Công cụ dòng lệnh dùng lại cùng pipeline nên việc đánh giá không phụ thuộc website. Bảng 3.3 mô tả các khối xử lý.

Bảng 3.3. Trách nhiệm và đầu ra của các khối xử lý

| Khối | Trách nhiệm | Đầu ra chính |
|---|---|---|
| M1 | Đọc và chuẩn hóa âm thanh | Audio mono 16 kHz và thông tin nguồn |
| M2–M3 | Phân người nói và phiên âm bằng engine được cấu hình | Phân đoạn, lời nhận dạng và tín hiệu tin cậy |
| M4 | Gộp các đoạn thành lượt nói | Lượt có ID, thời gian, người nói, nội dung |
| M5 | Tính độ tin cậy, chọn lượt cần soát | Điểm, cờ, lý do và tỷ lệ soát thực tế |
| M6 | Tạo tóm tắt và việc cần làm khi bật LLM | Biên bản có tham chiếu tới lượt nguồn |

M2 và M3 được gộp thành một khối vì DiCoW dùng kết quả phân người nói để điều kiện hóa nhận dạng, trong khi hệ đối chứng cắt âm thanh theo phân đoạn. Cả hai engine trả cùng một định dạng đầu ra nên các khối sau và website không phụ thuộc engine.

## 3.6. Mô hình lớp phân tích

Hình 3.4 gồm năm đối tượng nghiệp vụ: phiên xử lý, bản chép lời, lượt nói, biên bản và việc cần làm. Một phiên có không hoặc một bản chép lời (phiên đang chờ hoặc lỗi chưa có). Bản chép lời gồm nhiều lượt nói; từ đó tạo ra một biên bản hiện hành chứa không hoặc nhiều việc cần làm.

![Hình 3.4. Mô hình lớp ở mức phân tích](diagrams/04-domain.png)

Ví dụ, khi tải "Họp nhóm.wav", hệ thống tạo một phiên xử lý. Kết quả có lượt "[00:12–00:18] SPEAKER_00: Việt làm phần giao diện". Biên bản trích việc cần làm "Việt làm phần giao diện" và giữ mã lượt này làm nguồn.

Bảng 3.4. Ý nghĩa và ánh xạ của các đối tượng nghiệp vụ

| Đối tượng | Dữ liệu quan trọng | Biểu diễn trong triển khai |
|---|---|---|
| Phiên xử lý | ID, tệp nguồn, trạng thái, phiên bản | Bảng jobs |
| Bản chép lời | Thời lượng, số người nói, danh sách lượt | Tệp JSON kết quả gốc |
| Lượt nói | ID, bắt đầu/kết thúc, người nói, nội dung, cờ | Phần tử trong JSON; bản sửa trong SQLite |
| Biên bản | Ý tóm tắt, quyết định, phiên bản nguồn | Cột summary_json của jobs |
| Việc cần làm | Nội dung, người phụ trách, thời hạn, nguồn | Phần tử action_items trong biên bản |

Lượt nói là một lớp nghiệp vụ nhưng không có bảng riêng trong cơ sở dữ liệu: lượt nằm trong JSON kết quả gốc, còn bản sửa của lượt nằm trong SQLite (Mục 3.8).

## 3.7. Thiết kế tương tác

### 3.7.1. Tiếp nhận và xử lý ghi âm

Hình 3.5 mô tả luồng thành công giữa giao diện, API, kho dữ liệu và worker. Sau khi API lưu tệp và tạo phiên, hai hoạt động diễn ra song song: worker nhận dạng và ghi kết quả, giao diện đọc tiến trình qua API. Khi xong, API trả kết quả gốc đã hợp nhất với các thay đổi.

![Hình 3.5. Biểu đồ tuần tự tải và xử lý ghi âm](diagrams/05-sequence-processing.png)

### 3.7.2. Soát sửa và kiểm tra phiên bản

Hình 3.6 mô tả việc lưu chỉnh sửa với kiểm tra phiên bản lạc quan (optimistic concurrency). Giao diện gửi nội dung kèm expected_revision; backend so với phiên bản hiện tại trong cùng giao dịch. Ví dụ, hai người cùng mở phiên bản 4: người đầu lưu thành công và phiên lên phiên bản 5; người thứ hai vẫn gửi 4 nên nhận thông báo xung đột thay vì ghi đè âm thầm.

![Hình 3.6. Biểu đồ tuần tự soát sửa bản chép lời](diagrams/06-sequence-review.png)

### 3.7.3. Tạo lại biên bản từ bản đã sửa

Hình 3.7 mô tả công việc tóm tắt. API nhận yêu cầu và trả phản hồi ngay; worker đọc transcript hiện hành cùng phiên bản, gọi LLM, kiểm tra kết quả và lưu biên bản gắn với phiên bản nguồn. Nếu biên bản tạo từ phiên bản 5 mà transcript đã lên 6, biên bản được nhận biết là lỗi thời, kể cả khi thay đổi xảy ra trong lúc LLM đang trả lời.

![Hình 3.7. Biểu đồ tuần tự tạo lại biên bản](diagrams/07-sequence-summary.png)

## 3.8. Thiết kế dữ liệu và lưu trữ

### 3.8.1. Mô hình lưu trữ

Hình 3.8 thể hiện bốn bảng phục vụ luồng xử lý và soát sửa. Tệp minutes.json giữ đầu ra gốc của pipeline. Khi đọc kết quả, hệ thống hợp nhất bản gốc với các bảng edits, speaker_assignments, speakers và biên bản trong jobs, nên thao tác soát không bao giờ ghi đè kết quả nhận dạng gốc. Khóa turn_id trong các bảng sửa trỏ tới lượt nói trong JSON.

![Hình 3.8. Mô hình dữ liệu lưu trữ phục vụ luồng chính](diagrams/08-data.png)

### 3.8.2. Từ điển dữ liệu phục vụ luồng chính

Bảng 3.5. Các nhóm thuộc tính của bảng jobs

| Thuộc tính | Kiểu lưu trữ | Ý nghĩa |
|---|---|---|
| id | TEXT, khóa chính | Định danh phiên |
| filename, source | TEXT | Tên tệp và đường dẫn ghi âm |
| status, stage, kind | TEXT | Trạng thái, bước xử lý, loại công việc (pipeline/summary) |
| progress, error | REAL; TEXT | Mức tiến trình và thông báo lỗi |
| created, started, finished | REAL | Thời điểm tạo, bắt đầu, kết thúc |
| revision | INTEGER | Phiên bản nội dung hiện hành |
| summary_revision | INTEGER | Phiên bản transcript đã dùng để tạo biên bản |
| summary_json, summary_error, summary_template | TEXT | Biên bản, lỗi tóm tắt và mẫu tóm tắt |
| title, participants, duration | TEXT; TEXT (JSON); REAL | Tiêu đề, người tham dự, thời lượng |
| finalized_revision, action_state | INTEGER; TEXT (JSON) | Phiên bản đã chốt và trạng thái việc cần làm |

Bảng 3.6. Cấu trúc các bảng lưu bản sửa

| Bảng | Khóa chính | Thuộc tính còn lại và ý nghĩa |
|---|---|---|
| edits | (job_id, turn_id) | text: nội dung sửa; reviewed: đã soát |
| speaker_assignments | (job_id, turn_id) | speaker: nhãn người nói được gán lại |
| speakers | (job_id, speaker) | name: tên hiển thị do người dùng đặt |

Hai bảng phụ là edit_events, lưu lịch sử chỉnh sửa, và ask_answers, lưu kết quả hỏi đáp.

### 3.8.3. Dữ liệu lưu dạng tệp

Bảng 3.7. Dữ liệu gốc và artifact của phiên

| Nhóm tệp | Nội dung | Vai trò |
|---|---|---|
| audio.wav, audio.mp3 hoặc audio.m4a | Ghi âm đã tải lên | Đầu vào nhận dạng, nguồn để nghe lại |
| transcript.json, minutes.json | Kết quả nhận dạng và bản gốc theo lượt | Đối chiếu với bản sửa, dựng kết quả hiển thị |
| diarization.rttm | Phân đoạn người nói | Đánh giá phân người nói |
| run.json, summary_status.json | Thông tin lần chạy, trạng thái tóm tắt | Truy vết cấu hình và lỗi từng bước |

## 3.9. Quy tắc xử lý và tính nhất quán

### 3.9.1. Trạng thái công việc

Bảng 3.8. Trạng thái và chuyển tiếp chính

| Trạng thái | Ý nghĩa | Chuyển tiếp |
|---|---|---|
| queued | Đã tiếp nhận, chờ worker | running khi được nhận xử lý |
| running | Đang chạy pipeline hoặc tóm tắt | complete khi xong; failed khi lỗi |
| complete | Kết thúc thành công | queued khi yêu cầu tạo lại biên bản |
| failed | Lỗi, có thông báo | queued khi thử lại |

Khi worker khởi động lại, các phiên đang running được đưa về queued và tiếp tục từ bước đã lưu trong bộ nhớ đệm. Trạng thái complete chỉ nghĩa là xử lý xong, không phải transcript đã đúng.

### 3.9.2. Điểm tin cậy và ngân sách soát

M5 tính điểm tin cậy cho từng lượt theo công thức (2.17) từ các tín hiệu có mặt, xếp các lượt theo điểm tăng dần và chọn cho tới khi đạt 20% tổng thời lượng nói. Lượt đệm ngắn ("ừ", "dạ") không vào danh sách ứng viên; lượt nghi lặp luôn được đánh dấu nên tỷ lệ soát thực tế có thể vượt 20%. Mỗi cờ kèm lý do (xác suất thấp, chồng tiếng, nghi lặp…) để người dùng biết vì sao cần nghe lại.

### 3.9.3. Bản sửa, phiên bản và biên bản lỗi thời

Mỗi thay đổi nội dung hoặc người nói làm tăng revision và ghi một sự kiện vào lịch sử. Biên bản lưu summary_revision; khi summary_revision nhỏ hơn revision vì nội dung đã đổi, biên bản bị coi là lỗi thời và cần tạo lại. Xuất tệp và tạo biên bản đều dùng transcript đã hợp nhất bản sửa. Mã lượt nguồn trong biên bản cho phép tra lại thời gian, người nói và nội dung; người dùng vẫn cần kiểm tra kết luận có được nguồn hỗ trợ về nghĩa hay không.

## 3.10. Thiết kế giao diện và hợp đồng API

### 3.10.1. Các khu vực giao diện

Bảng 3.9. Chức năng của các khu vực giao diện

| Khu vực | Thông tin hiển thị | Thao tác chính |
|---|---|---|
| Danh sách và tải ghi âm | Tệp, tiêu đề, trạng thái, tiến trình, lỗi | Chọn tệp, tải lên, mở phiên, thử lại |
| Transcript và soát sửa | Audio, thời gian, người nói, nội dung, cờ và lý do | Nghe, sửa, đặt tên/gán người nói, xác nhận đã soát |
| Biên bản và xuất | Ý chính, quyết định, việc cần làm, nguồn, trạng thái lỗi thời | Tạo lại khi bật LLM, mở lượt nguồn, xuất tệp |

Thông báo hướng tới thao tác tiếp theo: chọn tệp khác khi upload không hợp lệ, tải lại khi xung đột phiên bản, tạo lại khi biên bản lỗi thời.

### 3.10.2. Các API phục vụ luồng chính

Bảng 3.10. Hợp đồng API ở mức chức năng

| Phương thức và đường dẫn | Trách nhiệm | Ca sử dụng |
|---|---|---|
| POST /api/jobs | Nhận tệp và trả mã phiên (HTTP 202) | UC01 |
| GET /api/jobs | Đọc danh sách phiên | UC01, UC02 |
| GET /api/jobs/{id} | Đọc trạng thái và tiến trình | UC01 |
| GET /api/jobs/{id}/result | Đọc kết quả hợp nhất và phiên bản | UC02, UC03 |
| GET /api/jobs/{id}/audio | Phục vụ ghi âm để nghe lại | UC02 |
| PATCH /api/jobs/{id}/turns/{turn_id} | Lưu văn bản, trạng thái soát hoặc người nói | UC02 |
| POST /api/jobs/{id}/summary | Đưa yêu cầu tạo biên bản vào hàng chờ (HTTP 202) | UC03 |
| GET /api/jobs/{id}/export | Xuất tệp theo tham số fmt | UC04 |
| POST /api/jobs/{id}/retry | Đưa phiên failed về hàng chờ | UC01 |

Các API phụ trợ (lịch sử chỉnh sửa, gộp người nói, hỏi đáp) không được liệt kê. UC05 và UC06 dùng công cụ dòng lệnh.

## 3.11. Truy vết yêu cầu và tiêu chí kiểm tra thiết kế

Bảng 3.11 liên kết mỗi yêu cầu với mô hình thiết kế và kịch bản kiểm tra tương ứng; kết quả kiểm tra thực tế được trình bày ở Chương 4.

Bảng 3.11. Truy vết yêu cầu, thiết kế và kiểm tra

| Yêu cầu | Mô hình liên quan | Kịch bản kiểm tra |
|---|---|---|
| YC01 | UC01, Hình 3.2, 3.3, 3.5 | Tệp hợp lệ/rỗng/sai định dạng/quá giới hạn; lỗi xử lý; thử lại |
| YC02 | Lượt nói, M2–M4, Hình 3.4–3.5 | Kết quả có ID, người nói, thời gian, nội dung; đánh giá bằng tham chiếu |
| YC03 | M5, cờ trên lượt | Có lý do; xử lý tín hiệu thiếu; ghi tỷ lệ soát thực tế |
| YC04 | UC02, Hình 3.6, 3.8 | Sửa và đọc lại; xung đột phiên bản; giữ bản gốc |
| YC05 | UC03, Hình 3.7 | Dùng bản đã sửa; lỗi LLM; nguồn không hợp lệ; biên bản lỗi thời |
| YC06 | UC04 | Xuất sau sửa; cảnh báo biên bản lỗi thời |
| YC07 | UC05 | Có nguồn, nhãn, cấu hình sinh và chia tập |
| YC08 | UC06 | Đúng quy ước chấm; so sánh trên cùng dữ liệu |

# CHƯƠNG 4. TRIỂN KHAI VÀ ĐÁNH GIÁ

## 4.1. Môi trường triển khai

Hệ thống được phát triển và đo trên máy tính xách tay dùng GPU NVIDIA GeForce RTX 3050 Laptop 4 GB, hệ điều hành Linux. Lõi xử lý dùng Python 3.12; DiCoW chạy trong môi trường Python riêng với transformers 4.42.4 và mã tác giả ghim theo commit. Máy chủ API dùng FastAPI và SQLite, giao diện dùng Next.js. Hệ thống đóng gói bằng Docker Compose với hai bản CPU và GPU. Mô hình ngôn ngữ lớn được gọi qua giao diện HTTP tương thích OpenAI, mặc định là `gemini-3-flash`.

Bảng 4.1. Thành phần mô hình của hệ chính và hệ đối chứng

| Bước | Hệ chính | Hệ đối chứng |
|---|---|---|
| Phân người nói | DiariZen (WavLM + EEND cục bộ + phân cụm) | ECAPA-TDNN + phân cụm phân cấp (nhóm cài đặt), hoặc pyannote 3.1 |
| Nhận dạng | DiCoW_v3_MLC (Whisper + STNO/FDDT), greedy, `no_repeat_ngram_size = 6` | PhoWhisper-medium trên từng đoạn cắt, greedy |
| Biên bản, hỏi đáp | LLM qua HTTP, kiểm tra mã nguồn | Như hệ chính |

## 4.2. Triển khai các khối chức năng

Luồng xử lý gồm sáu bước M1–M6 như thiết kế ở Chương 3. M1 chuẩn hóa âm thanh về một kênh 16 kHz và kiểm tra tệp hỏng, im lặng hoặc quá ngắn. M2–M3 gọi DiariZen rồi DiCoW trong một tiến trình con; DiariZen được giải phóng khỏi GPU trước khi nạp DiCoW, và từng người nói được giải mã lần lượt để vừa 4 GB bộ nhớ GPU. M4 gộp các đoạn thành lượt nói; tiếng đệm ngắn ("ừ", "dạ") của người khác chen giữa lời một người được tách riêng, không cắt vụn lượt chính. M5 tính điểm tin cậy và chọn lượt cần soát. M6 gọi LLM tạo biên bản khi được bật.

Trong quá trình triển khai, nhóm bổ sung hai tín hiệu cho M5 để đánh giá được RQ3 trên hệ chính:

- **Logprob của DiCoW.** Mã tác giả chỉ trả về chuỗi token. Bộ chạy của đề tài giữ lại điểm của từng bước giải mã trong mỗi cửa sổ 30 giây, ghép với từng đoạn có mốc thời gian, rồi tính trung bình và giá trị nhỏ nhất của log-xác suất các token văn bản. Kiểm tra trên cùng một bản ghi cho thấy văn bản đầu ra giữ nguyên so với trước khi thêm.
- **Tín hiệu STNO.** DiariZen không có độ phân tách cụm như ECAPA. Thay vào đó, với mỗi lượt, hệ thống tính tỷ lệ thời gian mà RTTM xác nhận người nói đó đang nói, tương ứng trạng thái T hoặc O trong mặt nạ STNO mà DiCoW dùng.

**Hệ đối chứng cắt đoạn.** Nhóm cài đặt khối phân người nói ECAPA theo các bước ở Mục 2.4: Silero VAD với ngưỡng 0,5; cửa sổ 1,5 giây, bước 0,75 giây; embedding ECAPA-TDNN 192 chiều của SpeechBrain; phân cụm phân cấp liên kết trung bình theo khoảng cách cosine với ngưỡng τ = 0,7 và tối đa 6 người; bộ phát hiện chồng tiếng pyannote/segmentation-3.0 cùng thuật toán gán người nói thứ hai. Với cấu hình ECAPA, các đoạn cùng người nói cách nhau không quá 0,3 giây được nối lại trước khi nhận dạng để giữ ngữ cảnh; khoảng 0,3 giây được chọn theo cpWER trên tập dev. Mỗi đoạn được cắt và nhận dạng bằng PhoWhisper-medium. Cấu hình thứ hai thay khối phân người nói bằng pipeline pyannote/speaker-diarization-3.1 nguyên bản. Hai cấu hình chạy trong một môi trường Python riêng, không dùng chung thư viện với DiCoW.

Website cho phép tải tệp, hiển thị tiến độ và thời gian còn lại ước tính, thông báo khi xong. Trang cuộc họp đặt biên bản lên đầu; transcript hiển thị theo người nói, tô nổi bật lượt cần soát kèm lý do, cho nghe lại từng lượt, sửa chữ, đổi tên và gộp người nói. Mỗi lần sửa tăng số phiên bản transcript; biên bản tạo từ phiên bản cũ được đánh dấu lỗi thời. Việc cần làm sửa được người nhận và thời hạn. Kết quả xuất ra Markdown, SRT và PDF. Bộ thiết kế giao diện tương ứng được dựng trên Figma, gồm hệ thống màu, kiểu chữ và 40 thành phần giao diện dùng lại, 15 màn hình máy tính, 4 màn hình điện thoại và sơ đồ luồng người dùng theo các ca sử dụng UC01–UC04.

## 4.3. Kiểm thử chức năng

Bảng 4.2. Kết quả kiểm thử tự động (chạy ngày 30/11/2026)

| Nhóm kiểm thử | Số ca | Kết quả |
|---|---|---|
| Kiểm thử Python (pytest): tiền xử lý, RTTM, bộ sinh hội thoại, thước đo, pipeline, M5, API, biên bản, hỏi đáp, xuất tệp | 187 | 184 đạt, 3 bỏ qua (cần môi trường chấm điểm riêng) |
| Kiểm thử giao diện (Playwright): tải tệp, mở cuộc họp, sửa, đổi tên, chốt biên bản, xuất, hỏi đáp, giao diện điện thoại, lỗi và thử lại | 12 | 12 đạt |
| Kiểm tra mã nguồn (Ruff, TypeScript) | — | Đạt |

Các kiểm thử Python dùng mô hình giả để kiểm tra luồng dữ liệu và hợp đồng định dạng; chúng không chứng minh chất lượng nhận dạng. Chất lượng được đánh giá riêng ở các mục 4.4–4.8.

## 4.4. Thiết kế thực nghiệm

**Ba hệ được so sánh.** Hệ chính DiariZen + DiCoW; hệ cắt đoạn ECAPA + PhoWhisper do nhóm cài đặt; hệ cắt đoạn Pyannote + PhoWhisper. Cả ba dùng cấu hình mặc định, giải mã tham lam, tắt LLM, chạy trên cùng tệp âm thanh và chấm bằng cùng bộ thước đo.

**Dữ liệu mô phỏng (RQ1, RQ2, RQ3).** Câu nói đơn lẻ có lời tham chiếu từ VIVOS [9] được ghép thành hội thoại ba người. Mỗi hội thoại gốc sinh 9 phiên theo ma trận chồng tiếng {0%, 15%, 30%} × nhiễu {sạch, SNR 15 dB, SNR 5 dB}, nhiễu trộn theo công thức (2.12). Cùng hạt giống thì cùng thứ tự lượt nói, chỉ đổi lịch chồng tiếng và nhiễu, nên các điều kiện so sánh ghép cặp được. Tập pilot gồm 2 hội thoại × 9 điều kiện, là tập kiểm tra; tập dev gồm 30 phiên từ 4 hội thoại khác. Hai tập không dùng chung người nói hay câu nói. Tập dev chỉ được dùng để chọn hai tham số: khoảng nối đoạn 0,3 giây của hệ ECAPA và biên chuẩn hóa của tín hiệu người nói; không tham số nào của DiCoW được chọn trên dev. Vì pilot chỉ có 2 hội thoại, báo cáo trình bày kết quả của cả hai tập và tính khoảng tin cậy trên 6 hội thoại gộp.

**Cuộc họp tổng hợp.** Ba kịch bản họp (lớp 3 người, sprint 4 người, đồ án 5 người) được đọc bằng Kokoro TTS tiếng Việt với giọng khác nhau cho mỗi vai, ở 4 điều kiện: sạch, chồng tiếng, nhiễu SNR 5 dB, chồng tiếng + nhiễu. Kịch bản có quyết định và giao việc nên kiểm tra được cả biên bản.

**Cuộc họp thật.** Tám bản ghi tiếng Việt công khai dài 10–47 phút: họp nhóm môn học, họp phụ huynh, phiên họp, hội thoại nhóm COSV. Chỉ bản COSV Đức–Ly 46,9 phút có transcript do người chép; các bản khác dùng chỉ số không cần đáp án.

**RQ2.** Mỗi phiên được chạy hai lần với cùng mô hình: một lần dùng RTTM dự đoán, một lần dùng RTTM tham chiếu (oracle). Với hệ cắt đoạn, oracle nghĩa là cắt âm thanh theo nhãn tham chiếu; với DiCoW, RTTM oracle thay luôn mặt nạ STNO. Hai hệ cắt đoạn có cùng kết quả oracle vì cùng dùng PhoWhisper trên cùng đoạn cắt. Δ cpWER = cpWER dự đoán − cpWER oracle là chênh lệch có điều kiện giữa hai cách phân đoạn, không tự động là phần lỗi có quan hệ nhân quả với khối phân người nói.

## 4.5. Kết quả RQ1 và RQ2: so sánh hai hướng tiếp cận

Bảng 4.3 tóm tắt kết quả trung bình theo từng tập. Trong các bảng của chương, DiCoW chỉ hệ DiariZen + DiCoW; ECAPA và Pyannote chỉ hai hệ cắt đoạn kết hợp PhoWhisper. Cột cuối là số phiên mà hệ đếm đúng 3 người nói.

Bảng 4.3. Kết quả trung bình của ba hệ trên dữ liệu mô phỏng

| Hệ | Tập | DER nới | DER chặt | Gán nhầm | WER | cpWER | cpWER oracle | Δ cpWER | Đếm đúng người |
|---|---|---|---|---|---|---|---|---|---|
| DiCoW | pilot | 0,300 | 0,371 | 0,075 | 0,221 | 0,399 | 0,235 | +0,164 | 13/18 |
| ECAPA | pilot | 0,244 | 0,330 | 0,053 | 0,177 | 0,270 | 0,211 | +0,058 | 7/18 |
| Pyannote | pilot | 0,322 | 0,393 | 0,132 | 0,163 | 0,443 | 0,211 | +0,232 | 11/18 |
| DiCoW | dev | 0,241 | 0,290 | 0,127 | 0,253 | 0,488 | 0,243 | +0,244 | 29/30 |
| ECAPA | dev | 0,399 | 0,453 | 0,286 | 0,258 | 0,845 | 0,235 | +0,609 | 7/30 |
| Pyannote | dev | 0,465 | 0,501 | 0,362 | 0,247 | 0,928 | 0,235 | +0,693 | 5/30 |

Bảng 4.4 chi tiết cpWER trên tập kiểm tra pilot theo từng điều kiện; Hình 4.1 gộp cả hai tập.

Bảng 4.4. cpWER theo điều kiện trên tập pilot

| Chồng tiếng | Nhiễu | DiCoW | ECAPA | Pyannote | DiCoW oracle | PhoWhisper oracle |
|---|---|---|---|---|---|---|
| 0% | sạch | 0,380 | 0,068 | 0,303 | 0,173 | 0,068 |
| 0% | SNR 15 dB | 0,413 | 0,068 | 0,349 | 0,145 | 0,068 |
| 0% | SNR 5 dB | 0,524 | 0,253 | 0,404 | 0,281 | 0,111 |
| 15% | sạch | 0,204 | 0,210 | 0,407 | 0,170 | 0,204 |
| 15% | SNR 15 dB | 0,406 | 0,183 | 0,360 | 0,232 | 0,210 |
| 15% | SNR 5 dB | 0,533 | 0,343 | 0,508 | 0,306 | 0,222 |
| 30% | sạch | 0,229 | 0,260 | 0,548 | 0,226 | 0,271 |
| 30% | SNR 15 dB | 0,370 | 0,538 | 0,507 | 0,244 | 0,328 |
| 30% | SNR 5 dB | 0,533 | 0,502 | 0,601 | 0,339 | 0,417 |

![Hình 4.1. cpWER của ba hệ theo điều kiện chồng tiếng và nhiễu (pilot và dev gộp, 48 phiên)](figures/4-1-cpwer-dieu-kien.png)

**Nhận dạng nội dung: mỗi hướng có lợi thế ở một vùng.** Khi loại bỏ lỗi phân người nói bằng nhãn oracle (Hình 4.2), PhoWhisper chép đúng hơn DiCoW ở hội thoại không chồng tiếng: cpWER 0,105 so với 0,195. Lý do hợp lý là PhoWhisper được tinh chỉnh riêng cho tiếng Việt, trong khi DiCoW là mô hình đa ngôn ngữ chưa được đánh giá riêng cho tiếng Việt. Khi chồng tiếng tăng lên 30%, thứ tự đảo ngược: PhoWhisper tăng lên 0,367, còn DiCoW chỉ tăng lên 0,292. Đây là điểm yếu của cách cắt đoạn đã nêu ở Mục 2.3: đoạn cắt ở vùng chồng tiếng chứa hai giọng, còn DiCoW nhận toàn bộ âm thanh cùng mặt nạ STNO nên vẫn tách được lời của người mục tiêu. Kết quả này khớp với luận điểm chính của bài báo tham chiếu [1], nay được kiểm chứng trên tiếng Việt. Gộp cả hai tập, PhoWhisper tốt hơn DiCoW trung bình 0,014 cpWER oracle (khoảng tin cậy 95%: 0,003–0,028), tức là chênh lệch nhỏ.

![Hình 4.2. cpWER oracle theo tỷ lệ chồng tiếng: PhoWhisper cắt đoạn và DiCoW (pilot và dev gộp)](figures/4-2-oracle-chong-tieng.png)

**Phân người nói: hai hệ cắt đoạn không ổn định.** Trên tập pilot, ECAPA đạt cpWER thấp nhất (0,270). Tuy nhiên trên tập dev, cả hai hệ cắt đoạn sụp: ECAPA đếm đúng số người ở 7/30 phiên, gộp hai người thành một ở 13/30 phiên; Pyannote đếm đúng 5/30. Gán nhầm người nói tăng lên 0,29–0,36 và cpWER lên 0,85–0,93, trong khi WER vẫn chỉ khoảng 0,25. Nguyên nhân với ECAPA là ngưỡng phân cụm cố định τ = 0,7: theo (2.9), một ngưỡng duy nhất không phù hợp với mọi bộ giọng, cùng hiện tượng đánh đổi giữa nhận nhầm và từ chối nhầm khi chọn ngưỡng θ ở bài toán xác minh người nói. DiariZen dự đoán trực tiếp hoạt động người nói bằng mạng đầu-cuối nên ổn định hơn nhiều: đếm đúng 29/30 phiên dev. Gộp 6 hội thoại, cpWER của Pyannote cao hơn DiCoW 0,292 (khoảng tin cậy 0,133–0,452); cpWER của ECAPA cao hơn DiCoW 0,175 nhưng khoảng tin cậy (−0,034 đến 0,361) chứa 0, nên với 6 hội thoại chưa kết luận được ECAPA kém hơn có ý nghĩa thống kê.

**Ảnh hưởng của nhiễu.** Ở cả ba hệ, nhiễu SNR 5 dB làm WER tăng thêm 0,1–0,3 và làm khối phân người nói gán nhầm nhiều hơn. Với DiariZen, khi nhiễu, hệ có xu hướng gộp người; với ECAPA, hệ có xu hướng tách thừa người (5–6 cụm cho 3 người ở pilot), vì embedding của cửa sổ nhiễu nằm xa các tâm cụm sạch.

**RQ2.** Trên dev, Δ cpWER của DiCoW là 0,244 (bootstrap theo hội thoại: 0,210–0,306), của hai hệ cắt đoạn là 0,61–0,69. Ở điều kiện sạch, khoảng cách của DiCoW chỉ 0,05–0,09. Nghĩa là với cả ba hệ, phần lớn chênh lệch giữa bản chép lời theo người nói và bản chép lời đúng người đến từ khâu phân người nói, không phải từ khâu chép chữ.

**DER.** RTTM tham chiếu của dữ liệu mô phỏng tính theo cả câu nói, gồm khoảng lặng đầu và cuối câu, nên phần bỏ sót của DER gần như cố định (khoảng 0,18 ở dev) và DER chỉ dùng để so sánh tương đối. Thành phần gán nhầm người nói là chỉ số đáng tin cậy hơn. Nhóm chạy thêm tập pilot-speech (18 phiên) có nhãn theo khoảng tiếng nói do VAD tạo; với DiCoW, gán nhầm chỉ 0–0,06, F1 phát hiện vùng chồng tiếng 0,46–0,60, cpWER trung bình 0,260 so với 0,227 khi dùng nhãn oracle.

**Cuộc họp tổng hợp.** Bảng 4.5 trình bày kết quả trên 12 phiên họp Kokoro, gộp theo điều kiện trên ba cuộc họp 3, 4 và 5 người.

Bảng 4.5. Kết quả của ba hệ trên cuộc họp tổng hợp

| Hệ | Điều kiện | Đếm đúng người | WER | cpWER | DER chặt |
|---|---|---|---|---|---|
| DiCoW | sạch | 2/3 | 0,178 | 0,357 | 0,144 |
| DiCoW | chồng tiếng | 2/3 | 0,157 | 0,367 | 0,154 |
| DiCoW | SNR 5 dB | 0/3 | 0,099 | 0,729 | 0,363 |
| DiCoW | chồng tiếng + SNR 5 dB | 0/3 | 0,122 | 0,753 | 0,372 |
| DiCoW | trung bình | 4/12 | 0,139 | 0,551 | 0,258 |
| ECAPA | sạch | 1/3 | 0,072 | 0,949 | 0,527 |
| ECAPA | chồng tiếng | 2/3 | 0,097 | 0,958 | 0,525 |
| ECAPA | SNR 5 dB | 0/3 | 0,140 | 0,973 | 0,523 |
| ECAPA | chồng tiếng + SNR 5 dB | 0/3 | 0,162 | 0,840 | 0,453 |
| ECAPA | trung bình | 3/12 | 0,118 | 0,930 | 0,507 |
| Pyannote | sạch | 1/3 | 0,078 | 0,494 | 0,265 |
| Pyannote | chồng tiếng | 1/3 | 0,094 | 0,527 | 0,283 |
| Pyannote | SNR 5 dB | 0/3 | 0,148 | 0,872 | 0,480 |
| Pyannote | chồng tiếng + SNR 5 dB | 0/3 | 0,174 | 0,830 | 0,439 |
| Pyannote | trung bình | 2/12 | 0,124 | 0,681 | 0,367 |

Xu hướng giống dữ liệu mô phỏng. PhoWhisper chép chữ tốt hơn (WER 0,118–0,124 so với 0,139 của DiCoW), nhưng DiCoW cho cpWER thấp nhất nhờ phân người nói tốt hơn: 0,551 so với 0,681 của Pyannote và 0,930 của ECAPA. Ở điều kiện sạch, DiariZen đếm đúng người ở họp 3 và 4 người; khi thêm nhiễu SNR 5 dB, cả ba hệ đều đếm sai ở mọi cuộc họp và cpWER tăng lên 0,73–0,97. Kết quả rất kém của ECAPA ở đây có thể một phần do giọng tổng hợp khác phân bố giọng thật mà ECAPA được huấn luyện; nhóm chưa kiểm chứng giả thuyết này. WER ở bảng này nối lời theo thời gian nên phạt cả lỗi lặp: ở họp sprint có chồng tiếng, DiCoW chép một câu cho cả hai người nói và sinh vòng lặp ngắn "p ừ ừ…", làm WER lên 0,45 dù phần lớn câu được nhận đúng.

## 4.6. Kết quả RQ3: đánh dấu lượt cần soát

Với ngân sách soát 20% thời lượng nói, một lượt được coi là sai khi WER của lượt vượt 0,3. Bảng 4.6 so sánh bốn biến thể với trọng số mặc định.

Bảng 4.6. Chất lượng đánh dấu lượt cần soát (F1 và tỷ lệ từ còn sai sau khi soát 20%)

| Biến thể | DiCoW pilot F1 | DiCoW pilot còn sai | DiCoW họp tổng hợp F1 | DiCoW họp tổng hợp còn sai | ECAPA pilot F1 | Pyannote pilot F1 |
|---|---|---|---|---|---|---|
| Chọn ngẫu nhiên | 0,430 | 0,331 | 0,263 | 0,505 | 0,284 | 0,257 |
| Chỉ tín hiệu ASR | 0,514 | 0,305 | 0,398 | 0,491 | 0,523 | 0,525 |
| Không dùng tín hiệu người nói | 0,560 | 0,296 | 0,496 | 0,491 | 0,647 | 0,629 |
| Đầy đủ | 0,558 | 0,295 | 0,507 | 0,462 | 0,584 | 0,562 |

Diễn giải theo đúng yêu cầu của đặc tả: trên tập pilot với hệ chính, nếu người dùng chỉ soát lại 20% thời lượng nói do hệ thống chỉ ra, tỷ lệ từ tham chiếu còn sai giảm từ 40,1% xuống 29,5%; nếu chọn ngẫu nhiên 20% thì còn 33,1%. Trên cuộc họp tổng hợp, các con số tương ứng là 56,8%, 46,2% và 50,5%. Các tỷ lệ này tính trên lời của người nói đã được gán, không phải WER cả tệp. Hình 4.3 cho thấy đường của cơ chế đánh dấu nằm dưới đường chọn ngẫu nhiên ở hầu hết các mức soát, rõ nhất trong khoảng 20–70%. Đường không về 0 khi soát 100% vì phần lời mà khối phân người nói bỏ sót hoàn toàn không thuộc lượt nào để soát.

![Hình 4.3. Tỷ lệ từ còn sai theo tỷ lệ thời lượng được soát, hệ DiCoW trên tập pilot](figures/4-3-rui-ro-ty-le-soat.png)

Logprob mà nhóm bổ sung cho DiCoW giúp biến thể chỉ ASR vượt rõ chọn ngẫu nhiên; trước khi bổ sung, hai biến thể này cho kết quả như nhau vì DiCoW không có tín hiệu ASR nào. Kết hợp thêm nghi lặp, thời lượng và tín hiệu người nói tăng F1 thêm 0,04 trên pilot và 0,11 trên họp tổng hợp.

Nhóm tín hiệu người nói (chồng tiếng và khớp người nói) hành xử khác nhau giữa hai hướng. Ở hai hệ cắt đoạn, nơi tín hiệu khớp người nói là biên phân cụm (2.10), thêm nhóm này làm F1 giảm (ECAPA 0,647 xuống 0,584; Pyannote 0,629 xuống 0,562): khi bản thân phân cụm sai, biên của nó không phản ánh lỗi. Ở DiCoW, nơi tín hiệu khớp người nói lấy từ mặt nạ STNO, thêm nhóm này không làm giảm F1 trên pilot và tăng F1 trên họp tổng hợp, nơi lỗi lọt lời và đếm thiếu người phổ biến. Tiêu chí đặt ra trong đặc tả, bản đầy đủ tốt hơn rõ rệt bản chỉ ASR ở ít nhất 6/9 điều kiện, không đạt: với DiCoW, bản đầy đủ có F1 cao hơn ở cả hai phiên trong 2/9 điều kiện và ở một phiên trong 5/9 điều kiện. F1 giữa các hệ không so sánh trực tiếp được, vì tỷ lệ lượt sai và cách chia lượt của mỗi hệ khác nhau.

Nhóm cũng thử hiệu chỉnh trọng số trên tập dev (256 bộ trọng số ngẫu nhiên, chọn theo F1). Trọng số tìm được đặt nặng logprob (0,49) nhưng khi áp lên pilot cho F1 0,547, không tốt hơn trọng số mặc định, nên hệ thống giữ trọng số mặc định. Với 2–4 hội thoại gốc mỗi tập, các khác biệt dưới 0,02 không có ý nghĩa thống kê.

## 4.7. Thử nghiệm giải mã và cuộc họp thật

**Tham số giải mã.** Trên tập dev riêng gồm 20 câu FLEURS và 20 câu VietMed, chuyển DiCoW từ giải mã tham lam sang beam search với b = 3 không đổi WER trên FLEURS (14,49%) và chỉ giảm WER VietMed từ 23,49% xuống 23,28%. Với b = 5, mô hình rơi vào vòng lặp trên bản ghi họp tiếng Anh AMI, WER lên 185,82%. Hệ thống giữ giải mã tham lam vì beam search không cải thiện rõ và có nguy cơ gây vòng lặp.

**Cuộc họp thật.** Trên bản ghi hội thoại nhóm COSV Đức–Ly dài 46,9 phút có transcript người chép, DiCoW đạt WER 29,17%, thấp hơn PhoWhisper chạy trên cùng RTTM (36,48%). Trên bảy cuộc họp thật khác không có đáp án, tỷ lệ chồng tiếng theo RTTM dự đoán là 0–14,7% thời gian nói. Lỗi nghiêm trọng nhất quan sát được là vòng lặp giải mã của DiCoW (một cụm từ lặp hàng trăm lần) ở 3/7 cuộc họp; ràng buộc không lặp 6-gram loại bỏ được hiện tượng này với chi phí tăng WER 0,15 điểm phần trăm, và lượt có tỷ số nén lớn hơn 2,4 luôn được đánh dấu. Các lỗi còn lại gồm đếm thiếu người nói (nhóm 6–7 người còn 4) và nhận sai tên riêng, thuật ngữ ("phai" thay cho file, "report" thay cho repo).

## 4.8. Biên bản và hiệu năng

Biên bản do `gemini-3-flash` tạo trên năm cuộc họp thật, do một thành viên chấm, bắt đúng các quyết định và việc cần làm chính, đúng người nhận và thời hạn ở cuộc họp có giao việc rõ ràng, không bịa người phụ trách hay thời hạn. Lỗi của biên bản chủ yếu đến từ lỗi nhận dạng (tên, thuật ngữ), không phải từ LLM. Với hỏi đáp, khi đưa toàn bộ transcript vào ngữ cảnh, câu hỏi về thời hạn được trả lời đúng; câu hỏi nối tiếp chưa được hỗ trợ.

Thời gian xử lý của hệ chính trên RTX 3050 Laptop có RTF 0,22–0,26, tức cuộc họp 15 phút xử lý trong khoảng 3,5–4 phút; phân người nói chiếm khoảng 60–70% thời gian. Bộ nhớ GPU đỉnh khoảng 2,2 GB nhờ giải phóng DiariZen trước khi nạp DiCoW. Đặc tả đặt mục tiêu RTF ≤ 2 trên GPU T4; nhóm không đo trên T4, nhưng số đo trên GPU 4 GB yếu hơn đã thấp hơn mục tiêu nhiều lần.

# CHƯƠNG 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết quả đạt được

Về sản phẩm, đề tài đã xây dựng trợ lý biên bản họp tiếng Việt gồm luồng xử lý DiariZen + DiCoW, cơ chế đánh dấu lượt cần soát, website soát sửa, tạo biên bản bằng LLM có trích nguồn, đóng gói Docker và bộ công cụ đánh giá tái lập được.

Về nghiên cứu, đề tài so sánh hướng cắt đoạn (một hệ do nhóm cài đặt dựa trên ECAPA và một hệ Pyannote) với hướng nhận dạng theo người nói mục tiêu của bài báo tham chiếu trên cùng dữ liệu tiếng Việt, và trả lời ba câu hỏi như sau:

- **RQ1.** Khi biết đúng người nói, PhoWhisper cắt đoạn chép tốt hơn DiCoW ở hội thoại không chồng tiếng, còn DiCoW tốt hơn khi chồng tiếng 30%. Nhiễu SNR 5 dB ảnh hưởng mạnh hơn chồng tiếng ở cả ba hệ.
- **RQ2.** Phân người nói là nguồn chênh lệch lớn nhất của bản chép lời theo người nói. DiariZen ổn định hơn hai hệ phân cụm: đếm đúng số người ở 29/30 phiên dev, so với 7/30 của ECAPA và 5/30 của Pyannote. Kết quả tốt của ECAPA trên tập pilot không lặp lại trên dev, cho thấy ngưỡng phân cụm cố định không tổng quát.
- **RQ3.** Cơ chế đánh dấu tốt hơn chọn ngẫu nhiên ở cả ba hệ. Soát 20% thời lượng do hệ thống chọn giảm tỷ lệ từ còn sai từ 40,1% xuống 29,5%, so với 33,1% khi chọn ngẫu nhiên. Tín hiệu khớp người nói theo STNO do nhóm bổ sung không làm giảm chất lượng đánh dấu, trong khi biên phân cụm của hệ cắt đoạn làm giảm. Tiêu chí 6/9 điều kiện của đặc tả không đạt; đóng góp riêng của tín hiệu người nói chưa ổn định giữa các bộ dữ liệu.

## 5.2. Hạn chế

- Dữ liệu có tham chiếu chủ yếu là mô phỏng và giọng tổng hợp; mỗi tập chỉ có 2–4 hội thoại gốc nên khoảng tin cậy rộng, và kết quả có thể đảo chiều giữa hai tập như trường hợp ECAPA. Nhãn tiếng nói của dữ liệu mô phỏng chưa được người nghe kiểm tra.
- Dữ liệu mô phỏng ghép từ câu đọc VIVOS, gần với dữ liệu mà PhoWhisper được tinh chỉnh, nên lợi thế chép chữ của PhoWhisper ở vùng không chồng tiếng có thể không giữ nguyên trên họp thật.
- Phân người nói còn đếm thiếu người khi nhiễu hoặc khi nhóm đông. Ngưỡng phân cụm của hệ ECAPA chưa được chọn theo từng bản ghi.
- Mô hình được dùng nguyên bản, chưa tinh chỉnh cho tiếng Việt hội họp; tên riêng và thuật ngữ còn nhận sai.
- Logprob chỉ có cho bản ghi dài hơn 30 giây; một số người nói phải giải mã lại không có logprob do lỗi của thư viện.
- Chưa đo công sức soát sửa của người dùng thật; đánh giá biên bản mới dựa trên một người chấm; ứng dụng là bản demo một tiến trình, chưa có đăng nhập.

## 5.3. Hướng phát triển

- Thu thập bộ họp tiếng Việt thật có nhãn đã nghe kiểm, chia dev/test theo cuộc họp, để đánh giá RQ1–RQ3 ngoài mô phỏng.
- Kết hợp điểm mạnh của hai hướng: dùng DiariZen cho phân người nói và chọn bộ nhận dạng theo mức chồng tiếng ước lượng, hoặc tinh chỉnh DiCoW trên tiếng Việt.
- Cho người dùng nhập số người dự và danh sách tên, thuật ngữ trước khi xử lý để giảm đếm thiếu người và nhận sai tên.
- Thử SE-DiCoW của cùng nhóm tác giả, dùng mẫu giọng để tách người nói tốt hơn trong đoạn chồng tiếng.
- Hiệu chỉnh trọng số đánh dấu trên dữ liệu thật và đo thời gian soát sửa có và không có cờ.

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
