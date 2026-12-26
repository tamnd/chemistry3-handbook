---
title: Vì sao là một thung lũng
source: content/P3-chemical-thermodynamics/12-the-balance-point/02-why-a-valley.md
source_hash: dbecfc6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong @fig:ext-slope-along-the-road, mặt đất thấp dần, đến một điểm thấp nhất, rồi lại cao lên. Đó là nét riêng của phản ứng này, hay nhất thiết phải như vậy? Nếu nhất thiết, thì không phản ứng nào trong chất khí đi đến cùng. Đó là một khẳng định mạnh, và ta nên xem nó từ đâu ra.

## Một đường thẳng và một sợi dây chùng {#sec:ext-valley}

Hãy lấy trường hợp nhỏ nhất. Một chất A biến thành B rồi biến trở lại, và cả hai là khí lí tưởng. Đó có thể là hai hình dạng của một phân tử. Một mol A ở trong một xi lanh ở 25 °C và 1 bar. Sau khi phản ứng một lúc, phần $x$ đã trở thành B, nên xi lanh chứa $(1-x)$ mol A và $x$ mol B. Tổng vẫn là 1 mol, vậy $x$ cũng là phần mol của B.

::: derivation der:ext-valley (Một đường thẳng và đường cong trộn lẫn) {lean="none: chỉ là phép cộng với thế hoá học của hai khí lí tưởng"}
*Bước 1.* Năng lượng Gibbs của một hỗn hợp là tổng của các lượng chất nhân với giá của chúng, @eq:pot-sum. Với tổng cộng một mol,
$$ G_\mathrm{sys}/n = (1-x)\,\mu_\mathrm{A} + x\,\mu_\mathrm{B}. $$

*Bước 2.* Áp suất chung là 1 bar. Vậy các áp suất riêng phần là $(1-x)$ và $x$ bar, và @eq:pot-gas-in-mixture cho
$$ \mu_\mathrm{A} = \mu^\circ_\mathrm{A} + RT\ln(1-x), \qquad \mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln x. $$

*Bước 3.* Đưa chúng vào, và gom các số hạng không có logarit:
$$ G_\mathrm{sys}/n = \mu^\circ_\mathrm{A} + x\,(\mu^\circ_\mathrm{B} - \mu^\circ_\mathrm{A}) + RT\,\bigl[x\ln x + (1-x)\ln(1-x)\bigr]. $$

*Bước 4.* Ngoặc ở giữa là giá của B tinh khiết trừ đi giá của A tinh khiết, cả hai ở 1 bar. Đó là $\Delta G^\circ$ của phản ứng. Hãy đếm từ A tinh khiết, nghĩa là ta bớt đi $\mu^\circ_\mathrm{A}$:
$$ G_\mathrm{sys}/n - \mu^\circ_\mathrm{A} = x\,\Delta G^\circ + RT\,\bigl[x\ln x + (1-x)\ln(1-x)\bigr]. $$ {#eq:ext-valley}
:::

Hai số hạng, hai hình ảnh. Số hạng đầu là một đường thẳng từ không đến $\Delta G^\circ$. Nếu A và B được giữ trong hai hộp, mỗi hộp ở 1 bar, thì câu chuyện chỉ có thế. Số hạng thứ hai là đường cong trộn lẫn của @eq:pot-mixing. Nó không biết phản ứng nào đang chạy, và ở nhiệt độ này nó như nhau với mọi cặp khí lí tưởng. Nó treo giữa hai đầu như một sợi dây chùng, thấp nhất ở giữa, tại $-RT\ln 2 = \qty{-1.72}{kJ/mol}$.

Cộng một sợi dây vào một đường thẳng, bạn được một sợi dây bị nghiêng. @fig:ext-valley-from-mixing cho bạn tự tay làm nghiêng nó.

::: figure fig:ext-valley-from-mixing {fig=p3-12-valley-from-mixing width=1 interactive=valley-from-mixing}
Năng lượng Gibbs của một mol A và B ở 25 °C và 1 bar. Đường thẳng là khi hai khí ở trong hai hộp, đường cong mảnh là phần được lợi nhờ trộn lẫn, và đường cong đậm là tổng. Dấu chấm là điểm thấp nhất. $\Delta G^\circ$ đẩy nó về một phía.
:::

Bây giờ câu hỏi ở trang mở đầu có câu trả lời. Với $\Delta G^\circ = 0$, đường thẳng nằm ngang, chỉ còn lại sợi dây, và nó thấp nhất ở giữa. Một nửa số A đã trở thành B. Dù $\Delta G^\circ$ không đẩy chút nào, phản ứng vẫn chạy, vì một hỗn hợp nằm thấp hơn một chất tinh khiết.

::: example ex:ext-uphill (Một phản ứng lên dốc mà vẫn xảy ra)
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
Hệ là một mol A tinh khiết trong một xi lanh ở 25 °C và 1 bar. A biến thành B, và $\Delta G^\circ = \qty{+5.00}{kJ/mol}$. Phản ứng đi được bao xa, và $G$ giảm bao nhiêu?

Ở điểm thấp nhất, độ dốc bằng không, nên ở đó giá của A và của B bằng nhau:
$$ \mu^\circ_\mathrm{A} + RT\ln(1-x) = \mu^\circ_\mathrm{B} + RT\ln x. $$
Đưa các logarit về một vế:
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
$$ \ln\frac{x}{1-x} = -\frac{\Delta G^\circ}{RT} = -\frac{\qty{5.00}{}}{\qty{2.479}{}} = -\qty{2.017}{}, \qquad \frac{x}{1-x} = \qty{0.133}{}. $$
Khi đó $x = 0{,}133/1{,}133 = 0{,}117$. Vậy 11,7 phần trăm số A biến thành B, lên dốc theo bảng và xuống dốc trong xi lanh.

Xuống được bao nhiêu? Số hạng đường thẳng là $0{,}117 \times 5{,}00 = \qty{+0.59}{kJ}$. Số hạng sợi dây là
$$ \qty{2.479}{} \times (\qty{0.117}{}\ln \qty{0.117}{} + \qty{0.883}{}\ln \qty{0.883}{}) = \qty{-0.90}{kJ}. $$
Tổng là −0,31 kJ. Việc trộn lẫn trả 0,90, và đường thẳng lên dốc lấy đi 0,59.

*Cách thứ hai.* Hãy thử các điểm bên cạnh. Tại $x = 0{,}10$, @eq:ext-valley cho $0{,}500 - 0{,}806 = \qty{-0.306}{kJ}$, và tại $x = 0{,}20$ nó cho $1{,}000 - 1{,}240 = \qty{-0.240}{kJ}$. Cả hai cao hơn −0,310 kJ, nên điểm thấp nhất nằm giữa 0 và 0,20, và ở gần 0,12.
:::

@fig:ext-without-mixing cho thấy cùng phản ứng ấy trong hai thế giới, một có trộn lẫn và một không.

::: figure fig:ext-without-mixing {fig=p3-12-without-mixing-no-valley width=1}
Phản ứng của @ex:ext-uphill. Bên trái, A và B ở trong hai hộp, và điểm thấp nhất là lúc đầu: không có gì xảy ra. Bên phải, chúng trộn lẫn, và điểm thấp nhất ở bên trong.
:::

## Vì sao hai đầu dốc đứng {#sec:ext-steep-ends}

$\Delta G^\circ$ lớn đến đâu thì phản ứng không làm gì cả? Hãy nhìn độ dốc của @eq:ext-valley ở gần đầu bên trái. Nó là
$$ \Delta G = \Delta G^\circ + RT\ln\frac{x}{1-x}, $$ {#eq:ext-slope-ab}
và ở đây logarit không có giới hạn dưới. Khi trong một triệu phân tử có một phân tử B thì logarit đã là −13,8, và độ dốc là $5{,}00 - 34{,}2 = \qty{-29.2}{kJ/mol}$. Khi trong $10^{12}$ phân tử có một phân tử B, độ dốc là −63,5 kJ/mol. Tại $x = 0$, nó là âm vô cùng.

Vậy ở đầu bên trái, đường cong đi thẳng xuống, dù đầu bên phải cao đến đâu. Hãy lấy $\Delta G^\circ = \qty{+100}{kJ/mol}$, một trường hợp mà ai cũng cho là vô vọng. Điểm thấp nhất nằm ở $x = 3 \times 10^{-18}$. Trong một mol, đó là gần hai triệu phân tử B. Có lẽ không dụng cụ nào tìm ra chúng, nhưng điểm thấp nhất không nằm ở số không (@fig:ext-steep-ends).

::: figure fig:ext-steep-ends {fig=p3-12-steep-ends width=1}
Đầu bên trái của con đường dưới kính lúp, với bốn giá trị của $\Delta G^\circ$ ở 25 °C. Thang của phần B đi theo các hệ số mười. Đường cong nào cũng đi xuống trước rồi mới đi lên. Các độ cao không cùng một tỉ lệ: mỗi đường được kéo giãn đến khi điểm thấp nhất của nó nằm thấp như ở các đường kia.
:::

Đầu bên phải là ảnh trong gương. Những phân tử A cuối cùng khó biến mất cũng như những phân tử B đầu tiên dễ xuất hiện, và một phản ứng với $\Delta G^\circ = \qty{-100}{kJ/mol}$ vẫn để lại một vết A. Trong chất khí hay trong dung dịch, "hoàn toàn" nghĩa là "còn lại quá ít để phải bận tâm".

Vì sao phân tử đầu tiên rẻ như thế? Hãy nhớ logarit đếm cái gì. Một phân tử B ở giữa rất nhiều phân tử A có thể ở mọi chỗ có được. Phân tử đầu tiên có cả xi lanh cho mình. Bảng nói rằng phân tử này tốn năng lượng, và khoảng trống rộng rãi trả tiền cho nó.

## Một điểm thấp nhất và không có điểm nào khác {#sec:ext-one-minimum}

Giữa hai thung lũng có thể có một ngọn đồi. Một quả bóng ở thung lũng cao hơn sẽ nằm lại đó, dù có một chỗ thấp hơn. Một hỗn hợp khí có thể bị giữ lại như thế không?

::: derivation der:ext-one-minimum (Chỉ có một điểm thấp nhất)
*Bước 1.* Lấy độ dốc, @eq:ext-slope-ab, và tìm xem nó thay đổi thế nào theo $x$. $\Delta G^\circ$ là một hằng số ở nhiệt độ này. Đạo hàm của $\ln x$ là $1/x$, và đạo hàm của $-\ln(1-x)$ là $+1/(1-x)$:
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}x} = RT\left(\frac{1}{x} + \frac{1}{1-x}\right). $$

*Bước 2.* Quy đồng hai phân số với mẫu $x(1-x)$. Hai tử số cộng lại thành $(1-x) + x = 1$:
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}x} = \frac{RT}{x\,(1-x)}. $$ {#eq:ext-curvature}

*Bước 3.* Với mọi $x$ giữa 0 và 1, cả ba thừa số đều dương. Vậy độ dốc tăng suốt từ trái sang phải.

*Bước 4.* Ở đầu bên trái, độ dốc là âm vô cùng, ở đầu bên phải là dương vô cùng, và ở giữa nó không có bước nhảy nào. Vậy nó đi qua số không ở một chỗ nào đó. Vì chỉ có tăng, nó không thể quay lại để đi qua số không lần nữa. Có đúng một điểm với $\Delta G = 0$. Ở bên trái điểm này, $G_\mathrm{sys}$ giảm, và ở bên phải nó tăng. Đó là điểm thấp nhất của cả con đường.
:::

::: lean der:ext-one-minimum
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều này cho mọi $\Delta G^\circ$ và mọi nhiệt độ lớn hơn không. Điểm thấp nhất nằm ở $x = K/(1 + K)$ với $K = \mathrm{e}^{-\Delta G^\circ/(RT)}$, không bao giờ ở một đầu, và với mọi giá trị khác của $x$, năng lượng Gibbs đều cao hơn. Công thức thế hoá học của khí lí tưởng được đưa vào nguyên như thế.
:::

@fig:ext-one-bottom-only đặt đường cong này bên cạnh một đường có ngọn đồi.

::: figure fig:ext-one-bottom-only {fig=p3-12-one-bottom-only width=1}
Bên trái, một đường cong mà chỗ nào cũng cong lên: quả bóng đến cùng một chỗ từ cả hai phía. Bên phải, một đường cong mà không phản ứng nào trong khí lí tưởng có thể có.
:::

$\Delta G^\circ$ đã mất đi ở bước 1. Nó làm đường cong nghiêng, và không bao giờ làm thay đổi độ cong. Ta làm điều này cho A và B, nhưng kết quả đúng với mọi phản ứng của khí lí tưởng, kể cả ở áp suất không đổi. Chứng minh cho bốn chất dài hơn một chút, và nó ở @exr:ext-one-lowest-point.

Vậy một hỗn hợp khí không có thung lũng cao nào để bị giữ lại. Nếu nó ở yên tại một chỗ không đúng thì chỉ vì nó mắc kẹt (@sec:ext-stuck).

## Thung lũng tính bằng kilôjun {#sec:ext-depth}

Hãy quay lại với $\ce{CO}$ và hơi nước. Con số trong sổ giảm bao nhiêu, và ai trả?

::: example ex:ext-water-gas (Mỗi chất một mol ở 1000 K)
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
Hệ là xi lanh ở @sec:ext-road: một mol $\ce{CO}$ và một mol hơi nước ở 1000 K và 1 bar. Theo bảng, $\Delta G^\circ = -395{,}886 + 0 + 200{,}275 + 192{,}590 = \qty{-3.02}{kJ/mol}$. Điểm thấp nhất ở đâu, và nó nằm dưới các khí chưa trộn bao nhiêu?

Giả sử phần $x$ của mỗi chất đã phản ứng. Các lượng chất là $1-x$, $1-x$, $x$ và $x$ mol, cộng lại là 2 mol. Các áp suất riêng phần là $(1-x)/2$ và $x/2$ bar. Giá của hai bên bằng nhau khi
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
$$ \Delta G^\circ + 2RT\ln\frac{x/2}{(1-x)/2} = 0, \qquad \ln\frac{x}{1-x} = \frac{\qty{3.02}{}}{2 \times \qty{8.314}{}} = \qty{0.182}{}. $$
Khi đó $x/(1-x) = 1{,}199$ và $x = 0{,}545$. Vậy 54,5 phần trăm số $\ce{CO}$ phản ứng.

Bây giờ đến độ sâu, đếm từ $\ce{CO}$ và hơi nước chưa trộn, mỗi khí ở 1 bar. Số hạng đường thẳng là $0{,}545 \times (-3{,}02) = \qty{-1.65}{kJ}$. Số hạng sợi dây có bốn logarit,
$$ 2 \times \qty{8.314}{} \times \bigl(\qty{0.455}{}\ln \qty{0.227}{} + \qty{0.545}{}\ln \qty{0.273}{}\bigr) = \qty{-22.98}{kJ}. $$
Cộng lại là −24,6 kJ. Trong đó chỉ có 1,65 là do $\Delta G^\circ$.

*Cách thứ hai.* Ở điểm thấp nhất, hai bên có cùng giá, −417,5 kJ/mol, và trong xi lanh có tổng cộng một mol cặp, thuộc loại này hay loại kia. Vậy $G_\mathrm{sys} = \qty{-417.5}{kJ}$. Lúc đầu, khi chưa trộn, là −392,9 kJ. Hiệu là −24,6 kJ.
:::

Một phần lớn của độ giảm này chẳng liên quan gì đến phản ứng. $\ce{CO}$ và hơi nước trộn lẫn trước khi chúng phản ứng, và việc đó cho 11,5 kJ. Phản ứng mang lại 13,1 kJ còn lại, như @fig:ext-depth-of-the-valley cho thấy.

::: figure fig:ext-depth-of-the-valley {fig=p3-12-depth-of-the-valley width=1}
Xi lanh có $\ce{CO}$ và hơi nước ở 1000 K, tính bằng kilôjun từ các khí chưa trộn. Trước hết các khí trộn lẫn, rồi chúng phản ứng đến điểm thấp nhất.
:::

## Không có dây thì không có thung lũng {#sec:ext-no-valley}

Đá vôi nóng phân huỷ thành vôi sống và carbon dioxide (Tập P2, Chương 4):
$$ \ce{CaCO3(s) <=> CaO(s) + CO2(g)}. $$
Cho đá nằm dưới một pit-tông trong $\ce{CO2}$ tinh khiết được giữ ở 1 bar. Hai chất rắn không trộn lẫn. Mỗi chất có giá của chất rắn tinh khiết, kể cả khi chỉ còn một mẩu vụn. Chất khí tinh khiết và luôn ở 1 bar, nên giá của nó cũng cố định. Khi đó $\Delta G$ là cùng một số trên cả con đường, và $G_\mathrm{sys}$ là một đường thẳng (@fig:ext-solids-no-valley).

::: figure fig:ext-solids-no-valley {fig=p3-12-solids-have-no-valley width=1}
Đá vôi trong $\ce{CO2}$ tinh khiết ở 1 bar, tại ba nhiệt độ. Đường thẳng đi xuống, nằm ngang hoặc đi lên, và bên trong nó không có điểm thấp nhất nào. Tính với các giá trị của P2, $\Delta H^\circ = \qty{178.3}{kJ/mol}$ và $\Delta S^\circ = \qty{160.6}{J/(K mol)}$, coi là không đổi.
:::

Một đường thẳng có điểm thấp nhất ở một đầu. Ở 1000 K, $\Delta G = \qty{+17.7}{kJ/mol}$ và không mẩu nào biến đổi. Ở 1200 K, nó là −14,4 kJ/mol, và mẩu cuối cùng cũng biến đổi. Ở giữa, gần 1110 K, đường thẳng nằm ngang, và ở đó đá và vôi trộn theo tỉ lệ nào cũng có thể ở yên như thế.

Vậy hình dạng của con đường quyết định. Ở đâu các chất trộn lẫn, ở đó có một thung lũng và một cân bằng ở bên trong. Ở đâu không có gì trộn lẫn, ở đó là tất cả hoặc không gì cả.

::: check chk:why-a-valley
1. @fig:ext-check-bottom cho thấy đường cong của một phản ứng A ⇌ B ở 25 °C. Nó dừng ở đâu? $\Delta G^\circ$ dương hay âm, và bạn đọc giá trị của nó ở đâu?
2. Hai phản ứng A ⇌ B có $\Delta G^\circ$ là +3 và −3 kJ/mol. Hai điểm thấp nhất nằm thế nào so với nhau?
3. Với A ⇌ B, có khi nào đường cong trộn lẫn làm một phản ứng có $\Delta G^\circ$ âm dừng lại trước điểm giữa không?
4. Nước đá ở −5 °C và 1 bar biến thành nước lỏng, hoặc không. Con đường này có thung lũng không? Vì sao?
:::

::: figure fig:ext-check-bottom {fig=p3-12-check-bottom width=0.85}
Dùng cho câu 1. Năng lượng Gibbs của một mol A và B ở 25 °C và 1 bar, đếm từ A tinh khiết.
:::
