---
title: Hai chiếc đèn không sơn màu
source: content/M3-materials-chemistry/06-conductors-and-gaps/01-two-lamps-without-paint.md
source_hash: a0b3a564
translator: agent:vi-2026-12
reviewed_by: ""
---
Vỏ đèn trong suốt. Vậy màu phải được làm ra ở bên trong, trong một tinh thể nhỏ hơn một milimét. Tinh thể làm được gì với một màu? Bạn đã biết một nửa câu trả lời. Nó có thể *lấy* ánh sáng. Ở đây bạn gặp nửa còn lại.

## Màu là một năng lượng {#sec:jnc-colour-energy}

Hãy nhìn ánh sáng của hai chiếc đèn qua một cách tử, thứ trải ánh sáng ra theo bước sóng. Đèn xanh lam sáng mạnh nhất ở gần 467 nm, đèn đỏ ở gần 623 nm. Photon là một gói ánh sáng, và năng lượng của nó giảm khi bước sóng tăng (@eq:fla-packet). Với $E_\mathrm{ph}$ là năng lượng của một photon và $\lambda$ là bước sóng,

$$
E_\mathrm{ph} = \frac{hc}{\lambda} .
$$ {#eq:jnc-colour}

Bạn dùng được nó mà không cần luỹ thừa nào của mười. Hãy viết bước sóng bằng nanômét, lấy 1240 chia cho nó, và bạn có số electronvôn. Con số chính xác là 1239,84 eV nm.

::: example ex:jnc-red-and-blue (Bốn chiếc đèn, bốn năng lượng)
*Một cô giáo ở Bồ Đào Nha và một đồng nghiệp ở trường đại học ghi lại bước sóng điển hình của bốn điốt: 467, 567, 586 và 623 nm [@andre2014]. Một photon của mỗi chiếc có năng lượng bao nhiêu?*

*Chia.* $1239{,}84/467 = 2{,}65$ eV cho chiếc xanh lam. Cũng như thế, 567 nm cho 2,19 eV, 586 nm cho 2,12 eV, và 623 nm cho 1,99 eV.

*Bằng lời.* Một photon của đèn xanh lam đem theo nhiều năng lượng hơn photon của đèn đỏ một phần ba, vì $2{,}65/1{,}99 = 1{,}33$.

*Nhìn lại.* Các bước sóng đi theo chiều ngược lại với cùng một số lần: $623/467 = 1{,}33$. Nếu hai số lần của bạn khác nhau thì bạn đã chia ngược.
:::

::: figure fig:jnc-colour-energy {fig=m3-06-colour-is-an-energy width=1}
Một dải ánh sáng có hai thang. Phía trên là bước sóng, phía dưới là năng lượng của một photon. Các dấu là bốn điốt của [@andre2014].
:::

Trong @fig:jnc-colour-energy có một cái bẫy. Hai thang chạy ngược chiều nhau, và chỉ một trong hai có thể có các bước đều. Ở đây đó là bước sóng. Vì vậy dấu của 2 và 3 eV nằm xa nhau, còn dấu của 3 và 4 eV sẽ nằm gần nhau.

## Vùng cấm lấy ánh sáng và vùng cấm cho ánh sáng {#sec:jnc-takes-gives}

Tinh thể có vùng cấm thì lấy một photon khi photon ấy mang ít nhất bằng vùng cấm. Một electron đi lên vùng trống và để lại một lỗ trống phía sau. Vì thế mà silicon trông xám và gallium phosphide trông có màu cam (@sec:mse-edge).

Bây giờ hãy cho cuốn phim chạy ngược. Một electron ở vùng trên, và một lỗ trống ở vùng dưới. Electron rơi xuống chỗ trống. Năng lượng của nó phải đi đâu đó, và nó có thể rời đi thành *một photon*. Khi ấy photon có năng lượng vào khoảng bằng vùng cấm,

$$
E_\mathrm{ph} \approx E_\mathrm{g} .
$$ {#eq:jnc-photon-gap}

::: figure fig:jnc-in-and-out {fig=m3-06-light-in-light-out width=1}
Một vùng cấm, dùng theo hai cách. Bên trái, ánh sáng đi vào và làm ra một electron và một lỗ trống. Bên phải, hai thứ ấy gặp nhau, và ánh sáng đi ra.
:::

Trông như ảnh trong gương, nhưng có một chỗ khác. Tinh thể *lấy* ánh sáng thì không kén chọn. Photon nào ở trên vùng cấm cũng được, nên silicon lấy cả đỏ, lục lẫn lam. Tinh thể *cho* ánh sáng thì kén. Trước khi rơi, electron đã va đập mà xuống đến đáy của vùng trên, trong một khoảng thời gian ngắn hơn nhiều so với lúc nó chờ để rơi. Lỗ trống thì đã lên đến đỉnh của vùng dưới. Vậy cú rơi lúc nào cũng sâu bằng khoảng vùng cấm, dù trước đó electron có bao nhiêu năng lượng. Đó là lí do ánh sáng của điốt có một màu, còn ánh sáng của sợi dây nóng có đủ mọi màu.

"Khoảng" là một từ cẩn thận. Các hạt tải điện rung lắc vì nhiệt, nên ánh sáng trải rộng ra một chút. Rộng bao nhiêu?

::: example ex:jnc-width (Màu sắc nét đến đâu?)
*Trong một mô hình đơn giản, photon của một tinh thể ấm có các năng lượng nằm trong một cái bướu rộng khoảng $1{,}8\,k_\mathrm{B}T$. Ở 300 K, ánh sáng của đèn xanh lam và của đèn đỏ rộng bao nhiêu nanômét?*

*Bề rộng tính theo năng lượng.* $1{,}8 \times 0{,}02585\ \mathrm{eV} = 0{,}0465$ eV. Hai đèn như nhau.

*Bề rộng tính theo tỉ lệ.* Với xanh lam, đó là $0{,}0465/2{,}655 = 0{,}0175$ của năng lượng. Một phần nhỏ của năng lượng thì cũng là một phần nhỏ như thế của bước sóng. Vậy ánh sáng rộng $0{,}0175 \times 467 = 8{,}2$ nm.

*Đỏ.* $0{,}0465/1{,}990 = 0{,}0234$, và $0{,}0234 \times 623 = 14{,}6$ nm.

*Nhìn lại.* Ánh sáng của đèn thật thì rộng hơn. Bách khoa toàn thư ghi 24 đến 27 nm cho ba màu [@wikipedialightemittingdiode2026]. Vậy nhiệt giải thích một phần của bề rộng. Phần còn lại do tinh thể, và Mục 6.5 nói vì sao. Bề rộng 27 nm vẫn là nhỏ khi đặt cạnh 300 nm mà mắt nhìn thấy.
:::

## Hai cách hỏi về vùng cấm {#sec:jnc-two-ways-plan}

Bây giờ bạn có một cách tìm vùng cấm của tinh thể trong đèn: nhìn màu của nó rồi chia. Cách này hỏi các photon.

Có cách thứ hai, và nó hỏi các electron. Muốn nâng một electron qua vùng cấm thì phải có ai đó trả. Trong đèn, pin trả, và một electron đi qua 1 V thì lấy của pin 1 eV. Vậy đèn có vùng cấm 2,65 eV hẳn phải cần khoảng 2,65 V, và đèn có 1,99 eV thì khoảng 1,99 V. Bảng dưới đây cho thấy bốn chiếc đèn từ phòng thực hành của một trường học. Quy tắc ấy gần đúng, và *gần* là từ đáng chú ý.

| Màu | Bước sóng / nm | Điện áp lúc bắt đầu sáng / V |
| --- | ---: | ---: |
| đỏ | 623 | 1,78 |
| cam | 586 | 1,90 |
| lục | 567 | 2,00 |
| xanh lam | 467 | 2,45 |

Đây là các giá trị điển hình từ [@andre2014]. Muốn hiểu vì sao điện áp lại dính dáng đến vùng cấm, bạn phải biết trong tinh thể có gì, và điện áp nằm ở đâu trong đó. Việc ấy cần hai mục. Rồi ta trở lại cái bảng này với một cây thước.

::: check chk:jnc-which-gap
1. Một tinh thể có vùng cấm 2,3 eV. Khi electron rơi qua vùng cấm, nó cho bước sóng nào, và đó là màu gì? Hãy dùng @fig:jnc-colour-energy.
2. Cũng tinh thể ấy nằm trong ánh sáng trắng. Nó lấy những photon nào, và những photon nào đi qua?
3. Một chiếc đèn cho ánh sáng 940 nm. Bạn có nhìn thấy không? Tinh thể của nó có vùng cấm bao nhiêu?
:::

::: figure fig:jnc-check-gap {fig=m3-06-check-which-gap width=1}
Dành cho câu hỏi tự kiểm tra: những màu mà mắt nhìn thấy, với năng lượng ở phía dưới. Ba vùng cấm được đánh dấu A, B và C, và mỗi dấu thuộc về một câu hỏi hoặc không thuộc về câu nào.
:::
