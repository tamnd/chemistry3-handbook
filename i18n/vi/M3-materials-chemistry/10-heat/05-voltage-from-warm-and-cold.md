---
title: Điện áp từ nóng và lạnh
source: content/M3-materials-chemistry/10-heat/05-voltage-from-warm-and-cold.md
source_hash: bf2fc8a0
translator: agent:vi-2026-12
reviewed_by: ""
---
Một tàu thăm dò vũ trụ bay đến nơi mà Mặt Trời chỉ còn là một ngôi sao sáng. Nó không có động cơ nào quay, cũng không đốt nhiên liệu, thế mà nó gửi tin về suốt hàng chục năm. Điện của nó đến từ một cục ấm, một phía lạnh, và vài chất rắn ở giữa. Làm sao một chất rắn không có bộ phận chuyển động lại tạo ra được dòng điện từ nhiệt?

## Hạt tải điện đi về đầu lạnh {#sec:xpn-cold-end}

Hãy lấy một thanh trong đó có những hạt tải điện chuyển động được, và làm ấm một đầu. Ở đầu ấm, các hạt tải điện nhanh hơn. Số hạt chạy từ ấm sang lạnh nhiều hơn số hạt chạy từ lạnh sang ấm. Vì thế chúng tụ lại ở đầu lạnh, và thanh ở đó mang điện tích của chúng. Chẳng mấy chốc điện tích này đẩy ngược lại, và dòng dừng. Cái còn lại là một điện áp.

::: figure fig:xpn-cold-end {fig=m3-10-warm-end-cold-end width=1}
Hai thanh nằm giữa ấm và lạnh. Bên trái, hạt tải điện là electron, và đầu lạnh thành âm. Bên phải, chúng là lỗ trống, và đầu lạnh thành dương.
:::

::: definition def:xpn-thermoelectric (Hiệu ứng nhiệt điện) {concept=thermoelectric-effect lean="none: định nghĩa của một con số đo được"}
**Hiệu ứng nhiệt điện** là điện áp giữa hai đầu của một thanh có một đầu ấm và một đầu lạnh. Tính cho mỗi kelvin chênh lệch, đó là *hệ số Seebeck* $\alpha_\mathrm{S}$, bằng µV/K. Nó âm khi electron mang dòng điện và dương khi lỗ trống mang dòng điện (@def:mse-electron-hole).
:::

Tên hệ số này là tên của Thomas Johann Seebeck. Năm 1821, ông thấy kim la bàn lệch đi khi để cạnh một vòng làm bằng hai kim loại có một mối nối được làm ấm. Ông nghĩ đến từ tính. Hans Christian Ørsted thấy rằng ở đó có một dòng điện, và chính ông đặt tên cho hiệu ứng [@wikipediaseebeckperson2026].

Trong kim loại, điện áp này nhỏ. Đồng có 1,5 µV/K ở nhiệt độ phòng [@wikipediaseebeck2026]. Một sợi dây đồng cùng một sợi dây constantan, là hợp kim của đồng và nickel, cho khoảng 41 µV/K. Đó là 4 mV cho 100 K. Như thế là ít, nhưng máy đo đọc được dễ dàng, và nhờ vậy hai sợi dây mảnh làm thành một cái nhiệt kế cho lò nướng.

Trong một chất bán dẫn, con số lớn hơn một trăm lần. Một chất bán dẫn có pha tạp (@sec:mse-one-more) có ít hạt tải điện. Mỗi hạt mang theo nhiều năng lượng hơn, nên sức đẩy lớn hơn. Hai mẫu bismuth telluride, $\ce{Bi2Te3}$, có 160 và −170 µV/K, một mẫu với lỗ trống và một mẫu với electron [@goldsmid2014].

## Nó có phải là một cái chân tốt không? {#sec:xpn-zt}

Một khối chất rắn như thế nằm giữa ấm và lạnh được gọi là một *chân*. Điện áp cao thôi thì chưa đủ để thành một cái chân tốt. Chân phải cho dòng điện đi qua, để không mất điện áp ở bên trong. Và nó *không* được cho nhiệt đi qua, vì nhiệt chạy dọc theo chân là phần mất đi, không sinh công.

Một con số nói cả ba điều.

$$ zT = \frac{\alpha_\mathrm{S}^2\,\kappa\,T}{\lambda_\mathrm{th}} $$ {#eq:xpn-zt}

Nó không có đơn vị. Hai chữ $z$ và $T$ luôn đi cùng nhau, và người ta đọc liền là "zét tê".

::: derivation der:xpn-zt (Vì sao điện áp được tính hai lần) {lean="none: phép biến đổi đại số với hai định luật đã biết"}
*Ta cần:* một chân có chiều dài $L$ và tiết diện $A$, hai đầu chênh nhau $\Delta T$. Một nguồn điện cho công suất lớn nhất khi điện trở bên ngoài bằng điện trở bên trong.

1. Điện áp là $\alpha_\mathrm{S}\Delta T$, và điện trở bên trong là $L/(\kappa A)$.
2. Vậy công suất lớn nhất là $P = (\alpha_\mathrm{S}\Delta T)^2\,\kappa A/(4L)$.
3. Nhiệt chạy qua là $\Phi = \lambda_\mathrm{th}A\,\Delta T/L$ (@law:cdc-fourier).
4. Chia cho nhau. Chiều dài và tiết diện biến mất:
$$ \frac{P}{\Phi} = \frac{\alpha_\mathrm{S}^2\kappa}{4\lambda_\mathrm{th}}\,\Delta T = \frac{zT}{4}\cdot\frac{\Delta T}{T} . $$ {#eq:xpn-share}

*Điều này nói gì.* Thừa số thứ hai là phần nhiều nhất mà thiên nhiên cho phép, với bất cứ cỗ máy nào nằm giữa hai nhiệt độ ấy. Một cái chân lấy được khoảng $zT/4$ của phần đó, chừng nào $zT$ còn nhỏ.
:::

::: example ex:xpn-leg (Một cái chân giữa 100 và 20 °C)
*Cho biết.* Một chân có $\alpha_\mathrm{S} = \qty{200}{µV/K}$, $\kappa = \qty{1.0e5}{S/m}$ và $\lambda_\mathrm{th} = \qty{1.5}{W/(m.K)}$. Các số này do chúng tôi chọn, và chúng nằm gần các số của một mẫu bismuth telluride tốt.

*Con số.* Ở 300 K, nó là $zT = (200 \times 10^{-6})^2 \times 10^5 \times 300/1{,}5 = 0{,}80$.

*Công suất của nó.* Cho cái chân là một khối lập phương cạnh 2 mm. Điện áp là $200 \times 10^{-6} \times 80 = \qty{16}{mV}$. Điện trở là 5,0 mΩ. Vậy nó cho nhiều nhất $0{,}016^2/(4 \times 0{,}0050) = \qty{0.013}{W}$, và có 0,24 W nhiệt chạy qua nó.

*Phần lấy được.* Theo cách đếm này, đó là 5,3 phần trăm. Công thức chính xác tính cả phần nhiệt mà dòng điện mang theo, và nó cho 3,4 phần trăm. Thiên nhiên cho phép 21 phần trăm.

*Nhìn lại.* Một cái chân cho vài milivôn. Vì vậy một tấm nhiệt điện thật có nhiều chân nối thành một hàng, hai dấu xen kẽ nhau.
:::

::: figure fig:xpn-little {fig=m3-10-little-from-warm width=1}
Phần nhiệt lớn nhất trở thành công giữa 100 và 20 °C, theo $zT$. Công thức chính xác là mô hình của một tấm nhiệt điện hoàn hảo, và đường kẻ ở trên cùng là giới hạn của thiên nhiên.
:::

Hãy xem đường cong lên chậm đến thế nào. Với $zT = 1$ là 4,0 phần trăm, với 3 là 7,7. Ở gần nhiệt độ phòng, những chất rắn nguyên khối tốt nhất có khoảng 1 [@goldsmid2014]. Vậy một cái chân là một cỗ máy kém. Nó thắng ở nơi không ai đến sửa được và nơi nhiệt chẳng tốn gì. Tàu thăm dò vũ trụ là một nơi như thế: cục ấm của nó chứa một nguyên tố phóng xạ, và nó còn ấm trong hàng chục năm [@wikipediateg2026].

## Ba con số dính vào nhau {#sec:xpn-hang}

Vậy cứ lấy một chất rắn có điện áp cao, độ dẫn điện cao và độ dẫn nhiệt thấp. Khó ở chỗ cả ba đều phụ thuộc vào *một* thứ, là số hạt tải điện.

::: figure fig:xpn-three-numbers {fig=m3-10-three-numbers-that-hang-together width=1}
Một mô hình đơn giản ở 300 K. Nhiều hạt tải điện hơn nghĩa là dòng điện lớn hơn và điện áp thấp hơn. Thêm vào đó, hạt tải điện mang theo nhiệt, nên độ dẫn nhiệt cũng tăng. Chỗ tốt nhất nằm ở giữa.
:::

*Nhiều hạt tải điện hơn, dòng điện lớn hơn.* Đó là @eq:mse-carriers.

*Nhiều hạt tải điện hơn, điện áp thấp hơn.* Khi có nhiều hạt, mỗi hạt góp ít hơn.

*Nhiều hạt tải điện hơn, nhiều nhiệt hơn.* Hạt tải điện mang theo nhiệt, theo định luật Wiedemann và Franz (@law:xpn-wiedemann-franz). Trong cái chân của ví dụ, chúng góp 0,73 trong số 1,5 W/(m K). Chỉ nửa còn lại thuộc về dao động, và chỉ nửa này có thể hạ xuống mà không mất dòng điện.

Điều này nghĩa là gì với một kim loại? Ở đó mọi nhiệt đi cùng electron. Hãy đưa @eq:xpn-wiedemann-franz vào @eq:xpn-zt, và độ dẫn biến mất:
$$ zT = \frac{\alpha_\mathrm{S}^2}{L_0} . $$ {#eq:xpn-metal-zt}
Đồng có 1,5 µV/K, nên $zT$ của nó là 0,0001. Để đạt đến 1, một kim loại cần 156 µV/K, nhiều gấp một trăm lần.

Vì vậy người ta tìm một chất rắn tốt với electron và xấu với dao động. Nguyên tử nặng thì có ích, nguyên tử lạ và hạt nhỏ cũng thế. Tất cả đều là những vật cản của @fig:xpn-what-stops, giờ được dùng có chủ ý. Bismuth telluride có nguyên tử nặng, và người ta trộn nó với một chất rắn cùng họ.

Một lời cảnh báo về các chữ. Ba con số trong mục này có tên khác nhau trong các sách khác nhau.

| Ý nghĩa | trong tập này | trong nhiều bài báo | chỗ dễ nhầm |
| --- | --- | --- | --- |
| dẫn điện | $\kappa$ | $\sigma$ | ở đây $\sigma$ là ứng suất |
| dẫn nhiệt | $\lambda_\mathrm{th}$ | $\kappa$ hoặc $k$ | ở đó $\kappa$ không phải là dẫn điện |
| điện áp cho một kelvin | $\alpha_\mathrm{S}$ | $S$ hoặc $\alpha$ | ở đây $S$ là độ cứng vững của một chi tiết |

Đơn vị luôn cho bạn biết đang nói đến số nào. S/m thuộc về dòng điện, W/(m K) thuộc về nhiệt, và µV/K thuộc về điện áp.

Hiệu ứng cũng chạy ngược được. Cho một dòng điện đi qua cái chân, và một đầu lạnh đi. Các hộp giữ lạnh nhỏ dùng cách này. Chúng êm và không có máy bơm, và chúng cần nhiều điện hơn một chiếc tủ có máy bơm.

::: figure fig:xpn-check-wrist {fig=m3-10-check-watch-on-a-wrist width=1}
Một chiếc đồng hồ trên cổ tay. Kích thước và nhiệt độ là tự chọn, và da được coi là một mặt cho nhiệt ra không khí lặng.
:::

::: check chk:xpn-wrist
Hãy dùng @fig:xpn-check-wrist.

1. Có bao nhiêu nhiệt đi qua mặt đáy của đồng hồ trong một giây?
2. Một chân có $zT = 1$ biến khoảng 0,6 phần trăm của nó thành điện. Đó là công suất bao nhiêu?
3. Một chiếc điện thoại đang dùng cần khoảng 1 W, con số do chúng tôi chọn. Mặt đáy phải lớn bao nhiêu?
4. Có người làm cái chân bằng đồng, vì đồng dẫn điện rất tốt. Bạn trả lời thế nào?
:::
