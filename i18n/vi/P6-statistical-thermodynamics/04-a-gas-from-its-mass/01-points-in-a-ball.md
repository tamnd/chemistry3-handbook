---
title: Những điểm trong một quả cầu
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/01-points-in-a-ball.md
source_hash: eda7b018
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 1, ta đã cắt căn phòng thành những ô nhỏ rồi đếm chỗ. Ô to hay nhỏ là tuỳ ta. Điều đó không quan trọng, vì ta chỉ hỏi số cách tăng lên theo *thừa số* nào (@sec:thr-more-room). Bây giờ ta hỏi có *bao nhiêu* cách, và cỡ của ô trở nên quan trọng.

## Một cái hộp đếm không hết {#sec:mon-why-h}

Một nguyên tử trong hộp có bao nhiêu chỗ? Nếu mỗi chỗ là một điểm thì đếm không bao giờ hết. Giữa hai điểm luôn còn một điểm nữa. Tốc độ cũng thế. Vậy số cách sẽ vô tận, và entropy cũng vô tận.

::: figure fig:mon-why-h {fig=p6-04-count-states-in-a-box width=1}
Trái: một cái hộp mà mỗi điểm là một chỗ riêng. Bạn không bao giờ đếm xong. Phải: cũng cái hộp ấy với các mức của Q1. Các mức có số thứ tự, và bạn đếm được.
:::

Bạn cần một thứ nói cho bạn biết khi nào hai cách là khác nhau. Trong @fig:mon-why-h, hằng số Planck làm việc ấy. Nguyên tử trong hộp là một sóng, và giữa hai vách, sóng chỉ vừa khi có một số nguyên lần nửa bước sóng. Các trạng thái mang số 1, 2, 3 và cứ thế. Không có $h$ thì không có gì để đếm. Đây là chỗ duy nhất trong chương mà thuyết lượng tử bước vào, và ta chỉ cần một công thức của thuyết này.

## Một chiều {#sec:mon-one-direction}

Hãy bắt đầu với một chiều, từ vách này đến vách kia. Với một nguyên tử có khối lượng $m$ và một cái hộp dài $L$, các mức là (@eq:box-levels)
$$ \varepsilon_j = \frac{j^2h^2}{8mL^2}, \qquad j = 1, 2, 3, \ldots $$ {#eq:mon-one-level}

::: figure fig:mon-levels-one {fig=p6-04-levels-one-direction width=1}
Tám mức đầu tiên của một chiều, và bên cạnh là các thừa số Boltzmann của chúng. Trong hình này, bậc thấp nhất được vẽ lớn hơn thật rất nhiều để bạn nhìn ra từng mức. Trong một cái hộp thật, các mức nằm sát nhau đến nỗi không tờ giấy nào vẽ được.
:::

Trong @fig:mon-levels-one, khoảng cách lớn dần, giống như các số bình phương. Có bao nhiêu trạng thái nằm dưới một năng lượng $\varepsilon$? Trong một chiều, đó chính là số của trạng thái cuối cùng. Giải @eq:mon-one-level theo $j$, bạn được $j = L\sqrt{8m\varepsilon}/h$.

::: example ex:mon-one-direction (Số của một nguyên tử đang bay)
Một nguyên tử argon có khối lượng $m = \qty{39.95}{u} = \qty{6.634e-26}{kg}$. Hộp của nguyên tử dài $L = \qty{1.0}{cm}$. Ở $T = \qty{298.15}{K}$, năng lượng trung bình của một chiều là $\tfrac12kT = \qty{2.058e-21}{J}$. Trạng thái nào có năng lượng này?
$$ j = \frac{L\sqrt{8m\varepsilon}}{h} = \frac{\qty{0.010}{m}\times\sqrt{8\times\qty{6.634e-26}{kg}\times\qty{2.058e-21}{J}}}{\qty{6.626e-34}{J.s}} = \qty{4.99e8}{}. $$

*Nhìn lại.* Đó là trạng thái mang số năm trăm triệu. Mức thấp nhất có $8{,}3\times10^{-39}$ J, và đó là $2\times10^{-18}$ của $kT$. Vậy so với $kT$, các bậc của một nguyên tử đang bay gần như bằng không. (Ở đây ta tính năng lượng từ nguyên tử đứng yên, không phải từ mức thấp nhất. Chỗ chênh lệch cũng chính là cái gần như bằng không ấy.) Các phân tử ở Chương 3 có một hoặc hai cửa mở. Nguyên tử này có hàng trăm triệu cửa, chỉ trong một chiều.
:::

## Hai chiều {#sec:mon-two-directions}

Bây giờ hãy cho nguyên tử bay trên một mặt sàn. Mỗi chiều có một số, $j_x$ và $j_y$, và các năng lượng cộng lại. Với một mặt sàn vuông,
$$ \varepsilon = \frac{h^2}{8mL^2}\,(j_x^2 + j_y^2). $$

Hãy vẽ mỗi trạng thái thành một điểm trên giấy kẻ ô, với $j_x$ sang phải và $j_y$ lên trên. Tổng $j_x^2 + j_y^2$ là bình phương khoảng cách tính từ góc. Vậy *mọi trạng thái có cùng năng lượng đều nằm trên một đường tròn*, và mọi trạng thái thấp hơn nằm ở bên trong.

::: figure fig:mon-plane {fig=p6-04-points-in-a-plane width=1}
Các trạng thái của một mặt sàn vuông, vẽ thành điểm. Phần tư hình tròn có bán kính 10. Mỗi điểm sở hữu ô vuông nhỏ ở phía dưới bên trái mình. Có 69 điểm ở bên trong, và 69 ô vuông của chúng lấp gần kín phần tư ấy, có diện tích 78,5.
:::

Vì sao chỉ là một phần tư hình tròn? Vì các số bắt đầu từ 1. Số âm cho lại cùng một sóng với dấu ngược lại, và đó không phải là trạng thái mới.

Mỗi điểm sở hữu một ô vuông trên giấy, diện tích 1. Vậy số điểm gần bằng *diện tích*. Trong @fig:mon-plane có 69 điểm, còn diện tích của phần tư là $\tfrac14\pi\times10^2 = 78{,}5$. Phép đếm cho ít hơn, vì ô vuông nào bị đường cong cắt qua thì không được tính. Với bán kính 100, một chương trình đếm được 7754 điểm, và diện tích là 7854. Hai số chênh nhau 1,3 %. Đường cong dài ra theo bán kính, còn diện tích tăng theo bình phương của bán kính.

## Ba chiều {#sec:mon-three-directions}

Thêm một số nữa theo chiều lên cao, và các điểm lấp đầy góc của một căn phòng. Các trạng thái dưới $\varepsilon$ nằm trong *một phần tám quả cầu*. Bán kính $r$ của quả cầu lấy từ $r^2 = 8mL^2\varepsilon/h^2$, và mỗi điểm sở hữu một hình lập phương có thể tích 1.

::: figure fig:mon-ball {fig=p6-04-points-in-a-ball width=1 interactive=points-in-a-ball}
Các trạng thái của một hình lập phương, vẽ thành điểm. Ở đây chỉ vẽ những điểm cách góc nhiều nhất là 6. Chúng lấp đầy một phần tám quả cầu. Trong hình động, bạn xoay được nó và đổi được bán kính.
:::

@fig:mon-ball có bán kính 6. Dùng thể tích thay cho phép đếm thì tốt đến đâu? @fig:mon-count-volume trả lời cho các bán kính từ 3 đến 200. Với bán kính 10, đếm được 410, còn thể tích là $\tfrac18\times\tfrac43\pi\times10^3 = 524$. Với bán kính 100, hai số là 511 776 và 523 599. Chúng chênh nhau 2,3 %, còn với bán kính 200 thì chênh nhau 1,1 %. Bán kính gấp đôi thì sai số còn một nửa.

::: figure fig:mon-count-volume {fig=p6-04-count-against-volume width=1}
Số điểm đếm được chia cho thể tích của phần quả cầu, và chia cho diện tích của phần hình tròn. Cả hai tiến đến một khi bán kính tăng. Các điểm do một chương trình đếm.
:::

::: law law:mon-states-below (Các trạng thái dưới một năng lượng) {lean="none: dùng thể tích thay cho phép đếm, tốt khi bán kính lớn; bài đọc nêu sai số"}
Một nguyên tử có khối lượng $m$ ở trong một cái hộp có thể tích $V$. Số trạng thái của nguyên tử có năng lượng nhiều nhất là $\varepsilon$ bằng
$$ \frac{\pi}{6}\,\frac{V\,(8m\varepsilon)^{3/2}}{h^3}, $$ {#eq:mon-states-below}
khi con số này lớn.
:::

::: derivation der:mon-states-below (Một phần tám quả cầu) {lean="none: hình học, với thể tích quả cầu lấy từ F1"}
1. Thể tích của một phần tám quả cầu là $\tfrac18\times\tfrac43\pi r^3 = \tfrac{\pi}{6}\,r^3$.
2. Bán kính là $r = L\sqrt{8m\varepsilon}/h$. Vậy $r^3 = L^3\,(8m\varepsilon)^{3/2}/h^3$.
3. Hình lập phương có thể tích $V = L^3$.

Một cái hộp có ba cạnh khác nhau cũng cho kết quả ấy. Khi đó mỗi chiều có thang riêng, và quả cầu trở thành một quả trứng có ba nửa trục khác nhau. Thể tích của một phần tám quả trứng là $\tfrac{\pi}{6}$ nhân với tích của ba nửa trục. Tích của ba cạnh lại là $V$.
:::

Hình dạng của hộp đã biến mất. Chỉ còn lại thể tích. Thể tích gấp đôi thì số trạng thái gấp đôi. Đây chính là chỗ rộng tỉ lệ với $V$ mà ở Chương 1 ta đã tự tay đặt vào.

::: example ex:mon-litre-states (Một lít argon)
Trong lít khí của ta, một nguyên tử có bao nhiêu trạng thái dưới $\tfrac32kT$, năng lượng trung bình của một nguyên tử đang bay? Với $\varepsilon = \tfrac32kT = \qty{6.175e-21}{J}$ và $V = \qty{1.0e-3}{m^3}$,
$$ \frac{\pi}{6}\times\frac{\qty{1.0e-3}{m^3}\times(8\times\qty{6.634e-26}{kg}\times\qty{6.175e-21}{J})^{3/2}}{(\qty{6.626e-34}{J.s})^3} = \qty{3.38e29}{}. $$
Lít khí có $N = pV/(kT) = 2{,}43\times10^{22}$ nguyên tử. *Mỗi nguyên tử có hơn mười triệu trạng thái.*

*Nhìn lại.* Ta có được dùng thể tích thay cho phép đếm không? Bán kính là $8{,}6\times10^9$. Sai số vào khoảng 2 chia cho bán kính, nên còn nhỏ hơn nhiều so với một phần trăm triệu.
:::

::: check chk:mon-count-the-points
@fig:mon-check-points cho thấy một phần tư hình tròn có bán kính 5. Nó có bao nhiêu trạng thái? Điểm nằm trên đường cũng tính. Diện tích nói gì? Điểm (3, 4) và điểm (4, 3) đều nằm trên đường. Chúng có gì chung?
:::

::: figure fig:mon-check-points {fig=p6-04-check-count-the-points width=1}
Một phần tư hình tròn bán kính 5 trên giấy kẻ ô. Các trạng thái là những chỗ hai đường kẻ cắt nhau, trừ những chỗ nằm trên hai vách.
:::
