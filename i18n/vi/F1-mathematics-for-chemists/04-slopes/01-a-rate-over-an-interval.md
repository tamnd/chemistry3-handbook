---
title: Tốc độ trong một khoảng
source: content/F1-mathematics-for-chemists/04-slopes/01-a-rate-over-an-interval.md
source_hash: 7133bab6
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1850, vào lúc 8 giờ sáng, Ludwig Wilhelmy trộn nước đường với nitric acid trong một ống thuỷ tinh. Rồi ông nhìn qua ống ấy đến tận sáu rưỡi chiều, và hết lần này đến lần khác ghi lại một con số [@wilhelmy1850; @leicester1952].

Ông thấy được gì? Đường ăn thường ngày, tức đường mía, làm một điều lạ với ánh sáng. Khi ánh sáng dao động trong một mặt phẳng đi qua dung dịch, mặt phẳng ấy quay sang phải, và có một dụng cụ đọc được góc quay. Có acid, đường dần dần kết hợp với nước, và mỗi phân tử tách thành hai phân tử nhỏ hơn.

::: reaction rxn:slo-inversion (Đường mía và nước)
$$
\ce{C12H22O11(aq) + H2O(l) -> C6H12O6(aq) + C6H12O6(aq)}
$$
:::

Hai sản phẩm là glucose (glucozơ) và fructose (fructozơ). Chúng có cùng công thức nhưng cấu tạo khác nhau. Cả hai gộp lại làm mặt phẳng quay sang trái. Vì vậy góc giảm trong khi phản ứng diễn ra, và Wilhelmy theo dõi được phản ứng mà không phải mở ống. Acid lúc cuối vẫn y như lúc đầu. Đây là những số đo đầu tiên của ông sau khi trộn.

| Thời gian, min | 15 | 30 | 45 | 60 | 75 | 90 |
| --- | --- | --- | --- | --- | --- | --- |
| Góc, ° | 43,75 | 41,00 | 38,25 | 35,75 | 33,25 | 30,75 |

Như thế là nhanh đến mức nào?

## Phần lên chia cho phần ngang {#sec:slo-rise-over-run}

Hãy lấy hai số đo, chẳng hạn ở phút 15 và phút 60. Hỏi hai câu. Góc đã đi được bao xa, và mất bao lâu?

Ta gọi góc là $\alpha$ (đọc là "an-pha") và thời gian là $t$. Độ biến thiên của góc viết là $\Delta\alpha$, đọc là "đen-ta an-pha". Dấu $\Delta$ thay cho mấy chữ "độ biến thiên của". Nó luôn là giá trị sau trừ giá trị trước:

$$ \Delta\alpha = \qty{35.75}{}^\circ - \qty{43.75}{}^\circ = -\qty{8.00}{}^\circ, \qquad \Delta t = \qty{60}{min} - \qty{15}{min} = \qty{45}{min}. $$

Chia số thứ nhất cho số thứ hai, bạn biết góc thay đổi bao nhiêu trong một phút:

$$ \frac{\Delta\alpha}{\Delta t} = \frac{-\qty{8.00}{}^\circ}{\qty{45}{min}} = -\qty{0.178}{}\ \frac{{}^\circ}{\mathrm{min}}. $$ {#eq:slo-mean-rate}

Hãy đọc to lên: "đen-ta an-pha trên đen-ta t bằng âm 0,178 độ mỗi phút". Đó là [tốc độ trung bình]{.idx} của sự thay đổi từ phút 15 đến phút 60. Trên đồ thị của @fig:slo-rise-and-run, đó là độ dốc của đường thẳng qua hai điểm: đoạn đi lên hay đi xuống, chia cho đoạn đi sang phải. Vì thế nhiều người nhớ nó là phần lên chia cho phần ngang.

::: figure fig:slo-rise-and-run {fig=f1-04-rise-and-run width=0.8}
Độ dốc giữa hai số đo của năm 1850. Đường thẳng đi xuống 8,00° trong khi đồng hồ chạy 45 min [@leicester1952].
:::

Kết quả có ba phần, và bạn cần đủ cả ba. Dấu trừ nói rằng góc giảm. Con số nói giảm bao nhiêu. Đơn vị nói cách dùng con số: nhân với số phút thì được số độ. Trong 10 phút, góc giảm khoảng 1,8°. Một độ dốc không có đơn vị không cho bạn biết điều đó. Nó là 0,178 mỗi phút hay mỗi ngày?

## Hai số đo nào? {#sec:slo-which-interval}

Vì sao là 15 và 60? Vì ta đã chọn thế. Người khác chọn hai số khác, và được một độ dốc khác. Đây là phần còn lại trong ngày của Wilhelmy.

| Thời gian, min | 120 | 180 | 240 | 330 | 450 | 570 | 630 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Góc, ° | 26,00 | 18,25 | 11,50 | 2,75 | −4,50 | −8,75 | −10,00 |

Từ phút 60 đến phút 240, góc giảm 24,25° trong 180 phút, tức là $-0{,}135$ độ mỗi phút. Từ phút 15 đến cuối ngày, góc giảm 53,75° trong 615 phút, và đó là $-0{,}087$. @fig:slo-three-intervals vẽ cả ba đường thẳng.

::: figure fig:slo-three-intervals {fig=f1-04-three-intervals width=0.85}
Mọi số đo của một ngày năm 1850, và ba độ dốc lấy từ đó. Mỗi độ dốc thuộc về khoảng của riêng nó. Điểm đầu tiên là số đo trước khi cho acid vào.
:::

Ba người, một bảng số, ba đáp án, và ai cũng chia đúng. Phản ứng chậm dần khi đường cạn dần, nên tốc độ của buổi sáng không phải là tốc độ của cả ngày. Tốc độ trung bình là một câu nói về một khoảng. Hãy ghi kèm hai thời điểm của nó, nếu không thì chẳng ai kiểm tra được.

::: pitfall pit:slo-later-minus-earlier (Sau trừ trước, ở cả tử lẫn mẫu)
Bạn bắt đầu với điểm nào cũng được, miễn là tử số và mẫu số theo cùng một thứ tự. Nếu bạn lấy góc sau trừ góc trước, rồi lấy thời gian trước trừ thời gian sau, thì dấu bị đảo. Khi đó trông như thể đường đang quay trở lại.
:::

## Hai người bạn {#sec:slo-two-friends}

Bây giờ bạn có thể phân xử cuộc cãi nhau về không khí. Mỗi người bạn có một độ dốc, và @fig:slo-two-answers vẽ cả hai.

::: example ex:slo-mlo (Đang giảm hay đang tăng?)
Từ tháng 5 đến tháng 9 năm 2025, đồng hồ chạy 123 ngày. Đó là $123/365 = 0{,}337$ năm. $\ce{CO2}$ thay đổi $424{,}11 - 429{,}66 = -5{,}55$ ppm, nên tốc độ trung bình là (yr là kí hiệu của năm)
$$ \frac{-\qty{5.55}{}\ \mathrm{ppm}}{\qty{0.337}{}\ \mathrm{yr}} = -\qty{16.5}{}\ \mathrm{ppm/yr}. $$
Từ tháng 5 năm 2024 đến tháng 5 năm 2025, nó thay đổi $429{,}66 - 426{,}62 = +3{,}04$ ppm trong một năm:
$$ \frac{+\qty{3.04}{}\ \mathrm{ppm}}{1\ \mathrm{yr}} = +\qty{3.04}{}\ \mathrm{ppm/yr}. $$
Nhìn dài hơn thì đáp án cũng gần như vậy. Tháng 5 năm 1995 có 363,16 ppm. Trong 30 năm, không khí tăng thêm 66,50 ppm, và $66{,}50/30 = 2{,}22$ ppm mỗi năm.
:::

::: figure fig:slo-two-answers {fig=f1-04-two-answers width=0.85}
Một đường cong và hai độ dốc. Đường xanh lục nối cùng một tháng của hai năm. Đường đỏ nối chỗ cao nhất và chỗ thấp nhất của một mùa hè. Số liệu: [@scripps2026].
:::

Cả hai độ dốc đều đúng. Chúng trả lời hai câu hỏi. Vào mùa xuân và mùa hè, cây cối phương bắc ra lá và lấy $\ce{CO2}$ từ không khí. Vào mùa thu và mùa đông, lá rụng mục đi và trả nó lại [@kelly2013]. Người bạn thứ nhất đã đo một mùa hè. Người bạn thứ hai lấy cùng một tháng hai lần, nên các mùa bù trừ nhau, và cái còn lại là mức tăng từ năm này sang năm khác.

Hãy thử với tháng khác. Từ tháng 9 năm 2024, với 421,60 ppm, đến tháng 9 năm 2025, không khí tăng thêm 2,51 ppm. Đó không phải là 3,04, nhưng vẫn là tăng. Muốn biết không khí đang đi về đâu, hãy so một tháng với chính tháng ấy của năm khác.

Hãy nhìn độ dốc thứ nhất thêm một lần nữa. $\ce{CO2}$ giảm với tốc độ 16,5 ppm mỗi năm. Vậy nó đã giảm 16,5 ppm chưa? Chưa, nó giảm 5,55 ppm, vì nó chỉ giảm trong một phần ba năm. "Mỗi năm" là một đơn vị, giống như trong kilômét mỗi giờ. Một chiếc xe có thể chạy 60 km/h trong năm phút. Khi đó nó đi được 5 km chứ không phải 60.

## Độ dốc đếm cái gì {#sec:slo-what-it-counts}

Trên giấy, tốc độ là một con số. Trong cốc, tốc độ là các phân tử. Một viên sủi vitamin nằm trong cốc nước đặt trên cân nhà bếp, như trong @fig:slo-tablet-three-views. Viên thuốc chứa một muối có ion hydrogencarbonate, $\ce{HCO3^-}$, và một acid rắn cho ion hydrogen, $\ce{H^+}$. Trong nước, hai thứ gặp nhau và tạo thành carbon dioxide. Khí bay đi, nên số trên cân giảm.

::: reaction rxn:slo-tablet (Vì sao viên thuốc sủi bọt)
$$
\ce{HCO3^-(aq) + H^+(aq) -> CO2(g) + H2O(l)}
$$
:::

::: figure fig:slo-tablet-three-views {fig=f1-04-tablet-three-views width=1}
Một tốc độ theo ba cách nhìn: con số trên cân, các phân tử bay đi, và một phép tính. Con số 0,1 g trong 10 s là giá trị giả định, không phải số đo. Hình vẽ, không theo tỉ lệ.
:::

::: example ex:slo-tablet (Từ gam sang phân tử)
Giả sử số trên cân giảm $m = \qty{0.1}{g}$ trong $\qty{10}{s}$. Mỗi giây có bao nhiêu phân tử $\ce{CO2}$ rời khỏi cốc?

Tốc độ trung bình là $\qty{0.1}{g} / \qty{10}{s} = \qty{0.01}{g/s}$, với cái cốc thì thêm dấu trừ, vì cốc mất đi chừng ấy. Một mol $\ce{CO2}$ có khối lượng 44,01 g, nên
$$ \frac{\qty{0.01}{g/s}}{\qty{44.01}{g/mol}} = \qty{2.27e-4}{mol/s}. $$
Một mol là $\const[4]{N_A}$ nhân với một phân tử:
$$ \qty{2.27e-4}{mol/s} \times \const[4]{N_A} = \qty{1.37e20}{1/s}. $$
Mỗi giây có hơn một trăm tỉ tỉ phân tử bay đi. Trên cân, bạn chỉ thấy chữ số cuối nhích một bước trong mười giây.
:::

Trên suốt đoạn đường ấy, độ dốc không đổi. Ta chỉ đổi đơn vị dùng để đếm: gam, mol, phân tử. Mục cuối của chương đặt một viên thuốc thật lên một cái cân thật.

## Không chỉ có thời gian {#sec:slo-units}

Trong mọi ví dụ đến giờ, thời gian nằm ở mẫu số. Không nhất thiết phải thế. Hãy cân 10 mL, 20 mL và 30 mL của một chất lỏng, rồi vẽ khối lượng theo thể tích. Độ dốc cho biết mỗi mililít có bao nhiêu gam. Bạn đã biết nó dưới tên khối lượng riêng, và @fig:slo-units-of-slopes có thêm năm độ dốc cùng loại.

::: figure fig:slo-units-of-slopes {fig=f1-04-units-of-slopes width=1}
Sáu đồ thị của hoá học. Đơn vị của độ dốc là đơn vị của trục đứng chia cho đơn vị của trục ngang, và nó thường cho bạn biết độ dốc ấy là gì.
:::

Hãy đọc bảng theo từng hàng, và che cột cuối lại. Đơn vị của độ dốc luôn là đơn vị ở trên chia cho đơn vị ở dưới. Khi gặp một đồ thị lạ, trước hết hãy tìm đơn vị của độ dốc. Jun trên kelvin à? Vậy độ dốc cho biết cần bao nhiêu nhiệt để vật ấm lên một kelvin.

## Đồ thị không phải là bức tranh {#sec:slo-not-a-picture}

Một đường cong đi lên rồi đi xuống trông như quả đồi, và mắt ta đọc nó đúng như thế. Nhưng đồ thị theo thời gian không phải là tranh phong cảnh. @fig:slo-hill-or-road có một người đi xe đạp trên con đường vượt đồi. Lúc lên dốc thì đi chậm, lúc xuống dốc thì đi nhanh. Bây giờ hãy nhìn đồ thị của quãng đường. Nó không bao giờ đi xuống, vì người ấy không quay đầu lại. Nó thoải nhất đúng vào chỗ con đường leo lên.

::: figure fig:slo-hill-or-road {fig=f1-04-hill-or-road width=1}
(a) Con đường. (b) Chuyến đi: sau mỗi khoảng thời gian, người ấy đã đi được bao xa. Lúc lên đồi, đồ thị thoải, lúc xuống đồi, đồ thị dốc. Các tốc độ là số đặt ra.
:::

Đồ thị hoá học cũng giăng cái bẫy ấy. Một đường nồng độ đi lên rồi nằm ngang không vẽ một chất đang leo dốc rồi ngồi nghỉ. Ở đoạn nằm ngang, chất ấy có nhiều, và lượng của nó không đổi. Đường cong cao bao nhiêu và dốc bao nhiêu là hai chuyện khác nhau. Hãy hỏi riêng từng chuyện.

::: check chk:a-rate-over-an-interval
1. Dùng bảng của năm 1850. Tốc độ trung bình từ phút 240 đến phút 630 là bao nhiêu? Ở đó phản ứng nhanh hơn hay chậm hơn so với khoảng từ phút 60 đến phút 240?
2. Một người bạn nói: "Độ dốc của đường cong ấy là 0,178." Hãy kể ba điều còn thiếu.
3. Tháng 9 năm 2025, các bình có 424,11 ppm, và tháng 4 năm 2026 có 430,42 ppm. Có người nói $\ce{CO2}$ tăng 6,3 ppm trong một năm. Bạn trả lời thế nào?
4. Bạn vẽ thể tích của một chất khí tính bằng lít theo nhiệt độ của nó tính bằng kelvin. Đơn vị của độ dốc là gì?
:::

Cho đến giờ, mỗi độ dốc cần hai số đo cách nhau một khoảng thời gian. Nhưng một chiếc xe có tốc độ ở mọi khoảnh khắc, kể cả khi chẳng ai nhìn đồng hồ lần thứ hai. Đường phản ứng nhanh bao nhiêu *tại* phút 60, chứ không phải từ phút 15 đến phút 60?
