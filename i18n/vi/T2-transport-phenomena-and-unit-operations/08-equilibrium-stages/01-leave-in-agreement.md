---
title: Hai dòng ra đồng ý với nhau
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/01-leave-in-agreement.md
source_hash: 18b595ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái áo ướt vào chậu. Bạn bóp nó, lật nó, rồi lại bóp. Một lúc sau, nước trong vải cũng đậm xà phòng như nước trong chậu. Từ lúc ấy, bạn bóp bao lâu tuỳ thích cũng không có gì thay đổi nữa. Vì sao nó dừng ở đó?

## Một bậc làm gì {#sec:eqs-what-a-stage-does}

Xà phòng đi cả hai chiều. Lúc đầu, trong vải có nhiều mà trong chậu không có gì, nên đi ra nhiều hơn quay về. Khi hai bên đậm xà phòng như nhau, ra bao nhiêu thì về bấy nhiêu. Đó là cân bằng của những người đi ở @sec:stw-who-crosses. Cái áo và cái chậu bây giờ *đồng ý* với nhau.

Rồi bạn tách chúng ra. Cái áo đi, mang theo phần nước của nó, còn lại thì ở trong chậu. Chỉ có thế. Bạn đã trộn hai thứ, chờ cho đến khi chúng đồng ý, rồi chia chúng ra.

::: definition def:eqs-equilibrium-stage (Bậc cân bằng) {lean="none: một định nghĩa"}
**Bậc cân bằng** là một cái hộp có hai dòng đi vào. Ở trong hộp, chúng chạm nhau cho đến khi không bên nào làm bên kia thay đổi nữa. Rồi chúng ra bằng hai lối. *Hai dòng đi ra cân bằng với nhau.* Hai dòng đi vào thì không cần như thế.
:::

::: figure fig:eqs-stage-in-four-machines {fig=t2-08-stage-in-four-machines width=1}
Cùng một cái hộp trong bốn bộ áo. Một cái nồi nơi hơi và chất lỏng chia tay, một mâm trong tháp, một cái phễu có hai chất lỏng không trộn vào nhau, và một cái chậu có vải.
:::

Cái hộp có nhiều bộ áo (@fig:eqs-stage-in-four-machines). Trong nồi, hai bên là chất lỏng và hơi của nó. Trên một mâm của tháp, hơi sủi qua một lớp chất lỏng. Trong phễu, hai chất lỏng được lắc rồi để lắng. Trong chậu là nước ở trong vải và nước ở ngoài vải. Chúng đồng ý với nhau về điều gì thì mỗi nơi mỗi khác. Cái hộp thì vẫn thế.

## Vào thế nào cũng được, ra thì nằm trên đường cong {#sec:eqs-in-and-out}

Hãy lấy hỗn hợp của hai chất lỏng, và gọi chất dễ bay hơi hơn là A. Viết $x$ cho phần mol của A trong chất lỏng và $y$ cho phần mol của A trong hơi. Trong cả chương này, $x$ và $y$ không có chỉ số đều là của A.

Nếu chất lỏng và hơi cân bằng với nhau thì biết $x$ là biết $y$. Thí nghiệm cho ta đường cong ấy, và mục sau sẽ vẽ nó. Vậy cặp *đi ra* khỏi một bậc luôn là một điểm trên đường cong này. Cặp *đi vào* thì nằm ở đâu cũng được (@fig:eqs-in-any-out-agree).

::: figure fig:eqs-in-any-out-agree {fig=t2-08-in-any-out-agree width=1}
Ba bậc nhận chất lỏng và hơi bằng nhau. Điểm rỗng là cặp đi vào, điểm đặc là cặp đi ra. Mỗi cặp dời đi cho đến khi nằm trên đường cong. Đường đi có độ dốc $-1$, vì chất lỏng mất bao nhiêu thì hơi được bấy nhiêu. Tính với $\alpha = 2{,}5$, con số của @sec:eqs-one-number.
:::

Với bậc nào thì hai câu hỏi cũng đủ, và chúng thuộc hai loại khác nhau.

1. *Cái gì vào thì ra.* Đây là phép cân bằng vật chất. Nó đúng cho mọi cái hộp trên đời.
2. *Cái gì ra thì đồng ý với nhau.* Đây là đường cong. Nó chỉ đúng cho một bậc, và nó đến từ một phép đo.

::: example ex:eqs-one-stage (Nửa này nửa kia, và đun sôi một nửa)
Nguyên liệu 100 mol có 50 mol A. Trong một bậc, 50 mol của nó thành hơi và 50 mol ở lại dạng lỏng. Trong mỗi bên có gì?

Cân bằng của A là $50 = 50x + 50y$, vậy $x + y = 1$. Với cặp này, đường cong là $y = 2{,}5x/(1 + 1{,}5x)$, như bạn sẽ thấy ở mục sau. Thay vào rồi nhân với $1 + 1{,}5x$:
$$ \qty{1.5}{}x^2 + 2x - 1 = 0, \qquad x = \frac{-2 + \sqrt{4 + 6}}{3} = \qty{0.387}{}, \qquad y = \qty{0.613}{} . $$

*Nhìn lại.* Hơi có 30,6 mol A và chất lỏng có 19,4 mol, cộng lại là 50. Tỉ số của A với B là 1,58 trong hơi và 0,632 trong chất lỏng. Số thứ nhất gấp 2,5 lần số thứ hai, đúng như phải thế. Một bậc đã biến 50 phần trăm thành 61 phần trăm. Chẳng nhiều lắm.
:::

## "Cho đến khi" là bao lâu? {#sec:eqs-how-long}

Một bậc không có thời gian ở trong. Nó nói hai bên đến đâu, chứ không nói bao giờ đến. Cái đồng hồ ở @sec:stw-clock mới nói bao giờ: một phân tử phải đi đến ranh giới, và thời gian tăng theo bình phương quãng đường. Vì thế một cỗ máy tốt làm cho quãng đường ngắn lại. Nó có nhiều bọt, có màng mỏng, có giọt nhỏ, hoặc có một bàn tay bóp vải.

Không cỗ máy nào chờ mãi. Vì thế một mâm thật làm được ít hơn một bậc lí tưởng, và Chương 9 đếm xem ít hơn bao nhiêu. Bậc lí tưởng là một *mô hình*. Nó có ích cũng như con dốc không ma sát có ích: nó cho biết điều tốt nhất mà một lần gặp có thể làm được.

::: figure fig:eqs-check-is-it-a-stage {fig=t2-08-check-is-it-a-stage width=1}
Cho câu hỏi thứ nhất. Hộp nào trong bốn hộp là một bậc?
:::

::: check chk:leave-in-agreement
1. Hãy nhìn bốn cái hộp trong @fig:eqs-check-is-it-a-stage. Ở những hộp nào thì hai dòng đi ra đồng ý với nhau?
2. Một cái áo giữ 1 L nước có 8 g xà phòng. Nó vào 3 L nước sạch, và khi ra nó lại mang theo 1 L. Trong áo còn bao nhiêu xà phòng?
3. "Bậc có chậu lớn hơn là bậc tốt hơn." Câu này đúng ở chỗ nào, và sai ở chỗ nào?
4. Có người lắc phễu có hai chất lỏng trong một giây rồi để lắng. Đó có phải là một bậc không?
:::
