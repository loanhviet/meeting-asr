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
