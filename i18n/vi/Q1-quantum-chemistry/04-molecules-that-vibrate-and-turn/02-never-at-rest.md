---
title: Không bao giờ đứng yên
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/02-never-at-rest.md
source_hash: 11b78dc4
translator: agent:vi-2026-12
reviewed_by: ""
---

Bậc thấp nhất nằm trên đáy nửa bước. Phương trình nói thế. Nhưng phương trình nói thế thì chưa phải là một lí do. Vì sao hai nguyên tử không thể ngồi ở điểm thấp nhất của thung lũng, đúng khoảng cách, mà không chuyển động?

Vì như thế là hai thứ cùng xác định một lúc. "Đúng khoảng cách" là một vị trí xác định. "Không chuyển động" là một động lượng xác định, bằng không. Chương 3 có cái giá cho chuyện này.

## Đứng yên thì giá bao nhiêu {#sec:vib-rest-costs}

Giả sử liên kết có độ trải $\Delta x$ quanh độ dài tốt nhất của nó. Khi đó động lượng của nó có độ trải ít nhất là $\hbar/(2\Delta x)$, mà động lượng trải ra thì là năng lượng chuyển động. Vậy vị trí xác định phải trả giá bằng chuyển động. Đám mây rộng cũng phải trả bằng năng lượng, vì nó leo lên hai vách của thung lũng. Bạn đã biết kiểu cân bằng này từ kích thước của nguyên tử hydrogen ở Chương 1. Chỉ có cái giá thứ hai là mới.

::: derivation der:vib-two-costs (Độ trải rẻ nhất)
Trung bình của $x$ và trung bình của động lượng đều bằng không. Năng lượng chuyển động trung bình là $(\Delta p)^2/(2m_\mathrm{r})$, và nó ít nhất là $\hbar^2/(8m_\mathrm{r}(\Delta x)^2)$. Năng lượng trung bình của lò xo là $\tfrac12k_\mathrm{f}(\Delta x)^2$. Tổng của chúng là
$$ E \ge \frac{\hbar^2}{8m_\mathrm{r}(\Delta x)^2} + \tfrac12k_\mathrm{f}(\Delta x)^2 . $$ {#eq:vib-two-costs}
Tích của hai số hạng không phụ thuộc vào $\Delta x$. Nó bằng $\hbar^2k_\mathrm{f}/(16m_\mathrm{r}) = (\hbar\omega/4)^2$. Hai số có tích cố định thì tổng nhỏ nhất khi chúng bằng nhau, nên mỗi số là $\hbar\omega/4$, và
$$ E \ge \tfrac12\hbar\omega, \qquad (\Delta x)^2 = \frac{\hbar}{2m_\mathrm{r}\omega} . $$ {#eq:vib-spread}
:::

Đây chính là kết quả của hình chuông, mà không cần đến phương trình sóng. Nó còn nói thêm một điều. Hình chuông trả đúng cái giá thấp nhất mà giới hạn của Chương 3 cho phép, nên không hàm nào làm tốt hơn được.

Hãy nhìn các con số cho $\ce{H2}$ trong @fig:vib-rest-costs-energy. Với độ trải 8,7 pm, mỗi khoản là 13,2 kJ/mol. Ép đám mây còn một nửa thì lò xo bớt được 9,9 kJ/mol, nhưng chuyển động đòi thêm 39,5 kJ/mol. Đứng yên ở đáy là độ trải bằng không, và cái giá của nó không có giới hạn.

::: figure fig:vib-rest-costs-energy {fig=q1-04-rest-costs-energy width=0.95}
Hai khoản của một liên kết trong $\ce{H2}$ và tổng của chúng. Đám mây hẹp trả bằng chuyển động, đám mây rộng trả bằng lò xo. Tổng có một điểm thấp nhất, và điểm ấy không ở số không.
:::

::: definition def:vib-zero-point-energy (Năng lượng điểm không) {lean="none: một định nghĩa"}
**Năng lượng điểm không** của một liên kết là năng lượng của mức thấp nhất, tính từ điểm thấp nhất của thung lũng. Với một lò xo, đó là $\tfrac12\hbar\omega$.
:::

Bây giờ bạn trả lời được câu hỏi mở đầu. Sự rung ở 0 K không phải là nhiệt còn sót lại. Nhiệt là năng lượng mà một vật cho đi được, còn một phân tử ở trạng thái thấp nhất thì không có gì để cho. Không có mức nào ở dưới. Muốn lấy 26 kJ/mol ấy ra, bạn phải đưa liên kết vào một trạng thái không tồn tại. Tập P3 đã gặp đúng điều này ở cả một tinh thể: ở 0 K, sự lựa chọn giữa các trạng thái không còn, nhưng chuyển động của trạng thái thấp nhất thì vẫn còn (@fig:low-stillness).

## Liên kết không bao giờ có độ dài xác định {#sec:vib-never-sharp}

Một bảng số liệu nói liên kết của $\ce{H2}$ dài 74,1 pm. Con số này nghĩa là gì, khi khoảng cách không lần nào giống lần nào?

::: example ex:vib-width-of-a-bond (Liên kết của $\ce{H2}$ trải rộng bao nhiêu?)
Các hằng số của $\ce{H2}$ cho $\omega = \qty{8.290e14}{1/s}$ [@huberherzberg2026], và $m_\mathrm{r}$ bằng nửa nguyên tử H, $\qty{8.3677e-28}{kg}$. Vậy
$$ (\Delta x)^2 = \frac{\hbar}{2m_\mathrm{r}\omega} = \frac{\qty{1.05457e-34}{J.s}}{2 \times \qty{8.3677e-28}{kg} \times \qty{8.290e14}{1/s}} = \qty{7.601e-23}{m^2}. $$
Độ trải là căn bậc hai của số này, 8,72 pm. Đó là 12 % độ dài. $\ce{D2}$ có khối lượng gấp đôi, và độ trải của nó là 7,3 pm.
:::

@fig:vib-bond-is-never-sharp vẽ cả hai đám mây. Nếu có một chớp tia X chụp được từng phân tử một, nó sẽ thấy một phân tử $\ce{H2}$ ở 65 pm, phân tử kế tiếp ở 82 pm, và cứ một trăm phân tử thì có một nằm ngoài khoảng từ 52 đến 97 pm. Con số trong bảng là điểm thấp nhất của thung lũng. Không phân tử nào ngồi yên ở đó.

::: figure fig:vib-bond-is-never-sharp {fig=q1-04-bond-is-never-sharp width=0.95}
Xác suất của mỗi khoảng cách trong $\ce{H2}$ và trong $\ce{D2}$ ở trạng thái thấp nhất, với một lò xo hoàn hảo. Phân tử nặng hơn có đám mây hẹp hơn, quanh cùng một chỗ giữa.
:::

Ở phần lớn các liên kết, đám mây hẹp hơn. $\ce{CO}$, $\ce{N2}$ và $\ce{O2}$ có độ trải từ 3,2 đến 3,7 pm, chừng 3 % độ dài. Cũng vì thế mà tấm ảnh tia X của một tinh thể không bao giờ cho thấy những nguyên tử sắc nét, dù tinh thể lạnh đến đâu.

## Vẫn thung lũng ấy, khối lượng khác {#sec:vib-isotopes}

Deuterium (đơteri) có một proton, giống như hydrogen. Một phân tử $\ce{D2}$ có cùng các điện tích như $\ce{H2}$ và cùng hai electron. Vì thế các electron làm ra cùng một thung lũng: cùng độ sâu, cùng điểm thấp nhất, cùng $k_\mathrm{f}$. Chỉ có khối lượng là mới (@fig:vib-same-curve-two-masses).

::: figure fig:vib-same-curve-two-masses {fig=q1-04-same-curve-two-masses width=1}
Một thung lũng và hai mức thấp nhất. Với cả hai phân tử, thung lũng sâu 458 kJ/mol. Phân tử nặng bắt đầu ở chỗ thấp hơn, nên đường ra của nó dài hơn. Tính ra từ các hằng số của hai phân tử [@huberherzberg2026].
:::

::: example ex:vib-hydrogen-at-zero (Phá $\ce{D2}$ mất bao nhiêu?)
Từ các hằng số của hai phân tử, với số hiệu chỉnh nhỏ ở @sec:vib-first-correction, mức thấp nhất nằm trên đáy 25,96 kJ/mol ở $\ce{H2}$ và 18,45 kJ/mol ở $\ce{D2}$. Cả hai khởi hành trong cùng một thung lũng và đến cùng một nơi, là hai nguyên tử tự do. Vậy $\ce{D2}$ cần thêm
$$ \qty{25.96}{} - \qty{18.45}{} = \qty{7.51}{kJ/mol} $$
Phá $\ce{H2}$ từ mức thấp nhất của nó tốn 432,07 kJ/mol [@liu2009]. Với $\ce{D2}$, ta dự đoán 439,6.

Có đúng thế không? Một bảng lập từ nhiệt của các chất khí thật ở 25 °C ghi 435,9 kJ/mol cho $\ce{H2}$ và 443,3 cho $\ce{D2}$ [@wagman1982]. Hai số chênh nhau 7,4.
:::

Đây là câu trả lời cho câu hỏi ở đầu chương. $\ce{D2}$ cần nhiều năng lượng hơn, còn điểm thấp nhất của đường cong thì không nhúc nhích. Nếu bạn đã viết rằng liên kết trong $\ce{D2}$ bền hơn, thì theo một nghĩa bạn đúng, và theo một nghĩa khác bạn sai. Phá nó tốn hơn. Nhưng lò xo của nó vẫn thế, chỉ lệch 0,2 % trong bảng của chúng ta: 575 và 576 N/m.

Trong @fig:vib-swap-the-isotope, khối lượng thay đổi từng bước một. HD nằm giữa hai phân tử kia. Một phân tử gồm hai nguyên tử nặng vô hạn sẽ nằm yên ở đáy, và chỉ phân tử như thế mới nằm yên.

::: figure fig:vib-swap-the-isotope {fig=q1-04-swap-the-isotope interactive=swap-the-isotope width=1}
Mức thấp nhất của $\ce{H2}$, HD, $\ce{D2}$ và $\ce{T2}$ trong cùng một thung lũng, và năng lượng cần để phá mỗi phân tử. Nguyên tử càng nặng, phân tử ngồi càng sâu. Trong bản web, bạn có thể chọn từng hạt nhân, và các con số ở đó tính ra từ đường cong.
:::

## Tỉ số của hai vạch {#sec:vib-ratio}

Đồng vị cho bạn một phép thử cả bức tranh này, vì nó đổi một chữ trong @eq:vib-ladder và để nguyên chữ kia.

::: example ex:vib-isotope-line (Vạch của $\ce{DCl}$ ở đâu?)
Với chlorine-35, khối lượng rút gọn của $\ce{HCl}$ và $\ce{DCl}$ là 0,9796 u và 1,9044 u. Nếu lò xo như nhau thì tỉ số của hai bước là
$$ \sqrt{\frac{\qty{1.9044}{u}}{\qty{0.9796}{u}}} = \qty{1.394}{} . $$
$\ce{HCl}$ có vạch ở 2886 cm⁻¹, nên với $\ce{DCl}$ ta dự đoán $2886/1{,}394 = 2070$ cm⁻¹. Các hằng số đo được cho 2091 cm⁻¹ [@huberherzberg2026]. Tỉ số là 1,380.
:::

Bức tranh đúng đến một phần trăm. Khối lượng của nguyên tử D gấp đôi H, nhưng tỉ số không phải là 2, cũng không hẳn là $\sqrt2$, vì chlorine cũng chuyển động một chút. Còn một phần trăm cuối cùng thì không phải là sai số của phép đo (@fig:vib-ratio-of-lines). Nguyên tử nhẹ dao động rộng hơn và lên cao hơn trong thung lũng, ở chỗ một liên kết thật không còn là parabol nữa. Mục sau sẽ đo chuyện này.

::: figure fig:vib-ratio-of-lines {fig=q1-04-ratio-of-lines width=0.95}
Bước đầu tiên của $\ce{HCl}$ và của $\ce{DCl}$. Vòng tròn chỉ chỗ mà một lò xo hoàn hảo sẽ đặt vạch của $\ce{DCl}$. Vạch thật nằm cao hơn 21 cm⁻¹.
:::

## Ai rung ở nhiệt độ phòng? {#sec:vib-who-shakes}

Ở 0 K, mọi phân tử đều ở bậc thấp nhất. Một căn phòng ấm làm được gì? Hai mức cách nhau $\Delta E$ chia nhau các phân tử theo tỉ số $\mathrm{e}^{-\Delta E/(k_\mathrm{B}T)}$ (@eq:cha-boltzmann trong F1). Ở 25 °C, $k_\mathrm{B}T$ ứng với 207 cm⁻¹.

::: example ex:vib-who-shakes (Hydrogen chloride và iodine)
Với $\ce{HCl}$, bước đầu tiên là 2886 cm⁻¹:
$$ \mathrm{e}^{-2886/\qty{207.2}{}} = \qty{8.9e-7}{} . $$
Trong một triệu phân tử thì có một ở bậc thứ hai. Với $\ce{I2}$, bước là 213,3 cm⁻¹:
$$ \mathrm{e}^{-\qty{213.3}{}/\qty{207.2}{}} = \qty{0.357}{} . $$
Cứ 100 phân tử ở bậc thấp nhất thì có 36 phân tử ở bậc thứ hai. Các bậc trên nữa cũng giữ một số. Tính cả thảy, 36 % các phân tử iodine (iot) rung nhiều hơn mức tối thiểu.
:::

Vậy với phần lớn các phân tử nhỏ, một căn phòng ấm vẫn là nơi lạnh. Liên kết của chúng ở trạng thái thấp nhất, mùa hè cũng như mùa đông, và năng lượng điểm không là tất cả sự rung mà chúng có. @fig:vib-table-of-bonds ghi chín phân tử như thế.

::: figure fig:vib-table-of-bonds {fig=q1-04-table-of-bonds width=1}
Chín phân tử hai nguyên tử: bước đầu tiên, hằng số lực, năng lượng điểm không và độ trải của liên kết. Tính cho cuốn sách này từ các hằng số đo được [@huberherzberg2026]. Các hằng số lực đã có số hiệu chỉnh của mục sau.
:::

::: check chk:vib-rest
1. Một liên kết trở nên cứng gấp bốn, còn các khối lượng giữ nguyên. Năng lượng điểm không và độ trải thay đổi thế nào?
2. Một người bạn nói: "Ở 0 K, phân tử $\ce{H2}$ vẫn rung vì không thể đạt tới 0 K." Bạn trả lời thế nào?
3. Trong một phản ứng, một liên kết O−H của nước bị phá, còn trong nước nặng thì đó là một liên kết O−D (@fig:vib-check-heavy-water). Hai thung lũng và đỉnh đồi đều như nhau. Phản ứng nào chậm hơn, nếu ở đỉnh đồi liên kết lỏng đến mức sự rung của riêng nó hầu như không đáng kể?
:::

::: figure fig:vib-check-heavy-water {fig=q1-04-check-heavy-water width=0.9}
Dành cho câu hỏi thứ ba. Một ngọn đồi, và hai liên kết khởi hành từ hai độ cao khác nhau.
:::
