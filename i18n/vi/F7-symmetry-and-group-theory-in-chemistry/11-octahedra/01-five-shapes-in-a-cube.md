---
title: Năm hình dạng trong một hình lập phương
source: content/F7-symmetry-and-group-theory-in-chemistry/11-octahedra/01-five-shapes-in-a-cube.md
source_hash: b1cd7031
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tưởng tượng bạn cầm một hình lập phương bằng bìa trong tay. Giữ nó giữa hai ngón tay, ở điểm giữa của hai mặt đối nhau. Quay một phần tư vòng thì nó trở lại như cũ. Bây giờ giữ nó ở hai đỉnh đối nhau. Một phần tư vòng không khớp nữa, nhưng một phần ba vòng thì khớp. Ở điểm giữa của hai cạnh đối nhau, chỉ nửa vòng mới khớp.

## Một hình lập phương, ba loại trục {#sec:oct-cube}

Hình lập phương có ba trục đi qua các mặt, bốn trục đi qua các đỉnh và sáu trục đi qua các cạnh. Hình bát diện cũng có đúng các trục ấy, vì các đỉnh của nó nằm ở điểm giữa các mặt của hình lập phương. Vậy ba trục đi qua các mặt là $x$, $y$ và $z$, và sáu phối tử ngồi trên đó.

::: figure fig:oct-cube-axes {fig=f7-11-cube-with-its-axes width=1 interactive=cube-with-its-axes}
Hình lập phương, và hình bát diện bên trong. Ba trục đi qua các mặt, bốn trục đi qua các đỉnh và sáu trục đi qua các cạnh.
:::

Lá cỏ bốn thuỳ rất hợp với trục đi qua các mặt: quay một phần tư vòng quanh trục ấy thì lá trở lại, chỉ có cộng và trừ đổi chỗ cho nhau. Nó hoàn toàn không hợp với trục đi qua các đỉnh. Phép quay 120° đưa lá sang một mặt phẳng khác. Đó là lí do vì sao trong hình bát diện, không lá cỏ nào đứng riêng một mình được.

## Ai đi vào ai {#sec:oct-who}

Tên của các orbital d là những công thức ngắn. Tên $xy$ nói rằng đám mây này là cộng ở nơi $x$ và $y$ cùng dấu, và là trừ ở nơi chúng khác dấu. Tên $x^2 - y^2$ nói là cộng gần trục $x$ và trừ gần trục $y$. Tên đầy đủ của $z^2$ là $2z^2 - x^2 - y^2$: cộng gần trục $z$, và trừ trong cái vòng quanh trục ấy.

::: figure fig:oct-five-signs {fig=f7-11-five-signs-of-d width=1}
Năm đám mây d với các dấu, và các trục. Ba đám mây có thuỳ nằm giữa các trục, hai đám mây có thuỳ nằm trên trục.
:::

Bạn chỉ cần có thế, vì làm một phép với một công thức thì dễ. Mỗi phép của hình lập phương đưa trục này đến trục khác. Nó đổi chỗ các chữ $x$, $y$ và $z$, và đặt dấu trừ trước vài chữ. Không thể xảy ra điều gì khác.

*Các tích.* Hãy lấy phép quay một phần tư vòng quanh trục $x$. Nó đưa trục $y$ đến $z$, và $xy$ thành $xz$. Tích của hai chữ khác nhau vẫn là tích của hai chữ khác nhau, trong cả 48 phép. Có ba tích như thế: $xy$, $xz$ và $yz$. Chúng đi vào nhau, có thể kèm một dấu, và không bao giờ rời khỏi vòng của mình.

::: figure fig:oct-turn-xy {fig=f7-11-turn-xy-into-xz width=1 interactive=turn-xy-into-xz}
Quay một phần tư vòng quanh trục $x$ thì lá cỏ $xy$ thành lá cỏ $xz$.
:::

*Các bình phương.* Trong $x^2 - y^2$ và $2z^2 - x^2 - y^2$, dấu trừ trước một chữ không làm gì cả. Chỉ việc đổi chỗ các chữ là đáng kể. Hãy quay 120° quanh đỉnh (1, 1, 1): $x$ đi đến $y$, $y$ đến $z$, và $z$ đến $x$. Khi đó $x^2 - y^2$ thành $y^2 - z^2$.

Nhưng trong danh sách năm orbital d không có $y^2 - z^2$. Thiếu mất cái gì chăng? Không. Nó là một hỗn hợp của hai cái đang có:
$$ y^2 - z^2 = -\tfrac12\,(x^2 - y^2) - \tfrac12\,(2z^2 - x^2 - y^2) . $$ {#eq:oct-third-leaf}
Hãy tính tổng này trên giấy: $x^2$ mất đi, $y^2$ có một lần, và $z^2$ có với −1. Bạn đã biết điều này từ ammonia. Một thành viên của cặp, khi bị quay, là hỗn hợp của hai thành viên và không có gì khác (@fig:cmb-does-it-behave).

::: figure fig:oct-three-fold {fig=f7-11-three-fold-turn-of-d width=1 interactive=three-fold-turn-of-d}
Phép quay 120° quanh một đỉnh của hình lập phương. Ba lá cỏ đi vòng tròn. Trong cặp, mỗi thành viên thành một hỗn hợp của cả hai.
:::

Vậy hình dạng có cái vòng không kì lạ như vẻ ngoài của nó. Có ba lá cỏ với các thuỳ nằm trên trục: $x^2 - y^2$, $y^2 - z^2$ và $z^2 - x^2$. Cộng cả ba thì bạn được 0. Vậy chỉ có hai trong số đó là độc lập. Theo thói quen, người ta lấy $x^2 - y^2$ làm cái thứ nhất. Cái thứ hai là tổng của hai lá:
$$ (z^2 - x^2) + (z^2 - y^2) = 2z^2 - x^2 - y^2 . $$
Tập I2 kể chuyện này bằng hình vẽ và điện tích (@sec:cfs-z-squared).

::: figure fig:oct-why-z-squared {fig=f7-11-why-z-squared-is-two width=1}
Hai lá làm thành hình dạng có cái vòng. Trên trục $z$, cả hai đều là cộng. Trên $x$ và trên $y$, chỉ một trong hai lá có thuỳ, và các thuỳ trừ nối lại thành một cái vòng.
:::

## Viết thành một dãy đặc biểu {#sec:oct-characters}

::: derivation der:oct-five-into-two-and-three (Năm là hai và ba) {lean="none: năm tổng đường chéo, làm ngay trên trang này"}
**Mỗi phép là một ma trận có năm hàng.** Đường chéo của nó nói mỗi hàm còn lại bao nhiêu ở chỗ cũ. Tổng đường chéo là đặc biểu (@prop:mtx-stay-or-go).

**Mỗi lớp lấy một phép quay.**

| | $xy$ | $xz$ | $yz$ | $x^2-y^2$ | $z^2$ | tổng |
| ---------------------- | ---- | ---- | ---- | ---- | ---- | ---- |
| $E$ | 1 | 1 | 1 | 1 | 1 | 5 |
| $C_3$: $x \to y \to z \to x$ | 0 | 0 | 0 | −½ | −½ | −1 |
| $C_2'$: $x \leftrightarrow y$, $z \to -z$ | 1 | 0 | 0 | −1 | 1 | 1 |
| $C_4$: $x \to y$, $y \to -x$ | −1 | 0 | 0 | −1 | 1 | −1 |
| $C_2$: $x \to -x$, $y \to -y$ | 1 | −1 | −1 | 1 | 1 | 1 |

Với $C_3$, số −½ thứ nhất nằm trong @eq:oct-third-leaf. Số thứ hai bạn tìm theo cùng cách: $2x^2 - y^2 - z^2$ có $-\tfrac12$ lần $2z^2 - x^2 - y^2$ trong nó.

**Cắt bảng làm đôi.** Không phép nào đưa một trong ba hàm đầu thành một trong hai hàm cuối. Vậy mỗi phần có dãy số riêng. Ba hàm đầu cộng lại thành 3; 0; 1; −1; −1, và đó là hàng $\mathrm{T_2}$. Hai hàm cuối cộng lại thành 2; −1; 0; 0; 2, và đó là hàng $\mathrm{E}$.

**Tâm.** Phép nghịch đảo đổi dấu $x$, $y$ và $z$ cùng một lúc. Tích của hai chữ không nhận ra điều đó. Cả năm hàm đều là hàm chẵn và nhận chữ g nhỏ.
$$ \text{năm orbital d} = \mathrm{e_g} + \mathrm{t_{2g}} $$
:::

::: figure fig:oct-five-characters {fig=f7-11-five-characters width=1}
Năm số trên đường chéo của một phép quay trong mỗi lớp, và tổng của chúng.
:::

::: example ex:oct-count-of-d (Cũng điều ấy, tìm từ dãy số)
Giả sử bạn chỉ có dãy 5; −1; 1; −1; 1 và bảng của 24 phép quay (@fig:apt-octahedron). Hãy đếm từng hàng bằng @prop:apt-reduction. Đừng quên mỗi lớp có bao nhiêu phép quay: 1; 8; 6; 6; 3.

- $\mathrm{A_1}$: $(5 - 8 + 6 - 6 + 3)/24 = 0$.
- $\mathrm{A_2}$, với 1; 1; −1; −1; 1: $(5 - 8 - 6 + 6 + 3)/24 = 0$.
- $\mathrm{E}$, với 2; −1; 0; 0; 2: $(10 + 8 + 0 + 0 + 6)/24 = 1$.
- $\mathrm{T_1}$, với 3; 0; −1; 1; −1: $(15 + 0 - 6 - 6 - 3)/24 = 0$.
- $\mathrm{T_2}$, với 3; 0; 1; −1; −1: $(15 + 0 + 6 + 6 - 3)/24 = 1$.

Một cặp và một bộ ba. *Kiểm tra:* $2 + 3 = 5$. Còn số 0 của $\mathrm{A_1}$ nói rằng không orbital d nào, và không hỗn hợp nào của chúng, ở nguyên như cũ trong mọi phép của hình bát diện.
:::

Bạn đã biết gì về năng lượng? Hãy đặt quanh nguyên tử *bất cứ thứ gì* có đối xứng của hình bát diện: sáu phối tử, tám phối tử, hay cả một tinh thể. Năm orbital d có nhiều nhất hai mức, một mức cho ba orbital và một mức cho hai. Điều này chắc chắn, và không cần biết một lực nào. *Mức nào cao hơn, và cao hơn bao nhiêu, thì bạn chưa biết.*

::: pitfall
Chữ hoa là tên của hàng và của trạng thái, chữ thường là tên của orbital (@prop:cmb-names-in-small-letters). Chữ $\mathrm{e}$ ở đây là tên của một hàng có hai thành viên. Nó không liên quan gì đến điện tích hay kí hiệu của electron.
:::

::: figure fig:oct-check-kind {fig=f7-11-check-which-kind width=0.85}
Cho phần tự kiểm tra: một đám mây tròn, một đám mây p và một đám mây d ở giữa hình bát diện.
:::

::: check chk:oct-shapes
1. Ba đám mây trong @fig:oct-check-kind thuộc về những hàng nào của hình bát diện? Hãy cho mỗi hàng chữ g hoặc u nhỏ của nó.
2. Phép quay một phần tư vòng quanh trục $z$ biến $yz$ thành gì? Còn phép nửa vòng quanh chính trục ấy thì sao?
3. Một người bạn nói: "Phép quay 120° đưa $z^2$ thành $x^2$, mà $x^2$ không phải là orbital d. Vậy phép quay này không được phép." Bạn trả lời thế nào?
4. Một nguyên tử nằm giữa các láng giềng có đối xứng của hình bát diện, và có người đo được ba năng lượng khác nhau cho các electron d của nó. Bạn nghi ngờ điều gì?
:::
