---
title: Nửa vòng tròn
source: content/P7-electrochemistry/11-listening-to-an-electrode/02-half-a-circle.md
source_hash: d267d436
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở phần lớn các điện cực, có thứ gì đó phản ứng thật. Khi ấy, ở ranh giới, điện tích có hai lối để đi, và một sóng có thể đi cả hai cùng một lúc.

## Hai lối qua ranh giới {#sec:imp-two-ways}

Một electron đến lớp ngoài cùng của kim loại. Nó có thể ở lại đó, và một ion đến đứng trước mặt nó. Khi ấy lớp đầy thêm một chút, và chưa có gì phản ứng. Hoặc electron bước qua, và một chất phản ứng trong chất lỏng nhận nó. Lối thứ nhất là lớp, với $C_\mathrm{d}$. Lối thứ hai là bước qua, với $R_\mathrm{ct}$.

::: figure fig:imp-two-ways-over-the-border {fig=p7-11-two-ways-over-the-border width=1}
Hai lối ở ranh giới, và chính điều ấy vẽ thành một mạch. Lớp và bước qua nằm song song, vì cả hai chịu cùng một điện áp. Chất lỏng nằm trước cả hai, vì điện tích nào cũng phải đi qua nó.
:::

Hai lối này không nối tiếp nhau. Chúng nằm *song song*. Cả hai chịu cùng một điện áp, và các *dòng điện* của chúng cộng lại:
$$ j = \frac{\Delta E}{R_\mathrm{ct}} + \mathrm{i}\omega C_\mathrm{d}\,\Delta E, \qquad\text{vậy}\qquad \frac{1}{Z_\text{cả hai}} = \frac{1}{R_\mathrm{ct}} + \mathrm{i}\omega C_\mathrm{d}. $$ {#eq:imp-side-by-side}

::: figure fig:imp-fast-and-slow-wave {fig=p7-11-fast-and-slow-wave width=1}
Mười hai điện tích đi đâu. Trong một sóng nhanh, gần như tất cả nạp đầy lớp rồi lại rút ra, và hầu như không hạt nào bước qua. Trong một sóng chậm, lớp mau đầy, và gần như tất cả bước qua. Ở một tần số, hai lối nhận bằng nhau. Chúng tôi chia mười hai điện tích theo độ cao của hai dòng điện, tính cho 3400, 310 và 28 Hz. Chỗ đứng của các ion do chúng tôi vẽ.
:::

Lớp là một cánh cửa mở cho sóng nhanh và đóng với sóng chậm. Bước qua thì nhanh chậm cũng mặc. Vậy sóng nhanh chỉ thấy chất lỏng, còn sóng chậm thấy cả chất lỏng lẫn bước qua.

## Đường cong ở giữa {#sec:imp-the-curve}

::: derivation der:imp-half-circle (Nửa vòng tròn) {lean="none: đại số với số phức; việc đường cong là một vòng tròn là một bài tập"}
*Cả hai lối.* Lật ngược @eq:imp-side-by-side rồi nhân cả tử lẫn mẫu với $R_\mathrm{ct}$:
$$ Z_\text{cả hai} = \frac{R_\mathrm{ct}}{1 + \mathrm{i}\omega R_\mathrm{ct}C_\mathrm{d}}. $$

*Chất lỏng ở phía trước.* Nó nối tiếp với cả hai, nên điện trở của nó được cộng vào:
$$ Z = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1 + \mathrm{i}x}, \qquad x = \omega R_\mathrm{ct}C_\mathrm{d}. $$ {#eq:imp-circle}

*Hai cái bóng của nó.* Nhân cả tử lẫn mẫu với $1 - \mathrm{i}x$. Mẫu trở thành $1 + x^2$, và
$$ Z' = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1+x^2}, \qquad -Z'' = \frac{R_\mathrm{ct}\,x}{1+x^2}. $$ {#eq:imp-shadows}

*Hai đầu và đỉnh.* Với sóng nhanh, $x$ lớn, và điểm nằm ở $R_\mathrm{s}$. Với sóng chậm, $x$ gần bằng 0, và điểm nằm ở $R_\mathrm{s} + R_\mathrm{ct}$. Phân số $x/(1+x^2)$ lớn nhất khi $x = 1$, và ở đó nó là một nửa. Vậy đỉnh cao $\tfrac12R_\mathrm{ct}$, ngay trên điểm giữa, ở
$$ \omega_\text{đỉnh}\,R_\mathrm{ct}\,C_\mathrm{d} = 1. $$ {#eq:imp-top}
:::

Bạn đã gặp đường cong này rồi. Vạch của một nốt tắt dần trong Tập F1 cũng có hai cái bóng ấy, xem @eq:wav-two-parts. Ở đó cũng có một thứ tắt đi với một thời gian duy nhất.

Đừng tin đó là vòng tròn chỉ vì chúng tôi bảo thế. Hãy lấy năm tần số và vẽ.

::: figure fig:imp-half-circle-by-hand {fig=p7-11-half-circle-by-hand width=1}
Năm tần số, năm điểm. Vẽ cho $R_\mathrm{s} = 5{,}0$ và $R_\mathrm{ct} = 25{,}7$ ôm cm² cùng một lớp 20 µF/cm². Mỗi điểm cách điểm giữa của đáy 12,85, nên tất cả nằm trên một vòng tròn. Tính từ @eq:imp-shadows.
:::

Lí do chung thì ngắn, và @exr:imp-is-it-a-circle hỏi bạn điều đó.

::: figure fig:imp-walk-the-half-circle {fig=p7-11-walk-the-half-circle width=1 interactive=walk-the-half-circle}
Khi bạn đổi tần số, điểm đi dọc theo nửa vòng tròn. Từ 31 đến 3100 Hz, nó đi gần hết con đường. Dưới 31 Hz và trên 3100 Hz, nó hầu như không nhúc nhích. Hình tính ra.
:::

## Ba con số từ một cái cung {#sec:imp-read-the-circle}

::: figure fig:imp-read-the-circle {fig=p7-11-read-the-circle width=1}
Cách đọc một nửa vòng tròn. Chỗ cắt bên trái là điện trở của chất lỏng. Bề rộng của đáy là điện trở của bước qua. Tần số ở đỉnh cho biết lớp.
:::

Tần số không nằm trên trục nào. Bạn phải hỏi bảng số, hoặc hình ghi nó bên cạnh vài điểm. Một cái cung không có lấy một tần số chỉ cho bạn hai con số chứ không phải ba.

::: example ex:imp-top (Đỉnh nằm ở đâu)
Một điện cực có mật độ dòng trao đổi 1,0 mA/cm², nên $R_\mathrm{ct} = 25{,}7$ ôm cm². Lớp của nó có 20 µF/cm². Đỉnh ở đâu, và cao bao nhiêu? Còn nếu bước qua chậm hơn mười lần thì sao?

*Lời giải.* Trong đơn vị SI, $R_\mathrm{ct}C_\mathrm{d} = 2{,}57\times10^{-3}\times0{,}20 = 5{,}14\times10^{-4}$ s. Vậy $\omega_\text{đỉnh} = 1946\ \text{s}^{-1}$, và $\nu_\text{đỉnh} = 1946/2\pi = \qty{310}{Hz}$. Đỉnh cao 12,85 ôm cm².

Với $j_0 = 0{,}10$ mA/cm², cái cung lớn gấp mười, rộng 257 ôm cm², và đỉnh của nó ở 31 Hz. Bước qua chậm thì cho cái cung *lớn* ở tần số *thấp*.
:::

::: derivation der:imp-from-butler-volmer (Từ bề rộng đến dòng trao đổi) {lean="none: một dòng từ phương trình Butler-Volmer"}
Ở gần trạng thái nghỉ, Chương 7 đã cắt phương trình Butler-Volmer sau số hạng đầu và tìm được $j = j_0F\eta/(RT)$. Sóng của ta nhỏ, nên ta chỉ cần có thế. Tỉ số $\eta/j$ là bề rộng của cái cung:
$$ R_\mathrm{ct} = \frac{RT}{Fj_0}, \qquad j_0 = \frac{\qty{25.7}{mV}}{R_\mathrm{ct}}\ \text{ở 25 °C}. $$ {#eq:imp-exchange}
Điều này đúng cho một bước qua có một electron, và cho một sóng quanh điện thế nghỉ.
:::

::: figure fig:imp-three-exchange-currents {fig=p7-11-three-exchange-currents width=1}
Ba điện cực có cùng một lớp và ba dòng trao đổi, trên một thang. Đường cong của 0,25 mA/cm² rộng gấp bốn đường cong của 1 mA/cm², và đỉnh của nó nằm ở một phần tư tần số. Hình tính ra.
:::

Đây là lí do người ta thích phương pháp này. Cái cung đặt bước qua và chất lỏng vào hai chỗ khác nhau. Với dòng điện một chiều, bạn chỉ đọc được tổng của chúng. Và bạn có $j_0$ trong khi điện cực vẫn nghỉ, xê dịch chỉ năm milivôn.

## Vẫn những điểm ấy, mặc áo khác {#sec:imp-other-dress}

Có những bài báo không giấu tần số. Họ vẽ độ dài và góc của mũi tên theo $\nu$. Đồ thị ấy gọi là [đồ thị Bode]{.idx}.

::: figure fig:imp-same-data-two-graphs {fig=p7-11-same-data-two-graphs width=1}
Chính chín điểm ấy, vẽ hai lần. Trái: nửa vòng tròn. Phải: độ dài và góc theo tần số. Góc lớn nhất *không* nằm ở tần số của đỉnh. Hình tính ra.
:::

Hãy nhìn bên phải. Hai đầu đều phẳng, và ở đó điện cực chỉ là một điện trở, nhỏ với sóng nhanh và lớn với sóng chậm. Ở giữa, lớp mở ra. Góc lớn nhất ở 768 Hz, còn đỉnh của cái cung ở 310 Hz. Mũi tên bắt đầu từ góc của đồ thị chứ không từ tâm vòng tròn, nên mũi tên dốc nhất không chỉ đến đỉnh.

## Dự đoán của bạn {#sec:imp-double-area}

Bạn đã nối hai điện cực giống hệt nhau bằng một sợi dây. Cả hai lối qua ranh giới bây giờ rộng gấp đôi. Số chất phản ứng có thể phản ứng cũng gấp đôi, nên tính bằng ôm, điện trở của bước qua chỉ còn *một nửa*. Chất lỏng cũng có một con đường rộng hơn. Ta giả sử rằng điện trở của nó cũng còn một nửa, như khi mỗi điện cực có phần chất lỏng riêng trước mặt mình. Vậy cả đường cong co lại còn một nửa. Chữ cái là B.

Còn đỉnh? Điện trở còn một nửa, nhưng lớp thì gấp đôi. Trong @eq:imp-top, hai thừa số ấy khử nhau. *Đỉnh giữ nguyên tần số.* Nếu bạn nhân mỗi $Z$ với diện tích của nó, hai đường cong nằm chồng lên nhau.

::: figure fig:imp-check-double-area {fig=p7-11-check-double-area width=1}
Ba nửa vòng tròn tính bằng ôm, cho các câu hỏi bên dưới. Hai trong số đó đến từ cùng một kim loại trong cùng một chất lỏng. Hình tính ra.
:::

Từ đây bạn có một phép thử hữu ích. Diện tích thay đổi, chẳng hạn vì một vết xước hay vì một bọt khí che mất một phần, thì kích thước dời đi còn tần số thì không. *Bước qua* thay đổi thì cả hai cùng dời.

::: check chk:half-a-circle
1. Hai trong ba đường cong của @fig:imp-check-double-area đến từ cùng một kim loại trong cùng một chất lỏng. Hai đường nào, và chúng khác nhau ở điều gì?
2. Một cái cung rộng 100 ôm cm², với đỉnh ở 80 Hz. Lớp lớn bao nhiêu, và mật độ dòng trao đổi lớn bao nhiêu?
3. Một bài báo in một cái cung mà không ghi tần số nào. Trong ba con số, bạn không lấy được con số nào?
4. Bạn thêm nhiều muối không phản ứng. Phần nào của đường cong dời đi trước tiên, và về phía nào?
:::
