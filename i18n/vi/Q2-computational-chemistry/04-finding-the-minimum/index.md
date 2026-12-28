---
title: Đi tìm cực tiểu
source: content/Q2-computational-chemistry/04-finding-the-minimum/index.md
source_hash: "54e96c69"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:min-opening {fig=q2-04-opening-hill-in-fog width=1}
Một sườn núi trong đêm, giữa sương mù. Ngọn đèn soi được một mét đất, và đâu đó bên dưới có một ngôi làng.
:::

Hãy hình dung một cô gái đi bộ trên núi vào ban đêm. Sương dày đặc, và ngọn đèn của cô chỉ soi được một mét đất. Ngôi làng nơi cô ngủ nằm ở chỗ thấp nhất của cả vùng. Trên một ngọn núi thật, cô sẽ ngồi xuống, chờ trời sáng và gọi người đến giúp. Trong một câu chuyện thì cô được phép đi. **Cô tìm ra ngôi làng bằng cách nào, và làm sao sáng hôm sau cô biết là mình đã đến đúng chỗ?**

Cô cảm nhận được hai điều. Một là cô đang đứng cao bao nhiêu, vì cô mang theo một dụng cụ đo độ cao. Hai là mặt đất dưới giày cô nghiêng thế nào. Cô không nhìn thấy thung lũng, và cô không biết sau ngọn đồi có một thung lũng thứ hai hay không.

Một chương trình đi tìm hình dạng của một phân tử cũng ở đúng vào cảnh ấy. Nó có các hạt nhân đặt ở đâu đó, và nó tính được năng lượng tại đó cùng lực đẩy lên từng hạt nhân. Thế là hết. Nó không có bản đồ. Bức tranh một mặt có thung lũng và đèo mà bạn đã biết từ tập O3 là do những người đã tính mười nghìn điểm vẽ ra. Chương trình thì xoay xở với mười hay hai mươi điểm.

::: figure fig:min-three-views {fig=q2-04-three-views-forces width=1}
Một phân tử nước bị uốn, qua ba góc nhìn. Bạn thấy một mô hình bị bóp lại trong tay, và bạn cảm thấy nó đẩy trả. Mỗi nguyên tử có một mũi tên. Còn chương trình thì in ra chín con số.
:::

@fig:min-three-views cho thấy ngọn đèn soi được những gì. Một phân tử ở sai hình dạng thì đẩy, như một cái lò xo đẩy ngón tay bạn. Lực đẩy cho bạn biết từng nguyên tử nên đi về phía nào. Đi bao xa thì nó không nói, và khoảng trống nhỏ ấy là cả chương này.

## Mục tiêu

Học xong chương này, bạn có thể:

- tự tay bước một bước xuống dốc từ một độ dốc in sẵn;
- nói được vì sao bước cố định thì chậm trong một thung lũng hẹp, và vì sao bước dài hơn lại nhảy qua nhảy lại;
- nói được độ cong bổ sung điều gì, và một chương trình học được nó từ chính các bước của mình ra sao;
- chọn những toạ độ làm cho đường đi ngắn lại;
- kiểm tra xem điểm kết thúc có phải là một cực tiểu không, và lay một phân tử ra khỏi sống núi;
- nói được một cấu trúc thuộc về điểm xuất phát nào và phương pháp nào, và các độ dài liên kết của nó sai bao nhiêu.

## Bạn đã sẵn sàng chưa?

1. Một hàm của hai số có cả hai độ dốc bằng không ở một chỗ nào đó. Ngoài đỉnh đồi ra, chỗ ấy có thể thuộc hai loại nào?
2. Vectơ riêng của một bảng số đối xứng là gì, và một bảng có chín hàng thì có bao nhiêu vectơ riêng?
3. Một chương trình khớp một đường cong vào các điểm và kết thúc trong một thung lũng sai. Người dùng đã làm sai điều gì, và điều gì giúp được?
4. Độ cao của một mặt thế năng đếm cái gì?

Đáp án như sau. Câu 1: đáy của một cái bát, hoặc một con đèo (@thm:var-bowl-or-pass). Câu 2: đó là một hướng mà bảng số chỉ làm cho dài ra hay ngắn lại, và có chín hướng như thế (@def:eig-value, @thm:eig-spectral). Câu 3: chỉ có một điểm xuất phát, và mười điểm xuất phát thì giúp được (@sec:cur-ten-starts). Câu 4: độ cao là năng lượng khi các nguyên tử đứng yên (@def:dyn-surface). Nếu đáp án đầu còn mới với bạn, hãy đọc phần cuối Chương 6 của tập F1 rồi mới đi tiếp. Chương này đứng trên phần ấy.

## Dự đoán

Bạn đưa cho chương trình một phân tử nước bị sai: H, O và H nằm trên một đường thẳng. Rồi bạn để nó đi tìm hình dạng tốt nhất. Kết quả là gì?

- A: một phân tử gập, như trong mọi cuốn sách;
- B: một phân tử thẳng;
- C: một thông báo lỗi.

Hãy viết ra chữ cái bạn chọn và một lí do. @sec:min-straight-water có câu trả lời.
