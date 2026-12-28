---
title: Bao nhiêu hàm thì đủ?
source: content/Q2-computational-chemistry/03-how-many-functions/index.md
source_hash: "b277492b"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:bas-opening {fig=q2-03-opening-cup-from-squares width=1}
Một cái tách trong bốn bức hình, ghép từ 7, 24, 58 và 115 ô vuông. Dưới mỗi hình là năng lượng và moment lưỡng cực của một phân tử nước, tính với đúng ngần ấy hàm. Phương pháp là HF, các bộ hàm là STO-3G, cc-pVDZ, cc-pVTZ và cc-pVQZ. Chúng tôi tự tính.
:::

Một bức ảnh chụp cái tách được cắt thành 7 ô vuông, mỗi ô nhận một sắc xám. Bạn có biết đó là một cái tách không? Với 24 ô thì có lẽ. Với 58 ô thì bạn chắc chắn. Trên tách còn có một chữ. **Từ bao nhiêu ô trở đi thì bạn đọc được chữ ấy?**

Bạn không đọc được nó trong bức nào của @fig:bas-opening. Và đó không phải vì bức cuối cùng tồi. Nếu câu hỏi là "tách hay đĩa?" thì nó đủ tốt. Nếu câu hỏi là "chữ gì?" thì không. Một bức hình tự nó không tốt cũng không tồi. Nó đủ tốt *cho một câu hỏi*.

Một phân tử trong máy tính cũng là một bức hình ghép từ nhiều mảnh. Các mảnh là những hàm quanh các nguyên tử, và số hàm nằm sau dấu gạch chéo trong tên của phương pháp. Dưới bốn bức hình, bạn thấy hai kết quả cho nước. Năng lượng đi xuống ở mỗi bước, và có vẻ sắp đứng yên. Moment lưỡng cực thì làm chuyện khác.

::: figure fig:bas-three-views {fig=q2-03-three-views-water width=1}
Nước qua ba góc nhìn. Bạn thấy một giọt nước. Nó gồm những phân tử có ba nguyên tử. Và trong máy tính, một cặp electron của một phân tử như thế là một tổng của những hàm đặt trên các nguyên tử.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm các hàm của một phân tử trong năm bộ hàm có tên;
- nói được mỗi chữ, mỗi số và mỗi ngôi sao trong tên một bộ hàm thêm vào cái gì;
- nói được một ion, một moment lưỡng cực hay một cặp phân tử cần những hàm nào;
- dùng một bảng nhỏ để chỉ ra rằng một bộ hàm đủ lớn cho câu hỏi của bạn;
- tìm ra phần năng lượng mà hai phân tử vay của nhau, và trừ nó đi;
- lấy hai bậc của một cái thang và ước lượng xem thang kết thúc ở đâu.

## Bạn đã sẵn sàng chưa?

1. Bạn trộn hai hàm cho trước và tìm cách trộn tốt nhất. "Tốt nhất" nghĩa là gì, và cách trộn tốt nhất có thể cho năng lượng quá thấp không?
2. Bạn thêm một hàm thứ ba vào hai hàm ấy. Năng lượng tốt nhất có thể đi lên không?
3. Vì sao các chương trình dùng đường cong hình chuông mà không dùng các hàm của nguyên tử hydrogen?
4. Trong "MP2/cc-pVTZ", phần nào nói về các electron, và phần nào nói về các hàm?

Đáp án như sau. Câu 1: cách trộn tốt nhất có năng lượng thấp nhất, và năng lượng ấy không bao giờ nằm dưới năng lượng đúng (@law:gue-variational). Câu 2: nó không thể đi lên, vì cách trộn cũ vẫn được phép (@thm:gue-more-functions). Câu 3: tích của hai đường cong hình chuông trên hai nguyên tử lại là một đường cong hình chuông, nhờ thế tích phân nào cũng có một công thức ngắn (@sec:scf-three-bells). Câu 4: MP2 nói các electron cảm nhận nhau ra sao, còn cc-pVTZ là tên của các hàm (@def:lev-level). Nếu đáp án câu 2 còn mới với bạn, hãy đọc @sec:gue-more-functions trước.

## Dự đoán

Bạn tính nước với 7 hàm, rồi với 13, 18, 24, 58 và 115. Năng lượng hạ xuống ở mỗi bước. Moment lưỡng cực thì làm gì?

- A: nó tăng ở mỗi bước;
- B: nó giảm ở mỗi bước;
- C: nó lên rồi xuống trước khi đứng yên.

Và nó đứng yên ở đâu: ở giá trị đo được là 1,855 D, hay ở một chỗ khác? Hãy viết ra chữ cái bạn chọn và con số bạn đoán. @sec:bas-ladder-dipole có câu trả lời.
