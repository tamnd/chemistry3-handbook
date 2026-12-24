---
title: Suy giảm
source: content/P4-chemical-kinetics/09-a-molecule-alone/03-falling-off.md
source_hash: 934fbcd2
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hút khí ra, từ từ. Trong một thời gian dài, không có gì xảy ra với hằng số. Rồi nó bắt đầu cong xuống. Cuối cùng nó giảm cùng nhịp với áp suất. Một đường cong như thế có tên riêng.

::: definition def:alo-fall-off (Vùng suy giảm) {lean="none: một định nghĩa"}
**Vùng suy giảm của hằng số tốc độ** của một phản ứng đơn phân tử là nơi hằng số của nó giảm khi khí loãng dần. Vùng này nằm giữa hai giới hạn, giới hạn nằm ngang, $k_\infty$, và giới hạn tỉ lệ với lượng khí, $k_0[\mathrm{M}]$. *Điểm giữa* là áp suất mà ở đó hai giới hạn bằng nhau.
:::

::: figure fig:alo-fall-off-curve {fig=p4-09-fall-off-curve width=0.97}
Sự mở ra của $\ce{N2O5}$ trong nitơ ở 25 °C. Đường đậm: đường cong được khuyên dùng, tính từ các tham số của [@atkinson2004]. Đường mảnh: định luật Lindemann với cùng hai giới hạn.
:::

::: figure fig:alo-three-views {fig=p4-09-three-views-alone width=1}
Ba cách nhìn cùng một việc: một chất khí loãng có một phân tử đang đợi món quà của nó, một phân tử nóng đang rung, và hằng số theo áp suất.
:::

Không có điểm nào là chỗ nó "bắt đầu". Điểm giữa là một cái dấu có ích, vì bạn tính được nó từ hai giới hạn. Ở áp suất này $k_0[\mathrm{M}] = k_\infty$, nên $[\mathrm{M}] = k_\infty/k_0$. Định luật Lindemann nói rằng khi ấy hằng số bằng một nửa giới hạn của nó.

::: example ex:alo-n2o5 (Một đường cong với năm điểm)
*Tìm điểm giữa cho $\ce{N2O5}$ trong nitơ ở 25 °C, và hằng số ở năm áp suất.* Hãy dùng hai giới hạn của @ex:alo-gift.

*Điểm giữa.* $[\mathrm{M}] = 0{,}0703/75{,}9 = \qty{9.3e-4}{mol/L}$. Đổi ra áp suất, đó là $9{,}3 \times 10^{-4} \times 1000 \times 8{,}314 \times 298 = \qty{2.3e3}{Pa}$.

*Các hằng số.* Hãy viết $x = k_0[\mathrm{M}]/k_\infty$. Khi ấy định luật là $k/k_\infty = x/(1 + x)$. Ở $10^4$ Pa ta có $x = 10\,000/2300 = 4{,}35$, nên $k/k_\infty = 0{,}813$. Các giá trị khác cũng tính như thế. Hai cột cuối lấy từ đường cong đầy đủ được khuyên dùng.

| áp suất, Pa | $k/k_\infty$, định luật Lindemann | $k/k_\infty$, khuyên dùng | thời gian đợi trung bình |
| --- | --- | --- | --- |
| 101 325 | 0,978 | 0,646 | 22 s |
| $10^4$ | 0,813 | 0,347 | 41 s |
| $10^3$ | 0,303 | 0,114 | 2 min |
| 100 | 0,042 | 0,025 | 9 min |
| 10 | 0,004 | 0,003 | 70 min |

*Hai cột không khớp nhau.* Chúng có cùng hai đầu, còn ở giữa thì chất khí thật thấp hơn, gần ba lần.
:::

Ở áp suất của không khí quanh bạn, phân tử này *đã ở trong vùng suy giảm rồi*. Nó mở ra với hai phần ba giới hạn của nó. Hằng số được khuyên dùng xuống đến một nửa ở $\qty{3.0e4}{Pa}$. Định luật Lindemann nói là $\qty{2.3e3}{Pa}$, thấp hơn mười ba lần (@fig:alo-half-height). Định luật ấy có ý đúng và có cả hai giới hạn. Còn thiếu cái gì?

::: figure fig:alo-half-height {fig=p4-09-half-height width=0.97}
Một nửa ở đâu? Vẫn hai đường cong ấy, bây giờ với một trục đều từ 0 đến 1. Hình tính ra.
:::

## Thấp hơn và rộng hơn {#sec:alo-lower-and-wider}

Định luật giả sử rằng mọi phân tử nóng đều giống nhau: cùng một món quà, và cùng một thời gian phải đợi. Nhưng có phân tử nóng chỉ có hơn mức cần một chút, còn phân tử khác thì có hơn nhiều. Phân tử nào vỡ ra sớm hơn? Phân tử có hơn nhiều, như bạn sẽ thấy ở mục sau.

Vậy hãy lấy hai loại phân tử nóng. Loại thứ nhất hay gặp và chậm. Loại thứ hai hiếm và nhanh. Mỗi loại tuân theo định luật Lindemann với hai giới hạn riêng của nó. Ta hãy cho chúng những con số ở một áp suất:

| loại | $k_0[\mathrm{M}]$ | $k_\infty$ | $k$ theo định luật |
| --- | --- | --- | --- |
| hay gặp và chậm | 9 | 1 | 0,9 |
| hiếm và nhanh | 1 | 9 | 0,9 |
| cả hai gộp lại | 10 | 10 | 1,8 |

Bây giờ một nhà hoá học đo chất khí ấy và không biết rằng có hai loại. Các giới hạn là 10 và 10, nên định luật hứa $10 \times 10/20 = 5$. Chất khí cho 1,8. Mỗi loại bị giữ lại theo cách riêng của nó. Loại chậm có đủ quà nhưng quá ít thời gian. Loại nhanh có đủ thời gian nhưng quá ít quà. Loại này không giúp được loại kia. Vậy một hỗn hợp *không bao giờ ở trên* định luật đơn giản, và nó ở dưới khi các loại khác nhau. (Nếu bạn thích bất đẳng thức: điều này đúng với bất kì số loại nào, và @exr:alo-never-above hỏi bạn cách chứng minh.)

Phân tử thật có mọi mức năng lượng từ ngưỡng trở lên, nên có bao nhiêu loại cũng được. Đường cong thật thấp hơn định luật ở khoảng giữa, và nó cần nhiều vạch hơn trên trục áp suất để đi từ giới hạn này đến giới hạn kia. "Thấp hơn và rộng hơn" nghĩa là như thế.

Các bảng mô tả điều này bằng thêm một con số. $F_\mathrm{c}$ là thừa số ở điểm giữa, cho biết hằng số thấp hơn định luật bao nhiêu. Nhóm của Atkinson [@atkinson2004, trang 1469] dùng
$$ \frac{k}{k_\infty} = \frac{x}{1 + x}\,F, \qquad \log F = \frac{\log F_\mathrm{c}}{1 + (\log x/N)^2}, \qquad N = \qty{0.75}{} - \qty{1.27}{}\log F_\mathrm{c}, $$ {#eq:alo-broad}
với logarit cơ số mười. Với $\ce{N2O5}$, nhóm ấy lấy $F_\mathrm{c} = 0{,}35$. Công thức này là một cách mô tả, hợp với cả lí thuyết lẫn phép đo. Nó không phải là một định luật, và hai đầu không phụ thuộc vào nó: xa điểm giữa thì $F$ tiến đến một.

## Một bậc giữa một và hai {#sec:alo-order-between}

Bậc ở khoảng giữa là bao nhiêu? Hãy lấy độ dốc của đường cong trên các trục luỹ thừa của mười, ở chỗ bạn đang đứng. Nếu hằng số đi theo $[\mathrm{M}]^{n}$, thì bậc của cả giai đoạn là $1 + n$. Với định luật Lindemann, độ dốc là $1/(1 + x)$: bằng một nửa ở điểm giữa, nên ở đó bậc là 1,5.

::: figure fig:alo-order-between {fig=p4-09-order-between width=0.97}
Bậc của sự mở ra, tính cả mọi hạt va chạm, theo áp suất. Nó đi từ hai đến một và cần nhiều luỹ thừa của mười để đi hết đoạn ấy. Hình tính ra.
:::

Với đường cong thật, bậc là 1,16 ở 1 bar; 1,40 ở $10^4$ Pa; 1,54 ở $10^3$ Pa và 1,79 ở 100 Pa. Nếu bạn đo giữa hai áp suất gần nhau, bạn được "bậc 1,4", và khi làm lại bạn vẫn được như thế. Đó là một phép đo tốt. Nó không phải là số hạt tham gia, và nó đổi nếu bạn hút tiếp.

## Một đường thẳng mà không thẳng {#sec:alo-one-over-k}

Định luật có một dạng như mời người ta vẽ: $1/k = 1/k_\infty + 1/(k_0[\mathrm{M}])$. Hãy vẽ $1/k$ theo $1/p$, và bạn phải được một đường thẳng. Tung độ gốc của nó là $1/k_\infty$. Đó là cách cũ để tìm một giới hạn mà không cái bơm nào và không áp suất nào đạt tới được. *Cách ấy tốt đến đâu?*

::: figure fig:alo-line-of-one-over-k {fig=p4-09-line-of-one-over-k width=1}
Bên trái, đồ thị trên một khoảng nhỏ. Nó trông như một đường thẳng. Bên phải, vẫn đường cong ấy trên một khoảng rộng gấp mười lần. Nó cong, và nó gặp trục ở dưới chỗ mà đường thẳng hứa. Hình tính ra.
:::

Hãy lấy hai điểm của đường cong được khuyên dùng, ở $10^5$ và ở $3 \times 10^4$ Pa. Đường thẳng qua chúng cho $k_\infty = 0{,}052$ mỗi giây. Đó là ba phần tư giới hạn thật. Từ $10^3$ và 300 Pa bạn được 0,015, một phần năm. Từ 100 và 30 Pa bạn được một phần mười. Lần nào một đoạn ngắn của đồ thị trông cũng thẳng, và lần nào nó cũng hứa một giới hạn khác. Chỗ cong là dấu hiệu của các loại khác nhau, và bạn chỉ thấy nó trên một khoảng rộng.

Đây là một bài học dùng được ở nhiều nơi. *Một đường thẳng trong một cửa sổ nhỏ không phải là lí do để đi theo nó ra ngoài cửa sổ.*

## Từ mặt đất lên bốn mươi kilômét {#sec:alo-heights}

Không khí cho ta xem vùng suy giảm mà không lấy tiền. Hãy đi lên, và cứ mỗi 5 hoặc 6 km thì áp suất giảm một nửa. Nhưng trời cũng lạnh dần. Cái nào thắng?

::: figure fig:alo-height-in-the-air {fig=p4-09-height-in-the-air width=1}
Sự mở ra của $\ce{N2O5}$ ở mặt đất, ở 12 km và ở 30 km. Mỗi đường cong ứng với nhiệt độ ở độ cao của nó, và chấm cho thấy áp suất ở đó. Tính cho khí quyển chuẩn.
:::

Ở mặt đất, phân tử đợi 78 giây. Ở 12 km, nơi nhiệt độ là −57 °C, nó đợi mười tháng. Ở 30 km là ba tháng, và ở 40 km là hai ngày, vì ở đó không khí lại ấm. Vậy nhiệt độ thắng, và thắng xa. Còn áp suất? Ở mặt đất, hằng số bằng 0,66 giới hạn của nó. Ở 12 km nó vẫn bằng 0,64, tuy không khí ở đó loãng gấp năm lần. Cái lạnh làm giới hạn giảm nhanh hơn các món quà, và điều này cũng đẩy điểm giữa xuống. Trên 12 km trời không lạnh thêm nữa, và bây giờ sự suy giảm mới lộ ra: 0,48 ở 20 km; 0,24 ở 30 km; 0,09 ở 40 km.

::: figure fig:alo-pressure-slider {fig=p4-09-pressure-slider width=0.97 interactive=pressure-slider}
Trên trang web, bạn đi từ mặt đất lên 40 km. Trang cho thấy áp suất, nhiệt độ, thời gian đợi trung bình của một phân tử và phần của giới hạn. Tính cho khí quyển chuẩn.
:::

Nếu có ai lấy hằng số của giới hạn cho một mô hình không khí ở 30 km, câu trả lời sẽ sai bốn lần. Những người tính tầng ozone cần cả đường cong. Vì thế các tham số trong chương này đến từ một nhóm phục vụ cho khoa học về không khí.

## Vì sao nó đến muộn thế {#sec:alo-why-so-late}

Bây giờ là lời hứa của năm 1922. Bậc phải đổi nếu bạn hút đủ lâu. Các nhà hoá học thời ấy có $\ce{N2O5}$, và họ hút. Ramsperger và Tolman không thấy thay đổi gì cho đến 27 Pa. Ở áp suất này, @fig:alo-fall-off-curve cho sự mở ra chưa bằng một phần trăm giới hạn của nó. Trong bình của họ, hạt va chạm là chính $\ce{N2O5}$, một hạt tốt hơn, và có lẽ hằng số ở khoảng 3 phần trăm.

Năm 1930 họ xuống thấp hơn, trong một cái bình 45 lít ở 40 °C, xuống đến một phần trăm nghìn áp suất của không khí [@ramsperger1930]. Cuối cùng cũng có cái gì đó giảm. Đây là các giá trị trung bình của họ. Cột cuối do chúng tôi tính bằng @eq:alo-broad, và nó thuộc về các đoạn tiếp theo.

| áp suất, Pa | hằng số đo được, phần của hằng số ở áp suất cao | thời gian đợi trung bình cho một lần mở, tính ra |
| --- | --- | --- |
| 6,3 | 0,95 | 5 min |
| 5,7 | 0,97 | 5 min |
| 1,9 | 0,87 | 14 min |
| 1,3 | 0,88 | 20 min |
| 1,1 | 0,68 | 22 min |
| 0,97 | 0,61 | 26 min |
| 0,75 | 0,71 | 33 min |

Hai tác giả không hài lòng. Họ viết rằng các phân tử cỡ thường phải để hằng số giảm ở những áp suất *cao hơn* nhiều. Theo định luật Lindemann, điểm giữa ở 40 °C ở gần 2900 Pa. Chất khí đợi đến tận 1 Pa. Một lí thuyết sai một nghìn lần thì đang gặp khó.

Bạn biết một điều mà họ không biết. Sự phân huỷ $\ce{N2O5}$ *không phải là một giai đoạn*. Giai đoạn đầu tiên mở phân tử ra, và gần như lần mở nào cũng khép lại. Chỉ khoảng một trong một nghìn lần dẫn đến kết cục (@ex:nev-n2o5). Bây giờ hãy dùng định luật của Chương 6. Sự mở ra có hằng số $k_1$, sự khép lại có $k_{-1}$, và lối thứ ba hiếm gặp có $k_2$:
$$ k_\text{toàn phần} = \frac{2k_1k_2}{k_{-1} + 2k_2}. $$
Hãy lật ngược nó. Đây chính là dòng đại số ấy:
$$ \frac{1}{k_\text{toàn phần}} = \frac{k_{-1}}{2k_1k_2} + \frac{1}{k_1}. $$ {#eq:alo-waits-again}

Lại là hai thời gian đợi cộng lại. Thời gian thứ hai là thời gian đợi *một lần mở*. Thời gian thứ nhất chứa tỉ số $k_{-1}/k_1$. Khi khí loãng đi, sự mở ra suy giảm. Nhưng sự khép lại cũng cần một hạt va chạm, như @sec:alo-way-back sẽ cho thấy, và nó giảm theo cùng một thừa số. Vậy tỉ số vẫn thế, và thời gian đợi thứ nhất hoàn toàn không cảm thấy áp suất.

Hãy đặt số vào cho 40 °C. Thời gian đợi thứ nhất là 63 phút. Ở 1 bar, một lần mở đến sau 4 *giây*. Hãy làm cho các lần mở hiếm đi ba mươi lần, và cả quá trình chỉ chậm đi 3 phần trăm. Sẽ không ai thấy. Các lần mở phải hiếm đến mức *một* lần mở mất khoảng bằng thời gian của cả quá trình. Cột cuối của bảng nói khi nào thì như thế: ở quanh 1 Pa và thấp hơn.

::: example ex:alo-late (Cái bình của năm 1930, ở 1,3 Pa)
*Bạn chờ đợi phần nào của hằng số ở áp suất cao?* Một lần mở mất 20 phút. Vậy cả thời gian đợi là $63 + 20 = 83$ phút, và phần ấy là $63/83 = 0{,}76$. Các tác giả được 0,88, với sai số khoảng 0,1.

*Còn ở 0,75 Pa?* $63/(63 + 33) = 0{,}66$. Họ được 0,71.

*Ta đã đưa vào cái gì?* Hằng số với nitơ làm hạt va chạm thì đã biết, nhưng trong bình không có nitơ. Chúng tôi lấy $\ce{N2O5}$ và các sản phẩm của nó tốt gấp 5,5 lần nitơ, vì mọi giá trị từ 5 đến 7 đều hợp. Với 4, các phần tính ra là 0,70 và 0,59, vẫn không xa. Với 1, chúng là 0,39 và 0,27, và thế thì không hợp.
:::

Vậy lí thuyết của năm 1922 đã đúng về sự mở ra. Các nhà hoá học nhìn cả quá trình mà lại hỏi về một phần. Cách chữa là làm cho mỗi lần mở đều *được tính*. Hãy thêm $\ce{NO}$, chất này lấy ngay mỗi $\ce{NO3}$ trước khi nó kịp khép lại. Khi ấy tốc độ của cả quá trình là tốc độ của sự mở ra. Harold Johnston và Robert Mills làm việc này vào khoảng năm 1950, và họ theo dõi sự mở ra trên một khoảng áp suất rộng $10^5$ lần. Về sau Johnston viết rằng đó là lần đầu tiên người ta thấy cả hai giới hạn của một phản ứng như thế ở cùng một nhiệt độ [@johnston2001].

::: check chk:falling-off
1. Một chất khí có $k_\infty = \qty{0.5}{1/s}$ và $k_0 = \qty{250}{L/(mol s)}$. Điểm giữa ở đâu, tính theo lượng chất trên thể tích và theo áp suất ở 25 °C?
2. Một bảng cho $k = 0{,}011$ mỗi giây ở 200 Pa và 0,018 ở 400 Pa. Bậc ở giữa hai điểm ấy là bao nhiêu?
3. @fig:alo-check-read-the-curve cho thấy hai chất khí có cùng giới hạn $k_\infty$ và ngưỡng gần bằng nhau. Chất nào có phân tử lớn hơn? Hãy đoán bây giờ, rồi nhìn lại sau mục tiếp theo.
4. Tại sao cả quá trình phân huỷ $\ce{N2O5}$ vẫn giữ bậc của nó ở 100 Pa, tuy sự mở ra ở đó có bậc gần bằng hai?
:::

::: figure fig:alo-check-read-the-curve {fig=p4-09-check-read-the-curve width=0.97}
Dành cho câu hỏi 3 của phần tự kiểm tra. Hai chất khí tự đặt ra, có cùng giới hạn trong khí đặc.
:::

Có một điều trong mục này mới chỉ được nói ra mà chưa được chứng tỏ: phân tử có nhiều năng lượng hơn thì vỡ ra sớm hơn. Đã đến lúc nhìn vào bên trong.
