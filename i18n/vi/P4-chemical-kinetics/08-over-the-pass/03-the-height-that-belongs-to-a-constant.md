---
title: Độ cao ứng với một hằng số
source: content/P4-chemical-kinetics/08-over-the-pass/03-the-height-that-belongs-to-a-constant.md
source_hash: edbc6a3b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phản ứng có hằng số tốc độ $10^{-4}$ mỗi giây ở nhiệt độ phòng. Ngọn đồi của nó cao bao nhiêu? Bạn không cần đồ thị và không cần nhiệt độ thứ hai cho việc này. Một hằng số là đủ, vì con số đứng trước như nhau với mọi phản ứng.

## Từ một hằng số đến một độ cao {#sec:pas-constant-to-height}

Hãy giải @eq:pas-eyring để tìm năng lượng Gibbs, với $\kappa = 1$.

::: definition def:pas-gibbs-energy-of-activation (Năng lượng Gibbs hoạt hoá) {lean="none: một định nghĩa"}
**Năng lượng Gibbs hoạt hoá** của một hằng số $k$ bậc một ở nhiệt độ $T$ là
$$ \Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}. $$ {#eq:pas-height}
Với một giai đoạn có $m$ hạt tham gia, $k\,(c^\circ)^{m-1}$ đứng vào chỗ của $k$. Giá trị này gắn với nhiệt độ ấy và với nồng độ chuẩn ấy.
:::

Vậy $\Delta G^\ddagger$ là một hằng số tốc độ trong bộ quần áo khác. Không có thông tin nào thêm vào và không có thông tin nào mất đi. Thế thì thay quần áo để làm gì? Vì ba lí do. Độ cao thì cộng với nhau, còn hằng số tốc độ thì nhân với nhau, và phần lớn chúng ta cộng giỏi hơn nhân. Độ cao so được với năng lượng Gibbs của các thung lũng, trên cùng một hình vẽ. Và độ cao là thứ mà một chương trình tính ra.

::: example ex:pas-heights-and-times (Một cái thước có hai mặt)
Với vài khoảng thời gian mà bạn biết, độ cao là bao nhiêu? Giả sử một phân tử trung bình đợi 1 giây, vậy $k = 1$ mỗi giây. Ở 25 °C, $RT = \qty{2.479}{kJ/mol}$, và
$$ \Delta G^\ddagger = \qty{2.479}{kJ/mol} \times \ln\left(\qty{6.21e12}{}\right) = \qty{2.479}{} \times \qty{29.46}{} = \qty{73.0}{kJ/mol}. $$
Những giá trị khác cũng ra như thế.

| Thời gian đợi trung bình, $1/k$ | $\Delta G^\ddagger$ ở 25 °C, kJ/mol |
| --- | --- |
| 1 nanô giây | 21,7 |
| 1 micrô giây | 38,8 |
| 1 mili giây | 55,9 |
| 1 giây | 73,0 |
| 1 giờ | 93,3 |
| 1 ngày | 101,2 |
| 1 năm | 115,8 |
| 1 thế kỉ | 127,2 |
| tuổi của Trái Đất | 171,0 |

Mỗi thừa số một nghìn trong thời gian tốn 17,1 kJ/mol, ba bậc thang 5,7 (@sec:hil-factor ở O1). Nếu bạn biết chu kì bán huỷ chứ không phải thời gian đợi trung bình thì $k = \ln 2/t_{1/2}$, và độ cao lớn hơn $RT\ln(1/\ln 2) = 0{,}9$ kJ/mol. Với chu kì bán huỷ một giờ, nó là 94,2 kJ/mol.
:::

Từ một giây đến tuổi của Trái Đất chưa đến 100 kJ/mol. Đó là lí do vì sao một sai lầm nhỏ trong độ cao tính được là một sai lầm lớn trong tốc độ. Một sai số 5,7 kJ/mol, nhỏ khi đặt cạnh bất kì liên kết nào, là một thừa số mười.

::: figure fig:pas-height-to-time {fig=p4-08-height-to-time width=1}
Một cái thước ở 25 °C. Phía trên là độ cao. Phía dưới là thời gian đợi trung bình của một phân tử, $1/k$.
:::

::: figure fig:pas-height-time-slider {fig=p4-08-height-time-slider width=1 interactive=height-time-slider}
Chu kì bán huỷ theo độ cao, ở ba nhiệt độ. Trên trang web bạn di chuyển độ cao rồi đọc hằng số và chu kì bán huỷ ở mỗi nhiệt độ. Hình tính ra.
:::

## Cùng một hằng số, một độ cao khác {#sec:pas-standard-state}

Với một phân tử tự mình phản ứng, độ cao là chắc chắn. Với hai hạt thì có một cái bẫy.

Một hằng số bậc hai có đơn vị, ví dụ L/(mol s). Không có logarit của một đơn vị. Vậy trước hết bạn phải chọn một nồng độ $c^\circ$ rồi nhân vào. Độ cao mà bạn nhận được là độ cao cho các hạt *ở nồng độ ấy*. Với các hạt loãng hơn, con đèo trông cao hơn, vì trước hết chúng phải tìm thấy nhau.

::: example ex:pas-two-standards (1 mol/L hay 1 bar?)
Trong một chất khí ở 25 °C, một giai đoạn của hai hạt có $k = \qty{1.0e6}{L/(mol.s)}$. Độ cao của nó là bao nhiêu?

*Với $c^\circ = 1$ mol/L*, $kc^\circ = \qty{1.0e6}{1/s}$, và $\Delta G^\ddagger = 2{,}479 \times \ln(6{,}21 \times 10^{6}) = \qty{38.8}{kJ/mol}$.

*Với áp suất 1 bar* cho mỗi loại hạt. Ở 25 °C, một chất khí 1 bar có $c^\circ = p/RT = \qty{0.0403}{mol/L}$. Bây giờ $kc^\circ = \qty{4.03e4}{1/s}$, và $\Delta G^\ddagger = \qty{46.7}{kJ/mol}$.

Hai độ cao khác nhau $RT\ln(1/0{,}0403) = \qty{8.0}{kJ/mol}$, một thừa số 25. Phản ứng vẫn thế, và hằng số cũng vậy. Nếu bạn giữ hai nồng độ này ở mọi nhiệt độ thì cả phần khác nhau đi vào entropy, $\qty{26.7}{J/(K.mol)}$.
:::

::: figure fig:pas-standard-state-matters {fig=p4-08-standard-state-matters width=1}
Một hằng số và hai độ cao. Chỗ bắt đầu của cái thước đã dời đi, chứ không phải con đèo.
:::

::: pitfall pit:pas-height-without-standard (Một độ cao không có chuẩn của nó)
"Rào năng lượng là 46,7 kJ/mol." Nếu có hai hạt gặp nhau thì câu này chưa xong. Các bảng cho chất khí hay dùng 1 bar, còn các bảng cho dung dịch dùng 1 mol/L. Trước khi so một độ cao tính được với một độ cao đo được, hãy tìm chuẩn. Nếu nó thiếu, bạn có thể sai một thừa số 25 ở 25 °C, và không con số nào trên trang giấy trông có vẻ sai.
:::

## Đường thẳng Eyring {#sec:pas-line}

$\Delta G^\ddagger$ đến từ một hằng số. Để có hai phần của nó thì bạn cần nhiều nhiệt độ. Chia @eq:pas-eyring cho $T$ rồi lấy logarit, cho một phân tử và với $\kappa = 1$:
$$ \ln\frac{k}{T} = \underbrace{\ln\frac{k_\mathrm{B}}{h} + \frac{\Delta S^\ddagger}{R}}_{\text{độ cao của đường thẳng ở } 1/T = 0} \; - \; \frac{\Delta H^\ddagger}{R}\cdot\frac{1}{T}. $$ {#eq:pas-line}
Nếu $\Delta H^\ddagger$ và $\Delta S^\ddagger$ không đổi theo nhiệt độ thì $\ln(k/T)$ theo $1/T$ là một đường thẳng. Độ dốc cho enthalpy. Chỗ đường thẳng gặp trục $1/T = 0$ cho entropy. Hằng số $\ln(k_\mathrm{B}/h)$ là 23,760, khi $k$ tính bằng 1/s và $T$ bằng K.

::: example ex:pas-1921 (Chất khí của năm 1921 một lần nữa)
Daniels và Johnston đo hằng số của $\ce{N2O5}$, chất khí tự vỡ ra, ở nhiều nhiệt độ [@daniels1921]. P2 vẽ đường thẳng Arrhenius qua năm giá trị trong số đó, và Chương 5 hỏi nó chắc chắn đến đâu (@ex:war-n2o5). Bây giờ chúng ta vẽ đường thẳng Eyring.

| $T$, K | 298,15 | 308,15 | 318,15 | 328,15 | 338,15 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | $3{,}383 \times 10^{-5}$ | $1{,}347 \times 10^{-4}$ | $4{,}983 \times 10^{-4}$ | $1{,}500 \times 10^{-3}$ | $4{,}867 \times 10^{-3}$ |
| $\ln(k/T)$ | −15,992 | −14,643 | −13,367 | −12,296 | −11,149 |

*Trước hết là hai điểm.* Lấy điểm đầu và điểm cuối. Độ dốc là $(-11{,}149 + 15{,}992)/(0{,}0029573 - 0{,}0033540) = -12\,207$ K. Vậy $\Delta H^\ddagger = 12\,207 \times 8{,}3145 = \qty{101.5}{kJ/mol}$. Ở $1/T = 0$, đường thẳng có độ cao $-15{,}992 + 12\,207/298{,}15 = 24{,}95$. Vậy $\Delta S^\ddagger = 8{,}3145 \times (24{,}95 - 23{,}76) = \qty{+10}{J/(K.mol)}$. Gộp lại ở 25 °C: $\Delta G^\ddagger = 101{,}5 - 298{,}15 \times 0{,}0099 = \qty{98.5}{kJ/mol}$.

*Cả năm điểm.* Đường thẳng tốt nhất qua mọi điểm cho $101{,}0 \pm 1{,}0$ kJ/mol, $8 \pm 3$ J/(K mol) và $98{,}50 \pm 0{,}08$ kJ/mol. Bạn tự vẽ nó ở @sec:the-line-of-1921.

Hãy nhìn sai số cuối cùng. Tổng được biết rõ hơn mười hai lần so với phần thứ nhất của nó. Sao lại có thể như thế?
:::

::: figure fig:pas-line-of-eyring {fig=p4-08-line-of-eyring width=0.9}
Đường thẳng Eyring qua năm hằng số của năm 1921 [@daniels1921]. Chấm: đo được. Đường: đường thẳng tốt nhất. Độ dốc là enthalpy.
:::

## Hai đường thẳng liên hệ với nhau thế nào {#sec:pas-link}

Với cùng năm hằng số ấy, đường thẳng Arrhenius cho $E_\mathrm{a} = \qty{103.6}{kJ/mol}$, còn đường thẳng Eyring cho $\Delta H^\ddagger = \qty{101.0}{kJ/mol}$. Giá trị nào đúng? Cả hai đều đúng, và chúng phải khác nhau. Trong định luật Arrhenius, thừa số $A$ đứng yên. Trong phương trình Eyring, thừa số đứng trước tăng theo $T$. Vậy một phần sự tăng của $k$ đã ở trong thừa số ấy rồi, và phần để lại cho hàm mũ ít hơn.

::: law law:pas-link-to-arrhenius (Mối liên hệ giữa hai đường thẳng) {evidence=lab:pas-eyring-1921 lean="none: đạo hàm của một logarit"}
Với một giai đoạn của một phân tử, và với mọi giai đoạn trong dung dịch,
$$ E_\mathrm{a} = \Delta H^\ddagger + RT, \qquad A = \mathrm{e}\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{\Delta S^\ddagger/R}, $$ {#eq:pas-link}
trong đó $T$ là nhiệt độ ở giữa các lần đo. Với $m$ hạt trong một chất khí, với một *áp suất* chuẩn, thì $E_\mathrm{a} = \Delta H^\ddagger + mRT$.
:::

::: derivation der:pas-link (Vì sao hiệu là RT) {lean="none: đạo hàm của một logarit"}
Năng lượng hoạt hoá là một độ dốc đo được, $E_\mathrm{a} = RT^2\,\mathrm{d}\ln k/\mathrm{d}T$ (@eq:war-measured-slope). Hãy thay @eq:pas-eyring vào. Logarit là
$$ \ln k = \text{hằng số} + \ln T - \frac{\Delta H^\ddagger}{RT}. $$
Độ dốc của nó theo $T$ là $1/T + \Delta H^\ddagger/RT^2$. Nhân với $RT^2$ và bạn có $E_\mathrm{a} = RT + \Delta H^\ddagger$.

*Thừa số.* Đặt $\Delta H^\ddagger = E_\mathrm{a} - RT$ vào @eq:pas-eyring. Khi ấy $\mathrm{e}^{-\Delta H^\ddagger/RT} = \mathrm{e}\cdot\mathrm{e}^{-E_\mathrm{a}/RT}$, và tất cả những gì đứng trước hàm mũ cuối cùng là $A$.

*Một chất khí.* Nếu chuẩn là một áp suất thì $c^\circ = p^\circ/RT$ nhỏ đi khi ấm lên. Điều này thêm vào $(1 - m)\ln c^\circ$, tăng như $(m - 1)\ln T$. Độ dốc có thêm $m - 1$ phần $RT$ nữa, vậy tất cả là $m$ phần.
:::

Hãy thử: ở giữa năm nhiệt độ là 318 K, và ở đó $RT = \qty{2.6}{kJ/mol}$. Và $103{,}6 - 2{,}6 = 101{,}0$. Hai đường thẳng kể cùng một câu chuyện (@fig:pas-two-lines-one-table).

::: figure fig:pas-two-lines-one-table {fig=p4-08-two-lines-one-table width=1}
Một cái bảng và hai đường thẳng. Bên trái là $\ln k$, bên phải là $\ln(k/T)$. Cả hai trông đều thẳng. Hai độ dốc khác nhau $RT$, tức 2,6 kJ/mol. Chấm: đo năm 1921 [@daniels1921].
:::

::: example ex:pas-factor (Một thừa số A bình thường là bao nhiêu?)
Một giai đoạn không có entropy hoạt hoá: con đèo có nhiều chỗ bằng thung lũng. $A$ của nó ở 25 °C là bao nhiêu?
$$ A = \mathrm{e}\,\frac{k_\mathrm{B}T}{h} = \qty{2.718}{} \times \qty{6.21e12}{1/s} = \qty{1.7e13}{1/s}. $$
Đó là lí do vì sao rất nhiều thừa số của các giai đoạn một phân tử nằm gần $10^{13}$ mỗi giây. Chất khí của năm 1921 có $4{,}8 \times 10^{13}$. Con số này lớn gấp 2,7 lần, vậy con đèo của nó rộng hơn thung lũng của nó một chút: $R\ln 2{,}7 = 8$ J/(K mol), như trước. (Chất khí này vỡ ra qua nhiều hơn một giai đoạn, nên độ cao của nó không thuộc về một con đèo riêng nào. @sec:the-line-of-1921 nói thêm.)
:::

::: check chk:the-height-that-belongs-to-a-constant
1. Một chất có chu kì bán huỷ 10 phút ở 25 °C. Con đèo cao bao nhiêu? Trước hết hãy đọc nó từ @fig:pas-check-height.
2. Một hằng số tăng từ $10^{-4}$ lên $10^{-3}$ mỗi giây ở cùng một nhiệt độ, nhờ một chất xúc tác. $\Delta G^\ddagger$ đã giảm bao nhiêu?
3. Hai bài báo cho 60,0 và 68,0 kJ/mol cho cùng một giai đoạn của hai phân tử khí ở 25 °C. Có nhất thiết một bài phải sai không?
4. Một giai đoạn trong nước có $E_\mathrm{a} = \qty{52.5}{kJ/mol}$ ở gần 25 °C. $\Delta H^\ddagger$ bằng bao nhiêu?
:::

::: figure fig:pas-check-height {fig=p4-08-check-height width=0.85}
Dành cho câu hỏi 1 của phần tự kiểm tra. Chu kì bán huỷ theo độ cao ở 25 °C. Hình tính ra.
:::

Enthalpy là phần độ cao mà bạn trả bằng hơi ấm. Phần kia, entropy, là gì, và vì sao nó có dấu?
