# Báo Cáo Phân Tích Kết Quả Đánh Giá RAGAS (V1 vs V2)

Báo cáo này trình bày kết quả so sánh định lượng giữa hai phiên bản Prompt (V1 và V2) được thiết lập cho hệ thống RAG và phân tích nguyên nhân sự khác biệt về điểm số.

---

## 📊 Bảng So Sánh Kết Quả Đánh Giá RAGAS

Dữ liệu được trích xuất từ kết quả đánh giá thực tế trên tập câu hỏi kiểm thử (lưu tại `data/ragas_report.json`):

| Chỉ Số RAGAS | Phiên Bản V1 (Thân thiện, Ngắn gọn) | Phiên Bản V2 (Chuyên gia, Có cấu trúc) | Người Chiến Thắng | Nhận Xét |
|:---|:---:|:---:|:---:|:---|
| **Faithfulness** | **0.7714** | **0.8517** | **V2 (Thắng)** | V2 vượt trội và đạt mục tiêu $\ge 0.8$ của lab. |
| **Answer Relevancy** | **0.9358** | **0.8886** | **V1 (Thắng)** | V1 trả lời ngắn gọn nên tập trung đúng câu hỏi. |
| **Context Recall** | **1.0000** | **1.0000** | **Hòa** | Cả hai đều khai thác đầy đủ thông tin từ context. |
| **Context Precision** | **1.0000** | **1.0000** | **Hòa** | Retriever của hệ thống hoạt động ổn định và chính xác. |

---

## 🧠 Phân Tích Sự Khác Biệt Giữa Hai Phiên Bản Prompt

### 1. Định nghĩa Prompt
* **Prompt V1 (System Prompt):**
  > *"Bạn là trợ lý AI thân thiện. Trả lời câu hỏi một cách ngắn gọn, rõ ràng (2-4 câu) dựa trên context được cung cấp."*
* **Prompt V2 (System Prompt - Tối ưu):**
  > *"Bạn là chuyên gia AI giàu kinh nghiệm. Hãy đọc kỹ context, xác định các dữ liệu thực tế liên quan và trả lời câu hỏi một cách rõ ràng, có cấu trúc tốt (3-5 câu) và chuyên nghiệp."*

### 2. Tại sao Prompt V2 đạt điểm Faithfulness (Độ trung thực) cao hơn?
Điểm trung thực của Prompt V2 tăng đáng kể (từ **0.7714** lên **0.8517**) nhờ các điểm cải tiến sau trong câu lệnh:
* **Yêu cầu xác định dữ liệu thực tế:** Trong Prompt V2, câu lệnh *"xác định các dữ liệu thực tế liên quan"* ép mô hình LLM phải thực hiện một bước trích xuất thực tế ngầm từ context trước khi tổng hợp câu trả lời. Điều này hạn chế tối đa việc LLM tự suy diễn hoặc dùng kiến thức huấn luyện bên ngoài (hallucination).
* **Vai trò chuyên gia (Persona):** Đóng vai *"chuyên gia AI giàu kinh nghiệm"* giúp LLM áp dụng phong cách phản hồi chặt chẽ, thận trọng và mang tính chuyên môn cao, so với phong cách *"thân thiện"* ở V1 vốn dễ sinh ra các câu từ mang tính xã giao hoặc suy đoán mơ hồ ngoài context.
* **Cấu trúc rõ ràng:** Cụm từ *"trả lời một cách rõ ràng, có cấu trúc tốt"* giúp LLM sắp xếp ý tứ rành mạch, phản ánh trực tiếp và đầy đủ các luận điểm từ tài liệu tham khảo, từ đó giảm khả năng diễn đạt sai lệch thông tin gốc.

