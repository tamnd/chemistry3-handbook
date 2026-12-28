---
title: Năng lượng của một nam châm
source: content/M3-materials-chemistry/08-magnets/05-the-energy-of-a-magnet.md
source_hash: 2c1d24be
translator: agent:vi-2026-12
reviewed_by: ""
---
Chiếc loa cần từ trường trong một cái khe. Nam châm phải lớn bao nhiêu để làm đầy khe ấy? Trả lời được câu này, ta so sánh được bốn đối thủ bằng xentimét khối, còn nhà sản xuất so sánh được chúng bằng tiền.

## Nam châm tự chống lại mình {#sec:dom-against-itself}

Một nam châm có hai đầu, và từ trường đi ra từ hai đầu ấy không biết đâu là bên trong, đâu là bên ngoài. Nó tràn ra khoảng không quanh nam châm, và cũng chạy qua chính nam châm. Ở đó, nó chỉ từ đầu bắc đến đầu nam, ngược với các moment. Vậy nam châm nào cũng suốt đời đứng trong một từ trường tìm cách lật nó.

Vì thế sắt hay quên. Một khối sắt ngắn có mọi moment thẳng hàng sẽ phải chịu hàng trăm kA/m từ hai đầu của chính nó, mà lực kháng từ của nó là 0,16 kA/m. Chẳng cần nam châm thứ hai nào để lật nó. Nó tự lật mình. Nam châm thép ngày xưa là những thanh dài hoặc những hình móng ngựa cũng vì lí do ấy: trong thanh dài, hai đầu ở xa nhau, còn trong móng ngựa, hai đầu nhìn vào nhau.

Nam châm có lực kháng từ lớn thì đứng vững. Khi từ trường $H$ chống lại nó tăng lên, độ từ hoá giữ nguyên, và chỉ có mật độ từ thông giảm, theo một đường thẳng:
$$ B = B_\mathrm{r} - \mu_0H . $$ {#eq:dom-line}
Ở đây $H$ là độ lớn của từ trường ngược chiều với nam châm.

## Chiếc hộp lớn nhất {#sec:dom-largest-box}

Nam châm nên làm việc ở điểm nào trên đường thẳng này? Câu trả lời đến từ cái khe.

::: derivation der:dom-gap (Cái khe đòi gì ở nam châm)
Một nam châm có chiều dài $l_\mathrm{m}$ và tiết diện $A_\mathrm{m}$ gửi từ thông của nó qua sắt đến một cái khe có chiều dài $l_\mathrm{g}$ và tiết diện $A_\mathrm{g}$. Ta bỏ qua phần thất thoát ở bên cạnh khe.

*Từ thông đi thành vòng.* Phần rời nam châm thì đi qua khe: $B\,A_\mathrm{m} = B_\mathrm{g}A_\mathrm{g}$.

*Không có dòng điện nào chạy.* Khi đó, trên một đường khép kín, tổng của từ trường nhân với chiều dài bằng 0. Trong sắt mềm, từ trường gần bằng 0. Vậy nam châm và khe cân bằng nhau: $H\,l_\mathrm{m} = H_\mathrm{g}l_\mathrm{g}$, với $H_\mathrm{g} = B_\mathrm{g}/\mu_0$.

*Nhân hai dòng với nhau.* Bên trái là $BH$ nhân với thể tích của nam châm $V_\mathrm{m}$, bên phải là thể tích của khe $V_\mathrm{g}$:
$$ BH\;V_\mathrm{m} = \frac{B_\mathrm{g}^2}{\mu_0}\,V_\mathrm{g} . $$ {#eq:dom-gap}
:::

Vế phải là công việc. Vế trái là nam châm làm việc ấy. Với một công việc đã cho, thể tích nam châm nhỏ nhất khi tích của $B$ và $H$ lớn nhất. Vậy nhà sản xuất trả tiền cho chính cái tích này.

::: definition def:dom-energy-product (Tích năng lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tích năng lượng của nam châm** là giá trị lớn nhất mà $B$ nhân với $H$ đạt tới, trong lúc một từ trường ngược chiều với nam châm đã được từ hoá đầy đưa mật độ từ thông của nó từ $B_\mathrm{r}$ về 0. Nó được viết là $(BH)_\mathrm{max}$, tính bằng kJ/m³.
:::

Trên hình vẽ, $BH$ là một chiếc hộp nằm dưới đường thẳng, có một góc ở gốc 0 và góc đối diện nằm trên đường ấy. Hộp cao thì quá hẹp, hộp rộng thì quá thấp. Hộp lớn nhất nằm ở giữa, cao bằng nửa $B_\mathrm{r}$. Cạnh kia của nó là $H = B_\mathrm{r}/2\mu_0$, nên
$$ (BH)_\mathrm{max} \le \frac{B_\mathrm{r}^2}{4\mu_0} . $$ {#eq:dom-limit}

::: figure fig:dom-best-box-under-a-line {fig=m3-08-best-box-under-a-line width=1}
Đường thẳng của một nam châm cứng có 1,2 T, và ba chiếc hộp nằm dưới nó. Hộp ở giữa lớn nhất, 286 kJ/m³.
:::

Dấu ở đây là "nhiều nhất bằng", và lực kháng từ bước vào ở chỗ này. Nam châm phải chịu được cho đến điểm giữa của đường thẳng. Nếu lực kháng từ của nó nhỏ hơn $B_\mathrm{r}/2\mu_0$, nó sụp đổ trước đó, và không bao giờ đến được chiếc hộp tốt nhất.

::: example ex:dom-limit (Một độ từ dư cho được bao nhiêu?)
*Câu hỏi.* Với 1,4 T và với 0,4 T, tích năng lượng lớn nhất là bao nhiêu? Chúng cần lực kháng từ ít nhất bao nhiêu?

*Với 1,4 T.* $(BH)_\mathrm{max} \le 1{,}4^2/(4\times1{,}2566\times10^{-6}) = \qty{3.90e5}{J/m^3}$, hay 390 kJ/m³. Lực kháng từ phải ít nhất là $1{,}4/(2\mu_0) = 557$ kA/m.

*Với 0,4 T.* Giới hạn là 32 kJ/m³, và cần 159 kA/m.

*Với sắt.* Có 2,15 T thì giới hạn sẽ là 920 kJ/m³, hơn mọi chất rắn khác trong bảng của ta. Nhưng nó đòi 855 kA/m, mà sắt có 0,16. Tích này không bao giờ lớn hơn được $B_\mathrm{r}$ nhân với $H_\mathrm{c}$, và số ấy dưới $2{,}15 \times 160 = 344$ J/m³. Vậy sắt đạt chưa đến 0,4 kJ/m³.

*Nhìn lại.* Độ từ dư được tính theo bình phương. Vì thế ferrite không thắng được, dù nó cứng đến đâu.
:::

## Các đối thủ bằng con số {#sec:dom-rivals-in-numbers}

Bây giờ ban giám khảo đã có đủ các con số. Giới hạn tính từ $\mu_0M_\mathrm{s}$ của mục đầu tiên.

| Đối thủ | giới hạn của các nguyên tử, kJ/m³ | $H_\mathrm{c}$, kA/m | đạt được, kJ/m³ |
| --- | ---: | ---: | ---: |
| Sắt | 920 | 0,16 | dưới 0,4 |
| Ferrite, 1954 | 44 | 175 | 29 |
| SmCo₅, 1970 | 228 | 2000 | 151 |
| Nd₂Fe₁₄B, 1984 | 516 | 960 | 290 |

Các lực kháng từ và các giá trị ở cột cuối lấy từ [@constantinides2012] cho ferrite và SmCo₅, và từ [@sagawa1984] cho nam châm ép đầu tiên bằng Nd₂Fe₁₄B. Những hậu duệ tốt nhất của nó có hơn 400 kJ/m³ [@constantinides2012].

::: figure fig:dom-rivals-in-numbers {fig=m3-08-rivals-in-numbers width=1}
Lực kháng từ theo độ từ hoá bão hoà của bốn đối thủ. Phía trên đường cong, nam châm đạt được trọn chiếc hộp của mình, phía dưới thì không. Mỗi nấc trên trục bên trái là mười lần.
:::

Sắt có đức tính thứ nhất mà không có đức tính thứ hai. Ferrite có đủ đức tính thứ hai và ít đức tính thứ nhất. Các hợp chất có đất hiếm thì có cả hai. Vậy câu hỏi đầu chương đã xong, và bây giờ bạn nói được trong một câu. *Sắt thua vì nó không chịu nổi từ trường của chính mình.*

::: example ex:dom-size (Cùng một công việc, hai cỡ nam châm)
*Câu hỏi.* Một chiếc loa có khe 0,1 cm³ và cần 0,8 T ở trong khe. Hãy so sánh một nam châm có 320 kJ/m³ với một nam châm có 32 kJ/m³. Các con số do chúng tôi tự chọn.

*Công việc.* $B_\mathrm{g}^2V_\mathrm{g}/\mu_0 = 0{,}64 \times 10^{-7}/(1{,}2566\times10^{-6}) = 0{,}051$ J.

*Các nam châm.* $V_\mathrm{m} = 0{,}051/320\,000 = \qty{1.6e-7}{m^3}$, tức là 0,16 cm³. Với 32 kJ/m³ thì là 1,6 cm³.

*Nhìn lại.* Tỉ số của hai thể tích là tỉ số của hai tích năng lượng, nên nam châm tốt hơn thì nhỏ hơn mười lần. Đó là câu hỏi ở trang đầu tiên. Khối lập phương của loại thứ nhất có cạnh 5 mm, của loại thứ hai gần 12 mm. Loa thật để thất thoát nhiều từ thông ở bên cạnh khe và cần nhiều hơn thế.
:::

::: figure fig:dom-equal-energy-blocks {fig=m3-08-equal-energy-blocks width=1}
Bốn khối làm được cùng một công việc, vẽ đúng tỉ lệ. Các giá trị lấy từ bảng. Với sắt, khối ấy sẽ là một ngọn tháp không vừa trang giấy.
:::

## Một trăm năm của những chiếc hộp {#sec:dom-hundred-years}

Tích năng lượng có một lịch sử mà bạn vẽ được bằng một đường. Năm 1931, một nam châm tốt có khoảng 10 kJ/m³. Tám mươi năm sau, con số ấy hơn 400.

::: figure fig:dom-magnets-by-year {fig=m3-08-magnets-by-year width=1}
Tích năng lượng của các nam châm mới theo năm. Số liệu lấy từ một bảng của Constantinides, theo Parker. Đường kẻ nối các kỉ lục.
:::

Đường này không chỉ kể về tiến bộ. Trong những năm ba mươi có alnico, các hợp kim của sắt với nhôm, nickel và cobalt, do Mishima làm ra lần đầu ở Nhật Bản [@wikipediaalnico2026]. Khoảng năm 1950 có các ferrite cứng, được tìm thấy ở hãng Philips khi có người pha nhầm một hỗn hợp rồi xem xét nó cẩn thận [@wikipediaferritemagnet2026]. Chúng thua kỉ lục rất xa. Vậy mà mỗi năm người ta làm ra khoảng một triệu tấn, trong khi loại có đất hiếm là 140 000 tấn [@coey2020]. Chúng chỉ cần iron oxide và một muối carbonate rẻ tiền, và chúng không thể gỉ, vì chúng vốn đã là gỉ rồi.

Sau đó đến samarium và cobalt. Đến năm 1979, giá cobalt đã tăng gấp sáu trong hai năm, vì phần lớn cobalt đến từ một nước đang có biến loạn [@coey2020]. Vì thế các phòng thí nghiệm đi tìm một nam châm không có cobalt. Năm 1982, hai nơi trong số đó tìm ra cùng một hợp chất của neodymium, sắt và boron, Sagawa ở Nhật Bản và Croat ở Mỹ [@coey2020; @sagawa1984; @croat1984]. Một lần khan hiếm đã góp phần làm ra nam châm tốt nhất thế giới.

::: example ex:dom-mass-of-neodymium (Trong một nam châm neodymium có gì?)
*Câu hỏi.* Neodymium chiếm bao nhiêu phần khối lượng của Nd₂Fe₁₄B?

*Đếm.* Hai nguyên tử 144,24, mười bốn nguyên tử 55,845 và một nguyên tử 10,81 cho $288{,}48 + 781{,}83 + 10{,}81 = 1081{,}12$ với một đơn vị công thức.

*Tỉ lệ.* Neodymium có $288{,}48/1081{,}12 = 26{,}7$ phần trăm, sắt 72,3 phần trăm và boron 1,0 phần trăm.

*Nhìn lại.* Nam châm mang tên neodymium phần lớn là sắt. Nam châm thật có nhiều neodymium hơn công thức một chút, vì lớp nằm giữa các hạt cần đến nó.
:::

::: figure fig:dom-mass-shares {fig=m3-08-mass-shares width=1}
Một trăm gam Nd₂Fe₁₄B, xếp theo nguyên tố. Tên ghi trên bao bì không đi theo khối lượng.
:::

## Hai kẻ thù {#sec:dom-two-enemies}

Kẻ thắng cuộc có hai điểm yếu, và cả hai đều là chuyện hoá học.

*Nhiệt.* Nhiệt độ Curie của nó chỉ là 312 °C. Rất lâu trước mức ấy, trật tự đã thưa đi và cái trục đã bớt nghiêm. Vì thế lực kháng từ giảm nhanh ở trên 100 °C, và các hạng thông thường chỉ được làm cho nhiệt độ không quá 80 °C [@wikipedianeodymiummagnet2026]. Trong một động cơ nóng, nam châm có thể mất một phần trật tự, và phần ấy không trở lại khi nguội. Một ít dysprosium hoặc terbium thay chỗ neodymium thì giữ hướng tốt hơn. Cả hai hiếm hơn nhiều, nên các nhà sản xuất tìm cách chỉ đưa chúng vào biên giới các hạt, nơi việc quay ngược bắt đầu [@coey2020]. Ở nơi còn nóng hơn, SmCo₅ hoặc alnico nhận việc. Alnico làm việc được đến khoảng 540 °C [@wikipediaalnico2026].

*Gỉ.* Biên giới các hạt có nhiều neodymium, mà neodymium phản ứng với nước và không khí. Không có lớp áo, nam châm bị ăn dọc theo các biên giới và rã thành bột [@wikipedianeodymiummagnet2026]. Vì vậy nó mặc một lớp da bằng nickel hoặc bằng nhựa. Lớp da này là một chi tiết có công việc riêng. Nam châm samarium và cobalt không cần đến nó [@wikipediasamariumcobalt2026].

Vậy nam châm tốt nhất không phải là tốt nhất ở mọi nơi. Dải nam châm ở cửa tủ lạnh thì dài, rẻ, mềm và ẩm. Không ban giám khảo nào trên đời giao việc ấy cho neodymium.

::: figure fig:dom-check-size-of-a-magnet {fig=m3-08-check-size-of-a-magnet width=1}
Dùng cho câu hỏi thứ nhất dưới đây. Nam châm bên trái làm được việc của nó. Nam châm bên phải có cùng tiết diện thì phải dài bao nhiêu?
:::

::: check chk:the-energy-of-a-magnet
1. Trong @fig:dom-check-size-of-a-magnet, nam châm bên trái có 280 kJ/m³ và vật liệu bên phải có 35 kJ/m³. Thể tích của nam châm bên phải phải lớn đến đâu?
2. Một chất rắn mới có độ từ dư 1,0 T và lực kháng từ 100 kA/m. Nó có đạt được giới hạn của @eq:dom-limit không?
3. Vì sao một móng ngựa bằng thép giữ được từ tính lâu hơn một khối ngắn bằng cùng loại thép?
:::
