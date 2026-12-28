---
title: Một ngày tính bằng oát
source: content/B2-metabolism-and-bioenergetics/01-a-calorie-on-the-table/05-a-day-in-watts.md
source_hash: f677d60f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười megajun, trải ra một ngày {#sec:nut-hundred-watts}

Ta hãy lấy một con số tròn cho phần còn lại của tập này. Nhân vật tự đặt ra của Tập B2 đốt 10 MJ mỗi ngày. Đó là một con số để tính, không phải một quy định cho ai cả. Những người đàn ông trong hộp cho 9,4 MJ vào những ngày yên tĩnh và 19,6 MJ vào những ngày làm việc nặng, nên 10 là một cỡ hợp lí.

Năng lượng cho mỗi giây là công suất (@sec:pwr-energy-and-power). Một ngày có 86 400 giây, nên

$$ P = \frac{E}{t} = \frac{10 \times 10^{6}\ \mathrm{J}}{86\,400\ \mathrm{s}} = 116\ \mathrm{W} . $$ {#eq:nut-power}

Chỉ thế thôi. Bạn gần nhất với bóng đèn kiểu cũ. Có đúng điều bạn đoán không? Nhiều người nói là ấm điện, vì một ngày sống có vẻ lớn hơn một bóng đèn. Nhưng ấm điện thì dùng hết 10 MJ trong 83 phút.

::: figure fig:nut-lamp {fig=b2-01-lamp-kettle-person width=1}
Công suất trên một trục đi theo luỹ thừa của mười. Người trong hình là nhân vật tự đặt ra, dùng 10 MJ mỗi ngày. Các giá trị khác là số tròn do chúng tôi chọn cho những đồ vật loại này.
:::

Con người là một bóng đèn không bao giờ tắt, cả ban đêm lẫn lúc xem phim. Một căn phòng có 25 người thì có 2,9 kW sưởi ấm. Lần sau, khi từ ngoài trời lạnh bước vào một căn phòng đông người, bạn sẽ biết vì sao trong đó ấm.

Công suất không như nhau suốt cả ngày. Trong @fig:nut-day, một người tự đặt ra ngủ 8 giờ ở 80 W, thức 13 giờ ở 110 W, và vận động 3 giờ ở 236 W. Ba hình chữ nhật cộng lại là 2778 Wh, tức là 10,0 MJ. Trong một đồ thị công suất theo thời gian, năng lượng là *diện tích*.

::: figure fig:nut-day {fig=b2-01-walk-through-a-day interactive=walk-through-a-day width=1}
Hãy đi qua một ngày của một người tự đặt ra. Hãy thay đổi công suất của ba phần trong ngày, rồi nhìn diện tích và giá trị trung bình.
:::

## Một ngày, bốn đơn vị {#sec:nut-four-units}

Bạn đã có một ngày tính bằng megajun và bằng oát. Với @sec:nut-gas-and-heat, bạn có thêm được một ngày tính bằng mol.

::: example ex:nut-day-of-oxygen (Một ngày cần bao nhiêu không khí?)
Với 460 kJ cho mỗi mol oxygen, 10 MJ cần $10\,000/460 = 21{,}7$ mol $\ce{O2}$. Ở 25 °C và 1 bar, một mol khí chiếm 24,8 L (@sec:nut-our-numbers). Vậy đó là 539 L oxygen tinh khiết, hay 696 g. Chỉ 21 phần trăm không khí là oxygen, nên đến cuối ngày, toàn bộ oxygen của khoảng 2,6 m³ không khí đã hết.

Với RQ bằng 0,85, có $0{,}85 \times 21{,}7 = 18{,}5$ mol $\ce{CO2}$ đi ra. Đó là 813 g.

*Có hợp lí không?* Nếu hỗn hợp là nửa này nửa kia như ở @ex:nut-mixture, thì nhiên liệu cho ngần ấy oxygen nặng 448 g. Vậy chưa đến nửa kilôgam nhiên liệu gặp 700 g oxygen, và hơn 800 g ra đi dưới dạng khí. Phần khối lượng còn lại là nước. Gần như toàn bộ carbon bạn ăn vào rời khỏi bạn qua đường mũi.
:::

::: figure fig:nut-four-units {fig=b2-01-a-day-in-four-units width=1}
Một ngày của nhân vật tự đặt ra, theo bốn đơn vị. Các mũi tên nói cần gì để đi từ đơn vị này sang đơn vị kia.
:::

Hãy nhìn lại câu cuối của ví dụ. Thức ăn không biến thành năng lượng, và cũng không biến mất. Từng nguyên tử carbon của nó ra đi dưới dạng carbon dioxide, còn các nguyên tử hydrogen ra đi dưới dạng nước. Không thiếu nguyên tử nào. Một cái chân làm được gì với một cú rơi như thế là câu hỏi của @sec:gib-muscle.

Và một người hít thở nhiều hơn hẳn 2,6 m³ mỗi ngày, vì không khí ta thở ra vẫn còn phần lớn oxygen của nó. Từ đó oxygen đi tiếp thế nào là chuyện của một tập khác.

## Nhiệt phải ra đi {#sec:nut-heat-leaves}

::: example ex:nut-if-nothing-left (Nếu không có gì ra đi thì sao?)
Hãy đặt người ấy vào một cái chăn hoàn hảo không cho nhiệt đi qua. Cơ thể nặng 70 kg, và mỗi kilôgam của cơ thể cần khoảng 3,5 kJ cho mỗi kelvin. Con số này nhỏ hơn của nước một chút, mà phần lớn cơ thể ta là nước. Sau một ngày, người ấy nóng bao nhiêu?

$$ \Delta T = \frac{10\,000\ \mathrm{kJ}}{70\ \mathrm{kg} \times \qty{3.5}{}\ \mathrm{kJ/(kg\,K)}} = 41\ \mathrm{K} . $$

*Có hợp lí không?* Người ấy sẽ ở 78 °C. Đây không phải là một kết quả về con người. Nó nói rằng cái chăn ấy không thể có. Một cơ thể sống phải cho nhiệt của mình đi, suốt thời gian và gần như toàn bộ.
:::

::: figure fig:nut-heat-must-leave {fig=b2-01-heat-must-leave width=1}
Một đồ thị tính ra: 70 kg với 116 W và không có lối ra cho nhiệt. Trong đồ thị này không có con người nào, chỉ có kilôgam.
:::

Trong một giờ, đồ thị ở @fig:nut-heat-must-leave lên 1,7 K. Vậy làn da, hơi thở và nước trên da không phải là chuyện nhỏ. Mỗi giây chúng mang đi 116 jun. Một con vật to thì có ít da so với khối lượng của mình, còn một con vật nhỏ thì có nhiều. Vì thế voi và chuột có những nỗi khổ khác nhau, và Tập B15 sẽ hỏi cả hai.

Trong lượng nhiệt này còn một điều nữa. Nó không dùng lại được. Nhiệt ở 37 °C trong một căn phòng 20 °C chỉ chạy được một động cơ kém, mà cơ thể thì hoàn toàn không có động cơ nào như thế. Phải dùng các bậc thang của @fig:nut-many-steps *trước khi* năng lượng thành nhiệt. Tế bào giữ lại một phần của một bước bằng cách nào? Đó là câu hỏi của Chương 2.

## Trước cửa {#sec:nut-map}

::: figure fig:nut-map {fig=b2-01-map-the-door width=1}
Tấm bản đồ của tập này. Mọi con đường trên đó đều xám, vì ta chưa đi con đường nào. Các lối vào thì có màu, và khung của chiếc lá và của ti thể cũng thế.
:::

@fig:nut-map là tấm bản đồ ở đầu tập này. Nó có ba lối vào: chất béo, đường và protein. Bây giờ bạn biết cái gì vào ở đó, và biết cái gì ra ở phía bên kia. Bạn biết tổng của toàn bộ nhiệt, và tỉ số của hai khí cho bạn biết cửa nào được dùng nhiều nhất. Tất cả những điều ấy mà không cần một phản ứng nào. Ta hãy mở cửa.
