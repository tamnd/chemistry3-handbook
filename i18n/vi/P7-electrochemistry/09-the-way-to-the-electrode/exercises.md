---
title: Bài tập
source: content/P7-electrochemistry/09-the-way-to-the-electrode/exercises.md
source_hash: b12fd2ac
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $F = \qty{96485}{C/mol}$ và $RT/F = \qty{25.7}{mV}$ ở 25 °C. Một mmol/L là một mol/m³. "Chất phản ứng của chúng ta" là chất ở @sec:way-current-falls: một electron, 1 mmol/L, $D = \qty{7e-10}{m^2/s}$. Mọi dung dịch ở đây đều là dung dịch trên giấy.

## Bài ngắn {#sec:way-short-ones}

::: exercise exr:way-four-seconds {level=1 kind=computation}
Một tấm kim loại trong chất lỏng đứng yên cho 144 µA một giây sau bước nhảy điện áp. Sau 4 s, sau 9 s và sau 0,25 s thì dòng điện là bao nhiêu? Bài này không cần $D$, cũng không cần nồng độ.
:::

::: exercise exr:way-layer-of-an-hour {level=1 kind=computation}
Sau một giờ, lớp khuếch tán của chất phản ứng của chúng ta dày bao nhiêu? Mật độ dòng điện khi ấy là bao nhiêu? Hãy nói vì sao khó mà thấy được điều này trong một cái cốc thật.
:::

::: exercise exr:way-limit-from-a-layer {level=1 kind=computation}
Mỗi ion đồng nhận hai electron. Một dung dịch có 20 mmol/L ion đồng, nhiều muối thêm vào, và $D = \qty{7.1e-10}{m^2/s}$ (giá trị làm tròn). Lớp đứng yên dày 0,20 mm. Mật độ dòng giới hạn là bao nhiêu mA/cm²? Và là bao nhiêu khi một máy bơm làm cho lớp ấy mỏng còn 0,020 mm?
:::

::: exercise exr:way-two-speeds {level=1 kind=computation}
Một cái đĩa có dòng giới hạn 0,42 mA ở 600 vòng mỗi phút. (a) Bạn dự đoán bao nhiêu ở 2400 vòng? (b) Ở tốc độ nào thì được 0,63 mA? (c) Từ 600 đến 2400 vòng, lớp đứng yên thay đổi bao nhiêu lần?
:::

## Mỗi bài hai ý {#sec:way-two-ideas}

::: exercise exr:way-d-from-a-line {level=2 kind=data}
Các số đọc tự đặt ra, có lệch nhau chút ít. Một tấm 0,50 cm² nằm trong chất lỏng đứng yên có nhiều muối thêm vào; mỗi hạt của chất phản ứng cho một electron, và nồng độ là 2,0 mmol/L.

| thời gian, s | 1,0 | 2,0 | 4,0 | 9,0 | 16 |
| --- | --- | --- | --- | --- | --- |
| dòng điện, µA | 152 | 108 | 75 | 51 | 38 |

Hãy tính $I\sqrt t$ cho mỗi số đọc. Định luật Cottrell có tả đúng các số này không? Hãy tìm $D$. Một người bạn dùng tấm kim loại lớn hơn 5 phần trăm so với điều anh ấy nghĩ. Giá trị $D$ của anh ấy sai bao nhiêu, và lệch về phía nào?
:::

::: exercise exr:way-feels-its-edge {level=2 kind=estimation}
Một cái đĩa bán kính 25 µm nằm trong một bức tường cách điện. Sau bước nhảy, dòng điện lúc đầu theo định luật Cottrell, về sau thì bằng $4zFDc^*r$. (a) Với chất phản ứng của chúng ta, hai giá trị ấy bằng nhau lúc nào? (b) Với một cái đĩa bán kính 1 mm thì mất bao lâu? (c) Bạn muốn thử quy luật căn bậc hai của thời gian trên một khoảng gấp mười lần, bắt đầu từ 0,1 s. Bạn chọn đĩa nào trong hai đĩa?
:::

::: exercise exr:way-warm-oxygen {level=2 kind=computation}
Nước tiếp xúc với không khí chứa 12,77 mg/L oxygen ở 5 °C, 8,26 mg/L ở 25 °C và 6,95 mg/L ở 35 °C [@usgs2011]. Oxygen có $D = \qty{2.1e-9}{m^2/s}$ ở 25 °C. Hãy lấy 1,15 và 2,69 × 10⁻⁹ m²/s ở 5 và 35 °C; chúng tôi tính hai số này từ độ nhớt của nước. (a) Hãy tính mật độ dòng giới hạn của oxygen qua 0,50 mm nước đứng yên ở ba nhiệt độ. (b) Nước ấm chứa ít oxygen hơn hẳn. Nếu việc tự đi của oxygen quyết định, vì sao sắt trong nước ấm không gỉ chậm hơn? (c) Điều gì có thể xảy ra trong một cái nồi để hở, đun nóng đến 90 °C?
:::

::: exercise exr:way-which-part-is-slow {level=2 kind=computation}
**Phần nào chậm?** Chất phản ứng của chúng ta phản ứng trên một cái đĩa với $j_\mathrm{k} = \qty{0.50}{mA/cm^2}$. Mật độ dòng giới hạn là 0,311 mA/cm² ở 400 vòng và 0,622 mA/cm² ở 1600 vòng mỗi phút. (a) Hãy tính mật độ dòng điện ở cả hai tốc độ. Nó tăng bao nhiêu lần? (b) Bạn tăng điện áp thêm 0,1 V, và $j_\mathrm{k}$ lớn gấp 7,0 lần. Hãy tính lại cả hai. (c) Trong bốn trường hợp, ở trường hợp nào thì đường đi là lần đợi dài hơn? (d) Với trường hợp yếu nhất trong bốn, bạn sẽ thay đổi điện áp hay tốc độ để được lợi nhiều nhất?
:::

::: exercise exr:way-profile-and-current {level=2 kind=data views=true}
Dùng @fig:way-profiles-of-a-minute. (a) Hãy vẽ tiếp tuyến ở kim loại cho đường của 1 s và của 16 s, rồi đọc xem chúng đạt nồng độ đầy đủ ở đâu. (b) Hãy đổi cả hai ra mật độ dòng điện. (c) Không dùng công thức mới, hãy phác dòng điện theo thời gian từ 1 đến 64 s qua hai điểm của bạn và hai điểm nữa. (d) Một đường khác vẽ vào cùng hình ấy có tiếp tuyến đạt nồng độ đầy đủ ở 235 µm. Đó là lúc nào?
:::

::: exercise exr:way-where-are-the-volts {level=2 kind=computation}
**Các vôn nằm ở đâu?** Bạc bám lên kim loại từ 10 mmol/L silver nitrate trong 0,10 mol/L potassium nitrate ở 25 °C. Lớp đứng yên dày 50 µm, và $D$ của ion bạc là $\qty{1.69e-9}{m^2/s}$. Việc bước qua nhanh đến mức bạn có thể quên nó đi. Chất lỏng có độ dẫn điện 1,45 S/m. (a) Mật độ dòng giới hạn lớn bao nhiêu? (b) Mật độ dòng điện đang là 3,0 mA/cm². Sự thiếu hụt bạc ở kim loại tốn bao nhiêu milivôn? (c) Điện cực so sánh đứng cách đó 1,0 cm. Chất lỏng lấy mất bao nhiêu milivôn? (d) Bạn tăng gấp đôi lượng muối thêm vào. Số nào trong hai số thay đổi, và thay đổi thế nào?
:::

## Bài dài {#sec:way-longer-ones}

::: exercise exr:way-no-extra-salt {level=3 kind=derivation}
Một dung dịch loãng chỉ có silver nitrate. Ion bạc đi đến kim loại và bám lên đó. Nitrate không phản ứng. Ở trạng thái dừng, tính trung bình thì nitrate đứng yên, nên phần tự đi và phần bị kéo của nó triệt tiêu nhau. (a) Hãy viết điều này bằng @eq:way-three-ways và tìm điện trường từ độ dốc của nồng độ. Dùng $u = DF/RT$ (@der:mob-einstein). (b) Ở mỗi chỗ có bao nhiêu bạc thì có bấy nhiêu nitrate. Hãy đặt điện trường vào dòng hạt của bạc. (c) Dòng giới hạn lớn bao nhiêu so với khi có nhiều muối thêm vào? (d) Hãy nói bằng lời: thừa số ấy từ đâu ra?
:::

::: exercise exr:way-step-back {level=3 kind=derivation}
Một bước nhảy đưa nồng độ ở kim loại từ $c^*$ xuống 0. Ở thời điểm $t_\mathrm{r}$, bước nhảy thứ hai đưa nó trở lại $c^*$: những gì đã sinh ra ở kim loại bây giờ phản ứng ngược lại. Định luật thứ hai là tuyến tính, nên có thể cộng các nghiệm. (a) Hãy viết bước thứ hai như một vùng vơi mới bắt đầu ở $t_\mathrm{r}$, mang dấu ngược lại. Hãy chứng tỏ rằng với $t > t_\mathrm{r}$
$$ j = zFc^*\sqrt{\frac D\pi}\Bigl(\frac{1}{\sqrt t} - \frac{1}{\sqrt{t - t_\mathrm{r}}}\Bigr). $$
(b) Hãy tính $j$ ở $2t_\mathrm{r}$, chia cho dòng điện ngay trước bước thứ hai. (c) Một phần của những gì sinh ra đã đi mất. Đến $2t_\mathrm{r}$, phần nào của điện tích trong bước thứ nhất đã trở về? (d) Tỉ số ở (b) đo được là −0,10. Chuyện gì có thể đã xảy ra với sản phẩm?
:::

::: exercise exr:way-foil-with-two-sides {level=3 kind=derivation}
Một lá kim loại có bề dày $L$. Ở $x = 0$ nó cho hydrogen đi, nên nồng độ ở đó bằng 0. Qua mặt sau, ở $x = L$, không gì đi được. (a) Hãy đặt sau lá kim loại một ảnh gương của nó, để có một tấm từ 0 đến $2L$ với nồng độ 0 ở cả hai mặt. Vì sao không có gì đi qua chính giữa? (b) Một vùng vơi riêng lẻ từ một mặt có độ dốc $c^*/\sqrt{\pi Dt}$ ở chính mặt ấy. Vùng vơi từ mặt ở $2L$ cũng lan tới $x = 0$, và ở đó phải sửa nó bằng một vùng vơi nữa từ $-2L$, rồi cứ thế tiếp tục. Hãy chứng tỏ rằng lần sửa đầu tiên cho
$$ j \approx zFc^*\sqrt{\frac{D}{\pi t}}\,\bigl(1 - 2\,\mathrm{e}^{-L^2/Dt}\bigr). $$
(c) Khi nào thì thiếu một phần trăm? (d) Hãy tìm thời gian ấy cho $L = 55$ µm và 25 µm với $D = \qty{2.3e-11}{m^2/s}$. So với @fig:way-slope-at-each-time.
:::

::: exercise exr:way-error-of-the-grid {level=3 kind=derivation}
Trong một bước, phần $\lambda$ của mỗi hộp nhảy sang trái, một phần bằng thế nhảy sang phải, còn lại đứng yên. (a) Hãy viết quy tắc cho lượng mới. Với $\lambda$ nào thì đó là quy tắc lấy trung bình, và $\lambda$ viết theo $D$, $\tau$ và $h$ thì thế nào? (b) Hãy thử một đường răng cưa: các hộp là $1, -1, 1, -1$ và cứ thế. Một bước biến nó thành gì? (c) Với $\lambda$ nào thì đường răng cưa lớn lên? (d) Hãy giải thích các số 0, 1, −1, 3, −6 của bài thực hành trên giấy, và sự đung đưa của các tỉ số ở $\lambda = \tfrac12$. (e) Bạn làm các hộp hẹp đi ba lần để thấy rõ hơn. Với cùng một khoảng thời gian, bạn cần số bước ít nhất là gấp mấy lần?
:::

::: exercise exr:way-ball-in-time {level=3 kind=derivation}
Bây giờ là định luật đầy đủ cho một quả cầu bán kính $r_0$. (a) Hãy đếm trên các lớp vỏ như trong @der:way-sphere, và chứng tỏ rằng
$$ \frac{\partial c}{\partial t} = \frac{D}{r^2}\,\frac{\partial}{\partial r}\Bigl(r^2\,\frac{\partial c}{\partial r}\Bigr). $$
(b) Đặt $w = r\,(c^* - c)$ và chứng tỏ rằng $w$ tuân theo định luật thứ hai của một tấm phẳng. (c) $w$ có giá trị nào ở quả cầu, và giá trị nào ở xa? Hãy lấy nghiệm từ @der:way-profile. (d) Hãy tìm độ dốc của $c$ ở quả cầu và suy ra @eq:way-sphere. (e) Một quả cầu bán kính 5 µm ăn oxygen: sau bao lâu thì phần dừng lớn gấp chín lần phần kia, với $D = \qty{2.1e-9}{m^2/s}$?
:::
