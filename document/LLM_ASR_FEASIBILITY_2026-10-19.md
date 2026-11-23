**Đánh giá khả thi: LLM hiệu chỉnh ASR theo ngữ cảnh cho cuộc họp tiếng Việt**

Ngày khảo sát: 19/10/2026. Phạm vi: tài liệu nghiên cứu gốc, tài liệu sản phẩm chính thức và đọc code/artifact mô tả của `meeting_asr`. Đây là khảo sát và thiết kế thí nghiệm; chưa chạy benchmark hiệu chỉnh, gọi API LLM hoặc huấn luyện mô hình mới. Các ngưỡng, thời lượng, chi phí và lịch thử nghiệm đề xuất bên dưới không phải kết quả đã đo.

Lựa chọn triển khai được người dùng xác định sau khảo sát: **LLM dùng qua API; không self-host LLM trong phạm vi dự án hiện tại.** DiariZen + DiCoW tiếp tục theo kiến trúc hiện có. Prototype hiệu chỉnh ưu tiên API text nhận transcript và ngữ cảnh cần thiết; API nhận audio là nhánh thử nghiệm riêng nếu cần. Các phân tích LLM local bên dưới chỉ giữ làm thông tin so sánh, không phải phương án triển khai được đề xuất.

**Nhận định chính**

Hướng này khả thi về kỹ thuật và đáng thử cho thuật ngữ, tên riêng và một số lỗi gần âm còn đủ ngữ cảnh. Chưa có bằng chứng trong các nguồn đã kiểm tra để cam kết một mức tăng accuracy cho chính DiCoW trên họp tiếng Việt của project. Độ khó chính nằm ở phân biệt sửa có căn cứ với viết lại cho hợp lý, xây dữ liệu chấm và kiểm soát lỗi mới.

Khuyến nghị: giữ DiariZen + DiCoW làm hướng chính, thêm một nhánh hiệu chỉnh có chọn lọc, ban đầu chỉ xuất gợi ý. Chỉ tự áp dụng các loại sửa đã đạt tiêu chí trên dữ liệu giữ riêng. Những thay đổi về số, ngày, phủ định, cam kết hoặc danh tính người nói cần bằng chứng mạnh hơn. Không thay toàn bộ transcript bằng một bản LLM viết lại.

**1. Bài toán thực sự cần giải**

Gọi audio là x, ngữ cảnh là c, transcript ASR là y0. ASR dự đoán dựa trên âm thanh; một LLM chỉ nhận text dự đoán từ y0 và c. Nếu thông tin phân biệt hai cách nghe đã mất khỏi y0, LLM không tự có thêm bằng chứng âm thanh.

Ví dụ cùng chuỗi “anh nam nhận phần này” có thể liên quan đến tên Nam hoặc một cách phân tích khác. Danh sách người tham dự hỗ trợ cách viết, nhưng không chứng minh audio đã nói đúng tên đó. Tương tự, agenda ghi hạn thứ Sáu không chứng minh người nói đã chốt thứ Sáu: họ có thể đang đề xuất đổi sang thứ Hai.

Một mô hình khái niệm để cân nhắc ứng viên y là:

`score(y) = acoustic_support(y, x) + context_support(y, c) - edit_penalty(y, y0)`

Đây là cách tổ chức bằng chứng, không phải công thức xác suất có thể dùng nguyên hệ số. Logprob ASR còn chứa prior ngôn ngữ; cộng thêm LLM có thể tính lặp prior. Các hệ số, chuẩn hóa độ dài và ngưỡng chấp nhận phải được chọn trên dev, sau đó giữ cố định khi chấm test.

Cần phân biệt bốn loại đầu ra:

| Đầu ra | Mục tiêu | Ví dụ |
|---|---|---|
| Transcript sát lời nói | Ghi điều thực sự được nói | Giữ “chưa chốt”, giữ sửa lời có ý nghĩa |
| Chuẩn hóa cách viết | Thống nhất biểu diễn | Viết hoa tên, quy ước số/ngày đã xác định |
| Hiệu chỉnh lỗi nhận dạng | Khôi phục từ ASR nghe sai | Một cụm gần âm thành thuật ngữ có bằng chứng |
| Biên bản/tóm tắt | Diễn đạt gọn nội dung | Gom quyết định, hành động, người phụ trách |

Không dùng cùng một tiêu chí đánh giá cho bốn đầu ra. Một câu viết lại hay có thể là transcript sai. Chuẩn hóa “năm” thành “5” cũng cần phân biệt số, tên, đơn vị thời gian và ngữ cảnh.

**2. Bằng chứng thực nghiệm: có cả thành công và thất bại**

Các hàng dưới đây là từng thiết lập nghiên cứu, không phải bảng xếp hạng LLM hiện tại và không dự báo trực tiếp kết quả tiếng Việt.

| Nguồn | Quan sát đáng chú ý | Giới hạn khi áp dụng |
|---|---|---|
| Naderi et al., Interspeech 2024, bảng 4 | LibriSpeech test-clean, lọc lowest-word confidence 0,7, GPT-4-0125-preview: Whisper Tiny WER 8,13% → 5,65%; Large V3 2,78% → 3,21% | Tiếng Anh đọc, mô hình/prompt cụ thể; ASR tốt hơn chưa chắc hưởng lợi |
| Ma et al., bản sửa 01/2025, bảng III | Whisper small.en + T5 10-best chuyển miền TED: WER 3,89% → 4,56% khi sinh tự do, nhưng 3,64% khi ràng buộc N-best | T5 đã fine-tune; cần xuất N-best, không phải chỉ thêm một prompt |
| Wei et al., EMNLP Industry 2025, bảng 4 | ASR-EC B mixed: baseline CER 8,11%; Baichuan2 zero-shot 30,41%; LoRA text 7,88%; multimodal đã huấn luyện 5,12% | Tiếng Trung, LLM thế hệ cụ thể; benchmark chỉ giữ 10% mẫu CER=0 nên không đại diện nguyên tỷ lệ lỗi triển khai |

Nguồn cho từng hàng: [Naderi, bảng 4](https://www.isca-archive.org/interspeech_2024/naderi24_interspeech.pdf), [Ma, bảng III](https://arxiv.org/html/2409.09554v2), [Wei, bảng 4 và cách tạo benchmark](https://aclanthology.org/2025.emnlp-industry.110.pdf). Điểm cần giữ là độ nhạy với ASR, miền dữ liệu và mức ràng buộc. Không diễn giải các kết quả này thành “prompting luôn thất bại” hoặc “constrained luôn tốt nhất”.

Fang et al. đưa ra RLLM-CF: phát hiện lỗi, sửa theo bước và kiểm tra đầu ra. Trên AISHELL-2, họ báo cáo CER 5,57% → 4,95%. Phần verification kiểm tra định dạng và quá trình thực hiện yêu cầu; nó không nghe lại audio. Vì vậy, kết quả cải thiện thực nghiệm không phải bảo đảm đúng từng sửa đổi. [RLLM-CF, mục III-D và bảng IV](https://arxiv.org/html/2505.24347v3)

Pusateri et al. kết hợp truy hồi danh sách thực thể với LLM đã được thích nghi cho sửa ASR; báo cáo giảm WER tương đối 33–39% trên các bộ test tổng hợp tập trung tên nhạc hiếm. Đây là bằng chứng cho việc thu hẹp vào thực thể có danh mục, không phải mức cải thiện transcript cuộc họp tổng quát. [Retrieval Augmented Correction of Named Entity Speech Recognition Errors](https://arxiv.org/abs/2409.06062)

Nghiên cứu ICASSP 2025 của Xiao et al. thử cả hiệu chỉnh bằng text và bằng audio với context truy hồi. Hệ thống có fine-tuning và đánh giá nhiễu context. Không thể lấy kết quả này để kết luận rằng thêm RAG vào LLM bất kỳ sẽ tự giảm hallucination. [Contextual ASR with Retrieval Augmented LLM](https://www.amazon.science/publications/contextual-asr-with-retrieval-augmented-large-language-model)

Đã có sản phẩm theo cùng hướng: [Superwhisper](https://superwhisper.com/models) mô tả ASR rồi đến LLM tùy chọn; [Wispr Flow](https://docs.wisprflow.ai/articles/4678293671-feature-context-awareness) dùng ngữ cảnh ứng dụng; [Soniox](https://soniox.com/docs/stt/concepts/context) hỗ trợ context và thuật ngữ trong STT. Tính năng sản phẩm chứng minh khả năng triển khai, không chứng minh mức giảm lỗi trên dữ liệu project hay tiết lộ toàn bộ cơ chế nội bộ.

**3. Lỗi nào đáng kỳ vọng sửa được?**

Phân loại sau là đánh giá thiết kế cho project, cần xác nhận bằng audit lỗi thực tế.

| Loại lỗi | Tiềm năng text + context | Hướng xử lý |
|---|---|---|
| Viết hoa, dấu câu, biểu diễn thuật ngữ | Khá cao nếu chính sách rõ | Tách normalization khỏi phục hồi từ |
| Thuật ngữ Anh được viết gần âm Việt | Khá cao khi từ đúng nằm trong glossary | Truy hồi gần âm + ngữ cảnh, cho phép giữ nguyên |
| Sai tên riêng | Có điều kiện | Danh sách ứng viên + kiểm chứng âm thanh |
| Sai dấu/thanh, nhầm từ gần âm | Có điều kiện | Cần giữ thanh điệu và biến thể phương ngữ khi truy hồi |
| Một vài từ sai nhưng câu còn rõ | Có triển vọng | Sửa cụm ngắn, kiểm tra ảnh hưởng nghĩa |
| Số, ngày, mã định danh | Khó và tác hại cao | Không suy ra từ chủ đề; nghe lại/đối chứng |
| Mất “không”, “chưa”, “có thể” | Khó và tác hại cao | Cần audio; ưu tiên giữ mức độ cam kết |
| Bỏ mất cả lượt nói | Text đơn thuần khó phục hồi đáng tin | Phải quay lại phát hiện speech/ASR/audio |
| Gán câu cho sai người | Text đơn thuần không đủ xác minh | Tách thành bài toán attribution, giữ speaker cố định khi sửa chữ |
| Nói chồng, nhiều từ liên tiếp sai | Thấp nếu chỉ có text | Giữ xử lý target speaker của DiCoW; tăng review/audio |
| Câu có vẻ sai kiến thức nhưng audio nói như vậy | Không thuộc mục tiêu sửa ASR | Giữ lời nói; fact-check là tác vụ riêng |

Đối với tiếng Việt, nghiên cứu PiDA phân loại lỗi ASR theo nguyên nhân ngữ âm và nghiên cứu tác động lên dịch Việt–Anh. Bài này đã được ghi nhận nhận ở Interspeech 2026; kết quả là chất lượng dịch, không phải bằng chứng LLM hiệu chỉnh transcript đạt một mức WER cụ thể. Nó hỗ trợ động cơ khảo sát lỗi gần âm thay vì chỉ so chuỗi ký tự. [PiDA](https://arxiv.org/abs/2606.12911)

**4. So sánh các cách tiếp cận**

| Cách làm | Lợi thế | Đánh đổi và giới hạn | Vị trí đề xuất |
|---|---|---|---|
| Quy tắc/alias có điều kiện | Rẻ, dễ audit, tái lập | Có thể thay nhầm từ bình thường; phủ được ít lỗi | Baseline bắt buộc |
| Tối ưu ASR, decoding, hotword/context | Tác động khi còn audio | Phụ thuộc backend; bias quá mạnh vẫn sai | Đối chứng trước khi quy lợi ích cho LLM |
| LLM viết lại toàn bộ transcript | Prototype nhanh, văn bản mượt | Nhiều cơ hội đổi nghĩa; tốn output, khó audit | Chỉ làm đối chứng nghiên cứu |
| LLM sửa cụm được chỉ định + glossary | Phạm vi nhỏ, diff rõ, dễ giữ bản gốc | Phụ thuộc detector/retrieval; bỏ lọt lỗi không được chọn | Điểm bắt đầu phù hợp |
| LLM chọn một phương án N-best | Giới hạn không gian đầu ra bằng code | Không sửa được nếu mọi ứng viên sai; cần xuất N-best | Thử sau khi đo oracle headroom |
| Lattice/confusion network | Kết hợp được lựa chọn ở nhiều vị trí | Tích hợp sâu, tokenizer/score/alignment phức tạp | Chưa ưu tiên với demo hiện tại |
| ASR thứ hai trên đoạn nghi vấn | Có thêm bằng chứng từ audio | Thêm inference; hai model có thể sai giống nhau | Nhánh xác minh chọn lọc |
| Audio LLM nghe đoạn nghi vấn | Kết hợp nội dung và âm thanh | Chi phí, độ trễ, khả năng nghe tiếng Việt/overlap; text có thể dẫn dắt | Đối chứng có kiểm soát |
| Fine-tune bộ sửa chuyên biệt | Học lỗi đặc thù và hành vi không sửa | Cần cặp lỗi–chuẩn, mẫu đúng, miền/ASR thay đổi có thể giảm hiệu quả | Chỉ sau khi đủ dữ liệu |
| Fusion acoustic encoder + LLM | Tích hợp bằng chứng sâu hơn | Thành dự án huấn luyện riêng, đòi hỏi GPU/dữ liệu | Ngoài MVP |

Một ví dụ hướng cuối là [Whispering LLaMA, EMNLP 2023](https://aclanthology.org/2023.emnlp-main.618/): dùng thông tin âm học và biểu diễn ngôn ngữ qua fusion và adapter. Đây không phải giải pháp có thể tái lập chỉ bằng lời gọi LLM trên transcript.

N-best khác việc gọi ASR nhiều lần với cùng tham số. Nhiều đầu ra giống nhau không tạo thêm bằng chứng độc lập. Tăng `num_beams` cũng không tự làm adapter xuất ra danh sách ứng viên hoặc điểm của chúng. Ràng buộc bằng prompt là yêu cầu mềm; ràng buộc thực sự là chương trình chỉ chấp nhận ID ứng viên có sẵn.

Trước khi đầu tư N-best, đo chênh lệch giữa 1-best và ứng viên tốt nhất khi dùng reference để chọn trên tập phát triển. Đây là oracle dùng chẩn đoán cận khả năng chọn trong danh sách, tuyệt đối không phải đầu ra triển khai. Nếu khoảng cách quá nhỏ, reranking không có nhiều dư địa. Chọn cả câu bị giới hạn chặt hơn kết hợp cụm từ từ nhiều ứng viên; kết hợp cụm lại tạo các câu chưa từng được decoder đề xuất.

**5. Hallucination xuất hiện ở nhiều tầng**

ASR có thể sinh chữ trên đoạn không có speech. LLM có thể làm câu sai trở nên trôi chảy, thêm một phần bị thiếu theo suy đoán, sửa kiến thức thay vì sửa nghe, hoặc chuyển “dự kiến” thành “đã thống nhất”. Context có thể kéo mô hình về một thực thể có thật nhưng không được nói. Sau cùng, bước tóm tắt có thể tiếp tục khuếch đại một lỗi nhỏ thành quyết định hoặc nhiệm vụ.

Whisper hallucination trên non-speech đã được nghiên cứu riêng; các mẫu lặp phổ biến có thể được phát hiện/lọc, nhưng đây không phải thay thế cho kiểm chứng âm thanh. Với project, nên dùng tín hiệu speech/STNO để phát hiện và tăng review; không tự thay kiến trúc DiCoW bằng cắt audio VAD của pipeline khác. [Barański et al., ICASSP 2025](https://arxiv.org/abs/2501.11378)

Audio LLM cũng có thể ưu tiên text khi text và audio mâu thuẫn. ALME khảo sát 57.602 kích thích xung đột trên tám ngôn ngữ và ghi nhận hiện tượng này ở nhiều model. Đây là thí nghiệm có kiểm soát, không đo trực tiếp tỷ lệ lỗi của project. Không coi việc “đã gửi cả audio” là đủ xác minh một sửa đổi. [When Audio-LLMs Don't Listen, bản v3 tháng 03/2026](https://arxiv.org/abs/2602.11488)

Một nghiên cứu cơ chế năm 2026 cũng tìm thấy text dominance trên các audio LLM được khảo sát. Đây là preprint và nghiên cứu trên model/task cụ thể; không suy rộng thành mọi model đều bỏ qua audio. [Who Wins the Conflict?](https://arxiv.org/abs/2606.18924)

**6. Thiết kế hiệu chỉnh đề xuất**

```mermaid
flowchart TD
  A[Audio + DiariZen + DiCoW] --> B[Transcript gốc bất biến]
  B --> C[Chọn vùng có khả năng sửa được]
  G[Glossary + tên + agenda có nguồn] --> R[Truy hồi ứng viên liên quan]
  C --> R
  R --> P[LLM đề xuất patch hoặc giữ nguyên]
  P --> V[Kiểm tra patch bằng code]
  V --> L{Mức rủi ro và bằng chứng}
  L -->|Đạt tiêu chí đã đo| E[Bản hiệu chỉnh có provenance]
  L -->|Cần thêm âm thanh| X[ASR độc lập / audio verification]
  X --> L2{Đủ bằng chứng?}
  L2 -->|Có| E
  L2 -->|Không| H[Gợi ý nghe lại / giữ bản gốc]
  L -->|Thiếu căn cứ| H
  E --> S[Biên bản và Q&A theo revision]
```

**Chọn vùng:** không đồng nhất “rất có thể sai” với “có thể sửa bằng text”. Đoạn overlap nặng có thể sai nhiều nhưng không đủ thông tin để phục hồi. Một cách viết gần âm của thuật ngữ trong một câu rõ lại là ứng viên tốt. Ban đầu kết hợp overlap, lặp, độ dài bất thường, ứng viên glossary và bất đồng ASR. Không dùng điểm màu UI như xác suất sửa đúng.

**Truy hồi:** bắt đầu bằng danh sách nhỏ, có nguồn và phù hợp cuộc họp. Kết hợp gần âm, biến thể đọc và ngữ cảnh. Semantic embedding đơn thuần có thể bỏ lỡ lỗi phiên âm quá méo; bỏ dấu toàn bộ có thể gom quá nhiều từ khác nghĩa. Không cần vector database cho vài chục tên/thuật ngữ. Chỉ tăng độ phức tạp khi phép đo retrieval recall cho thấy cần.

**Phạm vi context:** cửa sổ quanh lượt nói để hiểu câu, glossary để tìm ứng viên, agenda để định miền. Các đoạn transcript trước/sau vẫn có thể sai. Không dùng bản tóm tắt sinh từ transcript đã sửa làm “bằng chứng mới” rồi tiếp tục sửa lặp: đó là vòng tự củng cố.

**Patch:** dùng ID lượt ổn định, hash/revision của text nguồn, vị trí cụm và nguyên văn trước/sau. Với Unicode tiếng Việt phải thống nhất NFC và quy ước offset. Ví dụ minh họa:

```json
{
  "turn_id": "turn_00012",
  "source_revision": 7,
  "decision": "propose",
  "edits": [
    {
      "start_char": 11,
      "end_char": 16,
      "before": "đô cơ",
      "after": "Docker",
      "candidate_id": "term_003",
      "evidence_ids": ["glossary_it_v1:term_003"]
    }
  ]
}
```

Offset trên chỉ minh họa schema, không gắn với một lượt audio thật. `evidence_ids` cho biết nguồn ứng viên; nó không chứng minh ứng viên đã được nói. Không cần LLM tự báo một con số confidence để quyết định áp dụng.

**Kiểm tra bằng code:** before khớp chính xác tại vị trí; patch không chồng nhau; revision/hash còn đúng; candidate thuộc tập cho phép; không vượt edit budget đã chọn trên dev; không sửa speaker/timestamp/turn ID; không tự thay số hoặc mức độ cam kết nếu thiếu xác minh. Chuẩn JSON chỉ bảo đảm cấu trúc, không bảo đảm đúng nghĩa. Transcript và tài liệu được xử lý như dữ liệu, tránh để câu được nói trong cuộc họp trở thành chỉ dẫn cho bộ sửa.

**Xác minh audio:** với nhánh ASR thứ hai, nên decode audio trước khi cho nó biết đáp án LLM đề xuất, để giảm dẫn dắt. Cắt có padding theo ngữ cảnh và gộp các vùng trùng để tiết kiệm; với overlap phải giữ mục tiêu speaker hoặc đưa về review. DiCoW conditioning không xuất waveform đã tách sạch; ASR thường chạy trên đoạn trộn có thể chép lời người khác. Hai model đồng ý vẫn chỉ là bằng chứng bổ sung vì lỗi có tương quan.

Nếu backend cho chấm likelihood của các ứng viên dưới cùng audio, có thể dùng làm feature so sánh sau chuẩn hóa và calibration. Không coi đây là phép kiểm chứng tuyệt đối. Forced alignment cho biết cách ép căn text vào audio; timestamp hợp lệ không chứng minh các từ đúng.

**Chấp nhận hoặc từ chối:** đầu ra có thể là giữ nguyên, gợi ý, tự áp dụng, cần nghe lại. Mẫu rủi ro cao có thể luôn chuyển người dùng trong giai đoạn đầu. Sửa tay đã xác nhận phải có ưu tiên hơn gợi ý máy. Mọi thay đổi được chấp nhận đều phải làm các kết quả biên bản/Q&A cũ trở nên stale theo cơ chế revision.

**7. Vì sao giữ nguyên là một quyết định tốt?**

Xét mô hình đơn giản trên các đơn vị văn bản được chọn: tỷ lệ đơn vị đang sai là e; bộ sửa phục hồi được tỷ lệ r của số sai; làm hỏng tỷ lệ h của số đang đúng. Lợi ích ròng xấp xỉ:

`gain = e × r - (1 - e) × h`

Ví dụ giả định: e=5%, r=50%, h=3%. Bộ sửa cứu được 2,5% tổng đơn vị nhưng làm hỏng 2,85%; kết quả xấu đi. Đây không phải công thức tính WER thực tế: lỗi có nhiều mức độ, thêm/xóa và alignment làm bài toán phức tạp hơn. Nó giải thích tại sao ASR đã tốt đòi hỏi bộ sửa có false-change rate rất thấp.

Thêm mức độ tác hại: một patch được chấp nhận khi lợi ích kỳ vọng lớn hơn chi phí làm sai và chi phí xử lý. Một sửa ngày hạn cần ngưỡng cao hơn sửa hoa/thường. Nếu dùng mô hình quyết định nhị phân đơn giản với xác suất patch đúng p, lợi ích sửa đúng G và thiệt hại sửa sai H, cần `p > H / (G + H)` khi chưa tính chi phí khác. p phải được ước lượng từ nhãn độc lập và calibration phù hợp, không lấy từ lời tự tin của LLM.

Không ép mọi đoạn đều phải có kết quả sửa. Tăng độ phủ thường đánh đổi với độ chính xác. Báo cáo đường cong lỗi mới theo tỷ lệ tự áp dụng sẽ có ý nghĩa hơn một ngưỡng confidence tùy ý.

**8. Hiện trạng repo và phần có thể tận dụng**

Đọc code ngày 19/10/2026 cho thấy:

| Thành phần | Hiện trạng | Hàm ý |
|---|---|---|
| ASR mặc định | DiariZen + DiCoW multilingual, beam 1 | Giữ làm backbone; chưa có N-best cho bộ sửa |
| Tín hiệu confidence | DiCoW adapter ghi thiếu token logprob và cluster margin | Không triển khai word-confidence gating dựa vào giá trị đang null |
| Confidence UI | Tổng hợp heuristic và chọn ngân sách review mặc định 20% thời gian lượt dự đoán | Đây là ngân sách review, không phải 20% text đã xác định sai hay xác suất đúng |
| Postprocess | Gộp lượt, chuẩn hóa ngày, tùy chọn bỏ filler | Cần đo baseline normalization riêng trước khi quy công cho LLM |
| LLM trong pipeline | Dùng để tóm tắt; cấu hình mặc định tắt | Bật `llm.enabled` chưa tạo tính năng hiệu chỉnh ASR |
| Dữ liệu bản gốc/bản sửa | Jobs giữ bản gốc, edits, speaker assignment, revision và stale | Thuận lợi để thêm suggestion/patch, nhưng cần tách provenance máy với sửa tay |
| Metrics | WER và cpWER đã có | Cần bổ sung đánh giá patch, lỗi ý nghĩa quan trọng và chi phí review |

Nguồn local: [cấu hình](../configs/default.yaml), [DiCoW adapter](../src/meeting_asr/dicow.py), [confidence](../src/meeting_asr/confidence.py), [postprocess](../src/meeting_asr/postprocess.py), [pipeline](../src/meeting_asr/pipeline.py), [jobs](../src/meeting_asr/jobs.py), [metrics](../src/meeting_asr/evaluation/metrics.py).

Số liệu pilot trước đây ở [DICOW_COMPARISON.md](../DICOW_COMPARISON.md) cho thấy lợi thế theo người nói khác với chất lượng nhận chữ. Các điều kiện biến đổi dùng chung hai hội thoại không tạo thành nhiều cuộc họp độc lập. Không suy ra từ đó rằng LLM sẽ bù hết lỗi chữ của DiCoW hoặc có thể thay cơ chế nhận dạng người nói.

Theo [ground truth hiện có](../data/real/GROUNDTRUTH.md), hai mẫu ViYT-Diar mới có nhãn diarization nhưng không có transcript; AMI có transcript là tiếng Anh. Những mẫu này hữu ích cho phần tương ứng, chưa đáp ứng việc chấm hiệu chỉnh chữ họp tiếng Việt. Reference COSV và podcast còn các giới hạn đã ghi trong [context bàn giao](CONTEXT_2026-10-18.md) và báo cáo DiCoW. Đây là nút thắt cần giải trước khi tuyên bố tăng accuracy.

**9. Dữ liệu và giao thức thí nghiệm**

Đề xuất pilot: khoảng 30–60 phút từ ít nhất 4–6 phiên độc lập để audit lỗi và kiểm tra plumbing. Đây là quy mô thăm dò, chưa đủ chứng minh mức lỗi hiếm thấp. Khi thấy tín hiệu tốt, mở rộng vài giờ và nhiều phiên/chủ đề hơn; cỡ mẫu cuối cùng phải dựa vào độ biến thiên và độ rộng khoảng tin cậy cần đạt.

Reference phải được nghe và chép theo chính sách cố định: sát lời nói hay có normalization nào, cách ghi số, Anh–Việt, filler và tự sửa lời. Ghi vùng nghe không rõ và báo độ phủ, không loại im lặng các ca khó để điểm đẹp hơn. Người chép gold nên chưa nhìn gợi ý LLM; các vùng quan trọng cần người thứ hai rà hoặc phân xử.

Chia dev/test theo cuộc họp gốc, giữ các bản nhiễu/overlap của cùng nguồn ở cùng split. Khi cần đánh giá ngoài người nói/ngoài chủ đề, chia tương ứng. Không chia các câu liên tiếp của cùng buổi thành train/test và gọi đó là tổng quát qua cuộc họp.

Glossary và agenda đầu vào cần phản ánh thông tin thực sự có sẵn khi triển khai. Không trích từ gold test rồi coi đó là context thông thường. Có thể tạo một điều kiện oracle context để nghiên cứu giới hạn, nhưng ghi rõ và tách khỏi kết quả chính.

Thí nghiệm cần có đủ câu vốn đã đúng. Bộ test cố tình chỉ chọn lỗi đánh giá được khả năng phục hồi, nhưng không đo đúng tác hại khi triển khai. Một bộ riêng tập trung lỗi khó hữu ích cho chẩn đoán; không trộn tỷ lệ của nó vào tỷ lệ ngoài thực tế mà không nêu cách lấy mẫu.

| Nhánh | Mục đích |
|---|---|
| A: DiCoW gốc | Mốc chất lượng nhận dạng |
| B: A + normalization/quy tắc cố định | Tách lợi ích không cần LLM |
| C: B + LLM viết lại toàn bộ | Đo giá trị và tác hại của cách đơn giản |
| D: B + patch chọn lọc, không glossary | Đo riêng ích lợi của khoanh vùng |
| E: D + glossary/context truy hồi | Đo giá trị ngữ cảnh |
| F: E + xác minh audio chọn lọc | Đo chi phí để giảm sửa sai |

Chọn một LLM mạnh làm mốc khả năng và một model rẻ/nhỏ làm đối chứng chi phí, kiểm tra thực tế tiếng Việt của chúng. Giữ nguyên ASR và chính sách normalization khi so bộ sửa. Trước một mở rộng lớn, có thể chạy thêm một đối chứng cải thiện decoding ASR trên cùng subset; không gộp đổi ASR và đổi bộ sửa rồi quy toàn bộ cải thiện cho LLM.

Ablation context cần tối thiểu: không context; context đúng và liên quan; context thiếu đáp án đúng; context có tên/thuật ngữ gây nhiễu; context sai chủ đề. Đặc biệt kiểm tra tên đúng không nằm trong glossary để phát hiện hành vi ép mọi từ về danh sách. Đây là phép thử thiết kế cho project, chưa có kết quả.

Nếu đánh giá theo thời gian thực, chỉ dùng context trước thời điểm đang nhận dạng. Nếu hậu xử lý sau buổi họp, có thể dùng cả trước/sau nhưng phải báo thêm latency và phân biệt với streaming. Chốt prompt, model snapshot, glossary, retrieval, threshold trên dev trước khi mở test; lưu raw response, token usage, thời gian và cache key để tái lập.

**10. Chỉ số để quyết định triển khai**

| Chỉ số | Cách đọc |
|---|---|
| WER/CER trước và sau | Lỗi chữ tổng thể; báo cả thay thế, thêm, xóa |
| cpWER | Chất lượng chữ gắn với người nói; không thay cho DER |
| Tỷ lệ patch đúng và không gây hại | Số patch được chấp nhận thực sự đúng / tất cả patch chấp nhận, có quy tắc chấm độc lập |
| Số patch có ích / có hại / trung tính | Phân biệt sửa một lỗi thành lỗi khác, sửa một phần và sửa đúng hoàn toàn |
| False-change rate | Phần vùng vốn đúng bị thay thành sai; ghi rõ đơn vị và mẫu số |
| Lỗi quan trọng mỗi giờ | Tên, số, phủ định, mức cam kết, người thực hiện bị đổi sai |
| Recall lỗi có thể sửa | Phần lỗi thuộc phạm vi bộ sửa thực sự tìm và phục hồi được |
| Coverage và abstention | Bao nhiêu vùng được chọn, đề xuất và tự áp dụng; bao nhiêu vùng giữ nguyên |
| Thời gian review và tỷ lệ người dùng chấp nhận | Hiệu quả công việc thực tế, tránh đánh đồng nhiều gợi ý với tiết kiệm thời gian |
| Chi phí / giờ audio; latency p50/p95 | Khả năng vận hành, tính cả timeout, retry, API/audio xác minh |

WER hiện tại tách theo khoảng trắng; với tiếng Việt cần ghi rõ đó chủ yếu là đơn vị âm tiết/cụm chữ cách nhau bằng space, không mặc nhiên là từ đã tách bằng công cụ ngôn ngữ học. Cần thêm CER với quy ước cố định, nhất là để thấy lỗi dấu/thanh. Số “hai mươi” và “20” cần chuẩn hóa nhất quán trên cả gold và dự đoán; không nới quy tắc theo hướng chỉ có lợi cho LLM.

Việc giữ speaker ID nguyên không bảo đảm cpWER luôn tốt hơn; thay chữ sai vẫn tăng cpWER. Đừng lấy cpWER trừ WER để gọi là tỷ lệ lỗi diarization. Chấm correctness nội dung và correctness người nói riêng trên các ca quan trọng.

Dùng so sánh ghép cặp trên cùng audio; bootstrap theo cuộc họp gốc khi đủ phiên, không bootstrap hàng nghìn từ như các quan sát độc lập. Pilot ít phiên chỉ báo mô tả. Không thấy lỗi mới trong một mẫu nhỏ không chứng minh rủi ro bằng không; cần khoảng tin cậy và tính đến sự phụ thuộc trong cùng cuộc họp.

Nếu thử hiệu quả review, tránh cho cùng người vừa sửa một đoạn ở baseline rồi sửa lại ngay với gợi ý LLM; họ sẽ nhớ audio. Dùng phân công hoặc thứ tự cân bằng. LLM judge có thể hỗ trợ phân loại sơ bộ nhưng không làm nguồn phán quyết duy nhất, nhất là khi chính LLM đó đã tạo bản sửa.

**11. Chi phí, tốc độ và tài nguyên**

Phương án triển khai đã chọn là LLM qua API. Chưa chốt nhà cung cấp/model; cần đo token, chất lượng sửa tiếng Việt, lỗi mới và latency trên cùng pilot trước khi chọn. Tổng chi phí nên tính:

`C_total = C_ASR + C_text_LLM + C_audio_verification + C_retrieval + C_human_review`

Với API text:

`C_text_LLM = input_tokens × input_price / 1e6 + output_tokens × output_price / 1e6`

Ví dụ hoàn toàn giả định, không phải báo giá hiện hành: 60 yêu cầu, mỗi yêu cầu 1.000 token vào và 100 token ra, giá $1/triệu token vào và $5/triệu token ra, thì chi phí là $0,09. Nếu gửi lặp toàn bộ context 10.000 token ở cả 60 yêu cầu, cùng output, chi phí là $0,63. Token thực tế phải đếm bằng tokenizer model; không suy trực tiếp từ số từ tiếng Việt.

Ví dụ trên không tính audio, cache giảm giá, reasoning token, retry, dữ liệu lưu trữ hoặc phí hạ tầng. Mô hình nhiều vòng phát hiện–sửa–judge có thể tăng đáng kể cả token lẫn độ trễ. Batch giảm overhead nhưng làm phức tạp ánh xạ patch và xử lý lỗi từng lượt; song song API giảm thời gian nhưng gặp rate limit và chi phí không giảm tương ứng.

Nhận dạng lại 20% thời lượng không mặc nhiên tốn 20% thời gian: có nạp model, padding, nhiều speaker và đoạn trùng. Nên hợp các khoảng kiểm chứng và benchmark riêng. Chạy lại cả pipeline DiCoW cho từng cụm nhỏ có thể rất lãng phí; cần tái sử dụng diarization/conditioning hoặc thiết kế nhánh verifier riêng.

Để tham khảo lý do không chọn self-host LLM: host được tài liệu project ghi là GPU 4 GB VRAM. Riêng trọng số 7B ở 4 bit khoảng 3,5 GB thập phân, 8B khoảng 4 GB, chưa có KV cache, activation và overhead. Vì vậy, không mặc nhiên có thể đồng thời giữ DiCoW và LLM 7–8B trên GPU này. Đây là phép tính bộ nhớ trọng số, chưa phải benchmark một runtime cụ thể. Với lựa chọn API, máy local chỉ cần tài nguyên cho các thành phần chạy tại máy; giới hạn VRAM của LLM không còn là điều kiện triển khai bộ sửa.

| Triển khai | Hợp khi | Đánh đổi |
|---|---|---|
| API LLM mạnh | Cần kiểm tra nhanh giới hạn khả năng | Gửi transcript/context ra ngoài, mạng/rate limit, phí và model drift |
| LLM nhỏ local | Muốn giữ dữ liệu và kiểm soát snapshot | Cần đo năng lực tiếng Việt; giới hạn VRAM/RAM, tốc độ và vận hành |
| Hybrid | Chỉ gửi đoạn cần thiết hoặc chuyển model mạnh khi cần | Router phức tạp, cần đo cả lỗi routing |
| Chỉ gợi ý cho người dùng | Muốn thử với rủi ro tự động thấp | Tốn thời gian review; có thể dẫn dắt người nghe |

Không hứa giảm công review nếu chưa đo: một patch sai nhưng nghe có vẻ hợp lý có thể tốn công xác minh hơn giữ transcript gốc.

**12. Thứ tự thử nghiệm và tiêu chí dừng**

Các mốc sau là ước lượng công việc nếu có audio và người chép nhãn, không phải lịch cam kết hoặc thời gian chờ API/GPU.

| Mốc | Công việc | Khoảng công tham khảo | Quyết định sau mốc |
|---|---|---|---|
| 1 | Chọn nguồn, chốt quy ước, audit và chép pilot | 2–4 ngày công, có thể hơn nếu audio khó | Có đủ lỗi phục hồi bằng context không? |
| 2 | Prototype offline: patch, glossary nhỏ, validation, lưu provenance | 2–3 ngày công | Nhánh E có tốt hơn B/C mà ít gây lỗi mới không? |
| 3 | Thử verifier audio và đối chứng ASR decoding trên subset | 2–4 ngày công | Mức giảm rủi ro có đáng chi phí/latency không? |
| 4 | Mở rộng test giữ riêng và thử review | Phụ thuộc dữ liệu/người chấm | Chỉ gợi ý hay đủ cơ sở tự áp dụng loại sửa nào? |

Không bắt đầu bằng fine-tune. Nếu sau audit phát hiện phần lớn lỗi là bỏ sót speech, gán sai speaker, overlap hoặc âm thanh không nghe rõ, ưu tiên sửa ASR/diarization/audio. Nếu phần lớn là thuật ngữ/tên gần âm và context có sẵn, bộ sửa chọn lọc có cơ hội tốt hơn.

Tiêu chí cần chốt trước test: lợi ích WER/CER tối thiểu đáng quan tâm; tỷ lệ patch hữu ích; mức lỗi quan trọng mới chấp nhận được; thời gian review tiết kiệm; ngân sách và p95 latency. Không dùng một con số precision tùy ý như “95% là an toàn”: 5% patch sai có thể quá cao nếu chúng thay quyết định họp. Cần báo uncertainty, mức độ nghiêm trọng và độ phủ tương ứng.

Nếu chỉ cải thiện hoa/thường, dấu câu hoặc cách viết mà không giảm lỗi chữ/ý nghĩa, trình bày là normalization/readability. Nếu giảm WER nhưng tăng lỗi quyết định, không bật tự áp dụng cho biên bản. Nếu suggestion giảm thời gian sửa nhưng chưa đạt tiêu chí tự động, giữ tính năng hỗ trợ review vẫn là kết quả có ích.

**13. Đóng góp nghiên cứu phù hợp với project**

“Dùng LLM sửa Whisper” đã có nhiều nghiên cứu và sản phẩm. Đóng góp có thể kiểm chứng của project là đánh giá hiệu chỉnh có chọn lọc theo ngữ cảnh trên transcript họp tiếng Việt có nhiều người, gắn với DiCoW, đo cả lỗi mới và công review. Không tuyên bố thuật toán mới chỉ từ việc thêm prompt hoặc glossary.

Ba câu hỏi thí nghiệm bổ sung, tránh đổi tên các RQ hiện có trước khi cập nhật spec:

- EC1: Khoanh vùng + glossary giúp phục hồi lỗi chữ nào, so với normalization và viết lại toàn bộ?
- EC2: Xác minh audio giảm bao nhiêu sửa sai, với chi phí/latency và tỷ lệ chuyển người dùng nào?
- EC3: Khi context thiếu hoặc gây nhiễu, cơ chế giữ nguyên duy trì chất lượng ra sao, đặc biệt với tên, số, phủ định và cam kết?

Hướng nên triển khai đầu tiên là prototype offline tạo gợi ý patch cho thuật ngữ và tên riêng có ứng viên. Quyết định tích hợp tự động dựa vào đánh giá giữ riêng và mức lỗi quan trọng; giữ DiariZen + DiCoW cùng bản ASR gốc để đối chiếu và tái lập.
