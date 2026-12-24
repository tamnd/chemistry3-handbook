---
title: Được bao nhiêu công?
source: content/P3-chemical-thermodynamics/06-two-energies/02-how-much-work.md
source_hash: 6fced58d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nhiều nhất mà một biến đổi có thể cho {#sec:gib-most-work}

Một quả bóng bay chứa hydrogen có thể cháy hết trong một giây, với một tiếng nổ và một ngọn lửa. Cũng lượng hydrogen ấy có thể đi qua một pin nhiên liệu và làm chạy một chiếc xe buýt. Chất khí vẫn thế, oxygen vẫn thế, và nước ở cuối cũng vẫn thế. @fig:gib-burn-or-cell cho thấy cả hai đường. Chiếc xe buýt có thể được nhiều nhất là bao nhiêu?

::: figure fig:gib-burn-or-cell {fig=p3-06-burn-or-cell width=1}
Một mol hydrogen đi hai đường giữa cùng hai trạng thái. Trong ngọn lửa, tất cả thoát ra thành nhiệt. Trong pin tốt nhất, phần lớn thoát ra thành công điện.
:::

Chương 4 có câu trả lời cho động cơ: phần được là $1 - T_\mathrm{c}/T_\mathrm{h}$, và phải có một nguồn nóng. Một cái pin không có nguồn nóng. Nó làm việc ở một nhiệt độ duy nhất, nhiệt độ của căn phòng. Vậy nó không phải là động cơ theo nghĩa của Chương 4, và giới hạn Carnot không nói gì về nó. Nhưng định luật thứ hai thì vẫn nói.

::: derivation der:gib-most-work (Công ở một nhiệt độ duy nhất) {lean="none: hai định luật và một lần thay thế"}
**Định luật thứ nhất.** Hệ nhận nhiệt và công: $\mathrm{d}U = \mathrm{d}q + \mathrm{d}w$. Công có hai phần. Một phần do không khí đẩy, $-p\,\mathrm{d}V$. Phần còn lại là mọi công khác, chẳng hạn công điện. Ta gọi nó là $\mathrm{d}w'$.

**Định luật thứ hai.** Theo @eq:gib-clausius-turned, nhiệt đi vào không thể nhiều hơn $T\,\mathrm{d}S$. Vậy
$$ \mathrm{d}U \le T\,\mathrm{d}S - p\,\mathrm{d}V + \mathrm{d}w'. $$

**$T$ và $p$ không đổi.** Chuyển hai số hạng đầu sang vế trái. Ở đó có $\mathrm{d}(U + pV - TS)$, và đó là $\mathrm{d}G$:
$$ \mathrm{d}G \le \mathrm{d}w'. $$
Công mà *bạn* nhận được là $-w'$. Đổi dấu:
$$ -w' \le -\Delta G. $$ {#eq:gib-most-work}

**Chỉ $T$ không đổi.** Chuyển $T\,\mathrm{d}S$ sang vế trái. Khi ấy toàn bộ công được tính, kể cả công của không khí:
$$ -w \le -\Delta A. $$ {#eq:gib-most-work-a}
Dấu bằng đúng với một đường đi chậm mà lúc nào cũng quay lại được.
:::

Nói bằng lời: $-\Delta G$ là công lớn nhất mà một biến đổi có thể cho ở nhiệt độ và áp suất không đổi, không kể công đẩy không khí. $-\Delta A$ là công lớn nhất thuộc mọi loại. Bây giờ bạn hiểu vì sao đại lượng của Helmholtz mang chữ cái đầu của từ tiếng Đức có nghĩa là công.

::: example ex:gib-hydrogen (Hydrogen: nhiệt hay công)
**Ranh giới** bao quanh cái pin cùng các chất khí của nó. Mọi thứ bắt đầu và kết thúc ở 25 °C và 1 bar: $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$, cho một mol nước.

**Các con số** lấy từ bảng CODATA [@cox1989]. Enthalpy là $\Delta H^\circ = -285{,}83$ kJ. Entropy là
$$ \Delta S^\circ = \qty{69.95}{} - \qty{130.68}{} - \tfrac12\times\qty{205.15}{} = \qty{-163.3}{J/K}. $$
Vậy $T\,\Delta S^\circ = 298{,}15\times(-0{,}1633) = -48{,}69$ kJ, và
$$ \Delta G^\circ = -\qty{285.83}{} + \qty{48.69}{} = \qty{-237.14}{kJ}. $$

**Trong ngọn lửa.** Công bằng không, và 285,8 kJ đi vào căn phòng dưới dạng nhiệt.

**Trong pin tốt nhất.** Tối đa 237,1 kJ thoát ra thành công điện. Còn 48,7 kJ kia đi vào căn phòng dưới dạng nhiệt, và chúng bắt buộc phải đi. Hệ mất 163,3 J/K. Căn phòng phải được thêm ít nhất chừng ấy, và muốn thế nó cần $298{,}15\times0{,}1633 = 48{,}69$ kJ.

**Phần được** là $237{,}14/285{,}83 = 0{,}830$. Một động cơ làm việc giữa một ngọn lửa và một căn phòng 25 °C mà muốn được 83,0 % thì ngọn lửa phải nóng ít nhất 1750 K, và không được có khoảng chênh nào ở bất cứ đâu.
:::

::: example ex:gib-methane (Khí thiên nhiên)
**Ranh giới** lại bao quanh cái pin: $\ce{CH4 + 2 O2 -> CO2 + 2 H2O(l)}$ ở 25 °C. Các bảng cho −890,4 kJ cho $\Delta H^\circ$ và −817,9 kJ cho $\Delta G^\circ$ [@cox1989; @wagman1968].

Phần được là $817{,}9/890{,}4 = 0{,}919$. Vậy cứ mỗi 100 J nhiệt của bếp gas thì đáng ra có thể được 91,9 J công. Nhà máy điện Bouchain ở cuối Chương 4 có phần được là 62 % [@wikipediacombinedcycle2026]. Những nhà máy như thế thường tính theo lượng nhiệt nhỏ hơn, lượng nhiệt khi hơi nước là sản phẩm cuối, 802,3 kJ. Nếu nhà máy này cũng làm vậy thì nó lấy được khoảng 56 J từ 100 J của ta.
:::

## Nhiệt không phải là giới hạn {#sec:gib-heat-is-no-limit}

@fig:gib-share-as-work xếp bốn nhiên liệu cạnh nhau. Phần được là 83,0 % với hydrogen, 91,9 % với methane, 96,7 % với methanol, và với carbon là 100,2 % [@wagman1968]. Một cái pin chạy bằng carbon có thể cho nhiều công hơn nhiệt của ngọn lửa. Có nhầm không?

::: figure fig:gib-share-as-work {fig=p3-06-share-as-work width=1}
Nhiệt của ngọn lửa và công lớn nhất cho một mol của bốn nhiên liệu, với nước lỏng ở cuối. Ở cặp cuối cùng, cột của công cao hơn.
:::

Không nhầm. Nhiệt là $-\Delta H$ và công lớn nhất là $-\Delta G$, và chênh nhau giữa chúng là $T\,\Delta S$. Nếu hệ được thêm entropy thì căn phòng được phép mất một ít, và nó trả bằng nhiệt. Lượng nhiệt này đi vào pin và đi ra thành công. Carbon chỉ cháy nửa chừng cho thấy điều đó rõ nhất: $\ce{C + 1/2 O2 -> CO}$. Nửa mol khí đi vào và một mol đi ra. Enthalpy giảm 110,5 kJ còn năng lượng Gibbs giảm 137,2 kJ. Trong trường hợp tốt nhất, pin lấy 26,6 kJ từ căn phòng, và tất cả thành công, như @fig:gib-more-work-than-heat cho thấy.

::: figure fig:gib-more-work-than-heat {fig=p3-06-more-work-than-heat width=1}
Một biến đổi làm tăng entropy của hệ. Pin tốt nhất cho 137,2 kJ công với một mol carbon. Trong số đó, 110,5 kJ đến từ carbon và 26,6 kJ đến từ căn phòng dưới dạng nhiệt.
:::

Điều này có vi phạm câu nói của Kelvin không? Sẽ vi phạm, nếu nhiệt của một nguồn duy nhất thành công và *không có kết quả nào khác*. Nhưng ở đây carbon đã thành carbon monoxide, một chất khí độc. Cái pin không trở về chỗ xuất phát, và không ai làm lại được trò này lần thứ hai với cùng chỗ carbon ấy.

## Vội thì phải trả giá {#sec:gib-haste}

"Nhiều nhất" là một lời nghiệt ngã. Bạn chỉ đạt đến giới hạn khi dòng điện nhỏ đến mức chiếc xe buýt không nhúc nhích. Lí do vẫn là lí do của Chương 4: một đường đi chậm thì quay lại được, còn một đường đi thật thì không (@sec:one-small-gap).

Một mô hình nhỏ cho thấy cái giá ấy. Giả sử điện áp tốt nhất là 1,23 V, và mỗi ampe ngốn mất 0,2 V ở bên trong pin. Với dòng điện $I$, pin đưa ra điện áp $1{,}23 - 0{,}2\,I$. Công cho một mol cũng giảm như thế, vì số electron đi qua vẫn vậy. Công suất bằng điện áp nhân với dòng điện, và nó có một đỉnh ở giữa. Ở đó một nửa công bị mất. @fig:gib-fast-loses có cả hai đường cong.

::: figure fig:gib-fast-loses {fig=p3-06-fast-loses width=1}
Một cái pin mô hình. So với công tốt nhất, phần được giảm dần từ 100 % khi dòng điện tăng. Công suất lúc đầu tăng rồi giảm. Ở đỉnh của nó, phần được là một nửa.
:::

Đằng sau mỗi cái pin đều có lựa chọn này: nhiều công, hay công nhanh. Pin thật mất mát theo nhiều kiểu hơn thế, và tập P7 sẽ tháo chúng ra từng phần.

## Đường và đôi chân {#sec:gib-muscle}

Một bắp cơ làm việc ở 37 °C, chỗ nào cũng vậy. Nó không có phía nóng và phía lạnh nào đáng kể, nên nó không thể là động cơ nhiệt. Nó là một loại máy khác, loại máy sống bằng $\Delta G$. Với một mol glucose cháy thành carbon dioxide và nước lỏng, $\Delta H^\circ = -2805{,}0$ kJ [@nistglucose2026]. Các entropy trong bảng cho $\Delta S^\circ = +262{,}3$ J/K [@nistglucose2026; @cox1989], nên ở 25 °C

$$ \Delta G^\circ = -\qty{2805.0}{} - \qty{298.15}{}\times\qty{0.2623}{} = \qty{-2883.2}{kJ}. $$

Với một gam thì là $2883{,}2/180{,}16 = 16{,}0$ kJ. Bao nhiêu trong số đó thành công là chuyện phải hỏi bắp cơ, không phải hỏi định luật. @fig:gib-muscle-account tính với một phần tư, một con số tròn do chúng tôi chọn cho một chuyến đạp xe vất vả. Khi ấy 4,0 kJ nâng bạn lên. Enthalpy của một gam ấy giảm $2805{,}0/180{,}16 = 15{,}6$ kJ, nên phần còn lại, $15{,}6 - 4{,}0 = 11{,}6$ kJ, làm bạn và căn phòng nóng lên. Vì thế mà bạn đổ mồ hôi.

::: figure fig:gib-muscle-account {fig=p3-06-muscle-account width=1}
Một gam glucose trong đôi chân. Năng lượng Gibbs đặt ra công lớn nhất. Phần được một phần tư là một giả định cho hình vẽ này.
:::

::: check chk:gib-work
1. Ở @fig:gib-check-most-work, một cái pin cho 180 kJ công với một mol, và $\Delta G$ của nó là −200 kJ. Có được phép không? Còn 210 kJ thì sao?
2. Với cái pin này, $\Delta H = -230$ kJ. Bao nhiêu nhiệt đi vào căn phòng khi nó chạy chậm hết mức? Và bao nhiêu khi nó cạn đi mà không sinh công nào?
3. Một phản ứng ngoài không khí có $\Delta G = 0$. Nó cho được bao nhiêu công?
4. Vì sao giới hạn Carnot không áp dụng cho một cái pin?
:::

::: figure fig:gib-check-most-work {fig=p3-06-check-most-work width=0.85}
Một cái pin với các con số của nó, cho câu tự kiểm tra ở trên.
:::
