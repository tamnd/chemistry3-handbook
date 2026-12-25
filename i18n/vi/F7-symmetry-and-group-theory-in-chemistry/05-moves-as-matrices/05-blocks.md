---
title: Các khối
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/05-blocks.md
source_hash: ea5e9ae1
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở ammonia, trục $z$ đi qua nguyên tử nitơ, và ba nguyên tử hydrogen đứng quanh trục. Dù bạn làm phép nào, mũi tên $z$ không bao giờ có lẫn một chút $x$ hay $y$. Các mũi tên $x$ và $y$ thì có lẫn vào nhau: sau phép quay 120°, mũi tên $x$ gồm một nửa của $-x$ và một phần của $y$. Vậy ba mũi tên không cùng một họ. Chúng là hai họ.

## Hai họ {#sec:mtx-z-alone}

::: figure fig:mtx-z-by-itself {fig=f7-05-z-stays-by-itself width=1}
Sáu ma trận của ammonia cho $x$, $y$ và $z$. Trong cả sáu, cũng những chỗ ấy để trống. Con số của $z$ đứng một mình.
:::

Trong mỗi ô vuông của sáu ô vuông, hàng thứ ba và cột thứ ba đều trống, trừ con số cuối cùng. Nhìn một ô vuông thì đã đoán ra được, nhưng điều này phải đúng cho cả sáu cùng một lúc. Khi đó bạn có thể cắt rời các ô vuông. Những mảnh phía trên bên trái là bộ 2 × 2 mà bạn đã biết. Những mảnh phía dưới bên phải là sáu con số, tất cả đều là 1. Họ nào nhân riêng họ ấy, và không có gì của họ này lọt sang họ kia.

::: definition def:mtx-block (Khối) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một bộ ma trận *tách ra thành các khối* nếu mọi ma trận của nó chỉ có số trong cùng những ô vuông nhỏ nằm dọc theo đường chéo, và có số không ở mọi chỗ khác. Mỗi ô vuông nhỏ là một [khối]{.idx}. Các khối ở cùng một chỗ lại là một bộ ma trận cho nhóm ấy.
:::

Tổng đường chéo chẳng gặp khó khăn gì với việc này: *tổng của một bộ bằng tổng của các khối cộng lại*. Với $C_3$, đó là $-1$ từ $x$ và $y$ và 1 từ $z$, cộng lại là 0. Với một phép gương, đó là $0 + 1 = 1$.

Ở nước, mỗi mũi tên trong ba mũi tên là một họ riêng. Đó là điều @fig:mtx-water-four cho thấy: ba khối, mỗi khối một số. Với mũi tên $x$, các số là 1; −1; 1; −1 cho $E$, $C_2$, $\sigma(xz)$ và $\sigma(yz)$. Với $y$, đó là 1; −1; −1; 1, và với $z$ là 1; 1; 1; 1. Ba câu trả lời khác nhau cho câu hỏi "bạn có quay ngược lại không?". Bạn sẽ gặp lại những hàng này ở Chương 6.

## Tách bộ của các nguyên tử {#sec:mtx-atoms-apart}

Bây giờ hãy lấy bộ của ba nguyên tử hydrogen. Ma trận của nó cho $C_3$ có số 1 ở ba chỗ ngoài đường chéo, và chúng không tạo thành ô vuông nhỏ nào trên đó. Chẳng thấy khối nào. Bộ này có dính liền không?

Đừng nhìn một nguyên tử. Hãy nhìn một *hình mẫu* trên cả ba. Cho mỗi nguyên tử một con số, chẳng hạn nó được nhấc lên khỏi mặt phẳng bao nhiêu, hoặc nó mang bao nhiêu điện tích. Mỗi phép đưa các con số đi cùng với các nguyên tử. Có hình mẫu nào mà không phép nào làm thay đổi không?

::: figure fig:mtx-pattern-one {fig=f7-05-pattern-one-one-one width=1}
Ba số bằng nhau trên ba nguyên tử. Hãy quay hình này hoặc soi gương nó: bạn không nhận ra là đã có gì được làm.
:::

Có, và nó đơn giản đến gần như không ngờ. Nếu cả ba số bằng nhau thì không nhìn ra được một lần đổi chỗ nào. Vậy hình mẫu (1; 1; 1) là một họ riêng. Còn lại là những hình mẫu vuông góc với nó, nghĩa là ba số của chúng có tổng bằng không. Hai hình mẫu là đủ để làm ra mọi hình mẫu còn lại: (2; −1; −1), có một nguyên tử đi lên và hai nguyên tử đi xuống một nửa chừng ấy, và (0; 1; −1), có một nguyên tử nằm yên và hai nguyên tử đi ngược chiều nhau.

::: figure fig:mtx-two-mix {fig=f7-05-two-patterns-that-mix width=1}
Hai hình mẫu có các số cộng lại bằng không. Phép quay biến mỗi hình mẫu thành một hỗn hợp của cả hai, và tổng vẫn bằng không.
:::

Hãy quay hình mẫu (2; −1; −1) một phần ba vòng. Số 2 đến chỗ 2, và bạn được (−1; 2; −1). Bạn có làm ra được hình mẫu này từ hai hình mẫu cũ không? Có: lấy $-\tfrac12$ của hình thứ nhất và $\tfrac32$ của hình thứ hai. Hai hình mẫu trộn vào nhau, như $x$ và $y$. Và chúng trộn *cùng* một cách như thế, ngay khi bạn cho mọi hình mẫu có độ dài bằng nhau.

::: example ex:mtx-pattern-that-stays (Tách bộ của các nguyên tử)
*Ba hình mẫu có độ dài 1.* Hãy chia mỗi hình mẫu cho độ dài của nó:
$$ \mathbf{p}_1 = \tfrac{1}{\sqrt3}(1, 1, 1), \qquad \mathbf{p}_2 = \tfrac{1}{\sqrt6}(2, -1, -1), \qquad \mathbf{p}_3 = \tfrac{1}{\sqrt2}(0, 1, -1) . $$

*Qua $C_3$ chúng đi đâu?* Hình thứ nhất đứng yên. Hình thứ hai trở thành $\tfrac{1}{\sqrt6}(-1; 2; -1)$. Đó là $-\tfrac12\,\mathbf{p}_2 + \tfrac{\sqrt3}{2}\,\mathbf{p}_3$. Hãy thử chỗ thứ nhất: $-\tfrac12 \times \tfrac{2}{\sqrt6} = -\tfrac{1}{\sqrt6}$, đúng như phải có. Hình thứ ba trở thành $\tfrac{1}{\sqrt2}(-1; 0; 1)$, tức là $-\tfrac{\sqrt3}{2}\,\mathbf{p}_2 - \tfrac12\,\mathbf{p}_3$.

*Viết các cột.* Theo các hướng mới, phép quay là
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -\tfrac12 & -\tfrac{\sqrt3}{2} \\ 0 & \tfrac{\sqrt3}{2} & -\tfrac12 \end{pmatrix} . $$
Một khối có một số, và một khối có bốn số. Khối thứ hai chính là ma trận của $C_3$ cho $x$ và $y$, khớp từng số một.

*Phép gương $\sigma_1$.* Nó đổi chỗ số thứ hai và số thứ ba của mỗi hình mẫu. Vậy $\mathbf{p}_1$ và $\mathbf{p}_2$ đứng yên, còn $\mathbf{p}_3$ quay ngược lại: trên đường chéo là 1; 1; −1. Khối phía dưới lại là $\sigma_1$ cho $x$ và $y$.

*Kiểm tra lại bằng các tổng.* Các nguyên tử có 3; 0 và 1. Khối của $\mathbf{p}_1$ cho 1; 1 và 1. Khối kia cho 2; −1 và 0. Cộng chúng lại: 3; 0; 1.
:::

::: figure fig:mtx-new-axes {fig=f7-05-new-axes-make-blocks width=1}
Sáu ma trận của các nguyên tử, theo các hướng cũ và theo các hướng mới. Không có gì bị vứt đi: ở trên và ở dưới, tổng các đường chéo như nhau.
:::

Vậy bộ thứ ba không phải là một bộ mới. Nó là số 1 và ô vuông của $x$ và $y$ ghép lại với nhau, nhìn từ một phía vướng mắt. Như thể có người treo một bức tranh bị lệch, và bạn đã nghiêng đầu.

## Khối cuối có cắt được không? {#sec:mtx-cut}

Biết đâu cũng có những hướng tốt hơn cho $x$ và $y$, để khối này tách ra thành hai con số riêng lẻ. Khi đó phải có một đường thẳng qua tâm mà phép nào trong sáu phép cũng đưa về chính nó. Một mũi tên trên đường ấy có thể quay ngược lại, nhưng không được rời khỏi đường ấy. Hãy thử tìm một đường như thế.

::: figure fig:mtx-cut {fig=f7-05-does-it-fall-apart width=1 interactive=does-it-fall-apart}
Một đường thẳng qua tâm của ammonia, và những đường thẳng mà sáu phép đưa nó đến. Hãy xoay đường thẳng ấy. Bạn có tìm được một hướng mà chỉ còn lại một đường không?
:::

Bạn không phải tìm lâu. Phép gương $\sigma_1$ chỉ đưa một đường thẳng về chính nó nếu đường ấy nằm trong gương hoặc vuông góc với gương. Như thế còn lại hai đường, ở 0° và ở 90°. Phép quay 120° dời cả hai. Vậy không có đường nào như thế, và khối của $x$ và $y$ giữ nguyên như vậy. Ở ammonia, không có hướng nào vuông góc với trục lại hơn hướng khác.

Một bộ không cắt được nữa là thứ mà Chương 6 gọi là một *hàng*. Với ammonia, bạn đã gặp ba bộ như thế: số 1 cho mọi phép, các dấu +1 và −1, và ô vuông của $x$ và $y$. Còn bộ nào nữa không? Làm sao biết khi nào thì thôi tìm? Muốn biết thì cần một ý mới, và chỉ cần các tổng đường chéo.

::: figure fig:mtx-how-many {fig=f7-05-check-how-many-blocks width=1}
Cho phần tự kiểm tra: bốn ma trận. Ô tô kín là một con số, ô trống là số không.
:::

::: check chk:mtx-blocks
1. Bạn thấy bao nhiêu khối trong mỗi ma trận của @fig:mtx-how-many? Ở D, trước hết bạn được đổi thứ tự các hàng và các cột, hai bên đổi giống nhau.
2. Ma trận B trong hình là phép quay của ba nguyên tử. Trong bài, nó đã tách ra thành các khối. Như thế có mâu thuẫn không?
3. Nước có hai nguyên tử hydrogen. Hãy tìm hai hình mẫu không trộn vào nhau. $C_2$ làm gì với mỗi hình mẫu?
4. Một bộ tách ra thành hai khối. Với một phép, tổng của bộ là 5, và một khối có tổng −1. Tổng của khối kia là bao nhiêu?
:::
