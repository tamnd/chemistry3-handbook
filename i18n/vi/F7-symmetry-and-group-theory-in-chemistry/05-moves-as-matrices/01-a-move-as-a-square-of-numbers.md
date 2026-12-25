---
title: Mỗi phép là một ô vuông chứa số
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/01-a-move-as-a-square-of-numbers.md
source_hash: 9760d137
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một tờ giấy kẻ ô và viết lên đó các chữ cái đầu trong tên bạn, ở một chỗ xa tâm tờ giấy. Bây giờ quay tờ giấy một phần ba vòng. Điểm mực nào cũng đã dời chỗ, và không có hai điểm nào dời giống nhau. Bạn sẽ nghĩ rằng muốn tả điều này thì cần một danh sách dài. Bạn chỉ cần bốn số.

## Hãy hỏi ba mũi tên {#sec:mtx-columns}

Lí do nằm ở cách ta nói một điểm ở đâu. "Ba sang phải và hai lên trên" nghĩa là: đi ba lần dọc theo mũi tên $x$, tức là một bước sang phải, và hai lần dọc theo mũi tên $y$, tức là một bước lên trên. Khi tờ giấy quay, hai mũi tên quay cùng với mọi thứ in trên đó. Điểm ấy vẫn là ba lần mũi tên thứ nhất và hai lần mũi tên thứ hai. Vậy nếu bạn biết hai mũi tên đã đi đâu, thì bạn biết mọi điểm đã đi đâu.

::: figure fig:mtx-where-arrows {fig=f7-05-where-the-arrows-go width=1 interactive=where-the-arrows-go}
Hai mũi tên trước và sau một phép quay. Đầu của mũi tên $x$ cho cột thứ nhất, đầu của mũi tên $y$ cho cột thứ hai. Hãy quay chúng, và theo dõi bốn số.
:::

Trong không gian còn có mũi tên thứ ba, $z$, hướng về phía bạn khi tờ giấy nằm trên bàn và bạn nhìn từ trên xuống. Khi đó ô vuông có ba cột.

::: derivation der:mtx-columns (Các cột là ảnh của các mũi tên) {lean="none: một điểm là một tổng các bước, và một phép cứng giữ nguyên các bước ấy"}
Cho một phép $R$ đưa các mũi tên $x$, $y$ và $z$, mỗi mũi tên dài một bước, đến ba mũi tên mới. Một phân tử và các phép của nó có một điểm đứng yên, đó là tâm, và mọi mũi tên bắt đầu từ đó.

*Viết điểm ấy thành các bước.* Muốn đến một điểm có các số $x$, $y$, $z$ thì đi $x$ bước dọc theo mũi tên thứ nhất, $y$ bước dọc theo mũi tên thứ hai và $z$ bước dọc theo mũi tên thứ ba.

*Làm phép ấy.* Phép này cứng: nó không uốn cong và không kéo giãn thứ gì. Vậy muốn đến ảnh của điểm ấy thì đi *cũng* từng ấy bước, nhưng dọc theo các mũi tên *mới*.

*Cộng lại.* Cho mũi tên $x$ mới có các số $a$, $d$, $g$, mũi tên $y$ mới có các số $b$, $e$, $h$, và mũi tên $z$ mới có các số $c$, $f$, $k$. Khi đó ảnh của điểm ấy là
$$ x\begin{pmatrix} a \\ d \\ g \end{pmatrix} + y\begin{pmatrix} b \\ e \\ h \end{pmatrix} + z\begin{pmatrix} c \\ f \\ k \end{pmatrix} = \begin{pmatrix} a & b & c \\ d & e & f \\ g & h & k \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} . $$
Ta viết ô vuông này là $\mathsf{D}(R)$. Cột thứ nhất của nó là ảnh của $x$, cột thứ hai là ảnh của $y$, và cột thứ ba là ảnh của $z$.
:::

Cả tay nghề của mục này nằm trong một dòng: *đừng nhớ một ma trận, hãy hỏi ba mũi tên*. Bạn hỏi "bạn đi đâu?", và bạn viết mỗi câu trả lời từ trên xuống dưới.

## Phép quay

::: example ex:mtx-turn-120 (Phép quay 120°)
*Mũi tên $x$.* Nó chỉ sang phải và dài 1. Sau phép quay 120° ngược chiều kim đồng hồ, nó chỉ lên phía trên bên trái. Đầu của nó ở $\cos 120° = -\tfrac12$ về bên phải, nghĩa là một nửa về bên trái, và ở $\sin 120° = \tfrac{\sqrt3}{2}$, khoảng 0,866, lên phía trên. Đó là cột thứ nhất.

*Mũi tên $y$.* Trước phép quay nó đứng ở 90°, sau phép quay ở 210°. Đầu của nó ở $-\tfrac{\sqrt3}{2}$ và $-\tfrac12$. Đó là cột thứ hai.

*Mũi tên $z$.* Nó nằm trên trục và đứng yên. Cột thứ ba là 0; 0; 1.
$$ \mathsf{D}(C_3) = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} & 0 \\ \tfrac{\sqrt3}{2} & -\tfrac12 & 0 \\ 0 & 0 & 1 \end{pmatrix} $$

*Một phép thử.* Nguyên tử hydrogen ở chỗ 1 của ammonia nằm ở (1; 0; 0), nếu ta lấy khoảng cách từ nó đến trục làm một bước và chỉ để ý đến phép quay. Hàng nhân cột cho $(-\tfrac12; \tfrac{\sqrt3}{2}; 0)$. Đó là một điểm ở 120°, tại chỗ 2, đúng nơi nguyên tử ấy phải đến.
:::

Góc 120° không có gì đặc biệt. Với phép quay một góc $\theta$ bất kì quanh $z$, cũng những câu hỏi ấy cho
$$ \mathsf{D} = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}, $$ {#eq:mtx-turn}
tức là @der:vec-rotation của Tập F1 có thêm mũi tên thứ ba bên cạnh. Với phép quay ngược chiều kim đồng hồ, dấu trừ đứng ở phía trên bên phải. Nếu bạn quên nó đứng ở đâu, hãy hỏi mũi tên $y$: nó ngả sang trái.

::: figure fig:mtx-any-angle {fig=f7-05-turn-any-angle width=1 interactive=turn-any-angle}
Ammonia nhìn từ trên, quay một góc nào đó, bên cạnh là ma trận cho $x$ và $y$. Ở 0°, 120° và 240°, hình lại như cũ. Chỉ ở những góc này phép quay mới là một phép của phân tử.
:::

Một ma trận không biết nó có thuộc về một phân tử hay không. Bốn số của góc 40° cũng tốt như bốn số của góc 120°. Sau đó đồ vật có trông như cũ hay không là câu hỏi dành cho đồ vật.

## Phép gương, và những gì còn lại

Phép gương còn dễ hơn nữa, nếu gương đứng trên hai trong số các mũi tên. Phép gương $\sigma(xz)$ giữ $x$ và $z$, là hai mũi tên nằm trong gương, và đảo ngược $y$. Vậy các cột của nó là (1; 0; 0), (0; −1; 0) và (0; 0; 1). Chỉ trong nửa phút, bạn có bốn phép của nước. Phân tử nằm trong mặt phẳng của $y$ và $z$, với trục $z$ đi qua nguyên tử oxygen.

::: figure fig:mtx-water-four {fig=f7-05-moves-of-water-as-matrices width=1}
Bốn phép của nước viết thành ma trận. Không mũi tên nào bị đưa đến một chỗ ở giữa các mũi tên khác. Mỗi mũi tên đứng yên hoặc quay ngược lại, nên chỉ có số trên đường chéo.
:::

Còn nếu đường gương nằm nghiêng thì sao? Cho nó làm với mũi tên $x$ một góc $\varphi$. Mũi tên $x$ nằm cách đường ấy một góc $\varphi$ ở phía này, nên ảnh của nó nằm cách $\varphi$ ở phía kia, tức là ở $2\varphi$. Mũi tên $y$ đứng ở 90°. Ảnh của nó ở $2\varphi - 90°$. Hai cột là đầu của hai ảnh này:
$$ \begin{pmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{pmatrix} . $$ {#eq:mtx-mirror}

::: figure fig:mtx-any-mirror {fig=f7-05-mirror-at-an-angle width=1 interactive=mirror-at-an-angle}
Một đường gương nằm nghiêng, và hai mũi tên cùng với ảnh của chúng. Khi đường này quay 10°, các ảnh quay 20°.
:::

Với @eq:mtx-turn và @eq:mtx-mirror, bạn viết được cả sáu phép của ammonia. Gương $\sigma_1$ đứng ở 0°, $\sigma_2$ ở 120° và $\sigma_3$ ở 240°, như trên tờ giấy của @lab:mtb-triangle-table.

::: figure fig:mtx-ammonia-six {fig=f7-05-moves-of-ammonia-as-matrices width=1}
Sáu phép của ammonia viết thành ma trận cho các mũi tên $x$ và $y$. Mũi tên $z$ đứng yên trong cả sáu phép, nên hàng và cột của nó không in ra.
:::

Hãy nhìn các dấu. Ở phép quay, hai số trên đường chéo bằng nhau, còn hai số kia trái dấu nhau. Ở phép gương thì ngược lại. Vậy chỉ cần liếc qua bốn số là bạn phân biệt được phép quay với phép gương, và câu hỏi ở trang đầu đã có lời đáp. Các số 0,8; −0,6; 0,6 và 0,8 là một phép quay. Cả hai cột đều dài 1, vì $0{,}8^2 + 0{,}6^2 = 1$, nên không có gì dài ra hay hẹp lại. Mũi tên $x$ đến (0,8; 0,6), tức là cao hơn mũi tên cũ 37°. Khuôn mặt nghiêng sang trái 37°, còn mọi thứ khác vẫn như trước.

Còn lại hai loại phép, và ba mũi tên cũng giải quyết xong. Phép nghịch đảo đảo ngược mọi mũi tên, nên ma trận của nó có −1 ba lần trên đường chéo. Phép quay phản xạ $S_4$ quanh $z$ là quay một phần tư vòng, rồi soi gương ngang trục. Mũi tên $x$ đến chỗ của $y$, $y$ đến chỗ của $-x$, còn $z$ bị đảo ngược:
$$ \mathsf{D}(S_4) = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & -1 \end{pmatrix} . $$

::: figure fig:mtx-s4 {fig=f7-05-arrows-in-space-under-s4 width=1 interactive=arrows-in-space-under-s4}
Methane và ba mũi tên khi làm phép $S_4$: trước hết quay một phần tư vòng, rồi soi gương. Sau bước thứ nhất, các nguyên tử hydrogen đứng ở những đỉnh sai của hình lập phương, sau bước thứ hai thì chúng khớp.
:::

::: pitfall pit:mtx-row-column (Câu trả lời đi từ trên xuống dưới)
Chỗ dễ trượt: "Mũi tên $x$ đến (0; 1), vậy tôi viết 0; 1 vào *hàng* thứ nhất." Với phép quay một phần tư vòng, làm thế thì được các hàng (0; 1) và (−1; 0), mà đó là phép quay theo chiều kim đồng hồ. Hàng và cột rất dễ lẫn, và với phép gương bạn không nhận ra, vì ma trận của nó gập theo đường chéo thì vẫn như cũ. Vậy hãy thử mỗi ma trận với một mũi tên trước khi dùng.
:::

::: figure fig:mtx-which-move {fig=f7-05-check-which-move-is-it width=1}
Cho phần tự kiểm tra: bốn ma trận cho $x$, $y$ và $z$.
:::

::: check chk:mtx-columns
1. Hãy gọi tên phép ứng với mỗi ma trận trong @fig:mtx-which-move. Hãy hỏi ba mũi tên.
2. Viết ma trận của phép quay nửa vòng quanh trục $x$. Mũi tên $y$ đi đâu?
3. Các hàng của một ma trận là (0,6; 0,8) và (0,8; −0,6). Phép quay hay phép gương? Nếu là phép gương, thì đường gương đứng ở góc nào?
4. Một người bạn viết một ma trận có các hàng (1; 1) và (0; 1), và gọi nó là một phép của một phân tử. Hãy hỏi mũi tên $y$. Bạn nói gì với người bạn ấy?
:::
