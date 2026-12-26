---
title: Được cho, giữ lại, bị lấy lại
source: content/P4-chemical-kinetics/09-a-molecule-alone/02-lindemanns-answer.md
source_hash: 7a97e240
translator: agent:vi-2026-12
reviewed_by: ""
---

Các cú va chạm cho năng lượng. Các cú va chạm cũng *lấy năng lượng đi*. Một phân tử có nhiều năng lượng bị một phân tử có ít năng lượng va vào, và sau cú va chạm cả hai có một lượng ở khoảng giữa. Gần như lúc nào cũng vậy, vì phân tử có nhiều năng lượng thì hiếm, còn phân tử có ít thì đâu cũng có.

Đó là ý nghĩ còn thiếu. Frederick Lindemann nêu nó ra trong một buổi thảo luận về thuyết bức xạ, in năm 1922 [@lindemann1922]. Nó gói gọn trong một câu. *Giữa cú va chạm cho năng lượng và lúc phân tử vỡ ra, có một quãng đợi.*

## Ba màn {#sec:alo-three-acts}

Hãy xem nó như một cuốn phim (@fig:alo-energy-comes-from-others).

*Màn một: được cho.* Một phân tử A bị một phân tử nào đó va vào. Phân tử kia có thể là gì cũng được: một A thứ hai, nitơ, helium. Ta viết M cho nó. Sau cú va chạm, A rung mạnh. Nó có đủ năng lượng để vỡ ra, và ta gọi nó là $\ce{A^*}$.

*Màn hai: giữ lại.* Không có gì xảy ra. Năng lượng ở trong phân tử, nhưng không ở đúng chỗ. Nó chạy quanh.

*Màn ba.* Bây giờ có hai cách kết thúc. Hoặc năng lượng dồn về liên kết phải đứt, và $\ce{A^*}$ vỡ ra. Hoặc M tiếp theo đến trước và lấy lại năng lượng.

::: figure fig:alo-energy-comes-from-others {fig=p4-09-energy-comes-from-others width=1}
Ba màn. Một cú va chạm cho phân tử năng lượng. Phân tử giữ nó một lúc và rung. Rồi nó vỡ ra, hoặc một cú va chạm khác lấy năng lượng đi. Hình vẽ minh hoạ.
:::

Viết thành các giai đoạn, mỗi giai đoạn một hằng số, thì đó là
$$ \ce{A + M -> A^* + M}\;(k_1), \qquad \ce{A^* + M -> A + M}\;(k_{-1}), \qquad \ce{A^* -> P}\;(k_2). $$ {#eq:alo-steps}

::: figure fig:alo-three-steps {fig=p4-09-three-steps-of-lindemann width=1}
Ba giai đoạn với các hằng số của chúng. Hạt va chạm M đi vào rồi lại đi ra, và chỉ có năng lượng của nó là đã đổi.
:::

Bạn đã biết sơ đồ này. Đó là chất nấp bên trong có đường quay về ở Chương 6 (@eq:nev-whole). Điều mới duy nhất là $\ce{A^*}$ không phải một chất mới. Nó vẫn là phân tử ấy, với nhiều năng lượng hơn. Một phân tử như thế được gọi là *nóng*, hay [được hoạt hoá]{.idx}.

## Hai cái đồng hồ {#sec:alo-two-clocks}

Khoan hãy tính. Hãy tưởng tượng rằng bạn là phân tử nóng. Có hai cái đồng hồ chạy cho bạn. Một cái chỉ thời gian đến cú va chạm tiếp theo. Cái kia chỉ thời gian đến lúc bạn vỡ ra. Cái nào reo trước (@fig:alo-wait-or-lose)?

::: figure fig:alo-wait-or-lose {fig=p4-09-wait-or-lose width=1}
Một phân tử nóng với hai cái đồng hồ. Trong khí đặc, gần như lúc nào cú va chạm tiếp theo cũng đến trước. Trong khí loãng, phân tử vỡ ra trước.
:::

*Trong khí đặc*, cú va chạm tiếp theo đến sớm. Gần như mọi phân tử nóng lại mất năng lượng của mình, và chỉ một số ít vỡ ra kịp. Bây giờ hãy lấy khí nhiều gấp đôi. Số phân tử nhận được năng lượng nhiều gấp đôi. Nhưng những cú va chạm lấy năng lượng đi cũng đến nhiều gấp đôi, nên mỗi phân tử nóng chỉ còn một nửa thời gian. Nhiều gấp đôi, và mỗi phân tử chỉ có một nửa khả năng: không có gì thay đổi. *Đó* là bậc một.

*Trong khí loãng*, cú va chạm tiếp theo còn xa. Ai nhận được năng lượng thì vỡ ra. Bây giờ mỗi cú va chạm cho năng lượng đều đáng kể, và khí nhiều gấp đôi nghĩa là số cú ấy nhiều gấp đôi. Hằng số tăng gấp đôi.

Vậy cuộc cãi nhau của hai người bạn đã được giải quyết. Các cú va chạm làm việc này, thế mà bậc vẫn là một, vì các cú va chạm cũng xoá việc ấy đi. Câu thứ ba ở @sec:alo-nucleus-molecule là sai. Bậc không nói rằng không có ai tham gia. Nó nói rằng hạt va chạm đã tự triệt tiêu.

::: figure fig:alo-follow-one-molecule {fig=p4-09-follow-one-molecule width=1 interactive=follow-one-molecule}
Năng lượng của một phân tử theo thời gian, với các cú va chạm của nó. Trên trang web, bạn chọn áp suất và theo phân tử từng cú va chạm một, cho đến khi nó vỡ ra. Tính với một phân tử tự đặt ra.
:::

## Định luật {#sec:alo-law}

Bây giờ thì dùng chữ. Chỉ cần bốn dòng.

::: derivation der:alo-lindemann (Định luật của việc cho và lấy lại) {lean="none: một bản cân đối các dòng, và đại số"}
*Bước 1. Bản cân đối của các phân tử nóng.* Các phân tử nóng thì hiếm, nên cái gì được tạo ra thì phải rời đi (@def:nev-steady-state). Chúng được tạo ra trong giai đoạn 1, và chúng rời đi theo hai cách:
$$ k_1[\mathrm{A}][\mathrm{M}] = k_{-1}[\ce{A^*}][\mathrm{M}] + k_2[\ce{A^*}]. $$

*Bước 2. Có bao nhiêu phân tử nóng?*
$$ [\ce{A^*}] = \frac{k_1[\mathrm{M}]}{k_{-1}[\mathrm{M}] + k_2}\,[\mathrm{A}]. $$ {#eq:alo-hot}

*Bước 3. Tốc độ.* Sản phẩm chỉ đến từ các phân tử nóng, nên tốc độ là $k_2[\ce{A^*}] = k\,[\mathrm{A}]$, với
$$ k = \frac{k_1k_2[\mathrm{M}]}{k_{-1}[\mathrm{M}] + k_2}. $$ {#eq:alo-k}

*Bước 4. Hai đầu.* Khi có nhiều M, số $k_2$ ở dưới vạch phân số quá nhỏ nên không đáng kể, và M triệt tiêu: $k_\infty = k_1k_2/k_{-1}$. Khi có ít M, số hạng kia quá nhỏ, và $k = k_1[\mathrm{M}]$. Hãy gọi độ dốc này là $k_0 = k_1$. Chia cả trên lẫn dưới cho $k_{-1}$, rồi viết mọi thứ bằng hai đầu:
$$ k = \frac{k_\infty\,k_0[\mathrm{M}]}{k_\infty + k_0[\mathrm{M}]}, \qquad\text{hay}\qquad \frac{1}{k} = \frac{1}{k_\infty} + \frac{1}{k_0[\mathrm{M}]}. $$ {#eq:alo-lindemann}
:::

Hãy nhìn dạng cuối cùng. $1/k$ là một thời gian, thời gian đợi trung bình của một phân tử A. Nó có hai phần: thời gian đợi để nhận được năng lượng, $1/k_0[\mathrm{M}]$, và thời gian đợi còn lại khi va chạm không thiếu, $1/k_\infty$. Hai *thời gian đợi cộng lại với nhau*. Trong khí đặc, bạn đợi cái thứ hai, còn trong khí loãng thì đợi cái thứ nhất.

::: law law:alo-lindemann (Định luật Lindemann) {evidence=lab:alo-fall-off lean="none: đại số từ một bản cân đối các dòng"}
Một phân tử nhận năng lượng trong các cú va chạm và có thể mất nó trong các cú va chạm thì vỡ ra với hằng số
$$ k = \frac{k_\infty\,k_0[\mathrm{M}]}{k_\infty + k_0[\mathrm{M}]}. $$
Trong khí đặc $k = k_\infty$, và bậc là một. Trong khí loãng $k = k_0[\mathrm{M}]$, và hạt va chạm có mặt trong phép đếm. Định luật này chính xác nếu mọi phân tử nóng đều giống nhau. Các phân tử nóng thật thì không, và @sec:alo-lower-and-wider cho thấy điều đó thay đổi những gì.
:::

::: figure fig:alo-two-limits {fig=p4-09-two-limits width=0.97}
Định luật ấy, trên các trục luỹ thừa của mười. Trong khí loãng, hằng số tăng tỉ lệ với lượng khí. Trong khí đặc, nó nằm ngang. Hai đường thẳng là hai giới hạn. Hình tính ra.
:::

Hằng số $k_0$ có đơn vị của một giai đoạn hai hạt, L/(mol s), còn $k_\infty$ có 1/s. Một số bảng in tích $k_0[\mathrm{M}]$ và gọi *cái này* là $k_0$. Hãy nhìn đơn vị trước khi dùng một con số.

## Một trong hai tỉ {#sec:alo-one-in}

Món quà ấy hiếm đến đâu? Với $\ce{N2O5}$ trong nitơ, ta đếm được.

::: example ex:alo-gift (Bao lâu mới được cho đủ một lần?)
Một nhóm chuyên gia khuyên dùng, cho sự mở ra $\ce{N2O5 -> NO2 + NO3}$ ở 25 °C với nitơ làm M, các giá trị $k_0 = \qty{76}{L/(mol s)}$ và $k_\infty = \qty{0.070}{1/s}$ [@atkinson2004]. *Một phân tử sống thế nào ở 1 bar?*

*Va chạm.* Hãy lấy $1{,}7 \times 10^{11}$ L/(mol s) cho mọi cú va chạm, như ở Chương 7. Ở 1 bar có 0,0403 mol/L, nên một phân tử bị va $7{,}0 \times 10^{9}$ lần trong một giây.

*Quà.* Một món quà đủ năng lượng đến $76 \times 0{,}0403 = 3{,}1$ lần trong một giây. Vậy trong $2{,}3 \times 10^{9}$ cú va chạm chỉ có một cú đủ tốt.

*Mở ra.* Nếu định luật đơn giản là chính xác, một phân tử sẽ mở ra 0,07 lần trong một giây. Vậy nó nhận được năng lượng ba lần trong một giây, và cứ 44 lần thì mất đi 43 lần.

*Nó nóng trong bao lâu?* Cú va chạm tiếp theo đến sau 0,14 ns. Nếu mỗi cú va chạm đều lấy năng lượng đi, và 43 trong 44 phân tử nóng mất nó, thì việc mở ra cần thời gian dài gấp 44 lần, khoảng 6 ns. Một liên kết trong phân tử như thế dao động một lần trong chưa đến 0,1 ps. Vậy một phân tử nóng rung hàng chục nghìn lần rồi mới mở ra.
:::

Con số cuối cùng này hẳn phải làm bạn tò mò. Phân tử có đủ năng lượng, thế mà nó không dùng đến trong hàng chục nghìn dao động. Suốt thời gian ấy nó làm gì? @sec:many-springs nói về điều đó.

::: figure fig:alo-helium-helps {fig=p4-09-helium-helps width=0.97}
Hằng số của sự mở ra của $\ce{N2O5}$ trong khí loãng, khi thêm helium vào. Ở đây helium tính bằng một nửa nitơ. Hình tính ra.
:::

## Helium giúp {#sec:alo-helium}

Đây là câu trả lời cho câu hỏi ở đầu chương. Trong khí loãng, các phân tử đợi món quà. Helium cho được. Nó không có hoá học gì, nhưng nó bay nhanh và nó va vào. Vậy giai đoạn này *nhanh lên*.

Nhanh lên bao nhiêu? Trong chất khí loãng của câu hỏi, 1,4 Pa, một phân tử mở ra $1{,}9 \times 10^{-4}$ lần trong một giây. Thêm 1000 Pa helium, và con số ấy gấp 29 lần (@fig:alo-helium-helps). (Ta tính helium bằng một nửa nitơ và $\ce{N2O5}$ bằng 5,5 nitơ. @sec:alo-good-partner nói các số này từ đâu ra.) Thêm helium vào một chất khí *đặc* thì gần như không có gì xảy ra, vì ở đó hạt va chạm triệt tiêu. Nếu bạn đã viết "nó vẫn như cũ", thì bạn đã nghĩ đến khí đặc. Đó là cái bình thường gặp, và là câu thường gặp trong sách.

Mỗi hạt va chạm có $k_0$ riêng. Trong một hỗn hợp, quà của mọi hạt va chạm cộng lại:
$$ k_0[\mathrm{M}] = \sum_i k_{0,i}\,[\mathrm{M}_i]. $$ {#eq:alo-mixture}

::: pitfall pit:alo-order-of-what (Bậc theo cái gì?)
Một bình chứa 1 Pa A trong 1000 Pa nitơ. A vỡ ra trong vùng loãng, nơi $k = k_0[\mathrm{M}]$. Bậc là mấy? Trong *một lần chạy*, M không đổi, vì nitơ ở lại. Vậy A giảm theo một hàm $\mathrm{e}^{-kt}$ bình thường, và bậc theo A là *một*. Chỉ khi so sánh các lần chạy với những lượng nitơ khác nhau, bạn mới thấy hạt thứ hai. Không có nitơ thì M chính là A, nó ít dần trong lần chạy, và bậc là hai. Vậy "bậc hai ở áp suất thấp" là một câu nói về mọi hạt va chạm gộp lại.
:::

::: check chk:lindemanns-answer
1. Trong một chất khí đặc, bạn tăng gấp đôi số phân tử M. Số món quà, số phân tử nóng và tốc độ thay đổi thế nào?
2. Trong @fig:alo-check-limit, ở mỗi áp suất trong ba áp suất được đánh dấu, bậc là khoảng bao nhiêu?
3. Một chất khí có $k_\infty = \qty{2}{1/s}$ và $k_0 = \qty{100}{L/(mol s)}$. $k$ bằng bao nhiêu khi có 0,02 mol/L M? Và khi có 2 mol/L?
4. "Ở áp suất thấp, giai đoạn đầu tiên là giai đoạn chậm." Câu này nói đến thời gian đợi nào, và nó có đúng không?
:::

::: figure fig:alo-check-limit {fig=p4-09-check-limit width=0.97}
Dành cho câu hỏi 2 của phần tự kiểm tra. Hằng số của một chất khí tự đặt ra theo áp suất, với ba dấu.
:::

Định luật có hai đầu và một cái gì đó ở giữa. Bây giờ ta nhìn vào khoảng giữa, với những con số thật.
