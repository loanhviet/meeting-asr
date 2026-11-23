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
