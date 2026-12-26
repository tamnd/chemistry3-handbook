---
title: Ống khói mang đi những gì
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/03-what-the-chimney-takes.md
source_hash: 96bc47fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cô thợ kĩ thuật đứng trong tầng hầm, cầm một cái ống nhỏ đưa vào dòng khói của nồi hơi. Cô đọc hai con số, tỉ lệ oxygen và nhiệt độ. Rồi cô nói: "Sáu phần trăm khí đốt của nhà mình bay qua mái." Cô không xem đồng hồ khí đốt, cũng chẳng xem hoá đơn. Làm sao cô biết?

## Ba lối ra {#sec:enr-three-ways}

Nhiệt của ngọn lửa có ba lối ra khỏi nồi hơi. Phần lớn đi vào nước, và đó là thứ bạn trả tiền để có. Một ít đi qua thành nồi ra tầng hầm. Phần còn lại ra theo khói (@fig:enr-what-leaves-by-the-roof).

::: figure fig:enr-what-leaves-by-the-roof {fig=t1-09-what-leaves-by-the-roof width=1}
Nhiệt của khí đốt đi đâu, khi có 20 phần trăm không khí dư và khói 150 °C. Bề rộng của mỗi dải là phần của nó trong nhiệt trị thấp. Con số một phần trăm cho thành nồi là số tròn của chúng tôi.
:::

Dải khói rộng vì hai lí do. Khói *nóng*, và khói *nhiều*. Lí do thứ nhất là nhiệt độ. Lí do thứ hai là không khí, và oxygen trong khói cho biết đã có bao nhiêu không khí. Bạn đã làm phép tính này ở Chương 4: với methane, phần dư là $e = 0{,}895\,y/(0{,}21-y)$, trong đó $y$ là tỉ lệ oxygen trong khói khô. Vậy hai số đo là đủ.

::: example ex:enr-chimney (Hai số đo và một phần mất đi)
*Câu hỏi.* Máy đo chỉ 3,8 phần trăm oxygen trong khói khô, và khói có 150 °C. Khí đốt và không khí đã đi vào ở 25 °C. Phần nào của nhiệt trị thấp bay lên ống khói?

*Không khí.* $e = 0{,}895 \times 0{,}038/(0{,}21-0{,}038) = 0{,}198$, nên đã có 20 phần trăm không khí dư.

*Khói* của một mol methane khi ấy là 1 mol carbon dioxide, 2 mol nước, 0,40 mol oxygen và 9,03 mol nitơ.

*Nhiệt của khói,* theo cột 150 °C trong bảng ở @sec:enr-sea-level:
$$ 1 \times \qty{4.97}{} + 2 \times \qty{4.25}{} + \qty{0.40}{} \times \qty{3.73}{} + \qty{9.03}{} \times \qty{3.65}{} = \qty{47.9}{kJ} . $$

*Tỉ lệ* là $47{,}9/802{,}3 = 6{,}0$ phần trăm.

*Các nhiệt độ khác.* Với cùng lượng không khí ấy, khói 60, 100 và 200 °C cho 1,7; 3,6 và 8,4 phần trăm.

*Nhìn lại.* Cô thợ nói đúng, và cô không cần hoá đơn. Nhưng cô mới chỉ tìm ra phần khói mang đi *vì khói nóng*. Nước trong khói vẫn là hơi, và 88 kJ của nó không nằm trong con số này.
:::

::: figure fig:enr-chimney-loss-lines {fig=t1-09-chimney-loss-lines width=1}
Phần mà khói nóng mang đi, với bốn số đo oxygen. Các đường bắt đầu ở 25 °C và gần như thẳng. Chúng đúng chừng nào nước còn là hơi.
:::

Các đường trong @fig:enr-chimney-loss-lines gần như thẳng. Vậy ở tầng hầm chỉ cần một quy tắc ngắn. Với methane,
$$ \text{phần mất, tính bằng phần trăm} \approx (\qty{0.041}{} + \qty{0.035}{}\,e)\,(t - \qty{25}{\degree C}) , $$ {#eq:enr-loss-rule}
trong đó $t$ tính bằng °C và viết không kèm đơn vị. Số hạng thứ nhất là khói của lượng không khí vừa đủ. Số hạng thứ hai là phần không khí chẳng ai cần. @exr:enr-straight-loss yêu cầu bạn tìm ra cả hai con số.

Điều này nói gì với chủ một nồi hơi? Với 4 phần trăm oxygen, mỗi độ trong ống khói tốn khoảng 0,05 phần trăm khí đốt. Thế là ít. Nhưng cứ cho là một nồi hơi bẩn bên trong thì khói nóng hơn 50 độ. Như thế là 2,4 phần trăm, trong từng giờ của mùa đông.

::: figure fig:enr-chimney-slider {fig=t1-09-chimney-slider width=1 interactive=enr-chimney-slider}
Cũng các dải ấy cho hai nồi hơi. Nhiều không khí hơn hay nhiệt độ cao hơn đều làm dải khói rộng ra. Trong bản chuyển động, bạn tự đặt tỉ lệ oxygen và nhiệt độ.
:::

## Sao không bớt không khí đi? {#sec:enr-less-air}

Bạn thấy trong hình: ít không khí thì mất ít nhiệt. Vậy vì sao cô thợ vẫn để lại 3 hay 4 phần trăm oxygen trong khói? Cô có thể chỉnh về 0 và tiết kiệm thêm một phần trăm nữa cơ mà.

Vì qua khỏi mốc 0 là nguy hiểm. Khí đốt và không khí không bao giờ trộn đều hoàn toàn. Nếu không khí chỉ vừa đủ cho toàn bộ khí đốt thì ở một góc nào đó của ngọn lửa sẽ thiếu không khí, và ở đó sinh ra carbon monoxide. Chương 4 đã hứa với bạn câu này, và đây là nó: thừa không khí thì tốn tiền, còn thiếu không khí thì mất thứ quý hơn tiền.

::: remark rem:enr-leave-the-air-alone (Hơi ấm không đáng giá bằng không khí)
**Không ai được bịt hay che một lỗ thông gió, một cửa thoát khí hay một ống khói để giữ hơi ấm, vì trong những căn phòng như thế có một chất khí không mùi làm chết người.** Chất khí ấy là carbon monoxide. Bạn cũng không nhìn thấy nó. Phòng nào có lửa thì cần không khí mới, và các lỗ thông gió ở đó là vì vậy.

**Khi chuông báo kêu, hoặc khi nhiều người cùng bị đau đầu: hãy ra ngoài, rồi gọi số cấp cứu (ở Việt Nam là 115, và nếu không gọi được thì gọi 113).** Không ai quay vào trước khi lực lượng cứu hộ cho phép. Đau đầu, chóng mặt và buồn nôn là những dấu hiệu đầu tiên, và ra chỗ thoáng thì chúng có thể dịu đi [@nhscarbonmonoxide2025]. Tập F2 có trang riêng về chất khí này.

Một cái máy báo carbon monoxide rất đáng tiền. Và chỉ người đã được đào tạo mới mở nồi hơi hay chỉnh không khí của nó. Các con số của mục này là để đọc một bản báo cáo, không phải để hướng dẫn vặn một con ốc nào.
:::

## Điểm sương của khói {#sec:enr-dew-point}

Trong khói vẫn còn 88 kJ, nằm trong hai mol nước. Đó là 11 phần trăm, nhiều hơn phần mà bản thân khói nóng mang theo. Nồi hơi có lấy được phần này không?

Có, nếu nó làm khói đủ lạnh. Hãy nghĩ đến một cái cốc lạnh trong ngày nóng. Nước từ không khí đọng lên nó ngay khi cốc lạnh hơn điểm sương của không khí. Chương 6 có phép tính này cho không khí trong phòng. Khói chứa nhiều nước hơn hẳn, nên điểm sương của nó cao hơn hẳn.

::: example ex:enr-dew-of-smoke (Khói biết đổ mưa)
*Câu hỏi.* Khói của ngọn lửa có 20 phần trăm không khí dư được làm nguội ở 1 atm. Những giọt đầu tiên hiện ra ở nhiệt độ nào? Ở 40 °C có bao nhiêu nước ở thể lỏng, và nó cho bao nhiêu nhiệt?

*Phần của nước.* 2 mol trong 12,43 mol là 16,1 phần trăm. Vậy hơi nước có áp suất $0{,}161 \times 101{,}3 = 16{,}3$ kPa.

*Điểm sương.* Nước có áp suất hơi này ở 55,7 °C [@iapws2012]. Những giọt đầu tiên xuất hiện ở đó.

*Ở 40 °C*, áp suất hơi là 7,38 kPa. Khi có giọt nước ở bên, hơi nước chỉ có được chừng ấy. Khói khô, 10,43 mol, có phần còn lại, $101{,}3 - 7{,}4 = 93{,}9$ kPa. Vậy vẫn còn
$$ \qty{10.43}{mol} \times \frac{\qty{7.38}{}}{\qty{93.9}{}} = \qty{0.82}{mol} $$
hơi nước. Phần kia, $2 - 0{,}82 = 1{,}18$ mol, ở thể lỏng.

*Nhiệt.* $1{,}18 \times 44{,}0 = 51{,}9$ kJ, và $51{,}9/802{,}3 = 6{,}5$ phần trăm nhiệt trị thấp.

*Nhìn lại.* Khói 40 °C chỉ mang đi 0,7 phần trăm. Vậy nước của ngôi nhà nhận $100 - 0{,}7 + 6{,}5 = 105{,}8$ phần trăm giá trị *thấp*, chưa kể thành nồi. Đây lại chính là tờ quảng cáo của Mục 9.2. Muốn có 108 phần trăm thì khói phải xuống đến 30 °C.
:::

::: figure fig:enr-dew-point-of-smoke {fig=t1-09-dew-point-of-smoke width=1}
Áp suất hơi của nước, và khói trên đường nguội xuống. Nó gặp đường cong ở 55,7 °C, và từ đó đi theo đường cong. Độ cao nó mất đi đã thành giọt nước.
:::

::: figure fig:enr-extra-heat-from-drops {fig=t1-09-extra-heat-from-drops width=1}
Phần mà nước của nồi hơi nhận được, theo nhiệt độ của khói. Phía trên điểm sương, đường này giảm thoai thoải. Phía dưới điểm sương, các giọt nước nâng nó lên rất dốc.
:::

Nồi hơi làm được việc này gọi là *nồi hơi ngưng tụ*. Khói chỉ nguội được đến nhiệt độ của nước từ các phòng quay về. Vậy nước phải quay về ở dưới khoảng 55 °C, và một bách khoa toàn thư cũng cho con số ấy [@wikipediacondensingboiler2026]. Nếu dàn sưởi nhỏ và nóng thì nước quay về còn quá ấm, chẳng có giọt nào hiện ra, và cái nồi hơi đắt tiền chạy y như một cái rẻ tiền (@fig:enr-extra-heat-from-drops).

Các giọt nước cũng có cái giá của chúng. Chúng là một acid yếu, và chúng có thể ăn mòn những bộ phận kim loại không được làm ra để chịu acid [@wikipediacondensingboiler2026]. Với một mét khối khí đốt thì có 0,9 kg nước như thế ở 40 °C. Nồi hơi loại này cần đường thoát nước và vật liệu phù hợp. Nồi hơi cũ không có cả hai, nên khói của nó phải *ở trên* điểm sương.

## Đám mây không phải là khói {#sec:enr-cloud}

Bây giờ trở lại buổi sáng băng giá. Đám mây trắng là gì?

Hơi nước thì không nhìn thấy được. Trong khói của nồi hơi có rất nhiều hơi nước, mà bạn chẳng thấy gì. Thứ bạn thấy là các giọt nước, những giọt li ti, và chúng hình thành ở bên ngoài, trong không khí lạnh. Cũng chính là đám mây bay ra từ miệng bạn vào mùa đông.

::: figure fig:enr-cloud-is-not-smoke {fig=t1-09-cloud-is-not-smoke width=1}
Hơi, giọt, rồi lại hơi. Đám mây bắt đầu ở chỗ khói đã trộn với đủ không khí lạnh, và kết thúc ở chỗ có nhiều không khí khô đến mức các giọt bay hơi.
:::

Hãy nhìn hai đầu của một đám mây (@fig:enr-cloud-is-not-smoke). Giữa ống khói và đám mây thường có một quãng trống. Trong quãng ấy nước vẫn là hơi. Còn ở đầu xa, đám mây không tản ra như khói. Nó *biến mất*, vì các giọt bay hơi vào không khí mới. Khói thật, làm từ muội than, thì loãng dần loãng mãi mà không bao giờ như vậy.

Vì sao đám mây của nồi hơi tốt lại dày thế? Khói của nó đi ra ở 45 °C, và ở nhiệt độ này nó đã đầy hơi nước đến tận chỗ cuối cùng. Chỉ cần một ít không khí lạnh là các giọt hình thành ngay ở miệng ống khói. Khói của nồi hơi cũ thì nóng, 170 °C, và có 8 phần trăm oxygen, nên nước trong đó đã bị rất nhiều không khí làm loãng. Đến khi nó đủ lạnh để có giọt thì nó đã trộn với một lượng không khí mùa đông nhiều gấp bảy hay tám lần nó, và hầu như không còn hơi nước cho một đám mây.

Giờ đến chuyện tiền. Nồi hơi mới lấy được từ các giọt nước ở 45 °C 5,0 phần trăm giá trị thấp và mất 0,9 phần trăm theo khói nóng, nên nước nhận khoảng 104 phần trăm. Nồi hơi cũ mất $(0{,}041 + 0{,}035 \times 0{,}551) \times 145 = 8{,}7$ phần trăm, nên nước của nó nhận 91,3. Để có cùng hơi ấm, nó cần lượng khí đốt gấp $104{,}0/91{,}3 = 1{,}14$ lần. *Đám mây dày đứng trên ngôi nhà đốt ít hơn.*

Có một lời nhắc về quy tắc này. Đám mây còn tuỳ vào cái rét, vào gió và vào việc nồi hơi đang chạy mạnh đến đâu trong lúc ấy. Liếc nhìn mái nhà một cái thì bạn biết trong khói có nước. Nó không cho bạn biết hoá đơn.

::: figure fig:enr-check-two-chimneys {fig=t1-09-check-two-chimneys width=1}
Câu hỏi tự kiểm tra. Nồi hơi A có ít không khí và khói nóng, nồi hơi B có nhiều không khí và khói nguội hơn. Nồi nào mất ít nhiệt hơn?
:::

::: check chk:enr-chimney
1. Trả lời câu hỏi của @fig:enr-check-two-chimneys.
2. Oxygen vẫn ở 4 phần trăm, còn khói nguội đi 40 độ. Tiết kiệm được khoảng bao nhiêu khí đốt?
3. Vì sao thêm không khí lại làm điểm sương của khói *hạ xuống*?
4. Vào một ngày ấm và khô, đám mây trên cùng cái nồi hơi ấy nhỏ hơn. Có phải nồi hơi kém đi không?
:::
