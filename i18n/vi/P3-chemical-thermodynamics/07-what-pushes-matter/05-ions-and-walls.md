---
title: Ion và những bức tường
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/05-ions-and-walls.md
source_hash: 90063ae6
translator: agent:vi-2026-12
reviewed_by: ""
---

Các tế bào thần kinh của bạn giữ ion sodium ở bên ngoài. Mỗi lít nước quanh chúng có nhiều ion sodium gấp khoảng mười lần mỗi lít nước bên trong. Ion sodium rò vào, và phải được đưa trở ra, suốt cả ngày, ngược dốc. Đưa một mol ion sodium ra ngoài thì tốn bao nhiêu?

Với @eq:pot-solute, ta tính được giá của sự chênh lệch nồng độ. Nhưng ion có điện tích, và giữa hai bên của bức tường tế bào có một điện áp. Điện tích đi qua một điện áp thì có công điện, kể cả khi các nồng độ bằng nhau. Cái giá của ta phải tính cả phần này.

## Thêm một số hạng nữa {#sec:pot-ions}

::: derivation der:pot-electrochemical (Giá của một ion) {lean="none: công điện cộng thêm vào bước đi giữa hai căn phòng"}
Hai căn phòng chứa dung dịch nước được ngăn bằng một bức tường, ở cùng nhiệt độ và cùng áp suất. Điện thế ở bên trái là $\varphi_\mathrm{left}$ và ở bên phải là $\varphi_\mathrm{right}$. Một cánh cửa cho ion B đi qua. Số điện tích của nó là $z$, nên $z = +1$ với ion sodium và $z = -1$ với ion chloride.

Một lượng nhỏ $\mathrm{d}n$ của ion đi từ trái sang phải. Một mol điện tích nguyên tố là hằng số Faraday, $F = \qty{96485}{C/mol}$, nên điện tích đi qua là $zF\,\mathrm{d}n$. Khi một điện tích đi từ điện thế này sang điện thế khác, năng lượng điện của nó thay đổi một lượng bằng điện tích nhân với hiệu các điện thế. Phần này là
$$ zF\,(\varphi_\mathrm{right} - \varphi_\mathrm{left})\,\mathrm{d}n. $$
Phần không kể điện áp là @eq:pot-two-rooms, $(\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n$. Cộng hai phần lại, rồi xếp theo từng căn phòng:
$$ \mathrm{d}G = \bigl[(\mu_\mathrm{right} + zF\varphi_\mathrm{right}) - (\mu_\mathrm{left} + zF\varphi_\mathrm{left})\bigr]\,\mathrm{d}n. $$
Mỗi dấu ngoặc trong thuộc về một căn phòng. Hãy cho nó một chữ cái riêng:
$$ \tilde\mu = \mu + zF\varphi. $$ {#eq:pot-electrochemical}
Phần còn lại giống như trong @der:pot-downhill. Trong một bước tự xảy ra, tổng của cả hai năng lượng chỉ có thể giảm, nên ion đi đến căn phòng có $\tilde\mu$ thấp hơn, và nó dừng khi hai bên bằng nhau.
:::

$\tilde\mu$ được gọi là *thế điện hoá*. Với một chất không có điện tích, $z = 0$, nó lại là $\mu$. Hai dung dịch nước có cùng điểm xuất phát $\mu^\circ$ cho ion, nên điểm xuất phát mất đi khi lấy hiệu. Với @eq:pot-solute, một ion đi từ "trong" ra "ngoài" có
$$ \Delta\tilde\mu = RT\ln\frac{c_\mathrm{out}}{c_\mathrm{in}} + zF\,(\varphi_\mathrm{out} - \varphi_\mathrm{in}). $$ {#eq:pot-ion-crossing}

Số hạng thứ hai lớn bao nhiêu? Với một volt, nó là $\qty{96485}{C/mol} \times \qty{1}{V} = \qty{96.5}{kJ/mol}$, bằng cả một phản ứng mạnh. Một tế bào có chưa đến một phần mười volt. Với 0,1 V, nó là 9,65 kJ/mol, và con số này đáng để nhớ (@fig:pot-volt-and-kilojoule).

::: figure fig:pot-volt-and-kilojoule {fig=p3-07-volt-and-kilojoule width=1}
Từ một điện áp đến một năng lượng, cho một mol ion có số điện tích 1 và 2. Dải màu đánh dấu các điện áp thường gặp giữa hai bên của bức tường tế bào.
:::

::: example ex:pot-sodium (Ion sodium đi ra)
Lấy một tế bào có 12 mmol/L ion sodium ở bên trong và 145 mmol/L ở bên ngoài, tại 37 °C, và cho điện thế bên trong thấp hơn bên ngoài 70 mV. Đây là những số tròn. Các danh sách giá trị đo được cho khoảng 10 mmol/L ở bên trong và 100 đến 200 mmol/L trong huyết tương, còn điện áp thì khoảng 100 mV [@bionumbersions2026; @bionumbersvoltage2026]. Hệ là cả hai phần nước cùng với bức tường, và một mol ion sodium đi qua tường từ trong ra ngoài. Việc này tốn bao nhiêu?

Ở 37 °C, $RT = \qty{2.579}{kJ/mol}$. Trước hết là tỉ số:
$$ RT\ln\frac{145}{12} = \qty{2.579}{} \times \qty{2.492}{} = \qty{6.4}{kJ/mol}. $$
Sau đó là điện áp. Bên ngoài cao hơn 0,070 V, và $z = +1$:
$$ zF\,(\varphi_\mathrm{out} - \varphi_\mathrm{in}) = \qty{96485}{C/mol} \times \qty{0.070}{V} = \qty{6.8}{kJ/mol}. $$
Cộng lại, $\Delta\tilde\mu = \qty{+13.2}{kJ/mol}$. Tổng này dương, nên ion sodium không tự đi ra. Nó tự đi vào, và mỗi mol đi ra cần ít nhất 13,2 kJ từ một nơi nào đó.

*Cách thứ hai.* Đổi tỉ số thành một điện áp: $\qty{6430}{J/mol}/(\qty{96485}{C/mol}) = \qty{67}{mV}$. Hai lực đẩy gộp lại là $67 + 70 = \qty{137}{mV}$, và $0{,}137 \times 96{,}5 = \qty{13.2}{kJ/mol}$.
:::

@fig:pot-two-terms đặt hai phần cạnh nhau.

::: figure fig:pot-two-terms {fig=p3-07-two-terms width=1}
Hai phần trong giá của một mol ion sodium trên đường ra khỏi tế bào, ở 37 °C. Nồng độ và điện áp góp vào gần như nhau.
:::

Hai nửa có kích thước gần bằng nhau. Một cuốn sổ chỉ ghi nồng độ sẽ thiếu mất nửa hoá đơn. Các tế bào của bạn thì trả đủ. Một protein trong bức tường, gọi là bơm sodium (@fig:pot-nerve-wall), đưa ion sodium ra ngoài, và nó chạy nhờ một phản ứng đi xuống nhiều hơn thế. Chương 14 có sự ghép nối này cùng với các con số. Không định luật nào bị vi phạm: một thứ leo lên vì một thứ khác rơi xuống sâu hơn.

::: figure fig:pot-nerve-wall {fig=p3-07-nerve-wall width=1}
Bức tường của một tế bào thần kinh với các ion sodium và potassium ở hai bên. Hình vẽ có quá ít hạt và không đúng tỉ lệ. Cả hai loại ion rò qua cửa riêng của mình, và cái bơm đưa cả hai trở về.
:::

## Nơi ion đứng yên {#sec:pot-balance-voltage}

Hãy trượt điện áp trong @fig:pot-wall-with-ions. Ở một giá trị nào đó, hai vạch ngang nhau, và ion không có lí do gì để đi về phía nào, dù các nồng độ khác nhau. Đặt $\Delta\tilde\mu = 0$ trong @eq:pot-ion-crossing rồi giải ra điện áp:
$$ \varphi_\mathrm{in} - \varphi_\mathrm{out} = \frac{RT}{zF}\ln\frac{c_\mathrm{out}}{c_\mathrm{in}}. $$ {#eq:pot-balance-voltage}

::: figure fig:pot-wall-with-ions {fig=p3-07-wall-with-ions width=1 interactive=wall-with-ions}
Thế điện hoá của một ion có một điện tích dương ở hai bên của một bức tường tại 37 °C. Bậc chênh có hai phần, một phần từ tỉ số các nồng độ và một phần từ điện áp. Ở điện áp cân bằng, chúng triệt tiêu nhau.
:::

Bạn đã biết phương trình này. Tập P2 dẫn ra nó từ đầu bên kia, cho một cái pin có hai nồng độ khác nhau, và gọi nó là phương trình Nernst (@law:ele-nernst). Đó là một định luật mặc hai bộ áo. Trong một cái pin, các electron đi vòng qua dây dẫn, còn ở đây chính ion đi qua một cánh cửa.

Ở 37 °C, thừa số đứng trước logarit cho 61,5 mV với mỗi lần gấp mười. Vậy tỉ số 10 giữ được trước 61,5 mV, và tỉ số 100 giữ được trước 123 mV. Lấy ion potassium, với 100 mmol/L ở bên trong và 4 mmol/L ở bên ngoài:
$$ \varphi_\mathrm{in} - \varphi_\mathrm{out} = \qty{26.7}{mV} \times \ln\frac{4}{100} = \qty{-86}{mV}. $$
Giá trị này gần với điện áp của nhiều tế bào, nên ion potassium thường ở gần cân bằng của nó [@bionumbersions2026]. Với ion sodium, 12 và 145, cân bằng nằm ở +67 mV, phía bên kia số không. Vì vậy ion sodium ùa vào khi cửa của nó mở. Tín hiệu thần kinh bắt đầu từ đó, và các tập về tế bào sống sẽ kể tiếp câu chuyện.

Ở đây phải nói một điều về chữ "nồng độ". @eq:pot-solute được dẫn ra cho dung dịch loãng, và với ion thì "loãng" nghĩa là thấp hơn 0,1 mol/L rất nhiều. Theo nghĩa ấy, máu không loãng. Ta vẫn dùng được vì hai bên mặn gần như nhau, nên sai số của hai bên giống nhau và phần lớn triệt tiêu trong tỉ số. Chương 11 cho thấy các sai số ấy lớn bao nhiêu.

## Vẫn mẹo ấy cho một ngọn đồi {#sec:pot-hill}

Điện áp là một loại dốc nằm ngoài hoá học. Độ cao là một loại khác. Một mol khí có khối lượng mol $M$ cần công $Mgh$ để lên đến độ cao $h$. Vậy trên một ngọn núi, đại lượng phải bằng nhau ở mọi nơi là
$$ \mu + Mgh. $$ {#eq:pot-hill}
Gọi $p_0$ là áp suất của chất khí ở chân núi và $p$ là áp suất ở độ cao $h$, tại cùng một nhiệt độ. Khi cân bằng
$$ \mu^\circ + RT\ln\frac{p_0}{p^\circ} = \mu^\circ + RT\ln\frac{p}{p^\circ} + Mgh. $$
Các điểm xuất phát triệt tiêu nhau, và hai logarit gộp lại:
$$ p = p_0\,\mathrm{e}^{-Mgh/(RT)}. $$ {#eq:pot-barometric}
Càng lên cao, không khí càng loãng. Quy tắc "từ nơi nhiều đến nơi ít" sẽ đẩy không khí từ thung lũng lên. Nó ở lại, vì được bao nhiêu ở $\mu$ thì phải trả bấy nhiêu cho độ cao (@fig:pot-gas-on-a-hill).

::: figure fig:pot-gas-on-a-hill {fig=p3-07-gas-on-a-hill width=1}
Không khí ở 15 °C khi cân bằng, vẽ theo độ cao. Thế hoá học giảm, năng lượng của độ cao tăng, và tổng thì ở đâu cũng như nhau.
:::

Hãy thử bằng một con số. Với không khí, $M = \qty{28.96}{g/mol}$. Ở độ cao 1000 m, số hạng $Mgh$ là $0{,}02896 \times 9{,}81 \times 1000 = \qty{284}{J/mol}$. Với 15 °C, số mũ là $284/2396 = 0{,}1185$, và áp suất bằng $\mathrm{e}^{-0{,}1185} = 0{,}888$ lần áp suất ở dưới. Khí quyển chuẩn, một mô hình được chỉnh theo một ngày trung bình, cho 0,887 ở đó [@noaa1976]. Mô hình ấy để không khí lạnh dần theo độ cao, và trong một kilômét thì điều này thay đổi rất ít. Trong mười kilômét, công thức của ta sẽ lệch xa, vì không khí không ở cùng một nhiệt độ và cũng không cân bằng.

Vậy đây là một công thức làm chung cho mọi trường hợp. Hãy tìm từng cách mà một mol có thể giữ năng lượng, viết cho mỗi cách một số hạng, rồi hỏi tổng bằng nhau ở đâu.

::: check chk:ions-and-walls
1. Ion potassium có nồng độ 100 mmol/L bên trong tế bào và 4 mmol/L bên ngoài, và điện thế bên trong thấp hơn bên ngoài 70 mV. Các vạch trong @fig:pot-check-potassium cho thấy hai phần. Ion potassium tự đi về phía nào?
2. Giữa hai bên của một bức tường có điện áp 60 mV, và một loại đường không có điện tích có nồng độ như nhau ở hai bên. $\Delta\tilde\mu$ của đường bằng bao nhiêu?
3. Chloride có số điện tích −1. Điện thế bên trong tế bào thấp hơn bên ngoài 70 mV. Riêng điện áp ấy đẩy chloride vào hay ra?
4. Ion calcium có $z = 2$. Với 70 mV, phần điện áp trở thành bao nhiêu?
:::

::: figure fig:pot-check-potassium {fig=p3-07-check-potassium width=0.85}
Cho câu 1. Hai phần của $\Delta\tilde\mu$ cho một mol ion potassium trên đường ra ở 37 °C, một phần từ tỉ số và một phần từ điện áp. Phép cộng để dành cho bạn.
:::
