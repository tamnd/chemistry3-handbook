---
title: Một cái bảng giữ được dấu
source: content/Q1-quantum-chemistry/06-spin-and-pauli/04-a-table-that-keeps-the-sign.md
source_hash: b30a5a4a
translator: agent:vi-2026-12
reviewed_by: ""
---

Với hai electron, bạn viết được hàm kiểu trừ bằng tay. Với lithium có ba electron thì đã có sáu cách chia tên, và mỗi cách cần dấu của nó. Với mười electron của nước thì có 3 628 800 cách. Không ai viết ra hết. Có cái máy nào làm các dấu ấy cho ta không?

Có một cái, và bạn đã biết nó từ F1.

## Hai hàng {#sec:spi-two-rows}

Hãy nhìn lại hàm kiểu trừ. Hai tích, một tích mang dấu cộng, một tích mang dấu trừ. Định thức có hai hàng cũng có dạng ấy (@eq:eig-determinant). Hãy cho mỗi electron một hàng và mỗi trạng thái một cột:
$$ \Psi_- = \frac{1}{\sqrt2}\begin{vmatrix} \psi_a(1) & \psi_b(1) \\ \psi_a(2) & \psi_b(2) \end{vmatrix} = \frac{1}{\sqrt2}\bigl[\psi_a(1)\,\psi_b(2) - \psi_b(1)\,\psi_a(2)\bigr] . $$ {#eq:spi-det-two}

::: figure fig:spi-determinant-of-two {fig=q1-06-determinant-of-two width=0.85}
Mỗi electron một hàng và mỗi trạng thái một cột. Một đường chéo mang dấu cộng và đường chéo kia mang dấu trừ.
:::

Bây giờ đổi chỗ hai electron là đổi chỗ hai hàng. Trong câu 3 ở đầu chương, bạn đã thấy điều ấy làm gì với một định thức: nó đổi dấu. Vậy cái dấu đã nằm sẵn bên trong.

## Ba hàng {#sec:spi-three-rows}

F1 chỉ có định thức hai hàng. Đây là quy tắc cho ba hàng. Hãy đi dọc theo hàng trên cùng. Lấy mỗi số nhân với định thức nhỏ còn lại khi bạn gạch hàng và cột của số ấy đi. Cho chúng các dấu cộng, trừ, cộng:
$$ \begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = a\begin{vmatrix} e & f \\ h & i \end{vmatrix} - b\begin{vmatrix} d & f \\ g & i \end{vmatrix} + c\begin{vmatrix} d & e \\ g & h \end{vmatrix} . $$ {#eq:spi-det-three}
Với bốn hàng, bạn làm như vậy với các dấu cộng, trừ, cộng, trừ và với các định thức ba hàng, và cứ thế tiếp tục.

Hãy thử một lần với các con số.
$$ \begin{vmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{vmatrix} = 2\,(6 - 1) - 1\,(2 - 0) + 0 = 8 . $$
Bây giờ đổi chỗ hai hàng đầu và tính lại: $1\,(2 - 0) - 3\,(4 - 0) + 1\,(2 - 0) = -8$. Dấu đã đổi.

Điều này đúng với hai hàng bất kì và với mọi cỡ bảng. Nó cũng đúng với hai cột. Từ đó suy ra ngay một điều.

::: example ex:spi-two-rows-equal (Hai hàng giống nhau)
Một định thức có hai hàng giống nhau. Giá trị của nó là bao nhiêu?

Hãy đổi chỗ hai hàng ấy. Cái bảng trông vẫn như cũ, nên giá trị $D$ của nó cũng như cũ. Nhưng đổi chỗ thì đổi dấu. Vậy $D = -D$, và $D = 0$. Thử lại: $\begin{vmatrix} 2 & 1 & 0 \\ 2 & 1 & 0 \\ 0 & 1 & 2 \end{vmatrix} = 2\,(2 - 0) - 1\,(4 - 0) + 0 = 0$.
:::

::: figure fig:spi-rows-and-columns {fig=q1-06-rows-and-columns width=1}
Đổi chỗ hai hàng thì đổi dấu. Hai hàng giống nhau cho số không, và hai cột giống nhau cũng vậy. Dưới mỗi bảng là ý nghĩa của nó với electron.
:::

Với electron, hai số không ấy có hai ý nghĩa khác nhau (@fig:spi-rows-and-columns).

- *Hai cột giống nhau* là hai electron ở cùng một trạng thái. Hàm bằng không ở mọi chỗ: không có trạng thái như thế. Đây là nguyên lí Pauli.
- *Hai hàng giống nhau* là hai electron cùng spin ở cùng một chỗ. Hàm bằng không *ở chỗ ấy*: đây là lỗ trống của @sec:spi-hold-one.

Một cái bảng có cả hai điều, và bạn không cần nhớ để đưa chúng vào.

::: definition def:spi-slater (Định thức Slater)
$N$ electron ở trong $N$ trạng thái khác nhau $\psi_a, \psi_b, \ldots$, mỗi trạng thái có spin của nó. **Định thức Slater** của các trạng thái này là
$$ \Psi = \frac{1}{\sqrt{N!}}\begin{vmatrix} \psi_a(1) & \psi_b(1) & \cdots \\ \psi_a(2) & \psi_b(2) & \cdots \\ \vdots & \vdots & \ddots \end{vmatrix} . $$ {#eq:spi-slater}
Nó có $N!$ tích, mỗi tích ứng với một cách chia tên cho $N$ electron. Thừa số ở trước làm cho nó chuẩn hoá, khi các trạng thái đã chuẩn hoá và trực giao với nhau.
:::

Với lithium, ta chọn các trạng thái 1s↑, 1s↓ và 2s↑. Hàng trên cùng là $1s(1){\uparrow}$, $1s(1){\downarrow}$, $2s(1){\uparrow}$, còn các hàng dưới mang số 2 và số 3. Bây giờ hãy thử cho cả electron thứ ba vào 1s. Chỉ có hai spin, nên cột của nó sẽ là bản sao của một cột đã có ở đó, và tất cả bằng không. Câu hỏi ở đầu chương có câu trả lời tại đây: electron thứ ba *sẽ phải là một bản sao*, và các bản sao triệt tiêu nhau.

Hãy tự chọn các trạng thái trong @fig:spi-fill-the-determinant.

::: figure fig:spi-fill-the-determinant {fig=q1-06-fill-the-determinant width=1 interactive=fill-the-determinant}
Bạn chọn một trạng thái cho mỗi electron trong ba electron. Định thức được tính ở ba vị trí cố định. Hễ hai cột giống nhau thì nó bằng không. Trang in cho thấy một cách chọn được và một cách chọn không được.
:::

## Một định thức hứa điều gì {#sec:spi-what-it-promises}

Một định thức giữ được dấu. Nó không hứa gì hơn. Hãy lấy helium ở trạng thái thấp nhất, với 1s↑ và 1s↓. Viết hai tích ra, bạn được
$$ \Psi = \psi_{1s}(1)\,\psi_{1s}(2) \times \tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:spi-helium-ground}
Phần spin là singlet. Phần vị trí là một tích đơn giản, như của hai con xúc xắc. Vậy nếu bạn tìm thấy một electron ở bên trái hạt nhân, thì electron kia vẫn ở bên trái và bên phải thường xuyên như nhau. Hai electron đẩy nhau không nên như thế. Chúng phải tránh nhau một chút, dù spin thế nào. Một định thức không biết điều này (@fig:spi-what-one-determinant-promises).

::: figure fig:spi-what-one-determinant-promises {fig=q1-06-what-one-determinant-promises width=1}
Một định thức có gì và không có gì. Bên trái: các electron cùng spin có lỗ trống. Bên phải: các electron khác spin gặp nhau như thể chúng không có điện tích, và chỉ lực đẩy trung bình được tính đến.
:::

Còn một điều thứ hai nó không làm. Hãy cho một electron vào 1s↑ và một electron vào 2s↓ rồi viết định thức của chúng. Nó không phải singlet, cũng không phải triplet. Nó là một hàm trộn, mỗi thứ một nửa, vì riêng ↑↓ không phải là một trong bốn hàm của @eq:spi-spin-functions. Một mức thật của helium với hai orbital này cần *hai* định thức. Với các trạng thái có ↑↑ hoặc ↓↓ thì một là đủ.

Vậy mà gần như mọi phép tính cho phân tử đều bắt đầu với một định thức. Hàm của một phân tử thì ta không biết, còn một bảng có $N$ trạng thái là thứ mà máy tính giữ được. Tìm những trạng thái tốt nhất cho cái bảng là công việc của Chương 13. Những gì còn thiếu sau đó có một chương riêng, Chương 14.

::: remark
**Máy tính không viết cả tổng ra.** 42 electron của benzene sẽ cho $42!$ tích, chừng $1{,}4 \times 10^{51}$. Nhưng ta có thể đưa một bảng về dạng tam giác bằng cách trừ các hàng cho nhau, và khi đó giá trị của nó là một tích duy nhất dọc theo đường chéo. Việc này mất chừng 25 000 bước, và một chiếc điện thoại làm xong trước khi bạn kịp chớp mắt.
:::

::: check chk:spi-determinant
1. Trong bốn bảng ở @fig:spi-check-determinant, những bảng nào có định thức bằng không? Bạn không cần nhân gì cả.
2. Hãy viết hàng trên cùng của một định thức cho beryllium (beri), với bốn electron của nó trong 1s và 2s.
3. Bạn đổi chỗ electron 1 và electron 2, rồi sau đó đổi chỗ electron 2 và electron 3. Dấu thay đổi thế nào?
4. Một người bạn viết các trạng thái 1s↑, 1s↓, 2s↑ và 2s↑ cho một ion có bốn electron. Định thức nói gì với bạn ấy?
:::

::: figure fig:spi-check-determinant {fig=q1-06-check-determinant width=1}
Cho câu 1. Bốn bảng, mỗi bảng ba hàng.
:::
