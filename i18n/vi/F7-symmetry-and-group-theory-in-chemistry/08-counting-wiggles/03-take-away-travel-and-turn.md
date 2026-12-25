---
title: Lấy đi phần dời chỗ và phần quay
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/03-take-away-travel-and-turn.md
source_hash: 792116ca
translator: agent:vi-2026-12
reviewed_by: ""
---

$3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$: dòng này chứa chín kiểu chuyển động của nước, và chỉ ba trong số đó là dao động. Ba kiểu nào? Nhìn các con số thì không thấy được. Nhưng sáu kiểu kia bạn biết tên từng kiểu. Ba kiểu đưa phân tử đi dọc theo $x$, $y$ hoặc $z$, và ba kiểu làm nó quay. Tìm các hàng của chúng, gạch bỏ, và những gì còn lại là câu trả lời.

## Các hàng của việc dời chỗ {#sec:wig-travel}

Khi cả phân tử bước một bước theo $x$, mọi nguyên tử nhận cùng một mũi tên nhỏ. Vậy kiểu "dời chỗ theo $x$" xử sự với mỗi phép đúng như một mũi tên $x$. Bạn không cần tính gì, vì bảng đã ghi sẵn ở bên phải: trong $\mathrm{C_{2v}}$, mũi tên $z$ nằm ở hàng $\mathrm{A_1}$, $x$ ở $\mathrm{B_1}$ và $y$ ở $\mathrm{B_2}$ (@fig:wig-tables). Việc dời chỗ có đặc biểu của ba mũi tên, và với nước đó là 3; −1; 1; 1.

## Các hàng của việc quay {#sec:wig-turning}

Chuyển động quay quanh $z$ không phải là một mũi tên thẳng. Nó là một chiều đi vòng, nên hãy vẽ nó thành một mũi tên cong. Nó xử sự thế nào với một phép? Hãy lấy một bánh xe đang quay trên trục của nó và nhìn nó trong gương.

Nếu gương nằm phẳng bên dưới bánh xe, để trục xe đứng thẳng trên mặt gương, thì bánh xe trong gương quay cùng chiều. Nếu gương dựng đứng và chứa trục xe, thì bánh xe trong gương quay ngược chiều. Với một mũi tên thẳng dọc theo trục thì ngược lại: gương nằm phẳng lật nó chúc xuống, còn gương dựng đứng để nó yên như cũ.

Vậy với các chuyển động quay, bạn lấy đặc biểu của các mũi tên và đổi dấu ở những phép biến bàn tay phải thành bàn tay trái:
$$ \chi_\mathrm{turn} = \chi_{xyz} \ \text{ với } E \text{ và các phép quay}, \qquad \chi_\mathrm{turn} = -\chi_{xyz} \ \text{ với } \sigma,\ i \text{ và } S_n . $$ {#eq:wig-turn}
Với nước, đó là 3; −1; −1; −1, tức là $\mathrm{A_2} + \mathrm{B_1} + \mathrm{B_2}$. Lần này bảng cũng ghi sẵn rồi: hãy tìm $R_x$, $R_y$ và $R_z$.

::: proposition prop:wig-take-away (Dao động là phần còn lại) {lean="none: một phép trừ các đặc biểu, cùng với der:wig-three-n-minus-six"}
$$ \Gamma_\mathrm{vib} = \Gamma_{3N} - \Gamma_\mathrm{travel} - \Gamma_\mathrm{turn} . $$ {#eq:wig-take-away}
Phần dời chỗ (travel) có các hàng của $x$, $y$ và $z$, phần quay (turn) có các hàng của $R_x$, $R_y$ và $R_z$. Với một phân tử thẳng, hãy bỏ chuyển động quay quanh chính đường thẳng của nó.
:::

::: figure fig:wig-take-away {fig=f7-08-take-away-table width=1}
Nước, từ chín xuống ba. Mỗi dòng của bảng được trừ khỏi dòng bên trên.
:::

::: example ex:wig-water (Nước rung theo 2A₁ + B₂)
*Mọi chuyển động* (@ex:wig-count-water): $3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$.

*Dời chỗ:* $\mathrm{A_1} + \mathrm{B_1} + \mathrm{B_2}$. Còn lại $2\mathrm{A_1} + \mathrm{A_2} + \mathrm{B_1} + 2\mathrm{B_2}$.

*Quay:* $\mathrm{A_2} + \mathrm{B_1} + \mathrm{B_2}$. Còn lại
$$ \Gamma_\mathrm{vib} = 2\mathrm{A_1} + \mathrm{B_2} . $$

*Kiểm tra lại.* Ba kiểu, đúng như $3N - 6$ nói. Không hàng nào xuống dưới 0. Nếu bạn phải lấy đi một hàng không có ở đó, thì đã có một đặc biểu sai.

*Điều đó có nghĩa gì?* Trong hai kiểu rung của nước, không phép nào của phân tử làm thay đổi điều gì: lúc nào phía bên trái cũng làm đúng như phía bên phải. Kiểu thứ ba đổi dấu với phép quay nửa vòng và với gương nằm giữa hai nguyên tử hydrogen: bên trái đang kéo thì bên phải đang đẩy. Danh sách đo được có cả hai loại: hai vạch ghi $\mathrm{A_1}$, ở 1595 và 3657 cm⁻¹, và một vạch ghi $\mathrm{B_2}$, ở 3756 cm⁻¹ [@cccbdbfundamentals2022].
:::

::: figure fig:wig-patterns {fig=f7-08-patterns-of-water width=1 interactive=patterns-of-water}
Ba kiểu rung của nước. Mũi tên của các nguyên tử hydrogen dài hơn mũi tên của nguyên tử oxygen, vì hydrogen rất nhẹ. Mũi tên thật của nguyên tử oxygen còn ngắn hơn nữa. Ở đây nó được vẽ dài hơn để bạn nhìn thấy.
:::

::: figure fig:wig-under-mirror {fig=f7-08-pattern-under-a-mirror width=1}
Kiểu $\mathrm{B_2}$ và cái gương nằm giữa hai nguyên tử hydrogen. Mỗi mũi tên trở lại với dấu ngược. Cả kiểu rung được nhân với −1, và đó chính là đặc biểu ghi trong bảng.
:::

## Một cặp chung nhau một chỗ {#sec:wig-pairs}

Bây giờ đến ammonia, và câu đố ở đầu chương.

::: example ex:wig-ammonia (Ammonia: sáu dao động ở bốn chỗ)
*Mọi chuyển động:* số nguyên tử ở lại là 4; 1 và 2, nên $\chi_{3N} = 12,\ 0,\ 2$ và $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$ (@sec:wig-classes).

*Dời chỗ:* $z$ nằm ở $\mathrm{A_1}$, còn $x$ và $y$ cùng đứng ở $\mathrm{E}$. *Quay:* $R_z$ nằm ở $\mathrm{A_2}$, còn $R_x$ và $R_y$ cùng đứng ở $\mathrm{E}$.

*Còn lại:*
$$ \Gamma_\mathrm{vib} = (3 - 1)\,\mathrm{A_1} + (1 - 1)\,\mathrm{A_2} + (4 - 2)\,\mathrm{E} = 2\mathrm{A_1} + 2\mathrm{E} . $$

*Kiểm tra lại:* $2 \times 1 + 2 \times 2 = 6 = 3 \times 4 - 6$.

*Bao nhiêu chỗ?* Bốn: mỗi $\mathrm{A_1}$ một chỗ và mỗi $\mathrm{E}$ một chỗ. Các chỗ đo được là 950 và 3337 cm⁻¹ cho $\mathrm{A_1}$, còn 1627 và 3444 cm⁻¹ cho $\mathrm{E}$.
:::

Vì sao hai kiểu rung của một hàng $\mathrm{E}$ lại nằm ở cùng một chỗ? Hãy nhìn một kiểu trong @fig:wig-pair và quay phân tử 120°. Các lò xo chẳng bị sao cả, nên kiểu rung đã quay cũng là một dao động, và nó có cùng tần số. Nhưng đó không phải là kiểu mà bạn có lúc đầu. Nó là một hỗn hợp của hai kiểu trong cặp. Nếu hai kiểu ấy có tần số khác nhau, thì một hỗn hợp của chúng không giữ được hình dạng: phần này sẽ chạy trước phần kia. Mà kiểu rung đã quay thì giữ được hình dạng của mình. Vậy hai tần số bằng nhau.

::: figure fig:wig-pair {fig=f7-08-pair-that-mixes width=1 interactive=pair-that-mixes}
Hai dao động kéo dãn của ammonia trong hàng $\mathrm{E}$, và phép quay 120° biến kiểu thứ nhất thành gì: −0,50 của kiểu thứ nhất và 0,87 của kiểu thứ hai.
:::

::: figure fig:wig-six-at-four {fig=f7-08-ammonia-six-at-four width=1}
Cả sáu kiểu rung của ammonia, hai kiểu đứng một mình và hai cặp, đặt phía trên cái thước có các chỗ đo được.
:::

Điều này mạnh hơn bạn tưởng. Chúng ta không biết các lò xo, và không giải một phương trình nào. Vậy mà ta biết chắc hai tần số không chỉ gần nhau mà *bằng nhau*, chừng nào phân tử còn cái trục bậc ba của nó. Hãy thay một nguyên tử hydrogen bằng một nguyên tử khác, và cái trục biến mất. Khi đó không còn gì giữ cặp ấy lại với nhau nữa, và nó tách ra thành hai vạch.

::: misconception mis:wig-pair-once (Một cặp của hàng E là một dao động)
**Ý nghĩ ấy:** "$2\mathrm{A_1} + 2\mathrm{E}$ có bốn chữ cái, vậy ammonia có bốn dao động. Nhưng $3N - 6$ là sáu. Vậy công thức có chỗ sai."

**Sự thật:** Chữ $\mathrm{E}$ đại diện cho *hai* kiểu rung và chữ $\mathrm{T}$ cho ba kiểu. Con số đầu tiên trong hàng của bảng, dưới phép $E$, cho biết là bao nhiêu. Máy đo cho thấy một chỗ cho cả cặp, vì hai tần số của cặp bằng nhau. Vậy "có bao nhiêu dao động?" và "có bao nhiêu chỗ?" là hai câu hỏi với hai câu trả lời.

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Rất dễ mắc nó, vì chữ cái lấy từ hàng, mà hàng thì trông như một thứ duy nhất.

**Một phép thử cho chính bạn.** Sau mỗi lần đếm, hãy nhân mỗi chữ cái với con số đầu tiên của hàng ấy rồi cộng lại. Nếu tổng không phải là $3N - 6$ hay $3N - 5$, hãy xem lại. @sec:wig-pairs cho thấy cả hai kiểu rung của một chữ cái.
:::

::: figure fig:wig-error-pair {fig=f7-08-error-pair-counted-once width=1}
Cùng một phép đếm, một lần tính mỗi chữ cái là một, và một lần nhân với con số đầu tiên của hàng.
:::

::: figure fig:wig-error-take-away {fig=f7-08-error-forgot-to-take-away width=1}
Một lỗi nữa cũng dễ mắc: đọc danh sách của cả chín chuyển động như thể đó là danh sách các dao động. Sáu trong chín chuyển động không có lò xo nào.
:::

## Làm cả hai bước một lúc {#sec:wig-short-way}

Nếu phải đếm nhiều phân tử, bạn có thể lấy đi phần dời chỗ và phần quay *trước khi* đi tìm các hàng. Với một phép quay, hai phần ấy có cùng đặc biểu, nên hai trong số các nguyên tử ở lại bị dùng hết. Với một phép có soi gương, hai phần ấy trái dấu nhau, và không mất gì cả:
$$ \chi_\mathrm{vib}(R) = \begin{cases} (n - 2)(2\cos\theta + 1) & \text{với } E \text{ và các phép quay,} \\ n\,(2\cos\theta - 1) & \text{với } \sigma,\ i \text{ và } S_n . \end{cases} $$ {#eq:wig-short}
Ở đây $n$ là số nguyên tử ở lại. Công thức này dành cho những phân tử không thẳng.

::: example ex:wig-sf6 (Sulfur hexafluoride trong hai dòng)
*Ai ở lại?* 7; 1; 1; 3; 3; 1; 1; 3; 1; 5 (@sec:wig-sf6). *Với @eq:wig-short:*
$$ \chi_\mathrm{vib} = 15,\ 0,\ 1,\ 1,\ -1,\ -3,\ 0,\ 3,\ -1,\ 5 . $$
Với lớp thứ ba, $6C_2'$, đó là $(1 - 2)\times(-1) = 1$.

*Các hàng.* Hãy lấy hàng $\mathrm{T_{2g}}$ có các đặc biểu 3; 0; 1; −1; −1; 3; 0; 1; −1; −1. Tổng trên 48 phép là
$$ 45 + 0 + 6 - 6 + 3 - 9 + 0 + 18 + 6 - 15 = 48 , $$
vậy hàng này có mặt một lần. Làm tương tự, bạn tìm được
$$ \Gamma_\mathrm{vib} = \mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}} . $$

*Kiểm tra lại:* $1 + 2 + 3 + 6 + 3 = 15 = 3 \times 7 - 6$. Mười lăm dao động ở sáu chỗ. Cơ sở dữ liệu có đúng sáu chỗ, từ 347 đến 948 cm⁻¹, và mỗi chỗ mang đúng cái hàng mà bạn đã tìm ra.
:::

::: figure fig:wig-give-the-row {fig=f7-08-check-give-the-row width=1}
Cho phần tự kiểm tra: ba dao động của formaldehyde. Phân tử nằm trong mặt phẳng $yz$, và $x$ chĩa thẳng vào bạn. Dấu chấm trong vòng tròn là mũi tên về phía bạn, và dấu chéo trong vòng tròn là mũi tên ra xa bạn.
:::

::: check chk:wig-take-away
1. Hãy cho mỗi kiểu trong ba kiểu rung ở @fig:wig-give-the-row cái hàng của nó. Dùng bảng của $\mathrm{C_{2v}}$ trong @fig:wig-tables.
2. Với phép nghịch đảo, một mũi tên thẳng làm gì, và một mũi tên cong làm gì?
3. Một phân tử thuộc $\mathrm{C_{3v}}$ có $\Gamma_\mathrm{vib} = 3\mathrm{A_1} + 3\mathrm{E}$. Đó là bao nhiêu dao động, ở bao nhiêu chỗ, và phân tử có bao nhiêu nguyên tử?
4. Có người tìm được $\Gamma_{3N}$ của một phân tử gấp khúc thuộc $\mathrm{C_{2v}}$, trong đó chỉ có một $\mathrm{A_2}$, và cho rằng đó là một dao động. Thật ra nó là gì?
:::
