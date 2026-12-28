---
title: Mạnh như nhau
source: content/F7-symmetry-and-group-theory-in-chemistry/11-octahedra/03-the-same-strength.md
source_hash: 2d714ca4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai orbital d gặp các phối tử. Một orbital có bốn thuỳ và chạm vào bốn quả cầu. Orbital kia có hai thuỳ dài, chạm vào hai quả cầu bằng hai thuỳ ấy, và gặp bốn quả còn lại bằng cái vòng mỏng của mình. Bảng nói rằng cả hai cảm thấy các phối tử như nhau. Bây giờ hãy kiểm tra.

## Một quả cầu cảm thấy bao nhiêu? {#sec:oct-one-ball}

Hãy lấy một quả cầu và một đám mây d. Bạn chỉ được thay đổi hướng mà quả cầu đứng. Khi quả cầu đứng ở đầu một thuỳ dài của $z^2$, độ xen phủ lớn hết mức. Gọi nó là $S$. Bây giờ dời quả cầu đến chỗ khác, vẫn cách tâm như cũ. Độ xen phủ ở đó là bao nhiêu?

::: derivation der:oct-look-along (Nhìn dọc theo đường đến quả cầu) {lean="none: dùng quy tắc cùng hàng hoặc không gì cả, và năm hàm d của một trục khác"}
**Chọn trục của quả cầu.** Cho quả cầu đứng ở hướng $\mathbf n$. Hãy vẽ năm orbital d mới lấy $\mathbf n$ làm trục dài, thay cho $z$. Một trong số đó có các thuỳ dài nằm dọc theo $\mathbf n$. Gọi nó là $d_{\mathbf n}$.

**Orbital cũ là hỗn hợp của các orbital mới.** Một orbital d đã quay là hỗn hợp của năm orbital, và orbital của ta cũng vậy. Vậy $f = c\,d_{\mathbf n} + {}$ bốn orbital khác.

**Bốn orbital ấy chẳng cho gì.** Bốn orbital khác là các lá cỏ của trục mới. Mỗi lá đổi dấu trong một phép quay nào đó quanh $\mathbf n$, còn quả cầu thì không đổi. Vậy độ xen phủ của chúng với quả cầu bằng 0 (@prop:cmb-same-row). Chỉ $c\,d_{\mathbf n}$ là đáng kể, và độ xen phủ là $c\,S$.

**$c$ lớn bao nhiêu?** Hãy nhìn giá trị của mọi hàm này ở hướng $\mathbf n$. Bốn orbital khác có nút ở đó và cho 0. Nếu ta đo $d_{\mathbf n}$ sao cho nó có giá trị 1 ở đầu thuỳ dài, thì $f$ có giá trị $c$ ở đó. Vậy $c = f(\mathbf n)$.
$$ \text{độ xen phủ với quả cầu ở hướng } \mathbf n = f(\mathbf n)\,S $$ {#eq:oct-overlap}
:::

*Điều này đã được chứng minh cho mọi đám mây phối tử tròn quanh liên kết của nó.* Vậy bạn chỉ cần giá trị của năm hàm ở hướng của các quả cầu. Trên một mặt cầu có bán kính 1, với $x^2 + y^2 + z^2 = 1$, đó là:

| Orbital | giá trị ở hướng $(x, y, z)$ | trên $z$ | trên $x$ | trên $y$ |
| ---- | -------------------- | ---- | ---- | ---- |
| $z^2$ | $\tfrac12(2z^2 - x^2 - y^2)$ | 1 | −½ | −½ |
| $x^2-y^2$ | $\tfrac{\sqrt3}{2}(x^2 - y^2)$ | 0 | $\tfrac{\sqrt3}{2}$ | $-\tfrac{\sqrt3}{2}$ |
| $xy$ | $\sqrt3\,xy$ | 0 | 0 | 0 |
| $xz$ | $\sqrt3\,xz$ | 0 | 0 | 0 |
| $yz$ | $\sqrt3\,yz$ | 0 | 0 | 0 |

Các thừa số $\tfrac{\sqrt3}2$ và $\sqrt3$ làm cho cả năm đám mây lớn bằng nhau: mỗi đám mây chứa một electron trong toàn bộ không gian. Cái vòng của $z^2$ chỉ cao bằng nửa các thuỳ và có dấu ngược lại.

## Ba và ba {#sec:oct-three-three}

Một orbital d gặp sáu quả cầu cùng một lúc. Cộng sáu độ xen phủ thế nào đây? Không thể cộng từng cái một, vì các phối tử không hành động riêng lẻ. Chúng hành động như một tổ hợp.

::: definition def:oct-strength (Độ mạnh) {lean="none: một định nghĩa"}
*Độ mạnh* của một orbital $f$ thuộc nguyên tử ở giữa là tổng các bình phương của giá trị của nó ở hướng của mọi phối tử:
$$ s = f(\mathbf n_1)^2 + f(\mathbf n_2)^2 + \dots $$
Đơn vị là một phối tử đứng ở đầu một thuỳ dài của $z^2$.
:::

::: derivation der:oct-equal-strength (Vì sao phải lấy bình phương) {lean="none: tổng dài nhất cho một mũi tên có độ dài 1, làm ngay trên trang này"}
**Tổ hợp khớp nhất.** Hãy trộn các đám mây phối tử với các số $c_1, c_2, \dots$ có tổng bình phương bằng 1. Độ xen phủ của $f$ với hỗn hợp này là $S\,(c_1 f(\mathbf n_1) + c_2 f(\mathbf n_2) + \dots)$. Phần trong ngoặc là tích của hai mũi tên. Nó lớn nhất khi hai mũi tên cùng một hướng. Khi đó nó là độ dài của mũi tên thứ hai, tức là $\sqrt s$. Vậy độ xen phủ tốt nhất là $S\sqrt s$. Hỗn hợp cho độ xen phủ ấy có các số $f(\mathbf n_1), f(\mathbf n_2), \dots$, bỏ qua một thừa số. Đó chính là hình mẫu ở @der:oct-six-combinations.

**Cú đẩy.** Cho các mức của phối tử nằm sâu dưới mức của kim loại, và cho sự liên kết $\beta$ tăng theo độ xen phủ. Khi đó mức trên đi lên một đoạn bằng $\beta^2$ chia cho khoảng cách giữa hai mức, như trong câu hỏi cuối của phần *Bạn đã sẵn sàng chưa?* Vậy cú đẩy đi theo bình phương của độ xen phủ, tức là theo $s\,S^2$. *Độ mạnh gấp đôi thì cú đẩy gấp đôi.* Ta gọi cú đẩy của một phối tử đứng ở đầu một thuỳ dài là $e_\sigma$. Một orbital có độ mạnh $s$ bị đẩy đi $s\,e_\sigma$.
:::

Phần thứ nhất là chính xác, miễn là các phối tử không xen phủ với nhau. Phần thứ hai là một mô hình. Nó đúng nếu cú đẩy nhỏ so với khoảng cách giữa hai mức.

::: example ex:oct-three-and-three (Ba và ba)
*Orbital $z^2$.* Hai phối tử trên $z$ có giá trị 1. Bốn phối tử trên $x$ và $y$ có −½.
$$ s = 1^2 + 1^2 + 4\cdot\left(\tfrac12\right)^2 = 1 + 1 + 1 = 3 $$

*Orbital $x^2-y^2$.* Hai phối tử trên $z$ có 0, và bốn phối tử có $\pm\tfrac{\sqrt3}{2}$.
$$ s = 4\cdot\tfrac34 = 3 $$

*Ba orbital còn lại* có 0 ở cả sáu chỗ: $s = 0$.

Ba và ba. Hai orbital cảm thấy các phối tử như nhau, đến chữ số cuối cùng. Trong phần dự đoán, $z^2$ và $x^2 - y^2$ cùng đứng đầu, còn $xy$ đứng cuối.
:::

::: figure fig:oct-one-strength {fig=f7-11-two-shapes-one-strength width=1 interactive=two-shapes-one-strength}
Phần đóng góp của mỗi phối tử. Với $z^2$, hai phần lớn và bốn phần nhỏ. Với $x^2-y^2$, bốn phần bằng nhau và hai phần bằng 0. Cả hai đều cộng lại thành 3.
:::

::: figure fig:oct-squares {fig=f7-11-strength-as-squares width=0.85}
Các bình phương, từng chỗ một. Mỗi cột cũng cộng lại thành 1.
:::

Hãy nhìn các cột của @fig:oct-squares. Trong cột nào các số cũng cộng lại thành 1. Đó không phải là tình cờ, và nó làm cho cả phép cộng ngắn đi.

::: derivation der:oct-one-each (Mỗi phối tử cho đi đúng một) {lean="none: phép quay không làm thay đổi độ dài của một mũi tên"}
Hãy đặt một phối tử trên trục $z$. Ở đó, năm orbital d có các giá trị 1; 0; 0; 0; 0, và các bình phương cộng lại thành 1.

Bây giờ đặt phối tử ở một chỗ khác. Như thế cũng giống như để yên phối tử và quay năm orbital. Một phép quay trộn chúng bằng một ma trận giữ nguyên độ dài. Vậy năm giá trị là các phần của một mũi tên vẫn dài 1, và bình phương của chúng vẫn cộng lại thành 1.
:::

Vậy sáu phối tử có 6 để cho đi. Bộ $\mathrm t_{2g}$ không lấy gì. Còn lại hai orbital, và chúng là một cặp, nên chúng phải nhận bằng nhau. Mỗi orbital được 3, và không ai phải nhìn vào một thuỳ nào.

## Vì sao bảng chắc chắn đến thế {#sec:oct-why-sure}

Cặp này không có thành viên nào được ưu tiên. Ta chọn $z^2$ và $x^2 - y^2$ vì chúng dễ viết. Hãy lấy một hỗn hợp của hai orbital, $\cos\varphi$ của orbital này và $\sin\varphi$ của orbital kia. Ở $\varphi = 30°$, bạn được một lá cỏ trong mặt phẳng của $y$ và $z$. Ở 120°, bạn lại được hình dạng có cái vòng, nhưng các thuỳ dài của nó nằm dọc theo $x$. Mọi đám mây này đều có độ mạnh 3.

::: figure fig:oct-any-mixture {fig=f7-11-strength-of-any-mixture width=1 interactive=strength-of-any-mixture}
Độ mạnh của một hỗn hợp của $z^2$ và $x^2-y^2$ theo góc trộn. Phần đóng góp của ba cặp phối tử lên rồi xuống. Tổng của chúng đứng yên ở 3.
:::

*Vì sao đường này phải nằm ngang?* Độ mạnh của hỗn hợp chỉ chứa $\cos^2\varphi$, $\sin^2\varphi$ và $\cos\varphi\sin\varphi$. Một tổng như thế là một số cộng với một sóng lặp lại sau 180°. Nhưng phép quay 120° của hình bát diện quanh một đỉnh của hình lập phương đưa mỗi hỗn hợp đến hỗn hợp đứng xa hơn 120°. Các phối tử không nhận ra phép quay này, nên đường cong cũng phải lặp lại sau 120°. Một sóng lặp lại sau 180° không làm được như vậy, trừ khi chiều cao của nó bằng 0. Đó là điều mà chữ $\mathrm E$ trong bảng biết.

::: misconception mis:oct-looks-different (Trông khác nhau thì năng lượng khác nhau)
**Ý nghĩ ấy:** "Orbital $z^2$ chỉ chạm vào hai phối tử bằng các thuỳ của nó, còn $x^2-y^2$ chạm vào bốn. Vậy $z^2$ bị đẩy ít hơn và nằm thấp hơn."

**Sự thật:** Mỗi thuỳ trong hai thuỳ của $z^2$ dài hơn, và bình phương làm cho thứ dài được tính nhiều hơn. Cái vòng mang đến phần còn lại. Tổng của cả hai đều là 3 (@sec:oct-three-three).

Đây là một ý nghĩ hợp lí, vì hình vẽ cho thấy các thuỳ chứ không cho thấy bình phương của chúng. Chúng tôi không biết nghiên cứu nào về ý nghĩ này.
:::

::: figure fig:oct-error-lobe {fig=f7-11-error-lobe-means-high width=0.95}
Chỗ nhầm và cách sửa. Nếu đếm các thuỳ chạm vào phối tử, bạn được hai so với bốn. Nếu cộng các bình phương, bạn được ba so với ba.
:::

::: pitfall
"Cặp nằm trên bộ ba, vậy nó có năng lượng cao hơn giữa mọi loại láng giềng." Hai và ba thì đúng với mọi hình bát diện. Còn thứ tự chỉ đúng nếu cặp là bên gặp các phối tử. Trong hình lập phương có tám phối tử thì ngược lại (@exr:oct-cube-of-eight).
:::

::: figure fig:oct-check-xy {fig=f7-11-check-strength-of-xy width=0.85}
Cho phần tự kiểm tra: orbital $xy$ với bốn phối tử trên các trục, và với bốn phối tử trên các đường nằm giữa các trục.
:::

::: check chk:oct-strength
1. Hãy tính độ mạnh của $xy$ cho hai trường hợp của @fig:oct-check-xy. Trong trường hợp thứ hai, các phối tử đứng ở các hướng $(\pm\tfrac{1}{\sqrt2}, \pm\tfrac{1}{\sqrt2}, 0)$.
2. Một phối tử đứng ở hướng (1, 1, 1). Giá trị của nó cho $xy$, $xz$ và $yz$ đều là $\tfrac{1}{\sqrt3}$. Hai giá trị còn lại là bao nhiêu? Hãy dùng @der:oct-one-each, rồi kiểm tra bằng các công thức.
3. Hai trong sáu phối tử bỏ đi, hai phối tử trên $z$. Bây giờ $z^2$ có độ mạnh bao nhiêu?
4. Vì sao bạn không được cộng chính các giá trị, 1 + 1 − ½ − ½ − ½ − ½?
:::
