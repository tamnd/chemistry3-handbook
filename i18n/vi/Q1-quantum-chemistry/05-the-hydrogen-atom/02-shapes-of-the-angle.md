---
title: Hình dạng của góc
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/02-shapes-of-the-angle.md
source_hash: 3a15a163
translator: agent:vi-2026-12
reviewed_by: ""
---

Quả bóng bay có hai tai, cỏ bốn lá, cái vòng xỏ trên một cái que: bạn đã thấy hình các orbital nhiều lần. Những hình ấy từ đâu ra? Không ai chọn chúng cả. Chúng là những sóng vừa với một quả cầu.

::: definition def:hat-spherical-harmonic (Hàm cầu điều hoà) {lean="none: tên gọi cho các nghiệm của một phương trình"}
**Hàm cầu điều hoà** là một hàm $Y(\theta, \varphi)$ của hướng, khép lại trên quả cầu, và có độ cong trên quả cầu bán kính $r$ bằng $-\ell(\ell+1)/r^2$ nhân với chính nó. Số $\ell$ là 0, 1, 2 và tiếp nữa. Với mỗi $\ell$ có $2\ell + 1$ hàm độc lập với nhau.
:::

Chương 4 tìm ra chúng bằng cách viết $\ell$ chữ $x$, $y$ và $z$ trong mỗi số hạng. Với $\ell = 0$ thì không có chữ nào, nên $Y$ là một hằng số. Với $\ell = 1$ có ba hàm, $x$, $y$ và $z$. Với $\ell = 2$ có năm. Mỗi hàm được chia cho một luỹ thừa của $r$, để chỉ còn lại hướng. Trạng thái có $\ell = 0$, 1, 2 hay 3 được gọi là s, p, d hay f.

| Tên | Với $x$, $y$, $z$ | Với các góc | Thừa số đứng trước |
| --- | --- | --- | --- |
| s | 1 | 1 | $\sqrt{1/4\pi} = 0{,}282$ |
| $\mathrm{p}_z$ | $z/r$ | $\cos\theta$ | $\sqrt{3/4\pi} = 0{,}489$ |
| $\mathrm{p}_x$ | $x/r$ | $\sin\theta\cos\varphi$ | $\sqrt{3/4\pi} = 0{,}489$ |
| $\mathrm{p}_y$ | $y/r$ | $\sin\theta\sin\varphi$ | $\sqrt{3/4\pi} = 0{,}489$ |
| $\mathrm{d}_{z^2}$ | $(3z^2 - r^2)/r^2$ | $3\cos^2\theta - 1$ | $\sqrt{5/16\pi} = 0{,}315$ |
| $\mathrm{d}_{xz}$ | $xz/r^2$ | $\sin\theta\cos\theta\cos\varphi$ | $\sqrt{15/4\pi} = 1{,}093$ |
| $\mathrm{d}_{yz}$ | $yz/r^2$ | $\sin\theta\cos\theta\sin\varphi$ | $\sqrt{15/4\pi} = 1{,}093$ |
| $\mathrm{d}_{xy}$ | $xy/r^2$ | $\sin^2\theta\sin\varphi\cos\varphi$ | $\sqrt{15/4\pi} = 1{,}093$ |
| $\mathrm{d}_{x^2-y^2}$ | $(x^2 - y^2)/r^2$ | $\sin^2\theta\cos 2\varphi$ | $\sqrt{15/16\pi} = 0{,}546$ |

Hai cột giữa là hình dạng. Cột cuối chỉ là cái giá của một thói quen tốt: có nó thì xác suất tìm thấy *một hướng nào đó* bằng một. Cuối mục này ta sẽ nói đến nó.

::: figure fig:hat-shapes-s-p-d {fig=q1-05-shapes-s-p-d width=1}
Chín hàm của bảng. Xanh lam với dấu cộng là chỗ hàm dương, cam với dấu trừ là chỗ hàm âm. Màu ở đây không phải là điện tích.
:::

## Từ một bảng đến một hình vẽ {#sec:hat-from-table-to-drawing}

Hãy lấy hàm của $\mathrm{p}_z$, là $\cos\theta$. Làm sao một danh sách con số trở thành một quả tạ? Hãy tự làm một lần bằng bút chì, và hình vẽ sẽ không bao giờ đánh lừa bạn nữa.

::: example ex:hat-draw-p (Vẽ p từ tám con số)
Hãy tính $\cos\theta$ cho vài hướng:

| $\theta$ | 0° | 30° | 45° | 60° | 90° | 120° | 150° | 180° |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\cos\theta$ | 1,00 | 0,87 | 0,71 | 0,50 | 0,00 | −0,50 | −0,87 | −1,00 |

Bây giờ, theo mỗi hướng, hãy đi từ tâm ra một đoạn dài bằng *độ lớn* của con số, và chấm một chấm. Dùng xanh lam cho dấu cộng và cam cho dấu trừ. Nối các chấm lại (@fig:hat-from-a-cone-to-a-drawing). Hiện ra hai vòng tròn chạm nhau ở tâm.

Chúng tròn thật sự. Theo hướng $\theta$, cái chấm cách tâm $\cos\theta$, nên nó nằm trên vòng tròn có đường kính là đoạn từ 0 đến 1 trên trục (góc nội tiếp trong nửa vòng tròn là góc vuông).
:::

::: figure fig:hat-from-a-cone-to-a-drawing {fig=q1-05-from-a-cone-to-a-drawing width=1}
Bên trái, giá trị của $\cos\theta$ theo góc. Bên phải, cũng những giá trị ấy, vẽ thành độ dài tính từ tâm. Một trong các hướng được đánh dấu ở cả hai bên.
:::

Vậy hình vẽ là một *đồ thị*. Cánh tay dài nghĩa là hàm lớn theo hướng ấy. Nó không nói electron đi xa đến đâu, vì trong nó không có khoảng cách nào (@fig:hat-size-of-angle-is-no-place). Hai quả cầu không phải là ranh giới, cũng không phải là bóng bay. Muốn có đám mây, bạn phải nhân với $R(r)$, mà ta thì chưa đi đến đó.

::: figure fig:hat-size-of-angle-is-no-place {fig=q1-05-size-of-angle-is-no-place width=1}
Bên trái, hình vẽ phần góc của $\mathrm{p}_z$. Ở giữa, bình phương của nó, mà nhiều sách vẽ: thon hơn, và không có dấu. Bên phải, một lát cắt qua đám mây của 2p, trong đó có cả khoảng cách. Ba hình mang chung một tên.
:::

Trong @fig:hat-turn-the-shape, bạn có thể xoay chín hình này trong không gian. Hãy tìm những mặt mà ở đó dấu thay đổi. Chúng cho biết nhiều hơn các lá.

::: figure fig:hat-turn-the-shape {fig=q1-05-turn-the-shape width=0.9 interactive=turn-the-shape}
Một trong các hình, nhìn từ hai phía. Trên trang web, bạn chọn một hình và xoay nó.
:::

## Các con số đếm cái gì {#sec:hat-what-they-count}

Hãy đi trên quả cầu và ghi lại chỗ nào hàm đổi dấu. Với s thì không bao giờ. Với $\mathrm{p}_z$ thì ở xích đạo, một lần trên đường từ cực này đến cực kia. Với $\mathrm{d}_{xz}$ có hai đường, là xích đạo và một vòng tròn đi qua hai cực. Với $\mathrm{d}_{z^2}$ có hai vĩ tuyến, một ở phía bắc và một ở phía nam.

*Số $\ell$ đếm những đường ấy.* Nhiều đường hơn thì cong nhiều hơn, và cong nhiều hơn thì năng lượng của chuyển động vòng quanh lớn hơn. Vì thế $\ell$ đứng trong $\hbar^2\ell(\ell+1)/2m_\mathrm{e}r^2$.

Còn $m_\ell$? Nó là số sóng trọn vẹn khi đi một vòng quanh trục $z$, như trên vòng tròn của Chương 2. Thừa số $\cos\varphi$ là một sóng, và $\cos 2\varphi$ là hai. Vậy $\mathrm{d}_{z^2}$ có $m_\ell = 0$, cặp $\mathrm{d}_{xz}$ và $\mathrm{d}_{yz}$ thuộc về 1 và −1, còn cặp $\mathrm{d}_{xy}$ và $\mathrm{d}_{x^2-y^2}$ thuộc về 2 và −2.

Quanh trục không thể có nhiều hơn $\ell$ sóng, vì với $\ell$ chữ thì bạn không viết được nhiều hơn $\ell$ thừa số có $\varphi$. Vậy $m_\ell$ chạy từ $-\ell$ đến $\ell$. Trong P1, đây là một quy tắc phải học thuộc (@sec:orb-three-numbers). Bây giờ nó là phép đếm.

## Một hàm đứng yên và hai hàm quay {#sec:hat-real-and-turning}

$\mathrm{p}_x$ có $m_\ell$ nào: 1 hay −1? Không phải số nào cả. Sóng quay sang trái là $\sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}$, sóng quay sang phải là $\sin\theta\,\mathrm{e}^{-\mathrm{i}\varphi}$. Bình phương của chúng như nhau với mọi $\varphi$. Mỗi sóng là một cái vòng quanh trục $z$, không có chỗ bắt đầu và không có lá. Hãy cộng hai sóng:
$$ \sin\theta\,\mathrm{e}^{\mathrm{i}\varphi} + \sin\theta\,\mathrm{e}^{-\mathrm{i}\varphi} = 2\sin\theta\cos\varphi. $$ {#eq:hat-two-turning}

Đó là $\mathrm{p}_x$, với một thừa số đứng trước. Hai cái vòng quay ngược chiều nhau cho một quả tạ đứng yên (@fig:hat-real-and-turning-p). Lấy hiệu của chúng thì bạn được $\mathrm{p}_y$. Trên vòng tròn của Chương 2 cũng thế, với $\mathrm{e}^{\mathrm{i}j\varphi}$ và cosin.

::: figure fig:hat-real-and-turning-p {fig=q1-05-real-and-turning-p width=1}
Hai hàm quay, và tổng của chúng. Mũi tên cho biết pha chạy theo chiều nào. Bình phương của cái vòng như nhau theo mọi hướng quanh trục. Tổng thì có lá.
:::

Vậy với một mức có hai bộ, mỗi bộ ba hàm. Bộ nào là thật? Cả hai. Chúng dựng nên cùng những trạng thái, giống như hai hướng bắc và đông, hay hai con đường khác vuông góc với nhau, đều dựng nên cùng một tấm bản đồ. Bộ quay có $L_z = m_\ell\hbar$ xác định. Bộ đứng yên có hướng cố định, và không cần đến số phức. Một nam châm dọc theo $z$ chọn bộ quay. Một nguyên tử bên cạnh, nằm dọc theo $x$, chọn bộ đứng yên. Nguyên tử của nhà hoá học thì có hàng xóm, nên họ vẽ bộ đứng yên.

Với $\mathrm{p}_x$, phép đo $L_z$ cho $+\hbar$ trong một nửa số lần và $-\hbar$ trong nửa còn lại. Trung bình là không, còn từng kết quả riêng thì không bao giờ bằng không.

## Vì sao có một hàm d khác hẳn? {#sec:hat-five-d}

Bốn hàm d trông như cỏ bốn lá, còn hàm thứ năm là một quả tạ có một cái vòng. Thiên nhiên có thiên vị $z$ không? Không. Với hai chữ, bạn viết được *sáu* hình cỏ bốn lá: $xy$, $yz$, $zx$, $x^2 - y^2$, $y^2 - z^2$ và $z^2 - x^2$. Nhưng ba cái cuối cộng lại bằng không, nên biết hai cái thì biết luôn cái thứ ba. Chỉ có năm cái là tự do (@fig:hat-five-d-functions).

::: figure fig:hat-five-d-functions {fig=q1-05-five-d-functions width=1}
Ba hình cỏ bốn lá có lá nằm trên các trục. Chúng cộng lại bằng không, nên chỉ có chỗ cho hai hàm. Người ta thường chọn hàm thứ nhất, và hiệu của hai hàm kia.
:::

Hai hàm nào? Người ta lấy $x^2 - y^2$. Hàm kia phải có độ xen phủ bằng không với nó, hay nói bằng từ của Chương 3, phải trực giao với nó. Đó là hiệu của hai hình cỏ bốn lá còn lại:
$$ (z^2 - x^2) - (y^2 - z^2) = 2z^2 - x^2 - y^2 = 3z^2 - r^2. $$ {#eq:hat-d-z2}
Vậy cái hàm khác hẳn kia là hai hình cỏ bốn lá đặt chồng lên nhau. Hình dạng ấy đến từ việc ta chọn một trục chứ không đến từ nguyên tử.

Có một phép thử cho điều này. Hãy cộng bình phương của cả ba hàm p: $x^2/r^2 + y^2/r^2 + z^2/r^2 = 1$. Mọi hướng đều biến mất. Năm bình phương của các hàm d, kèm thừa số đứng trước của chúng, cũng vậy. Một bộ có electron xếp đều vào mọi hàm thì tròn như quả cầu. Các lá thuộc về cách ta sắp xếp, còn một nguyên tử trong không gian trống thì không chìa lá ra hướng nào.

## Thừa số đứng trước {#sec:hat-factor-in-front}

Xác suất tìm thấy electron theo một hướng nào đó bằng một. Vậy tổng của $Y^2$ trên cả quả cầu phải bằng một. Một mảnh nhỏ trên quả cầu bán kính 1 dài $\mathrm{d}\theta$ từ bắc xuống nam, và rộng $\sin\theta\,\mathrm{d}\varphi$, vì các vĩ tuyến nhỏ dần về phía cực. Với $\cos\theta$, ta được
$$ \int_0^{2\pi}\!\mathrm{d}\varphi\int_0^{\pi}\cos^2\theta\,\sin\theta\,\mathrm{d}\theta = 2\pi\int_{-1}^{1}c^2\,\mathrm{d}c = 2\pi \times \frac23 = \frac{4\pi}{3}, $$ {#eq:hat-ball-sum}
trong đó ta viết $c$ thay cho $\cos\theta$. Vậy thừa số là $\sqrt{3/4\pi}$, như trong bảng. Có một cách không cần tích phân nào. Trên quả cầu bán kính 1, trung bình của $x^2 + y^2 + z^2$ là 1, và do đối xứng, mỗi số trong ba số ấy có trung bình 1/3. Diện tích mặt cầu là $4\pi$, nên tổng là $4\pi/3$.

::: check chk:hat-angles
1. Trong @fig:hat-check-shape có bốn hình. Hãy cho biết $\ell$ của từng hình và, nếu nó có, cả $m_\ell$.
2. Theo những hướng nào thì $3\cos^2\theta - 1$ bằng không? Trong không gian, các hướng ấy tạo thành cái gì?
3. Tính giá trị hàm của $\mathrm{d}_{z^2}$ dọc theo $+z$ và dọc theo $+x$, không kể thừa số đứng trước. Lá nào dài hơn, và dài gấp mấy lần?
4. Một người bạn nói: "Electron của $\mathrm{p}_z$ đi từ quả cầu trên xuống quả cầu dưới qua tâm." Bạn ấy đã lẫn lộn hai hình nào?
:::

::: figure fig:hat-check-shape {fig=q1-05-check-shape width=1}
Dành cho câu hỏi thứ nhất. Dấu cộng và dấu trừ là dấu của hàm.
:::
