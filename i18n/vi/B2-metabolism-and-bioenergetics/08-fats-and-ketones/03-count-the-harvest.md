---
title: Đếm phần thu hoạch
source: content/B2-metabolism-and-bioenergetics/08-fats-and-ketones/03-count-the-harvest.md
source_hash: 6d44a49a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bảy nhát cắt cho tám mảnh {#sec:ket-seven-cuts}

Bạn đã ghi gì cho mạch 16 nguyên tử carbon? Nếu là 8 thì cũng nhiều người nghĩ như bạn, và con số ấy thừa một. *Nhát cắt cuối làm ra hai mảnh cùng lúc.* Một thanh sô cô la có tám hàng vỡ thành tám hàng sau bảy lần bẻ. Vậy palmitic acid cần 7 lượt và cho 8 nhóm acetyl.

::: figure fig:ket-harvest {fig=b2-08-harvest-of-palmitate width=1}
Phần thu hoạch từ một palmitic acid. Bảy nhát cắt làm đầy bảy khay vuông và bảy khay tròn. Tám nhóm acetyl vào cái vòng của Chương 7.
:::

Bây giờ các khay trở thành ATP. Chuyện đó xảy ra thế nào thì Chương 10 và 11 sẽ kể. Cho đến lúc ấy, chúng ta tạm vay hai con số đo được: *một khay tròn, NADH, đáng giá 2,5 ATP, còn một khay vuông, $\ce{FADH2}$, đáng giá 1,5* [@wikipediabetaoxidation2026].

Với hai số ấy, một lượt cho $2{,}5 + 1{,}5 = 4$ ATP. Trong cái vòng, một nhóm acetyl cho ba khay tròn, một khay vuông và một GTP. Tức là $7{,}5 + 1{,}5 + 1 = 10$ ATP.

::: example ex:ket-palmitate (Hoá đơn đầy đủ của một mạch)
Một tế bào được bao nhiêu ATP từ một palmitic acid?

*Các lượt:* $7 \times 4 = 28$.

*Các nhóm acetyl:* $8 \times 10 = 80$.

*Tay cầm lúc đầu:* −2.

*Cộng lại:* $80 + 28 - 2 = 106$ ATP.

*Các electron có khớp không?* Các lượt làm đầy 14 khay, mỗi khay hai electron, tức là 28. Tám nhóm acetyl có mỗi nhóm 8 electron, tức là 64. Cộng lại là 92, đúng bằng số chúng ta đã đếm ở @sec:ket-electrons.
:::

Hãy làm lại một lần với các chữ. Một mạch có số nguyên tử carbon $n$ chẵn cho $n/2$ nhóm acetyl và có $n/2 - 1$ lượt.

$$ \mathrm{ATP} = 10 \times \frac{n}{2} + 4 \times \left(\frac{n}{2} - 1\right) - 2 = 7n - 6 $$ {#eq:ket-atp-of-a-chain}

Thêm mỗi cặp $\ce{CH2}$ thì thêm 14 ATP. Đó là một đường thẳng (@fig:ket-atp-length).

::: figure fig:ket-atp-length {fig=b2-08-atp-against-length width=1}
Số ATP cho một phân tử theo chiều dài của mạch. Tính ra bằng @eq:ket-atp-of-a-chain cho các mạch chẵn từ 4 đến 24.
:::

Đừng coi con số nào ở đây là chính xác. Hai giá trị của các khay đến từ phép đo, và sách cũ hơn dùng 3 và 2. Với hai số ấy, palmitic acid có 129. Và một ti thể thật thì hơi rò.

## Cho mỗi gam, và cho mỗi hơi thở {#sec:ket-per-gram}

::: example ex:ket-per-gram (Nhiên liệu nào tốt hơn?)
Hãy so sánh palmitic acid với glucose, trước hết cho một gam rồi cho một phân tử $\ce{O2}$. Glucose cho 30 đến 32 ATP.

*Cho một gam:* một mol palmitic acid nặng 256,4 g, nên một gam cho $106/256{,}4 = 0{,}413$ mol ATP. Với glucose thì từ $30/180{,}2 = 0{,}167$ đến $32/180{,}2 = 0{,}178$ mol. Chất béo cho gấp 2,3 đến 2,5 lần.

*Cho một $\ce{O2}$:* palmitic acid cần 23, và $106/23 = 4{,}6$. Glucose cần 6, và $30/6 = 5{,}0$ đến $32/6 = 5{,}3$. Ở đây *đường* dẫn trước, hơn 8 đến 16 phần trăm.

*Điều này có nghĩa là:* không có thứ nhiên liệu nào tự nó là tốt nhất. Nếu bạn phải mang theo cái kho thì hãy lấy chất béo. Nếu thứ bạn thiếu là oxygen thì hãy lấy đường.
:::

Vì sao ở đây đường dẫn trước? Một phần lí do là khay vuông. Với glucose, 2 trong 12 khay là khay vuông, còn với palmitic acid là 15 trong 46.

::: example ex:ket-rq (Hơi thở nói gì?)
Khi palmitic acid cháy, mỗi $\ce{O2}$ đi vào thì có bao nhiêu $\ce{CO2}$ đi ra?

Từ $\ce{C16H32O2 + 23 O2 -> 16 CO2 + 16 H2O}$ ta được $16/23 = 0{,}70$.

Với đường là 6/6 = 1,00. Bạn đã biết hai con số ấy từ @eq:nut-rq. *Bây giờ bạn thấy được 0,70 từ đâu ra.* Một $\ce{CH2}$ cần oxygen cho nguyên tử carbon và cho hai H của nó, mà các H thì không đi ra ở dạng khí.
:::

## Mạch gập và mạch lẻ {#sec:ket-odd-and-bent}

Dầu ở thể lỏng vì nhiều mạch của nó có một C=C và một chỗ gập. Điều này có gây cản trở không?

Hãy lấy oleic acid. Nó có 18 nguyên tử carbon, và liên kết đôi của nó nằm giữa C9 và C10. Liên kết ấy là *cis*, nên mạch bị gập.

::: figure fig:ket-bent-chain {fig=b2-08-bent-chain interactive=problem-mixed-chain width=1}
Oleic acid trên tay cầm của nó. Ba lượt trôi qua như thường. Rồi liên kết đôi đứng sai chỗ, và một enzyme dời nó đi. Trên màn hình, bạn có thể đặt liên kết đôi ở một chỗ khác.
:::

Ba lượt lấy đi sáu nguyên tử carbon. Liên kết đôi trước đây bắt đầu ở C9 thì bây giờ bắt đầu ở C3. Động tác 1 phải làm một liên kết đôi giữa C2 và C3, mà ở đó không còn chỗ. Một enzyme giúp, và nó chỉ làm một việc: dời liên kết đôi sang C2 và biến nó thành *trans*. Đó chính là phân tử mà động tác 1 lẽ ra đã làm ra. *Vì thế động tác 1 bị bỏ qua, và cùng với nó mất một khay vuông.*

Hoá đơn cho một mạch thẳng 18 carbon là $7 \times 18 - 6 = 120$. Oleic acid cho $120 - 1{,}5 = 118{,}5$ ATP. Ở đây tế bào không đánh mất gì cả. Hai electron ấy chưa bao giờ có trong phân tử, vì một C=C bớt đi hai H.

Nếu liên kết đôi bắt đầu ở một nguyên tử carbon *chẵn* thì sao? Khi ấy cuối cùng nó đến C4, bên cạnh liên kết đôi mới mà động tác 1 làm ở C2. Bây giờ cần thêm một enzyme thứ hai, và enzyme này tiêu hai electron của NADPH. Việc đó tốn khoảng 2,5 ATP chứ không phải 1,5 [@wikipediabetaoxidation2026].

Còn các mạch lẻ? Ở người chúng hiếm. Trong mỡ và sữa của bò và cừu thì có nhiều hơn [@wikipediabetaoxidation2026]. Chúng đi như thường cho đến khi còn lại *ba* nguyên tử carbon. Mảnh cuối này, propionyl coenzyme A, không còn gì để cắt. Nó thu vào một $\ce{CO2}$, tốn một ATP, và trở thành succinyl coenzyme A. Bạn biết chất này: nó là một trạm của chu trình citric acid. Hãy nhớ điều đó cho @sec:ket-count-carbon.

::: check chk:ket-harvest
@fig:ket-check-harvest là một hoá đơn cho mạch 14 nguyên tử carbon. Ai đó đã viết nó trong lúc vội.

1. Dòng nào sai, và vì sao ở đây lại dễ sai đến thế?
2. Tổng đúng là bao nhiêu?
3. Hãy thử lại tổng của bạn bằng các electron. Phân tử này cần 20 phân tử $\ce{O2}$.
:::

::: figure fig:ket-check-harvest {fig=b2-08-check-harvest width=1}
Cho @chk:ket-harvest. Một hoá đơn có một chỗ sai.
:::
