---
title: Xuống sâu đến đâu?
source: content/P9-photochemistry/12-air-in-the-sun/02-how-deep-does-it-go.md
source_hash: e46faf8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một photon không biết mình đang ở độ cao nào. Nó rơi, và ở mỗi phân tử ozone nó có một cơ hội nhỏ để bị nhận. Vậy chỉ có một câu hỏi: *nó đã đi qua bao nhiêu phân tử rồi?*

## Con số trên đầu bạn {#sec:chp-column}

Hãy lấy một cái ống có tiết diện một xentimét vuông. Ống đứng trên bàn tay bạn và lên đến tận vũ trụ. Gọi $N$ là số phân tử ozone trong ống. Vào một ngày trung bình trong bảng của chúng ta, $N$ là $9{,}34\times 10^{18}$ [@noaa1976]. Đó là 348 đơn vị Dobson, một lớp dày 3,5 mm ở mặt đất (@def:ozn-dobson-unit).

Với mỗi màu, mỗi phân tử có một cái bóng, đó là tiết diện $\sigma$ (@def:wlt-cross-section). Tích $\sigma N$ là một con số thuần tuý. Nó nói trung bình có bao nhiêu cái bóng nằm trên một điểm. Tập P5 gọi nó là độ sâu quang học và viết là $\tau$ (@def:sky-optical-depth). Trong tập này $\tau$ là thời gian sống, nên ở đây chúng ta giữ hai chữ $\sigma N$.

::: law law:chp-share (Phần ánh sáng còn lại) {evidence=lab:chp-light-against-height lean="none: đường đi tới nó là @der:chp-share"}
Ánh nắng một màu đi xuống theo góc $\theta$ tính từ đỉnh đầu. Phía trên một độ cao nào đó có $N$ phân tử cho mỗi xentimét vuông, và mỗi phân tử có tiết diện $\sigma$. Phần ánh sáng còn lại ở độ cao này là
$$ \frac{I}{I_0} = \mathrm{e}^{-\sigma N/\cos\theta}. $$ {#eq:chp-share}
Khi có nhiều chất khí, trước hết hãy cộng các $\sigma N$ của chúng.
:::

::: derivation der:chp-share (Từng lát một) {lean="none: một bước cộng các phần bằng nhau, như trong định luật Beer và Lambert"}
1. Cắt không khí thành những lát phẳng. Một lát có $\Delta N$ phân tử trên mỗi xentimét vuông, và nó mỏng đến mức không cái bóng nào nằm lên cái bóng khác.
2. *Mặt Trời ở ngay trên đỉnh đầu.* Các cái bóng che diện tích $\sigma\,\Delta N$ của một xentimét vuông. Vậy phần ánh sáng này bị nhận, và $\Delta I = -\sigma I\,\Delta N$.
3. *Mặt Trời ở thấp hơn.* Một chùm sáng nghiêng góc $\theta$ đi qua lát ấy trên một đoạn đường dài hơn. Đoạn đường dài hơn theo hệ số $1/\cos\theta$, và số phân tử trên đó cũng vậy: $\Delta I = -\sigma I\,\Delta N/\cos\theta$.
4. Ánh sáng giảm đi cùng một phần cho những bước bằng nhau của $N$. Một đại lượng như thế là một hàm mũ. Hãy bắt đầu với $I_0$ ở nơi $N = 0$, và ta có @eq:chp-share.

*Một phép thử.* Với $\theta = 0$ và một chất khí, đó là @eq:wlt-cross-section, với $N = nl$.
:::

Có ba điều trong hàng chữ nhỏ. Định luật cần ánh sáng *một* màu. Nó chỉ tính ánh sáng *bị nhận*, chứ không tính ánh sáng bị không khí hắt sang bên. Và nó coi Trái Đất là phẳng, điều này đủ tốt cho đến khi Mặt Trời chỉ còn cao hơn chân trời chừng 15°.

## Màu nào cũng có tầng dừng {#sec:chp-floor}

Một màu bị nhận ở đâu? Không phải ở một độ cao duy nhất, nhưng có một độ cao là cái tên tốt cho nó. Đó là nơi số mũ bằng 1. Ở đó còn lại $1/\mathrm{e}$, tức là 37 phần trăm, và 63 phần trăm đã mất. Chúng ta gọi đó là *tầng dừng* của màu này. Muốn tìm tầng dừng, hãy tính $N = 1/\sigma$ và tra xem ở độ cao nào có bấy nhiêu phân tử đứng phía trên bạn.

Hãy làm một lần cho 300 nm. Cái bóng là $3{,}80\times 10^{-19}$ cm², nên $1/\sigma = 2{,}63\times 10^{18}$. Trong bảng lượng ozone ở phía trên mỗi độ cao, số này nằm giữa 25 km, với $3{,}46\times 10^{18}$, và 30 km, với $1{,}74\times 10^{18}$. Tầng dừng ở 27 km.

::: figure fig:chp-floor-by-floor {fig=p9-12-floor-by-floor width=1 interactive=floor-by-floor}
Phần ánh sáng theo độ cao, cho năm màu. Đường nét đứt ở 37 phần trăm, và chỗ một đường cong cắt nó là tầng dừng của màu ấy. Trên trang web, bạn chọn màu và lượng ozone. Tính với ozone của một ngày trung bình, Mặt Trời ở ngay trên đỉnh đầu, không có tán xạ.
:::

| Bước sóng tính bằng nm | Cái bóng của một phân tử ozone tính bằng cm² | $\sigma N$ ở mặt đất | Tầng dừng tính bằng km | Phần đến được mặt đất |
| ---: | ---: | ---: | ---: | ---: |
| 250 | $1{,}10\times 10^{-17}$ | 103 | 45 | $10^{-45}$ |
| 280 | $3{,}92\times 10^{-18}$ | 37 | 41 | $10^{-16}$ |
| 290 | $1{,}38\times 10^{-18}$ | 12,9 | 35 | $2{,}6\times 10^{-6}$ |
| 300 | $3{,}80\times 10^{-19}$ | 3,55 | 27 | 0,029 |
| 305 | $1{,}94\times 10^{-19}$ | 1,81 | 21 | 0,16 |
| 310 | $9{,}93\times 10^{-20}$ | 0,93 | không có | 0,40 |
| 320 | $2{,}49\times 10^{-20}$ | 0,23 | không có | 0,79 |
| 330 | $6{,}17\times 10^{-21}$ | 0,06 | không có | 0,94 |

: Ozone và ánh sáng. Các cái bóng được đọc giữa các dải của bảng trong [@wmo1985], mỗi dải rộng khoảng 5 nm.

*Hãy đọc hàng đầu hai lần.* Một phần $10^{-45}$ là trò đùa của số học. Trong cả một năm không có lấy một photon 250 nm xuống đến một cánh đồng. Bây giờ hãy đọc các hàng cuối. Một màu có $\sigma N$ dưới 1 thì không có tầng dừng nào trong không khí. Mặt đất là tầng dừng của nó.

::: figure fig:chp-cross-section {fig=p9-12-cross-section-of-ozone width=1}
Cái bóng của một phân tử ozone và của một phân tử oxygen theo bước sóng. Một bậc của thang là một hệ số mười. Oxygen có cái bóng tí hon, nhưng số phân tử oxygen nhiều gấp nửa triệu lần. Giá trị trung bình đo được của các dải [@wmo1985].
:::

Từ 255 đến 330 nm, cái bóng của ozone co lại gần 2000 lần. Đó là toàn bộ bí mật của chỗ cắt sắc nét. Vẫn chất khí ấy và vẫn lượng khí ấy. Chỉ *cái bóng* thay đổi, và nó đứng trong một số mũ.

*Tầng ozone có dày ở nơi nhận nhiều ánh sáng nhất không?* Không, và điều này làm nhiều người ngạc nhiên. Số phân tử ozone trong một xentimét khối nhiều nhất ở 22 km. Ánh sáng 250 nm bị nhận nhiều nhất ở 45 km, nơi ozone chỉ bằng một phần hai mươi. Ở 22 km có thừa ozone mà không còn ánh sáng 250 nm. @fig:chp-most-taken cho thấy hai thứ thay đổi theo hai chiều ngược nhau làm nên một ngọn đồi ở giữa như thế nào, và ở @exr:chp-where-most-is-taken bạn tự suy ra ngọn đồi đứng ở đâu.

::: figure fig:chp-most-taken {fig=p9-12-where-most-is-taken width=1}
Hai bàn tay làm nên một ngọn đồi. Ozone cho mỗi xentimét khối, ánh sáng 280 nm còn lại, và tích của chúng, tức là ánh sáng bị nhận. Mỗi đường cong được vẽ thành phần của giá trị lớn nhất của chính nó. Kết quả tính.
:::

## Khoảng trống giữa hai chất khí {#sec:chp-gap}

Hãy làm như thế với mọi màu từ 176 đến 310 nm, với oxygen và ozone cùng nhau, rồi vẽ tầng dừng theo bước sóng. Bạn được @fig:chp-floors-by-colour.

::: figure fig:chp-floors-by-colour {fig=p9-12-height-of-most-loss width=1}
Tầng dừng của mỗi màu. Đường nét đứt là cho ozone không có oxygen giúp. Trên 309 nm không có tầng dừng. Tính với phần trơn trong sự hấp thụ của oxygen; nhiều dải hẹp của nó ở dưới 200 nm bị bỏ qua, và nếu tính cả chúng thì đường ở đó nằm cao hơn.
:::

Có một chỗ trũng gần 200 nm. Oxygen có cái bóng lớn nhất ở sóng ngắn hơn, ozone ở sóng dài hơn, và ở giữa cả hai đều yếu. Trong chỗ trũng, hai khí chia nhau công việc, và oxygen nhận gần một nửa. Từ 230 nm trở đi ozone làm gần hết. Vì vậy ánh sáng 200 nm xuống đến 30 km, sâu hơn ánh sáng 250 nm 15 km. Điều này giải được câu đố của mục trước: ở 25 km, ánh sáng mạnh còn lại đã đi qua khoảng trống ấy.

Khoảng trống này không phải là một chuyện lạ cho vui. Trong đó có ánh sáng làm vỡ được một CFC. Một khí như thế để mọi ánh sáng yếu hơn đi qua, nên ở mặt đất không có gì xảy ra với nó (@sec:ozn-cfc). Với tiết diện của CFC-11 [@demore1997] và ánh sáng của mình, chúng tôi tính xem nó tồn tại bao lâu trong nắng đầy. Ở 15 km là khoảng bốn năm, ở 25 km là chín ngày, và ở 40 km là chưa đến một ngày. Các photon làm việc này ở quanh 200 nm. Chúng ta trở lại chuyện này ở Mục 5.

## Bớt một phần mười {#sec:chp-a-tenth-less}

Bây giờ là dự đoán ở trang đầu. Một phần mười lượng ozone mất đi, nên $N$ thành $0{,}9\,N$. Điều gì xảy ra với phần còn lại?

$$ \frac{\text{phần lúc sau}}{\text{phần lúc trước}} = \frac{\mathrm{e}^{-\qty{0.9}{}\,\sigma N}}{\mathrm{e}^{-\sigma N}} = \mathrm{e}^{\,\qty{0.1}{}\,\sigma N}. $$ {#eq:chp-tenth}

::: example ex:chp-tenth-less (Ba màu, một lần mất)
Một phần mười lượng ozone mất đi. Ánh sáng ở mặt đất tăng lên bao nhiêu lần ở 290, 305 và 330 nm?

*Đoán trước đã.* Phần lớn mọi người nói "tăng một phần mười". Vài người nói "ở 290 nm thì không gì cả, vì đằng nào nó cũng bị nhận hết".

*Tính.* Các giá trị của $\sigma N$ có trong bảng: 12,9; 1,81 và 0,06.
$$ \mathrm{e}^{\qty{1.29}{}} = \qty{3.6}{}, \qquad \mathrm{e}^{\qty{0.181}{}} = \qty{1.20}{}, \qquad \mathrm{e}^{\qty{0.006}{}} = \qty{1.006}{}. $$

*Điều này có nghĩa là gì.* Ở 305 nm ánh sáng tăng 20 phần trăm, gấp đôi phần ozone mất đi. Ở 330 nm ánh sáng tăng 0,6 phần trăm, và không ai đo được điều này trong một ngày có mây. Ở 290 nm ánh sáng thành gấp 3,6 lần, vậy mà vẫn hầu như chẳng có gì: 9 photon trong một triệu thay vì 3. *Một hệ số lớn của gần như không gì cả thì vẫn gần như không gì cả.* Phần đáng kể là phần ở giữa.
:::

Trong đó có một quy tắc. Với một thay đổi nhỏ, ánh sáng tăng $\sigma N$ phần trăm khi ozone giảm 1 phần trăm. Chính số mũ là cái đòn bẩy:

$$ \frac{\Delta I}{I} = -\frac{\sigma N}{\cos\theta}\cdot\frac{\Delta N}{N}. $$ {#eq:chp-lever}

Ở 305 nm đòn bẩy là 1,8, ở 330 nm là 0,06. Bây giờ bạn thấy vì sao tin tức về ozone chỉ nói đến một dải màu hẹp. Nơi đòn bẩy dài thì không có ánh sáng, và nơi có nhiều ánh sáng thì đòn bẩy ngắn.

## Mặt Trời ở thấp {#sec:chp-low-sun}

Buổi chiều ánh sáng đi vào xiên. Đường đi của nó qua ozone dài hơn theo hệ số $1/\cos\theta$, và hệ số này cũng đứng trong số mũ.

::: figure fig:chp-slant-way {fig=p9-12-slant-way width=1 interactive=slant-way}
Cùng một lớp và hai đường đi qua nó. Khi Mặt Trời cách đỉnh đầu 60°, đường đi dài gấp đôi. Trên trang web, bạn di chuyển Mặt Trời và đọc phần còn lại của ba màu. Tính cho một Trái Đất phẳng.
:::

Ở 60° hệ số là 2. Với số mũ, điều này giống như có gấp đôi ozone. Phần của 305 nm đi từ 0,163 xuống $0{,}163^2 = 0{,}027$. Phần của 330 nm đi từ 0,94 xuống 0,89. Vậy buổi chiều ánh sáng đã mất phần lớn tia tử ngoại sóng ngắn mà vẫn còn gần hết phần kia. Cùng một Mặt Trời là hai ngọn đèn khác nhau lúc giữa trưa và lúc sáu giờ.

*Một con số cần cẩn thận.* Một bách khoa toàn thư nói rằng ở mặt đất ánh sáng 290 nm yếu hơn 350 triệu lần so với ở phía trên không khí [@wikipediaozonelayer2026]. Bảng của chúng tôi cho hệ số 390 000 với Mặt Trời ở ngay trên đỉnh đầu. Có con số nào sai không? Không hề. Trang ấy không nói Mặt Trời ở cao bao nhiêu và có bao nhiêu ozone. Trong bảng của chúng tôi, Mặt Trời ở 49° cho 330 triệu. Khi một con số đứng trong số mũ, một hệ số không kèm góc và lượng ozone thì chỉ là nửa con số.

*Những gì chúng tôi bỏ qua.* Chúng ta chỉ tính ánh sáng *bị nhận*. Không khí còn hắt ánh sáng sang bên, và sóng càng ngắn thì càng hắt mạnh. Đó là ánh sáng Rayleigh, và nó làm bầu trời xanh (@sec:ram-three-fates). Ở 320 nm, khoảng 6 trong 10 photon đổi hướng ít nhất một lần trên đường xuống. Phần lớn chúng vẫn đến mặt đất, từ mọi phía của bầu trời xanh chứ không từ phía Mặt Trời. Vậy ánh sáng thật ở mặt đất hơi yếu hơn trong bảng của chúng ta và đến từ khắp nơi. Đó cũng là lí do vì sao có tia tử ngoại trong bóng râm của một bức tường.

::: check chk:chp-low-sun
@fig:chp-check-low cho thấy phần của một màu ở mặt đất theo góc của Mặt Trời, cho 305 và cho 320 nm.

1. Đường cong nào là của màu nào?
2. Ở góc nào ánh sáng của đường cong dưới giảm xuống còn một phần tư giá trị ở $\theta = 0$?
3. Ozone giảm 5 phần trăm. Với góc nào ánh sáng 305 nm tăng nhiều hơn, 0° hay 60°?
4. Hai giờ trước và hai giờ sau lúc Mặt Trời lên cao nhất, Mặt Trời ở cao như nhau. @eq:chp-share nói gì về hai thời điểm ấy?

::: figure fig:chp-check-low {fig=p9-12-check-low-sun width=1}
Hai màu và góc của Mặt Trời. Tính cho 348 đơn vị Dobson.
:::
:::

Bây giờ bạn nói được ở mỗi tầng có bao nhiêu ánh sáng của mỗi màu. Nhưng ánh sáng chưa phải là hoá học. *Trong một giây ánh sáng ấy làm vỡ bao nhiêu phân tử?*
