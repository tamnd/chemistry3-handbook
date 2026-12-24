---
title: Một phân tử trên đường đi
source: content/P4-chemical-kinetics/07-counting-collisions/01-one-molecule-on-its-way.md
source_hash: 67ada6e4
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở P1, bạn đã theo mùi nước hoa đi qua một căn phòng. Một phân tử bay vài trăm mét trong một giây, thế mà nó vẫn cần nhiều thời gian, vì các phân tử khác cản đường. Ở đó bạn đọc trong một cái bảng rằng nó bay xa được 66 nm (P1, Chương 13). Một con số như thế từ đâu ra? Chưa ai nhìn thấy một phân tử bay 66 nm rồi dừng lại. Bạn tính được nó, và tất cả những gì bạn cần là một cái ống.

## Một cái ống xuyên qua đám đông {#sec:hit-tube}

Hãy bắt đầu với một hình ảnh quá đơn giản. Mọi phân tử đều là quả cầu cứng có đường kính $d$. Một quả bay, còn mọi quả khác đứng yên. Khi nào quả đang bay chạm vào quả khác? Khi hai *tâm* đến gần nhau bằng $d$. Vậy tâm của quả kia phải nằm cách đường đi của quả đang bay chưa đến $d$.

Đó là một cái ống. Bán kính của nó là $d$ chứ không phải $d/2$, vì cả hai quả cầu đều có kích thước.

::: figure fig:hit-tube {fig=p4-07-tube-that-is-swept width=1}
Một phân tử quét ra một cái ống. Quả nào có tâm nằm trong ống thì bị đụng. Quả có tâm nằm ngoài thì thoát, ngay cả khi mép của nó thò vào trong.
:::

::: definition def:hit-cross-section (Tiết diện của một cuộc gặp) {lean="none: định nghĩa một diện tích trong mô hình các quả cầu cứng"}
Hai quả cầu cứng có bán kính $r_1$ và $r_2$ chạm nhau khi hai tâm cách nhau $d = r_1 + r_2$. Diện tích
$$ \sigma = \pi d^2 $$ {#eq:hit-cross-section}
là *tiết diện* cho những cuộc gặp của chúng. Với hai quả cầu bằng nhau, $d$ là đường kính của một quả.
:::

Hãy nghĩ về nó như một tấm bia. Bạn có thể dồn toàn bộ kích thước của cả hai quả vào một cái đĩa và coi quả kia là một điểm. Điểm ấy trúng đĩa, hoặc trượt.

::: figure fig:hit-disc {fig=p4-07-cross-section-as-a-disc width=0.85}
Hai quả cầu chạm nhau, và một cái đĩa làm đúng việc của chúng. Bán kính của đĩa là tổng của hai bán kính. Với hai quả cầu bằng nhau, diện tích của nó gấp bốn lần cái bóng của một quả.
:::

$d$ lớn bao nhiêu? Phân tử không có mép cứng, nên câu trả lời tuỳ vào cách bạn hỏi. Một cách tốt là cho một chất khí chảy. Chất khí cản lại, vì các phân tử mang chuyển động của mình từ lớp này sang lớp bên cạnh, và chúng bay càng dài thì mang đi càng xa. Vậy độ nhớt của một chất khí biết kích thước các phân tử của nó. Lí thuyết các quả cầu cứng cho $\eta = \frac{5}{16}\frac{\sqrt{\pi m k_\mathrm{B}T}}{\pi d^2}$. Chúng ta dùng công thức này mà không chứng minh. Với các độ nhớt đo được ở 25 °C [@nistviscosity2026], nó cho những kích thước sau:

| Khí | $d$, nm | $\sigma$, nm² |
| --- | --- | --- |
| hydrogen, $\ce{H2}$ | 0,27 | 0,23 |
| oxygen, $\ce{O2}$ | 0,36 | 0,40 |
| nitơ, $\ce{N2}$ | 0,37 | 0,43 |
| carbon dioxide, $\ce{CO2}$ | 0,45 | 0,64 |

Mọi phân tử nhỏ đều nằm gần nửa nanômét vuông. Hãy nhớ điều này. Dù là khí nào, bạn cũng đoán được tiết diện của nó đến một thừa số hai, và phần lớn chương này không cần hơn thế.

## Số cuộc gặp trong một giây {#sec:hit-frequency}

Bây giờ hãy đếm. Trong một giây, phân tử bay quãng đường $\bar v$, tức tốc độ trung bình của nó. Cái ống của giây ấy có thể tích $\sigma\bar v$. Có bao nhiêu tâm nằm trong đó? Nếu có $N$ phân tử trong thể tích $V$ thì mỗi mẩu không gian có $N/V$ phân tử nhân với độ lớn của nó. Vậy phân tử gặp $\sigma\bar v N/V$ phân tử khác.

Vẫn còn một chỗ sai: những phân tử khác không đứng yên. Hãy nghĩ đến việc lái xe trong mưa, hay hai chiếc xe trên cùng một con đường. Điều quyết định là tốc độ của cái này *so với* cái kia.

::: law law:hit-one-molecule (Một phân tử gặp phân tử khác thường xuyên đến đâu) {lean="none: một phép đếm trong mô hình các quả cầu cứng; tốc độ tương đối trung bình được lấy từ phân bố các tốc độ"}
Trong một chất khí gồm các quả cầu cứng bằng nhau, có tiết diện $\sigma$ và tốc độ trung bình $\bar v$, một phân tử có
$$ z = \sqrt2\,\sigma\,\bar v\,\frac{N}{V} $$ {#eq:hit-one-molecule}
cuộc gặp trong một giây. Con số này là **tần số va chạm** của nó.
:::

::: derivation der:hit-root-two (Căn bậc hai của hai từ đâu ra) {lean="none: trung bình của một tích vô hướng trên mọi hướng, và quy tắc cho các tốc độ của một chất khí"}
Gọi vận tốc của hai phân tử là $\vec v_1$ và $\vec v_2$. Vận tốc của phân tử này so với phân tử kia là $\vec v_1 - \vec v_2$, và bình phương của nó là
$$ v_1^2 + v_2^2 - 2\,\vec v_1\cdot\vec v_2. $$
Hãy lấy trung bình trên nhiều cặp. Số hạng cuối dương cũng thường xuyên như âm, vì hai hướng chẳng liên quan gì đến nhau. Trung bình của nó bằng 0. Vậy trung bình bình phương của tốc độ tương đối *gấp đôi* trung bình bình phương của một tốc độ, và căn của nó lớn gấp $\sqrt2$ lần.

Đây là căn của trung bình bình phương. Tốc độ trung bình cũng theo đúng thừa số ấy. Trong một chất khí có đường cong Maxwell (@eq:gas-maxwell), các tốc độ tương đối có một đường cong cùng dạng. Chỉ khối lượng là khác, đó là *khối lượng rút gọn* $m_\mathrm{r} = \frac{m_1m_2}{m_1+m_2}$:
$$ \bar v_\mathrm{r} = \sqrt{\frac{8k_\mathrm{B}T}{\pi m_\mathrm{r}}}. $$ {#eq:hit-relative-speed}
Với hai phân tử bằng nhau thì $m_\mathrm{r} = m/2$, nên $\bar v_\mathrm{r} = \sqrt2\,\bar v$. Cái ống của một giây dài thêm theo thừa số này.
:::

Căn bậc hai của hai là chuyện nhỏ. Nhưng nó dạy bạn hỏi "so với cái gì?" mỗi khi có người nói "tốc độ". Bạn sẽ cần lại @eq:hit-relative-speed cho những cặp gồm hai phân tử khác nhau.

## Bao xa {#sec:hit-free-path}

Phân tử bay quãng đường $\bar v$ trong một giây và bị chặn lại $z$ lần. Vậy chặng bay trung bình từ cuộc gặp này đến cuộc gặp sau, gọi là *quãng đường tự do*, bằng
$$ \lambda = \frac{\bar v}{z} = \frac{1}{\sqrt2\,\sigma\,N/V}. $$ {#eq:hit-free-path}

Hãy nhìn xem thiếu mất cái gì. Tốc độ đã biến mất. Một phân tử nhanh gặp phân tử khác thường xuyên hơn, và giữa hai cuộc gặp nó cũng chỉ bay được bấy nhiêu. Trong một bình kín, $N/V$ không đổi khi bạn làm ấm, nên với các quả cầu cứng thì quãng đường tự do cũng không đổi.

::: example ex:hit-one-molecule (Một phân tử nitơ trong phòng bạn)
Nitơ ở 25 °C và $\const[4]{p_std}$, với $\sigma = 0{,}43\ \mathrm{nm}^2$. Một phân tử bay nhanh cỡ nào, nó gặp phân tử khác thường xuyên đến đâu, và nó bay được bao xa?

Tốc độ trung bình là $\bar v = \sqrt{8RT/(\pi M)} = 475$ m/s, với $M = 0{,}02801$ kg/mol. Số phân tử trên một đơn vị thể tích lấy từ @eq:gas-ideal-count: $N/V = p/(k_\mathrm{B}T) = 2{,}46 \times 10^{25}\ \mathrm{m}^{-3}$. Khi ấy
$$ z = \qty{1.414}{} \times \qty{0.43}{} \times 10^{-18}\ \mathrm{m}^2 \times 475\ \mathrm{m/s} \times \qty{2.46}{} \times 10^{25}\ \mathrm{m}^{-3} = \qty{7.1}{} \times 10^{9}\ \mathrm{s}^{-1}. $$
Quãng đường tự do là $475/(7{,}1 \times 10^9) = 6{,}7 \times 10^{-8}$ m, tức 67 nm. Nó gần với số 66 nm cho không khí ở P1, Chương 13. Giữa hai cuộc gặp, phân tử bay trong 0,14 nanogiây.
:::

Bạn đã đoán 200 lần chăng? Vậy đó là số tốt nhất trong ba số: $67/0{,}37$ bằng 181. Để thấy điều này có nghĩa gì, hãy nhìn ba độ dài theo cùng một tỉ lệ.

::: figure fig:hit-three-lengths {fig=p4-07-path-size-distance width=1}
Ba độ dài của khí nitơ trong một căn phòng, vẽ theo cùng một tỉ lệ. Một phân tử rộng 0,37 nm. Láng giềng của nó ở cách 3,4 nm, nếu bạn cho mỗi phân tử một khối lập phương bằng nhau. Quãng đường tự do là 67 nm, dài gấp hai mươi lần quãng đường đến láng giềng.
:::

Vì sao một phân tử bay qua những láng giềng gần nhất của nó? Vì cái ống hẹp. Một láng giềng ở cách 3,4 nm, nhưng phần lớn trường hợp nó không đứng trong ống. Phải khoảng hai mươi chặng ngắn như thế mới có một phân tử đứng trong ống.

Nếu bạn hút đi chín phần mười không khí thì $N/V$ nhỏ đi mười lần. Khi ấy chặng bay dài gấp mười lần, tức 0,67 µm. Đây là câu trả lời thứ hai cho phần dự đoán. Trong một chân không tốt, chặng bay trở nên dài hơn cả cái bình, và các phân tử không gặp gì khác ngoài thành bình. Một bài ở cuối chương cho thấy điều này có ích cho việc gì.

## Chặng ngắn thì hay gặp {#sec:hit-ways}

67 nm là một số trung bình. Từng chặng một thì phân bố thế nào? Trong mỗi mẩu ngắn $\mathrm{d}x$ của đường đi, khả năng bị chặn lại là $\mathrm{d}x/\lambda$, và phân tử đã bay được bao xa thì cũng không quan trọng. Bạn biết kiểu này rồi. Đó là kiểu của một phản ứng bậc một, với độ dài đứng ở chỗ của thời gian. Vậy phần các phân tử bay được xa hơn $x$ là
$$ \mathrm{e}^{-x/\lambda}. $$ {#eq:hit-ways}

::: figure fig:hit-free-path {fig=p4-07-free-path width=0.85}
Bốn mươi chặng bay mô phỏng giữa hai cuộc gặp, xếp theo độ dài, cùng với đường cong của @eq:hit-ways. Hơn một nửa số chặng ngắn hơn trung bình. Một chặng dài hơn ba lần trung bình.
:::

Chỉ 37 phần trăm số chặng dài hơn trung bình, và 5 phần trăm dài hơn ba lần trung bình. Và đây là điều mà lúc đầu nhiều người không tin. Hãy lấy một phân tử đã bay 60 nm mà chưa gặp ai. Từ đây nó sẽ bay được bao xa nữa, tính trung bình? Không phải 7 nm, mà là 67. Các phân tử khác không biết rằng đã "đến lượt nó". Phân tử không có trí nhớ, cũng như nguyên tử uranium không có trí nhớ.

::: figure fig:hit-fly {fig=p4-07-fly-until-you-meet width=1 interactive=fly-until-you-meet}
Hãy chọn áp suất và kích thước, rồi theo một phân tử qua tám cuộc gặp. Khung cửa sổ luôn rộng 1 µm. Hãy tìm áp suất mà ở đó ngay chặng đầu tiên đã ra khỏi khung.
:::

::: check chk:one-molecule-on-its-way
1. Hai chất khí có cùng nhiệt độ và áp suất. Phân tử của khí B rộng gấp đôi. Quãng đường tự do trong B dài bao nhiêu so với trong A?
2. Bạn làm ấm một chai nitơ đóng kín từ 300 lên 600 K. Quãng đường tự do thay đổi thế nào, và số cuộc gặp trong một giây thay đổi thế nào?
3. Bạn làm ấm nitơ từ 300 lên 600 K trong một quả bóng bay, ở áp suất không đổi. Bây giờ quãng đường tự do thay đổi thế nào?
4. @fig:hit-check-path cho thấy ba cái hộp với cùng một chất khí. Trong một hộp, quãng đường tự do dài gấp mười lần so với hộp thứ nhất. Đó là hộp nào?
:::

::: figure fig:hit-check-path {fig=p4-07-check-free-path width=1}
Cho câu 4 của phần tự kiểm tra. Ba cái hộp cùng cỡ với cùng một chất khí ở cùng một nhiệt độ.
:::

Một phân tử có 7 tỉ cuộc gặp trong một giây. Việc tiếp theo là đếm cho tất cả các phân tử, và tìm ra một con số thuộc về phương trình tốc độ.
