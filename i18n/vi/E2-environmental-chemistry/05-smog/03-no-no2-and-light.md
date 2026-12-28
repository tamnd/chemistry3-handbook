---
title: NO, NO₂ và ánh sáng
source: content/E2-environmental-chemistry/05-smog/03-no-no2-and-light.md
source_hash: c9d9f6c2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chất khí nâu vỡ ra {#sec:smg-breaks}

Ozone ở gần mặt đất: sao lại có được? Ở Chương 4, trước hết phải tách oxygen, và việc ấy cần ánh sáng 240 nm. Ánh sáng như thế không bao giờ xuống đến chỗ ta.

Nhưng nguyên tử oxygen có thể đến từ nơi khác. Nitrogen dioxide có hai nguyên tử oxygen, và nó giữ nguyên tử thứ hai rất lỏng. Lấy nguyên tử ấy ra tốn 306 kJ/mol, và một photon 391 nm mang chừng ấy năng lượng (@law:lin-photon). Đó là rìa tím của ánh sáng nhìn thấy. Con phố nắng nào cũng có đầy ánh sáng ấy. Việc $\ce{NO2}$ thu nhận ánh sáng tím và lam cũng cho biết vì sao nó có màu nâu.

Chuyện tiếp theo diễn ra nhanh. Nguyên tử rời gặp oxygen và ghép vào. Bạn đã biết bước này từ tầng bình lưu, và thế là có ozone (@fig:smg-breaks):

$$ \ce{NO2 ->[\text{ánh sáng}] NO + O} \qquad (J) $$ {#eq:smg-split}
$$ \ce{O + O2 + M -> O3 + M} $$ {#eq:smg-build}

::: figure fig:smg-breaks {fig=e2-05-no2-breaks width=1}
Một photon của ánh sáng tím tách nitrogen dioxide thành NO và một nguyên tử oxygen. Nguyên tử ấy gặp một phân tử oxygen, và chúng ghép thành ozone. M là một phân tử bất kì của không khí, mang năng lượng đi. Hình vẽ bằng mô hình.
:::

Vậy đây là nguồn. Đã đủ câu trả lời chưa? Chưa. Giờ ở đó có hai chất không hợp nhau. NO và ozone phản ứng với nhau, trong bóng tối cũng như ngoài sáng:

$$ \ce{NO + O3 -> NO2 + O2} \qquad (k) $$ {#eq:smg-eat}

Hãy cộng cả ba. $\ce{NO2}$ bị dùng đi và được tạo ra. Nguyên tử O được tạo ra và bị dùng đi, ozone và NO cũng vậy. Mọi thứ đều triệt tiêu. Ba phản ứng chạy vòng tròn suốt ngày, và cuối cùng chẳng có gì thay đổi ngoài ánh sáng, đã biến thành nhiệt (@fig:smg-loop).

::: figure fig:smg-loop {fig=e2-05-closed-loop width=1}
Vòng khép kín. Ánh sáng lấy một nguyên tử oxygen của $\ce{NO2}$ và trao cho $\ce{O2}$. Ozone trao lại cho NO. Tính tổng cộng thì không có gì được tạo ra và không có gì mất đi. Hình vẽ.
:::

## Chiếc vòng giữ được bao nhiêu ozone {#sec:smg-steady}

Một chiếc vòng không cho ra gì vẫn có thể *giữ* một thứ. Người tung hứng không làm ra quả bóng nào, thế mà trên không lúc nào cũng có một quả. Trong khi ba phản ứng chạy vòng, trong không khí có bao nhiêu ozone?

::: derivation der:smg-steady-ozone (Cân bằng của chiếc vòng) {lean="none: một trạng thái dừng và một phép chia, các bước có trong bài"}
1. Mỗi lần một $\ce{NO2}$ bị tách thì có một ozone. Đó là vì nguyên tử O tìm được ngay một $\ce{O2}$. Trong một xentimét khối, mỗi giây có $J[\mathrm{NO_2}]$ phân tử ozone được tạo ra.
2. Mỗi lần NO gặp ozone thì một ozone mất đi. Mỗi giây có $k[\mathrm{NO}][\mathrm{O_3}]$ lần như thế.
3. Ở trạng thái dừng, hai số ấy bằng nhau: $J[\mathrm{NO_2}] = k[\mathrm{NO}][\mathrm{O_3}]$.
4. Chia cho $k[\mathrm{NO}]$.
:::

::: law law:smg-steady-ozone (Ozone của chiếc vòng) {evidence=xp:smg-hours lean="none: dựa trên ba phản ứng và một trạng thái dừng; cách đi đến đó là @der:smg-steady-ozone"}
Dưới ánh sáng ban ngày, nơi chỉ có ba phản ứng của chiếc vòng,
$$ [\mathrm{O_3}] = \frac{J\,[\mathrm{NO_2}]}{k\,[\mathrm{NO}]}. $$ {#eq:smg-steady}
:::

Nhiều ánh sáng hơn thì nhiều ozone hơn. Nhiều $\ce{NO2}$ hơn thì nhiều ozone hơn. Nhiều NO hơn thì *ít* ozone hơn. Và chỉ *tỉ số* của hai chất khí chứa nitơ là đáng kể, chứ không phải lượng của chúng. Không khí sạch và không khí bẩn có cùng tỉ số thì có cùng lượng ozone.

Cân bằng này đến nhanh. Khi Mặt Trời lên cao, một phân tử $\ce{NO2}$ sống được hai phút trước khi một photon tách nó ra. Vậy chỉ trong vài phút chiếc vòng tìm lại cân bằng của mình, kể cả khi có đám mây đi qua.

::: example ex:smg-steady (Ozone từ một tỉ số)
Vào một ngày nắng, mỗi giây ánh sáng tách ra một phần $J = 8\times 10^{-3}$ của $\ce{NO2}$. Người ta đã đo được những giá trị như thế vào buổi trưa [@trebs2009]. Hằng số tốc độ ở 25 °C là $k = 1{,}8\times 10^{-14}$ cm³ mỗi phân tử mỗi giây [@atkinson2004]. Có bao nhiêu ozone khi NO và $\ce{NO2}$ bằng nhau? Còn khi $\ce{NO2}$ nhiều gấp ba NO?

Trước hết hãy đoán: nó gần 1 ppb hay gần 1000 ppb hơn?

Phép tính. Với tỉ số 1 thì
$$ [\mathrm{O_3}] = \frac{8\times 10^{-3}}{\qty{1.8e-14}{}} = \qty{4.4e11}{}\ \text{phân tử trong 1 cm}^3. $$
Ở 25 °C và 1 atm, trong thể tích này có $2{,}46\times 10^{19}$ phân tử không khí. Vậy tỉ lệ là $1{,}8\times 10^{-8}$, tức 18 ppb. Với tỉ số 3 thì gấp ba lần, 54 ppb.

*Điều này có nghĩa là:* một con số từ phòng thí nghiệm và một con số từ máy đo ánh sáng cho ra lượng ozone của một con phố. Và chúng cho đúng cỡ: vài chục ppb, không phải một và cũng không phải một nghìn.
:::

::: experiment xp:smg-hours (Công thức gặp một con phố)
Ra ngoài trời thì công thức có đúng không? Trạm ở Los Angeles đo cả ba chất khí. Vậy ta có thể tính ozone từ NO và $\ce{NO2}$ rồi so với lượng ozone có ở đó. Với $J$, chúng tôi lấy những giá trị tính cho bầu trời thoáng, với độ cao của Mặt Trời vào giữa tháng 7 [@koepke2010]. Các số là trung bình từ tháng 6 đến tháng 8 năm 2024.

| Giờ | $\ce{NO2}$ chia cho NO | $J$, 1/s | Ozone tính ra, ppb | Ozone đo được, ppb |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 1,7 | 0,0051 | 20 | 18 |
| 8 | 1,9 | 0,0066 | 29 | 25 |
| 9 | 2,6 | 0,0075 | 43 | 34 |
| 10 | 3,7 | 0,0081 | 67 | 46 |
| 12 | 5,3 | 0,0083 | 100 | 58 |

Buổi sáng, công thức cho hơi cao. Buổi trưa, nó cho gấp 1,7 lần lượng có thật (@fig:smg-ratio).
:::

::: figure fig:smg-ratio {fig=e2-05-ozone-against-ratio width=1}
Ozone theo tỉ số của $\ce{NO2}$ và NO. Hai đường là chiếc vòng, khi Mặt Trời lên cao và khi Mặt Trời cao 30°. Các chấm là những giờ từ 7 đến 13 ở Los Angeles, trung bình từ tháng 6 đến tháng 8 năm 2024. Buổi sáng các chấm nằm gần đường, buổi trưa thì nằm dưới. Đo được [@epaairdata2026]; hai đường thì tính ra.
:::

Trượt như thế là một món quà, giống như ở Chương 4. Một phần là lỗi của chính chúng tôi. Chúng tôi đã chia trung bình cho trung bình, và giữa những ngôi nhà thì ánh sáng yếu hơn dưới bầu trời thoáng [@koepke2010]. Nhưng hãy nhìn xem nó lệch về phía nào. Buổi trưa có nhiều $\ce{NO2}$ hơn hẳn mức mà lượng ozone này giải thích được. *Có ai khác đang biến NO thành $\ce{NO2}$, và người ấy không dùng ozone để làm việc đó.*

## Chiếc vòng không làm được gì {#sec:smg-sum}

Còn một cách thứ hai để thấy rằng thiếu một người giúp. Hãy nhìn chiếc vòng và đếm một tổng: ozone và $\ce{NO2}$ cộng lại.

Khi ánh sáng tách một $\ce{NO2}$, một ozone xuất hiện. Khi NO gặp ozone, một $\ce{NO2}$ xuất hiện. Vậy chiếc vòng chỉ chuyển được một nguyên tử oxygen từ tài khoản này sang tài khoản kia, còn *tổng của hai tài khoản thì giữ nguyên*. NO mới đến chỉ làm cho ozone trốn đi. Nếu 30 ppb NO đi vào không khí có 40 ppb ozone, dưới ánh nắng của @ex:smg-steady, thì ozone giảm còn 23 ppb. Số 17 ppb thiếu đi thì nằm trong $\ce{NO2}$.

Giờ hãy cộng hai chất ấy ở Los Angeles. Lúc 5 giờ sáng, ozone và $\ce{NO2}$ cộng lại là 27 ppb. Lúc 13 giờ là 66. Một phần của số này đến từ trên cao, vì buổi sáng chiếc nắp nâng lên, và không khí ở cao hơn trộn vào. Không khí ấy vẫn còn ozone của ngày hôm trước. Phần còn lại được tạo ra trong không khí của đường phố. Chiếc vòng không làm được điều đó.

## Hơi hữu cơ mở chiếc vòng {#sec:smg-fumes}

Người giúp ở đây là các hơi hữu cơ. Xăng bay hơi, sơn, một bình xăng đang được đổ đầy, và khí thải chưa cháy hết: tất cả đều thải ra hydrocarbon. Cây cối cũng vậy.

Bạn đã biết ai tấn công hydrocarbon trong không khí. Đó là OH, gốc tự do của Chương 3 (@sec:atm-one-missing). Hãy lấy carbon monoxide làm ví dụ nhỏ nhất, vì các phương trình của nó ngắn. Nó cũng đến từ khí thải, và là một chất khí độc không màu không mùi [@epaco2026].

::: derivation der:smg-fumes (Một phân tử hơi, một ozone) {lean="none: cộng bốn phản ứng, các bước có trong bài"}
Hãy viết các bước dưới nhau, rồi gạch đi những gì đứng ở cả hai bên.
$$ \ce{CO + ^{.}OH + O2 -> CO2 + HO2^{.}} $$
$$ \ce{HO2^{.} + NO -> ^{.}OH + NO2} $$
$$ \ce{NO2 ->[\text{ánh sáng}] NO + O} $$
$$ \ce{O + O2 -> O3} $$

1. OH đi vào ở bước đầu và trở lại ở bước hai.
2. NO đi vào ở bước hai và trở lại ở bước ba.
3. $\ce{HO2}$, $\ce{NO2}$ và O được tạo ra rồi bị dùng đi.
4. Còn lại là
$$ \ce{CO + 2 O2 ->[\text{ánh sáng}] CO2 + O3}. $$ {#eq:smg-net}
:::

Dòng thứ hai là toàn bộ bí mật. *Gốc tự do $\ce{HO2}$ cho NO nguyên tử oxygen của nó, và không tốn một ozone nào.* Giờ $\ce{NO2}$ trở lại mà chẳng mất gì, ánh sáng lại tách nó ra, và mỗi lần như thế dư ra một ozone (@fig:smg-fumes). Một hydrocarbon cũng làm như vậy bằng chuỗi phản ứng riêng của nó, và một phân tử của nó có thể trả tiền cho vài phân tử ozone. Các chuỗi ấy là chuyện của tập E5.

::: figure fig:smg-fumes {fig=e2-05-loop-with-fumes width=1}
Vẫn chiếc vòng ấy, có thêm con đường thứ hai từ NO đến $\ce{NO2}$. Hơi hữu cơ và OH tạo ra một gốc tự do, và gốc này cho NO một nguyên tử oxygen. Không còn cần con đường qua ozone nữa, nên ozone chất đống. Hình vẽ.
:::

Bạn có thấy chỗ đáng cười không? NO và OH đi ra đúng như lúc đi vào. Chúng là chất xúc tác. Bạn đã gặp cả hai ở Chương 4, nơi chúng *phá huỷ* ozone. Vẫn phân tử ấy dựng nên ozone ngoài phố, và lấy ozone đi ở độ cao 30 km. Cái thay đổi là những kẻ đi cùng. Ở trên kia có nguyên tử oxygen rời và ánh sáng gắt. Ở dưới này có hơi hữu cơ. Một phân tử không tốt cũng không xấu. Nó có hàng xóm.

::: figure fig:smg-three-views {fig=e2-05-three-views-brown-air width=1}
Ba cách nhìn không khí màu nâu. Bạn thấy gì: một màn mù trên thành phố, với một viền nâu. Ở đó có gì: $\ce{NO2}$ giữa một trăm triệu phân tử khác, và một photon đang trên đường. Ta viết gì: ba phản ứng, và một phản ứng mở chiếc vòng. Hình vẽ.
:::

## Ít xe tải hơn, nhiều ozone hơn? {#sec:smg-sunday}

Giờ bạn trả lời được câu hỏi lúc đầu. Chủ nhật có ít xe tải hơn. Vậy có ít NO hơn. Chiếc vòng nói: ít NO hơn thì *nhiều* ozone hơn. Các hơi hữu cơ nói: ít nitơ hơn thì chạy được ít vòng hơn, vậy *ít* ozone hơn. Bên nào thắng?

Bạn có thể xem. Chúng tôi lấy mười ba ngày Chủ nhật từ tháng 6 đến tháng 8 năm 2024 và so với các ngày từ thứ Ba đến thứ Sáu (@fig:smg-sunday).

| Ozone, ppb | Los Angeles, 6 đến 10 giờ | Los Angeles, 13 giờ | Riverside, 13 giờ |
| --- | ---: | ---: | ---: |
| Thứ Ba đến thứ Sáu | 19,3 ± 0,9 | 59,8 ± 1,2 | 90,0 ± 2,3 |
| Chủ nhật | 28,4 ± 1,2 | 59,8 ± 2,7 | 71,4 ± 3,7 |

Số đứng sau ± là độ không đảm bảo chuẩn của trung bình: nó cho biết trung bình có thể xê dịch bao nhiêu, vì các ngày khác nhau.

::: figure fig:smg-sunday {fig=e2-05-sunday width=1}
Ngày làm việc và Chủ nhật. Trái, buổi sáng ở Los Angeles: ozone và $\ce{NO2}$ đổi chỗ cho nhau, còn tổng của chúng hầu như không đổi (các phần đã làm tròn). Phải, ozone trong ngày ở Los Angeles và ở Riverside. Trung bình từ tháng 6 đến tháng 8 năm 2024, đo được [@epaairdata2026].
:::

*Buổi sáng, trong thành phố, Chủ nhật có nhiều ozone hơn,* nhiều hơn một nửa. Hãy xem tổng thì sao. Chúng tôi chỉ lấy những giờ mà cả hai chất khí đều có số. Ozone và $\ce{NO2}$ cộng lại là 37,7 ± 0,8 ppb vào ngày làm việc và 39,0 ± 1,4 ppb vào Chủ nhật. Vậy không có dấu hiệu nào cho thấy có thêm ozone được tạo ra. Ngày làm việc nó trốn trong $\ce{NO2}$, còn Chủ nhật nó chui ra.

*Buổi trưa, trong thành phố, hai bên như nhau.* Hai tác động triệt tiêu nhau.

*Ở Riverside, Chủ nhật có ít hơn,* ít hơn một phần năm. Thành phố này nằm sâu hơn trong đất liền 75 km. Vào một ngày hè, gió từ biển thổi về phía đó. Không khí của thành phố lớn cần nhiều giờ để đi quãng ấy, và suốt những giờ ấy Mặt Trời chiếu vào nó. NO mới thải ra đã hết từ lâu. Giờ đáng kể là chiếc vòng chạy được bao nhiêu lượt, và việc đó cần nitơ.

::: figure fig:smg-suburb {fig=e2-05-ozone-in-the-suburb width=1}
Đường đi của không khí trong một ngày tháng 7. Trên thành phố, NO mới thải ra giữ cho ozone thấp. Đằng sau thành phố, theo chiều gió, ozone cứ tăng tiếp. Hai con số thì đo được, là trung bình lúc 13 giờ trong tháng 7 năm 2024 [@epaairdata2026]. Vùng đất ở giữa thì vẽ ra, không theo tỉ lệ.
:::

Vậy câu trả lời thật thà cho câu hỏi "Chủ nhật có nhiều ozone hơn không?" là một câu hỏi lại: *ở đâu, và lúc nào?* Và thêm một câu nữa: năm nào? Ở 808 trạm trong các thành phố, từ năm 2005 đến 2014, ozone cuối tuần cao hơn 12 phần trăm [@sicard2020]. Ở Hoa Kỳ, trong những năm 1997 đến 1999, tại khoảng 35 phần trăm số trạm, những ngày tệ nhất của cuối tuần có nhiều ozone hơn những ngày tệ nhất trong tuần ít nhất 5 phần trăm. Từ năm 2008 đến 2010 thì còn chưa đến 5 phần trăm số trạm [@wolff2013]. Trong những năm ấy ô tô thải ra ít NO dần, nên còn ít NO để giấu ozone. Khi việc trốn chấm dứt, chính ozone lộ ra. Vì thế ozone của một thành phố có thể *tăng* một thời gian, trong khi không khí ở đó tốt lên.

::: check chk:smg-loop
@fig:smg-check-loop cho thấy NO, $\ce{NO2}$ và ozone ở cùng một chỗ, vào hai lúc: giữa trưa và một giờ sau khi Mặt Trời lặn.

1. Lúc nào là giữa trưa? Hãy nêu hai dấu hiệu.
2. Sau khi Mặt Trời lặn thì $J$ bằng bao nhiêu? Khi ấy @eq:smg-steady nói gì, và vì sao bạn không được dùng nó?
3. Buổi tối, có người nổ máy hai mươi động cơ ở gần đó. Chất khí nào giảm xuống, và chất nào tăng lên?
:::

::: figure fig:smg-check-loop {fig=e2-05-check-loop width=1}
Dùng cho @chk:smg-loop. Ba chất khí vào hai lúc. Các giá trị tự nghĩ ra.
:::
