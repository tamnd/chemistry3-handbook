---
title: Trong tế bào
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/04-in-the-cell.md
source_hash: 831da4f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bạn không có ngọn lửa nào, và ở 37 °C không có carbon nào lấy oxygen của một hòn đá. Thế mà các tế bào của bạn chạy những phản ứng lên dốc suốt ngày. Việc đầu tiên mà một tế bào làm với đường là một phản ứng như thế: nó gắn vào phân tử đường một nhóm phosphate. Khi đó phân tử đường mang điện tích, và không lọt ra qua vách tế bào được nữa.

$$ \text{glucose} + \text{phosphate} \to \text{glucose 6-phosphate} + \ce{H2O} \qquad \Delta G'^\circ = \qty{+12}{kJ/mol} $$ {#eq:cou-sugar}

Dấu phẩy nhỏ ở chữ $G$ là một thói quen của hoá sinh. Nó nói rằng pH được giữ ở 7, rằng nước có hoạt độ 1, và rằng một cái tên như "phosphate" chỉ chung mọi dạng mang điện của chất ấy. Các chất tan có chuẩn là 1 mol/L, và nhiệt độ là 25 °C. Mọi phép đại số của chương này vẫn như cũ.

Con số là dương. Bây giờ đến phản ứng trả tiền cho nó. ATP là một phân tử có ba nhóm phosphate xếp thành hàng, và nước có thể tách nhóm cuối cùng ra [@milo2015a]:

$$ \text{ATP} + \ce{H2O} \to \text{ADP} + \text{phosphate} \qquad \Delta G'^\circ = \qty{-31}{kJ/mol} $$ {#eq:cou-atp}

::: example ex:cou-glucose (Phân tử đường nhận nhóm phosphate)
Hệ là glucose, ATP và những gì chúng trở thành, trong nước có pH 7 ở 25 °C. $K$ lớn bao nhiêu khi có ATP và khi không có nó?

*Tổng.* Hãy cộng @eq:cou-sugar với @eq:cou-atp. Nước và phosphate đứng ở cả hai vế và mất đi:
$$ \text{glucose} + \text{ATP} \to \text{glucose 6-phosphate} + \text{ADP} \qquad \Delta G'^\circ = 12 - 31 = \qty{-19}{kJ/mol}. $$ {#eq:cou-hexokinase}

*Các hằng số.* Ở $T = \qty{298.15}{K}$, ta có $RT = \qty{2.479}{kJ/mol}$, và
$$ e^{-12/\qty{2.479}{}} = \qty{0.0079}{}, \qquad e^{31/\qty{2.479}{}} = \qty{2.7}{} \times 10^5, \qquad e^{19/\qty{2.479}{}} = 2100. $$
Và tích của hai số đầu là 2100, đúng như @eq:cou-multiply nói.

*Điều này có nghĩa gì với đường.* Một tế bào vi khuẩn có khoảng 10 mM phosphate tự do, 3 mM ATP và 0,4 mM ADP [@milo2015a]. Không có ATP, cân bằng sẽ là
$$ \frac{[\text{glucose 6-phosphate}]}{[\text{glucose}]} = \qty{0.0079}{} \times \qty{0.010}{} = 8 \times 10^{-5}. $$
Có ATP, nó là $2100 \times 3/0{,}4 = 1{,}6 \times 10^4$. Tỉ số lớn gấp $2 \times 10^8$ lần. Ba năng lượng ấy được vẽ ở @fig:cou-glucose-and-atp.

*Chắc chắn đến đâu?* Nguồn làm tròn đến 1 kJ/mol, và ở 25 °C, như thế là 1,5 lần trong mỗi hằng số. Ta tin được các luỹ thừa của mười.
:::

::: figure fig:cou-glucose-and-atp {fig=p3-14-glucose-and-atp width=0.9}
Bước của glucose đi lên, bước của ATP đi xuống nhiều hơn, và tổng đi xuống. Mọi giá trị là giá trị chuẩn ở pH 7 và 25 °C.
:::

## Trao tận tay, không bao giờ buông {#sec:cou-handed-over}

Hãy nhớ lại điều kiện. Hai phản ứng này có chung cái gì? Trên giấy thì đó là phosphate: @eq:cou-atp tạo ra nó và @eq:cou-sugar dùng nó. Nhưng giả sử một tế bào để nước tách ATP ra, rồi mặc cho đường tự nhặt lấy phosphate tự do. Phosphate tự do trong tế bào trước sau vẫn ở 10 mM, nên đường sẽ chẳng nhận thấy gì. Tỉ số sẽ vẫn ở $8 \times 10^{-5}$, và 31 kJ/mol mất đi mà không kéo được cái gì.

Vì thế tế bào không làm như vậy. Enzyme hexokinase giữ ATP và đường cạnh nhau, và nhóm phosphate đi thẳng từ bên này sang bên kia (@fig:cou-transfer-not-burst). Nó không lúc nào tự do. @eq:cou-hexokinase là điều xảy ra, còn @eq:cou-sugar và @eq:cou-atp là hai dòng trong sổ sách. Enzyme không làm thay đổi năng lượng nào cả. Nó làm cho một con đường dễ đi, và để con đường phung phí, ATP với nước, vẫn chậm như trước.

::: figure fig:cou-transfer-not-burst {fig=p3-14-transfer-not-burst width=1}
Nhóm nguyên tử chuyển đi trong một bước. Một nguyên tử oxygen của đường đến gần nguyên tử phosphorus cuối cùng của ATP, trong khi đối tác cũ rời đi. Dưới: cũng các năng lượng ấy khi nước dùng chúng, và phosphate lạc vào chỗ chung.
:::

Bạn có thể đọc bảng của những con số như thế như đọc một cái thang. Nó cho biết một nhóm phosphate đi xuống bao xa khi nước lấy nó khỏi chất mang nó. Đó là khoảng 60 kJ/mol với một chất có tên tắt là PEP, 31 với ATP, 24 với diphosphate, và 12 với đường [@milo2015b]. Một chất mang có thể trao nhóm của nó cho mọi chất mang đứng thấp hơn (@fig:cou-ladder-of-phosphates). ATP đứng ở giữa. Vì vậy nó được nạp bởi một số phản ứng và trả tiền cho những phản ứng khác.

::: figure fig:cou-ladder-of-phosphates {fig=p3-14-ladder-of-phosphates width=0.9}
Bao nhiêu năng lượng Gibbs được toả ra khi nước lấy một nhóm phosphate khỏi bốn chất mang. Các giá trị chuẩn ở pH 7.
:::

Năng lượng của ATP từ đâu mà có? Không phải từ một liên kết vỡ tung ra. Phá một liên kết thì tốn năng lượng, lúc nào cũng vậy. Nước phá một liên kết của ATP và tạo ra các liên kết mới, còn các sản phẩm thì liên kết với nước tốt hơn và trải các điện tích của chúng ra rộng hơn. @sec:hea-atp có nhiệt của cùng phản ứng này, −20,5 kJ/mol. Ở đây ta có −31, và phần còn lại đến từ entropy.

## Giá trong một tế bào thật {#sec:cou-cell-price}

Con số −31 kJ/mol là cho 1 mol/L mỗi chất. Không tế bào nào có như thế. Một dung dịch ATP 1 M sẽ là một thứ xi-rô có nửa kilôgam trong mỗi lít. ATP trả bao nhiêu ở các nồng độ của một tế bào sống?

::: example ex:cou-atp-in-the-cell (ATP trả bao nhiêu)
Hệ là nước trong một con vi khuẩn ở 37 °C. Ta lấy các nồng độ ở trên, 3 mM ATP, 0,4 mM ADP và 10 mM phosphate, và −31 kJ/mol. Ở đây dùng giá trị của 25 °C là đủ tốt.

$$ Q_\mathrm{r} = \frac{\qty{0.0004}{} \times \qty{0.010}{}}{\qty{0.003}{}} = \qty{1.33}{} \times 10^{-3} $$
$$ \Delta G' = -31 + \qty{0.008314}{} \times \qty{310.15}{} \times \ln(\qty{1.33}{} \times 10^{-3}) = -31 - \qty{17.1}{} = \qty{-48}{kJ/mol}. $$

*So sánh.* Nguồn của chúng tôi cho −47 kJ/mol, là một giá trị trong tài liệu cho một con vi khuẩn đang lớn. Trong một bảng của chính nguồn ấy thì với các nồng độ của ta lại là −54, vì ở đó người ta xuất phát từ −37,6 chứ không phải từ −31. Sự khác nhau này là do trong nước có bao nhiêu magnesium và muối. Vậy câu trả lời thật thà là "khoảng 50 kJ/mol".
:::

Vậy trong tế bào, ATP trả nhiều gấp rưỡi so với ở điều kiện chuẩn. Hãy xem phần ấy từ đâu ra. $K$ là $2{,}7 \times 10^5$ và $Q_\mathrm{r}$ là $1{,}3 \times 10^{-3}$. Tế bào giữ cho phản ứng ở cách xa cân bằng của nó 200 triệu lần, và khoảng cách ấy chính là khoản trả: $\Delta G' = -RT\ln(K/Q_\mathrm{r})$. Đó cũng là con số $2 \times 10^8$ đã ra ở chỗ của đường, và đây không phải là tình cờ. Độ dịch của tỉ số *chính là* khoảng cách từ ATP đến cân bằng của nó. @fig:cou-cell-price có khoản trả cho các tỉ số khác.

::: figure fig:cou-cell-price {fig=p3-14-cell-price width=1 interactive=cell-price}
1 mol ATP trả bao nhiêu ở 37 °C theo tỉ số giữa ATP và ADP, với ba nồng độ phosphate. Cái chấm là con vi khuẩn trong ví dụ.
:::

Bây giờ bạn thấy được điều gì sẽ xảy ra trong một tế bào đã đến chỗ nằm yên. $Q_\mathrm{r}$ sẽ bằng $K$, và ATP sẽ không trả gì cả, dù các liên kết của nó vẫn y như cũ. Một tế bào ở trạng thái cân bằng là một tế bào chết. Năng lượng nằm ở khoảng cách, và thức ăn giữ cho khoảng cách ấy còn đó. Trong một cơ bắp đang nghỉ, khoảng cách còn lớn hơn (@fig:cou-standard-and-cell).

::: figure fig:cou-standard-and-cell {fig=p3-14-standard-and-cell width=0.85}
Hai phần của khoản trả ở 37 °C: giá trị chuẩn, và phần mà các nồng độ trong tế bào thêm vào. Vi khuẩn và cơ bắp đang nghỉ, với các nồng độ lấy theo [@milo2015a].
:::

## Một khoảng chênh cũng trả được {#sec:cou-ion-gradient}

Tế bào còn có một cái ví thứ hai. Bên ngoài một tế bào động vật có nhiều sodium, bên trong có ít. Hãy lấy 150 mM và 10 mM [@milo2015c]. Mặt trong của vách tế bào còn có điện thế âm so với bên ngoài, khoảng −70 mV ở nhiều tế bào thần kinh [@milo2015d]. Khi 1 mol $\ce{Na+}$ đi vào ở 37 °C, nó xuống dốc theo cả hai nghĩa:

$$ \Delta G = RT\ln\frac{10}{150} + F \times (\qty{-0.070}{V}) = -\qty{6.98}{} - \qty{6.75}{} = \qty{-13.7}{kJ/mol}. $$ {#eq:cou-sodium}

Một protein ở vách chỉ cho sodium đi vào cùng với một phân tử đường (@fig:cou-ion-gradient-pays). Hai lượt đi qua có chung protein ấy, và vì vậy chúng là một quá trình với một $\Delta G$. Đưa đường vào nơi có nồng độ cao gấp một trăm lần thì tốn $RT\ln 100 = \qty{11.9}{kJ/mol}$. Một ion sodium trả đủ khoản ấy. Ở đây không có gì cháy và không liên kết nào thay đổi. Một khoảng chênh của $\mu$ mà chỉ qua một cái cổng mới giảm được thì có thể kéo một thứ khác qua cùng cái cổng ấy.

::: figure fig:cou-ion-gradient-pays {fig=p3-14-ion-gradient-pays width=0.9}
Sodium đi xuống và đưa một phân tử đường lên. Cái cổng chỉ quay khi cả hai đều ở trên nó.
:::

::: check chk:in-the-cell
1. @fig:cou-check-atp vẽ ba bước cùng các giá trị chuẩn của chúng. Ở điều kiện chuẩn, bước nào trả được bằng một ATP? $\Delta G'^\circ$ của mỗi tổng là bao nhiêu?
2. Một tế bào hết thức ăn, và ATP của nó giảm trong khi ADP và phosphate tăng. Khoản trả của một ATP sẽ ra sao, và vì sao?
3. "ATP bị tách ra, và năng lượng được giải phóng đi đến đường." Hãy nói lại cho đúng hơn trong một câu.
:::

::: figure fig:cou-check-atp {fig=p3-14-check-atp width=0.85}
Dùng cho các câu hỏi. Ba bước A, B và C đi lên, và bước của ATP.
:::
