---
title: Câu hỏi trước, phép tính sau
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/index.md
source_hash: "3955be79"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pln-opening {fig=q2-01-opening-one-line-of-output width=1}
Một dòng kết quả, và bảy ô chưa ai điền. Hãy che trang sách lại và nói xem bạn sẽ viết gì vào từng ô.
:::

Bạn có một cô bạn làm việc ở thành phố khác. Một tối nọ, cô gửi cho bạn một tin nhắn chép lại một dòng từ máy tính của cô: "nước, −76,02677". Bên dưới là câu hỏi: "Thế này có tốt không?"

Bạn muốn giúp cô, nên bạn tìm thứ gì đó để so. Bạn biết phân tử nước có độ dài liên kết và có góc, biết nước sôi ở 100 °C, biết nước đá nổi. Chẳng có con số nào trong đó gần −76 cả. Bạn có thể bảo cô rằng con số ấy âm. **Bạn phải hỏi cô những gì thì mới trả lời được?**

Hãy lấy bút chì và viết ra các câu hỏi của bạn. Phần lớn mọi người tìm được ba hay bốn câu. Có ít nhất bảy câu, và @fig:pln-opening dành cho mỗi câu một ô. Phân tử nào, nước trong cốc hay một phân tử? Ở hình dạng nào? Tính bằng phương pháp nào, và với những hàm nào? Đơn vị gì, và ở nhiệt độ nào? Câu cuối cùng là câu hay bị quên nhất: *bạn cần nó để làm gì?*

Con số ấy không phải câu đố. Một chương trình làm ra nó trong khoảng một giây, và nó đúng đến chữ số cuối cùng. Chương này nói về một sự thật lạ lùng: một con số có thể đúng đến chữ số cuối cùng mà vẫn không trả lời điều gì.

::: figure fig:pln-three-views {fig=q2-01-three-views-ethanol width=1}
Ethanol qua ba góc nhìn. Bạn thấy một chất lỏng trong suốt trong cốc. Các phân tử trong đó chạm nhau, đẩy nhau và xoay suốt ngày đêm. Còn tệp đầu vào của một chương trình thì có chín nguyên tử, mỗi nguyên tử ba con số.
:::

Phân tử của chương này là ethanol, một chất lỏng dễ bắt lửa [@cameoethanol2026]. Nó xuất hiện ba lần trong @fig:pln-three-views. Từ cái cốc bên trái đến chín dòng chữ bên phải là một quãng đường dài, và dọc đường có những thứ bị rơi mất. Chương trình chỉ thấy phía bên phải. Ai gõ chín dòng ấy là đã quyết định rất nhiều điều, phần lớn mà không hề để ý.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được năng lượng toàn phần đếm những gì, tính từ số không nào, và vì sao đứng một mình thì nó vô dụng;
- biến một câu hỏi hoá học thành hiệu của hai phép tính;
- nói được câu hỏi thuộc về pha nào, hình dạng nào, nhiệt độ nào, và phép tính thuộc về những thứ nào;
- nói được sai số lớn đến đâu thì câu trả lời đổi;
- viết một kế hoạch dài một trang, có một phép thử đã biết đáp án và một quy tắc để dừng.

## Bạn đã sẵn sàng chưa?

1. Mặt thế năng là gì, và một điểm trên đó ứng với cái gì?
2. Một chương trình báo rằng phép tính Hartree-Fock đã hội tụ. Cái gì đã đứng yên, và cái gì vẫn còn thiếu?
3. $\Delta G^\circ$ của một phản ứng tăng thêm 5,7 kJ/mol ở 25 °C. Hằng số cân bằng thay đổi ra sao?
4. Một thư mục có một bảng số, và không ai biết các con số ấy từ đâu ra. Thư mục thiếu cái gì?

Đáp án như sau. Câu 1: mỗi điểm ứng với một cách sắp xếp các hạt nhân, và độ cao của điểm là năng lượng khi các hạt nhân được giữ yên (@def:dyn-surface). Câu 2: các orbital và lực đẩy giữa chúng đã đứng yên, còn cách các electron tránh nhau thì vẫn thiếu (@sec:scf-never). Câu 3: hằng số nhỏ đi mười lần (@eq:ext-factor). Câu 4: thư mục thiếu con đường mà các con số đã đi, từ tệp đầu tiên đến chữ số cuối cùng (@def:onc-provenance). Nếu đáp án thứ ba còn mới với bạn, hãy đọc @sec:ext-factor trước, vì @sec:pln-factor dựa vào đó.

## Dự đoán

Hai hình dạng của một phân tử nhỏ chênh nhau 4 kJ/mol. Với một câu hỏi hoá học thì đây là cỡ thường gặp, và ở nhiệt độ phòng, 4 kJ/mol khiến hình dạng này có mặt nhiều gấp năm lần hình dạng kia. Vậy 4 kJ/mol ấy bằng bao nhiêu phần năng lượng toàn phần của một phân tử nước?

- A: khoảng một phần mười;
- B: khoảng một phần nghìn;
- C: chưa đến một phần mười nghìn.

Hãy viết ra chữ cái bạn chọn và một lí do. @ex:pln-how-large có đáp án.
