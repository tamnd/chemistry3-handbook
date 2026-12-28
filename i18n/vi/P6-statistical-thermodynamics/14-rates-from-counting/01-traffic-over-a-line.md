---
title: Dòng qua một vạch
source: content/P6-statistical-thermodynamics/14-rates-from-counting/01-traffic-over-a-line.md
source_hash: 8c1c8f72
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi nói đến phân tử, hãy đếm người. Chỉ cần một ý: ai ở đủ gần vạch và đi đủ nhanh để qua vạch trong giây tới.

## Đủ gần và đủ nhanh {#sec:top-near-enough}

Một con đường dài 100 m, và cuối đường là một vạch trên mặt đất. Trên đường có ba mươi người. Mười người đi 1 m/s, mười người đi 2 m/s và mười người đi 3 m/s, tất cả đi sang phải và xen lẫn nhau đều đặn. Trong một giây có bao nhiêu người qua vạch?

Hãy xét từng loại một. Trong một giây, người đi 1 m/s chỉ qua vạch khi đang ở trong mét cuối cùng. Trên 100 m có mười người loại ấy, nên trong một mét có 0,1 người. Những người đi 2 m/s qua vạch từ *hai* mét cuối, và ở đó có 0,2 người. Những người đi nhanh cho 0,3. Cộng lại, mỗi giây có 0,6 người qua vạch, tức 36 người trong một phút (@fig:top-near-enough).

::: figure fig:top-near-enough {fig=p6-14-traffic-over-a-line width=1}
Ai qua vạch trong giây tới? Mỗi loại có một dải riêng trước vạch, dài bằng tốc độ của loại ấy. Dải của những người đi nhanh dài nhất, nên trong số họ có nhiều người qua vạch hơn.
:::

Vậy với mỗi loại, dòng bằng *độ đông* nhân với *tốc độ*. Độ đông là số người trên một mét. Quy tắc này có một điều bất ngờ nho nhỏ. Những người đi nhanh là một phần ba số người trên đường. Nhưng trong số những người qua vạch, họ là một nửa. Ở một vạch, bạn không gặp đám đông như bình thường. Bạn gặp những người đi nhanh quá thường xuyên.

::: figure fig:top-count-crossings {fig=p6-14-count-the-crossings width=1 interactive=count-the-crossings}
Các điểm chuyển động sang hai phía với tốc độ ngẫu nhiên, và một vạch. Trong hình động, bạn chọn độ đông và độ ấm, rồi đếm số lần qua vạch sang phải. Các tốc độ ngẫu nhiên có một số khởi đầu cố định.
:::

## Chất khí ở một bức tường {#sec:top-at-a-wall}

Trong một chất khí, một nửa số phân tử bay sang trái, và các tốc độ trải ra theo một đường cong hình chuông. Theo một chiều, phần của các tốc độ nằm giữa $v$ và $v + \mathrm{d}v$ là (@law:bol-ratio, với năng lượng $\tfrac12mv^2$)

$$ \sqrt{\frac{m}{2\pi kT}}\;\mathrm{e}^{-mv^2/(2kT)}\,\mathrm{d}v. $$

Mỗi tốc độ hướng sang phải cho độ đông nhân với tốc độ. Hãy cộng tất cả lại.

::: law law:top-flux (Dòng của một chất khí) {lean="none: một tích phân trên đường cong hình chuông của các tốc độ, làm trong phép dẫn"}
Một chất khí có $\rho$ phân tử trong một đơn vị thể tích, với khối lượng $m$ và ở nhiệt độ $T$. Qua một đơn vị diện tích, về một phía và trong một đơn vị thời gian, có

$$ \Phi = \rho\,\sqrt{\frac{kT}{2\pi m}} $$ {#eq:top-flux}

phân tử đi qua.
:::

::: derivation der:top-flux (Độ đông nhân với tốc độ, cộng trên đường cong hình chuông) {lean="none: một tích phân có công thức đã biết"}
1. Những phân tử có tốc độ $v$ sang phải đi qua từ một lớp dày bằng $v$ nhân với một giây. Vậy phần đóng góp của chúng là $\rho\,v$ nhân với phần của chúng trong đám đông.
2. Chỉ tính các tốc độ sang phải, từ 0 trở lên:
$$ \Phi = \rho\,\sqrt{\frac{m}{2\pi kT}}\int_0^\infty v\,\mathrm{e}^{-mv^2/(2kT)}\,\mathrm{d}v. $$
3. Độ dốc của $-\tfrac{kT}{m}\,\mathrm{e}^{-mv^2/(2kT)}$ là $v\,\mathrm{e}^{-mv^2/(2kT)}$. Vậy tích phân bằng $kT/m$.
4. Căn bậc hai và $kT/m$ gộp lại cho $\sqrt{kT/(2\pi m)}$.
:::

::: example ex:top-nitrogen-wall (Nitơ trên một xentimét vuông)
Các phân tử nitơ đập vào 1 cm² của một bức tường bao nhiêu lần trong một giây, ở 25 °C và 1 bar?

Độ đông là $\rho = p/(kT) = \qty{2.43e25}{1/m^3}$. Một phân tử có khối lượng $m = \qty{4.65e-26}{kg}$. Khi đó

$$ \sqrt{\frac{kT}{2\pi m}} = \sqrt{\frac{\qty{4.116e-21}{J}}{2\pi\times\qty{4.65e-26}{kg}}} = \qty{119}{m/s}. $$

Dòng là $2{,}43\times10^{25}\times119 = 2{,}9\times10^{27}$ cho một mét vuông và một giây. Với 1 cm², nó là $2{,}9\times10^{23}$.

*Nhìn lại.* Đó là khoảng nửa mol trong mỗi giây, trên một diện tích bằng cái móng tay. Con số 119 m/s là một phần tư tốc độ trung bình, 475 m/s. Mất một nửa vì một nửa số phân tử bay ra xa bức tường. Mất thêm một nửa nữa vì phần lớn số còn lại bay tới theo đường xiên.
:::

Tốc độ của những phân tử tới nơi không giống tốc độ của chất khí. @fig:top-speed-at-line cho thấy cả hai. Không ai có tốc độ bằng không mà tới nơi được.

::: figure fig:top-speed-at-line {fig=p6-14-speed-at-the-line width=1}
Các tốc độ hướng về bức tường của nitơ ở 25 °C. Đường gạch: những phân tử trong chất khí bay sang phải. Đường liền: những phân tử qua vạch trong một giây. Mỗi đường cong có diện tích bằng một. Do chúng tôi tính.
:::

## Mỗi h một trạng thái {#sec:top-one-state}

@eq:top-flux vẫn còn một khối lượng ở trong. Bây giờ hãy đếm trạng thái thay cho phân tử, và khối lượng sẽ biến mất.

Chương 4 đã tìm ra $q = L/\Lambda$ cho một nguyên tử bay dọc một chiều dài $L$ (@law:mon-q). Đằng sau con số này có một hình vẽ. Hãy làm một tờ giấy với vị trí $x$ hướng sang phải và động lượng $p = mv$ hướng lên trên (@fig:top-one-state). Mảnh giấy thuộc về một trạng thái lớn bao nhiêu?

Trạng thái mang số $j$ của một cái hộp là một sóng chạy qua chạy lại, với động lượng $+jh/(2L)$ và $-jh/(2L)$. Vậy các trạng thái cho đến số $j$ phủ kín tờ giấy từ động lượng thấp nhất đến động lượng cao nhất trong hai số ấy. Đó là một hình chữ nhật rộng $L$ và cao $jh/L$. Diện tích của nó là $jh$, và nó chứa $j$ trạng thái. *Mỗi trạng thái có một mảnh diện tích $h$.* Trong câu này không có khối lượng, cũng không có chiều dài.

::: figure fig:top-one-state {fig=p6-14-one-state-of-size-h width=1}
Vị trí sang phải, động lượng lên trên. Mỗi viên gạch có diện tích $h$ và là một trạng thái. Trái, một nguyên tử nặng: chậm, và có nhiều động lượng nằm dưới $kT$. Phải, một nguyên tử nhẹ: nhanh, và có ít. Dải trước vạch là những gì qua vạch trong một khoảng thời gian cho trước. Trong hai dải, số viên gạch bằng nhau.
:::

Bây giờ hãy để tờ giấy chuyển động. Các nguyên tử có động lượng $p$ đi sang phải với tốc độ $v = p/m$. Trong thời gian $t$, một dải dài $vt$ qua vạch. Hãy nhìn một lớp mỏng của dải ấy, giữa $p$ và $p + \mathrm{d}p$. Diện tích của nó là $v\,t\,\mathrm{d}p$. Và đây là món quà. Năng lượng là $\varepsilon = p^2/(2m)$, nên một bước nhỏ của động lượng làm nó đổi đi $\mathrm{d}\varepsilon = (p/m)\,\mathrm{d}p = v\,\mathrm{d}p$. Diện tích của dải là $t\,\mathrm{d}\varepsilon$.

Vậy trong thời gian $t$ có $t\,\mathrm{d}\varepsilon/h$ trạng thái đi qua. Nguyên tử nặng thì chậm, nhưng các trạng thái của nó nằm sát nhau hơn. Nguyên tử nhẹ thì nhanh, còn các trạng thái của nó nằm xa nhau. Hai điều ấy triệt tiêu nhau, đến tận chữ số cuối cùng.

::: example ex:top-two-atoms (Hydrogen và iodine ở cùng một vạch)
Một nguyên tử hydrogen và một nguyên tử iodine bay dọc một đường thẳng ở 25 °C, mỗi nguyên tử có năng lượng $1\,kT$. Trong một picogiây, bao nhiêu trạng thái đi qua, trong một lớp năng lượng dày $0{,}1\,kT$?

| | Hydrogen | Iodine (iot) |
| --- | ---: | ---: |
| tốc độ $v$ ở $1\,kT$, m/s | 2218 | 198 |
| đường đi trong 1 ps, nm | 2,218 | 0,198 |
| $\mathrm{d}p = 0{,}1\,kT/v$, kg m/s | $1{,}86\times10^{-25}$ | $2{,}08\times10^{-24}$ |
| diện tích của dải, J s | $4{,}12\times10^{-34}$ | $4{,}12\times10^{-34}$ |
| số trạng thái, diện tích chia cho $h$ | 0,62 | 0,62 |

*Nhìn lại.* So với hydrogen, iodine có tốc độ nhỏ hơn 11 lần và số động lượng nhiều gấp 11 lần. Cái tích không biết đó là nguyên tử nào.
:::

## Con số không thuộc về ai {#sec:top-kt-over-h}

Còn một câu hỏi: trong các trạng thái đi qua, bao nhiêu trạng thái có mang một nguyên tử? Khi cân bằng, đó là thừa số Boltzmann. Gọi $p_0$ là số nguyên tử trung bình trong một trạng thái ở vạch, khi năng lượng dọc theo con đường bằng không. Khi đó một trạng thái có năng lượng $\varepsilon$ mang $p_0\,\mathrm{e}^{-\varepsilon/(kT)}$ nguyên tử.

::: derivation der:top-kt-over-h (kT/h từ đâu mà ra) {lean="none: một phép đếm các trạng thái cỡ h và một tích phân của thừa số Boltzmann"}
1. Trong thời gian $t$, một lớp dày $\mathrm{d}\varepsilon$ đưa $t\,\mathrm{d}\varepsilon/h$ trạng thái qua vạch.
2. Mỗi trạng thái ấy mang $p_0\,\mathrm{e}^{-\varepsilon/(kT)}$ nguyên tử.
3. Hãy cộng mọi lớp từ $\varepsilon = 0$ trở lên. Diện tích dưới đường $\mathrm{e}^{-\varepsilon/(kT)}$ là $kT$. Trong một đơn vị thời gian,
$$ \text{dòng} = p_0\,\frac{kT}{h}. $$ {#eq:top-kt-over-h}
:::

Ở 25 °C, con số này là $kT/h = 6{,}2\times10^{12}$ trong một giây. Nó đúng cho hydrogen, cho iodine và cho một protein. Trong nó không có chất nào, vì khối lượng có mặt ở hai chỗ và đã triệt tiêu.

::: figure fig:top-where-from {fig=p6-14-where-kt-over-h-comes-from width=1}
Phép dẫn trong bốn dòng. Ở mỗi dòng, bạn thấy cái gì được đếm, và khối lượng cùng chiều dài mất đi ở đâu.
:::

Bạn đã gặp $kT/h$ ở P4: nó là mảnh còn lại khi một đoạn ngắn ở trên đỉnh triệt tiêu (@der:pas-count-at-the-top). Hai con đường phải cho cùng một kết quả, và bạn kiểm tra được. Một đường thẳng có $\rho$ nguyên tử trên một đơn vị chiều dài thì có $p_0 = \rho\Lambda$ nguyên tử trong một trạng thái. Hãy đặt số này vào @eq:top-kt-over-h:

$$ \rho\,\Lambda\,\frac{kT}{h} = \rho\,\frac{h}{\sqrt{2\pi mkT}}\,\frac{kT}{h} = \rho\,\sqrt{\frac{kT}{2\pi m}}. $$

Đây lại là @eq:top-flux, cho một đường thẳng thay cho một diện tích.

::: example ex:top-kt-over-h (Một lượt dài bao lâu?)
Ở 298,15 K, $kT/h$ bằng bao nhiêu, và nếu coi là một thời gian thì nó có nghĩa gì?

$$ \frac{kT}{h} = \frac{\qty{1.380649e-23}{J/K}\times\qty{298.15}{K}}{\qty{6.62607e-34}{J.s}} = \qty{6.21e12}{1/s}. $$

Lật ngược lại, nó là 0,16 ps. Nếu một trạng thái ở vạch lúc nào cũng có một nguyên tử, thì cứ 0,16 ps lại có một nguyên tử qua vạch.

*Nhìn lại.* Con số này chỉ tăng cùng nhịp với $T$. Từ 25 đến 35 °C nó tăng 3 %. Vậy nó không thể là lí do khiến các phản ứng chạy nhanh gấp đôi vào một ngày ấm.
:::

::: check chk:top-heavier-walker
@fig:top-heavier-walker vẽ hai hàng nguyên tử có cùng độ đông: trên mỗi nanômét có số nguyên tử như nhau. Các nguyên tử của hàng bên phải nặng gấp bốn lần. *(a)* So với nhau, hai dòng ra sao? *(b)* Bây giờ các *trạng thái* ở vạch được lấp đầy như nhau trong cả hai hàng. Lúc này hai dòng so với nhau ra sao? *(c)* Câu hỏi nào trong hai câu ấy thuộc về một phản ứng, ở đó đỉnh cân bằng với thung lũng?
:::

::: figure fig:top-heavier-walker {fig=p6-14-check-heavier-walker width=1}
Dành cho câu hỏi tự kiểm tra. Cùng độ đông, và khối lượng gấp bốn ở bên phải.
:::

Vậy một vạch là một cửa quay không bao giờ đổi tốc độ. Điều khác nhau từ phản ứng này sang phản ứng khác là các trạng thái ở vạch đầy đến đâu. Để tìm ra điều đó, chúng ta chỉ cần làm việc mà tập sách này vẫn làm từ đầu đến giờ.
