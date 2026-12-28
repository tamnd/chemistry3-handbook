---
title: Tổng đường chéo
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/04-the-sum-of-the-diagonal.md
source_hash: fdc42178
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người cùng làm về một phân tử, trong hai căn phòng. Cả hai viết ma trận của cùng một phép gương. Họ đem ra so, và không có con số nào khớp. Có phải một trong hai người đã nhầm? Không hề. Họ đã vẽ trục theo hai hướng khác nhau. Trong hai ô vuông ấy có một thứ bắt buộc phải khớp, và thứ ấy tính nhẩm được.

## Nó không đổi khi bạn xoay trục {#sec:mtx-trace}

Hãy cộng các số trên đường chéo, từ phía trên bên trái đến phía dưới bên phải. Tổng này có tên là *vết* và kí hiệu là tr. Trong @fig:mtx-turn-axes, một cái gương đứng yên, còn bạn xoay các trục của mình. Cả bốn số đều thay đổi. Hãy nhìn tổng.

::: figure fig:mtx-turn-axes {fig=f7-05-turn-your-own-axes width=1 interactive=turn-your-own-axes}
Cùng một phép gương, viết với các trục khác. Bốn số thì chạy lung tung, còn tổng đường chéo thì không.
:::

Một cuốn sách chỉ biết nói "hãy nhìn" thì là sách dở. Chuyện gì xảy ra với một ma trận khi bạn đổi trục? Cho $\mathsf{Q}$ là ma trận tính các số mới của một điểm từ các số cũ của nó. Có người đưa cho bạn một điểm viết bằng số mới. Trước hết hãy trở về số cũ, bằng $\mathsf{Q}^{-1}$. Sau đó làm phép ấy, bằng $\mathsf{D}$. Rồi lại đi đến số mới, bằng $\mathsf{Q}$. Đọc từ phải sang, đó là $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$. Bạn đã biết dạng này: đó là chuyến đi vòng quanh mô hình ở @sec:mtb-walk-round.

::: derivation der:mtx-trace-stays (Tổng đường chéo không đổi)
*Trước hết là một điều nhỏ về hai ma trận.* Hãy nhân hai ô vuông chứa chữ, và chỉ nhìn đường chéo:
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & \cdot \\ \cdot & cq + ds \end{pmatrix}, \qquad \begin{pmatrix} p & q \\ r & s \end{pmatrix}\begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} pa + qc & \cdot \\ \cdot & rb + sd \end{pmatrix} . $$
Cả hai tổng đều gồm cùng bốn tích $ap$, $br$, $cq$ và $ds$. Vậy $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \operatorname{tr}(\mathsf{B}\mathsf{A})$, kể cả khi $\mathsf{A}\mathsf{B}$ và $\mathsf{B}\mathsf{A}$ là hai ma trận khác nhau.

*Bây giờ hãy dùng nó.* Lấy $\mathsf{Q}$ làm ma trận thứ nhất và $\mathsf{D}\mathsf{Q}^{-1}$ làm ma trận thứ hai. Trong tổng đường chéo, hai ma trận này được đổi chỗ cho nhau:
$$ \operatorname{tr}(\mathsf{Q}\,\mathsf{D}\mathsf{Q}^{-1}) = \operatorname{tr}(\mathsf{D}\mathsf{Q}^{-1}\,\mathsf{Q}) = \operatorname{tr}\mathsf{D} . $$ {#eq:mtx-trace}

Với những ô vuông lớn hơn, bước thứ nhất cũng thế, chỉ nhiều chữ hơn. Bạn sẽ làm nó ở @exr:mtx-trace-product.
:::

::: lean der:mtx-trace-stays
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho các ma trận vuông cỡ bất kì. Hai ma trận có thể đổi chỗ cho nhau trong tổng đường chéo, và $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$ có cùng tổng với $\mathsf{D}$, với mỗi $\mathsf{Q}$ có đường về.
:::

::: definition def:mtx-character (Đặc biểu của một phép) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một bộ ma trận, tổng đường chéo của $\mathsf{D}(R)$ là **đặc biểu của phép** $R$, kí hiệu $\chi(R)$. Trong một bộ khác, cũng phép ấy có đặc biểu khác.
:::

Chữ này là chữ khi của tiếng Hi Lạp. Ta sẽ thường nói "tổng đường chéo", vì tên này cho biết phải làm gì. Từ Chương 6 trở đi, chữ ngắn sẽ tiện hơn.

## Mỗi lớp một tổng {#sec:mtx-class-sum}

Dạng $\mathsf{Q}\mathsf{D}\mathsf{Q}^{-1}$ còn có cách đọc thứ hai. Bây giờ cho $\mathsf{Q}$ là ma trận của một phép $Q$ trong chính nhóm ấy. Khi đó $QRQ^{-1}$ là một phép thuộc lớp của $R$ (@def:mtb-class), và ma trận của nó là $\mathsf{D}(Q)\,\mathsf{D}(R)\,\mathsf{D}(Q)^{-1}$. Theo @eq:mtx-trace, nó có cùng tổng với $R$.

*Trong mỗi bộ ma trận, mọi phép của một lớp có cùng một tổng.* Đó là lí do ta đã bỏ công tìm các lớp ở Chương 4. Bạn tính một phép của mỗi lớp, và thế là xong các phép còn lại.

::: figure fig:mtx-same-sum {fig=f7-05-same-sum-in-a-class width=1}
Ba phép gương của ammonia, cho $x$ và $y$ và cho ba nguyên tử. Các ma trận khác nhau, các tổng thì không.
:::

Với ba mũi tên $x$, $y$ và $z$, bạn có thể đi xa hơn và tìm tổng cho mọi phép trong mọi phân tử, một lần là xong. Hãy đặt mũi tên $z$ của bạn dọc theo trục của phép ấy. Bạn được làm thế, vì cái tổng không để ý. Khi đó ma trận là ma trận của @eq:mtx-turn, với số 1 ở phía dưới bên phải cho phép quay và số −1 cho phép quay phản xạ. Phép gương là phép quay phản xạ với góc 0°, còn phép nghịch đảo là phép quay phản xạ với góc 180°.

::: proposition prop:mtx-trace-of-moves (Tổng cho ba mũi tên) {lean="none: cộng đường chéo của một ma trận"}
Với các mũi tên $x$, $y$ và $z$, tổng đường chéo là
$$ \chi = 2\cos\theta + 1 \ \text{ cho phép quay góc } \theta, \qquad \chi = 2\cos\theta - 1 \ \text{ cho phép quay góc } \theta \text{ rồi soi gương ngang trục.} $$
:::

| Phép | $E$ | $C_2$ | $C_3$ | $C_4$ | $C_6$ | $\sigma$ | $i$ | $S_3$ | $S_4$ | $S_6$ |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tổng | 3 | −1 | 0 | 1 | 2 | 1 | −3 | −2 | −1 | 0 |

: Tổng đường chéo cho ba mũi tên. Trục có thể chỉ theo hướng nào cũng được.

Bạn không cần học thuộc bảng này. Hãy tự nhủ "hai lần cosin, và cộng một nếu bàn tay phải vẫn là bàn tay phải", và trong hai giây bạn có con số nào cũng được.

::: figure fig:mtx-sum-angle {fig=f7-05-sum-against-angle width=1}
Tổng theo góc quay. Đường cong phía trên dành cho phép quay, đường cong phía dưới dành cho phép quay có soi gương. Các điểm là những phép mà các phân tử hay có nhất.
:::

::: pitfall pit:mtx-equal-sums (Tổng bằng nhau thì là cùng một phép)
$C_4$ và $\sigma$ đều có tổng 1. $C_2$ và $S_4$ đều có tổng −1. Vậy cái tổng nói ít hơn ma trận. Một lớp có một tổng, nhưng một tổng có thể thuộc về hai lớp. Nếu bạn phải phân biệt $C_4$ với một phép gương, hãy hỏi thêm dấu của thể tích.
:::

::: figure fig:mtx-error-sum {fig=f7-05-error-trace-is-angle width=1}
Hai ma trận có cùng một tổng. Một là phép quay, một là phép gương.
:::

## Ở lại hay đi {#sec:mtx-stay-or-go}

Bây giờ đến những ô vuông lớn. Với chín mũi tên trên phân tử nước, bạn không muốn viết 81 số chỉ để lấy chín số trên đường chéo. Và bạn không cần làm thế. Trong @fig:mtx-nine-by-nine, một nguyên tử rời chỗ thì có ô vuông nhỏ nằm ngoài đường chéo.

::: proposition prop:mtx-stay-or-go (Ở lại hay đi) {lean="none: đếm các ô vuông nhỏ trên đường chéo"}
Với ba mũi tên trên mỗi nguyên tử, tổng đường chéo bằng số nguyên tử ở lại chỗ của mình nhân với tổng cho ba mũi tên. Một nguyên tử rời chỗ thì không thêm gì.
:::

::: figure fig:mtx-diagonal {fig=f7-05-diagonal-only width=1}
Chỉ những gì ở lại mới nằm trên đường chéo. Hai nguyên tử hydrogen đã đi, nên nguyên tử oxygen phải trả lời thay cho cả ba.
:::

::: example ex:mtx-water-nine (Chín mũi tên trên phân tử nước, trong bốn dòng)
*$E$:* cả ba nguyên tử ở lại, và mỗi nguyên tử cho 3. Tổng là $3 \times 3 = 9$.

*$C_2$:* chỉ nguyên tử oxygen ở lại. Phép quay nửa vòng cho −1. Tổng là −1.

*$\sigma(xz)$:* gương này đứng cắt ngang mặt phẳng phân tử. Chỉ nguyên tử oxygen ở lại, và phép gương cho 1. Tổng là 1.

*$\sigma(yz)$:* gương này chính là mặt phẳng phân tử. Cả ba nguyên tử nằm trong đó và ở lại. Tổng là $3 \times 1 = 3$.

*Kết quả:* 9; −1; 1; 3. *Kiểm tra lại.* Một chương trình đã dựng bốn ô vuông với đủ 81 số và cộng các đường chéo, và kết quả cũng như vậy.
:::

Đó là bốn ma trận với 324 số, còn bạn chỉ viết ra bốn số. Ở Chương 8, bốn số này sẽ cho biết nước rung thế nào.

Những nguyên tử nào ở lại? Những nguyên tử nằm *trên* yếu tố đối xứng: trên trục, trong gương, tại tâm. Với $C_n$, hãy nhìn dọc theo trục. Với $\sigma$, hãy xem những nguyên tử nào nằm trong mặt phẳng. Với $i$ và mọi $S_n$ kể từ $S_3$, chỉ có nguyên tử ở tâm mới ở lại được, vì phần soi gương đảo ngược trục.

::: figure fig:mtx-stay-ammonia {fig=f7-05-stay-or-go-in-ammonia width=1 interactive=stay-or-go-in-ammonia}
Ammonia và một phép của mỗi lớp. Nguyên tử nào ở lại thì có một cái vòng. Phía dưới là các tổng cho bốn nguyên tử và cho cả mười hai mũi tên.
:::

::: figure fig:mtx-bf3 {fig=f7-05-check-sum-without-matrix width=1}
Cho phần tự kiểm tra: boron trifluoride và bốn phép của nó.
:::

::: check chk:mtx-trace
1. Boron trifluoride có mười hai mũi tên. Hãy tìm tổng cho bốn phép trong @fig:mtx-bf3 mà không viết ma trận.
2. Trong bộ 2 × 2 cho $x$ và $y$ của ammonia, tổng của $E$, $C_3$ và $\sigma$ là bao nhiêu? Làm sao lấy được chúng từ bảng cho ba mũi tên?
3. Máy tính đưa cho bạn một ma trận 3 × 3 có chín con số xấu xí. Đường chéo là 0,11; −0,32 và 0,21, và thể tích mang dấu cộng. Đó là phép nào?
4. Với một phân tử, có người tìm được tổng 2 cho một phép gương và 4 cho một phép gương khác, tính với các mũi tên trên mọi nguyên tử. Hai phép gương ấy có thể thuộc cùng một lớp không?
:::
