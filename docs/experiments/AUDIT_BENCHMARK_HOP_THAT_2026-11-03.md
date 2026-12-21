# Benchmark và audit trên cuộc họp tiếng Việt thật — 03/11/2026

**Mục tiêu:** tự tìm các cuộc họp tiếng Việt thật, chạy toàn luồng (DiariZen + DiCoW → biên bản →
chat), rồi rút ra hạn chế và hướng cải thiện phù hợp nhất cho một sản phẩm xây từ bài báo DiCoW.

**Cách đọc mức bằng chứng:** **[CM]** đã đo trên dữ liệu của lượt này · **[GT]** giả thuyết cần
kiểm chứng thêm. Chưa có cuộc họp nào trong bộ có đáp án đầy đủ cả chữ lẫn người nói, nên phần lớn
chỉ số dưới đây là **chỉ số không cần đáp án**, cộng với một bản ghi có transcript người chép.

---

## 1. Tóm tắt

| # | Phát hiện | Mức | Tác động |
|---|---|---|---|
| 1 | **DiCoW lặp chữ hàng trăm lần** ở 3/7 cuộc họp mới (một cụm 4 chữ lặp tới 218–429 lần); ở họp phụ huynh, DiCoW sinh ra 4.937 âm tiết, PhoWhisper chỉ 2.555. **Đã thử: `no_repeat_ngram_size=6` xóa được vòng lặp, WER COSV chỉ tăng 0,15 điểm** | CM | Văn bản bịa đi thẳng vào biên bản và chat |
| 2 | **Nhiều đoạn lặp không được gắn cờ:** confidence vẫn 0,6–0,7 dù compression ratio 14–46 (ngưỡng Whisper 2,4) | CM | Cờ "cần nghe lại" bỏ sót đúng lỗi nặng nhất |
| 3 | **Trên hội thoại thật dài, DiCoW tốt hơn PhoWhisper:** COSV Đức–Ly 47 phút, WER 29,17% so với 36,48% trên cùng RTTM | CM | **Đảo ngược** đề xuất "ghép PhoWhisper" của audit 02/11 |
| 4 | **Nói chồng trong họp thật chiếm 3–15% thời gian nói** (họp online UIT 14,7%), cao hơn nhiều so với ViYT (0,66%) | CM (theo RTTM dự đoán) | Củng cố lý do dùng DiCoW |
| 5 | **Lượt nói vụn:** 33–55% số lượt ngắn hơn 1,5 giây ở mọi cuộc họp | CM | Khó đọc; cờ dồn vào tiếng đệm |
| 6 | **Đếm thiếu người:** nhóm 7 thành viên → 4 người nói; nhóm 6 → 4 | CM (không rõ ai thực sự lên tiếng) | Người phụ trách bị gộp |
| 7 | **Thuật ngữ và tên bị nhận sai:** "phai" (file), "fight x t" (.txt), "chung" (Trung), "report" (repo) | CM | Lỗi đi thẳng vào biên bản |
| 8 | **Biên bản bằng `gemini-3-flash` khá tốt trên họp thật**: bắt đúng quyết định, người nhận việc, hạn, không bịa | CM (một người chấm) | Khâu LLM không còn là điểm yếu chính |
| 9 | **Chat:** BM25 bỏ sót lượt chứa hạn nộp; đưa toàn bộ transcript thì tìm ra; câu nối tiếp chưa hiểu | CM | Có cách sửa rẻ |
| 10 | **Tốc độ:** RTF 0,22–0,26 trên RTX 3050; chia người nói chiếm khoảng 60–70% thời gian | CM | Đủ dùng; không ưu tiên |

**Ưu tiên cải thiện (theo mức tác động lên biên bản cuối):**
1. **Chặn và đánh dấu đoạn lặp của DiCoW** (mục 5.1): sửa ở bước giải mã và luật gắn cờ bắt buộc.
2. **Đưa danh sách người dự và thuật ngữ vào luồng xử lý** (mục 5.2): để biên bản ghi đúng tên.
3. **Gộp lượt có xét tiếng đệm** (mục 5.3).
4. **Chat dùng toàn bộ transcript và lịch sử ngắn** (mục 5.4).

---

## 2. Bộ benchmark

| ID | Nguồn | Loại | Đoạn dùng | Người tham dự (theo nguồn) | Nhãn |
|---|---|---|---|---|---|
| ttcsn_nhom10 | YouTube `YTyPzRUlgEM` | Họp nhóm môn Thực tập cơ sở ngành, online | Toàn bộ 10,4 phút | 7 thành viên (mô tả video) | Không |
| qlda_nhom2_15min | YouTube `4oXo5fGj_KU` | Họp nhóm môn Quản lý dự án, có giao việc tuần 1 | 55:00 → hết, 14,6 phút | Không ghi | Không |
| qlda_team8_15min | YouTube `q2lNTdZh-Zg` | Họp nhóm môn Quản lý dự án | 0–15 phút | Không ghi | Không |
| uit_15min | YouTube `gdBil7QZ4hg` | Họp nhóm 6 người, phân tích use case | 0–15 phút | 6 (mô tả video) | Phụ đề YouTube **tự động** |
| phu_huynh_15min | YouTube `yYU_C3w68Oc` | Họp phụ huynh đầu năm, phòng học | 18–33 phút | Không ghi | Không |
| parliament_10min | YouTube (Thông tin Chính phủ) | Phiên Quốc hội | Mẫu 10 phút có sẵn | — | Không |
| cosv_dung_an_15min | COSV-CVP | Trò chuyện nhóm tự nhiên | 0–15 phút | 4 | Có, nhưng cho cả bản 59 phút, không khớp đoạn |
| cosv_duc_ly_full | COSV-CVP | Phỏng vấn nhóm tự nhiên | Toàn bộ 46,9 phút | 3 | **Transcript người chép** |

- Kho COSV có 12 bản ghi nhưng đa số là phỏng vấn 1–2 người. Chỉ Dũng–An (4 người) và Đức–Ly (3 người)
  gần với họp nhóm; cả hai đã có trên máy.
- Không video YouTube nào có phụ đề tiếng Việt do người làm. Phụ đề tự động chỉ dùng làm
  **ý kiến thứ ba** để xem DiCoW hay PhoWhisper gần hơn, không phải đáp án.
- Audio lưu local ở `data/real/<id>/` (gitignore), không phân phối lại.

**Cấu hình:** mặc định của dự án (DiariZen `s80-md` + `DiCoW_v3_MLC`, beam 1, LLM tắt khi chạy ASR).
Đối chứng: PhoWhisper-medium chạy trên **đúng RTTM DiariZen dự đoán**. Biên bản và chat:
`gemini-3-flash` qua CLIProxyAPI, prompt production (xem
[LLM_MODEL_SELECTION_2026-11-03.md](LLM_MODEL_SELECTION_2026-11-03.md)).

---

## 3. Kết quả nhận chữ và chia người nói

| Cuộc họp | Người nói dự đoán / biết | Nói chồng (% speech) | Lượt/phút | Lượt < 1,5 s | Lặp 4-gram tối đa D / P | Âm tiết D / P | Bất đồng D~P | RTF |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ttcsn_nhom10 | 4 (1 ≈ 0%) / 7 | 6,8 | 18,0 | 55% | **158** / 2 | 1.969 / 1.692 | 0,65 | 0,26 |
| qlda_nhom2_15min | 7 / ? | 3,0 | 10,4 | 46% | 5 / 4 | 2.886 / 2.741 | 0,26 | 0,26 |
| qlda_team8_15min | 4 / ? | 0,2 | 10,7 | 34% | **215** / 4 | 2.387 / 2.011 | 0,58 | 0,24 |
| uit_15min | 4 / 6 | **14,7** | 23,2 | 54% | 3 / 3 | 3.167 / 3.303 | 0,58 | 0,25 |
| phu_huynh_15min | 4 / ? | 10,4 | 10,4 | 39% | **158** / 4 | **4.937** / 2.555 | 1,52 | 0,26 |
| parliament_10min | 2 (1 chiếm 100%) / ? | 0,0 | 7,5 | 16% | 9 / 12 | 2.121 / 1.905 | 0,17 | 0,23 |
| cosv_dung_an_15min | 4 / 4 | 8,1 | 22,7 | 46% | 3 / 3 | 3.243 / 3.177 | 0,38 | 0,23 |
| cosv_duc_ly_full | 3 / 3 | 9,6 | 25,7 | 51% | 6 / 5 | 12.470 / 12.640 | 0,35 | 0,22 |

D = DiCoW, P = PhoWhisper trên cùng RTTM. "Bất đồng" là tỉ lệ kiểu WER giữa hai bản chữ, gom theo
cửa sổ 2 phút, **không phải WER thật**.
"Lặp 4-gram" ở bảng này đếm trên luồng chữ đã trộn theo thời gian giữa các người nói, nên có thể
thấp hơn số đếm theo từng lượt ở mục 5.1.1 (ví dụ 158 so với 218): cùng một vòng lặp, khác cách đếm.

**Có đáp án (COSV Đức–Ly, 46,9 phút):** WER **DiCoW 29,17%**, **PhoWhisper 36,48%**, cùng
`word_error_rate` (chuẩn hóa cả hai phía) và cùng thứ tự nối theo thời gian. Con số của DiCoW khớp
đúng báo cáo 26/10, nên cách chấm đã được xác nhận.

**So với phụ đề YouTube tự động** (cửa sổ 2 phút có ít nhất 20 âm tiết; bên nào gần phụ đề hơn):
UIT: DiCoW 8/8 · QLDA nhóm 2: DiCoW 5/8 · Team 8: PhoWhisper 7/8 (đây là cuộc họp DiCoW bị lặp).

**Kết luận phần ASR:**
- **[CM]** Khi không bị lặp, DiCoW tốt hơn cascaded PhoWhisper trên hội thoại và họp thật.
- **[CM]** Điểm yếu lớn nhất của DiCoW là **vòng lặp giải mã**: một đoạn dài khoảng 30 giây bị thay bằng
  "ừ ừ ừ…", "gì gì gì…" hàng trăm lần. Ở họp phụ huynh, 11 lượt lặp đều nằm ở vùng mà RTTM ghi
  nói chồng 75–100%. **[GT]** Có thể DiCoW sinh chữ loạn khi mặt nạ STNO cho thấy người cần nghe
  không nói rõ.
- **[CM]** Khi tách cascaded như PhoWhisper, giải mã không bị lặp, nhưng mất ngữ cảnh và nhận sai nhiều hơn.

---

## 4. Biên bản và chat trên họp thật

**Biên bản** (`gemini-3-flash`, transcript chưa soát, nhãn `SPEAKER_xx`):

| Cuộc họp | Quyết định | Việc cần làm | Ghi chú |
|---|---|---|---|
| QLDA nhóm 2 | 3/3 đúng | Đủ 2 việc chính, đúng người, **đúng hạn** ("trước ngày 17", "Chủ nhật") | Tách đúng "anh Thắng gửi demo, nhóm trưởng viết thuyết minh" |
| Nhóm 10 | Không ghi quyết định | 3 việc; **bỏ sót** "sửa phần in thống kê rồi đẩy lên GitHub" | Ghi "Đạt và Chung", sai do ASR (đúng là Trung) |
| Team 8 | 2 | 3 việc, người nhận là `SPEAKER_02` khi người đó tự nhận | "report GitHub", đúng ra là repo |
| UIT | 5 | 0 (buổi phân tích, hợp lý) | 1 quyết định dẫn nguồn yếu |
| Phụ huynh | 0 | 1 | Phần lặp chữ không bị đưa vào thành mục riêng |

Không có trường hợp bịa người phụ trách hay hạn. **Lỗi còn lại chủ yếu đến từ ASR** (tên, thuật
ngữ, đoạn lặp), không phải từ LLM.

**Chat** (QLDA nhóm 2, 6 câu hỏi):

| Câu hỏi | BM25 hiện tại (`top_k=6`) | Toàn bộ transcript (31 nghìn ký tự) |
|---|---|---|
| Nhóm chốt dự án gì? | Đúng một phần (thiếu lần thống nhất sau) | Như cũ |
| Hạn nộp thuyết minh? | **Sai: "không tìm thấy"** (không lấy được lượt 133–134) | **Đúng** ("trước hôm mười bảy") |
| Ai viết thuyết minh? | Sai người | Sai người (LLM chọn đề xuất cũ thay vì lời chốt) |
| Khi nào gửi phiếu đánh giá? | Đúng | Đúng |
| Ngân sách? | Từ chối đúng | Từ chối đúng |
| "Còn việc đó thì ai làm?" | Không hiểu câu nối tiếp | — |

Câu trả lời thường chép nguyên văn câu ASR thay vì diễn đạt lại.

---

## 5. Hướng cải thiện (xếp theo tác động trên biên bản)

### 5.1 Chặn và đánh dấu vòng lặp của DiCoW — **P0**

| Bước | Làm gì | Bằng chứng | Chi phí |
|---|---|---|---|
| a | **Luật gắn cờ bắt buộc:** compression ratio > 2,4 hoặc một n-gram lặp ≥ 4 lần thì luôn gắn cờ, không qua ngân sách 20%, và **thu gọn phần lặp khi hiển thị và trước khi gửi LLM** (giữ bản gốc) | Mục 3: các lượt có ratio 14–46 vẫn không gắn cờ | Rất thấp |
| b | **Chống lặp lúc giải mã** (kết quả thí nghiệm ở mục 5.1.1) | Mã DiCoW có hỗ trợ; temperature fallback **crash** trên transformers 4.42.4 của tác giả | Thấp |

#### 5.1.1 Thí nghiệm chống lặp lúc giải mã

Giữ nguyên RTTM dự đoán (truyền làm đầu vào cố định) và chỉ đổi tham số giải mã của DiCoW. Biến thể
đối chứng cùng đường chạy cho **đúng y hệt** kết quả mặc định (WER COSV 29,17%), nên so sánh là sạch.

| Bản ghi | Lặp 4-gram tối đa: mặc định → `no_repeat_ngram_size=6` | Âm tiết: mặc định → mới (PhoWhisper) | Bất đồng với PhoWhisper |
|---|---|---|---|
| ttcsn_nhom10 | 218 → **3** | 1.969 → 1.758 (1.692) | 0,67 → 0,50 |
| phu_huynh_15min | 429 → **7** | 4.937 → 2.754 (2.555) | 1,52 → 0,68 |
| qlda_team8_15min | 218 → **3** | 2.387 → 2.214 (2.011) | 0,58 → 0,49 |
| cosv_duc_ly_full | 10 → 5 | 12.470 → 12.486 (12.640) | 0,35 → 0,35 |

- **WER COSV (có đáp án): 29,17% → 29,32%** (+0,15 điểm, trong mức nhiễu của một bản ghi). Thời gian ASR
  không đổi (≈ 200 giây cho 47 phút).
- Temperature fallback chuẩn của Whisper (`temperature` + `compression_ratio_threshold`) có trong mã
  DiCoW nhưng **crash** (`IndexError` trong `generate_with_fallback` của transformers 4.42.4 mà tác giả
  pin). Không vá runtime của tác giả.
- **Khuyến nghị:** thêm `no_repeat_ngram_size: 6` vào cấu hình `dicow` và truyền vào `generate` trong
  `dicow_runner.py` (một dòng), cộng luật gắn cờ ở bước (a) để chặn các trường hợp còn sót. Cần chạy lại
  trên bộ đánh giá cũ (FLEURS, ViMD, VietMed) trước khi chốt mặc định, vì n=6 có thể chặn một số lặp
  từ tự nhiên trong câu nói dài.

### 5.2 Danh sách người dự và thuật ngữ cho từng cuộc họp — **P1**

- Cho người dùng nhập **tên người dự** và vài **thuật ngữ** khi upload.
- Dùng cho: (1) prompt biên bản và chat, để LLM sửa "Chung" thành "Trung" khi tên đã có trong danh sách;
  (2) **[GT]** gợi ý tên cho `SPEAKER_xx` từ câu tự giới thiệu; (3) **[GT]** đưa vào prompt giải mã của
  Whisper/DiCoW (`prompt_ids`) để nhận đúng thuật ngữ. Cần thí nghiệm riêng, vì glossary chung từng làm
  Kimi kém đi.

### 5.3 Gộp lượt có xét tiếng đệm — **P1**

33–55% lượt dưới 1,5 giây ở mọi cuộc họp. Gộp các lượt của cùng một người khi chỉ bị tiếng đệm
ngắn của người khác chen vào, và hiển thị tiếng đệm thu gọn. Không đổi chữ nên WER không đổi.

### 5.4 Chat — **P1**

1. Họp ≤ 30 phút: gửi **toàn bộ transcript** (15 phút khoảng 31 nghìn ký tự) thay cho BM25 top-6.
   Đã sửa được câu hạn nộp.
2. Gửi kèm 2–3 cặp hỏi/đáp gần nhất để hiểu câu nối tiếp.
3. Thêm vào prompt: "khi có đề xuất rồi chốt khác, trả lời theo lời chốt sau cùng". Phải thử lại vì
   prompt v2 của biên bản đã cho thấy sửa prompt có thể phản tác dụng.

### 5.5 Không nên làm lúc này

| Đề xuất | Lý do |
|---|---|
| Ghép PhoWhisper cho đoạn không chồng tiếng | PhoWhisper kém DiCoW 7,3 điểm WER trên COSV thật; chỉ thắng khi DiCoW lặp, và lỗi đó đã sửa được ở 5.1 với chi phí rất thấp |
| Đổi model LLM lớn hơn | `gemini-3.8-flash-high` chậm và hay timeout; lỗi còn lại chủ yếu do ASR |
| Viết lại prompt biên bản | Prompt v2 làm tệ hơn ở người nhận việc và hạn |
| Tăng beam | Lợi ích gần 0 (vòng 26/10) và beam 5 làm lặp nặng hơn |

---

## 6. Hướng phát triển (bám bài báo DiCoW)

1. **Tín hiệu tin cậy từ STNO:** tính tỉ lệ im lặng / người nghe / người khác / chồng trong từng lượt
   từ mặt nạ mà DiCoW đã tạo. **[GT]** Tỉ lệ "người cần nghe" thấp mà vẫn có nhiều chữ là dấu hiệu đoạn lặp
   hoặc lời người khác lọt sang. Đây là tín hiệu gắn trực tiếp với cơ chế của bài báo.
2. **Token logprob từ DiCoW** (gọi `generate` với `output_scores`): bổ sung tín hiệu ASR đang thiếu.
3. **SE-DiCoW** (cùng nhóm tác giả, 2026): kiểm tra checkpoint có hỗ trợ tiếng Việt không. Đây là hướng
   cải thiện tự nhiên cho vùng nói chồng.
4. **Bộ đánh giá nhỏ có đáp án:** gán nhãn tay 2–3 đoạn 10 phút trong bộ này (chữ, người nói, việc
   cần làm) để biến các chỉ số "không cần đáp án" thành số đo thật.

---

## 7. Giới hạn của benchmark

- Chỉ COSV Đức–Ly có transcript người chép; các chỉ số còn lại là chỉ số không cần đáp án
  hoặc do một người đọc chấm.
- Tỉ lệ nói chồng và số người nói lấy từ RTTM **dự đoán**, chưa so với nhãn thật.
- Phụ đề YouTube tự động có thể đến từ một ASR khác; "gần phụ đề hơn" không chứng minh đúng hơn.
- Mẫu nhỏ (7 cuộc họp, khoảng 95 phút mới cộng 47 phút COSV); chưa có kiểm định thống kê.

## 8. Artifact và chạy lại

- `results/audit-2026-11-03/<meeting>/dicow/`: đầu ra pipeline mặc định; `phowhisper.json`: đối chứng.
- `results/audit-2026-11-03/audit_metrics.json`: toàn bộ chỉ số ở mục 3.
- `results/llm-model-trial-20261103/`: thử model, biên bản thật, chat (`real_qa_qlda_nhom2.txt`).
- `results/audit-2026-11-03/scripts/`: `run_dicow.sh` (pipeline mặc định, LLM tắt),
  `phowhisper_worker.py` (đối chứng, chạy bằng `.cache/dicow/venv/bin/python`), `analyze.py`
  (chỉ số), `fallback_experiment.py` + `dicow_runner_fallback.py` (thí nghiệm giải mã, không sửa runner
  production). Các script dùng đường dẫn tuyệt đối của máy hiện tại.
