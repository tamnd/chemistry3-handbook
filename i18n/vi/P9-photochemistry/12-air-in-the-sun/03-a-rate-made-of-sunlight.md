---
title: Một tốc độ làm từ ánh nắng
source: content/P9-photochemistry/12-air-in-the-sun/03-a-rate-made-of-sunlight.md
source_hash: 174ba546
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương 1 có hai câu hỏi cho một phân tử trong ánh sáng. *Nó có nhận một photon không? Và sau đó photon đã làm gì?* Với một ngọn đèn và một màu thì như thế là đủ. Mặt Trời là ngọn đèn có mọi màu cùng lúc, và phân tử trả lời mỗi màu một cách khác. Chúng ta cần một phép cộng.

## Ba con số cho mỗi màu {#sec:chp-three-numbers}

Hãy lấy một phân tử ozone và một giây. Với một dải màu hẹp, hãy hỏi ba điều, và mỗi điều có một con số mà đã có người đo.

*Bao nhiêu photon đi ngang?* Đó là dòng photon $F$: số photon đi qua một xentimét vuông trong một giây, từ mọi phía. Trên đường xuống ánh sáng mất đi một phần, nên $F$ tuỳ thuộc vào độ cao.

*Cái bia lớn đến đâu?* Đó là cái bóng $\sigma$, tức là tiết diện. Nhân nó với dòng photon, bạn được số lần trúng của một phân tử trong một giây.

*Bao nhiêu lần trúng làm được việc?* Đó là hiệu suất lượng tử $\Phi$ của sự kiện, một số từ 0 đến 1 (@def:glw-quantum-yield).

Tích của ba số là xác suất để dải ánh sáng này gây ra sự kiện ở phân tử này trong một giây. Bây giờ hãy đi đến dải tiếp theo. Một photon 310 nm không biết gì về một photon 305 nm, nên các xác suất cộng lại với nhau.

::: law law:chp-rate-of-light (Hằng số tốc độ của ánh sáng) {evidence=lab:chp-a-rate-by-hand lean="none: đường đi tới nó là @der:chp-rate-of-light"}
Ánh sáng có dòng photon $F_\lambda$ cho mỗi nanômét chiếu vào những phân tử có tiết diện $\sigma(\lambda)$. Sự kiện có hiệu suất lượng tử $\Phi(\lambda)$. Khi đó mỗi phân tử trải qua sự kiện với hằng số tốc độ
$$ J = \int \sigma(\lambda)\,\Phi(\lambda)\,F_\lambda(\lambda)\,\mathrm{d}\lambda, $$ {#eq:chp-j}
và tốc độ là $J$ nhân với nồng độ của các phân tử. Đơn vị của $J$ là s⁻¹.
:::

::: derivation der:chp-rate-of-light (Một phân tử, một giây) {lean="none: một tích của ba số đo và một tổng trên các màu"}
1. Lấy một dải màu có bề rộng $\Delta\lambda$. Trong một giây $F_\lambda\,\Delta\lambda$ photon đi qua mỗi xentimét vuông.
2. Một phân tử nhận mọi photon đáng lẽ đi qua diện tích $\sigma$ (@def:wlt-cross-section). Vậy trong một giây nó nhận $\sigma F_\lambda\,\Delta\lambda$ photon. Số này nhỏ hơn 1 rất nhiều, và chúng ta đọc nó như một xác suất.
3. *Định luật thứ hai của quang hoá:* một photon kích thích một phân tử (@law:mea-one-photon-one-molecule). Vậy đó cũng là xác suất để bị kích thích.
4. Một phần $\Phi$ các phân tử kích thích trải qua sự kiện. Xác suất cho việc này là $\sigma\Phi F_\lambda\,\Delta\lambda$.
5. Cộng tất cả các dải, và cho chúng hẹp dần. Tổng trở thành tích phân.

*Chỗ nào có thể hỏng.* Bước 2 cần một phân tử không nằm trong bóng của những phân tử khác. Trong không khí, điều này đã được tính trong $F_\lambda$, vì đó là ánh sáng ở chỗ của phân tử. Bước 3 cần ánh sáng thông thường. Ánh nắng là thông thường, và còn xa mới bằng một laser mạnh.
:::

Nhà hoá học sẽ gọi $J$ là một hằng số tốc độ bậc một. Nó hoạt động như số $k$ của một sự phân rã: thời gian sống là $1/J$. Nhưng nó không phải là hằng số của tự nhiên. $J$ thuộc về một phân tử *và* một nơi *và* một giờ. Một đám mây làm nó thay đổi.

## Từ ba đường cong đến một ngọn đồi {#sec:chp-hill}

Hãy nhìn ba đường cong của một sự kiện ở mặt đất: ozone vỡ ra, và một trong hai mảnh là một nguyên tử oxygen có năng lượng dư. Nguyên tử ấy có riêng Mục 4.

::: figure fig:chp-three-curves {fig=p9-12-three-curves-one-rate width=1 interactive=three-curves-one-rate}
Ba đường cong và tích của chúng, cho ozone ở mặt đất. Số photon tăng về bên phải, cái bóng co lại, và hiệu suất rơi xuống một vách đá. Chỉ trong một dải hẹp gần 305 nm mới có đủ cả ba. Trên trang web, bạn chọn độ cao và lượng ozone. Tính từ các bảng đo [@wmo1985; @noaa1976; @demore1997].
:::

Bên trái 295 nm, cái bia lớn và gần như lần trúng nào cũng làm được việc, nhưng không có ánh sáng. Bên phải 320 nm có thừa ánh sáng, nhưng cái bia nhỏ và các lần trúng không làm được gì. Ở giữa là một ngọn đồi. Diện tích của nó là $J$.

::: figure fig:chp-area {fig=p9-12-area-is-the-rate width=1}
Diện tích là tốc độ. Mỗi khối là một hàng của bảng dưới đây. Các khối giữa 303 và 312 nm làm nên hai phần ba của tổng.
:::

| Dải tính bằng nm | Photon ở mặt đất, cho mỗi cm² và giây | Cái bóng tính bằng cm² | Hiệu suất | Tích tính bằng s⁻¹ |
| :--- | ---: | ---: | ---: | ---: |
| 289,9 đến 298,5 | $1{,}01\times 10^{12}$ | $6{,}30\times 10^{-19}$ | 0,95 | $0{,}06\times 10^{-5}$ |
| 298,5 đến 303,0 | $1{,}31\times 10^{13}$ | $3{,}43\times 10^{-19}$ | 0,95 | $0{,}43\times 10^{-5}$ |
| 303,0 đến 307,7 | $7{,}51\times 10^{13}$ | $1{,}85\times 10^{-19}$ | 0,93 | $1{,}29\times 10^{-5}$ |
| 307,7 đến 312,5 | $1{,}98\times 10^{14}$ | $9{,}80\times 10^{-20}$ | 0,47 | $0{,}92\times 10^{-5}$ |
| 312,5 đến 317,5 | $3{,}41\times 10^{14}$ | $5{,}01\times 10^{-20}$ | 0,27 | $0{,}47\times 10^{-5}$ |
| 317,5 đến 322,5 | $4{,}70\times 10^{14}$ | $2{,}49\times 10^{-20}$ | 0,10 | $0{,}11\times 10^{-5}$ |

: Mặt Trời ở ngay trên đỉnh đầu, 348 đơn vị Dobson, không có tán xạ. Số photon và các tích là của chúng tôi, các cái bóng và hiệu suất lấy từ các bảng [@wmo1985; @demore1997]. Hàng đầu gộp hai dải.

Tổng là $3{,}3\times 10^{-5}$ s⁻¹. Vậy ở mặt đất, trong mỗi giây một phân tử ozone có xác suất ba phần trăm nghìn để cho ra một nguyên tử như thế. Nếu chỉ có một mình việc này thì phải mất hơn tám giờ nắng giữa trưa.

*Dải nào quan trọng nhất?* Không phải dải có nhiều photon nhất, cũng không phải dải có cái bóng lớn nhất. Đó là điều mà tin tức bỏ sót khi chỉ in một đường cong.

## Hai cái đồng hồ {#sec:chp-two-clocks}

::: example ex:chp-two-clocks (Hai phân tử ở trên cùng của không khí)
Ở 75 km ánh nắng vẫn nguyên vẹn. Với ozone, tổng trên mọi màu cho $J = 8{,}5\times 10^{-3}$ s⁻¹, tính mọi cách vỡ. Với $\ce{O2}$, tổng cho $6{,}7\times 10^{-10}$ s⁻¹. Mỗi phân tử tồn tại bao lâu trong ánh sáng đầy?

*Đoán trước đã.* Cả hai nhận tia tử ngoại, và liên kết của oxygen bền hơn. Lâu gấp mười lần? Một nghìn lần?

*Tính.*
$$ \frac{1}{\qty{8.5e-3}{}}\ \text{s} = 118\ \text{s}, \qquad \frac{1}{\qty{6.7e-10}{}}\ \text{s} = \qty{1.5e9}{}\ \text{s}. $$
Đó là hai phút so với 47 năm.

*Điều này có nghĩa là gì.* Tỉ số là mười triệu. Oxygen cần một photon dưới 242 nm, mà loại này ít. Nó còn có cái bóng tí hon với phần lớn các photon ấy. Vậy ở trên đó một phân tử ozone chỉ là chuyện của vài phút, và ozone còn tồn tại chỉ vì nguyên tử lại tìm được một $\ce{O2}$ khác. Khi bạn đọc "tầng ozone nặng hàng tỉ tấn", hãy nghĩ đến một đài phun nước. Nó giữ hình dạng của mình, và nước trong đó không bao giờ là nước cũ.
:::

::: check chk:chp-two-clocks
1. Ở 75 km có ánh sáng đầy, còn ở mặt đất $J$ của ozone cho mọi cách vỡ là $4{,}2\times 10^{-4}$ s⁻¹. Ở mặt đất trong nắng đầy, ozone tồn tại bao lâu nếu chỉ có ánh sáng lấy nó đi?
2. Ban đêm $J$ là bao nhiêu?
3. Một bách khoa toàn thư in: "hằng số tốc độ quang phân của nitrogen dioxide: 0,008 mỗi giây". Nó quên nói hai điều nào?
:::

## Tốc độ và độ cao {#sec:chp-rate-and-height}

::: figure fig:chp-rates-height {fig=p9-12-rates-against-height width=1}
Ba hằng số tốc độ theo độ cao, trên thang luỹ thừa của mười: ozone vỡ theo bất cứ cách nào, ozone cho một nguyên tử có năng lượng dư, và oxygen vỡ. Kết quả tính, Mặt Trời ở ngay trên đỉnh đầu, hiệu suất ở 298 K.
:::

| Độ cao tính bằng km | $\ce{O2}$ vỡ, tính bằng s⁻¹ | $\ce{O3}$ vỡ, tính bằng s⁻¹ | $\ce{O3}$ cho một nguyên tử có năng lượng dư, tính bằng s⁻¹ |
| ---: | ---: | ---: | ---: |
| 50 | $6{,}2\times 10^{-10}$ | $7{,}1\times 10^{-3}$ | $6{,}0\times 10^{-3}$ |
| 40 | $3{,}6\times 10^{-10}$ | $2{,}3\times 10^{-3}$ | $1{,}7\times 10^{-3}$ |
| 30 | $7{,}7\times 10^{-11}$ | $7{,}2\times 10^{-4}$ | $2{,}9\times 10^{-4}$ |
| 20 | $2{,}5\times 10^{-12}$ | $4{,}6\times 10^{-4}$ | $6{,}5\times 10^{-5}$ |
| 10 | $7\times 10^{-16}$ | $4{,}2\times 10^{-4}$ | $3{,}7\times 10^{-5}$ |
| 0 | khoảng 0 | $4{,}2\times 10^{-4}$ | $3{,}3\times 10^{-5}$ |

*Ba đường, ba tính nết.* Đường của oxygen giảm 250 lần giữa 50 và 20 km, rồi rơi vào hư không. Ánh sáng của nó đã dùng hết ở các tầng cao. Đường của các nguyên tử có năng lượng dư giảm gần 200 lần rồi đứng yên, vì ánh sáng gần 305 nm xuống được một phần. Còn chính ozone chỉ giảm 17 lần. Dưới 25 km đường của nó hầu như không nhúc nhích nữa. Vì sao?

Vì ánh sáng nhìn thấy cũng làm vỡ nó. Ozone có một cái bóng yếu trong phần màu cam của quang phổ, quanh 600 nm, nhỏ hơn 2300 lần so với ở 255 nm. Nhưng photon nhìn thấy thì nhiều vô kể, và không ai lấy mất chúng trên đường đi. Chúng cho $3{,}4\times 10^{-4}$ s⁻¹ ở mọi tầng. Ở mặt đất, trong năm phân tử ozone vỡ thì bốn phân tử vỡ vì ánh sáng *nhìn thấy*. Chúng cho một nguyên tử oxygen bình thường. Nguyên tử ấy nối với một $\ce{O2}$ sau khoảng một phần trăm nghìn giây, và ozone lại có đó.

*Vậy cái gì đáng đếm?* Một sự kiện tự xoá mình ngay lập tức thì không đổi gì ngoài hơi ấm. Trong một trăm phân tử ozone vỡ ở mặt đất, chỉ tám phân tử cho một nguyên tử có năng lượng dư. Tám phân tử này có thể bắt đầu một điều mới.

::: check chk:chp-colours-count
@fig:chp-check-colours cho thấy ánh sáng ở một độ cao, cái bóng và hiệu suất của ba chất khí khác. Không có gì trong hình là số đo: các đường cong do chúng tôi tự nghĩ ra.

1. Với khí nào thì ánh sáng ở 350 nm quan trọng nhất?
2. Một trong các khí có cái bóng lớn và hiệu suất 1, vậy mà $J$ của nó gần như bằng 0. Vì sao?
3. Hãy dùng bút chì vẽ ngọn đồi cho khí thứ ba. Đỉnh của nó ở đâu?

::: figure fig:chp-check-colours {fig=p9-12-check-which-colours-count width=1}
Ba khí tự nghĩ ra trong cùng một ánh sáng. Mỗi ô có số photon, cái bóng và hiệu suất, mỗi thứ là phần của giá trị lớn nhất của nó.
:::
:::

## Một con số nhỏ giấu điều gì {#sec:chp-small-print-j}

Một số $J$ như thế đáng tin đến đâu? Có bốn điều ngờ vực, và chúng không lớn như nhau.

- *Chính ánh nắng.* Các bảng năm 1985 cho từ 10 đến 15 phần trăm trong khoảng 175 đến 210 nm và chừng 10 phần trăm ở trên đó [@wmo1985].
- *Hiệu suất.* Bản báo cáo năm 1997 cho hệ số 1,2 trong khoảng 290 đến 305 nm và 1,3 ở trên đó [@demore1997]. Điều ngờ vực này lớn nhất, và nó nằm ngay dưới đỉnh ngọn đồi.
- *Mô hình của chúng tôi.* Chúng tôi bỏ qua ánh sáng bị không khí hắt tứ phía và đến từ cả bầu trời, cùng ánh sáng dội lại từ tuyết, cát hay một đám mây. Gần mặt đất, phần này là một phần lớn của tia tử ngoại.
- *Bề rộng các dải.* Một cái bóng giảm đi một nửa ngay trong một dải 5 nm thì giá trị trung bình không mô tả nó tốt.

Vậy $3{,}3\times 10^{-5}$ là một con số có một chữ số chắc và một chút tin tức về chữ số thứ hai. Nó dùng để so sánh: độ cao này với độ cao kia, hôm nay với một ngày ít ozone hơn. *Còn nguyên tử đã khiến chúng ta đếm cẩn thận đến thế thì làm gì?*
