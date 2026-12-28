---
title: Khí, lỏng, rắn
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/04-gas-liquid-solid.md
source_hash: 23b1e8b4
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi điều về người đi gói trong $\ell^2/t_1$. Vậy hãy xem một bước trông ra sao trong chất khí, trong chất lỏng và trong chất rắn. Khi ấy bạn đoán được $D$ mà không cần bảng.

## Trong không gian có ba đồng xu {#sec:stw-three-coins}

Một phân tử đi theo ba chiều, không phải dọc một đường thẳng. Nếu các bước của nó hướng về đâu cũng được, thì chỉ một phần ba bình phương của mỗi bước thuộc về hướng bạn quan tâm. Vậy trong không gian
$$ D = \frac{\langle\ell^2\rangle}{6t_1} , $$ {#eq:stw-d-in-space}
với trung bình của các bình phương của một bước ở tử số. Đồng hồ khuếch tán và định luật Fick vẫn như cũ. @exr:stw-two-and-three-dimensions mời bạn chứng minh điều đó.

## Trong chất khí: những lần bay dài {#sec:stw-gas}

Chất khí gần như trống rỗng. Một phân tử bay thẳng, va vào một phân tử khác, rồi bay sang hướng mới. Bước ở đây là quãng đường tự do $\lambda$, và thời gian của một bước là $\lambda$ chia cho tốc độ trung bình $\bar v$. Các lần bay dài ngắn khác nhau, có lần ngắn, một số ít rất dài, và vì thế trung bình của các bình phương là $2\lambda^2$. Vậy @eq:stw-d-in-space trở thành
$$ D \approx \tfrac13\,\lambda\,\bar v . $$ {#eq:stw-gas-d}

::: figure fig:stw-free-path-in-gas-and-liquid {fig=t2-01-free-path-in-gas-and-liquid width=1}
Một phân tử trong chất khí và một phân tử trong chất lỏng, mỗi phân tử vẽ theo tỉ lệ các bước của chính nó. Trong chất khí, nó bay xa gấp hàng trăm lần kích thước của mình. Trong chất lỏng, nó lắc qua lắc lại giữa các phân tử bên cạnh. Hình vẽ.
:::

::: example ex:stw-vapour-free-path (Quãng đường tự do từ số D đo được)
*Câu hỏi.* Hãy đọc ngược @eq:stw-gas-d. Với hơi nước trong không khí ở 25 °C, $D$ đã được đo, và tốc độ trung bình là 592 m/s. Quãng đường tự do bằng bao nhiêu?
$$ \frac{3\times\qty{2.5e-5}{m^2/s}}{\qty{592}{m/s}} = \qty{1.3e-7}{m} , $$
tức là 0,13 µm. Một lần bay mất 0,2 ns.

*Nhìn lại.* Với chính các phân tử không khí, một bài viết ghi 0,068 µm [@wikipediameanfreepath2026]. Số của chúng ta cùng cỡ ấy, và đó là một quãng đường tự do mà ta không phải đo.
:::

Từ đó nói trước được gì? Trong chất khí loãng hơn, quãng đường tự do dài hơn, nên $D$ lớn hơn. Áp suất còn một nửa thì $D$ gấp đôi. Trong chất khí nóng hơn, các phân tử nhanh hơn, *và* chất khí cũng loãng hơn. Theo số liệu đo cho hơi nước trong không khí, $D$ là một luỹ thừa của nhiệt độ kelvin với số mũ 2,07 [@marreromason1972]. Các chất khí thường gặp, ở điều kiện trong phòng, có $D$ gần 10⁻⁵ m²/s. Khí nhẹ và nhỏ thì lớn hơn, khí nặng và to thì nhỏ hơn.

## Trong chất lỏng: một cái lồng mở ra {#sec:stw-liquid}

Chất lỏng thì đầy chật. Quanh một phân tử nước, phía nào cũng có phân tử khác ở sát bên, và không có chuyện bay. Nó lắc qua lắc lại trong một cái lồng làm bằng các phân tử bên cạnh. Thỉnh thoảng cái lồng hé ra một chút, và phân tử lách sang cái lồng kế tiếp (@fig:stw-cage-that-opens).

::: figure fig:stw-cage-that-opens {fig=t2-01-cage-that-opens width=1}
Một phân tử rời cái lồng của nó. Phần lớn các lần nhích đều đưa nó trở về chỗ cũ. Hình vẽ.
:::

::: example ex:stw-step-in-water (Một bước trong nước)
*Câu hỏi.* Nước có $D = 2{,}3\times10^{-9}$ m²/s ở 25 °C, đo cho nước trong nước [@dietrich2018]. Giả sử một bước bằng chỗ của một phân tử, 0,31 nm. Một bước mất bao lâu?
$$ t_1 = \frac{(\qty{3.1e-10}{m})^2}{6\times\qty{2.3e-9}{m^2/s}} = \qty{7.0e-12}{s} , $$
bảy pico giây. Nếu không có các phân tử bên cạnh, nó sẽ đi hết 0,31 nm trong 0,5 ps.

*Nhìn lại.* Vậy phân tử lắc chừng mười mấy lần rồi mới thoát ra. "Bước bằng chỗ của một phân tử" là hình ảnh của chúng tôi; trong nước thật, các lần nhích có nhiều cỡ. Độ lớn của đáp số thì đúng, còn chữ số thứ hai thì không nói lên điều gì.
:::

Hãy so với chất khí. Một bước trong chất lỏng ngắn hơn bốn trăm lần, còn tốc độ của phân tử giữa hai lần va chạm thì như nhau. Vậy gần như toàn bộ con số mười nghìn lần đến từ bước ngắn và từ cái lồng. Điều này đúng cho mọi chất lỏng thường gặp: $D$ gần 10⁻⁹ m²/s với các phân tử nhỏ. Phân tử đường to hơn, và nó có chừng một nửa của $10^{-9}$. Một protein hay một mạch dài có ít hơn, vì nó phải đẩy nhiều phân tử bên cạnh sang một bên. Trong si-rô đặc, $D$ cũng nhỏ hơn.

## Trong chất rắn: đợi một chỗ trống {#sec:stw-solid}

Trong tinh thể, nguyên tử nào cũng có chỗ của mình, và những chỗ bên cạnh đều đã có chủ. Một nguyên tử chỉ đi được khi có một chỗ bên cạnh đang trống, hoặc khi nó đủ nhỏ để lách qua. Vì thế $D$ trong chất rắn gần như bằng bao nhiêu cũng có thể. Hydrogen lách qua sắt ở 10 °C với $1{,}7\times10^{-13}$ m²/s. Nhôm trong đồng có $1{,}3\times10^{-34}$ m²/s ở 20 °C [@wikipediadiffusivity2026].

::: example ex:stw-metal-stays (Một nanômét trong kim loại)
*Câu hỏi.* Ở nhiệt độ phòng, một nguyên tử nhôm trong đồng cần bao lâu để đi một nanômét?
$$ t_L = \frac{(\qty{1.0e-9}{m})^2}{2\times\qty{1.3e-34}{m^2/s}} = \qty{3.8e15}{s} , $$
khoảng 120 triệu năm.

*Nhìn lại.* Không ai đợi được một $D$ nhỏ như thế. Chúng tôi cho rằng con số ấy đã được đo khi nóng, rồi được suy xuống 20 °C bằng một quy tắc, dù bảng không nói như vậy. Hãy chỉ giữ lại điều chính: ở nhiệt độ phòng, kim loại giữ nguyên như khi bạn làm ra nó.
:::

Khi nóng lên, điều này thay đổi rất nhanh. Năm 1896, William Roberts-Austen kể rằng vàng len vào chì *rắn*, ở dưới nhiệt độ nóng chảy của chì [@philibert2005]. Các hằng số đi với số liệu của ông cho khoảng $1\times10^{-11}$ m²/s ở 200 °C. Đó là một phần năm mươi của đường trong nước, và ở trong một khối kim loại. Khoảng cách điển hình sau mười ngày là 4 mm.

## Tất cả trên một đường {#sec:stw-scale-of-d}

::: figure fig:stw-scale-of-d {fig=t2-01-scale-of-d width=1}
$D$ trên một đường, theo luỹ thừa của mười. Các chất khí nằm sát nhau gần $10^{-5}$ m²/s, các phân tử nhỏ trong chất lỏng ở gần $10^{-9}$. Chất rắn rải ra khắp phần còn lại. Các con số là số đo, còn số của nhôm trong đồng được suy xuống từ kim loại nóng.
:::

| | Bước | Cái gì giữ lại | $D$, m²/s | 1 mm mất |
| --- | --- | --- | --- | --- |
| khí | 0,1 µm | thỉnh thoảng một va chạm | 10⁻⁵ | 0,05 s |
| lỏng | 0,3 nm | cái lồng | 10⁻⁹ | 8 phút |
| rắn | 0,3 nm | không có chỗ trống | 10⁻¹¹ đến 10⁻³⁴ | từ nửa ngày đến không bao giờ |

Đây là những con số nên giữ trong đầu: *trừ năm, trừ chín, và xa bên dưới* (@fig:stw-scale-of-d). Có chúng, bạn đoán được thời gian cho cả những chất không có trong bảng nào.

::: figure fig:stw-d-of-water {fig=t2-01-d-of-water-with-temperature width=1}
$D$ đo được của nước trong nước, từ 0 đến 50 °C. Nước ấm thả cho phân tử của nó đi nhanh gấp ba lần rưỡi so với nước ở điểm đông đặc. Đường vẽ chỉ để nối các điểm.
:::

Chất lỏng ấm lên thì các phân tử đi nhanh hơn, vì các lồng mở ra thường hơn. Với nước, $D$ tăng từ 1,13 đến $3{,}97\times10^{-9}$ m²/s khi đi từ 0 đến 50 °C [@dietrich2018]. Cũng trong khoảng ấy, nhiệt độ kelvin chỉ tăng 18 %. Vậy hơi ấm có giúp đồng hồ khuếch tán, nhanh lên hai ba lần. Nó không cứu được cốc trà. Ở 50 °C, mặt trên ngọt bằng một nửa sau 11 ngày thay vì 20. @lab:stw-water-from-self xem kĩ hơn các con số này.

::: check chk:gas-liquid-solid
1. Hãy đoán $D$ cho hơi ethanol trong không khí, cho ethanol trong nước, và cho bạc trong thuỷ tinh ở nhiệt độ phòng. Hãy cho một luỹ thừa của mười, hoặc nói rằng bạn không đoán được.
2. Không khí ở chỗ một quả khí cầu trên cao có áp suất bằng một phần mười ở mặt đất. Quãng đường tự do, $D$, và thời gian cho 1 cm thay đổi thế nào?
3. Trong một chất rắn nọ, phân tử đi chậm hơn mười nghìn lần so với trong một chất lỏng thường gặp. Nó cần bao lâu cho 1 mm?
:::
