---
title: Hai nấc thang và một muối
source: content/P7-electrochemistry/05-the-nernst-equation/05-two-rungs-and-a-salt.md
source_hash: 346da09d
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao đếm các ion bạc khi một lít nước chỉ có một phần triệu gam ion ấy? Bạn không đếm. Bạn để hai điện cực đứng yên, rồi đọc khoảng cách giữa chúng.

## Một kim loại, năm nấc thang {#sec:nst-one-metal-five-rungs}

Bạc có mặt nhiều lần trong bảng thế điện cực. Kim loại trần trong ion của nó có 0,799 V, còn khi có lớp phủ silver chloride thì có 0,222 V. Đó là một kim loại khác chăng? Không. Vẫn là bạc ấy, vẫn là bậc ấy của ion ấy. Lớp phủ chỉ quyết định trong nước có *bao nhiêu* ion bạc.

::: derivation der:nst-coated-metal (Nấc thang của một kim loại có lớp phủ) {lean="none: định luật Nernst, thay tích số tan vào"}
*Câu hỏi.* Một lá bạc có lớp phủ là muối $\ce{AgX}$, đứng trong nước có $\ce{X-}$ với hoạt độ bằng một. Thế của nó bằng bao nhiêu?

*Ion đi qua ranh giới* là $\ce{Ag+}$, dù có lớp phủ hay không. Vậy @eq:nst-metal vẫn đúng: $E = E^\circ(\ce{Ag+}/\ce{Ag}) + \frac{RT}{F}\ln a(\ce{Ag+})$.

*Cái gì quyết định lượng ion?* Muối quyết định. Khi nghỉ, $a(\ce{Ag+})\,a(\ce{X-}) = K_\mathrm{sp}$. Với $a(\ce{X-}) = 1$ thì ion bạc có hoạt độ $K_\mathrm{sp}$.

*Kết quả.*
$$ E^\circ(\ce{AgX}/\ce{Ag}) = E^\circ(\ce{Ag+}/\ce{Ag}) + \frac{RT}{F}\ln K_\mathrm{sp}. $$ {#eq:nst-coated-metal}
:::

Tập P2 đã dùng một cặp như thế để tìm $K_\mathrm{sp}$ của silver chloride (@ex:ele-silver-chloride). Bây giờ bạn thấy vì sao cách này dùng được cho mọi muối và mọi bạn cặp lấy ion bạc đi. Nó cũng dùng được cho một bạn cặp tan trong nước. Ammonia giữ một ion bạc giữa hai phân tử, và khi ammonia cùng sản phẩm đều có hoạt độ bằng một, chỉ còn lại $10^{-7{,}24}$ ion bạc tự do. (Chỉ trên giấy thôi. Một hỗn hợp như thế có những nguy hiểm riêng, và phòng thí nghiệm không bao giờ cất giữ nó: @sec:hold-the-metal.)

::: figure fig:nst-silver-hub {fig=p7-05-silver-hub width=1}
Một kim loại với năm bạn cặp. Mỗi bạn cặp để lại một hoạt độ khác của ion bạc tự do, và điều đó quyết định nấc thang. Cứ mỗi luỹ thừa của mười thì nấc thang thấp hơn 59 mV. Các hằng số là của Tập P2 [@wagman1968; @wagman1969].
:::

| Bạn cặp ở hoạt độ bằng một | $\ce{Ag+}$ tự do | $E^\circ$, V |
| --- | --- | --- |
| không có, ion bạc ở hoạt độ bằng một | $1$ | 0,799 |
| ammonia | $10^{-7{,}24}$ | 0,371 |
| chloride | $10^{-9{,}75}$ | 0,222 |
| bromide | $10^{-12{,}27}$ | 0,073 |
| iodide | $10^{-16{,}07}$ | −0,152 |

Lớp phủ bromide hay iodide kéo bạc xuống dưới 0,1 V, đến gần hydrogen. Với iodide thì còn xuống dưới cả hydrogen. Khi ấy bạc, thứ kim loại quý, sẽ cho electron của mình cho một acid. Nó không kém quý hơn trước. Nó chỉ gặp một anion rất thèm ion của nó.

::: example ex:nst-silver-iodide (Muối bạc ít tan nhất)
Có bao nhiêu silver iodide tan trong nước sạch?

*Hai nấc thang.* $0{,}799$ V cho ion và $-0{,}152$ V cho lớp phủ. Khoảng cách là 951 mV.

*Luỹ thừa của mười.* $951/59{,}16 = 16{,}07$, vậy $K_\mathrm{sp} = 10^{-16{,}07} = 8{,}5\times10^{-17}$.

*Nước sạch.* Cả hai ion đều từ muối mà ra, nên mỗi ion có $\sqrt{K_\mathrm{sp}} = \qty{9.2e-9}{mol/L}$.

*Tính bằng gam.* Silver iodide có 235 g/mol, vậy đó là 2,2 µg trong một lít.

*Khi có iodide.* Với 1 mol/L iodide, chỉ còn $8{,}5\times10^{-17}$ mol/L ion bạc *tự do*. Khi ấy một micrôlít chứa khoảng 51 ion.
:::

Năm mươi mốt ion trong một micrôlít, mà điện cực vẫn có một thế rõ ràng ư? Ở đây bạn phải cẩn thận. Dòng qua lại của 51 ion không thể giữ một kim loại ở trạng thái nghỉ khi có vết bẩn và đồng hồ quấy rầy. Chính lớp phủ làm việc đó. Một nguyên tử bạc ở mặt ngoài gặp một ion iodide, và một đơn vị của muối mọc thêm hoặc mất đi. Ion iodide thì có rất nhiều. Với định luật, dòng qua lại đi theo lối nào cũng như nhau, vì khi nghỉ chỉ các tổng là đáng kể.

::: figure fig:nst-check-which-product {fig=p7-05-check-which-product width=1}
Cho câu hỏi 1. Một lá bạc trong 1 mL dung dịch chloride hoặc iodide, mỗi dung dịch 0,01 mol/L, trong khi silver nitrate nhỏ vào. Thế của lá bạc theo lượng silver nitrate đã thêm. Tính không kể đám mây.
:::

## Cái thang biết động đậy {#sec:nst-ladder-that-moves}

Cặp ion sắt có 0,770 V, và bạc có 0,799 V. Vậy ion bạc lấy electron của $\ce{Fe^2+}$, và kim loại bạc mọc ra. Bảng nói như vậy. Khoảng cách chỉ là 29,6 mV, đáng giá một hệ số 3,2.

::: example ex:nst-silver-and-iron (Ai cho ai?)
$\ce{Ag+ + Fe^2+ <=> Ag + Fe^3+}$, với 0,7993 V cho bạc và 0,7697 V cho sắt ở 25 °C.

*Hằng số.* $\ln K = 29{,}6/25{,}693 = 1{,}152$, vậy $K = 3{,}2$.

*Lấy hai loại ion sắt bằng nhau.* Khi ấy cặp sắt đứng ở 0,770 V. Điện cực bạc có $0{,}7993 + 0{,}0592\lg a(\ce{Ag+})$. Hai bên ngang nhau ở $a(\ce{Ag+}) = 1/3{,}2 = 0{,}32$.

*Dưới mức ấy* phản ứng chạy theo chiều ngược lại. Với 0,01 mol/L ion bạc, lá bạc ở 0,681 V. Lúc này $\ce{Fe^3+}$ lấy electron của kim loại, và bạc tan ra.
:::

::: figure fig:nst-ladder-that-moves {fig=p7-05-ladder-that-moves width=1}
Nấc thang của bạc xuống thấp khi ion của nó trở nên hiếm, còn nấc thang của cặp sắt đứng yên ở chỗ mà tỉ số của chúng giữ nó. Ở hoạt độ bạc 0,32, thứ tự đổi chỗ. Tính từ định luật.
:::

Vậy cái thang của các thế điện cực chuẩn là ảnh chụp của một khoảnh khắc, khi mọi hoạt độ đều bằng một. Hai nấc thang cách nhau 1 V thì giữ thứ tự ở gần như mọi dung dịch. Hai nấc thang cách nhau 30 mV thì không. Trước khi nói bên nào thắng, hãy hỏi giữa chúng có bao nhiêu luỹ thừa của mười.

## Chuẩn hay điều kiện? {#sec:nst-standard-or-formal}

Tập A1 có một con số thứ hai cho mỗi cặp, thế điều kiện (@def:rdx-formal-potential). Nó ứng với các *nồng độ* bằng nhau trong một dung dịch thật. Bây giờ ta tính được một phần của chỗ chênh, vì ta biết đám mây làm gì:
$$ E^{\circ\prime} = E^\circ + \frac{RT}{zF}\ln\frac{\gamma_\text{ox}}{\gamma_\text{red}}. $$ {#eq:nst-formal}

::: example ex:nst-formal-iron (Hai loại ion sắt trong một đám mây)
$\ce{Fe^3+}$ và $\ce{Fe^2+}$ đứng trong một dung dịch có $I_m = 0{,}010$ mol/kg. Thế điều kiện cách thế chuẩn bao xa?

*Điện tích.* Logarit của $\gamma$ đi theo bình phương của điện tích, 9 so với 4. Chỗ chênh lớn gấp năm lần chỗ chênh của một điện tích đơn.

*Định luật giới hạn.* $\ln\gamma$ của một điện tích đơn là $-0{,}1175$. Vậy độ dời là $25{,}693\times5\times(-0{,}1175) = \qty{-15.1}{mV}$.

*Với cỡ ion 0,50 nm.* $25{,}693\times5\times(-0{,}1009) = \qty{-13.0}{mV}$.
:::

::: figure fig:nst-formal-shift {fig=p7-05-formal-shift width=1}
Đám mây dời thế điều kiện của cặp sắt và của ion bạc đi bao xa. Đường gạch đứt: định luật giới hạn. Đường liền: cỡ ion 0,50 nm. Tính cho 25 °C.
:::

Với ion bạc, cũng dung dịch ấy chỉ cho −2,6 mV. Ion có ba điện tích mất nhiều nhất, nên đám mây làm cho $\ce{Fe^3+}$ bớt ham electron. Có hai điều không nằm trong phép tính này. Ở 0,1 mol/kg, hai công thức đã lệch nhau 16 mV, nên ở đó đừng tin công thức nào. Và những anion *gắn* vào ion sắt làm dời thế đi xa hơn nhiều so với bất cứ đám mây nào. Vì thế Tập A1 nói rằng một thế điều kiện không ghi tên acid của nó thì chẳng có giá trị gì.

Khi nào bạn dùng số nào? Nếu bạn biết các hoạt độ, hãy lấy thế chuẩn. Nếu bạn chỉ biết mình đã cân bao nhiêu, và dung dịch chứa nhiều một muối khác, hãy lấy thế điều kiện cho *chính dung dịch này*. Khi ấy đám mây như nhau ở mọi giọt, và định luật Nernst dùng được với nồng độ.

::: check chk:two-rungs-and-a-salt
1. Trong @fig:nst-check-which-product, đường cong nào là iodide, và đường nào là chloride? Bạn nhận ra điều đó thế nào ở trước bước nhảy, và thế nào ở chính bước nhảy?
2. Một bảng có $-0{,}152$ V cho bạc với silver iodide và 0,073 V cho bạc với silver bromide. $K_\mathrm{sp}$ của iodide nhỏ hơn bao nhiêu lần?
3. Trên giấy, ammonia đi vào dung dịch của một lá bạc trần đứng trong ion của nó. Thế tăng hay giảm?
4. Vì sao đám mây dời thế của $\ce{Fe^3+}/\ce{Fe^2+}$ nhiều gấp năm lần thế của $\ce{Ag+}/\ce{Ag}$?
:::
