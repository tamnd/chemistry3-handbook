---
title: Một ion kim loại đi vòng tròn
source: content/P4-chemical-kinetics/11-helpers/03-a-metal-ion-in-a-circle.md
source_hash: 548dfe2b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một số chất giúp việc không chỉ ngồi bên cạnh một phân tử. Chúng *thay đổi*, rồi thay đổi ngược trở lại.

Sắt làm được điều đó. Một ion sắt có ba điện tích, $\ce{Fe^{3+}}$, có thể lấy một electron từ một chất nào đó và thành $\ce{Fe^{2+}}$. Rồi nó có thể đưa electron ấy cho một chất khác, và nó lại là $\ce{Fe^{3+}}$. Nó giống như con đò giữa hai bờ. Những người muốn sang sông không phải bơi, và lúc cuối con đò vẫn ở đó cho những người tiếp theo.

## Vì sao cần một con đò {#sec:hel-boat}

Đây là một con đò có thật. Ion iodide có thể cho electron, còn ion persulfate $\ce{S2O8^{2-}}$ rất muốn có chúng:
$$ \ce{S2O8^{2-} + 2I- -> 2SO4^{2-} + I2}. $$
Bản đồ năng lượng tự do nói "có", và nói thật to. Nhưng cả hai đều âm. Chúng đẩy nhau ra trước khi kịp chạm vào nhau, và phản ứng cứ từ từ. Cho vào một chút muối sắt, và nó chạy nhanh hơn nhiều:
$$ \ce{2Fe^{3+} + 2I- -> 2Fe^{2+} + I2} $$
$$ \ce{2Fe^{2+} + S2O8^{2-} -> 2Fe^{3+} + 2SO4^{2-}} $$
Bây giờ ở mỗi bước, một dấu cộng gặp một dấu trừ. Không bước nào phải đưa hai điện tích cùng dấu lại gần nhau. Hãy cộng hai dòng: sắt triệt tiêu, và còn lại phương trình đầu tiên.

(Hai dòng ấy chưa phải là những giai đoạn nhỏ nhất. Mỗi dòng có nhiều hơn một lần gặp, và một ion persulfate nhận một electron thì vỡ thành một ion sulfate và một gốc tự do. Vòng tròn của sắt vẫn như thế.)

## Vòng tròn có khép kín không? {#sec:hel-does-it-close}

Người ta đề xuất những vòng tròn suốt ngày, trong các bài báo và trong các kì thi. Trước khi tin một vòng tròn, hãy đếm. @fig:hel-circle-must-close có ba điều cần đếm.

::: figure fig:hel-circle-must-close {fig=p4-11-circle-must-close width=1}
Ba phép thử cho một vòng tròn. Các electron đã lên thì phải xuống. Lúc cuối kim loại phải là đúng cái nó là lúc đầu. Tổng của mọi giai đoạn phải là phương trình mà bạn muốn. Cột thứ ba là vòng tròn tự đặt ra của mục này.
:::

Một vòng tròn không khép kín không phải là một lỗi nhỏ. Nếu kim loại kết thúc ở một dạng khác với lúc bắt đầu thì nó không phải là chất giúp việc. Nó là một chất phản ứng, và nó bị dùng hết. Khi đó một gam của nó tạo ra một ít sản phẩm rồi dừng.

## Ion chờ ở đâu? {#sec:hel-who-waits}

Bây giờ là một vòng tròn có con số, và với các chất tự đặt ra. Một ion M đi qua đi lại giữa $\ce{M^{3+}}$ và $\ce{M^{2+}}$. Nó lấy một electron từ X, và nó đưa electron ấy cho Y (@fig:hel-metal-circle).

::: figure fig:hel-metal-circle {fig=p4-11-metal-circle width=0.8}
Vòng tròn của một ion M tự đặt ra. Hai dạng đứng trên vành. Cái gì đi vào và cái gì đi ra thì cắt qua vành, và ngoài ra không có gì khác. Mỗi mũi tên là một giai đoạn sơ cấp.
:::

Nó đi nhanh đến đâu? Bạn có thể viết hai tốc độ và một cân bằng thu chi. Có một cách đơn giản hơn, và ta sẽ dùng nó ba lần trong chương này. *Hãy đi theo một ion, và bấm giờ.*

::: derivation der:hel-one-turn (Thời gian của một vòng) {lean="none: một tổng của hai thời gian chờ trung bình"}
*Dòng 1.* Khi là $\ce{M^{3+}}$, ion chờ một X. Khả năng nó gặp và phản ứng trong một giây là $k_\mathrm{a}[\mathrm{X}]$, nên thời gian chờ trung bình của nó là $1/(k_\mathrm{a}[\mathrm{X}])$.

*Dòng 2.* Khi là $\ce{M^{2+}}$, nó chờ một Y, trung bình $1/(k_\mathrm{b}[\mathrm{Y}])$.

*Dòng 3.* Hai lần chờ nối tiếp nhau, nên các thời gian cộng lại:
$$ t_\mathrm{turn} = \frac{1}{k_\mathrm{a}[\mathrm{X}]} + \frac{1}{k_\mathrm{b}[\mathrm{Y}]}. $$ {#eq:hel-turn}
Chỉ số "turn" chỉ một vòng.

*Dòng 4.* Mỗi ion đi được $1/t_\mathrm{turn}$ vòng trong một giây, và có $[\mathrm{M}]_0$ ion như thế, tính cả hai dạng:
$$ r = \frac{[\mathrm{M}]_0}{t_\mathrm{turn}} = \frac{k_\mathrm{a}[\mathrm{X}]\,k_\mathrm{b}[\mathrm{Y}]}{k_\mathrm{a}[\mathrm{X}] + k_\mathrm{b}[\mathrm{Y}]}\,[\mathrm{M}]_0. $$ {#eq:hel-circle-rate}
:::

Những lối nằm cạnh nhau thì cộng các *tốc độ*. Những lần chờ nối tiếp nhau thì cộng các *thời gian*. Nếu bạn chỉ giữ lại một câu của chương này, hãy giữ câu ấy.

::: example ex:hel-circle (Nửa giây và hai giây)
Cho $k_\mathrm{a}$ = 20 và $k_\mathrm{b}$ = 5,0 L/(mol s), $[\mathrm{X}] = [\mathrm{Y}]$ = 0,10 mol/L và $[\mathrm{M}]_0 = \qty{1.0e-3}{mol/L}$.

*Các lần chờ.* Chờ X: $1/(20 \times 0{,}10)$ = 0,50 s. Chờ Y: $1/(5{,}0 \times 0{,}10)$ = 2,0 s. Một vòng mất 2,5 s.

*Tốc độ.* $1{,}0 \times 10^{-3}/2{,}5 = \qty{4.0e-4}{mol/(L.s)}$.

*Các ion ở đâu?* Một ion là $\ce{M^{2+}}$ trong 2,0 giây của 2,5 giây. Vậy nếu bạn nhìn vào bất kì lúc nào, 80 phần trăm toàn bộ kim loại là $\ce{M^{2+}}$. Dạng mà bạn *nhìn thấy* trong bình là dạng đang chờ.

*Tăng gấp đôi X.* Lần chờ của nó giảm còn 0,25 s, vòng còn 2,25 s, và tốc độ tăng 1,11 lần. *Tăng gấp đôi Y.* Vòng giảm còn 1,5 s, và tốc độ tăng 1,67 lần. *Tăng gấp đôi cả hai:* 2,0 lần.
:::

::: figure fig:hel-who-waits {fig=p4-11-who-waits width=1}
Một vòng của ion vẽ thành một dải thời gian, cho bốn hỗn hợp. Tốc độ là một chia cho độ dài của dải. Rút ngắn khúc dài mới đáng công.
:::

Hãy nhìn @fig:hel-who-waits và nghĩ đến chữ "bậc". Tăng gấp đôi X thì tốc độ chỉ tăng 11 phần trăm, nên bậc theo X nhỏ. Nhỏ đến đâu? Bậc là phần của vòng dành cho việc chờ chất này. Ở đây nó là 0,2 cho X và 0,8 cho Y, và hai số cộng lại bằng một.

*Bậc theo một chất phản ứng là phần thời gian mà chất giúp việc chờ chất ấy.* Điều này đáng nhìn lại lần nữa. Ở Chương 2, bậc là phần của những chỗ trống (@eq:fad-empty-places). Đó là cùng một điều: một chỗ trống là một chất giúp việc đang chờ.

Còn bậc theo kim loại thì sao? Số đò gấp đôi chở số người gấp đôi, dù mỗi con đò đang chờ gì (@fig:hel-order-in-the-metal). Vậy nó bằng một, với một vòng tròn mà mỗi vòng có một ion. Nếu bạn đo được số khác, bạn đã học được một điều. Bậc bằng hai nói rằng hai ion phải làm việc cùng nhau. Bậc nhỏ hơn một nói rằng một phần kim loại ngồi thành cặp, hoặc thành gỉ dưới đáy, và không làm gì.

::: figure fig:hel-order-in-the-metal {fig=p4-11-order-in-the-metal width=0.8}
Tốc độ theo lượng kim loại, cả hai trục đi theo luỹ thừa của mười. Một vòng tròn có một ion thì có độ dốc bằng một. Nếu hai ion phải gặp nhau, độ dốc là hai. Nếu kim loại trốn trong các cặp, độ dốc giảm còn một nửa. Tính với các hằng số tự đặt ra.
:::

"Nhưng kim loại không tham gia, nó không có trong phương trình." Nó tham gia vào mỗi vòng. Nó không có trong phương trình vì nó trở về (@pit:cat-no-part trong P2).

::: check chk:a-metal-ion-in-a-circle
1. Trong @ex:hel-circle, bạn tăng X lên mười lần. Bây giờ một vòng dài bao lâu? Với nhiều X hơn nữa, bạn đạt được nhiều nhất là bao nhiêu?
2. Dung dịch có màu gì nếu $\ce{M^{3+}}$ màu vàng và $\ce{M^{2+}}$ không màu? Hãy dùng các con số của @ex:hel-circle.
3. Trong @fig:hel-check-circle có người đề xuất một vòng tròn. Nó có khép kín không? Thiếu cái gì?
4. Tốc độ đi theo lượng kim loại luỹ thừa một phần hai. Hãy nêu một lí do.
:::

::: figure fig:hel-check-circle {fig=p4-11-check-circle width=0.8}
Dành cho câu hỏi 3 của phần tự kiểm tra. Một vòng tròn mà ai đó vẽ ở mặt sau một chiếc phong bì.
:::
