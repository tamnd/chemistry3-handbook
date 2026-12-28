---
title: Vài electron và chỗ của chúng
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/02-a-few-electrons-and-their-places.md
source_hash: 860d724e
translator: agent:vi-2026-12
reviewed_by: ""
---

Silicon có một vùng đầy và một vùng cấm 1,12 eV. Theo mục trước thì nó phải im lặng, và gần nhiệt độ thấp nhất thì đúng là vậy. Nhưng bạn không sống ở đó. Ở 300 K các nguyên tử rung, và thỉnh thoảng có một cái rung đủ mạnh để nâng một electron qua vùng cấm.

## Một cặp, không phải một {#sec:mse-pairs}

Electron ấy để lại cái gì? Một chỗ trống trong một vùng vốn đầy. Vậy là có *hai* điều thay đổi (@fig:mse-pair). Ở trên, một electron có cả một đại dương chỗ trống. Ở dưới, một đám đông electron có được một chỗ trống, và bây giờ đám đông ấy cũng dời đi được.

::: figure fig:mse-pair {fig=m2-08-one-pair-is-made width=1}
Nhiệt nâng một electron qua vùng cấm. Bây giờ có hai thứ di chuyển được: electron ở trên và chỗ trống ở dưới.
:::

Hãy nghĩ đến một hàng ghế kín người trong rạp chiếu phim, với một ghế trống ở đầu bên trái. Người ngồi cạnh dọn sang. Bây giờ ghế của *người ấy* trống, và người kế tiếp dọn sang. Mỗi người dời một ghế về bên trái. Còn chiếc ghế trống đã đi hết cả hàng sang bên phải (@fig:mse-hole).

::: figure fig:mse-hole {fig=m2-08-hole-walks-the-other-way width=1 interactive=hole-walks-the-other-way}
Tám chỗ và bảy electron. Các electron bước sang trái, và chỗ trống đi sang phải. Trong hình động, bạn tự làm từng bước.
:::

Bạn có thể theo dõi mọi electron của hàng. Theo dõi chỗ trống thì nhanh hơn nhiều. Chỗ trống đi ngược chiều các electron, nên nó dời đi như một điện tích dương. Cách nhìn này hữu ích đến mức chỗ trống có tên riêng.

::: definition def:mse-electron-hole (Lỗ trống) {concept=electron-hole lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Lỗ trống** là một chỗ còn trống trong một vùng gần đầy. Trong dòng điện, nó dời đi như một hạt mang điện tích $+e$. Nó không phải là một hạt mà bạn lấy ra khỏi tinh thể được, và cũng không phải là một nguyên tử bị thiếu.
:::

Electron trong vùng dẫn và lỗ trống trong vùng hoá trị gọi chung là *hạt tải điện*, vì chúng chở dòng điện. Sách tiếng Anh thường chỉ viết "hole", và đó cũng là từ họ dùng cho chỗ nằm giữa các quả bóng ở Chương 4. Tiếng Việt may hơn: ở đây là lỗ trống, còn ở kia là hốc.

## Vì sao có một nửa {#sec:mse-why-half}

Có bao nhiêu cặp? Giá của một cặp là cả vùng cấm, $E_\mathrm{g}$. Theo quy tắc Boltzmann (@eq:cha-boltzmann), bạn sẽ viết thừa số $\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. Viết vậy là sai một số 2 trong số mũ, mà với những số mũ này thì số 2 không phải chuyện nhỏ.

::: derivation der:mse-half (Số 2 từ đâu ra) {lean="none: lập luận bằng sự cân bằng của hai tốc độ, một mô hình chứ không phải một định lí"}
Lúc nào cũng có cặp sinh ra, và lúc nào cũng có cặp mất đi (@fig:mse-why-two).

*Sinh ra.* Một cú nhảy làm ra một cặp và tốn cả vùng cấm. Vậy các cặp sinh ra với tốc độ
$$ r_\text{sinh} = a\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}. $$

*Mất đi.* Một electron rơi trở lại khi nó gặp một lỗ trống. Với $n$ electron và $p$ lỗ trống trong mỗi xentimét khối, tốc độ của những lần gặp ấy là
$$ r_\text{mất} = b\,n\,p. $$

*Cân bằng.* Khi không còn gì thay đổi, hai tốc độ bằng nhau, nên $np = (a/b)\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. Trong một tinh thể tinh khiết, mỗi electron ở trên đã để lại một chỗ trống ở dưới, nên $p = n$ và $np = n^2$. Lấy căn bậc hai:
$$ n \propto \mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}. $$ {#eq:mse-carriers}

*Nhìn lại.* Số 2 có mặt vì trả giá *một* lần thì được *hai* hạt tải điện. Các thừa số $a$ và $b$ cũng thay đổi theo nhiệt độ, nhưng chậm, và chúng ta bỏ qua chúng.
:::

::: figure fig:mse-why-two {fig=m2-08-why-the-two width=1}
Để làm ra một cặp cần một cú nhảy qua cả vùng cấm. Để mất đi, hai bên phải tìm thấy nhau.
:::

Bạn đã gặp loại căn này trong hoá học. Khi một acid yếu tách thành hai mảnh, căn của một hằng số xuất hiện vì cùng lí do ấy: một thứ mất đi và hai thứ đến.

::: example ex:mse-factor-at-room (Ba viên đá ở 300 K)
*Với germanium (0,665 eV), silicon (1,12 eV) và kim cương (5,47 eV), thừa số $\mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}$ nhỏ đến đâu?*

*Đo vùng cấm bằng đơn vị $2k_\mathrm{B}T$.* Ở 300 K, đơn vị này là $2 \times 0{,}02585 = 0{,}0517$ eV. Germanium có 12,9 đơn vị, silicon 21,7 và kim cương 105,8.

*Lấy hàm mũ.* Được $2{,}6 \times 10^{-6}$, $3{,}9 \times 10^{-10}$ và $1{,}1 \times 10^{-46}$.

*So với một phép đếm.* Ở 300 K, một xentimét khối silicon có khoảng $10^{10}$ electron trong vùng dẫn [@wikipediachargecarrierdensity2026; @wikipediadoping2026]. Nó cũng có $5 \times 10^{22}$ nguyên tử, vậy cứ năm triệu triệu nguyên tử mới có một electron như thế. Thừa số ấy đếm các chỗ ở gần mép vùng, và $10^{10}/(3{,}9 \times 10^{-10})$ cho biết có $2{,}6 \times 10^{19}$ chỗ như vậy.

*Nhìn lại.* Hãy lấy cùng số chỗ ấy cho kim cương. Khi đó muốn có một electron thì cần $1/(2{,}6 \times 10^{19} \times 1{,}1 \times 10^{-46}) = 3{,}5 \times 10^{26}$ xentimét khối. Đó là một viên kim cương có thể tích bằng một phần ba Trái Đất. Dòng điện nhỏ mà kim cương thật để lọt qua có những lí do khác, chẳng hạn các nguyên tử lạ.
:::

## Mười độ {#sec:mse-ten-degrees}

Bây giờ chúng ta giải thích được trò ở đầu chương.

::: example ex:mse-ten-degrees (Từ 300 lên 310 K)
*Ấm thêm mười độ thì một chất rắn tinh khiết có nhiều hạt tải điện hơn bao nhiêu lần?*

*Viết tỉ số.* Trong một tỉ số, mọi thứ chúng ta đã bỏ qua đều mất đi:
$$ \frac{n(T_2)}{n(T_1)} = \exp\!\left[\frac{E_\mathrm{g}}{2k_\mathrm{B}}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]. $$

*Phần trong ngoặc.* $1/300 - 1/310 = 1{,}075 \times 10^{-4}$, tính theo một trên kelvin.

*Silicon.* $1{,}12/(2 \times 8{,}617 \times 10^{-5}) = 6499$ K. Số mũ là $6499 \times 1{,}075 \times 10^{-4} = 0{,}699$, và thừa số là 2,0.

*Các chất kia.* Germanium được 1,5, và kim cương được 30.

*Nhìn lại.* Vùng cấm càng lớn thì chất rắn đáp lại nhiệt càng mạnh. Nghe như thể kim cương thắng cuộc. Nhưng 30 lần của gần như không có gì thì vẫn gần như không có gì.
:::

Một bảng số đo nói cùng điều ấy. Ở gần 20 °C, cứ mỗi độ thì điện trở suất của silicon giảm 7,5 phần trăm và của germanium giảm 4,8 phần trăm [@wikipediaresistivityphysics2026]. Công thức của chúng ta cho 7,6 và 4,5 phần trăm. Với một dòng đại số thì như vậy là khá.

## Kim loại đi ngược chiều {#sec:mse-opposite}

Còn đồng thì sao? Lạnh hay nóng, nó cũng có một electron tự do cho mỗi nguyên tử. Nhiệt không thêm được electron nào, vì có thiếu electron nào đâu. Cái mà nhiệt thay đổi là lối đi của mỗi electron. Các nguyên tử rung mạnh hơn, và electron chỉ chạy được một quãng ngắn hơn trước khi bị hất khỏi hướng của nó. Quãng ấy là *quãng đường tự do* của nó (@sec:met-drift). Vậy một kim loại nóng có vẫn chừng ấy hạt tải điện, và mỗi hạt đi được ít hơn.

Dòng điện cần cả hai: nhiều hạt tải điện và quãng đường tự do dài. @fig:mse-two-lines cho thấy riêng từng thứ.

::: figure fig:mse-two-lines {fig=m2-08-two-lines-that-cross width=1 interactive=two-lines-that-cross}
Số hạt tải điện, quãng đường tự do và độ dẫn điện, mỗi thứ so với giá trị của nó ở 300 K. Ở cả hai chất, quãng đường tự do giảm theo $1/T$, một quy tắc áng chừng. Trong hình động, bạn thay đổi nhiệt độ và vùng cấm.
:::

Trong germanium, quãng đường tự do cũng ngắn lại. Từ 200 đến 500 K nó giảm 2,5 lần. Cũng trên quãng ấy, số hạt tải điện tăng 100 000 lần. Chẳng ai để ý đến con số 2,5.

Vậy *nóng thì tốt hơn* là quy tắc của chỉ một trong hai loại, và "cái gì cũng chạy nhanh hơn" không phải là lí do. Cái tăng lên là số lượng.

Từ đây có phép thử tốt nhất cho một kim loại. Đừng hỏi chất rắn dẫn điện tốt đến đâu. Hãy hỏi nó làm gì khi bạn làm ấm nó. Một con số đứng lẻ có thể đánh lừa bạn, vì độ dẫn điện trải trên một dải rộng khủng khiếp (@fig:mse-powers). Từ thạch anh nung chảy đến bạc là $5 \times 10^{25}$ lần. Lấy bề rộng của một nguyên tử nhân với số ấy thì được nửa năm ánh sáng.

::: figure fig:mse-powers {fig=m2-08-twenty-five-powers width=1}
Độ dẫn điện của mười hai chất rắn ở 20 °C [@wikipediaresistivityphysics2026]. Mỗi bước trên trục là mười lần. Giá trị của silicon và germanium là của các tinh thể sạch.
:::

Chúng tôi viết độ dẫn điện là $\kappa$. Phần lớn các bài báo về chất rắn viết là $\sigma$. Đơn vị của nó là siemens trên mét, S/m. Với than chì thì bạn cầm mẩu ấy theo chiều nào cũng có ý nghĩa: dọc theo các tấm, nó dẫn điện tốt hơn khoảng 700 lần so với khi đi xuyên qua các tấm.

## Thẳng hàng trên giấy logarit {#sec:mse-log-paper}

Có một cách gọn gàng để nhìn thấy vùng cấm. Hãy lấy logarit của @eq:mse-carriers:
$$ \ln n = \text{hằng số} - \frac{E_\mathrm{g}}{2k_\mathrm{B}}\cdot\frac{1}{T}. $$ {#eq:mse-log}

Vẽ $\ln n$ theo $1/T$, bạn được một đường thẳng. Độ dốc của nó là $-E_\mathrm{g}/2k_\mathrm{B}$. Đường càng dốc thì vùng cấm càng lớn (@fig:mse-log-paper). Đó là cùng một mẹo như với tốc độ phản ứng ở @law:fas-arrhenius, chỉ khác là bây giờ năng lượng là một nửa vùng cấm.

::: figure fig:mse-log-paper {fig=m2-08-straight-on-log-paper width=1}
Thừa số $\mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}$ của ba chất rắn cùng một mạng lưới. Lên trên là luỹ thừa của mười, sang phải là $1/T$, nên phía nóng nằm bên trái. Mọi đường đều bắt đầu từ 1.
:::

Vậy một nhiệt kế và một đồng hồ đo dòng điện là đủ để đo vùng cấm. Bạn không cần ánh sáng, cũng không cần hình ảnh của các nguyên tử. Trong @lab:mse-gap-from-heat, bạn làm việc ấy với số đo của germanium thật.

::: check chk:mse-metal-or-not
::: figure fig:mse-check-metal {fig=m2-08-check-metal-or-not width=1}
Hai chất rắn được làm ấm. Độ dẫn điện của mỗi chất ở 300 K là 1.
:::

1. Đường nào trong @fig:mse-check-metal là kim loại, và cái gì giảm trong nó, số hạt tải điện hay quãng đường tự do?
2. Một chất rắn tinh khiết có vùng cấm 1,0 eV, một chất khác 2,0 eV. Cả hai được làm ấm từ 300 lên 310 K. Trong chất nào số hạt tải điện tăng nhiều lần hơn? Sau đó chất nào có nhiều hạt tải điện hơn?
3. "Trong silicon có bao nhiêu electron trong vùng dẫn thì có bấy nhiêu lỗ trống." Vì sao điều này đúng với một tinh thể tinh khiết?
4. Vì sao với kim loại chúng ta cần đến quãng đường tự do, còn với germanium thì gần như quên nó được?
:::
