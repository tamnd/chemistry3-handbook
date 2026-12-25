---
title: G thay đổi thế nào
source: content/P3-chemical-thermodynamics/06-two-energies/05-how-g-moves.md
source_hash: 8bd6a12f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Theo nhiệt độ thì đi xuống {#sec:gib-g-against-t}

$G$ là thứ quyết định, nên biết nó thay đổi thế nào là việc đáng công. Theo @eq:gib-slopes, độ dốc thứ nhất là $-S$. Một entropy đếm từ không kelvin thì không bao giờ nhỏ hơn không. Vậy với chất nào thì đường của $G$ theo $T$ cũng đi xuống, và entropy càng tăng thì đường ấy càng dốc.

@fig:gib-g-against-t vẽ nước ở ba dạng, dưới 1 bar. Cả ba đường đều đi xuống. Nước đá có entropy nhỏ nhất nên đường của nó thoải nhất. Hơi nước có entropy lớn nhất, và đường của nó lao xuống. Ở mỗi nhiệt độ, đường thấp nhất thắng, vì khi $T$ và $p$ không đổi thì chất đi đến chỗ $G$ thấp nhất. Bên trái là nước đá, ở giữa là nước lỏng, bên phải là hơi nước.

::: figure fig:gib-g-against-t {fig=p3-06-g-against-t width=1}
$G$ của một mol nước ở ba dạng, dưới 1 bar. Đường thấp nhất là dạng mà bạn gặp. Hình nhỏ phóng to chỗ cắt nhau ở 0 °C, nơi hai đường gặp nhau theo một góc hẹp.
:::

Chỉ nhìn một lần, hình này giải thích vì sao mỗi chất tinh khiết nóng chảy ở một nhiệt độ xác định. Hai đường cắt nhau ở một điểm chứ không phải trên cả một khoảng. Nó cũng cho biết vì sao khi bạn làm ấm mọi thứ lên thì chất rắn đến đầu tiên và chất khí đến cuối cùng. Một đường dốc hơn chỉ có thể thắng ở bên phải. @fig:gib-slope-is-entropy cho thấy các độ dốc: khoảng 41 J/K với nước đá ở 0 °C, 63 J/K với nước lỏng ở 0 °C, 87 J/K với nước lỏng ở 100 °C và 196 J/K với hơi nước.

::: figure fig:gib-slope-is-entropy {fig=p3-06-slope-is-entropy width=1}
Độ dốc của ba đường chính là các entropy. Bước nhảy từ nước lỏng sang hơi nước lớn gấp năm lần bước nhảy từ nước đá sang nước lỏng.
:::

## Theo áp suất thì đi lên {#sec:gib-g-against-p}

Độ dốc thứ hai là $V$, mà một thể tích thì luôn lớn hơn không. Vậy $G$ tăng theo áp suất. Với chất lỏng, thể tích hầu như không đổi, và ta có một đường thẳng:

$$ \Delta G = V\,(p_2 - p_1). $$ {#eq:gib-g-liquid}

Với khí lí tưởng, thể tích của một mol là $RT/p$. Cộng dồn các bước nhỏ $RT\,\mathrm{d}p/p$ từ $p_1$ đến $p_2$ thì được một logarit:

$$ \Delta G = RT\ln\frac{p_2}{p_1}. $$ {#eq:gib-g-gas}

::: example ex:gib-press-water (Từ 1 đến 100 bar)
**Ranh giới** bao quanh một mol ở 25 °C.

**Nước lỏng.** Thể tích trung bình của nó giữa hai áp suất là 18,03 cm³. Vậy
$$ \Delta G = \qty{18.03e-6}{}\times99\times10^5 = \qty{178.5}{J} = \qty{0.179}{kJ}. $$

**Một khí lí tưởng.** $\Delta G = 8{,}314\times298{,}15\times\ln 100 = \qty{11.4}{kJ}$.

Chất khí được thêm gấp 64 lần. Ở 25 °C, đó cũng là công lớn nhất mà chất khí cho được trên đường về. Theo @eq:gib-most-work-a, công ấy là $-\Delta A$, và trong một khí lí tưởng ở một nhiệt độ thì $pV$ không đổi, nên $\Delta A = \Delta G$.
:::

@fig:gib-g-against-p vẽ cả hai đường cong. Đứng cạnh chất khí, chất lỏng trông như nằm ngang. Vì thế, khi một chất lỏng hay một chất rắn phản ứng thì chẳng ai hỏi đến áp suất, còn khi một chất khí phản ứng thì ai cũng hỏi.

::: figure fig:gib-g-against-p {fig=p3-06-g-against-p width=1}
Phần tăng của $G$ theo áp suất cho một mol khí lí tưởng và một mol nước lỏng ở 25 °C. Độ dốc là thể tích: lớn và nhỏ dần với chất khí, nhỏ và không đổi với chất lỏng.
:::

Logarit thì hỏi đến tỉ số. Từ 1 đến 10 bar, từ 10 đến 100 hay từ 0,01 đến 0,1, lần nào $G$ cũng tăng cùng một lượng, $RT\ln10 = 5{,}71$ kJ ở 25 °C. @fig:gib-ten-times-the-pressure là một cầu thang gồm những bậc như thế. Bạn sẽ còn gặp lại con số 5,71 kJ: khắp nơi trong hoá học, đó là giá của một thừa số 10, kể cả trong một hằng số cân bằng.

::: figure fig:gib-ten-times-the-pressure {fig=p3-06-ten-times-the-pressure width=1}
Ở 25 °C, áp suất tăng gấp mười thì một mol khí phải trả 5,71 kJ, bất kể bạn bắt đầu ở đâu.
:::

## Áp suất dời được chỗ cắt nhau {#sec:gib-crossing}

Hãy nén nước đá và nước lỏng ở −1 °C. Dưới 1 bar, nước đá có $G$ thấp hơn, thấp hơn 22 J cho một mol. Cả hai đường đều đi lên theo áp suất. Nhưng nước đá có thể tích lớn hơn, 19,65 so với 18,02 cm³, nên đường của nó lên nhanh hơn. Đến một áp suất nào đó thì $G$ của nước đá đuổi kịp $G$ của nước lỏng, và nước đá tan, dù nhiệt độ ở dưới không. @exr:gib-pressed-ice để bạn tính áp suất ấy. Với phần lớn các chất, chất rắn lại có thể tích *nhỏ hơn*, và áp suất giữ nó ở thể rắn. Chương 9 vẽ một tấm bản đồ của tất cả những chỗ cắt nhau như thế.

## Độ dốc của G chia T là một lượng nhiệt {#sec:gib-gibbs-helmholtz}

Còn một độ dốc nữa, và nó được dùng nhiều hơn cả. Người ta thường đo một phản ứng ở vài nhiệt độ, mỗi lần được một $\Delta G$. Nhiệt của phản ứng có nằm khuất trong đó không?

::: derivation der:gib-gibbs-helmholtz (Một lượng nhiệt không cần nhiệt lượng kế)
Chia $G$ cho $T$ và hỏi độ dốc theo $T$ khi áp suất không đổi:
$$ \frac{\partial}{\partial T}\left(\frac{G}{T}\right)_p = \frac1T\left(\frac{\partial G}{\partial T}\right)_p - \frac{G}{T^2} = -\frac{S}{T} - \frac{G}{T^2} = -\frac{TS + G}{T^2} = -\frac{H}{T^2}. $$
Một bước nhỏ của $1/T$ là $-\mathrm{d}T/T^2$. Vậy dấu trừ và $T^2$ biến mất khi ta lấy $1/T$ làm trục:
$$ \left(\frac{\partial (G/T)}{\partial (1/T)}\right)_p = H. $$ {#eq:gib-gibbs-helmholtz}
Công thức đúng với mỗi chất, nên cũng đúng với một hiệu: độ dốc của $\Delta G/T$ theo $1/T$ là $\Delta H$.
:::

::: lean der:gib-gibbs-helmholtz
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra cả hai dạng, độ dốc của $G/T$ theo $T$ và độ dốc theo $1/T$, ở áp suất không đổi và với mọi nhiệt độ lớn hơn không. Có hai điều được đưa vào: độ dốc của $G$ theo $T$ là $-S$, và $H = G + TS$.
:::

Đó là phương trình Gibbs-Helmholtz. Hãy thử nó với nước đang bay hơi. Nước đứng cân bằng cạnh hơi của nó khi cả hai có cùng một $G$. Khi ấy $\Delta G^\circ$ của hơi ở 1 bar chỉ là đoạn leo từ áp suất hơi $p$ lên đến 1 bar, $\Delta G^\circ = RT\ln(\qty{1}{bar}/p)$. Vậy một cái áp kế đo được $\Delta G^\circ/T$.

::: example ex:gib-vapour (Áp kế tìm ra một lượng nhiệt)
**Ranh giới** bao quanh một mol nước thành hơi. Áp suất hơi là 31,70 mbar ở 25 °C và 385,97 mbar ở 75 °C [@iapws1992].

**Hai giá trị.** Tính $\Delta G^\circ/T$. Ở 25 °C, nó là $8{,}314\times\ln(1/0{,}03170) = 28{,}70$ J/K, và ở 75 °C, nó là $8{,}314\times\ln(1/0{,}38597) = 7{,}91$ J/K.

**Độ dốc.** $1/T$ là 3,3540 và 2,8723, tính bằng đơn vị $10^{-3}$ K⁻¹. Vậy độ dốc là
$$ \frac{\qty{28.70}{} - \qty{7.91}{}}{(\qty{3.3540}{}-\qty{2.8723}{})\times10^{-3}} = \qty{43.2}{kJ/mol}, $$
và đó là $\Delta H^\circ$. Nhiệt lượng kế cho 44,0 kJ/mol ở 25 °C và 40,7 kJ/mol ở 100 °C (@chk:gibbs có giá trị thứ nhất). Đoạn thẳng của ta nằm giữa hai nhiệt độ ấy, và độ dốc của nó cũng nằm giữa hai giá trị. Ở đây không ai đo nhiệt cả.
:::

@fig:gib-g-over-t có năm điểm như thế. Ở Chương 13, cũng độ dốc này cho nhà hoá học biết hơi ấm có giúp một phản ứng hay không, còn ở tập P7 thì một cái vôn kế thay chỗ cho áp kế.

::: figure fig:gib-g-over-t {fig=p3-06-g-over-t width=1}
Nước và hơi của nó từ 0 đến 100 °C. Các điểm lấy từ áp suất hơi. Độ dốc của chúng là nhiệt bay hơi. Đường này gần như thẳng, vì trên cả quãng ấy nhiệt bay hơi chỉ thay đổi một phần mười.
:::

::: check chk:gib-moves
1. Ở @fig:gib-check-lines, ba đường của $G$ theo $T$ thuộc về cùng một chất. Đường nào là chất khí? Chất lỏng bền giữa hai nhiệt độ nào?
2. Ở 25 °C, áp suất gấp mười thì phải trả 5,71 kJ. Gấp một nghìn lần thì phải trả bao nhiêu?
3. Vì sao kim cương hình thành ở rất sâu trong lòng Trái Đất? Kim cương có thể tích nhỏ hơn than chì.
4. Một đường của $\Delta G/T$ theo $1/T$ đi xuống về bên phải. Biến đổi ấy toả nhiệt hay thu nhiệt?
:::

::: figure fig:gib-check-lines {fig=p3-06-check-lines width=0.85}
Ba đường của cùng một chất, cho câu tự kiểm tra ở trên.
:::
