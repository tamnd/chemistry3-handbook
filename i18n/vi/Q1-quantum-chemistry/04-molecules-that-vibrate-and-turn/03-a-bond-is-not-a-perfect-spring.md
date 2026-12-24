---
title: Liên kết không phải là lò xo hoàn hảo
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/03-a-bond-is-not-a-perfect-spring.md
source_hash: 768001a6
translator: agent:vi-2026-12
reviewed_by: ""
---

Lò xo dài thêm gấp đôi thì kéo lại mạnh gấp đôi. Lúc đầu, hai nguyên tử rời xa nhau cũng làm đúng như thế. Nhưng ra xa hơn, lực hút yếu dần, và đến một khoảng cách nào đó thì mất hẳn. Phân tử đã vỡ. Một lò xo hoàn hảo thì không bao giờ vỡ được. Vậy parabol chỉ đúng ở gần đáy.

## Các bước nhỏ dần {#sec:vib-steps-shrink}

Hãy nhìn thung lũng thật của $\ce{H2}$. Ở phía trong, nó dốc hơn parabol, vì hai hạt nhân đẩy nhau. Ở phía ngoài, nó thoải hơn, và cuối cùng thì nằm ngang (@fig:vib-spring-and-real-curve). Một mức nằm ở trên cao có nhiều chỗ hơn là parabol cho nó. Nhiều chỗ hơn nghĩa là sóng dài hơn và bước nhỏ hơn. Vì thế càng lên gần đỉnh, các bậc càng chen sát vào nhau.

::: figure fig:vib-spring-and-real-curve {fig=q1-04-spring-and-real-curve width=0.95}
Năng lượng của hai nguyên tử H theo khoảng cách giữa chúng. Đường cong là một phép tính có hơn mười chữ số [@pachucki2010]. Parabol có cùng độ cong ở đáy. Đường chấm chấm là một công thức có thêm một con số, của Philip Morse [@wikipediamorse2026].
:::

Sự lệch khỏi những bước bằng nhau này là **tính phi điều hoà** của liên kết. Với $\ce{H2}$, chúng tôi đã giải phương trình sóng trong thung lũng chính xác, bằng một bảng 900 vị trí trong máy tính. Thung lũng chứa 15 mức, từ $v = 0$ đến 14. Bước đầu tiên là 4163 cm⁻¹ và bước cuối cùng là 619 (@fig:vib-steps-get-smaller). Bước đầu tiên đo được là 4161 cm⁻¹ [@dickenson2013]. Vậy phép tính đáng tin.

::: figure fig:vib-steps-get-smaller {fig=q1-04-steps-get-smaller width=0.95}
Cả 15 mức của $\ce{H2}$ trong thung lũng thật của nó, và bên cạnh là cái thang của một lò xo hoàn hảo có cùng đáy. Tính cho cuốn sách này từ đường cong của hình trước.
:::

## Thêm một con số {#sec:vib-first-correction}

Không ai muốn mang theo một bảng 15 mức cho mỗi phân tử. Nửa dưới của cái thang có một cách mô tả ngắn hơn, với một con số thứ hai.

::: law law:vib-anharmonic (Các mức của một liên kết thật, ở gần đáy) {evidence=lab:vib-co-and-its-lines lean="none: một công thức làm cho khớp với các vạch đo được, không phải một định luật của tự nhiên"}
Các năng lượng, tính theo số sóng, gần bằng
$$ \frac{E_v}{hc} = \tilde\omega_\mathrm{e}\left(v + \tfrac12\right) - \tilde\omega_\mathrm{e}x_\mathrm{e}\left(v + \tfrac12\right)^2 . $$ {#eq:vib-anharmonic}
Hằng số thứ nhất thuộc về độ cong ở điểm thấp nhất của thung lũng. Hằng số thứ hai thì nhỏ, ở phần lớn các liên kết nó bằng một hai phần trăm của hằng số thứ nhất.
:::

Đây là một *công thức làm cho khớp*. Có người đã đo các vạch, và công thức này có chỗ cho chúng. Nó tốt ở nơi nó đã được làm cho khớp, và bạn sẽ thấy nó thất bại.

Hãy lấy hai mức kề nhau trong @eq:vib-anharmonic rồi trừ đi. Bước từ $v$ lên $v + 1$ là
$$ \frac{E_{v+1} - E_v}{hc} = \tilde\omega_\mathrm{e} - 2\,\tilde\omega_\mathrm{e}x_\mathrm{e}\,(v + 1) . $$ {#eq:vib-step}
Vậy mỗi bước ngắn hơn bước trước một lượng như nhau, $2\,\tilde\omega_\mathrm{e}x_\mathrm{e}$. Vạch đầu tiên của một phân tử không cho ta $\tilde\omega_\mathrm{e}$. Nó nằm thấp hơn, cũng đúng lượng ấy.

## Vạch thứ hai sửa vạch thứ nhất {#sec:vib-second-line}

Một lò xo hoàn hảo mỗi lần chỉ hấp thụ ánh sáng để lên một bước. Một liên kết thật còn lên được hai bước cùng lúc, với một photon. Vạch như thế thì yếu, và nó nằm ở gần chỗ gấp đôi vạch thứ nhất.

::: example ex:vib-two-lines (Cái lò xo trong $\ce{HCl}$, một lần nữa)
$\ce{HCl}$ có vạch mạnh ở 2886 cm⁻¹ và một vạch yếu ở 5668 cm⁻¹, cả hai lấy từ các hằng số đo được [@huberherzberg2026]. Hai bước bằng nhau sẽ cho 5772. Bước thứ hai ngắn hơn bước thứ nhất $2\,\tilde\omega_\mathrm{e}x_\mathrm{e}$:
$$ \tilde\omega_\mathrm{e}x_\mathrm{e} = \frac{2 \times 2886 - 5668}{2} = 52\ \mathrm{cm}^{-1}. $$
Vậy $\tilde\omega_\mathrm{e} = 2886 + 2 \times 52 = 2990$ cm⁻¹. Ở đáy thung lũng, lò xo cứng hơn ta tưởng, theo bình phương của $2990/2886$:
$$ k_\mathrm{f} = 481 \times \left(\frac{2990}{2886}\right)^2 = \qty{516}{} \text{ N/m}. $$
:::

Làm lại như thế với $\ce{DCl}$, và bạn lại được 516 N/m. Đây chính là phép thử mà vạch đầu tiên không vượt qua. Nếu chỉ dùng vạch đầu tiên, $\ce{HCl}$ có 481 N/m còn $\ce{DCl}$ có 491, hai lò xo cho cùng một thung lũng. Có số hiệu chỉnh thì chỉ còn một lò xo.

## Cái thang kết thúc ở đâu? {#sec:vib-last-rung}

@eq:vib-step mời bạn đi tiếp. Nếu mỗi bước ngắn đi một lượng như nhau, thì có một bậc mà ở đó bước bằng không. Ở đó phân tử rã ra, và tổng của mọi bước là năng lượng phá vỡ nó. Vậy chỉ hai vạch của một phổ sẽ cho ta độ bền của liên kết!

Hãy thử với $\ce{H2}$, với 4401 và 121,3 cm⁻¹. Bước bằng không ở $v + 1 = 4401/242{,}7 = 18{,}1$, nên phải có chừng 18 mức. Đầu cùng của cái thang nằm ở $\tilde\omega_\mathrm{e}^2/(4\,\tilde\omega_\mathrm{e}x_\mathrm{e})$, chừng 39 900 cm⁻¹ hay 477 kJ/mol trên đáy. Các con số đúng là 15 mức và 458 kJ/mol.

::: figure fig:vib-last-rung {fig=q1-04-last-rung width=0.95}
Độ lớn của mỗi bước trong $\ce{H2}$ theo số thứ tự của nó. Hai hằng số cho đường thẳng. Trong mười một bước, nó đúng đến 4 phần trăm. Sau đó các bước thật tụt xuống dưới đường thẳng, và đường thẳng chạm số không quá muộn.
:::

Thế là tốt hay xấu? Năng lượng cao hơn 4 phần trăm, chỉ từ hai con số đo ở gần đáy. Nếu coi là một phỏng đoán thì nó tốt. Nếu coi là một phép đo thì nó không dùng được, và @fig:vib-last-rung cho thấy vì sao. Công thức chỉ biết phần thấp nhất của thung lũng. Ở gần đỉnh, lực hút giữa hai nguyên tử tắt dần theo cách riêng của nó. Ba bước cuối cùng ngắn hơn nhiều so với đường thẳng nói. Ở các phân tử khác, sai lệch có thể lớn hơn, về phía trên hoặc phía dưới.

::: check chk:vib-anharmonic
1. Một liên kết có $\tilde\omega_\mathrm{e} = 1000$ và $\tilde\omega_\mathrm{e}x_\mathrm{e} = 10$ cm⁻¹. Ba bước đầu tiên của nó ở đâu?
2. Tính theo phần trăm, vì sao vạch của $\ce{DCl}$ ở gần $\tilde\omega_\mathrm{e}$ của nó hơn là vạch của $\ce{HCl}$?
3. Khi một liên kết thật leo lên cái thang, khoảng cách trung bình giữa hai hạt nhân dài ra, ngắn đi, hay giữ nguyên? Hãy nhìn @fig:vib-spring-and-real-curve.
:::
