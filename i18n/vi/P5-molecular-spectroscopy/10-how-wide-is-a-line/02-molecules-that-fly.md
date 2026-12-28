---
title: Những phân tử đang bay
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/02-molecules-that-fly.md
source_hash: 54ca9453
translator: agent:vi-2026-12
reviewed_by: ""
---

## Về phía bạn và ra xa bạn {#sec:wid-towards-and-away}

Một chiếc xe cứu thương chạy dọc con phố, đi qua bạn rồi chạy xa dần. Tiếng còi của nó cao hơn khi nó đến và thấp hơn khi nó đi. Cái còi không đổi gì cả. Khi nó chạy về phía bạn, bạn gặp nhiều sóng hơn trong mỗi giây.

Các phân tử lúc nào cũng làm như vậy, và ánh sáng cũng thế. Một phân tử bay ngược chiều ánh sáng gặp các sóng nhanh hơn. Một màu hơi quá đỏ với một phân tử đứng yên lại vừa đúng với phân tử này, và nó lấy màu ấy. Một phân tử bay cùng chiều ánh sáng thì cần một màu hơi quá xanh. Phân tử thứ ba bay ngang. Nó lấy đúng màu của bảng (@fig:wid-towards).

::: figure fig:wid-towards {fig=p5-10-towards-and-away width=1}
Ba phân tử trong một chùm sáng, và số sóng mà mỗi phân tử lấy, với tốc độ 300 m/s dọc theo chùm. Các độ dời quá nhỏ để nhìn thấy, nên các vạch dấu ở bên phải được vẽ theo một thang riêng. Tính ra.
:::

Độ dời lớn bao nhiêu? Quy tắc giống như với tiếng còi, chỉ có tốc độ ánh sáng thay cho tốc độ âm thanh:

$$ \tilde\nu_\text{lấy} = \tilde\nu_0\left(1 - \frac{v}{c}\right), $$ {#eq:wid-shift}

trong đó $v$ là vận tốc dọc theo chùm, mang dấu dương với một phân tử bay *ngược chiều* ánh sáng. Một phân tử carbon monoxide bay dọc theo một hướng cho trước với khoảng 300 m/s. Ánh sáng nhanh hơn một triệu lần. Vậy độ dời là một phần triệu: 0,002 cm⁻¹ ở 2143 cm⁻¹. Thế là ít. Nhưng hãy so nó với $2\times10^{-10}$ cm⁻¹ của mục trước. Nó gấp mười triệu lần.

## Một đám đông vận tốc là một vạch {#sec:wid-crowd-of-speeds}

Trong một chất khí, mọi tốc độ cùng có mặt. Trong P1, Chương 13, bạn đã thấy một đám đông chia nhau các tốc độ ra sao. Ở đây chúng ta cần ít hơn thế, vì chúng ta chỉ cần vận tốc dọc theo một hướng. Một phân tử bay lên hay bay ngang thế nào thì không quan trọng với một chùm sáng chạy từ trái sang phải.

Với một hướng, thừa số $v^2$ của @eq:gas-maxwell không có mặt. Nó đếm số cách một mũi tên có thể chỉ, mà dọc theo một đường thẳng thì chỉ có hai cách. Cái ở lại là giá phải trả: phần phân tử đi theo $\mathrm{e}^{-mv^2/(2kT)}$. Đó là một hình chuông có đỉnh ở $v = 0$. Phần lớn phân tử hầu như không chuyển động *dọc theo chùm*, dù chúng bay nhanh đến đâu.

Mỗi vận tốc lấy màu riêng của nó. Vậy bạn có thể đọc hình chuông lần thứ hai: hãy viết các số sóng ở dưới nó thay cho các vận tốc, và nó chính là vạch (@fig:wid-crowd-line).

::: figure fig:wid-crowd-line {fig=p5-10-crowd-of-speeds-is-a-line width=1}
Một hình chuông với hai thang. Trên: 1000 phân tử carbon monoxide ở 298 K chia nhau các vận tốc dọc theo chùm ra sao. Dưới: mỗi nhóm lấy số sóng nào, ở gần 2143 cm⁻¹. Tính ra.
:::

::: law law:wid-doppler (Bề rộng do chuyển động) {evidence=xp:gas-stern lean="none: bề rộng của hàm mũ của một bình phương, hai dòng đại số"}
Trong một chất khí ở nhiệt độ $T$, các phân tử có khối lượng $m$ cho một vạch ở $\tilde\nu$ bề rộng
$$ \Gamma_\mathrm{D} = \tilde\nu\sqrt{\frac{8\ln2\;kT}{mc^2}} = \qty{7.162e-7}{}\;\tilde\nu\sqrt{\frac{T/\mathrm K}{M/(\mathrm{g/mol})}} . $$ {#eq:wid-doppler}
Vạch có dạng hình chuông Gauss. Đó là **sự mở rộng vạch Doppler**, đặt theo tên Christian Doppler.
:::

::: derivation der:wid-doppler (Từ hình chuông đến bề rộng) {lean="none: giải một phương trình có một hàm mũ"}
Hình chuông ở nửa độ cao của nó tại đâu? Tại chỗ $\mathrm{e}^{-mv^2/(2kT)} = \tfrac12$, nên $v^2 = 2\ln2\;kT/m$. Toàn bộ bề rộng của hình chuông trên thang vận tốc là hai lần $v$ này:
$$ 2v = \sqrt{\frac{8\ln2\;kT}{m}} . $$
Theo @eq:wid-shift, một vận tốc trở thành một độ dời khi bạn nhân nó với $\tilde\nu/c$. Đó là @eq:wid-doppler. Dạng thứ hai đã thay các hằng số vào, với $m$ lấy từ [[molar-mass|khối lượng mol]].
:::

::: example ex:wid-moving-co (Carbon monoxide trong một căn phòng ấm)
Hãy tính bề rộng do chuyển động ở 298 K cho bậc dao động đầu tiên, ở gần 2143 cm⁻¹. Rồi làm lại cho vạch ở đầu chương, tại 6377,4 cm⁻¹ và 22 °C.

**Lời giải.** $M$ là 28,0 g/mol, nên
$$ \Gamma_\mathrm{D} = \qty{7.162e-7}{}\times 2143\ \mathrm{cm^{-1}}\times\sqrt{298/\qty{28.0}{}} = \qty{0.0050}{}\ \mathrm{cm^{-1}}. $$
Vạch kia đứng cao gấp ba lần trên thang, nên bề rộng của nó lớn gấp ba: 0,0148 cm⁻¹. Các vận tốc thì giống nhau. *Bề rộng do chuyển động là một phần cố định của số sóng,* ở đây là 2,3 phần triệu.

*Một phép kiểm tra từ bên ngoài.* Hai người của năm 2002 cho biết bề rộng do chuyển động của các vạch của họ là 3,65 pm. Ở 1568 nm, đó là 0,0148 cm⁻¹. Họ cũng tính ra nó, rồi đưa nó vào đường cong mà họ đặt qua các điểm của mình [@swann2002].
:::

## Nóng, nặng, cao {#sec:wid-hot-heavy-high}

Định luật có ba tay nắm. Hãy nhìn @fig:wid-hot-heavy trước khi đọc tiếp, và lấy tay che các cột. Chất khí nào có vạch rộng nhất?

::: figure fig:wid-hot-heavy {fig=p5-10-hot-heavy-light width=1}
Bề rộng do chuyển động của một vạch, với bốn chất khí ở hai nhiệt độ. Tính từ các khối lượng.
:::

- *Nóng hơn* nghĩa là nhanh hơn, nhưng chỉ theo căn bậc hai. Muốn bề rộng gấp đôi, bạn cần nhiệt độ gấp bốn.
- *Nặng hơn* nghĩa là chậm hơn, cũng theo căn bậc hai. Methane có các vạch rộng nhất trong bảng, vì nó nhẹ nhất và vì nó lấy số sóng cao nhất.
- *Cao hơn trên thang* nghĩa là rộng hơn, và ở đây không có căn nào. Với chuyển động quay của một phân tử, ở dưới thấp trong vùng sóng vô tuyến, bề rộng do chuyển động gần như không có: vạch đầu tiên của carbon monoxide đứng ở 115 271 MHz, và chuyển động trải nó ra trên 0,27 MHz. Với ánh sáng tím của một electron nhảy, cùng một tốc độ ấy tạo ra bề rộng vài phần trăm của một cm⁻¹.

Một vạch có bề rộng do chuyển động là một nhiệt kế mà bạn đưa tới được những thứ bạn không chạm được. Giải @eq:wid-doppler để tìm $T$, và một vạch từ một đám mây xa xôi cho bạn biết đám mây ấy ấm đến đâu. Có một cái bẫy. Nếu trong đám mây còn có những dòng chảy, một phần khí đi về phía bạn và một phần khác bay ra xa, và điều đó cũng làm vạch rộng ra. Vậy một nhiệt kế như thế cho bạn nhiệt độ *cao nhất* có thể có. Chất khí có thể lạnh hơn.

::: check chk:wid-hotter-or-heavier
Hai chất khí lấy ánh sáng ở cùng một chỗ. Trong @fig:wid-check-hot, vạch của khí B rộng gấp đôi vạch của khí A, và cả hai bề rộng đều do chuyển động. Nếu hai khí cùng loại, bạn biết gì về B? Nếu chúng ấm như nhau, khi ấy bạn biết gì?
:::

::: figure fig:wid-check-hot {fig=p5-10-check-hotter-or-heavier width=0.85}
Hai vạch ở cùng một chỗ, cả hai được vẽ cùng độ cao. Các con số là do chúng tôi tự nghĩ ra.
:::

Có một điều nên làm bạn sinh nghi. Trong mục này, không có gì phụ thuộc vào áp suất. Nhưng vạch ở đầu chương rộng ra rất nhiều khi có thêm khí. Chuyển động không làm được điều đó, vì các tốc độ trong một chất khí không bận tâm có bao nhiêu phân tử. Chúng ta cần nghi phạm thứ ba.
