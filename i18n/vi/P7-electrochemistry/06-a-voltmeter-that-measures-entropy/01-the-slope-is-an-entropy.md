---
title: Độ dốc là một entropy
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/01-the-slope-is-an-entropy.md
source_hash: f6be8dd5
translator: agent:vi-2026-12
reviewed_by: ""
---

Đường đi qua hai chấm thì có một độ dốc. Ở đây là −0,653 mV cho mỗi kelvin. Vì sao một độ dốc tính bằng milivôn cho mỗi kelvin lại là một entropy, chứ không chỉ là một tính chất riêng của cái bình này?

## Hai bên cùng mất năng lượng Gibbs {#sec:ent-slope-of-g}

Pin chạy nhờ phản ứng này:
$$ \ce{1/2 H2(g) + AgCl(s) -> Ag(s) + H+(aq) + Cl-(aq)}. $$
Điện áp của nó cho biết năng lượng Gibbs của bên phải nằm thấp hơn bên trái bao nhiêu: $\Delta G = -zFE$, với $z = 1$, theo @eq:ele-gibbs.

Bây giờ hãy làm ấm pin. Chất nào ấm lên cũng mất năng lượng Gibbs, và tốc độ mất chính là entropy của nó (@law:gib-slopes). Bên trái có entropy lớn hơn, vì ở đó có một chất khí. Vậy nó đi xuống nhanh hơn, và khoảng cách giữa hai bên hẹp lại. Khoảng cách nhỏ hơn nghĩa là điện áp nhỏ hơn.

::: figure fig:ent-slope-of-g {fig=p7-06-slope-of-g width=1}
Năng lượng Gibbs của hai bên phản ứng trong pin, theo nhiệt độ. Đường trên đi xuống nhanh hơn, vì bên ấy có nhiều entropy hơn. Khoảng cách giữa hai đường là điều vôn kế chỉ, nhân với $F$. Mốc 0 là bên trái ở 25 °C. Tính từ các entropy của NBS 270 [@wagman1968; @wagman1969].
:::

Vôn kế không thấy đường nào trong hai đường. Nó thấy khoảng cách. Vì thế nó không nói được entropy của một bên. Nó nói *hiệu* của hai entropy.

::: derivation der:ent-slope (Từ một độ dốc đến một entropy) {lean="none: một đạo hàm của một dòng trong bài"}
*Xuất phát.* Ở mỗi nhiệt độ, pin đang nghỉ có $\Delta G = -zFE$.

*Lấy đạo hàm ở áp suất không đổi.* Vế trái là một tổng trên các chất. Mỗi chất có độ dốc $-S$, nên cả tổng có độ dốc $-\Delta S$:
$$ -\Delta S = -zF\left(\frac{\partial E}{\partial T}\right)_p. $$

*Cái gì giữ nguyên?* Áp suất, các lượng chất, và cùng với chúng là các hoạt độ. Với điện áp chuẩn thì mọi hoạt độ bằng một ở mỗi nhiệt độ.
:::

::: law law:ent-slope (Độ dốc của một điện áp) {evidence=lab:ent-one-cell-many-temperatures lean="none: một định luật của tự nhiên; phép suy ra bắt đầu từ năng lượng Gibbs của phản ứng"}
Một cái pin đang nghỉ có điện áp $E$ thay đổi theo nhiệt độ. Ở áp suất không đổi và thành phần không đổi, độ dốc cho entropy của phản ứng trong pin:
$$ \Delta S = zF\left(\frac{\partial E}{\partial T}\right)_p. $$ {#eq:ent-slope}
Với $E^\circ$, nó cho entropy chuẩn $\Delta S^\circ$.
:::

::: example ex:ent-two-points (Hai chấm, một entropy)
*Độ dốc.* $(219{,}04 - 225{,}57)/10 = \qty{-0.653}{mV/K}$.

*Entropy.* $1 \times 96{\,}485 \times (-0{,}653\times10^{-3}) = \qty{-63.0}{J/(K.mol)}$.

*Chắc đến đâu?* Giả sử mỗi lần đọc đúng đến 0,05 mV. Hai chỗ sai gộp lại là $0{,}05\sqrt2 = \qty{0.07}{mV}$ trên 10 K, tức là 0,7 J/(K mol).

*So sánh.* Các bảng có −62,5 J/(K mol) [@wagman1968; @wagman1969].
:::

Sai một phần trăm, với một nhiệt kế và một vôn kế.

## Một milivôn chứa bao nhiêu jun? {#sec:ent-volts-to-joules}

::: figure fig:ent-volts-to-joules {fig=p7-06-volts-to-joules width=1}
Một cái thước có ba thang. Một milivôn cho mỗi kelvin là 96,5 J/(K mol) với một electron, và 193 J/(K mol) với hai electron. Các dấu chỉ bốn cái pin của chương này. Tính từ [@wagman1968; @wagman1969].
:::

Hãy nhớ một con số: một milivôn cho mỗi kelvin đáng giá 96,5 J/(K mol) cho một electron. Entropy của các phản ứng thường cỡ 10 đến 200 J/(K mol). Vậy điện áp của các pin xê dịch vài phần mười milivôn cho mỗi kelvin. Thế là ít. Từ 10 đến 30 °C, một cái pin thắp đèn hầu như không nhận ra. Nhưng một vôn kế tốt thì nhận ra.

Điều đó cũng cho biết vì sao ở đây điện áp là một công cụ sắc đến thế. Nhiệt của một phản ứng là một tổng nhiều kilôjun, và entropy chỉ là phần nhỏ còn lại trong đó. Độ dốc thì không có phần lớn nào. Nó chính là entropy.

## Một động cơ làm bằng hai cái pin {#sec:ent-two-cells-engine}

Phép suy ra ấy ngắn. Có quá ngắn không? Đây là cách thứ hai, và cách này hoàn toàn không dùng năng lượng Gibbs.

Lấy hai cái pin như trên, một cái trong bể nước 20 °C và một cái trong bể nước 30 °C. Nối chúng chống lại nhau. Cái lạnh có điện áp cao hơn, 225,57 so với 219,04 mV. Vậy nó thắng. Nó chạy xuôi, và bắt cái ấm chạy ngược. Pin lạnh làm ra chất gì thì pin ấm dùng hết chất ấy.

::: figure fig:ent-two-cells-engine {fig=p7-06-two-cells-engine width=1}
Hai cái pin giống nhau, nối chống lại nhau. Với một mol electron, cả cặp cho 0,63 kJ công. Pin ấm lấy 19,1 kJ từ bể của nó, và pin lạnh trả 18,5 kJ cho bể của mình. Trên giấy, với một dòng điện rất nhỏ.
:::

Hãy mang các chất từ pin này sang pin kia. Sau một lúc, các chất chẳng có gì thay đổi. Vậy mà ta đã nhận được công:
$$ F\,(E_\text{lạnh} - E_\text{ấm}) = \qty{96485}{} \times \qty{6.53}{mV} = \qty{0.630}{kJ} $$
cho mỗi mol electron. Vậy cặp pin là một động cơ nhiệt. Nó có hai cái bể và không có nhiên liệu.

Với động cơ nhiệt, Carnot có một quy tắc, dù động cơ làm bằng gì đi nữa. Đó là @eq:one-carnot. Nếu động cơ chạy chậm đến mức lúc nào cũng có thể quay ngược lại, phần công của nó là $10/303{,}15 = 0{,}0330$. Vậy pin ấm phải lấy từ bể của nó nhiệt lượng
$$ q = \frac{\qty{0.630}{kJ}}{\qty{0.0330}{}} = \qty{19.1}{kJ}. $$
Nó lấy nhiệt ấy ở 303,15 K, và đó là một entropy bằng 63,0 J/K.

Con số của chúng ta lại hiện ra. Pin ấm chạy *ngược* và nhận vào 63,0 J/K. Vậy phản ứng chạy xuôi mất 63,0 J/K. Không ai đo nhiệt cả. Định luật thứ hai không cho cái pin lối nào khác.

(Chúng ta đã lướt qua một điều. Các chất phải được làm ấm và làm lạnh trên đường đi. Trên giấy, những chất đi lên lấy nhiệt này từ những chất đi xuống. Còn dư một phần nhỏ, và nó biến mất khi hai bể có nhiệt độ gần nhau hơn.)

## Vì sao ở đây nó giảm? {#sec:ent-why-it-falls}

::: figure fig:ent-tilt-the-lines {fig=p7-06-tilt-the-lines width=1}
Ba cái pin cùng có 222 mV ở 25 °C, với ba entropy khác nhau. Entropy quyết định độ nghiêng, còn điện áp ở một nhiệt độ không nói gì về nó. Tính cho một electron.
:::

Một cái pin mà phản ứng của nó *tăng* entropy thì có điện áp cao hơn khi ấm. Pin nào mất entropy thì có điện áp thấp hơn. Đó là quy tắc cũ của Le Chatelier, tính bằng milivôn: làm ấm thì có lợi cho bên nhiều entropy hơn.

Vì thế bạn thường nói được dấu trước khi đo. Trước hết hãy tìm chất khí.

::: figure fig:ent-entropy-before-after {fig=p7-06-entropy-before-after width=1}
Entropy của các chất tham gia trong pin của chúng ta, cho một mol electron. Trước: nửa mol hydrogen và một mol silver chloride. Sau: bạc và hai ion. Tổng giảm từ 161,5 xuống 99,0 J/(K mol). Số liệu từ [@wagman1968; @wagman1969].
:::

Trong pin của chúng ta, nửa mol khí biến mất, và mang theo 65 J/K. Hai ion được tự do, và có thể bạn nghĩ chúng sẽ trả lại phần lớn số ấy. Chúng cho 56,5 J/K, tính cho *cả hai*. Thế là ít, với một mol ion dương và một mol ion âm. Ở thể khí, một mol $\ce{HCl}$ có 187 J/(K mol).

::: figure fig:ent-ions-order-water {fig=p7-06-ions-order-water width=1}
Vì sao các ion trong nước có ít entropy đến thế. Bên trái: hydrogen chloride ở thể khí, 187 J/(K mol). Bên phải: cũng một mol ấy, thành ion trong nước, 56 J/(K mol). Các phân tử nước ở cạnh mỗi ion bị xoay hướng và bị giữ lại. Hình vẽ, không theo tỉ lệ. Các số từ [@wagman1968].
:::

Các ion phải trả tiền cho sự tự do của mình. Mỗi ion xoay hướng các phân tử nước quanh nó, và nước bị xoay hướng thì có ít cách sắp xếp hơn (@fig:ent-ions-order-water). Nhiều pin tạo ra ion mất entropy vì lí do này.

(Các bảng ghi 0 cho $\ce{H+}$ và 56,5 cho $\ce{Cl-}$. Đó là một thoả thuận, không phải số đo. Chỉ tổng của hai số là sự thật. Chương 14 sẽ hỏi ta đi xa hơn được đến đâu.)

::: figure fig:ent-check-which-slope {fig=p7-06-check-which-slope width=1}
Cho câu hỏi 1 và 2. Điện áp của ba cái pin theo nhiệt độ. Số electron ghi ở mỗi đường. Các pin này do chúng tôi tự nghĩ ra.
:::

::: check chk:the-slope-is-an-entropy
1. Entropy của mỗi phản ứng trong @fig:ent-check-which-slope mang dấu gì?
2. Phản ứng nào trong ba phản ứng có entropy thay đổi nhiều nhất? Hãy đếm trước khi trả lời.
3. Bạn viết phản ứng của pin chúng ta lớn gấp đôi, với $\ce{H2}$ và hai electron. Điện áp, độ dốc của nó và $\Delta S$ thay đổi thế nào?
4. Trong một cái pin, hai chất khí biến thành nước lỏng. Khi pin ấm lên, điện áp của nó tăng hay giảm?
:::
