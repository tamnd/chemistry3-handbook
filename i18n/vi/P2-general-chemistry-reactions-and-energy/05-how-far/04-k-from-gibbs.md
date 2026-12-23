---
title: Hằng số từ năng lượng Gibbs
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/04-k-from-gibbs.md
source_hash: 27524963
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tra các năng lượng Gibbs tạo thành cho phản ứng tách của $\ce{N2O4}$. Bạn được $\Delta G^\circ = \qty{+4.73}{kJ/mol}$. Chương 4 nói rằng một biến đổi có $\Delta G$ dương thì không tự xảy ra. Vậy mà một ống nạp đầy $\ce{N2O4}$ không màu lại tự hoá nâu, chỉ trong một cái chớp mắt. Bảng sai, hay quy tắc sai? Không cái nào sai. Vòng tròn nhỏ trong $\Delta G^\circ$ đã chờ mục này từ lâu.

## Thêm chỗ thì khí thay đổi thế nào {#sec:far-more-room}

Vòng tròn trong $\Delta G^\circ$ nói rằng mỗi khí có mặt ở 1 bar. Trong ống mới nạp thì chưa có $\ce{NO2}$. Những phân tử đầu tiên tạo thành có cả cái ống cho riêng mình, và như thế khác xa với 1 bar. Vậy ta phải biết chỗ trống làm gì với năng lượng Gibbs.

Chương 4 đã đếm điều đó. Khi một mol khí có thể tích gấp đôi, mỗi phân tử có gấp đôi số chỗ, và entropy tăng thêm $R\ln 2$. Khi chỗ rộng gấp mười thì entropy tăng thêm $R \ln 10$. Ở nhiệt độ không đổi, áp suất giảm đi cũng bấy nhiêu lần. Vậy một khí ở áp suất $p$ có entropy, tính cho mỗi mol, là
$$ S = S^\circ - R \ln\frac{p}{\qty{1}{bar}}. $$ {#eq:far-entropy-pressure}
Dưới 1 bar, logarit âm và $S$ lớn hơn $S^\circ$. Enthalpy của một khí lí tưởng không phụ thuộc vào chỗ trống, vì các phân tử của nó không hút nhau. Với $G = H - TS$, ta được
$$ G = G^\circ + RT \ln\frac{p}{\qty{1}{bar}}. $$ {#eq:far-gibbs-pressure}

@fig:far-gibbs-and-room vẽ điều này cho 25 °C. Mỗi lần áp suất nhân mười là một bậc cao như nhau, 5,7 kJ/mol. Trên giấy, đường này không có đầu dưới. Những phân tử đầu tiên trong một cái ống rỗng đứng rất xa về bên trái, nên chúng ở rất thấp.

::: figure fig:far-gibbs-and-room {fig=p2-05-gibbs-and-room width=0.8}
Năng lượng Gibbs của một mol khí ở 25 °C, trừ đi giá trị của nó ở 1 bar. Thang áp suất nhân mười ở mỗi vạch.
:::

Trong một hỗn hợp, mỗi khí có cả cái bình cho riêng mình, như thể các khí khác không có ở đó. Vậy $p$ là áp suất riêng phần của nó. Với một chất tan, cách đếm cũng thế: thêm nước là thêm chỗ, và $p/(\qty{1}{bar})$ trở thành $c/(\qty{1}{mol/L})$. Một chất rắn hay chất lỏng tinh khiết thì không có chỗ nào để tản vào. Một mẩu lớn hơn có nhiều mol hơn, nhưng mỗi mol của nó có cùng một $G$. Vậy nó không có logarit.

## Phương trình của cả chương {#sec:far-equation}

::: derivation der:far-k-gibbs (Từ năng lượng Gibbs đến hằng số)
Lấy phản ứng tổng quát $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ của các khí trong một hỗn hợp lớn, và cho nó xảy ra với độ tiến triển một mol. Hỗn hợp lớn đến mức các áp suất vẫn như cũ. Độ biến thiên của $G$ là của các sản phẩm trừ đi của các chất phản ứng, và mỗi chất mang theo số hạng $RT\ln p$ của mình, với $p$ tính bằng bar:
$$ \Delta G = \Delta G^\circ + RT\,(c\ln p_\mathrm{C} + d\ln p_\mathrm{D} - a \ln p_\mathrm{A} - b \ln p_\mathrm{B}). $$
Một thừa số đứng trước logarit là một số mũ ở bên trong, và tổng các logarit là logarit của tích. Dấu ngoặc bằng
$$ \ln \frac{p_\mathrm{C}^c\,p_\mathrm{D}^d}{p_\mathrm{A}^a\,p_\mathrm{B}^b} = \ln Q_\mathrm{r}. $$
Vậy với mỗi hỗn hợp
$$ \Delta G = \Delta G^\circ + RT \ln Q_\mathrm{r}. $$ {#eq:far-gibbs-quotient}
Chừng nào $\Delta G$ còn âm thì phản ứng còn đi sang phải. Khi nó dương thì phản ứng đi sang trái. Lúc cuối, không còn chiều nào là xuống dốc nữa, nên $\Delta G = 0$, và khi ấy $Q_\mathrm{r}$ là $K$:
$$ \Delta G^\circ = -RT \ln K, \qquad K = \mathrm{e}^{-\Delta G^\circ/RT}. $$ {#eq:far-gibbs-constant}
:::

::: lean der:far-k-gibbs
**Máy tính đã kiểm tra điều này.** Lean kiểm tra @eq:far-gibbs-quotient cho số chất bất kì. Nó cũng kiểm tra bước cuối theo cả hai chiều: $\Delta G$ bằng không khi và chỉ khi $Q_\mathrm{r} = K$, âm khi và chỉ khi $Q_\mathrm{r}$ nhỏ hơn $K$, và dương khi và chỉ khi nó lớn hơn $K$. Việc mỗi chất mang theo số hạng $RT\ln p$ được đưa vào như một điều cho trước. Khí lí tưởng làm đúng như thế, còn khí thật làm gần như thế.
:::

@fig:far-downhill-line là đường thẳng @eq:far-gibbs-quotient cho khí nâu. Hãy tìm $K$ trên đó: nó là chỗ đường thẳng đi qua số không.

::: figure fig:far-downhill-line {fig=p2-05-downhill-line width=0.8}
Độ biến thiên năng lượng Gibbs của phản ứng tách $\ce{N2O4}$ ở 25 °C, cho mỗi thương số. Hai chấm màu là hai hỗn hợp của @ex:far-which-way. Khi thương số bằng 1 thì giá trị là $\Delta G^\circ$.
:::

Phương trình này trả lời hai câu hỏi cũ. Ở @sec:far-power, ta đã rút ra từ thí nghiệm dạng kì lạ của $Q_\mathrm{r}$, có tích và có số mũ. Bây giờ bạn thấy nó từ đâu ra. Mỗi phân tử đếm số chỗ của mình, các logarit cộng lại, và các hệ số trở thành số mũ. Còn @sec:why-gibbs-limits hỏi vòng tròn nhỏ giấu điều gì. Nó giấu số hạng $RT\ln Q_\mathrm{r}$, số hạng này chỉ bằng không nếu mọi chất đều ở 1 bar hay 1 mol/L.

::: example ex:far-n2o4 (Khí nâu từ một bảng số)
Với phản ứng
$$ \ce{N2O4(g) <=> 2NO2(g)} $$
các năng lượng Gibbs tạo thành trong [@wagman1968] cho
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \Delta G^\circ = (2 \times \qty{51.31}{} - \qty{97.89}{})\ \unit{kJ/mol} = \qty{4.73}{kJ/mol}. $$
Ở 25 °C, $RT = \qty{8.314}{J/(mol K)} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}$, nên
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \ln K = -\frac{\qty{4.73}{}}{\qty{2.479}{}} = \qty{-1.908}{}, \qquad K = \mathrm{e}^{\qty{-1.908}{}} = \qty{0.148}{}. $$
Đây là con số mà ta đã dùng từ đầu đến giờ. Với @eq:far-alpha, nó cho $\alpha = 0{,}19$ ở 1 bar: 3 trong 16 cặp đã tách, và 13 cặp còn nguyên.
:::

Trong Chương 4, cũng bảng ấy cho 4,78 kJ/mol, tính từ $\Delta H^\circ - T\,\Delta S^\circ$. Hai kết quả không khớp ở các chữ số cuối, vì mỗi giá trị in trong bảng đã được làm tròn. Với 4,78 thì hằng số sẽ là 0,146. Vậy đừng tin chữ số thứ ba của một $K$ lấy từ bảng.

Nhưng hai chữ số đầu thì có đó, và không ai phải nhìn vào ống để biết nó nâu đến đâu. Bảng ấy được lập từ các nhiệt lượng và nhiệt dung, và từ những phản ứng khác.

Câu đố cũng đã có lời giải. Lúc đầu $Q_\mathrm{r}$ gần bằng không, logarit của nó là một số âm rất lớn, và $\Delta G$ âm dù có $+4{,}73$. Khí buộc phải tách ra một ít. $\Delta G^\circ$ dương có nghĩa là $K$ nhỏ hơn 1. Nó không có nghĩa là không có gì xảy ra.

::: example ex:far-hi (Cũng như thế với hydrogen iodide)
Bây giờ là một phản ứng có giá trị âm:
$$ \ce{H2(g) + I2(g) <=> 2HI(g)}. $$
Bảng cho 1,70 kJ/mol với $\ce{HI}$ và 19,33 kJ/mol với $\ce{I2(g)}$, còn hydrogen là không. Vậy
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \Delta G^\circ = (2 \times \qty{1.70}{} - \qty{19.33}{})\ \unit{kJ/mol} = \qty{-15.93}{kJ/mol}, $$
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ K = \mathrm{e}^{\qty{15.93}{}/\qty{2.479}{}} = 618. $$
Bắt đầu với mỗi khí một mol, cách làm ở @sec:far-one-unknown dẫn đến $x = 0{,}926$, tức là 1,85 mol $\ce{HI}$. Ở 700 K, lúc cuối là 1,58 mol. Vậy $K$ thay đổi theo nhiệt độ, và @sec:far-heat tìm ra nó thay đổi thế nào. Ở 25 °C, kết quả này chỉ có trên giấy, vì ở đó phản ứng quá chậm. Ngay ở 265 °C cũng cần nhiều tháng [@nernst1904, p. 435].
:::

@fig:far-k-against-gibbs đáng để bạn nhìn một phút, vì thang của $K$ nhân mười ở mỗi vạch. Vài kJ/mol quyết định một phản ứng đi nửa đường hay đi đến cùng. Một lực hút yếu giữa hai phân tử cũng có thể lớn cỡ ấy. Đó cũng là một lời nhắc: sai 1 kJ/mol trong bảng thì $K$ thay đổi $\mathrm{e}^{1/2{,}479} = 1{,}5$ lần.

::: figure fig:far-k-against-gibbs {fig=p2-05-k-against-gibbs width=0.8}
@eq:far-gibbs-constant vẽ thành một đường thẳng. Ở 25 °C, cứ thêm 5,7 kJ/mol thì $K$ nhỏ đi mười lần. Các chấm là những phản ứng của chương này.
:::

Trong @fig:far-k-scale, khoảng trải rộng đến mức khó tin, hơn 140 luỹ thừa của mười. Vì thế có những phản ứng trông như đường một chiều. Với $\ce{2H2 + O2 <=> 2H2O}$, $K$ vào khoảng $10^{83}$. Phản ứng nghịch vẫn có, nhưng bạn sẽ không tìm thấy một phân tử hydrogen nào còn sót. Còn với việc tạo ozone từ oxygen, $K$ vào khoảng $10^{-57}$, nên ozone trong không khí cần một nguồn năng lượng khác, và đó là ánh sáng mặt trời.

::: figure fig:far-k-scale {fig=p2-05-k-scale width=1}
Các hằng số ở 25 °C trên một thang luỹ thừa của mười, tất cả lấy từ bảng [@wagman1968], trừ ester là số đo được. Phần lớn các phản ứng nằm rất xa về một trong hai phía.
:::

::: example ex:far-shift (Oxygen của nước đổi chủ)
Trong một nhà máy hoá chất, carbon monoxide và hơi nước tạo ra hydrogen:
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$
Từ bảng,
$$ \Delta G^\circ = (\qty{-394.36}{} + \qty{137.17}{} + \qty{228.57}{})\ \unit{kJ/mol} = \qty{-28.62}{kJ/mol}, $$
$$ K = \mathrm{e}^{\qty{28.62}{}/\qty{2.479}{}} = \qty{1.0e5}{}. $$
Nếu hai khí đi vào với lượng bằng nhau thì lúc cuối tỉ số của $\ce{CO2}$ trên $\ce{CO}$ là $\sqrt{K} = 320$, nên còn lại 0,3 phần trăm khí độc $\ce{CO}$. Đó là ở 25 °C. Nhà máy cần một chất xúc tác nóng, và ở đó $K$ nhỏ hơn.
:::

## Chiếc khăn ướt {#sec:far-towel}

@eq:far-gibbs-quotient cũng dùng được cho những biến đổi không bao giờ đi đến lúc cuối. Một chiếc khăn ướt treo trong phòng ở 25 °C. Với
$$ \ce{H2O(l) <=> H2O(g)} $$
bảng cho $\Delta G^\circ = \qty{8.56}{kJ/mol}$, và $K = 0{,}032$. Vậy nước và hơi nước cân bằng với nhau ở 0,032 bar, còn giá trị đo được là 3,17 kPa [@iapws1992]. Khi bản tin thời tiết nói độ ẩm 50 phần trăm, không khí có một nửa số đó, 0,016 bar. Khi ấy
$$ \Delta G = \qty{8.56}{kJ/mol} + \qty{2.479}{kJ/mol} \times \ln \qty{0.016}{} = \qty{-1.7}{kJ/mol}. $$
Âm, nên khăn khô dần. Ở 100 phần trăm, $\Delta G$ bằng không, và khăn cứ ướt mãi. Trên 100 phần trăm, dấu đổi, và có sương đọng trên cỏ. @fig:far-wet-towel có đủ mọi độ ẩm mà thời tiết có thể cho.

::: figure fig:far-wet-towel {fig=p2-05-wet-towel width=0.8}
Độ biến thiên năng lượng Gibbs khi một mol nước đi từ khăn vào không khí ở 25 °C. Không khí càng khô thì dốc xuống càng sâu.
:::

## Thung lũng {#sec:far-valley}

Bây giờ hãy theo $G$ trên cả chặng đường, trên giấy. Một mol $\ce{N2O4}$ ở dưới một pit-tông, ở 25 °C và 1 bar, và nó tách dần dần. @fig:far-gibbs-valley cho thấy năng lượng Gibbs của tất cả những gì ở dưới pit-tông.

::: figure fig:far-gibbs-valley {fig=p2-05-gibbs-valley width=1 interactive=gibbs-valley}
Năng lượng Gibbs dưới một pit-tông ở 25 °C và 1 bar, từ một mol $\ce{N2O4}$ đến hai mol $\ce{NO2}$. Đường thẳng là cho hai khí được giữ riêng, mỗi khí ở 1 bar. Đường cong là cho hỗn hợp. Điểm thấp nhất của nó ở $\alpha = 0{,}19$.
:::

Nếu hai khí được giữ trong hai hộp riêng, mỗi khí ở 1 bar, thì $G$ sẽ đi theo đường thẳng. Đường ấy lên dốc 4,73 kJ/mol, và chỗ tốt nhất sẽ là lúc đầu. Nhưng hai khí trộn lẫn, và trong hỗn hợp mỗi khí có nhiều chỗ hơn. Điều đó hạ $G$ xuống, và hạ dốc nhất ở hai mép, nơi vài phân tử đầu tiên của một loại mới xuất hiện giữa rất nhiều phân tử loại kia. Vậy đường cong rời cả hai mép theo hướng đi xuống, và điểm thấp nhất nằm ở giữa. Một phản ứng trong chất khí hay trong dung dịch không bao giờ đi hết con đường, và cũng không bao giờ đứng yên một chỗ. Nó lăn xuống đáy thung lũng rồi dừng ở đó, dù đến từ phía nào.

Đáy ở gần một mép đến đâu? Trong @fig:far-valley-three-reactions, nó nằm gần mép trái, ở giữa, và sát mép phải đến mức không hình vẽ nào cho thấy được khoảng hở.

::: figure fig:far-valley-three-reactions {fig=p2-05-valley-three-reactions width=1}
Ba thung lũng ở 25 °C. Các khí ở 1 bar. Số không là lúc đầu, trước khi các chất được trộn lẫn, nên đường cong thứ hai và thứ ba bắt đầu ở dưới số không. Phản ứng thứ ba để lại khoảng một phân tử $\ce{NO}$ trong mười nghìn, nên điểm thấp nhất của nó trông như nằm ngay trên mép.
:::

Đá vôi trong lò nung thì khác, và bây giờ bạn nói được vì sao. Calcium carbonate và vôi sống là hai chất rắn. Chúng không trộn vào nhau, nên không cho nhau thêm chỗ. Chất khí duy nhất có một $K = p(\ce{CO2})$ cố định. Nếu áp suất được giữ dưới $K$ thì đá phân huỷ đến mẩu cuối cùng. Nếu áp suất được giữ trên $K$ thì không mẩu nào phân huỷ.

::: check chk:k-from-gibbs
1. $\Delta G^\circ$ của một phản ứng bằng không. $K$ bằng bao nhiêu? Như thế có nghĩa là không có gì xảy ra chăng?
2. Với $\ce{2NO(g) + O2(g) <=> 2NO2(g)}$, $\Delta G^\circ = \qty{-70.52}{kJ/mol}$. Tìm $K$ ở 25 °C.
3. Trong một hỗn hợp khí nâu, cả hai áp suất riêng phần đều là 0,5 bar. Tính $\Delta G$ ở 25 °C. Phản ứng đi về phía nào?
4. Vì sao đường cong của @fig:far-gibbs-valley bắt đầu bằng một đoạn dốc xuống rất đứng?
:::
