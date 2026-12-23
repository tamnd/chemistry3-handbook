---
title: Khí đi vào nước
source: content/P2-general-chemistry-reactions-and-energy/13-one-glass-of-sea-water/02-the-gas-goes-in.md
source_hash: 4660459a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy ghé tai sát vào chiếc cốc. Bạn không nghe thấy gì. Thế mà các phân tử carbon dioxide vẫn không ngừng va vào mặt nước, và một số ở lại trong đó. Những phân tử khác thì rời đi. Cả hai việc cứ tiếp diễn mãi (@fig:sea-gas-exchange).

::: figure fig:sea-gas-exchange {fig=p2-13-gas-exchange width=1}
Carbon dioxide đi qua mặt nước theo cả hai chiều. Khi không khí có thêm khí này, số đi vào nhiều hơn số đi ra. Nước chứa đầy dần, và số đi ra tăng lên. Cuối cùng hai dòng bằng nhau. Hình chỉ vẽ vài phân tử, không vẽ nước và không khí.
:::

Khi hai dòng bằng nhau thì trong nước có bao nhiêu? Áp suất $p$ của khí gấp đôi thì mỗi giây số đi vào gấp đôi. Lượng khí trong nước gấp đôi thì số đi ra gấp đôi. Vậy khi hai dòng bằng nhau, lượng khí tan tỉ lệ với áp suất:
$$ [\ce{CO2}] = K_0\,p. $$ {#eq:sea-gas}
Với nước biển ở 25 °C, $K_0 = \qty{0.0284}{mol/(kg.atm)}$ [@dickson2007]. (Các nhà hoá học biển vẫn dùng đơn vị atmosphere, 1 atm = \const{atm}, và trong chương này ta làm như họ.) Khi trên cốc có 425 phần triệu atmosphere, ta được
$$ [\ce{CO2}] = \qty{0.0284}{} \times 425\times10^{-6} = \qty{12.1e-6}{}\ \text{mol/kg}, $$
tức \qty{12}{\micro mol/kg}. Như thế là ít. Nếu câu chuyện dừng ở đây thì biển hầu như chẳng chứa thêm được gì.

## Cái que phải gập lại {#sec:sea-rod-bends}

Nhưng câu chuyện còn tiếp, vì carbon dioxide tác dụng với nước. Bạn đã biết điều này từ chuyện mưa ở @sec:pro-rain:
$$ \ce{CO2 + H2O <=> H+ + HCO3-} $$ {#eq:sea-first-step}
Ở đây ta viết $\ce{H+}$ cho gọn, và hiểu đó là proton cùng với nước quanh nó.

Giai đoạn này cần thời gian. Phần lớn các giai đoạn có proton xong trong một phần triệu giây. Giai đoạn này thì ở 25 °C phải mất 19 giây mới xong một nửa [@johnson1982]. Vì sao chậm thế? Hãy nhìn hình dạng các phân tử trong @fig:sea-rod-bends. Đây không chỉ là một proton nhảy từ phân tử này sang phân tử khác. Một liên kết mới phải hình thành giữa carbon và oxygen, và muốn thế thì phân tử thẳng phải gập lại. Ít va chạm nào mang đủ năng lượng cho việc ấy.

::: figure fig:sea-rod-bends {fig=p2-13-rod-bends width=1}
Carbon dioxide là một cái que thẳng. Trong hydrogencarbonate, carbon có ba nguyên tử ở quanh, xếp thành một tam giác phẳng. Thời gian là của nước biển ở 25 °C [@johnson1982].
:::

## Proton tìm được chỗ ở {#sec:sea-proton-home}

Bây giờ trong cốc có một proton mới. Trong nước tinh khiết, nó sẽ trôi loanh quanh và làm nước chua. Trong nước biển thì nó làm gì?

Hãy nhìn lại các cột tô màu của @fig:sea-ion-bars. Một số ion trong đó là base. Khi một base gặp một proton, phần lớn thời gian chúng ở lại với nhau. Base quan trọng nhất ở đây là carbonate:
$$ \ce{H+ + CO3^2- <=> HCO3-} $$ {#eq:sea-second-step}
Cộng @eq:sea-first-step với @eq:sea-second-step. Proton triệt tiêu, và còn lại thế này:

::: reaction rxn:sea-main (Phản ứng chính của chương này)
$$ \ce{CO2 + CO3^2- + H2O <=> 2HCO3-} $$
:::

Hãy đọc chậm. Một carbon dioxide đi vào. Một carbonate *biến mất*. Cuối cùng có hai hydrogencarbonate. Hãy lấy tờ giấy ở trang mở đầu ra: thêm carbon dioxide thì *bớt* carbonate. Khí này mang carbon đến, nhưng nó cũng mang đến một acid, và acid ấy dùng mất carbonate.

Phản ứng đi được bao xa? Hằng số của nó bằng hằng số của nấc acid thứ nhất chia cho hằng số của nấc thứ hai, vì ta đã dùng nấc thứ hai theo chiều ngược. Trong nước biển ở 25 °C, hai hằng số ấy là $\mathrm{p}K_1 = 5{,}85$ và $\mathrm{p}K_2 = 8{,}97$ [@dickson2007], vậy
$$ K = \frac{K_1}{K_2} = 10^{\qty{8.97}{} - \qty{5.85}{}} = 10^{\qty{3.12}{}} = \qty{1.3e3}{}. $$
Con số này có nghĩa rất đơn giản: $[\ce{HCO3-}]^2$ gấp 1300 lần tích $[\ce{CO2}][\ce{CO3^2-}]$. Vậy trong cùng một thứ nước, carbon dioxide và carbonate không thể cùng dồi dào. Chừng nào hydrogencarbonate gần như không đổi thì một trong hai chất kia chỉ tăng được khi chất còn lại giảm.

## Một trăm phân tử {#sec:sea-hundred}

Không phải phân tử nào cũng gặp một carbonate. Giả sử không khí trên biển có thêm 1 phần trăm carbon dioxide, và ta chờ đến khi hai dòng lại bằng nhau. Trong nước đã có thêm một ít phân tử. Hãy đếm lấy một trăm phân tử mới đến ấy. @fig:sea-hundred cho thấy bây giờ chúng ở đâu. (Sau mục tới, bạn sẽ tự tính được điều này.)

::: figure fig:sea-hundred {fig=p2-13-hundred width=1}
Một trăm phân tử tiếp theo trở thành gì. Các bề rộng vẽ đúng tỉ lệ. Tính cho nước ở phía bắc Hawaii năm 2023, 25,8 °C, với các hằng số của cuốn hướng dẫn [@dickson2007].
:::

Trong một trăm phân tử, 64 đã dùng mất mỗi phân tử một carbonate, 28 đã dùng mất một borate, và 3 dùng mất một hydroxide. Chỉ còn 5 vẫn là carbon dioxide. Và chỉ 5 phân tử này góp vào dòng khí quay lại không khí.

Vậy khi không khí thay đổi một chút, biển nhận vào gần gấp hai mươi lần số mà @eq:sea-gas khiến ta nghĩ. Hãy kiểm tra sổ điện tích: trước kia, 64 carbonate mang 128 điện tích âm. Bây giờ 128 hydrogencarbonate mang 128. 28 và 3 kia là đổi một lấy một. Khoảng hở của @sec:sea-small-gap vẫn được lấp như trước.

Borate là ion của boric acid, một acid yếu có một ít trong nước biển. Nó nhận proton như thế này:
$$ \ce{B(OH)4- + H+ <=> B(OH)3 + H2O} $$

Tất cả carbon đang nằm ở những chất nào? @fig:sea-three-species-graph là đồ thị của @fig:pro-carbonate-fractions, nhưng lần này cho nước biển.

::: figure fig:sea-three-species-graph {fig=p2-13-three-species-graph width=1 interactive=carbon-at-a-ph}
Ba dạng của carbon trong nước biển ở 25,8 °C với độ muối 35. Dải màu là khoảng pH của mặt biển gần Hawaii từ 1988 đến 2023. Các đường đứt nét mảnh là của nước tinh khiết ở 25 °C.
:::

Trong dải của biển ngày nay, 89 phần trăm là hydrogencarbonate, 11 phần trăm là carbonate, và carbon dioxide chưa được 1 phần trăm. Khi pH giảm, bạn đi sang trái trên đồ thị này. Đường màu cam đi xuống, và đó là carbonate.

Vì sao các đường của nước biển nằm bên trái các đường của nước tinh khiết? Trong nước biển, quanh mỗi ion carbonate có $\ce{Mg^2+}$, $\ce{Na+}$ và $\ce{Ca^2+}$. Các điện tích dương ấy ở gần nó và làm năng lượng của nó thấp xuống, nên proton rời hydrogencarbonate dễ hơn. Các hằng số của nước tinh khiết không đúng ở đây, ở nấc thứ hai thì sai đến 23 lần. Vì thế các nhà hoá học biển đã đo những hằng số mới, ngay trong nước biển. Tính một ảnh hưởng như vậy bằng cách nào là câu hỏi dành cho tập P3.

## pH có thay đổi không? {#sec:sea-same-dose}

Nếu biển nuốt hết proton thì pH của nó có thay đổi chút nào không? Hãy thử với một cây bút chì và hai chiếc cốc trên giấy. Cho vào mỗi cốc \qty{10}{\micro mol} carbon dioxide cho một kilôgam, một cốc nước tinh khiết và một cốc nước biển.

Trong nước tinh khiết, gần như không có gì nhận proton. pH đi từ 7,00 xuống 5,73, và lượng $\ce{H+}$ tăng lên 19 lần. Trong nước biển, pH đi từ 8,04 xuống 8,02. @fig:sea-same-dose cho thấy toàn bộ.

::: figure fig:sea-same-dose {fig=p2-13-same-dose width=1}
Cùng một lượng carbon dioxide cho vào một kilôgam nước tinh khiết và một kilôgam nước biển, tính ra bằng số. Nước biển có những base nhận proton. Nước tinh khiết gần như không có.
:::

Bạn đã biết một hỗn hợp như thế từ Chương 9. Nó là một [[buffer-solution>|dung dịch đệm]], và hình này cho thấy nó đáng giá đến đâu. Nhưng đừng coi đường nằm ngang là tin vui. Nó nằm ngang vì carbonate đang bị tiêu đi. Một dung dịch đệm làm việc là một dung dịch đệm đang hết dần. Và trong biển thật thì hai lượng khí không bằng nhau. Vì biển giấu khí này giỏi như thế nên nó nhận vào nhiều hơn. Nếu carbon dioxide trong không khí ngày nay tăng gấp đôi thì một kilôgam nước biển sẽ nhận thêm lượng khí mới nhiều gấp tám đến chín lần một kilôgam nước tinh khiết. Vậy rốt cuộc pH của nó vẫn giảm. (Vì sao không phải hai mươi lần như trên? Khi thay đổi lớn thì carbonate không còn đủ. Và nước tinh khiết cũng biến một phần khí của nó thành hydrogencarbonate.)

::: check chk:the-gas-goes-in
1. Một người bạn nói: "Carbon dioxide mang carbon đến. Carbonate làm từ carbon. Vậy sẽ có nhiều carbonate hơn." Lí lẽ này sai từ bước nào?
2. Năm 1800, áp suất carbon dioxide trên cốc nước là 282 phần triệu atmosphere. Khi đó có bao nhiêu $\ce{CO2}$ tan trong một kilôgam nước biển ở 25 °C?
3. Sau 57 giây, bao nhiêu phần của chỗ carbon dioxide vừa tan vẫn chưa tác dụng với nước, nếu không có gì đi theo chiều ngược lại?
4. Trong @fig:sea-three-species-graph, ở pH nào thì trong nước biển carbonate nhiều bằng hydrogencarbonate, và con số ấy tên là gì?
:::
