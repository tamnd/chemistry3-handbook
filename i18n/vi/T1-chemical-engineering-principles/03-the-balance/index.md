---
title: Phép cân bằng
source: content/T1-chemical-engineering-principles/03-the-balance/index.md
source_hash: 6acf4c0e
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mbl-opening-two-weighings {fig=t1-03-opening-two-weighings width=1}
Một ổ bánh mì trên cùng một cái cân nhà bếp, buổi tối và buổi sáng. Chưa ai ăn miếng nào. Các con số là số tròn do chúng tôi đặt ra.
:::

Bạn mua một ổ bánh mì và đặt lên cân nhà bếp. Nó nặng 700 g. Sáng hôm sau bạn lại đặt lên cân, và nó nặng 660 g (@fig:mbl-opening-two-weighings). Chưa ai ăn miếng nào. Trên bàn không có vụn bánh, còn con mèo thì ở ngoài cả đêm. Ai đã lấy mất 40 g?

Có lẽ bạn đã có câu trả lời: "bánh bị khô đi". Nói thế không sai, nhưng chưa phải là một phép cân bằng. Bây giờ 40 g ấy ở đâu? Bạn có tìm được không? Và nếu có người bảo rằng chúng mất hẳn rồi, bạn chứng minh cho người ấy bằng cách nào?

Sáng nào người làm việc trong nhà máy cũng hỏi đúng câu ấy, chỉ là với những con số lớn hơn. Chừng này tấn đã vào cổng, chừng kia tấn đã ra. Nếu hai số không khớp thì hoặc có thứ bị lấy cắp, bị đổ, bị quên, hoặc một cái cân sai. Người ấy chỉ có một dụng cụ cho việc này. Nó viết gọn trong một dòng, và không bao giờ phải sửa.

::: figure fig:mbl-three-views-drying {fig=t1-03-three-views-drying width=1}
Một ổ bánh đang khô, nhìn theo ba cách: điều bạn thấy, điều các phân tử làm, và điều ghi trong phép cân bằng.
:::

Bạn đã biết gần hết dụng cụ ấy. Ở Chương 1 bạn vẽ một đường khép kín và gọi tên từng mũi tên cắt nó. Ở Chương 2 mỗi mũi tên có thêm một con số và một cơ sở. Bây giờ đường bao có câu của nó: *cái gì đã vào thì hoặc đi ra, hoặc ở lại bên trong* (@fig:mbl-three-views-drying). Phần còn lại của chương là nghệ thuật dùng câu ấy mà không bị lạc.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phép cân bằng của một cái hộp, cho toàn bộ khối lượng và cho từng chất;
- nói được khi nào lượng chứa trong hộp không đổi, và từ đó suy ra điều gì;
- giải một bài toán theo sáu bước, bắt đầu bằng một bản vẽ;
- đếm xem còn bao nhiêu số tự do, và nói "một đáp số", "thiếu một con số" hay "thừa số liệu" trước khi tính;
- vẽ đường bao quanh một hộp, quanh hai hộp hoặc quanh cả nhà máy, và chọn đường nào mở ra được trước;
- nói được một phép cân bằng không khớp có thể có nghĩa gì.

## Bạn đã sẵn sàng chưa?

1. Hai số cộng lại bằng 100. Số thứ nhất gấp ba lần số thứ hai. Đó là hai số nào?
2. 200 kg nước mía có 15 phần trăm đường. Trong đó có bao nhiêu đường?
3. Bạn vẽ một đường khép kín quanh cặp sách của mình, từ sáng thứ hai đến tối thứ hai. Hãy kể ba thứ cắt đường ấy.

Sau đây là câu trả lời. Ở câu 1 là 75 và 25. Nếu gọi hai số là $x$ và $y$, bạn có hai phương trình: $x + y = 100$ và $x = 3y$. Ở câu 2 là 30 kg. Ở câu 3 có thể là bữa trưa, một quyển sách, một lá thư gửi bố mẹ, và nước trong bình của bạn trên đường đi ra. Chương 3 của Tập F1 nói về phương trình có hai ẩn. Chương 1 của tập này nói về đường bao, còn Chương 2 nói về cơ sở tính toán.

> **Hai phương trình, hai ẩn.** Lấy $x + y = 100$ và $0{,}2x + 0{,}6y = 30$. Phương trình thứ nhất cho biết $x = 100 - y$. Thay vào phương trình thứ hai: $0{,}2\,(100 - y) + 0{,}6y = 30$. Vậy $20 + 0{,}4y = 30$, và $y = 25$. Khi đó $x = 75$. Hãy thử lại cả hai trong phương trình bạn dùng sau cùng: $15 + 15 = 30$. Đúng rồi.

> **Khối lượng được bảo toàn.** Khi giấy cháy trong một bình kín ở phòng thí nghiệm, cái bình nặng như nhau trước và sau. Chưa có cái cân nào từng thấy khối lượng tự sinh ra hay biến mất trong một biến đổi hoá học. Chương 5 của Tập S9 kể người ta đã tìm ra điều này như thế nào. Ở đây bạn chỉ cần dùng nó.

## Dự đoán

1000 kg nước mía có 15 phần trăm đường. Nước mía được đun cô lại đến khi có 65 phần trăm đường, và không mất chút đường nào. Còn lại bao nhiêu si-rô: khoảng 850 kg, khoảng 500 kg hay khoảng 230 kg? Hãy ghi câu trả lời và một lí do. Lời giải ở @ex:mbl-syrup.
