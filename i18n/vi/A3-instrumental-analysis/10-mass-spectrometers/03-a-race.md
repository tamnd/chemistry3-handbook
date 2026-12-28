---
title: Một cuộc đua
source: content/A3-instrumental-analysis/10-mass-spectrometers/03-a-race.md
source_hash: 77f9fcc0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cú đẩy, một mét, một chiếc đồng hồ {#sec:msp-one-push}

Có một cách phân loại khác, và cách này không bắt ion nào phải chờ. Một cái cổng mở ra trong chốc lát. Mọi ion nhận cùng một cú đẩy vào cùng một lúc, rồi bay qua một cái ống trống, nơi không có điện trường nào kéo chúng. Ion nhẹ đến trước. Bạn đã biết cuộc đua này (@sec:mas-push), và ở đây bạn xem chiếc đồng hồ của nó.

::: figure fig:msp-one-push-one-metre {fig=a3-10-one-push-one-metre width=1}
Một cuộc đua ở ba thời điểm: lúc xuất phát, trên đường và ở đích. Các ion nhận cùng một năng lượng. Ion nhẹ bay nhanh, và đám đông bị kéo giãn ra.
:::

::: definition def:msp-time-of-flight (Thời gian bay) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Thời gian bay** là thời gian một ion cần để đi qua một cái ống trống không có điện trường. Bộ phân tích nào đo thời gian này thì từ đó tìm ra $m/z$.
:::

::: law law:msp-flight (Thời gian của một chuyến bay) {lean="none: suy ra từ phần suy dẫn bên dưới"}
Một ion có khối lượng $m$ và điện tích $ze$ nhận một cú đẩy từ điện áp $U$. Để đi hết chiều dài $L$ của một cái ống trống, nó cần thời gian
$$ t = L\,\sqrt{\frac{m}{2zeU}} . $$
:::

::: derivation der:msp-flight (Căn bậc hai từ đâu ra) {lean="none: một phép tính với động năng"}
1. Cú đẩy cho ion năng lượng $zeU$, dù ion nặng hay nhẹ.
2. Toàn bộ năng lượng ấy trở thành chuyển động: $\tfrac12 m v^2 = zeU$. Vậy $v = \sqrt{2zeU/m}$.
3. Trong ống không có lực nào tác dụng dọc đường. Tốc độ giữ nguyên, và $t = L/v$.
4. Thay tốc độ vào, và định luật hiện ra.
:::

Trong định luật thiếu những gì? Thiếu khoảng thời gian từ lúc bắt đầu đến lúc kết thúc cú đẩy. Khoảng này ngắn khi cú đẩy ngắn, và máy đã tính nó vào thang đo. Trọng lực cũng không có trong định luật. Trên đường bay, ion có rơi xuống không? Bạn sẽ tự tính điều đó ở @exr:msp-how-far-does-it-fall.

## Bảy micrô giây {#sec:msp-seven-microseconds}

::: example ex:msp-flight-of-caffeine (Chuyến bay của caffeine)
Cú đẩy là 20 000 V, và ống dài 1,000 m. Khi nào $m/z = 195{,}0877$ đến nơi, và khi nào ion có một ¹³C, ở 196,0910, đến nơi?

*Ion thứ nhất.* Khối lượng là $\qty{3.2395e-25}{kg}$. Năng lượng là $\qty{1.6022e-19}{C} \times \qty{20000}{V} = \qty{3.2044e-15}{J}$. Vậy
$$ v = \sqrt{\frac{2 \times \qty{3.2044e-15}{}}{\qty{3.2395e-25}{}}} = \qty{1.4065e5}{m/s} . $$
Tức là 141 km trong một giây. Một mét mất 7,110 µs.

*Ion thứ hai.* Thời gian tỉ lệ với căn bậc hai của khối lượng: $7{,}110 \times \sqrt{196{,}0910/195{,}0877} = 7{,}128$ µs.

*Hiệu của hai thời gian* là 18 ns, tức là 18 phần tỉ giây.
:::

Đó là câu trả lời cho câu hỏi ở đầu chương. Trong 18 ns, ánh sáng đi được 5,5 m. Không ai bấm tay được một thời gian như thế, nhưng mạch điện tử đếm được từng nanô giây, và ngày nay đếm được cả những phần của nanô giây [@wikipediatofms2026].

::: figure fig:msp-time-and-mass {fig=a3-10-time-and-mass width=1 interactive=race-of-ions}
Thời gian theo $m/z$, cho một mét và 20 000 V, số liệu do tính toán. Đường cong là một căn bậc hai. Khi ion nặng dần, bước từ đơn vị này sang đơn vị kế tiếp ngắn dần. Trên màn hình, bạn cho ba ion bay.
:::

Một cuộc đua chỉ mất vài micrô giây, và nó tìm thấy *mọi* ion. Không ion nào phải bị bỏ đi chỉ vì các điện áp đang đặt cho một ion khác. Khi ion chậm nhất đã đến nơi, cổng lại mở, vài nghìn lần trong một giây. Mọi cuộc đua ấy được cộng lại. Ở @sec:msp-scan, các thanh phải chọn giữa "tất cả" và "thật tốt". Cuộc đua thì không phải chọn.

::: figure fig:msp-race-of-ions {fig=a3-10-race-of-ions width=1}
Ba ion trên đường đua ở năm thời điểm, vẽ đúng tỉ lệ: 69,04; 138,07 và 195,09. Đây là ba ion trong phổ của caffeine. Ở 4,2 µs, ion thứ nhất đã đi hết một mét.
:::

## Một thang đo từ hai ion đã biết {#sec:msp-scale}

Không ai biết chiều dài quãng đường và điện áp đến sáu chữ số. Cũng không ai cần biết. Với các ion mang một điện tích, định luật nói rằng *căn bậc hai* của khối lượng tỉ lệ với thời gian. Vậy một đường thẳng là đủ, và hai ion đã biết xác định được nó:

$$ \sqrt{m/z} = k\,(t - t_0) . $$ {#eq:msp-clock}

Trong đó $t_0$ là phần chậm trễ nhỏ trong dây dẫn và trong cú đẩy.

::: example ex:msp-two-known-ions (Một chiếc đồng hồ có hai vạch mốc)
Một thiết bị mô hình tìm thấy một ion đã biết, 138,0662, ở 6,031 µs và một ion đã biết, 195,0877, ở 7,160 µs. Một ion chưa biết đến ở 5,390 µs. $m/z$ của nó là bao nhiêu?

Các căn bậc hai là 11,7502 và 13,9674. Vậy $k = (13{,}9674 - 11{,}7502)/(7{,}160 - 6{,}031) = \qty{1.9639}{1/µs}$. Mốc thứ nhất cho $t_0 = 6{,}031 - 11{,}7502/1{,}9639 = 0{,}048$ µs.

Với ion chưa biết, $\sqrt{m/z} = 1{,}9639 \times (5{,}390 - 0{,}048) = 10{,}491$, và do đó $m/z = 110{,}07$.

*Con số này tốt đến đâu?* Thời gian có sai số 0,001 µs. Với $m/z$, đó là 0,04. Kết quả khớp với 110,0712, một ion mà caffeine cho ra. Muốn nói nhiều hơn, bạn cần một chiếc đồng hồ tốt hơn.
:::

::: figure fig:msp-clock-from-two-masses {fig=a3-10-clock-from-two-masses width=1}
Căn bậc hai của $m/z$ theo thời gian, một mô hình. Hai ion đã biết tạo nên đường thẳng, và ion thứ ba được đọc từ đường ấy.
:::

::: check chk:msp-flight
Dùng @fig:msp-check-read-a-flight. Ống và điện áp là của @ex:msp-flight-of-caffeine.

1. Ngọn đồi nào là caffeine mang proton, và ngọn nào là láng giềng của nó có một ¹³C?
2. Một ngọn đồi nằm ở 5,04 µs. Có người nói đó là caffeine mang hai proton. Có thể như thế không?
3. Ống được làm dài gấp đôi. Khoảng thời gian giữa 195 và 196 thay đổi thế nào?
:::

::: figure fig:msp-check-read-a-flight {fig=a3-10-check-read-a-flight width=1}
Dùng cho @chk:msp-flight. Bản ghi mô hình của một cuộc đua: tín hiệu theo thời gian.
:::

## Một tấm gương cho ion {#sec:msp-mirror}

Ta đã nói rằng mọi ion nhận cùng một năng lượng. Điều đó chỉ gần đúng. Lúc cú đẩy đến, ion này đứng gần tấm mang điện áp hơn một chút, còn ion kia đã có sẵn một ít tốc độ. Một sai khác nhỏ về năng lượng gây ra điều gì?

Thời gian tỉ lệ nghịch với căn bậc hai của năng lượng. Vậy năng lượng tăng 1 phần trăm thì thời gian ngắn đi 0,5 phần trăm: 35 ns trên 7,110 µs. Đó là gấp đôi khoảng cách giữa 195 và 196! Với độ tản mát như thế, hai ngọn đồi sẽ nhập làm một.

Cách chữa là một tấm gương. Ở cuối ống có một điện trường đẩy các ion quay lại. Ion nhanh đi sâu hơn vào đó và ở lại lâu hơn. Ion chậm quay đầu sớm hơn. Vì thế trong gương, ion nhanh mất đi phần nó đã được lợi trên đường.

::: figure fig:msp-mirror-for-ions {fig=a3-10-mirror-for-ions width=1}
Một tấm gương cho ion. Hai ion cùng loại xuất phát cùng lúc, một ion có nhiều năng lượng hơn một chút. Ion nhanh hơn đi sâu hơn vào điện trường, và cả hai đến đầu dò cùng một lúc.
:::

Gương phải sâu bao nhiêu? Gọi $L$ là chiều dài của cả hai chặng đường cộng lại, và cho ion đi đến độ sâu $d$ trong một điện trường chỗ nào cũng như nhau. Trong gương, nó chậm dần từ $v$ về 0 rồi quay lại, nên tốc độ trung bình của nó là $v/2$. Ở đó nó cần $2d/(v/2) = 4d/v$. Thời gian tổng cộng là

$$ t = \frac{L}{v} + \frac{4d}{v} . $$ {#eq:msp-mirror}

Khi năng lượng nhiều hơn, $v$ tăng, và phần thứ nhất ngắn lại. Độ sâu $d$ tỉ lệ với năng lượng, tức là với $v^2$, nên phần thứ hai dài ra. Hai thay đổi bù trừ nhau khi $4d = L$. Với $L = \qty{1}{m}$, đó là độ sâu 25 cm. Khi ấy một ion có năng lượng lớn hơn mức chung 1 phần trăm chỉ đến muộn 0,2 ns, chứ không còn sớm hơn 35 ns nữa. Quãng đường cũng dài hơn, nên các ngọn đồi đứng xa nhau hơn. Ý tưởng là của S. G. Alikhanov, và năm 1973 B. A. Mamyrin đã dựng một tấm gương như thế trong phòng thí nghiệm của ông [@wikipediareflectron2026].
