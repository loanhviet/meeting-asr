# Meeting Minutes ASR

**Giới thiệu dự án cho thành viên mới · 01/11/2026**

## 1. Mục tiêu và cách hoạt động

Dự án giúp biến **bản ghi cuộc họp tiếng Việt thành nội dung có thể kiểm tra và sử dụng**: ai nói gì, đã quyết định gì, ai nhận việc và hạn cuối là khi nào. Phạm vi là họp thông thường; họp công nghệ chỉ là một trường hợp.

![Luồng chính của ứng dụng](diagrams/onboarding-flow-vi.svg)

*Hình 1. Rút gọn từ các sơ đồ đã có, giữ luồng chính và đổi nhãn sang tiếng Việt.*

### Cách nghe từng người, hiểu đơn giản

**DiariZen** tìm khoảng thời gian của từng người nói. **DiCoW** nhận âm thanh cùng chỉ dẫn “hãy nghe người này”, rồi viết lại lời của người đó. Khi hai người nói cùng lúc, hệ thống vẫn cố nhận lời riêng của từng người.

Chỉ dẫn gồm bốn trạng thái: im lặng, người cần nghe đang nói, người khác nói, hoặc nói chồng. Bài báo gọi chúng là **STNO**; phần **FDDT** bên trong mô hình giúp xử lý từng trạng thái. Chia người nói sai vẫn có thể làm nhận chữ sai.

Dự án dùng mô hình đã được tác giả huấn luyện, **chưa huấn luyện thêm**. Phần tự xây gồm nối mô hình vào ứng dụng, lưu kết quả, nghe/sửa, biên bản, hỏi đáp và công cụ chấm chất lượng. Cách cũ PhoWhisper được giữ để so sánh.

### Đã có những chức năng nào?

| Phần | Hiện đã làm được |
|---|---|
| Nhận dạng | Đọc file ghi âm, chia người nói, tạo bản chữ có thời gian |
| Soát sửa | Nghe lại, đánh dấu lượt cần kiểm tra, sửa chữ, đổi/gộp người nói; lưu sửa và giữ bản gốc |
| Biên bản | Rút ý chính, quyết định, việc cần làm; dẫn về lượt nói nguồn; có ba mẫu trình bày |
| Hỏi đáp | Hỏi về một cuộc họp, xem câu trả lời và bấm nguồn để nghe lại |
| Xuất và đánh giá | Xuất Markdown/PDF/phụ đề; có công cụ chuẩn bị dữ liệu, chạy so sánh và chấm điểm |

**Các phần ứng dụng:** giao diện web dùng Next.js; FastAPI nhận yêu cầu và chạy xử lý nền; SQLite giữ thông tin và bản sửa; audio/kết quả nằm trên ổ đĩa. Hiện xử lý audio lần lượt, chưa nhận dạng trực tiếp khi đang họp.

**Hiện trạng:** luồng chính đã chạy xuyên suốt. Chất lượng còn cần cải thiện và kiểm tra trên nhiều cuộc họp Việt có đáp án đã được nghe rà.

<!-- PAGE -->

## 2. Kết quả hiện tại và giới hạn

### Đã chạy và đo thực tế

Đợt 26/10 đã chạy **143 đầu vào qua luồng đầy đủ**, 100 lượt chia người nói và 130 lượt nhận chữ đối chứng, không có lượt chạy mô hình thất bại. Một số lượt dùng lại cùng audio; đây không phải số cuộc họp độc lập.

| Dữ liệu | Kết quả | Cần hiểu đúng phạm vi |
|---|---|---|
| 40 đoạn đọc FLEURS | Lỗi chữ **14,94%** | Lời đọc, chưa đại diện cuộc họp |
| 63 đoạn ViMD | Lỗi chữ **20,82%** | Kiểm tra thêm giọng vùng miền |
| 27 đoạn VietMed | Lỗi chữ **24,19%** | Nội dung y tế, đoạn ngắn |
| Hội thoại COSV gần 47 phút | Lỗi chữ **29,17%** | Kết quả thăm dò, cần rà cách ghi bản chuẩn |
| 100 file ViYT-Diar | Lỗi người nói **14,07%**; cách chấm có dung sai **7,83%** | Chủ yếu hai người, ít nói chồng; ba file nhãn nguồn cần nghe rà |

“Lỗi chữ” ở đây là **WER**: tính chữ sai, thiếu và thừa so với bản chuẩn; tiếng Việt tách bằng khoảng trắng. “Lỗi người nói” là **DER**: tính thời gian bỏ sót, nhận thừa hoặc gán nhầm người. Hai loại điểm càng thấp càng tốt nhưng không thay thế nhau. Điểm có dung sai bỏ qua sai lệch biên 0,25 giây và bỏ phần nói chồng.

### Các thử nghiệm đã giúp chọn hướng đi

- **DiCoW và cách cũ:** thử nhỏ trên hai hội thoại gốc cho thấy DiCoW gán lời theo người tốt hơn nhưng nhận chữ chưa tốt hơn đều. PhoWhisper có điểm tốt trên một số nhóm đoạn ngắn; chưa đủ để đổi toàn hệ.
- **Thử nhiều phương án nhận chữ:** trên 41 mẫu, tăng từ 1 lên 3 phương án chỉ giảm một lỗi tiếng Việt; 5 phương án gây lặp chữ dài ở một mẫu. Vì vậy vẫn giữ **beam 1**, tức cách tìm câu chữ đang dùng.
- **Kimi gợi ý sửa:** trên 30 đoạn chỉnh thử, lỗi chữ giảm **18,44% → 16,58%**, nhưng cũng có sửa sai mới và lỗi gọi dịch vụ. Chưa tự áp dụng; chưa có bước duyệt gợi ý trên web.
- **DeepSeek cho biên bản/hỏi đáp:** ngày 29/10 gọi được; đúng trạng thái trả lời/từ chối **20/20**, ba mẫu biên bản đúng định dạng **3/3** trên dữ liệu hư cấu. **Chưa chứng minh nội dung đúng trên họp người thật.**

### Điều chưa thể khẳng định

Chưa có bộ họp Việt nhiều chủ đề, nhiều người và nói chồng đủ tốt để nghiệm thu toàn hệ. Chưa đo rõ người dùng tiết kiệm bao nhiêu thời gian sửa. Bài báo, dữ liệu và cấu hình thử hiện tại khác nhau, nên **chưa gọi đây là tái lập đầy đủ kết quả paper**.

*Số liệu lấy từ các lượt chạy đã lưu ngày 26–29/10, không phải phép đo mới. Chi tiết: [đánh giá](GENERAL_MEETING_EVALUATION_2026-10-26.md), [thử cách nhận chữ](ASR_IMPROVEMENT_ROUND1_2026-10-26.md), [Kimi](KIMI_ASR_EXPERIMENT_2026-10-22.md), [DeepSeek](DEEPSEEK_TRIAL_2026-10-29.md).*

<!-- PAGE -->

## 3. Đã có chức năng nhưng cần làm sâu hơn

### Chat: tìm được đoạn chưa chắc trả lời đúng

**RAG** nghĩa là tìm đoạn liên quan trước, rồi đưa cho AI trả lời. Hiện hệ thống tìm theo từ bằng **BM25**, lấy thêm lời trước/sau, sau đó kiểm định dạng và mã lượt nói được dẫn. Bản chữ đã sửa được dùng làm nguồn; nguồn chưa được soát có cảnh báo.

![Cách hỏi đáp hiện tại](diagrams/onboarding-qa-vi.svg)

*Hình 2. Rút gọn từ sơ đồ hỏi đáp hiện có. Mũi tên chỉ luồng đã triển khai.*

**Điểm còn yếu:** tìm theo từ dễ bỏ sót cách diễn đạt khác; dẫn đúng mã lượt nói chưa chứng minh câu trả lời đúng nghĩa. Màn hình có lịch sử, nhưng AI **chưa dùng câu trước để hiểu câu nối tiếp**. Chưa hỏi qua nhiều cuộc họp hoặc tài liệu dự án.

**Cần làm tiếp:** xây bộ câu hỏi tiếng Việt có đáp án; thử tìm theo cả từ và nghĩa, chọn lại đoạn nguồn tốt nhất; dùng lịch sử có giới hạn để hiểu “việc đó/bạn ấy”; kiểm câu trả lời có đủ ý và được nguồn hỗ trợ không. Ví dụ, phải trả đúng **thứ Năm** nếu cuộc họp đã sửa hạn từ thứ Sáu sang thứ Năm. Đây là hướng phát triển, chưa phải chức năng đã có.

### Các phần khác cũng cần đầu tư

| Phần | Còn cơ bản ở đâu? | Hướng làm sâu |
|---|---|---|
| Nghe đúng chữ/người | Vẫn sai tên, số, lượt ngắn và nói chồng | Phân loại lỗi trên họp thật; so các cách trên cùng audio trước khi đổi cấu hình |
| Cờ cần nghe lại | Chọn lượt trong ngân sách 20% thời lượng lượt nói dự đoán; điểm chưa được kiểm chứng đủ | So với chọn ngẫu nhiên; đo lỗi còn lại và công sửa. Phần mất lời hoàn toàn có thể không có lượt để đánh dấu |
| Biên bản dài | Tạo từng đoạn rồi ghép kết quả; mới loại mục trùng hoàn toàn | Gom ý trùng khác cách viết, nối người/hạn ở xa nhau, xử lý quyết định bị đính chính; chấm đúng và đủ |
| Sửa chữ và gợi ý Kimi | Sửa chữ/người được; chưa chỉnh thời gian đầy đủ, chưa duyệt gợi ý trên web | Cho nghe và chấp nhận/từ chối từng gợi ý; bổ sung chia/nối lượt khi cần; đo thời gian sửa |
| Vận hành | Một luồng xử lý; chưa đăng nhập, phân quyền, hủy việc hoặc sao lưu/khôi phục đầy đủ | Đo file 5/15/30 phút; giảm thời gian nạp mô hình; bổ sung quyền và phục hồi dữ liệu khi dùng chung |

**Cách kiểm tra chung:** dùng cùng dữ liệu để so trước/sau; chấm riêng chữ, người nói, biên bản và hỏi đáp; ghi lỗi tên, số, phủ định, người phụ trách và hạn cuối. Một câu trôi chảy hoặc file xuất thành công chưa chứng minh nội dung đúng.

<!-- PAGE -->

## 4. Việc tiếp theo và cách tham gia

### Thứ tự ưu tiên

| Bước | Công việc | Kết quả cần có |
|---|---|---|
| **1. Chuẩn bị dữ liệu** | Khoảng 8 họp Việt, 6–10 phút/cuộc; 2–6 người, nhiều điều kiện thu. Chia 4 bản chỉnh thử/4 bản kiểm tra riêng theo cuộc họp gốc | Bản chữ/người nói đã nghe rà; câu hỏi, đáp án và nguồn. Hai người kiểm tra chéo phần khó |
| **2. Làm sâu chat** | Giữ cách hiện tại làm mốc; thử tìm theo nghĩa, chọn nguồn tốt hơn và hiểu câu nối tiếp | Bảng so tìm đủ nguồn, trả lời đúng/đủ, biết từ chối; kèm thời gian và số lần gọi dịch vụ |
| **3. Giảm công sửa** | So nhận chữ, chỉnh cờ nghe lại, duyệt gợi ý Kimi và cải thiện biên bản dài | Ít lỗi quan trọng hơn và đo được giảm công nghe/sửa |
| **4. Kiểm tra trọn luồng** | Upload → nghe/sửa → tạo lại biên bản → hỏi → xuất trên họp người thật; đo file dài | Danh sách lỗi, cấu hình chốt, demo và hướng dẫn chạy lại |

Đây là kế hoạch đề xuất, chưa phải lịch cam kết. Chưa ưu tiên huấn luyện thêm; cần biết lỗi nào phải giải quyết và có dữ liệu học riêng trước.

**Phần nghiên cứu vẫn phải giữ:** đo tác động của nhiễu/nói chồng; so mốc người nói chuẩn với máy đoán để tìm nguyên nhân lỗi; kiểm cách chọn đoạn cần nghe lại có tốt hơn chọn ngẫu nhiên không. Công cụ đã có, nhưng nhãn và thí nghiệm chính chưa hoàn tất. Bộ kiểm tra giữ riêng không dùng để chỉnh cách làm hoặc huấn luyện.

### Bạn mới có thể bắt đầu từ đâu?

Gợi ý: người đang làm dự án phụ trách mô hình và nối ứng dụng; **bạn mới phụ trách bộ câu hỏi, tìm nguồn và đánh giá chat**. Việc đầu tiên là chọn một họp đã nghe rà, viết 5–8 câu hỏi gồm câu có đáp án, câu nối tiếp và câu thiếu dữ kiện; ghi nguồn đúng, chạy cách hiện tại rồi chọn một lỗi để cải thiện.

| Muốn hiểu/sửa phần nào? | File bắt đầu |
|---|---|
| Luồng xử lý / chia người và nhận chữ | `src/meeting_asr/pipeline.py`, `dicow_runner.py` |
| Chat / biên bản / cờ nghe lại | `ask.py`, `summarize.py`, `confidence.py` trong cùng thư mục |
| Lưu bản sửa / giao diện chat | `jobs.py`, `web/components/AskMeetingPanel.tsx` |

### Mở ứng dụng và giới thiệu tối nay

Trên máy đã cài môi trường, chạy từ gốc dự án ở hai cửa sổ lệnh:

```bash
# Cửa sổ 1
.venv/bin/meeting-asr serve
# Cửa sổ 2
cd web
npm run dev
```

Mở **http://127.0.0.1:3000**. Máy mới làm theo [README](../README.md) và [hướng dẫn DiCoW](../DICOW.md); cần bàn giao thêm audio, mô hình/tài liệu local và cấu hình dịch vụ AI qua kênh riêng. Chỉ clone code chưa đủ. Mặc định hiện là DiariZen + DiCoW; biên bản/chat chọn DeepSeek, cần bật và cấu hình dịch vụ.

Demo ngắn: dùng [audio 2 phút](hop_tien_do_du_an_2_phut.wav) → sửa một lượt → tạo lại biên bản → hỏi một câu → nghe nguồn → xuất PDF. Audio này là cuộc họp hư cấu bằng giọng tổng hợp, chỉ dùng minh họa. Cuối buổi chốt gói việc đầu, đầu ra và người kiểm tra.
