---
title: Thăng giáng của năng lượng
source: content/P6-statistical-thermodynamics/12-ups-and-downs/02-the-wobble-of-the-energy.md
source_hash: 4c5656e6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mẫu đứng trong một cái kho và chia năng lượng với kho. Lúc thì một gói đi vào, lúc thì một gói đi ra. Nhiệt độ đã cố định, còn năng lượng thì không. Nó lên xuống đến đâu?

## Nhìn lại các tỉ lệ {#sec:ups-second-look}

Các trạng thái của cả mẫu có năng lượng $E_j$ và tỉ lệ $p_j$ (@def:prt-ensemble). Từ các tỉ lệ, bạn lấy được trung bình, và Chương 3 đã làm thế. Cũng từ các tỉ lệ ấy, bạn lấy được độ phân tán.

::: example ex:ups-two-states (Độ phân tán của một phân tử)
Một phân tử có hai trạng thái, 0 và 1 $kT$. Các tỉ lệ là 0,731 và 0,269. Năng lượng trung bình là 0,269 $kT$. Phương sai là phương sai của một đồng xu có xác suất 0,269:
$$ \sigma^2 = \qty{0.269}{}\times\qty{0.731}{}\ (kT)^2 = \qty{0.197}{}\,(kT)^2, \qquad \sigma = \qty{0.443}{}\,kT. $$
Bây giờ hãy tra nhiệt dung của phân tử này ở Chương 3 (@eq:prt-hump). Với $x = 1$, nó là
$$ \frac{C_V}{k} = \frac{\mathrm{e}}{(\mathrm{e}+1)^2} = \qty{0.197}{}. $$

*Nhìn lại.* Vẫn là con số ấy. Một bên là độ phân tán ở một nhiệt độ duy nhất. Bên kia nói bao nhiêu năng lượng đi vào khi nhiệt độ tăng. Vì sao hai thứ ấy lại biết đến nhau?
:::

Hãy thử những khoảng cách khác.

| Khoảng cách, $kT$ | Tỉ lệ ở trên $p$ | Phương sai $x^2p(1-p)$ | $C_V/k$ |
| ----: | ----: | ----: | ----: |
| 0,5 | 0,378 | 0,059 | 0,059 |
| 1 | 0,269 | 0,197 | 0,197 |
| 2 | 0,119 | 0,420 | 0,420 |
| 3 | 0,047 | 0,407 | 0,407 |
| 5 | 0,007 | 0,166 | 0,166 |

Table: Thăng giáng của một phân tử có hai trạng thái, tính bằng $(kT)^2$, và nhiệt dung của nó.

Vậy đó không phải là chuyện tình cờ của con số 1. Lí do là thế này. Khi mẫu ấm lên, mỗi tỉ lệ đều thay đổi. Trạng thái nào cao hơn năng lượng trung bình thì được thêm, trạng thái nào thấp hơn thì mất bớt. Nếu mọi trạng thái đều nằm gần trung bình thì chẳng trạng thái nào được thêm bao nhiêu. Nếu chúng trải ra thật rộng thì chỉ cần ấm lên một chút là rất nhiều năng lượng di chuyển.

::: derivation der:ups-energy (Thăng giáng chính là nhiệt dung) {lean="none: giải tích, đạo hàm của một tỉ lệ theo nhiệt độ"}
1. Một tỉ lệ là $p_j = \mathrm{e}^{-E_j/(kT)}/Q$. Lấy logarit rồi lấy đạo hàm. Phần thứ nhất cho $E_j/(kT^2)$. Phần thứ hai là đạo hàm của $\ln Q$, tức là $\langle E\rangle/(kT^2)$ (@eq:prt-energy):
$$ \frac{1}{p_j}\,\frac{\mathrm{d}p_j}{\mathrm{d}T} = \frac{E_j - \langle E\rangle}{kT^2}. $$ {#eq:ups-share-grows}
2. Nhiệt dung là sự thay đổi của năng lượng trung bình khi các mức đứng yên:
$$ C_V = \sum_j E_j\,\frac{\mathrm{d}p_j}{\mathrm{d}T} = \frac{1}{kT^2}\sum_j p_j\,E_j\,(E_j - \langle E\rangle). $$
3. Cái tổng ấy là $\langle E^2\rangle - \langle E\rangle^2$. Đó là phương sai của năng lượng.
:::

::: law law:ups-energy (Thăng giáng của năng lượng) {lean="none: suy luận ngay phía trên"}
Một mẫu có thể tích cố định đứng trong một cái kho có nhiệt độ $T$. Năng lượng của nó có độ lệch chuẩn $\sigma_E$, với
$$ \sigma_E^2 = kT^2\,C_V. $$ {#eq:ups-energy}
$C_V$ là nhiệt dung của cả mẫu, tính bằng J/K.
:::

Đọc từ phải sang trái, đó là một định luật về nhiễu. Đọc từ trái sang phải, đó là một cách đo. Ngồi yên, đừng thay đổi gì, và nhìn xem năng lượng chao ra sao. Bạn sẽ biết mẫu *sẽ* nhận bao nhiêu nhiệt nếu bạn làm nó ấm lên.

::: figure fig:ups-number {fig=p6-12-the-wobble-is-a-number width=1}
Năng lượng của 100 phân tử có hai trạng thái cách nhau 1 $kT$, lấy các gói từ kho rồi lại trả các gói về. Một chương trình đã chơi trò này bằng số ngẫu nhiên. Vạch ở giữa là trung bình, và dải màu là một lần độ phân tán về mỗi phía.
:::

Trong @fig:ups-number, trung bình là 27 gói, và độ phân tán 4,4 gói nói rằng $C_V = 19{,}7\,k$. Máy tính tìm nhiệt dung đúng theo cách ấy. Nó chơi ở một nhiệt độ và nhìn thăng giáng. Nó không bao giờ phải làm các phân tử của mình ấm lên.

## Vì sao bạn chưa từng thấy nó {#sec:ups-never-saw}

Năng lượng cộng lại với nhau, và $C_V$ cũng thế. Độ phân tán chỉ lớn theo căn bậc hai. Vì vậy *phần* mà năng lượng chao, so với chính nó, nhỏ dần khi mẫu lớn lên.

::: example ex:ups-energy-of-a-gas (Mười nguyên tử, một trăm, một mol)
$N$ nguyên tử đơn lẻ có $\langle E\rangle = \tfrac32NkT$ và $C_V = \tfrac32Nk$. Vậy
$$ \frac{\sigma_E}{\langle E\rangle} = \frac{\sqrt{\tfrac32N}\,kT}{\tfrac32N\,kT} = \sqrt{\frac{2}{3N}}. $$
Đó là 26 % với 10 nguyên tử, 8,2 % với 100 và 2,6 % với 1000. Một mol argon ở 25 °C có 3718 J, và năng lượng của nó chao $3{,}9\times10^{-9}$ J. Tức là một phần trong $10^{12}$ phần.

*Nhìn lại.* Không nhiệt kế nào thấy được thăng giáng của một mol. Vì thế P3 có thể nói về năng lượng của một mẫu như về *một* con số. Chất khí trong kho và chất khí trong một bình cách nhiệt hoàn hảo có cùng $U$, đủ cho mọi việc của nhà hoá học.
:::

::: figure fig:ups-ten-hundred {fig=p6-12-energy-of-10-100-1000 width=1}
Xác suất của mỗi năng lượng, với 10, 100 và 1000 nguyên tử của một chất khí, tính theo năng lượng trung bình. Cả ba đường cong có cùng diện tích.
:::

Lấy hai chất khí có cùng số phân tử ở cùng nhiệt độ. Chất nào chao nhiều hơn? Chất nào có nhiều chỗ cho năng lượng hơn. Nguyên tử argon chỉ bay. Phân tử iodine thì bay, quay và dao động, và nhiệt dung đẳng tích của nó là 28,57 J/(K mol) (@sec:stp-six), tức là 3,44 $k$ cho mỗi phân tử. Với 100 phân tử, hai độ phân tán là $\sqrt{150} = 12\,kT$ và $\sqrt{344} = 19\,kT$.

::: figure fig:ups-two-gases {fig=p6-12-two-gases-two-heats width=1}
Xác suất của mỗi độ lệch khỏi năng lượng trung bình, cho 100 nguyên tử argon và 100 phân tử iodine ở 25 °C. Nhiệt dung lớn hơn thì đường cong rộng hơn. Tính từ hai nhiệt dung.
:::

## Một khối nước nhỏ {#sec:ups-cube}

Bây giờ đến câu hỏi ở đầu chương. Khối lập phương nhỏ không có vách, nên thể tích và số phân tử của nó cũng thay đổi một chút. Ta bỏ qua điều ấy và chỉ cho nhiệt đi qua. Khối nước lấy nhiệt dung trong bảng, 4,18 J cho một gam và một độ [@wagman1968].

"Nhiệt độ của khối nước" nghĩa là gì khi năng lượng của nó cứ chao? Một nhiệt kế nhỏ hơn khối nước sẽ đọc năng lượng của nó ở khoảnh khắc này. Nếu khối nước giữ nhiều hơn trung bình $\sigma_E$ thì nhiệt kế chỉ cao hơn $\sigma_E/C$ độ:
$$ \sigma_T = \frac{\sigma_E}{C} = T\sqrt{\frac{k}{C}}. $$ {#eq:ups-sigma-t}

::: example ex:ups-cube-of-water (Mười nanômét)
Khối nước có thể tích $10^{-24}$ m³ và khối lượng $\qty{9.97e-22}{kg}$. Đó là 33 300 phân tử. Nhiệt dung của nó là
$$ C = \qty{9.97e-22}{kg}\times\qty{4180}{J/(kg.K)} = \qty{4.17e-18}{J/K}. $$
Vậy
$$ \sigma_T = \qty{298}{K}\times\sqrt{\frac{\qty{1.381e-23}{J/K}}{\qty{4.17e-18}{J/K}}} = \qty{0.54}{K}. $$

*Nhìn lại.* Nửa độ. Thế là một phân tử lớn trong nước sống giữa một vùng lúc thì ấm hơn nửa độ, lúc thì lạnh hơn nửa độ, suốt cả ngày, trong một cốc nước đứng yên.
:::

::: figure fig:ups-cube {fig=p6-12-cube-of-water width=1}
Một khối nước cạnh 10 nm trong một cốc nước. Nhiệt đi qua các mặt của nó, và nhiệt độ của nó lên xuống nửa độ. Đường cong bên phải cho thấy nó hay ở nhiệt độ nào.
:::

Cạnh dài gấp mười thì nước nhiều gấp nghìn, và thăng giáng nhỏ đi $\sqrt{1000} = 32$ lần. Ở một micrômét, nó chỉ còn nửa phần nghìn độ.

::: figure fig:ups-size {fig=p6-12-size-against-wobble width=1}
Nhiệt độ của một khối nước chao bao nhiêu, theo cạnh của nó. Cả hai trục đi theo luỹ thừa của mười. Dưới 2 nm, đường vẽ thành nét gạch: nhiều nhất chỉ còn vài trăm phân tử, và "nhiệt độ" mất dần ý nghĩa.
:::

::: pitfall pit:ups-which-c (Của cả mẫu)
Trong @eq:ups-energy là nhiệt dung của *mẫu*, tính bằng J/K. Đừng đặt vào đó con số cho một gam hay cho một mol. Nếu bảng cho $C$ của một mol thì trước hết hãy nhân nó với lượng chất tính bằng mol.
:::

::: figure fig:ups-check-wobble {fig=p6-12-check-which-wobbles-more width=1}
Năng lượng của hai mẫu trong cùng một kho, theo thời gian. Hai trung bình bằng nhau. Các đường cong do chúng tôi đặt ra.
:::

::: check chk:ups-which-wobbles
*(a)* Trong @fig:ups-check-wobble, mẫu nào có nhiệt dung lớn hơn, và lớn hơn chừng mấy lần? *(b)* Cả hai nhận 1000 $kT$ nhiệt. Cuối cùng mẫu nào ấm hơn? *(c)* Nước đá ở 0 °C nóng chảy, và nó nhận nhiệt mà không ấm lên. @eq:ups-energy nói gì về năng lượng của một cốc nước đá lẫn nước trong một kho ở đúng 0 °C?
:::
