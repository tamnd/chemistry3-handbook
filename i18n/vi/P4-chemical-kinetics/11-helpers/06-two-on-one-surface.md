---
title: Hai chất trên một bề mặt
source: content/P4-chemical-kinetics/11-helpers/06-two-on-one-surface.md
source_hash: ccafa281
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, nhiều hơn chưa bao giờ là tệ hơn. Thêm S, thêm khí: tốc độ tăng, hoặc nó giữ nguyên. Bây giờ ta cần *hai* người khách phải gặp nhau trên bề mặt. Và bỗng nhiên, nhiều hơn có thể tệ hơn hẳn.

## Hai chất cần hai chỗ {#sec:hel-two-places}

A và B đáp xuống cùng những chỗ như nhau. Chúng chỉ phản ứng được khi một A ngồi cạnh một B. @fig:hel-two-need-two-places có ba bức hình. Hãy đếm các cặp láng giềng trong từng hình.

::: figure fig:hel-two-need-two-places {fig=p4-11-two-need-two-places width=1}
Hai loại khách trên 36 chỗ, với cùng một lượng B trong khí. Bên trái: ít A. Ở giữa: vừa đủ A. Bên phải: rất nhiều A. Các dấu chỉ những cặp láng giềng có thể phản ứng.
:::

Trong hình bên phải, bề mặt đông nghịt, và gần như không có gì xảy ra. Các A ngồi cạnh những A khác. B không chen vào được.

P2 có phép suy ra (@der:cat-two-guests). Mỗi thứ trong ba thứ, A, B và chỗ trống, có phần của mình. Hãy viết $a = K_\mathrm{A}p_\mathrm{A}$ và $b = K_\mathrm{B}p_\mathrm{B}$.

::: law law:hel-two-on-one (Hai người khách trên một bề mặt) {lean="none: tích của hai phần chỗ đầy, đã suy ra trong P2"}
Nếu A và B ngồi trên cùng một loại chỗ và phải là láng giềng thì mới phản ứng, thì
$$ r = k\,\theta_\mathrm{A}\theta_\mathrm{B} = \frac{k\,ab}{(1 + a + b)^2}. $$ {#eq:hel-two-on-one}
Với $b$ cố định, tốc độ cao nhất ở $a = 1 + b$. Nhiều A hơn thế làm phản ứng chậm đi.
:::

::: example ex:hel-two-on-one (Nhiều A hơn, ít sản phẩm hơn)
Cho B bám yếu, nên $b$ nhỏ so với 1. Khi đó @eq:hel-two-on-one trở thành $r = kb\,a/(1+a)^2$. A làm gì?

| $a$ | $a/(1+a)^2$ | So với đỉnh |
| --- | --- | --- |
| 0,1 | 0,083 | 33 phần trăm |
| 0,5 | 0,222 | 89 phần trăm |
| 1 | 0,250 | 100 phần trăm |
| 2 | 0,222 | 89 phần trăm |
| 10 | 0,083 | 33 phần trăm |

*Khi có ít A*, tốc độ đi theo A, bậc một. *Khi có nhiều A*, bình phương thắng, và tốc độ đi theo $1/a$, bậc *trừ một*. Thừa mười lần cũng tệ như thiếu mười lần.
:::

## Một đường cong có đỉnh {#sec:hel-a-top}

@fig:hel-too-much-of-one có đường cong ấy. Carbon dioxide và hydrogen trên platinum ở 1000 °C cư xử như vậy. Với 100 mm hydrogen, tốc độ tăng theo carbon dioxide, đạt đến một đỉnh rồi lại giảm (trang 219 của [@hinshelwood1929]).

::: figure fig:hel-too-much-of-one {fig=p4-11-too-much-of-one width=1}
Tốc độ theo áp suất của A, cho ba lượng B. Mỗi đường cong có một đỉnh, và đỉnh dời sang phải khi có nhiều B hơn. Tính từ @eq:hel-two-on-one.
:::

Nghĩ về chuyện này theo thời gian thì thế nào? Bề mặt chờ chất đang *thiếu*. Khi A ở khắp nơi, mỗi chỗ tiêu thời gian của mình với một A ở trên, và cái hiếm là một chỗ trống cho B. Vậy muốn có nhiều sản phẩm hơn thì phải bớt A đi.

Một bậc đổi dấu trông có vẻ điên rồ, nếu bạn tin rằng một định luật tốc độ là một danh sách những thứ có ích. Không phải thế. Nó là một bản kê xem chất giúp việc tiêu thời gian ở đâu.

Ống xả của xe biết rõ vấn đề này. Một chất xúc tác nguội bị phủ kín carbon monoxide, và oxygen không đáp xuống được. Khi nó đủ ấm, monoxide rời đi, các chỗ trống ra, và khi đó mọi thứ khởi động cùng một lúc (@sec:cat-two-guests trong P2). Và một số enzyme cũng biết điều ấy. Khi có quá nhiều S, một S thứ hai có thể ngồi chắn lối của S thứ nhất. Khi đó đường cong của Mục 4 cũng có một đỉnh.

## Một sản phẩm ở lại {#sec:hel-product-stays}

Có một người khách mà bạn không mời: chính sản phẩm. Nếu nó rời đi ngay thì tốt. Nếu nó thích chỗ ấy thì nó ở lại, và nó chắn chỗ. Khi đó phản ứng chậm lại *chính vì nó chạy*.

Nitrous oxide trên platinum ở 741 °C là như vậy. Nó tách thành nitrogen và oxygen, và oxygen ở lại trên platinum. @fig:hel-product-that-stays có lần chạy ấy, lúc đầu là 95 mm.

::: figure fig:hel-product-that-stays {fig=p4-11-product-that-stays width=1}
Nitrous oxide trên platinum nóng. Các điểm lấy từ [@hinshelwood1929], trang 208. Đường gạch: nó sẽ đi tiếp thế nào nếu điểm đầu tiên định nhịp, với bậc một. Đường liền: @eq:hel-product-brake với hai hằng số.
:::

10 mm đầu tiên mất 315 giây. Với bậc một, 60 mm sẽ cần 2830 giây. Thật ra chúng cần 5150. Có cái gì đó đạp phanh, ngày càng mạnh. Hãy cho sản phẩm một phần của các chỗ. Nitrous oxide bám yếu, còn oxygen bám mạnh, nên với $x$ là phần đã mất đi,
$$ r = \frac{k(a - x)}{1 + b\,x}. $$ {#eq:hel-product-brake}
Hai hằng số, $k = \qty{4.15e-4}{s^{-1}}$ và $b$ = 0,033 mỗi mm, đưa đường cong đi qua cả sáu điểm với độ lệch trong vòng 4 phần trăm. Một nửa số chỗ bị chắn khi đã mất khoảng 30 mm. Khi đã mất 60 mm, chỉ còn một phần ba platinum làm việc. (Ở đây $a$ là áp suất lúc đầu.)

Bạn đã gặp cái phanh này rồi. Hydrogen bromide của năm 1907 làm chậm chính phản ứng của nó (@law:whl-1907), và công thức ở đó cũng có một cái tổng ở dưới vạch phân số. Ở đó, sản phẩm lấy các nguyên tử hydrogen ra khỏi dây chuyền. Ở đây nó chiếm chỗ. Công thức không cho bạn biết là cái nào.

*Trước khi tin là có phanh, bạn làm thêm một lần chạy.* Hãy cho sẵn một ít sản phẩm vào *lúc đầu*. Nếu sản phẩm là cái phanh thì phản ứng chậm ngay từ phút đầu tiên. Nếu tốc độ vẫn như trước thì chất giúp việc đang hỏng dần, và đó là một câu chuyện khác (@sec:war-dying). Người ta đã làm điều này với ammonia trên platinum ở 1138 °C. Khi cho sẵn 50, 75, 100 và 150 mm hydrogen, sau hai phút đã mất 33, 27, 16 và 10 mm ammonia. Hydrogen gấp ba, ammonia mất đi còn một phần ba: bậc theo sản phẩm vào khoảng trừ một.

::: pitfall pit:hel-slows-because-dies (Nó chậm lại, vậy chất xúc tác đang hỏng)
Có ba điều làm một đường cong thoải ra: các chất phản ứng bị dùng hết, sản phẩm ở lại trên các chỗ, hoặc chất giúp việc bị hỏng. Trong một lần chạy, chúng trông giống nhau. Hai lần chạy nữa thì phân biệt được, một lần có sẵn sản phẩm lúc đầu, và một lần cho các chất phản ứng mới lên chất giúp việc cũ.
:::

::: check chk:two-on-one-surface
1. Lấy $b$ = 1 trong @eq:hel-two-on-one. Ở $a$ nào thì tốc độ cao nhất? Hãy tính tốc độ ở đó, và ở lượng gấp mười.
2. Bậc theo A là bao nhiêu ở xa về bên phải của đỉnh?
3. Trong @fig:hel-check-too-much bạn thấy bốn bề mặt. Hãy xếp chúng theo thứ tự tốc độ. Hãy đếm các cặp, đừng đếm các khách.
4. Một phản ứng chậm lại nhiều hơn mức bậc một cho phép. Hãy nêu hai nguyên nhân, và lần chạy phân xử được.
:::

::: figure fig:hel-check-too-much {fig=p4-11-check-too-much width=1}
Dành cho câu hỏi 3 của phần tự kiểm tra. Mười sáu chỗ, hai loại khách.
:::
