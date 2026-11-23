# Audit toàn diện Meeting ASR — 02/11/2026

**Phạm vi:** toàn bộ source (`src/`, `web/`, `scripts/`, `configs/`), tài liệu (`document/`, `docs/`, `CONTEXT.md`, `DICOW_COMPARISON.md`), các artifact thực nghiệm trong `results/`, cùng nghiên cứu bên ngoài (paper, model card, leaderboard, sản phẩm mã nguồn mở).
**Nguyên tắc:** chỉ audit và đề xuất. Báo cáo này không sửa code hay cấu hình. Mọi số liệu "tự tính" bên dưới được đọc lại từ artifact đã lưu; không chạy lại mô hình hay gọi API.
**Trạng thái kiểm thử lúc audit:** `pytest` cho **176 passed, 3 skipped** (thay đổi DeepSeek/`enable_thinking` vẫn chưa commit).
**Cập nhật 03/11:** benchmark trên họp thật ([AUDIT_BENCHMARK_HOP_THAT_2026-11-03.md](AUDIT_BENCHMARK_HOP_THAT_2026-11-03.md)) **đảo ngược** hai nhận định của bản này:
(1) ghép PhoWhisper không còn được khuyến nghị (DiCoW 29,17% so với PhoWhisper 36,48% WER trên COSV thật);
(2) họp thật có 3–15% thời gian nói chồng, không phải gần 0. Ưu tiên ASR số một nay là chặn vòng lặp giải mã của DiCoW.
**Bản sửa 1 (02/11):** xếp lại ưu tiên theo **bài báo DiCoW (arXiv:2501.00114)** và **spec đồ án `docs/CSE457_Spec_KyThuat_v2_1.md`** (RQ1–RQ3). Đây là đồ án môn học, không triển khai thương mại, nên **giấy phép mô hình không còn là ràng buộc**. Xem mục 0b; roadmap ở mục 7 đã được thay mới.

**Ký hiệu mức bằng chứng**

| Ký hiệu | Ý nghĩa |
|---|---|
| **[CM]** | Đã chứng minh: có bằng chứng trực tiếp từ code, artifact hoặc số đo |
| **[GT]** | Giả thuyết: có lý do hợp lý nhưng cần thí nghiệm để xác nhận |
| **[NC]** | Ý tưởng nghiên cứu: chi phí hoặc rủi ro cao, chỉ làm khi đã có dữ liệu và baseline |

---

## 0. Tóm tắt điều hành

**Bảy phát hiện quan trọng nhất**

1. **[CM] Cờ "cần nghe lại" trên luồng DiCoW gần như chỉ dựa vào độ dài lượt nói và mức chồng tiếng.**
   - Luồng DiCoW chỉ trả `compression_ratio` (`src/meeting_asr/dicow.py:56`). `avg_logprob`, `no_speech_prob` và `cluster_margin` đều là `null`.
   - Vì vậy 3/6 tín hiệu, chiếm 55% tổng trọng số (asr 0,30 + speech 0,10 + spk 0,15), không tồn tại trong cấu hình mặc định.
   - Trên COSV 47 phút có 573 lượt bị gắn cờ. Lý do "đoạn quá ngắn" xuất hiện 408 lần, "chồng lấn 100%" 123 lần.
   - Đánh giá confidence duy nhất có (02/10) được làm trên luồng pyannote/PhoWhisper với dữ liệu mô phỏng, **không áp dụng được cho hệ hiện tại**.
2. **[CM] Transcript bị băm vụn bởi các tiếng đệm như "Ừ".**
   - `postprocess` chỉ gộp utterance liền kề cùng người nói (`postprocess.py:41-42`). Một tiếng "Ừ" của người B chen giữa sẽ cắt đôi lượt nói dài của người A.
   - COSV có 1.204 lượt trong 46,86 phút; trung vị 1,43 giây/lượt. 50,7% số lượt ngắn hơn 1,5 giây, 421 lượt có tối đa 2 âm tiết, 289 trường hợp dạng A-[B ngắn]-A.
   - Hậu quả: khó đọc, tăng cờ "đoạn quá ngắn", tốn context LLM và làm loãng nguồn trích dẫn.
3. **[CM] Ở chữ thường (không nói chồng), PhoWhisper nhận chữ tốt hơn DiCoW một cách nhất quán; DiCoW chỉ thắng khi có nói chồng.**
   - Test chẩn đoán (130 clip): FLEURS 12,56 vs 14,94%, ViMD 16,54 vs 20,82%, VietMed 23,05 vs 24,19%.
   - Pilot cấp cùng nhãn người nói: không chồng 6,79 vs 17,59%; chồng ~30% thì 27,16 vs 18,83%.
   - Ngoại lệ: VietMed dev 26,40 vs 23,49%.
   - Họp Việt thông thường rất ít nói chồng (ViYT trung bình 0,66% thời gian). **Ghép hai mô hình theo đoạn có/không chồng tiếng** là hướng có nhiều bằng chứng ủng hộ nhất, và có thể thử *offline* bằng các kết quả đã lưu.
4. **[CM] Biên bản đang gộp "người phụ trách" với "người nói".**
   - Schema việc cần làm dùng trường `speaker` (`summarize.py:19`); giao diện hiển thị trường này như người phụ trách (`MinutesPanel.tsx:184-186`).
   - Biên bản tự động tạo ngay trong pipeline (`pipeline.py:118`), khi tên người nói vẫn là `SPEAKER_xx`.
   - Phép thử DeepSeek 20/20 và 3/3 dùng fixture có sẵn tên thật ("An", "Bình"), nên **chưa phản ánh đầu vào thực tế**.
5. **[CM] Điểm nghẽn tốc độ là chia người nói, không phải nhận chữ hay nạp mô hình.**
   - COSV 47 phút: DiariZen 429,8 giây, DiCoW 163,8 giây (RTF tổng 0,216).
   - DiariZen chạy với batch size 1 và chỉ dùng **0,67 GB** VRAM (`dicow_runner.py:93-94`), nên còn nhiều dư địa để tăng tốc trên GPU 4 GB.
6. **[CM] Ngưỡng 12.000 ký tự đầu vào của biên bản và chat sát mức một cuộc họp 10 phút**, nên bộ dữ liệu 6–10 phút đã lên kế hoạch gần như không kiểm tra được luồng họp dài. Trên QMSum, `top_k=6` (giá trị code đang dùng) tìm trúng nguồn 73,0%; `top_k=12` đạt 84,4%.
7. **[CM] Thiếu chức năng quan trọng với người dùng thật:**
   - Không sửa hay xác nhận được từng mục biên bản (người phụ trách, hạn, trạng thái).
   - Không có ngày họp hay danh sách người dự, nên không chuẩn hóa được hạn kiểu "thứ Sáu".
   - Chat không dùng câu hỏi trước để hiểu câu nối tiếp.

**Năm việc nên làm trước, theo bài báo và spec (bản sửa 1)**

| # | Việc | Vì sao |
|---|---|---|
| 1 | **Khôi phục tín hiệu ASR cho M5 trên DiCoW:** lấy token logprob từ `generate` trong `dicow_runner.py`; thêm tín hiệu từ **mặt nạ STNO** mà DiCoW đã tính | RQ3 là đóng góp riêng *không được cắt*. Hiện `baseline_asr_only` và `full` **không đo được** trên hệ DiCoW |
| 2 | Chốt cách gộp lượt (có xét tiếng đệm) **trước** khi chấm RQ3 | Lượt nói là đơn vị gắn cờ; 50,7% lượt < 1,5 s làm RQ3 lệch về "đoạn ngắn" |
| 3 | Chạy **RQ1/RQ2/RQ3 trên DiCoW** cho đủ ma trận 9 điều kiện (dữ liệu `data/simulated/{pilot,dev}` đã có) | DiCoW mới chạy 3/9 điều kiện × 2 hội thoại |
| 4 | Cập nhật spec lên v2.2 | §9.2 nói "không cài FDDT, checkpoint chỉ cho tiếng Anh", nhưng hệ mặc định nay là DiCoW/FDDT với checkpoint đa ngôn ngữ |
| 5 | Commit thay đổi DeepSeek, đóng băng môi trường | Tái lập được cho người chấm |

---

## 0b. Bám bài báo DiCoW và spec đồ án (bản sửa 1)

Spec quy định ba câu hỏi nghiên cứu là xương sống của báo cáo. **RQ3 (gắn cờ) là đóng góp riêng, không được cắt** (spec §2). Đối chiếu với hệ mặc định hiện tại, DiariZen + DiCoW:

| Hạng mục spec / bài báo | Hiện trạng trên DiCoW | Khoảng trống | Việc cần làm |
|---|---|---|---|
| **RQ1:** suy giảm theo mức chồng × nhiễu (§8.5) | Pilot DiCoW mới có **3/9 điều kiện × 2 hội thoại** (`CONTEXT.md`); dữ liệu 9 điều kiện đã có (`data/simulated/pilot`: 9 × 8 file; `dev`: khoảng 30 phiên) | Thiếu 6 điều kiện và tập dev | Chạy đủ ma trận; báo DER (2 chế độ) + 3 thành phần, WER, cpWER, **tcpWER** (MeetEval đã có) |
| **RQ2:** khoảng cách oracle/cascaded (§8.6) | `run_pipeline(..., oracle_rttm=)` đã hỗ trợ DiCoW; mới chạy 4 mẫu | Thiếu ma trận đầy đủ | Chạy oracle vs dự đoán trên 9 điều kiện. Với DiCoW, RTTM oracle đổi luôn **mặt nạ STNO**, nên đo đúng hiện tượng "lỗi diarization lan qua conditioning" mà bài báo phân tích |
| **RQ3:** gắn cờ ASR + diarization vs chỉ ASR (§8.7) | **Bị chặn:** `c_asr`, `c_speech`, `c_spk` đều rỗng (mục 2.6). `baseline_asr_only` trả 0,5 cho mọi lượt, tức là thứ tự `turn_id` | **Không trả lời được RQ3 trên hệ hiện tại** | (1) Lấy token logprob trong `dicow_runner.py`; (2) thay `c_spk` bằng tín hiệu STNO; (3) chốt cách gộp lượt trước khi chấm |
| **§9.3 Input Masking** (kỹ thuật không cần huấn luyện của bài báo) | Chưa cài (`asr.py:284-285` từ chối) | Chưa có bảng biến thể | Cài trên nhánh cascaded PhoWhisper, so 3 cách: cascaded thường, cascaded + Input Masking, DiCoW (STNO/FDDT) |
| **§9.2 "Không cài FDDT"** | **Đã lỗi thời:** hệ mặc định đang chạy FDDT qua checkpoint tác giả `DiCoW_v3_MLC` (đa ngôn ngữ) | Spec và báo cáo không khớp nhau | Cập nhật spec v2.2: dùng FDDT *pretrained, chỉ inference*; vẫn không fine-tune (§1.2) |
| Thước đo của bài báo (cpWER, tcpWER, ORC) | MeetEval 0.4.3 đã tích hợp | — | Dùng trong RQ1/RQ2 |

**Ý tưởng bám bài báo cho M5 [GT]:**
- DiCoW đã tính sẵn mặt nạ **STNO** (im lặng / chỉ người cần nghe / người khác / chồng) cho từng người nói (`samples["stno_mask"]` trong `dicow_runner.py`).
- Với mỗi lượt, có thể tính phân bố S/T/N/O trong khoảng thời gian của lượt đó. Nếu tỉ lệ **T thấp** mà DiCoW vẫn sinh chữ, nghĩa là mô hình "nghe" lời ở chỗ diarization nói người này không nói chính, nên dễ là lời của người khác bị lọt sang hoặc chữ bịa.
- Đây là tín hiệu diarization **gắn trực tiếp với cơ chế của bài báo**, thay được `cluster_margin` (`c_spk`) vốn không có trên DiariZen. Nó cũng giúp ablation `no_diar` vs `full` trong RQ3 có ý nghĩa.
- Có thể lấy được mà **không sửa mã tác giả**: chỉ đọc mặt nạ trong runner.

**Hệ quả với các đề xuất trước:**
- *Ghép PhoWhisper + DiCoW* chuyển từ "đổi mặc định sản phẩm" thành **phân tích so sánh cascaded vs TS-ASR theo mức chồng tiếng**, đúng phân loại 3 hướng tiếp cận mà spec §9.1 lấy từ bài báo. Hệ mặc định vẫn là DiCoW. Bản ghép chỉ nêu ở "Hướng phát triển" nếu thắng.
- *Giấy phép:* Zipformer-30M, ChunkFormer dùng được làm đối chứng nghiên cứu, nhưng **chưa cần**: PhoWhisper đã đủ làm đại diện nhánh cascaded.
- *Chức năng sản phẩm* (sửa biên bản, chat nối tiếp, tăng tốc) xuống **P2**: spec đã cho RTF ≤ 2,0 (hiện 0,22), và chat không nằm trong RQ nào.
- *Phạm vi spec* (offline, một kênh, 2–6 người, 3–30 phút, không fine-tune, không định danh thật, không đăng nhập) khớp với danh sách "chưa nên làm" ở mục 5.4.

---

## 1. Kiến trúc và luồng dữ liệu end-to-end

```
Upload (FastAPI, ≤200 MB, WAV/MP3/M4A)
  → SQLite job queue, 1 worker thread (jobs.py:409)
  → M1 preprocess: ffmpeg → mono 16 kHz → LUFS −23 (preprocess.py)
  → M2+M3 [subprocess author runtime, dicow_runner.py]
        DiariZen (WavLM-large, batch 1) → RTTM
        DiCoW_v3_MLC: giải mã TOÀN BỘ audio cho TỪNG người nói (tuần tự, beam 1)
        → text có timestamp theo người
  → M4 postprocess: gộp utterance liền kề cùng người (gap ≤ 0,8 s), chuẩn hóa ngày
  → M5 confidence: trọng số 6 tín hiệu, ngân sách 20% thời lượng
  → M6 (nếu bật LLM): biên bản trên transcript CHƯA soát, nhãn SPEAKER_xx
  → minutes.json (ổ đĩa) + edits/speakers/answers (SQLite)
Web (Next.js): nghe/sửa lượt, đổi/gộp người nói → revision++ → biên bản "stale"
  → tạo lại biên bản (job kind=summary) / hỏi đáp (BM25 → LLM, kiểm ID nguồn) / xuất md/srt/pdf
```

| Đặc điểm | Đánh giá |
|---|---|
| Cache theo khóa ở từng stage, artifact có thể chạy lại, provenance và hash đầy đủ | **Điểm mạnh.** Tái lập tốt hơn đa số đồ án |
| Bản gốc bất biến, bản sửa có revision, phát hiện xung đột (409) | **Điểm mạnh.** Đúng với bài toán soát sửa |
| Mã nguồn tác giả DiCoW được pin và kiểm tra không bị sửa | **Điểm mạnh.** Đổi lại khó lấy thêm tín hiệu (logprob) |
| Mỗi job khởi động subprocess và nạp lại mô hình | Không phải điểm nghẽn chính: chi phí tăng tuyến tính khoảng 9 giây/phút audio cho DiariZen, cả với file 3 phút lẫn 47 phút |
| Một worker xử lý tuần tự | Đủ cho demo một người dùng; chưa cần mở rộng |
| DiCoW giải mã toàn bộ audio N lần với N người nói | **[GT]** Chi phí nhận chữ tăng theo số người. Cần đo với 4–6 người trước khi hứa hiệu năng |

**Thời gian và VRAM đã đo [CM]** (đọc từ `dicow-provenance.json`)

| Bản ghi | Audio | DiariZen | DiCoW | VRAM đỉnh diar / ASR |
|---|---:|---:|---:|---:|
| COSV Đức–Ly | 46,86 phút | 429,8 s | 163,8 s | 0,67 / 2,20 GB |
| AMI ES2004a room | 2,99 phút | 27,4 s | 12,0 s | 0,67 / 2,13 GB |

Ngoại suy: một cuộc họp 30 phút mất khoảng 6–7 phút xử lý trên RTX 3050. Tốc độ **chấp nhận được** cho xử lý offline, nên không phải ưu tiên số một.

---

## 2. Audit từng thành phần

### 2.1 Tiền xử lý audio (`preprocess.py`)

| Mục | Hiện trạng | Đánh giá |
|---|---|---|
| Giải mã | ffmpeg/soxr, downmix trung bình, 16 kHz | Hợp lý |
| Chuẩn hóa | LUFS −23, giới hạn đỉnh | Hợp lý; chưa đo ảnh hưởng tới DiariZen/DiCoW |
| Lọc nhiễu | `denoise=True` → `NotImplementedError` (`preprocess.py:125-126`) | **Không nên làm vội.** Nâng cao tiếng nói một kênh thường gây méo, có thể làm ASR kém đi (bài học từ CHiME-7/8 [R10]). Chỉ thử khi bộ dev có micro phòng cho thấy lợi ích |
| File dài | `max_duration_sec=1800` chỉ cảnh báo | Chấp nhận được; COSV 47 phút đã chạy thành công |
| Kiểm tra đầu vào | Tối thiểu 5 giây, không câm, tối đa 200 MB | Đủ |

### 2.2 Chia người nói (DiariZen `s80-md`)

- **[CM]** ViYT-Diar 100 file: DER 14,07% (strict) và 7,83% (relaxed); đúng số người ở 85/100 file. Nhưng 97/100 file chỉ có 2 người và rất ít nói chồng, nên **chưa đại diện cho họp 3–6 người**.
- **[CM]** Trên AMI, micro phòng cho DER *thấp hơn* headset (27,04 vs 36,44%) nhưng WER *cao hơn* (39,69 vs 24,54%). Hai tầng cần được chẩn đoán riêng.
- **[CM]** COSV Đức–Ly dự đoán ra **3** người nói, **đúng** với nguồn (cô Hiếu, Ly, Đức). *Đính chính 03/11: nghi ngờ tách thừa người ở bản trước là sai.*
- **Bên ngoài:** benchmark độc lập [R4] xếp DiariZen là lựa chọn mã nguồn mở mạnh nhất (13,3% DER trung bình), chỉ sau dịch vụ thương mại pyannoteAI (11,2%). Sortformer cạnh tranh khi có tối đa 4 người. pyannote community-1 chỉ cải thiện nhẹ so với bản 3.1 [R5].
- **Kết luận:** **giữ DiariZen**; chưa có lý do đổi. Cơ hội rẻ nhất là **tăng `diarization_batch_size`** (hiện là 1, chỉ dùng 0,67 GB) để giảm thời gian chạy.

### 2.3 Nhận chữ (DiCoW_v3_MLC, beam 1)

| Bằng chứng | Kết luận |
|---|---|
| PhoWhisper tốt hơn trên cả 3 tập test ngắn và ở pilot không chồng [CM] | DiCoW không phải mô hình nhận chữ tiếng Việt tốt nhất cho phần lời không chồng |
| DiCoW tốt hơn khi chồng ~30% và tốt hơn hẳn về cpWER của hệ hoàn chỉnh [CM] | Lợi thế thật sự của DiCoW là xử lý nói chồng và gán lời đúng người |
| Beam 3 chỉ giảm 1 lỗi trên 1.164 đơn vị; beam 5 lặp chữ (925 lỗi chèn trên AMI) [CM] | Đừng tốn thêm công vào decoding |
| `DiCoW_v3_MLC` là checkpoint đa ngôn ngữ, không chuyên tiếng Việt; tcpWER tiếng Việt trên MLC dev là 24,7% (tài liệu của tác giả) | Có cơ sở cho giả thuyết rằng một mô hình chuyên tiếng Việt nhận chữ tốt hơn ở đoạn không chồng |
| Nếu một người nói không có timestamp hợp lệ, **cả job thất bại** (`dicow.py:61`) [CM] | Rủi ro tiềm ẩn; chưa xảy ra trong 143 lượt chạy |

### 2.4 Hậu xử lý lượt nói (`postprocess.py`)

- **[CM]** Lỗi băm vụn ở mục 0.2. Ví dụ thực tế trên COSV, đoạn 268–296 giây:

  ```
  SPEAKER_02 Nhà em thì ở gần chợ thế là em thấy mọi thứ ...
  SPEAKER_01 Ừ
  SPEAKER_02 Nhà em thì ở gần chợ thế là em thích ừ kiểu ...
  SPEAKER_01 Ừ
  SPEAKER_01 Ừ
  SPEAKER_02 Rồi em xong rồi cũng có một cái chỗ ...
  ```
- **Giải pháp tối thiểu:** khi một utterance ngắn (ví dụ ≤ 1 giây hoặc ≤ 2 âm tiết) của B nằm *bên trong* khoảng nói của A, giữ nó thành lượt tiếng đệm riêng nhưng **không cắt** chuỗi lượt của A; hoặc đánh dấu `backchannel=true` để giao diện thu gọn.
  - Không đổi chữ, nên WER và cpWER không đổi.
  - Đo bằng: số lượt/phút, % lượt < 1,5 giây, % lượt bị gắn cờ, số token gửi LLM.
- `normalize_dates` chỉ xử lý dạng "<số> tháng <số>"; chưa xử lý "thứ Sáu tuần sau" hay "cuối tháng". Cần ngày họp để quy đổi (mục 2.8).

### 2.5 Sửa chữ bằng LLM (Kimi, `correction.py`)

- **[CM]** Trên 30 clip dev: WER 18,44 → 16,58%. 8 clip tốt lên, 1 clip tệ đi, 3 clip không có phản hồi hợp lệ. Thêm glossary lại *kém hơn* (16,98%).
- **[CM]** Chức năng này chỉ có ở CLI và không tích hợp vào web. Nó dùng adapter HTTP riêng (`KimiProvider`, `correction.py:53`), trùng chức năng với `HTTPProvider` (`summarize.py:135`): hai nơi gọi LLM, hai cách xử lý lỗi.
- **Bên ngoài:** HyPoradise [R7] cho thấy sửa lỗi bằng LLM hiệu quả hơn khi được xem **N-best** thay vì chỉ một bản chữ. Hiện LLM chỉ thấy text, không nghe được audio, nên lợi ích có trần thấp.
- **Đánh giá:** để ở mức **P2**. Chỉ đáng làm giao diện chấp nhận/từ chối nếu sau khi ghép hai mô hình ASR (mục 2.3) mà lợi ích vẫn còn trên bộ dev họp thật.

### 2.6 Ước lượng độ tin cậy (`confidence.py`)

| Tín hiệu | Trọng số | Có trên luồng DiCoW? |
|---|---:|---|
| asr (avg_logprob) | 0,30 | **Không** |
| speech (no_speech_prob) | 0,10 | **Không** |
| rep (compression ratio) | 0,10 | Có |
| ovl (tỉ lệ chồng tiếng) | 0,25 | Có |
| spk (cluster margin) | 0,15 | **Không** (`margin_ref=null`) |
| dur (`clip(duration/1.5)`, `confidence.py:44`) | 0,10 | Có |

Trọng số thực tế sau chuẩn hóa: **ovl 56%, dur 22%, rep 22%**. Với họp ít nói chồng, gần như mọi cờ đến từ "lượt ngắn", và lượt ngắn lại chủ yếu là tiếng đệm "Ừ" (mục 2.4). **Hai lỗi này cộng hưởng: ngân sách nghe lại bị dồn vào những chỗ ít giá trị nhất.**

Đánh giá cũ (`results/improvement-2026-10-02/confidence_summary.json`, pyannote, dữ liệu mô phỏng):

| Biến thể | F1 | Remaining WER |
|---|---:|---:|
| random | 0,392 | 0,762 |
| asr_only | 0,496 | 0,748 |
| no_diar | 0,584 | 0,728 |
| full | 0,570 | 0,731 |

Bảng này cho thấy tín hiệu diarization *không giúp thêm* ngay cả ở hệ cũ. Nó cũng không áp dụng được cho DiCoW.

**Hướng thay thế, xếp theo chi phí:**
1. **[GT] Bất đồng giữa hai mô hình:** WER giữa bản chữ DiCoW và PhoWhisper trên cùng đoạn. Tín hiệu này có sẵn nếu làm ghép mô hình (mục 2.3), dễ giải thích, và là cách làm kinh điển trong ước lượng độ tin cậy.
2. **[GT]** Lấy token logprob từ `model.generate(..., output_scores=True)` trong `dicow_runner.py`, không sửa mã tác giả. Tốn công hơn vì phải tự gọi `generate` thay cho `pipeline._forward`.
3. **Loại tiếng đệm khỏi ứng viên gắn cờ,** hoặc cho chúng trọng số thời lượng rất nhỏ.
4. **Tín hiệu theo thực thể:** lượt có số, tên, ngày, phủ định hoặc cam kết ("sẽ", "chốt") thì ưu tiên nghe lại. Đây đúng là các lỗi làm biên bản sai.

Cách đo: risk–coverage và recall lỗi thực thể ở ngân sách 20%, **so với chọn ngẫu nhiên**, trên bộ dev họp thật. Phải công bố cả trường hợp thua ngẫu nhiên.

### 2.7 Soát sửa transcript

- **[CM] Điểm mạnh:** sửa chữ, đổi tên và gộp người nói; giữ bản gốc; revision có kiểm tra xung đột; biên bản cũ được đánh dấu "stale" sau khi sửa.
- **Thiếu:**
  - Tách hoặc nối lượt, chỉnh thời gian.
  - Đổi người nói cho *một phần* lượt (hữu ích khi DiariZen gộp sai).
  - Phím tắt phát/dừng ±5 giây, nhảy giữa các lượt bị gắn cờ.
  - **[GT]** Chưa đo công sửa (phút/phút audio). Đây là thước đo giá trị thật của sản phẩm.

### 2.8 Biên bản (`summarize.py`)

| Vấn đề | Bằng chứng | Mức |
|---|---|---|
| Trường `speaker` dùng cho người phụ trách. Người nói một việc không nhất thiết là người nhận việc ("An làm nhé" do Bình nói) | `summarize.py:19`, `MinutesPanel.tsx:184-186` | **[CM]** thiết kế; **[GT]** về mức sai trên họp thật |
| Biên bản đầu tiên tạo khi tên còn là `SPEAKER_xx` và transcript chưa soát | `pipeline.py:118` | **[CM]** |
| Không có ngày họp hay người dự, nên hạn kiểu "thứ Sáu tuần sau" không quy được về ngày cụ thể | Prompt `summarize.py:15-23` | **[CM]** |
| Schema quyết định không có trạng thái (đề xuất / đã chốt / đã đính chính) | Prompt; fixture cho thấy LLM tự nêu "chưa chốt" trong text | **[CM]** thiếu cấu trúc |
| Họp dài: chia theo 12.000 ký tự, chỉ loại mục trùng nguyên văn (`summarize.py:306`, `:339-357`) | Code | **[CM]** |
| Đánh giá mới dừng ở JSON hợp lệ và ID nguồn đúng; chưa chấm đúng/đủ trên họp thật | `DEEPSEEK_TRIAL_2026-10-29.md` | **[CM]** chưa có |

**Bên ngoài:**
- [R8] Kanda et al. cho thấy lỗi ASR, đặc biệt là ảo giác, làm giảm tính đúng sự thật của biên bản do LLM tạo, nên cần đo tác động tới biên bản chứ không chỉ WER.
- [R9] (Interspeech 2025) cho thấy LLM chấm biên bản họp kém tin cậy, nên cần **đáp án do người gán nhãn** và so khớp theo trường, không dùng LLM làm giám khảo chính.
- [R11] M³FinMeeting: với văn bản dài, đưa toàn bộ ngữ cảnh tốt hơn RAG top-k.

### 2.9 Chat / Hỏi đáp (`ask.py`)

| Mục | Hiện trạng | Đánh giá |
|---|---|---|
| Tìm nguồn | BM25 theo âm tiết bỏ dấu, ALIASES nhỏ, lấy lượt ±1, `top_k=6`, tối đa 12.000 ký tự | **[CM]** QMSum (tiếng Anh): 73,0% → 84,4% khi `top_k=12` |
| Kiểm chứng | JSON nghiêm ngặt, ID nguồn phải nằm trong context, thử lại 1 lần | Tốt |
| Câu nối tiếp | `AskRequest` chỉ có `question` và `expected_revision` (`api.py:41-43`) | **[CM]** không hiểu "việc đó", "bạn ấy" |
| Phạm vi | Một cuộc họp | Đúng phạm vi hiện tại |
| Đánh giá | 20/20 đúng trạng thái trả lời/từ chối trên fixture hư cấu | **[CM]** chưa có trên họp thật |

**Nhận định độc lập:** với một cuộc họp ≤ 30 phút, toàn bộ transcript rơi vào khoảng 20–35 nghìn ký tự (ước từ COSV: 11.574 âm tiết / 46,86 phút). Lượng này vừa context của các LLM API hiện nay. Vì vậy **mốc so sánh cần thử trước tiên là "đưa toàn bộ transcript"**, rồi mới đến tìm theo nghĩa hay reranker. Li et al. [R12] thấy long-context nhìn chung thắng RAG, nhưng RAG có lợi ở truy vấn dạng hội thoại, nên **phải đo, không mặc định**.

### 2.10 API, job và frontend

- **[CM]** Upload stream giới hạn 200 MB, kiểm tra đuôi file; SQLite có kiểm tra revision; khi khởi động lại, job đang chạy được xếp lại vào hàng đợi. Frontend xử lý được trường hợp tạo lại biên bản thất bại mà transcript vẫn còn ("Chưa tạo được biên bản").
- **[CM]** Chưa có đăng nhập, phân quyền, hủy job hay sao lưu. **Chưa cần** cho đồ án một người dùng chạy local.
- **[CM]** Biên bản chỉ xem được: không sửa, không xác nhận, không đánh dấu hoàn thành việc cần làm, không xuất riêng danh sách việc.

### 2.11 Sức khỏe mã nguồn và độ phức tạp

| Khu vực | Dòng code |
|---|---:|
| `src/meeting_asr` (lõi) | 5.023 |
| `src/meeting_asr/evaluation` | 1.662 |
| `src/meeting_asr/data_gen` (mô phỏng) | 1.377 |
| `scripts/` (29 script thí nghiệm) | 6.584 |
| `tests/` | 3.403 |
| `web/components` | 2.182 |

- Code thí nghiệm (`scripts/` + `data_gen`) **lớn hơn code sản phẩm**. Chấp nhận được với đồ án nghiên cứu. Nên gom các script `compare_*` và `report_*` lặp nhau khi kết thúc giai đoạn, không làm ngay.
- **Phức tạp không cần thiết:**
  - Hai adapter LLM.
  - Ba backend chia người nói (pyannote, ecapa, diarizen) và hai engine ASR. Chúng giữ vai trò đối chứng nên đáng giữ, nhưng ECAPA không còn được dùng trong thí nghiệm mới.
  - Sáu cấu hình YAML.
- **Rủi ro tái lập:** thay đổi `enable_thinking`, `default.yaml` và tài liệu chưa commit. `.cache/dicow` nặng 7,3 GB và phải bàn giao riêng.

---

## 3. Đối chiếu báo cáo onboarding 01/11 với bằng chứng

| Khẳng định trong báo cáo | Kết quả | Ghi chú |
|---|---|---|
| 143 / 100 / 130 lượt, không có lượt thất bại | Đúng | `GENERAL_MEETING_EVALUATION` |
| WER 14,94 / 20,82 / 24,19 / 29,17%; DER 14,07 / 7,83% | Đúng | |
| Beam: 41 mẫu, giảm 1 lỗi, beam 5 lặp chữ | Đúng | |
| Kimi 18,44 → 16,58% | Đúng | Thiếu chi tiết 1 clip tệ đi, 3 clip không có phản hồi |
| DeepSeek 20/20, 3/3 | Đúng | Chỉ đúng khi tắt thinking; fixture có sẵn tên thật |
| "PhoWhisper có điểm tốt trên **một số** nhóm đoạn ngắn" | **Nói nhẹ hơn thực tế** | Tốt hơn trên cả 3 tập test; chỉ kém ở VietMed dev |
| "Thử nhỏ trên hai hội thoại gốc" | **Dễ hiểu nhầm** | Hai hội thoại ghép từ lời đọc VIVOS (dữ liệu mô phỏng) |
| Chat: BM25, lượt ±1, nguồn chưa soát có cảnh báo, chưa dùng lịch sử | Đúng | |
| Biên bản: chia đoạn, chỉ loại mục trùng hoàn toàn | Đúng | |
| Cờ nghe lại "điểm chưa được kiểm chứng đủ" | **Thiếu nghiêm trọng** | 55% trọng số không có tín hiệu trên DiCoW (mục 2.6) |
| "Giảm thời gian nạp mô hình" là hướng tăng tốc | **Chưa đúng trọng tâm** | Điểm nghẽn là DiariZen batch 1 |
| "Đo file 5/15/30 phút" chưa làm | **Đã đo một phần** | 94,78 phút audio / 39 phút; COSV 47 phút / 607 giây |
| Ví dụ "sửa hạn từ thứ Sáu sang thứ Năm" | Ngược chiều fixture | Fixture là thứ Năm → thứ Sáu; không ảnh hưởng nội dung |
| Không nhắc AMI micro phòng (WER 39,69%) và QMSum `top_k` | **Bỏ sót** | Hai kết quả liên quan trực tiếp đến định hướng |

---

## 4. Nghiên cứu và benchmark bên ngoài

### 4.1 Nhận chữ tiếng Việt

Vietnamese Open ASR Leaderboard [R1] (7 mô hình; trang không ghi ngày cập nhật và định nghĩa O-WER/N-WER; trung bình trên 7 tập lời tự nhiên):

| Mô hình | Kích thước | O-WER TB | N-WER TB | Giấy phép / ghi chú |
|---|---|---:|---:|---|
| vinai/PhoWhisper-medium | ~769M | **16,73** | 7,61 | Repo đã có sẵn |
| hynt/Zipformer-30M-RNNT-6000h | 30M | 17,51 | **6,77** | CC-BY-NC-ND-4.0 (phi thương mại, cấm sản phẩm phái sinh); rất nhẹ, chạy được bằng sherpa-onnx [R2] |
| vinai/PhoWhisper-small | ~244M | 17,73 | 8,77 | |
| Qwen/Qwen3-ASR-1.7B | 1,7B | 18,76 | 9,84 | Ra mắt đầu 2026 [R3] |
| nvidia/parakeet-ctc-0.6b-Vietnamese | 0,6B | 20,78 | 12,81 | NVIDIA Community License |
| Qwen/Qwen3-ASR-0.6B | 0,6B | 20,92 | 12,44 | |
| wav2vec2-base-vietnamese-250h | ~95M | 24,26 | 14,89 | |

- ChunkFormer-large-vie tự báo cáo WER trung bình 8,31%, so với PhoWhisper-large 8,85% và whisper-large-v3 14,89% [R6]. Giấy phép CC BY-NC 4.0; số liệu chưa được kiểm chứng độc lập.
- DiCoW không có trong leaderboard; đây là mô hình nhận chữ theo người nói, khác loại.

**Nhận định:**
1. Không có mô hình mã nguồn mở nào vượt PhoWhisper-medium một cách rõ ràng trên lời tự nhiên tiếng Việt. Chọn PhoWhisper-medium làm nhánh "không chồng tiếng" là **lựa chọn rẻ nhất có bằng chứng**, vì code đã có sẵn.
2. Zipformer-30M đáng chú ý về **tốc độ và tài nguyên**. Với đồ án môn học, giấy phép NC-ND không phải trở ngại, nhưng đây chỉ là đối chứng phụ (P2-5).
3. Qwen3-ASR và parakeet-vi **không có lý do** để thay thế.

### 4.2 Chia người nói

| Phương án | Bằng chứng | Phù hợp RTX 3050? | Khuyến nghị |
|---|---|---|---|
| **DiariZen** (hiện tại) | Mã nguồn mở mạnh nhất, 13,3% DER trung bình [R4]; ViYT 14,07% [CM] | Có (0,67 GB) | **Giữ**; tăng batch size |
| pyannote community-1 | Cải thiện nhẹ so với 3.1, ví dụ DIHARD3 21,4 → 20,2 [R5] | Có | Chỉ A/B nếu DER trên họp Việt kém; repo đã có backend pyannote |
| NVIDIA Sortformer v2 | Rất tốt trên AliMeeting (7,0%), giới hạn 4 người [R4] | Có thể | **[NC]** Cân nhắc nếu cần realtime; hiện chưa cần |
| pyannoteAI precision-2 | 11,2% [R4] | Dịch vụ trả phí | Không dùng (ưu tiên mã nguồn mở) |

### 4.3 Nói chồng và nhận chữ theo người nói

| Phương án | Bằng chứng | Chi phí | Khuyến nghị |
|---|---|---|---|
| DiCoW_v3_MLC (hiện tại) | Thắng khi chồng ~30% [CM] | Đang chạy | Giữ cho các đoạn chồng tiếng |
| **Ghép: PhoWhisper cho đoạn không chồng + DiCoW cho đoạn chồng** | Suy ra từ [CM] mục 2.3 | Thấp; có thể mô phỏng offline | **P1, thí nghiệm E1** |
| SE-DiCoW (ICASSP 2026) | tcpWER giảm 52,4% tương đối so với DiCoW gốc trên EMMA [R13] | Trung bình. Runner hiện **từ chối** checkpoint có enrollment (`dicow_runner.py`); chưa rõ có hỗ trợ tiếng Việt | **[NC] P2:** kiểm tra checkpoint trước |
| Tách nguồn + ASR (kiểu GSS của CHiME) | Cần nhiều micro [R10] | Cao | Không phù hợp (một micro) |

### 4.4 Sửa lỗi bằng LLM

| Phương án | Bằng chứng | Khuyến nghị |
|---|---|---|
| Kimi sửa trên text (hiện tại) | −1,86 điểm WER trên 30 clip; có sửa sai [CM] | P2, sau khi ghép ASR |
| Sửa lỗi sinh trên N-best (GER) [R7] | Hiệu quả hơn chỉ dùng 1 bản chữ | **[NC]** Cần N-best từ beam > 1, mà beam 5 từng lặp chữ |
| Thuật ngữ, tên người dự đưa vào prompt của LLM | Glossary y tế làm kém đi [CM] | Chỉ thử với **tên người dự thật** của từng cuộc họp, không dùng glossary chung |

### 4.5 Biên bản và hỏi đáp

| Phương án | Bằng chứng | Khuyến nghị |
|---|---|---|
| Đưa toàn bộ transcript (long-context) | [R11], [R12]: thường thắng RAG trên văn bản liền mạch | **P0/P1, thí nghiệm E3**; chỉ cần đổi cấu hình `max_input_chars` |
| BM25 `top_k=6` (hiện tại) | 73% trên QMSum | Giữ làm mốc so sánh |
| BM25 `top_k=12` | 84,4% trên QMSum [CM] | Mốc thứ hai, rẻ |
| Embedding + reranker | Chưa có bằng chứng trên tiếng Việt | **Chưa làm** đến khi E3 cho thấy hai mốc trên chưa đủ |
| Đáp án do người gán nhãn + so khớp trường | [R9]: LLM làm giám khảo kém tin cậy | **Bắt buộc** cho đánh giá |

### 4.6 Sản phẩm meeting AI mã nguồn mở

| Sản phẩm | Điểm đáng học | Khác biệt của dự án này |
|---|---|---|
| Meetily [R14] | Chạy local, thu âm trực tiếp, mẫu biên bản, xuất PDF/DOCX ở bản trả phí; ASR là Parakeet/Whisper, LLM qua Ollama | Dự án này mạnh hơn ở **dẫn nguồn đến từng lượt nói, soát sửa có revision, đánh giá có kiểm soát** và tiếng Việt |

**Bài học:** các sản phẩm phổ biến tập trung vào "bản ghi, biên bản, việc cần làm có thể chỉnh và xuất". Lợi thế cạnh tranh của dự án nên là **độ tin cậy có kiểm chứng** (nguồn, cờ nghe lại có hiệu quả, người phụ trách và hạn đúng), không phải số lượng tính năng.

---

## 5. Cơ hội cải thiện

### 5.1 Độ chính xác (theo thứ tự tác động lên kết quả cuối)

1. **Người phụ trách và hạn đúng:**
   - Tách trường `owner` (lấy từ nội dung) khỏi `said_by` (người nói); cả hai đều có ID nguồn.
   - Đặt tên người nói *trước* khi tạo biên bản. **[GT]** Có thể gợi ý tên từ câu tự giới thiệu ("Tôi là An").
   - Đưa ngày họp và người dự vào prompt; trả thêm `deadline_normalized` (ngày ISO hoặc null) bên cạnh nguyên văn.
2. **Lượt nói sạch:** gộp lượt có xét tiếng đệm (mục 2.4).
3. **Nhận chữ:** ghép hai mô hình theo đoạn có/không chồng tiếng (E1).
4. **Cờ nghe lại có ý nghĩa:** dùng tín hiệu bất đồng giữa hai mô hình và tín hiệu theo thực thể (E4).
5. **Trạng thái quyết định:** thêm `status ∈ {đề xuất, đã chốt, đã đính chính}` và `supersedes` (ID mục bị thay thế) để xử lý chuyện đổi hạn.

### 5.2 Tốc độ và tài nguyên

- **[GT]** Tăng `diarization_batch_size` (dư khoảng 3 GB VRAM). Kỳ vọng giảm đáng kể thời gian M2 (72% tổng thời gian). Đo E2.
- **[GT]** PhoWhisper bản CTranslate2/faster-whisper (đã có checkpoint chuyển đổi sẵn [R15]): Whisper-large int8 cần khoảng 2,9 GB VRAM theo số đo của faster-whisper. Chỉ làm nếu nhánh PhoWhisper được giữ lại sau E1.
- Không cần mở rộng nhiều worker hay queue phân tán ở giai đoạn này.

### 5.3 Tính năng nên thêm

| Tính năng | Giá trị | Chi phí | Ưu tiên |
|---|---|---|---|
| Sửa / xác nhận từng mục biên bản (người phụ trách, hạn, trạng thái); xuất danh sách việc ra CSV | Cao: người dùng *cần* chốt biên bản | Thấp–trung bình | P1 |
| Thông tin cuộc họp: ngày, người dự, chủ đề | Cao: đầu vào cho hạn và tên | Thấp | P0 |
| Chat hiểu câu nối tiếp (gửi 2–3 lượt hỏi/đáp gần nhất) | Trung bình | Thấp | P1 |
| Thu gọn tiếng đệm trên giao diện | Trung bình | Thấp | P0 (đi cùng mục 2.4) |
| Nhảy giữa các lượt bị gắn cờ, phím tắt nghe lại | Trung bình | Thấp | P1 |
| Tách/nối lượt, gán lại người nói cho một phần lượt | Trung bình | Trung bình | P2 |

### 5.4 Tính năng CHƯA nên làm

| Tính năng | Lý do |
|---|---|
| Nhận dạng trực tiếp khi đang họp | Kiến trúc DiCoW chạy offline trên toàn bộ audio; nhiều rủi ro, không phục vụ câu hỏi chất lượng |
| Đăng nhập, phân quyền, nhiều người dùng | Đồ án chạy local; làm sau khi có người dùng thật |
| Hỏi qua nhiều cuộc họp, vector DB | Chưa giải xong hỏi đáp một cuộc họp |
| Embedding + reranker | Chưa so với mốc long-context |
| Fine-tune DiCoW hoặc PhoWhisper | Chưa có dữ liệu train riêng; GPU 4 GB chưa chứng minh đủ để train |
| Lọc nhiễu | Có thể làm ASR kém đi; chưa có dữ liệu micro phòng để chứng minh |
| Tăng beam | Đã thử, lợi ích ≈ 0 và có rủi ro lặp chữ |
| LLM chạy local trên 4 GB | Chất lượng tiếng Việt với ngữ cảnh dài khó đạt; API DeepSeek rẻ và đã chạy được |

### 5.5 Tận dụng những gì đã có

| Tài sản | Dùng cho |
|---|---|
| Kết quả PhoWhisper chạy trên RTTM DiariZen dự đoán (130 clip, `phowhisper-control/`) và đầu ra DiCoW tương ứng | E1 (mô phỏng ghép offline), E4 (tín hiệu bất đồng), **không cần chạy lại mô hình** |
| MeetEval cpWER/tcpWER (`score_paper_metrics.py`) | Chấm ghép ASR trên họp nhiều người |
| `evaluation/confidence.py` (risk–coverage, so với random) | E4 |
| `evaluate_qmsum_retrieval.py`, `evaluation/ask.py` | E3 trên bộ câu hỏi tiếng Việt |
| `compare_general_meeting_asr.py`, `tune_diarization.py` | E1, E2 |
| Artifact COSV (1.204 lượt) | E5 (gộp lượt có xét tiếng đệm) chạy offline ngay |

---

## 6. Đánh giá và khả thi

### 6.1 Những gì chưa được đánh giá

| Hạng mục | Hiện có | Còn thiếu |
|---|---|---|
| Nhận chữ trên họp tiếng Việt thật, 3–6 người | Clip ngắn, COSV (2 người, phỏng vấn) | Bộ họp đại diện có nhãn đã nghe rà |
| Chia người nói 3–6 người, có nói chồng | ViYT chủ yếu 2 người | Như trên |
| Cờ nghe lại trên DiCoW | Không có | Risk–coverage so với random |
| Biên bản đúng/đủ | Chỉ kiểm định dạng | Đáp án quyết định, việc, người phụ trách, hạn |
| Chat đúng nghĩa | Fixture hư cấu | Câu hỏi có đáp án, câu nối tiếp, câu không trả lời được |
| Công sửa của người dùng | Không có | Phút sửa / phút audio, có và không có cờ |
| Ảnh hưởng của lỗi ASR lên biên bản | Không có | Chạy biên bản trên **transcript chuẩn** và **transcript ASR** của cùng cuộc họp |

### 6.2 Phương pháp kiểm chứng khách quan đề xuất

- **Dữ liệu:**
  - Khoảng 8 họp dài 6–10 phút cộng **1–2 họp dài 20–30 phút**; 2–6 người.
  - **Ít nhất một nửa thu bằng micro laptop hoặc điện thoại đặt giữa phòng.**
  - Chia dev/test theo cuộc họp gốc *trước khi* chỉnh bất cứ thứ gì.
- **Nhãn:**
  - Transcript và người nói đã nghe rà (một người chép, một người rà các đoạn khó).
  - Danh sách quyết định và việc cần làm `{text, owner, deadline, status, source span}` do **hai người gán độc lập**, có báo cáo mức đồng thuận.
  - 5–8 câu hỏi mỗi họp, gồm câu không trả lời được và câu nối tiếp.
- **Thước đo theo tầng:**
  - ASR: WER, CER, cpWER, tcpWER; **tỉ lệ lỗi thực thể** (tên, số, ngày, phủ định).
  - Người nói: DER strict/relaxed, đúng số người.
  - Lượt: số lượt/phút, % lượt < 1,5 giây.
  - Cờ nghe lại: recall lỗi thực thể ở ngân sách 20%, so với random.
  - Biên bản: precision, recall, F1 của các mục; **độ đúng người phụ trách**, **độ đúng hạn**, tỉ lệ mục bịa (không có nguồn hỗ trợ).
  - Chat: đúng/đủ do người chấm, câu trả lời có được nguồn hỗ trợ, từ chối đúng.
  - Người dùng: phút sửa.
- **Thống kê:** ghép cặp theo cuộc họp, báo cáo **từng cuộc họp** (bộ test chỉ có 4 họp) và bootstrap theo cuộc họp. Quy tắc quyết định được ghi trước khi chạy, như cách đã làm ở vòng beam.

### 6.3 Khả thi với RTX 3050 4 GB

| Việc | VRAM | Khả thi |
|---|---|---|
| DiariZen + DiCoW (hiện tại) | 0,67 / 2,2 GB (chạy tuần tự) | Đã chạy |
| + PhoWhisper-medium FP16 cho đoạn không chồng | **[GT]** khoảng 1,5–2 GB, chạy sau DiCoW | Có, nếu giải phóng mô hình theo thứ tự |
| Tăng batch DiariZen | Còn dư khoảng 3 GB | Có, cần đo |
| Fine-tune PhoWhisper-medium hoặc DiCoW đầy đủ | > 4 GB | **Không**; LoRA có thể sát giới hạn, cần smoke test |
| LLM qua API (DeepSeek) | 0 | Có; chi phí thấp |

---

## 7. Roadmap ưu tiên (bản sửa 1: theo bài báo và spec)

Thứ tự ưu tiên: **(1) trả lời được RQ1–RQ3 trên hệ DiCoW**, **(2) các thí nghiệm bám bài báo**, **(3) chất lượng biên bản**, **(4) tính năng sản phẩm**.

### 7.1 Bảng đề xuất

| ID | Ưu tiên | Vấn đề hiện tại | Nguyên nhân | Giải pháp | Bằng chứng | Lợi ích kỳ vọng | Chi phí | Rủi ro | Cách đo |
|---|---|---|---|---|---|---|---|---|---|
| P0-1 | **P0** | RQ3 không đo được trên DiCoW | Runner chỉ trả `compression_ratio`; không có logprob, margin | Gọi `model.generate(..., return_dict_in_generate=True, output_scores=True)` trong `dicow_runner.py` (không sửa mã tác giả) để lấy `avg_logprob` / `min_token_logprob` cho từng đoạn timestamp | `dicow.py:56`, `:174`; mục 2.6 [CM] | `baseline_asr_only` và `full` có nghĩa; đúng cam kết tên đề tài | Trung bình | Ghép điểm token với đoạn timestamp; FP16 làm sai số | Unit test ghép điểm; so cùng transcript trước/sau (chữ phải giữ nguyên) |
| P0-2 | **P0** | Ablation `no_diar` vs `full` mất nghĩa vì `c_spk` rỗng | DiariZen không có `cluster_margin` | Tín hiệu **STNO** theo lượt (tỉ lệ T, N, O trong khoảng thời gian của lượt), lấy từ `stno_mask` | Mục 0b [GT] | Tín hiệu diarization bám bài báo | Thấp–trung bình | Tương quan mạnh với `c_ovl` | Ablation RQ3; ma trận tương quan các tín hiệu |
| P0-3 | **P0** | Đơn vị lượt bị băm vụn, RQ3 lệch về "đoạn ngắn" | Gộp lượt chỉ xét utterance liền kề | Gộp có xét tiếng đệm; **chốt trước khi chấm RQ3** và ghi vào spec | COSV 50,7% lượt < 1,5 s [CM] | RQ3 đo trên đơn vị lượt có ý nghĩa | Thấp | Gộp nhầm khi B thật sự ngắt lời | E5 |
| P0-4 | **P0** | RQ1/RQ2 trên DiCoW mới có 3/9 điều kiện | Chưa chạy | Chạy ma trận 9 điều kiện × {pilot, dev}, dự đoán và oracle RTTM | Mục 0b [CM]; dữ liệu đã có | Bảng chính §8.5/§8.6 | Thấp (chỉ tốn GPU; ≈ RTF 0,22) | 4 GB VRAM với 3 người là đủ (đã chạy) | Bảng §8.5, §8.6 cho DiCoW và cascaded PhoWhisper |
| P0-5 | **P0** | Spec §9.2 không khớp hệ thực tế | Hệ đã chuyển sang DiCoW pretrained | Spec v2.2: FDDT pretrained chỉ inference; STNO; nêu rõ checkpoint MLC đa ngôn ngữ, chưa tái lập benchmark của bài báo | So sánh spec với code [CM] | Người chấm không thấy mâu thuẫn | Rất thấp | Không | — |
| P0-6 | **P0** | Clone về không tái lập được | Thay đổi chưa commit; `.cache/dicow` 7,3 GB | Commit; ghi checklist bàn giao | git status [CM] | Tái lập | Rất thấp | Không | Máy sạch chạy demo |
| P1-1 | P1 | Chưa có biến thể Input Masking (spec §9.3) | Chưa cài | Cài mặt nạ RTTM trên nhánh cascaded PhoWhisper; **RQ2 vẫn chạy với `masking=none`** | `asr.py:284-285` [CM] | So 3 hướng: cascaded / cascaded + masking / DiCoW | Thấp–trung bình | Cắt audio ở biên lượt | Bảng §9.3: cpWER ở overlap 0/15/30% |
| P1-2 | P1 | Không biết khi nào cascaded tốt hơn TS-ASR | — | Phân tích theo đoạn: PhoWhisper vs DiCoW theo `overlap_ratio`, kèm mô phỏng ghép offline | Mục 2.3 [CM] | Một kết quả phân tích có giá trị cho phần thảo luận | Thấp (offline) | Diễn giải quá mức (khác backbone) | E1 |
| P1-3 | P1 | Dữ liệu mô phỏng không đại diện cho họp thật | Bài báo cũng cảnh báo rủi ro của dữ liệu tổng hợp | Bộ nhỏ họp tiếng Việt thật (8 họp, có ít nhất một nửa thu micro phòng), có nhãn đã nghe rà, dùng cho RQ3 ngoài mô phỏng | Mục 6.1 [CM] | Kiểm chứng ngoài mô phỏng | Trung bình (gán nhãn) | Thiếu người gán nhãn | Risk–coverage trên họp thật |
| P1-4 | P1 | Biên bản gộp người phụ trách với người nói | Schema `speaker` | Trường `owner` + `said_by`; ngày họp trong prompt. Spec cấm định danh thật, nhưng **cho phép người dùng đổi tên** | `summarize.py:19` [CM] | Việc cần làm đúng hơn | Thấp | Đổi schema | E6 |
| P2-1 | P2 | Biên bản dài, chat bỏ sót nguồn | Ngưỡng 12.000 ký tự; `top_k=6` | Long-context; `top_k=12`; lịch sử chat | Mục 2.8–2.9 | Chất lượng M6 và chat | Rất thấp | Token | E3 |
| P2-2 | P2 | Xử lý chậm với họp dài | DiariZen batch 1 | Tăng batch | 72% thời gian ở M2 [CM]; spec RTF ≤ 2 đã đạt | Nhanh hơn | Rất thấp | Kết quả RTTM thay đổi | E2 |
| P2-3 | P2 | Biên bản chỉ xem được | — | Sửa / xác nhận mục, xuất CSV | `MinutesPanel.tsx` [CM] | Trải nghiệm | Trung bình | Mở rộng phạm vi | — |
| P2-4 | P2 | Nói chồng nặng | Giới hạn DiCoW | SE-DiCoW (cùng nhóm tác giả, ICASSP 2026) nếu checkpoint hỗ trợ tiếng Việt | [R13] | "Hướng phát triển" bám bài báo | Trung bình–cao | Runner phải hỗ trợ enrollment | tcpWER trên đoạn chồng |
| P2-5 | P2 | Đối chứng ASR thêm | — | Zipformer-30M, ChunkFormer trên nhánh cascaded (giấy phép không phải vấn đề với đồ án) | [R1][R2][R6] | Bảng so sánh rộng hơn | Trung bình | Tốn thời gian, ngoài trọng tâm | WER trên cùng tập |
| P2-6 | P2 | Kimi chưa vào web; fine-tune | Ngoài phạm vi spec §1.2 | Chỉ nêu ở "Hướng phát triển" | Mục 2.5 | — | — | — | — |

### 7.2 Lộ trình theo giai đoạn (ước lượng, chưa phải cam kết)

| Giai đoạn | Thời gian (ước) | Nội dung | Đầu ra |
|---|---|---|---|
| **GĐ0: Mở khóa RQ3** | Tuần 1 (02–08/11) | P0-1 (logprob), P0-2 (STNO), P0-3 (gộp lượt + E5 offline), P0-5, P0-6 | Runner trả đủ tín hiệu; spec v2.2; quy tắc gộp lượt đã chốt |
| **GĐ1: Chạy ma trận** | Tuần 2 | P0-4: RQ1/RQ2 trên 9 điều kiện × {pilot, dev}, DiCoW + cascaded PhoWhisper; P1-1 Input Masking | Bảng §8.5, §8.6, §9.3 |
| **GĐ2: RQ3** | Tuần 3 | Hiệu chỉnh trọng số và `margin_ref` trên **dev**; chấm 4 biến thể + biến thể STNO trên **pilot/test**; risk–coverage; P1-2 (E1) | Bảng ablation §8.7; câu kết luận X/Y/Z |
| **GĐ3: Họp thật và biên bản** | Tuần 4–5 | P1-3 (họp thật, RQ3 ngoài mô phỏng), P1-4 + E6 | Kiểm chứng ngoài mô phỏng; biên bản cải thiện |
| **GĐ4: Hoàn thiện** | Tuần 6 | P2 nếu còn thời gian; báo cáo, slide, demo | Đóng băng cấu hình |

### 7.3 Thí nghiệm cụ thể

| ID | Giả thuyết | Thiết lập | Thước đo | Quy tắc quyết định |
|---|---|---|---|---|
| **E-RQ3** | `full` (có logprob + STNO) > `baseline_asr_only` > `random` | Hiệu chỉnh trên dev; chấm trên pilot/test 9 điều kiện; thêm biến thể `full_stno` (STNO thay `c_spk`) | P, R, F1, AUC risk–coverage, WER còn lại @20% (spec §8.7) | Spec: `full` hơn `asr_only` rõ rệt ở ≥ 6/9 điều kiện. Không đạt **vẫn báo cáo**, kèm phân tích |
| **E-RQ1/RQ2** | DiCoW suy giảm chậm hơn cascaded khi chồng tiếng tăng; khoảng cách oracle–cascaded của DiCoW nhỏ hơn | 9 điều kiện, DiCoW vs PhoWhisper cascaded, oracle vs dự đoán | DER, WER, cpWER, tcpWER; ΔcpWER kèm khoảng tin cậy ghép cặp theo hội thoại | Báo cáo trung thực, kể cả Δ âm |
| **E-Mask** | Input Masking thu hẹp khoảng cách của cascaded, hiệu quả hơn khi chồng nhiều | Cascaded ± masking, overlap 0/15/30% | cpWER | Theo bảng §9.3 |
| **E1** Cascaded vs TS-ASR theo đoạn | PhoWhisper thắng ở đoạn không chồng, DiCoW thắng ở đoạn chồng | Offline trên 130 clip + 9 điều kiện | WER theo nhóm `overlap_ratio` | Kết quả cho phần thảo luận / hướng phát triển; không đổi mặc định |
| **E5** Gộp lượt có xét tiếng đệm | Giảm mạnh lượt ngắn mà không gộp sai | Offline COSV + AMI | Lượt/phút, % < 1,5 s; nghe kiểm 30 trường hợp | ≥ 28/30 trường hợp đúng |
| **E6** Người phụ trách / hạn | Schema `owner` + `said_by` + ngày họp tốt hơn | Họp thật có đáp án; transcript chuẩn vs ASR | F1 mục, độ đúng người phụ trách / hạn | Tốt hơn trên cả hai loại transcript |
| E2, E3, E4, E7 | Như bản trước (tốc độ, long-context, bất đồng hai mô hình, tác động của ASR lên biên bản) | — | — | Ưu tiên P2. E4 trở thành biến thể bổ sung của E-RQ3 |

---

## 8. Kết luận

- **Đã chứng minh:**
  - Luồng end-to-end chạy ổn định và tái lập được.
  - DiariZen là lựa chọn chia người nói hợp lý.
  - DiCoW mạnh khi nói chồng nhưng nhận chữ kém PhoWhisper ở phần lời thường.
  - Cờ nghe lại trên luồng mặc định thiếu cơ sở.
  - Transcript bị băm vụn bởi tiếng đệm.
  - Biên bản gộp người phụ trách với người nói.
  - Điểm nghẽn tốc độ là DiariZen batch 1.
- **Giả thuyết cần kiểm chứng:** ghép hai mô hình ASR giúp giảm WER; tín hiệu bất đồng tốt hơn random; long-context đủ tốt thay cho RAG; tăng batch giúp tăng tốc mà không đổi kết quả.
- **Ý tưởng nghiên cứu:** SE-DiCoW, sửa lỗi trên N-best, fine-tune khi đã có dữ liệu.
- **Hướng phù hợp nhất với đồ án (bản sửa 1):** bám bài báo DiCoW và RQ1–RQ3 của spec.
  1. **Mở khóa RQ3 trên DiCoW:** logprob + tín hiệu STNO, chốt đơn vị lượt nói.
  2. **Chạy đủ ma trận 9 điều kiện** cho RQ1/RQ2.
  3. **Input Masking** (spec §9.3) và phân tích cascaded vs TS-ASR theo mức chồng tiếng.
  4. Kiểm chứng trên một bộ nhỏ họp thật; sau đó mới đến biên bản và tính năng sản phẩm.

  Tất cả đều dùng lại dữ liệu mô phỏng, code đánh giá và mô hình đã có; không thêm mô hình hay hạ tầng mới.

---

## Phụ lục A. Số liệu tự tính trong lượt audit (offline, không chạy mô hình)

| Số liệu | Giá trị | Nguồn |
|---|---|---|
| COSV: số lượt, trung vị độ dài, % lượt < 1,5 s | 1.204; 1,43 s; 50,7% | `results/general-meetings-20261026/v1/pipeline/cosv/*/minutes.json` |
| COSV: lượt ≤ 2 âm tiết; trường hợp A-[B ngắn]-A | 421; 289 | Như trên |
| COSV: lượt bị gắn cờ; lý do "đoạn quá ngắn" / "chồng lấn 100%" | 573; 408 / 123 | Như trên |
| Tín hiệu ASR trên DiCoW | `avg_logprob`, `no_speech_prob`, `cluster_margin` = null | Như trên; `dicow.py:56` |
| Thời gian và VRAM DiariZen/DiCoW | Bảng mục 1 | `dicow-provenance.json` |

## Phụ lục B. Tài liệu tham khảo

- [R1] [Vietnamese Open ASR Leaderboard](https://vietaudio-team-vietnamese-asr-leaderboard.hf.space/)
- [R2] [Zipformer-30M-RNNT-6000h](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h) · [sherpa-onnx zipformer models](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/offline-transducer/zipformer-transducer-models.html)
- [R3] [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR)
- [R4] [Benchmarking Diarization Models, arXiv 2509.26177](https://arxiv.org/html/2509.26177v1)
- [R5] [pyannote speaker-diarization-community-1 (model card mirror)](https://cnb.cool/ai-models/pyannote/speaker-diarization-community-1) · [pyannoteAI benchmark](https://www.pyannote.ai/benchmark)
- [R6] [ChunkFormer-Large-Vie](https://huggingface.co/khanhld/chunkformer-large-vie) · [PhoWhisper paper](https://arxiv.org/pdf/2406.02555)
- [R7] [HyPoradise (NeurIPS 2023)](https://arxiv.org/abs/2309.15701v2)
- [R8] [Factual Consistency Oriented Speech Recognition (Kanda et al., Interspeech 2023)](https://arxiv.org/pdf/2302.12369)
- [R9] [LLM evaluators for meeting summaries (Interspeech 2025)](https://www.cs.columbia.edu/speech/PaperFiles/2025/comparison_gong25c_interspeech.pdf)
- [R10] [Review of CHiME-7 and 8 DASR challenges](https://arxiv.org/pdf/2507.18161)
- [R11] [M³FinMeeting](https://arxiv.org/pdf/2506.02510)
- [R12] [Long Context vs. RAG for LLMs (Li et al.)](https://arxiv.org/abs/2501.01880v1)
- [R13] [SE-DiCoW, arXiv 2601.19194](https://arxiv.org/abs/2601.19194)
- [R14] [Meetily](https://github.com/zackriya-meetily/meetily)
- [R15] [PhoWhisper-large-ct2](https://huggingface.co/kiendt/PhoWhisper-large-ct2) · [faster-whisper](https://pypi.org/project/faster-whisper/0.4.1)
- Nội bộ: `document/GENERAL_MEETING_EVALUATION_2026-10-26.md`, `document/ASR_IMPROVEMENT_ROUND1_2026-10-26.md`, `document/KIMI_ASR_EXPERIMENT_2026-10-22.md`, `document/DEEPSEEK_TRIAL_2026-10-29.md`, `CONTEXT.md`, `DICOW_COMPARISON.md`; [DiCoW §5](https://arxiv.org/html/2501.00114v1#S5); [BUT MLC-SLM](https://arxiv.org/html/2506.13414v1#S3)
