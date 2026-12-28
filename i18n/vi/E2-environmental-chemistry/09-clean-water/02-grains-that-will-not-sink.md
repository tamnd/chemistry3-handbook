---
title: Những hạt không chịu chìm
source: content/E2-environmental-chemistry/09-clean-water/02-grains-that-will-not-sink.md
source_hash: 271789d2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tám xentimét trong một ngày {#sec:tap-eight}

Một viên sỏi rơi qua cốc nước trong chớp mắt. Hãy nghiền viên sỏi thành bụi, khuấy vào nước, và nước đục suốt nhiều ngày. Vẫn là loại đá ấy, với khối lượng riêng ấy. Điều đã thay đổi là kích thước.

Hai thứ cùng kéo một hạt trong nước. Trọng lượng của hạt, trừ đi trọng lượng của phần nước mà hạt đẩy sang bên, kéo nó xuống. Lực này đi theo thể tích, tức là theo luỹ thừa bậc ba của đường kính $d$. Lực ma sát của nước giữ hạt lại, và với một quả cầu nhỏ và chậm, nó chỉ đi theo luỹ thừa bậc một của $d$. Hai lực cân bằng gần như ngay lập tức, và từ đó hạt chìm với tốc độ không đổi. George Stokes tìm ra lực ma sát này năm 1851 [@wikipediastokeslaw2026]. Chúng ta nhận nó như có sẵn, còn Tập P4 dùng nó cho một việc khác, cho những phân tử gặp nhau (@eq:cro-stokes-einstein).

*Một quả cầu nhỏ chìm nhanh đến đâu.* Một quả cầu có đường kính $d$, nặng hơn nước $\Delta\varrho$ trong mỗi mét khối, chìm với tốc độ
$$ v = \frac{\Delta\varrho\; g\; d^{2}}{18\,\eta}. $$ {#eq:tap-stokes}
Ở đây $g = 9{,}81\ \mathrm{m/s^2}$, và $\eta$ là độ nhớt của nước, $1{,}0\times 10^{-3}$ Pa s ở 20 °C. Định luật đúng cho một quả cầu chìm chậm, sao cho nước khép lại phía sau nó mà không có xoáy.

::: example ex:tap-clay (Một hạt sét và một bông cặn)
Một hạt 1 µm cần bao lâu để đi hết 3 m xuống đáy của một bể lắng? Lấy khối lượng riêng 2650 kg/m³ cho đá và 1000 kg/m³ cho nước.

Trước hết hãy đoán: một ngày thì dài, vậy một hai giờ.

Phép tính. $\Delta\varrho = 1650$ kg/m³, và
$$ v = \frac{1650 \times \qty{9.81}{} \times (\qty{1.0e-6}{})^2}{18 \times \qty{1.0e-3}{}} = \qty{9.0e-7}{}\ \mathrm{m/s}. $$
Như vậy là 7,8 cm trong một ngày. Để đi 3 m, hạt cần 39 ngày.

Bây giờ đến một bông cặn. Nó là một đống xốp gồm nhiều hạt, với nước trong mọi khe hở, nên hầu như không nặng hơn nước. Lấy phần nặng hơn là 10 kg/m³, và đường kính 0,5 mm:
$$ v = \frac{10 \times \qty{9.81}{} \times (\qty{5.0e-4}{})^2}{18 \times \qty{1.0e-3}{}} = \qty{1.4e-3}{}\ \mathrm{m/s}. $$
Nó rơi 3 m trong 37 phút.

*Điều này có nghĩa là:* nhà máy của thành phố tự nghĩ ra có 3,6 giờ. Bông cặn xuống đến đáy kịp lúc, còn hạt sét vẫn ở trên cao. Bông cặn nhanh hơn 1500 lần, dù nó "nhẹ hơn trong nước" một trăm sáu mươi lần. Kích thước thắng, vì nó được tính hai lần.
:::

::: figure fig:tap-speed-against-size {fig=e2-09-speed-against-size width=1}
Tốc độ chìm theo đường kính, cả hai theo luỹ thừa của mười. Đường trên là đá, đường dưới là một bông cặn xốp. Nét đứt là tốc độ đưa một hạt đi xuống 3 m trong 3,6 giờ. Tính bằng @eq:tap-stokes, và chỉ vẽ đến chỗ định luật còn đúng.
:::

Hãy nhìn độ dốc của các đường trong @fig:tap-speed-against-size. Kích thước gấp mười thì tốc độ gấp một trăm. Và hãy nhìn đầu bên trái. Một hạt 0,1 µm chìm chưa đến một milimét trong một ngày. Những cú đẩy của các phân tử nước cũng làm nó xê dịch xa gần bằng thế (@exr:tap-ten-microns). Một hạt như vậy cả năm cũng không lắng. Chất rắn lơ lửng mãi trong chất lỏng như thế, với những hạt quá nhỏ để thấy được, có tên là *chất keo*.

## Vì sao chúng không dính vào nhau? {#sec:tap-why-not}

Lời đáp cho hạt nhỏ là hạt to. Trong một cốc nước bùn, mỗi giây có hàng nghìn hạt gặp nhau. Hai hạt chạm nhau đáng lẽ có thể giữ lấy nhau, vì giữa mọi vật chất đều có một lực hút yếu khi chúng đến đủ gần. Vì sao chúng không làm thế?

Chúng có điện tích, và trong nước sông thì phần lớn là cùng một loại: đất sét và chất nâu mang điện âm [@wikipediacoagulation2026]. Hai hạt âm đẩy nhau ra trước khi đến đủ gần cho lực hút yếu ấy (@fig:tap-grains-push-apart). Các ion dương của nước tụ quanh mỗi hạt như một đám mây. Nhìn từ xa thì hạt có vẻ trung hoà. Nhưng khi hai hạt đến gần, hai đám mây gặp nhau trước, và chúng đẩy nhau.

::: figure fig:tap-grains-push-apart {fig=e2-09-grains-push-apart width=1}
Bên trái: hai hạt có bề mặt âm, mỗi hạt có một đám mây ion dương. Hai đám mây gặp nhau, và hai hạt rời nhau. Bên phải: năng lượng của hai hạt theo khoảng cách giữa chúng. Chúng phải leo qua một ngọn đồi rồi mới rơi xuống hố. Hình vẽ, không theo tỉ lệ.
:::

Vậy nhà máy phải dẹp ngọn đồi đi. Có hai cách. Thêm ion của bất kì muối nào cũng làm đám mây mỏng lại, và các hạt đến gần nhau hơn rồi mới đẩy nhau. Một phần bùn của con sông lớn thành bông cặn ở nơi nó gặp muối của biển [@wikipediaturbiditymaximum2026]. Nhưng với nước uống thì chừng ấy muối là quá nhiều. Cách tốt hơn là một ion có điện tích cao, bám vào hạt và làm mất điện tích của hạt. Khi ấy một ít là đủ.

::: figure fig:tap-salt-makes-them-meet {fig=e2-09-salt-makes-them-meet width=1 interactive=floc-grows}
Cùng những hạt ấy, trước khi có muối và sau khi có muối. Với các ion dương điện tích cao trên bề mặt, chúng không đẩy nhau nữa, và chạm nhau ở đâu thì ở lại đó. Hình động thêm từng cuộc gặp một. Hình vẽ.
:::

Trong nhà máy, các muối làm việc này là muối của nhôm và của sắt. Ion của chúng có điện tích 3+. Và chúng còn làm một việc thứ hai. Trong nước gần trung tính, nhôm và sắt tạo thành hydroxide rắn (@law:sto-ksp):
$$ \ce{Al^3+ + 3 HCO3- -> Al(OH)3 + 3 CO2}. $$ {#eq:tap-alum}
Hydroxide ấy là một chất nhầy màu trắng. Nó lớn lên giữa các hạt, bọc lấy chúng và mang chúng đi theo. Hydrogencarbonate ở vế trái có trong hầu hết các con sông. Từ phương trình bạn đọc ra được cái giá: muối ăn mất một phần hydrogencarbonate, nên nước hơi acid hơn, và nhà máy phải canh pH của mình. Với nhôm, chất nhầy tạo thành tốt nhất ở pH từ 5,5 đến 7,7 [@wikipediawaterpurification2026].

::: definition def:tap-flocculation (Sự tạo bông) {lean="none: một định nghĩa"}
**Sự tạo bông** là việc các hạt nhỏ trong một chất lỏng lớn dần thành những bông xốp đủ to để lắng xuống hoặc để lọc được. Trước đó phải có một muối lấy đi điện tích đang giữ các hạt xa nhau. Bước đầu tiên này thường có tên riêng, *sự keo tụ*.
:::

::: figure fig:tap-three-views {fig=e2-09-three-views-floc width=1}
Ba cách nhìn một cốc nước. Bên trái, điều bạn thấy: nước nâu, và một giờ sau là nước trong ở trên bùn. Ở giữa, điều các hạt làm. Bên phải, điều các kí hiệu nói.
:::

*Vì sao phải chậm?* Trong nhà máy, người ta khuấy muối vào thật nhanh, để muối có mặt ở mọi nơi trước khi chất nhầy tạo thành. Sau đó các mái chèo quay chậm. Các hạt phải gặp nhau, và muốn thế thì cần có chuyển động. Nhưng bông cặn mềm như một bông tuyết. Nếu khuấy mạnh, bạn xé nó ra, và lại có những hạt như cũ.

*Bao nhiêu muối?* Quá ít thì không có tác dụng. Quá nhiều cũng không ích gì: các hạt nhận nhiều ion dương đến mức chúng lại đẩy nhau ra, lần này với dấu ngược lại. Và không bảng nào cho sẵn lượng đúng, vì mỗi con sông một khác, và sau mỗi trận mưa lại khác. Vì vậy người ở nhà máy làm điều mà bạn sẽ làm trong @lab:tap-milky-glass. Họ xếp một dãy cốc với cùng một loại nước, cho vào mỗi cốc một lượng muối khác nhau, khuấy tất cả, và xem cốc nào trong ra [@wikipediacoagulation2026].

## Cát không phải là cái sàng {#sec:tap-sand}

Sau bể lắng còn lại một ít bông cặn nhỏ. Bây giờ nước đi qua một lớp cát dày từ 0,6 đến 1,2 m, với những hạt từ 0,5 đến 1 mm [@wikipediarapidsand2026]. Hãy nhìn một hạt 0,5 mm. Nếu ba hạt tròn chạm nhau, khe giữa chúng để lọt một quả cầu bằng 15 phần trăm kích thước của chúng. Như thế là 0,08 mm, tức là 80 µm. Một mầm bệnh dài khoảng 1 µm. Khe ấy rộng gấp tám mươi lần nó.

Vậy cát không thể là một cái sàng. Thế mà nó vẫn làm được việc. *Vì sao?*

::: figure fig:tap-sand {fig=e2-09-sand-from-inside width=1}
Bên trong một lớp cát. Khe thì rộng và đường đi thì dài. Ở mỗi hạt cát nước phải rẽ, và thứ ở trong nước chạm vào cát hết lần này đến lần khác. Thứ gì đã mất điện tích thì dính lại. Hình vẽ: mầm bệnh thật nhỏ hơn ở đây nhiều.
:::

Đường đi thì dài. Trong một mét cát, nước đi qua chừng hai nghìn lớp hạt, và ở mỗi lớp nó lại rẽ. Một bông cặn hoặc một mầm bệnh chạm vào cát nhiều lần. Nếu nó có thể dính thì chỉ cần dính một lần. Điện tích lại quyết định. Cát cũng mang điện âm, nên hạt nào còn giữ điện tích của mình thì bị đẩy ra và chui ra ở phía dưới. Nếu muối hỏng việc thì cát cũng hỏng việc. Hai bước là một.

Sau vài giờ, lớp cát đã đầy. Khi ấy người ta cho nước đi qua từ phía dưới lên, nhanh đến mức cát nổi lơ lửng, và bùn trôi theo nước rửa. Nhiều nhà máy làm việc này vài lần một ngày [@wikipediarapidsand2026]. Tập T1 đi theo phần nước này trong bảng cân bằng của cả một nhà máy.

::: check chk:tap-sink
@fig:tap-check-sink vẽ ba hạt A, B và C, và mỗi hạt cần bao lâu để đi 3 m.

1. Hạt nào cần khoảng một tuần? Hạt nào xuống đến đáy trong thời gian của cái bể tự nghĩ ra?
2. Hai hạt cùng một loại đá có cỡ 2 µm và 6 µm. Hạt to nhanh hơn bao nhiêu lần?
3. Nước lạnh sánh hơn nước ấm. Ở 5 °C, độ nhớt gấp khoảng 1,5 lần độ nhớt ở 20 °C. Mùa nào nhà máy cần bông cặn to hơn, hoặc cần nhiều thời gian hơn?
4. Vì sao một lớp cát giữ được những mầm bệnh nhỏ hơn khe của nó tám mươi lần?
:::

::: figure fig:tap-check-sink {fig=e2-09-check-sink width=1}
Dùng cho @chk:tap-sink. Thời gian để đi 3 m theo đường kính của một hạt đá, với ba hạt. Tính bằng @eq:tap-stokes.
:::
