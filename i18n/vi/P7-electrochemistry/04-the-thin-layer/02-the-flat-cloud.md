---
title: Đám mây phẳng
source: content/P7-electrochemistry/04-the-thin-layer/02-the-flat-cloud.md
source_hash: 86b0c80c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 3, đám mây bao quanh một ion. Bây giờ hãy cho ion lớn lên. Cho nó to bằng hạt đậu, rồi to bằng ngôi nhà, và bạn đứng trước nó. Mặt ngoài của nó là một bức tường phẳng. Đám mây vẫn còn đó, và nó là một làn sương phẳng ở trước tường (@fig:lay-ball-to-sheet).

::: figure fig:lay-ball-to-sheet {fig=p7-04-ball-to-sheet width=1}
Đám mây quanh một quả cầu nhỏ, quanh một quả cầu lớn hơn, và trước một bức tường. Bề dày ở cả ba hình như nhau, vì nó thuộc về dung dịch.
:::

Mọi thứ đã tạo nên đám mây vẫn đúng. Lực kéo của điện tích đưa các ion trái dấu lại gần, còn nhiệt làm chúng nhoè ra. Bề dày vẫn là $\lambda_\mathrm{D}$. Có hai điều mới. Bức tường thì phẳng, và điều đó làm phép cộng dễ hơn. Còn điện áp thì có thể lớn, và điều đó làm đường thẳng của Chương 3 không dùng được nữa. Lần này ta cần cả đường cong.

## Các ion trước một bức tường {#sec:lay-ions-at-a-wall}

Lấy một muối có các điện tích đơn, nồng độ $c$. Gọi điện thế là $\varphi$, tính từ giữa khối nước, nơi nó bằng 0. Ở tường nó bằng $\varphi_0$. Với $f = F/(RT) = \qty{38.9}{V^{-1}}$, định luật Boltzmann cho
$$ c_+ = c\,\mathrm{e}^{-f\varphi}, \qquad c_- = c\,\mathrm{e}^{+f\varphi}. $$ {#eq:lay-ions}
Trước một bức tường có $\varphi_0 = \qty{50}{mV}$, số ion âm nhiều gấp $\mathrm{e}^{1{,}95} = 7{,}0$ lần bình thường, còn ion dương chỉ bằng một phần bảy (@fig:lay-sheet-and-cloud).

::: figure fig:lay-sheet-and-cloud {fig=p7-04-sheet-and-cloud width=1}
Hai loại ion trước một bức tường trong muối 0,01 mol/L, cho 25, 50 và 100 mV. Ở 25 mV, phần ion âm dư ra mang 62 phần trăm điện tích, phần ion dương thiếu đi mang 38. Ở 100 mV, phần ion âm dư ra mang 88 phần trăm. Mỗi hình có thang riêng. Hình tính ra.
:::

Trong làn sương có bao nhiêu điện tích? Bạn có thể giải phương trình để tìm $\varphi(x)$ rồi cộng lại. Có một lối đi ngắn hơn, không cần lời giải nào. Nó hỏi xem cái gì giữ làn sương ở yên chỗ của mình.

## Một cái đẩy và một lực kéo {#sec:lay-push-and-pull}

Hãy nhìn một lát mỏng của làn sương. Các ion chen chúc ở gần tường và thưa dần khi ra xa. Một đám đông như thế đẩy ra ngoài giống như một chất khí. Áp suất của nó bằng $RT$ nhân nồng độ của tất cả các hạt. Điện trường thì kéo điện tích của lát về phía tường. Lát đứng yên, nên cái đẩy và lực kéo bằng nhau, ở lát nào cũng vậy.

::: figure fig:lay-push-and-pull {fig=p7-04-push-and-pull width=1}
Một lát của làn sương. Ở bên trái lát, các ion dày hơn, nên áp suất của chúng đẩy lát sang phải. Điện trường kéo điện tích của lát sang trái. Ở mỗi lát, hai bên bằng nhau.
:::

::: derivation der:lay-balance (Tìm điện tích từ một thế cân bằng) {lean="none: một thế cân bằng lực và phép tính vi phân trên các hàm có tên"}
Gọi $x$ là khoảng cách đến tường và $\mathcal E$ là điện trường. Điện tích trong mỗi đơn vị thể tích là $\rho$, và $\varepsilon = \varepsilon_\mathrm{r}\varepsilon_0$.

*Cái đẩy.* Tất cả các ion cùng nhau có áp suất $p = RT(c_+ + c_-)$. Nếu áp suất giảm dọc theo $x$ thì lát bị đẩy. Khi đứng yên, cái đẩy cân bằng với lực kéo của điện trường:
$$ \frac{\mathrm{d}p}{\mathrm{d}x} = \rho\,\mathcal E. $$

*Điện trường.* Dọc theo một đường thẳng, chính điện tích làm điện trường thay đổi: $\rho = \varepsilon\,\mathrm{d}\mathcal E/\mathrm{d}x$. Hãy thay vào:
$$ \frac{\mathrm{d}p}{\mathrm{d}x} = \varepsilon\,\mathcal E\,\frac{\mathrm{d}\mathcal E}{\mathrm{d}x} = \frac{\mathrm{d}}{\mathrm{d}x}\left(\tfrac12\varepsilon\,\mathcal E^2\right). $$

*Từ nơi rất xa đến tường.* Vậy ở mọi chỗ, $p$ và $\frac12\varepsilon\mathcal E^2$ thay đổi một lượng như nhau. Ở rất xa, điện trường bằng 0 và áp suất là $2cRT$. Ở tường
$$ \tfrac12\varepsilon\,\mathcal E^2 = RT\left(c_+ + c_- - 2c\right) = cRT\left(\mathrm{e}^{f\varphi_0} + \mathrm{e}^{-f\varphi_0} - 2\right). $$ {#eq:lay-pressure}

*Một bình phương.* Dấu ngoặc là $(\mathrm{e}^{f\varphi_0/2} - \mathrm{e}^{-f\varphi_0/2})^2 = 4\sinh^2(f\varphi_0/2)$. Điện tích của tường tạo ra điện trường ngay trước nó, $\sigma = \varepsilon\mathcal E$. Hãy lấy căn.
:::

::: law law:lay-flat-cloud (Đám mây phẳng) {lean="none: suy ra từ thế cân bằng ở trên"}
Một bức tường phẳng có điện thế $\varphi_0$ so với giữa khối dung dịch chứa các điện tích đơn thì có điện tích
$$ \sigma = \sqrt{8\,\varepsilon_\mathrm{r}\varepsilon_0\,RT\,c}\;\sinh\!\left(\frac{f\varphi_0}{2}\right). $$ {#eq:lay-flat-cloud}
Ở đây $c$ tính bằng mol/m³. Các ion là những điểm, và nước là một chất trơn tru.
:::

Hàm sinh là một nửa của $\mathrm{e}^x - \mathrm{e}^{-x}$. Khi $x$ nhỏ, nó chính là $x$, còn khi $x$ lớn, nó tăng như $\mathrm{e}^x/2$. Vậy điện tích lúc đầu là một đường thẳng, rồi vọt lên rất dốc (@fig:lay-charge-grows-too-fast). Trong 0,1 mol/L, thừa số đứng trước là 3,7 µC/cm². Ở 50 mV, đám mây chứa 4,2 µC/cm², còn ở 100 mV là 12,7. Ở 200 mV, nó sẽ chứa 91.

::: figure fig:lay-charge-grows-too-fast {fig=p7-04-charge-grows-too-fast width=1}
Điện tích theo điện thế của tường, cho đám mây gồm các điểm, ở ba nồng độ. Đường xám ở 16 µC/cm² ứng với một điện tích đơn trên mỗi nanômét vuông. Hình tính ra.
:::

::: figure fig:lay-path-of-the-sheet {fig=p7-04-path-of-the-sheet width=1}
Phép suy ra trong bốn bước. Thế cân bằng ở giữa thay cho phương trình khó của điện thế.
:::

## Chỗ trũng {#sec:lay-the-dip}

Bây giờ đến điện dung. Hãy lấy độ dốc của @eq:lay-flat-cloud.

::: derivation der:lay-capacitance (Điện dung của đám mây) {lean="none: đạo hàm của một hàm có tên"}
Độ dốc của $\sinh(f\varphi_0/2)$ là $\frac f2\cosh(f\varphi_0/2)$. Vậy
$$ C_\text{mây} = \frac f2\sqrt{8\,\varepsilon_\mathrm{r}\varepsilon_0\,RT\,c}\;\cosh\!\left(\frac{f\varphi_0}{2}\right). $$
Đưa $f = F/(RT)$ vào trong căn: phần đứng trước là $\sqrt{2F^2c\,\varepsilon_\mathrm{r}\varepsilon_0/(RT)}$. Với $\lambda_\mathrm{D} = \sqrt{\varepsilon_\mathrm{r}\varepsilon_0RT/(2F^2c)}$, nó bằng $\varepsilon_\mathrm{r}\varepsilon_0/\lambda_\mathrm{D}$:
$$ C_\text{mây} = \frac{\varepsilon_\mathrm{r}\varepsilon_0}{\lambda_\mathrm{D}}\,\cosh\!\left(\frac{f\varphi_0}{2}\right). $$ {#eq:lay-cloud-capacitance}
:::

Hãy đọc phần đứng trước. Đó là định luật của một tụ điện có hai bản cực, với khe bằng $\lambda_\mathrm{D}$. *Ở điện áp nhỏ, làn sương có tác dụng như một bản cực thứ hai đặt cách một độ dài Debye.* Bạn đã gặp câu này ở @sec:com-what-it-feels, với một quả cầu. Hàm cosh bằng 1 ở mốc 0 và tăng về cả hai phía. Vậy điện dung thấp nhất ở điện áp mà tường không mang điện tích. Nó có một chỗ trũng.

::: example ex:lay-dip (Đáy của chỗ trũng)
Điện dung của đám mây ở $\varphi_0 = 0$ bằng bao nhiêu trong 0,001, 0,01 và 0,1 mol/L?

*Lời giải.* Với 0,001 mol/L, $\lambda_\mathrm{D} = \qty{9.61}{nm}$, và
$$ \frac{\qty{78.4}{} \times \qty{8.854e-12}{}}{\qty{9.61e-9}{}} = \qty{0.0722}{F/m^2} = \qty{7.2}{}\ \text{µF/cm}^2. $$
Khi muối nhiều gấp mười, độ dài ấy giảm đi $\sqrt{10}$ lần, nên ta được 22,8, rồi 72 µF/cm².

*Nhìn lại.* Muối nhiều gấp một trăm lần thì đáy cao gấp mười lần.
:::

::: figure fig:lay-the-dip {fig=p7-04-the-dip width=1}
Điện dung của đám mây theo điện thế của tường. Trong dung dịch loãng, chỗ trũng xuống rất sâu. Ở 100 mV, mỗi đường cong cao gấp 3,6 lần đáy của nó. Hình tính ra.
:::

Nhưng vì sao lại có chỗ trũng? Ở mốc 0, tường không có đám mây. Thêm một chút điện áp thì những ion đầu tiên đến, và chúng nằm trong một làn sương loãng, trải ra rất xa. Ở điện áp cao hơn, làn sương đã đặc và ở sát tường. Điện tích mới tìm được chỗ gần hơn, nên khe nhỏ hơn. *Khe của tụ điện này hẹp lại trong khi bạn nạp nó.*

::: check chk:the-flat-cloud
1. Trong bốn bước của @fig:lay-path-of-the-sheet, ta dùng việc bức tường phẳng ở bước nào?
2. Muối trở nên đặc gấp bốn lần. Khi đó $\lambda_\mathrm{D}$, điện tích ở 20 mV và đáy của chỗ trũng thay đổi bao nhiêu lần?
3. Ở $\varphi_0 = \qty{100}{mV}$, trong các ion ở sát tường, ion dương chiếm bao nhiêu phần? Dùng @eq:lay-ions.
4. Trong 0,1 mol/L ở 50 mV, đám đông ép lên kim loại mạnh đến đâu? Dùng @eq:lay-pressure, rồi so với lốp xe ô tô, cao hơn không khí khoảng 2 bar.
:::
