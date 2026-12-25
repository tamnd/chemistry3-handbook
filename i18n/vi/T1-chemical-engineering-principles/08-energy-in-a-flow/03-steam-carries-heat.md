---
title: Hơi nước chở nhiệt
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/03-steam-carries-heat.md
source_hash: b3034eb2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ấm điện sôi, rồi cứ sôi mãi, vì có người bỏ quên nó. Nhiệt kế trong nước sẽ chỉ 100 °C, một phút sau vẫn 100 °C, và mười phút sau vẫn 100 °C. Suốt thời gian ấy, cái ấm lấy 2,2 kW từ ổ điện. Số năng lượng ấy đi đâu?

## Hai khoảng thời gian trên một chiếc đồng hồ {#sec:enf-two-times}

::: example ex:enf-kettle (Đun nóng, rồi đun cạn)
*Câu hỏi* chính là câu ở phần *Dự đoán*. 1 kg nước ở 15 °C. Ấm cho 2,2 kW, và ta coi như tất cả đều vào nước. Bao lâu thì nước sôi, và bao lâu thì toàn bộ nước thành hơi?

*Đường bao và cơ sở tính toán.* Đường bao đi quanh phần nước. Cơ sở là 1 kg ấy.

*Đun nóng.* Theo bảng ở dưới, enthalpy đi từ 63,0 lên 419,1 kJ/kg:
$$ \qty{419.1}{kJ} - \qty{63.0}{kJ} = \qty{356.1}{kJ} , \qquad \frac{\qty{356.1}{kJ}}{\qty{2.2}{kW}} = \qty{162}{s} . $$

*Đun cạn.* Bảng ghi 2256,5 kJ cho một kilôgam:
$$ \frac{\qty{2256.5}{kJ}}{\qty{2.2}{kW}} = \qty{1026}{s} . $$

*Trả lời.* Chưa đến 3 phút cho phần đầu, và 17 phút cho phần sau. Phần sau dài gấp 6,3 lần.
:::

Bạn đã đoán lớn hơn hay nhỏ hơn? Phần lớn năng lượng đi vào đúng quãng mà nhiệt kế đứng im. Năng lượng làm gì ở đó? Các phân tử trong chất lỏng giữ lấy nhau. Muốn thành hơi, mỗi phân tử phải bị kéo rời khỏi các phân tử bên cạnh. Việc ấy tốn năng lượng, nhưng không làm phân tử nhanh hơn. Vì thế nhiệt kế chẳng có gì để báo.

::: definition def:enf-latent-heat (Nhiệt ẩn) {lean="none: gọi tên một nhiệt lượng đo được"}
Nhiệt chuyển pha này thành pha khác ở cùng nhiệt độ và cùng áp suất được gọi là **nhiệt ẩn**. Với sự sôi, nó bằng enthalpy của 1 kg hơi nước trừ enthalpy của 1 kg nước lỏng.
:::

"Ẩn" nghĩa là giấu đi. Nhiệt ấy giấu được nhiệt kế, chứ không giấu được cuốn sổ.

::: figure fig:enf-heating-curve-in-kilojoules {fig=t1-08-heating-curve-in-kilojoules width=1}
Một kilôgam trên đường đi từ nước đá 0 °C đến hơi nước 100 °C, ở áp suất của không khí. Trục ghi kilôjun chứ không ghi phút. Các bậc nằm ngang là nhiệt ẩn, và bậc cuối cùng chiếm ba phần tư cả quãng đường.
:::

Trong @fig:enf-heating-curve-in-kilojoules, làm chảy nước đá tốn 333,5 kJ [@osborne1939], đun nóng tốn 419 kJ, và làm sôi tốn 2257 kJ. Hãy đọc hình cả theo chiều từ phải sang trái. Một kilôgam hơi nước ngưng lại thành nước thì trả lại 2257 kJ, không thiếu một kilôjun nào. Người ta dùng hơi nước chính là vì thế.

## Một cái bảng có người làm sẵn cho bạn {#sec:enf-steam-table}

Bạn không phải đo nước lại từ đầu. Người ta đã làm việc này hơn một thế kỉ, và từ đó các kết quả nằm trong những công thức dài mà ai cũng dùng. Đây là một phần nhỏ của những gì các công thức ấy cho, tính bằng chương trình của chúng tôi viết theo các công thức năm 1997 [@iapws2012]. Các số này được *tính ra*, không có ai đo chúng cho cuốn sách này.

| $T$, °C | Áp suất của hơi nước, kPa | $h$ của nước lỏng | Nhiệt ẩn | $h$ của hơi nước |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 1,7 | 63,0 | 2465,4 | 2528,4 |
| 20 | 2,3 | 83,9 | 2453,5 | 2537,5 |
| 40 | 7,4 | 167,5 | 2406,0 | 2573,5 |
| 60 | 19,9 | 251,2 | 2357,7 | 2608,8 |
| 80 | 47,4 | 334,9 | 2308,1 | 2643,0 |
| 100 | 101,4 | 419,1 | 2256,5 | 2675,6 |
| 120 | 198,7 | 503,8 | 2202,1 | 2705,9 |
| 150 | 476,1 | 632,3 | 2113,7 | 2745,9 |
| 180 | 1003 | 763,2 | 2014,0 | 2777,2 |

Ba cột bên phải tính bằng kJ/kg. Cột thứ hai là cột bạn đã biết từ Chương 6: ở áp suất này, nước sôi ở nhiệt độ này. Đi dần xuống dưới bảng, bạn thấy gì?

::: figure fig:enf-table-of-steam-as-a-picture {fig=t1-08-table-of-steam-as-a-picture width=1}
Cái bảng vẽ thành hình. Đường của nước lỏng đi lên đều đều. Đường của hơi nước hầu như không lên. Khoảng cách giữa hai đường là nhiệt ẩn, và nó hẹp dần.
:::

Trong @fig:enf-table-of-steam-as-a-picture có ba điều đập ngay vào mắt. Nước lỏng tăng chừng 4,2 kJ/kg cho mỗi độ. Hơi nước chỉ tăng chút ít: một kilôgam hơi ở 180 °C có hơn một kilôgam hơi ở 100 °C chẳng bao nhiêu. Vì thế khoảng cách phải hẹp lại. Nước càng nóng thì càng dễ hoá hơi, vì các phân tử của nó giữ nhau lỏng hơn.

Hơi nước trong bảng này gọi là hơi *khô*: tất cả đều là hơi, không lẫn giọt nào. Nó còn gọi là hơi *bão hoà*, vì nó đứng ngay ở ranh giới. Chỉ cần lấy đi một lượng nhiệt nhỏ nhất là có một giọt nước hiện ra.

## Vì sao nhà máy cho hơi nước chạy vòng quanh {#sec:enf-why-steam}

Trong nhà máy đường, nhà máy giấy hay bệnh viện, hơi nước chạy trong rất nhiều ống. Vì sao lại là hơi nước? Sao không dùng nước nóng, hay không khí nóng?

::: figure fig:enf-steam-meets-cold-pipe {fig=t1-08-steam-meets-cold-pipe width=1}
Hơi nước gặp một cái vách lạnh. Các phân tử bay đến từ mọi phía rồi ở lại. Mỗi phân tử trả lại đúng phần nó đã cần để thoát ra. Một màng nước chảy xuống.
:::

::: figure fig:enf-why-steam {fig=t1-08-why-steam width=1}
Một kilôgam cho đi bao nhiêu. Hơi nước 100 °C ngưng thành nước 100 °C, nước nguội từ 100 xuống 60 °C, và không khí nguội từ 100 xuống 60 °C.
:::

@fig:enf-why-steam cho thấy lí do thứ nhất. Một kilôgam hơi nước cho 2257 kJ khi ngưng thành nước. Một kilôgam nước nóng nguội đi 40 K cho 168 kJ, còn một kilôgam không khí cho 40 kJ. Với cùng một lượng nhiệt, bạn cần nước nhiều gấp 13 lần, và không khí nhiều gấp 56 lần.

Lí do thứ hai giấu trong chữ *ẩn*. Hơi nước cho nhiệt đi mà không nguội xuống. Mét ống đầu tiên cũng nóng như mét cuối cùng. Còn lí do thứ ba là cột thứ hai của bảng: ai chỉnh áp suất thì cũng chỉnh luôn nhiệt độ. Chỉ cần một cái van và một đồng hồ đo là có 120 °C ở khắp nơi.

Vòi sen của @ex:enf-shower cần bao nhiêu hơi nước, nếu dùng hơi nước 100 °C để đun? Mỗi giây nó cần 14,5 kJ. Vậy
$$ \frac{\qty{14.5}{kJ/s}}{\qty{2257}{kJ/kg}} = \qty{0.0064}{kg/s} , $$
tức là 23 kg trong một giờ. Toàn bộ nghệ thuật tính một dòng hơi nước chỉ có thế: nhiệt chia cho nhiệt ẩn.

::: example ex:enf-steam-into-water (Thổi hơi nước thẳng vào nước)
*Câu hỏi.* Trong một số nhà máy, hơi nước được thổi thẳng vào bể nước. Cần bao nhiêu hơi nước 100 °C để làm 1 kg nước ấm từ 20 lên 60 °C?

*Sổ thứ nhất.* Đi vào có $m$ kilôgam hơi và 1 kg nước. Đi ra có $1 + m$ kilôgam nước ở 60 °C. Vậy hơi nước *không* biến mất, nó trở thành một phần của nước.

*Sổ thứ hai.* Theo bảng:
$$ \qty{2675.6}{} \, m + \qty{83.9}{} \times 1 = \qty{251.2}{} \, (1 + m) . $$
Từ đó
$$ m = \frac{\qty{251.2}{} - \qty{83.9}{}}{\qty{2675.6}{} - \qty{251.2}{}} = \frac{\qty{167.3}{}}{\qty{2424.4}{}} = \qty{0.0690}{kg} . $$

*Kiểm tra.* Hơi nước cho nhiệt ẩn của nó, $0{,}0690 \times 2256{,}5 = 155{,}7$ kJ, rồi khi đã thành nước nóng, nó nguội từ 100 xuống 60 °C, $0{,}0690 \times 167{,}9 = 11{,}6$ kJ. Cộng lại là 167,3 kJ. Phần nước cần $251{,}2 - 83{,}9 = 167{,}3$ kJ. Khớp.

*Trả lời.* 69 g cho một lít.
:::

::: figure fig:enf-check-steam-or-water {fig=t1-08-check-steam-or-water width=1}
Câu hỏi tự kiểm tra. Một gam hơi nước và một gam nước, cả hai ở 100 °C, nguội đi trên một vật ở 37 °C. Bên nào trao nhiều nhiệt hơn, và nhiều gấp mấy lần?
:::

Câu hỏi của @fig:enf-check-steam-or-water là chuyện nghiêm túc. Nó cho biết vì sao bỏng do hơi nước thường rất sâu. Không ai làm thử điều này. Nếu có người bị bỏng, hãy đưa ngay chỗ bỏng vào dưới vòi nước mát đang chảy, trong 20 phút, không dùng nước đá và không bôi kem [@nhsburns2026]. Vết bỏng rộng, sâu, hoặc ở mặt thì phải gọi số cấp cứu.

::: check chk:enf-steam
1. Hãy trả lời câu hỏi của @fig:enf-check-steam-or-water bằng cái bảng. Ở 37 °C, nước lỏng có 155 kJ/kg.
2. Một bạn nói: "Trong lúc nước sôi, nó không nhận năng lượng nào, vì nó có nóng thêm đâu." Bạn trả lời thế nào, và chỉ ra con số nào?
3. Hơi nước 120 °C làm nóng một cái hộp. Nước ở 120 °C chảy ra khỏi ống. Một kilôgam hơi nước cho bao nhiêu nhiệt? Nếu nước chảy ra ở 60 °C thì nó cho thêm được bao nhiêu nữa?
4. Ở hàng nào của bảng, nước sôi khi áp suất chỉ bằng một nửa áp suất của không khí? Hãy đọc từ các con số, ở giữa hai hàng.
:::
