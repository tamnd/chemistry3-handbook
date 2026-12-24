---
title: Ước lượng trước
source: content/S15-moles-and-equations/12-honest-numbers/04-estimate-first.md
source_hash: da922894
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi chữ số trên đời đều không giúp được gì khi bạn bấm nhầm phím. Máy tính đưa ra một đáp số sai cũng với mười chữ số như một đáp số đúng. Vậy bạn cần một con đường thứ hai đến đáp số, nhanh và không cần phím nào.

Bạn đã thấy nó trong mọi ví dụ của tập này, ở dòng "Kiểm tra bằng ước lượng". Bây giờ bạn học để tự làm.

## Một chữ số và một luỹ thừa của mười {#sec:sig-one-digit}

Hãy cắt mỗi con số còn một chữ số và một luỹ thừa của mười. Cứ rộng tay. 58,44 là khoảng 6 × 10, và 0,0117 là khoảng 1 × 10⁻².

::: figure fig:sig-one-digit-and-a-power {fig=s15-12-one-digit-and-a-power width=1}
Bốn con số của tập này, và những gì còn lại của chúng để ước lượng.
:::

Rồi bạn làm với các chữ số trước, với các luỹ thừa sau. Các chữ số là một phép tính nhẩm nhỏ. Với các luỹ thừa của mười, bạn cộng hoặc trừ số mũ, như đã làm trên đường thẳng ở Chương 1.

::: example ex:sig-estimate (Nhẩm số phân tử trong một giọt)
Một giọt nước có khối lượng 0,05 g. Trong đó có bao nhiêu phân tử?

**Bằng lời.** Chia khối lượng cho khối lượng của một mol. Nhân với số hạt trong một mol.

**Tính nhẩm.** Một mol nước có 18 g. Đó là bao nhiêu giọt? 18 g chia cho 0,05 g là 360, và ta lấy 400. Vậy một giọt là một phần 400 của một mol. 6 × 10²³ chia cho 400 là 1,5 × 10²¹.

**Bằng máy tính.**
$$ \frac{\qty{0.05}{g}}{\qty{18.02}{g/mol}} \times \qty{6.02e23}{}\ \text{cho mỗi mol} = \qty{1.67e21}{}. $$

**Hai số có khớp không?** Cả hai đều có luỹ thừa 10²¹, và 1,5 gần 1,67. Vậy phép tính đúng về độ lớn. Giọt nước cân được 0,05 g, có một chữ số. Vì thế câu trả lời trung thực là 2 × 10²¹ phân tử, và với một trăm giọt thì bạn được viết 1,67 × 10²¹.
:::

Một ước lượng không cần phải tốt. Nó cần có độ lớn đúng. Khi nó lệch gấp hai lần thì chẳng có gì sai. Khi nó lệch gấp một trăm lần thì một trong hai con đường có lỗi.

## Điều gì phải đúng? {#sec:sig-find-the-impossible}

Còn có một cách kiểm tra nhanh hơn nữa. Hãy hỏi đáp số không bao giờ có thể là gì.

::: figure fig:sig-find-the-impossible {fig=s15-12-find-the-impossible width=1}
Bốn đáp số trong một bài kiểm tra. Hai trong số đó không thể xảy ra, và bạn không cần máy tính để tìm ra chúng.
:::

- Một giọt chứa nhiều phân tử, nên số phân tử phải lớn. 1,7 × 10⁻²¹ là chưa đến một phân tử. Có người đã viết thừa một dấu trừ ở luỹ thừa của mười.
- Một phản ứng cho nhiều nhất bằng điều phương trình hứa. Hiệu suất 140 phần trăm nghĩa là sản phẩm còn ướt hoặc không tinh khiết, hoặc phép tính sai. Không có nguyên tử nào được tạo thêm.
- 10,0 g muối ăn là chưa đến một mol, vì một mol có 58 g. Vậy 0,171 mol có thể đúng.
- Một lít nước có 1000 g, và một mol có 18 g. Vậy có nhiều hơn 10 mol và ít hơn 100 mol, và 55,5 mol có thể đúng.

Với mỗi loại phép tính trong tập này, bạn đều hỏi được một câu như thế. Khối lượng sau có nhiều hơn khối lượng trước không? Phần trăm của một phần có lớn hơn 100 không? Dung dịch có đậm đặc hơn khi cho thêm nước không?

## Năm phép tính, hai cách {#sec:sig-estimate-beside-sum}

@fig:sig-estimate-beside-sum có năm phép tính của tập này. Hãy lấy một tờ giấy che cột bên phải, và ước lượng trước.

::: figure fig:sig-estimate-beside-sum {fig=s15-12-estimate-beside-sum width=1}
Năm phép tính, mỗi phép có ước lượng của nó và kết quả của máy tính.
:::

Không ước lượng nào đúng hẳn, và không ước lượng nào lệch xa. Bạn chỉ cần chúng như thế.

## Vẫn giọt nước ấy, nhìn theo ba cách {#sec:sig-three-views}

Đằng sau một con số có một sự vật. @fig:sig-three-views-drop cho thấy một giọt nước mà bạn nhìn thấy, những phân tử mà bạn không nhìn thấy, và dòng chữ nối hai điều ấy.

::: figure fig:sig-three-views-drop {fig=s15-12-three-views-drop width=1}
Một giọt nước trên cân, vài phân tử của nó, và ước lượng viết bằng kí hiệu. Các phân tử vẽ to hơn thật nhiều triệu lần, và ít hơn thật rất nhiều.
:::

**Điều bạn thấy.** Một giọt nước trong cốc, và số 0,05 trên màn hình.

**Điều các hạt là.** Khoảng 1,7 × 10²¹ phân tử nước, phân tử nào cũng giống nhau.

**Điều kí hiệu nói.** $N = \dfrac{m}{M}\,N_\mathrm{A}$. Con số yếu nhất ở đây là khối lượng.

::: check chk:estimate-first
1. Trong @fig:sig-check-estimate, phím nào đã bị bấm nhầm? Hãy tìm ra bằng một ước lượng.
2. Hãy ước lượng số mol trong 1,0 kg sắt, mỗi mol 55,85 g.
3. Một học sinh tính ra rằng trong một ổ bánh mì có 3 × 10⁴ g carbon. Bạn hỏi điều gì trước tiên?
:::

::: figure fig:sig-check-estimate {fig=s15-12-check-estimate width=0.95}
Một phép tính trên giấy và màn hình của máy tính, cho câu hỏi thứ nhất.
:::
