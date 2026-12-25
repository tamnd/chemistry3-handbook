---
title: Lời giải
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/solutions.md
source_hash: eac34fb3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chr-ways
1. −1. Mỗi ô cộng rơi vào một ô trừ, và mỗi ô trừ rơi vào một ô cộng.
2. 1. Các ô đi tiếp hai chỗ, và các dấu vẫn ra như trước. Đó là hàng 1; 1; −1, hàng của bánh xe.
3. Ngược chiều. Gương chứa trục đảo ngược chiều quay, dù trục chỉ về đâu.
4. Số không là tổng của 1 và −1. Phép gương để yên một mũi tên của cặp và đảo ngược mũi tên kia. Không có gì bị phá huỷ.
:::

::: answer chk:chr-mean
1. (1; 1; 1) có trung bình (1; 1; 1). (3; 0; 0) cũng vậy. (1; 1; 0) có trung bình (2/3; 2/3; 2/3). Hai hình còn lại, (2; −1; −1) và (0; 1; −1), có trung bình bằng không, vì các số của chúng cộng lại bằng không.
2. Không. Tổng là −2. Với mọi hàng, trừ hàng toàn số 1, tổng phải bằng không.
3. (0; 0; 5). Phần dọc theo trục đứng yên, và các phần nằm ngang triệt tiêu nhau.
4. Sẽ có một phép đứng hai lần trong tổng mới, và một phép khác vắng mặt. Tổng này sẽ có những số hạng khác, và dòng 4 sẽ không còn đúng.
:::

::: answer chk:chr-by-hand
1. −1. Hàng thứ nhất với hàng thứ hai: $1 + 2 + 3 \cdot ? = 0$. Khi đó hàng thứ hai với chính nó cho $1 + 2 + 3 = 6$.
2. Các tổng với $\mathrm{A_1}$ và với $\mathrm{A_2}$: cả hai cho 4 thay vì 0. Bình phương độ dài vẫn là 6, vậy chỉ riêng phép thử này thì không tìm ra lỗi.
3. 1; 1; 1; 1; 2. Năm bình phương cộng lại bằng 8.
4. Chỉ câu (a). Câu (b) được nêu ra và kiểm tra cho các bảng của tập sách này. Câu (c) được kiểm tra, và nó chỉ nói về ammonia.
:::

::: answer chk:chr-water
1. (a) $\mathrm{B_2}$. (b) $\mathrm{A_1}$. (c) $\mathrm{B_1}$. (d) $\mathrm{A_2}$.
2. Ở các hàng u. Phép nghịch đảo làm mọi mũi tên quay ngược lại, nên mỗi mũi tên cho −1. $z$ ở $\mathrm{A_u}$, $x$ và $y$ ở $\mathrm{B_u}$.
3. Hai hàng: $\mathrm A$ với 1; 1 và $\mathrm B$ với 1; −1.
4. $C_2\,\sigma(xz) = \sigma(yz)$. Các dấu cho $1 \cdot 1 = 1$, chứ không phải −1.
:::

::: answer chk:chr-printed
1. $\mathrm{B_g}$: một hướng, đảo ngược khi quay một bước quanh trục chính, chẵn đối với tâm. $\mathrm{A_2''}$: một hướng, đứng yên khi quay quanh trục chính, đảo ngược khi quay nửa vòng quanh trục ngang, và đảo ngược qua gương $\sigma_\mathrm{h}$. $\mathrm{T_{2g}}$: ba hướng, hàng thứ hai của loại này, chẵn. $\mathrm{E_u}$: hai hướng, lẻ.
2. Không. Các chữ g và u cần có tâm, còn dấu phẩy chỉ dùng khi không có tâm.
3. Các phép trộn hai chuyển động quay ấy với nhau. Chúng là một cặp và không được tách ra.
4. Phân tử uốn theo hai hướng vuông góc với nhau, và tần số như nhau. Chương trình đã xếp một phân tử thẳng vào viên gạch, và viên gạch đặt cho hai cái tên. Trong cái bảng đúng của nó, đó là một hàng có hai hướng.
:::

## Những bước đầu tiên

::: answer exr:chr-c2h-boxes
Cả hai số đều là 1.
:::

::: solution exr:chr-c2h-boxes
(a) $C_2\,\sigma_\mathrm{h} = i$. Với $\mathrm{B_g}$, đó là $(-1)(-1) = 1$. Với $\mathrm{A_u}$, hãy dùng $i\,\sigma_\mathrm{h} = C_2$: $(-1)(-1) = 1$.

(b) $\mathrm{B_g}$ với $\mathrm{A_g}$: $1 - 1 + ? - 1 = 0$, vậy số ấy là 1. $\mathrm{A_u}$ với $\mathrm{A_g}$: $1 + ? - 1 - 1 = 0$, vậy cũng là 1.

(c) Có. Chữ g nói số 1 cho tâm. Chữ $\mathrm A$ nói số 1 khi quay một bước quanh trục chính.
:::

::: answer exr:chr-g-and-u
(a) trans-1,2-Dichloroethene, benzene, xenon tetrafluoride và carbon dioxide. (b) Ở các hàng u, lúc nào cũng vậy. (c) Ở các hàng g, lúc nào cũng vậy. (d) $\mathrm{A_g}$ và $\mathrm{B_u}$.
:::

::: solution exr:chr-g-and-u
(a) Các chữ này cần một tâm đối xứng. Nước, methane và ammonia không có.

(b) Trong mọi phân tử có phép nghịch đảo, nó đưa $(x; y; z)$ đến $(-x; -y; -z)$. Vậy mỗi mũi tên cho −1.

(c) Chuyển động quay làm như mũi tên, nhân với dấu của thể tích (@pit:chr-wheel). Với phép nghịch đảo, đó là $(-1)(-1) = 1$. Bạn cũng có thể nhìn thấy điều này: hãy đi vòng quanh trục, và để một người thứ hai lúc nào cũng đứng ở phía đối diện của vòng tròn. Người ấy đi vòng cùng chiều với bạn.

(d) Phép quay nửa vòng và phép nghịch đảo đổi chỗ hai nguyên tử chlorine, còn gương $\sigma_\mathrm{h}$ để yên cả hai. Hình mẫu (1; 1) cho 1; 1; 1; 1: $\mathrm{A_g}$. Hình mẫu (1; −1) cho 1; −1; −1; 1: $\mathrm{B_u}$.
:::

::: answer exr:chr-card-of-four
(a) A: 1; 1; 1; 1. B: 1; −1; −1; 1. C: 1; −1; 1; −1. D: 1; 1; −1; −1. (b) $E$ cho 1, các phép kia không cho 1 cũng không cho −1. Trung bình có 1/4 trong mỗi ô. (d) B và D đã thay đổi, mỗi hình nhân −1.
:::

::: solution exr:chr-card-of-four
(a) Thứ tự là $E$, $C_2$, $m_1$, $m_2$. B có dấu cộng ở bên trái. Phép quay nửa vòng và gương có đường thẳng đứng đổi trái với phải, còn $m_2$ thì không. C có dấu cộng ở phía trên. Phép quay nửa vòng và $m_2$ đổi trên với dưới. D có dấu cộng ở phía trên bên trái và phía dưới bên phải. Phép quay nửa vòng đổi chỗ hai ô này, nên D vẫn như cũ. Mỗi phép gương đưa một dấu cộng đến một dấu trừ. Cho $m_1$ vào chỗ của $\sigma(xz)$ và $m_2$ vào chỗ của $\sigma(yz)$, ta được các hàng $\mathrm{A_1}$, $\mathrm{B_2}$, $\mathrm{B_1}$ và $\mathrm{A_2}$.

(b) Mỗi phép khác $E$ đưa dấu cộng sang một ô khác. Bốn ảnh lấp đầy bốn ô, mỗi ô một lần. Một phần tư của tổng có 1/4 ở khắp nơi.

(c) Ở phía trên bên trái, cả bốn hình mẫu có dấu cộng, và tổng là 4. Ở phía trên bên phải, tổng là $1 - 1 + 1 - 1 = 0$, ở phía dưới bên trái là $1 + 1 - 1 - 1 = 0$, và ở phía dưới bên phải là $1 - 1 - 1 + 1 = 0$. Một phần tư của tổng này là F. Vậy một hình mẫu không thuộc hàng nào là tổng của những hình mẫu thuộc một hàng.

(d) Người đứng sau tấm kính thấy trái và phải đổi cho nhau. Đó là phép $m_1$. C trông vẫn thế. B và D hiện ra với các dấu ngược lại, đúng như cột $m_1$ nói. Trong hình bạn vẽ, B có các ô cộng ở bên phải, còn D có chúng ở phía trên bên phải và phía dưới bên trái.
:::

::: answer exr:chr-say-before
(a) Ngược chiều kim đồng hồ. (b) Thuận chiều kim đồng hồ, như ngón tay của bạn. (c) Chỉ lên vẫn là chỉ lên. Mũi tên chỉ vào gương thì đảo ngược: ảnh chỉ về phía bạn. (d) Mũi tên có 1 và −1. Bánh xe có −1 và 1.
:::

::: solution exr:chr-say-before
(a) Gương đổi gần với xa. Trái và phải vẫn thế. Nếu ngón tay đi từ trái qua phía xa rồi sang phải, thì ảnh của nó đi từ trái qua phía gần rồi sang phải. Vậy chiều quay đảo ngược. (@fig:chr-wheel cho thấy điều ấy với một cái đồng hồ.)

(b) Trục của những vòng tròn này chỉ vào gương. Trái và phải vẫn thế, trên và dưới vẫn thế. Ảnh đi cùng với ngón tay. Với bạn, cả hai đi thuận chiều kim đồng hồ.

(c) Tấm gương treo thẳng đứng và chứa hướng "lên". Nó đảo ngược hướng chỉ vào nó.

(d)

| | Gương chứa trục | Gương cắt ngang trục |
| ---- | -------- | -------- |
| mũi tên | 1 | −1 |
| bánh xe | −1 | 1 |

Hai dòng ngược nhau ở mọi chỗ. Đó là dấu của thể tích.

(e) Nhìn từ trên, bạn thấy một đường cho tấm gương và mỗi bên một vòng tròn, với chiều ngược nhau. Nhìn từ bên cạnh, bạn thấy gương là một đường thẳng đứng. Hai vòng tròn thành hai vạch nằm ngang ở cùng độ cao, và cách nhìn này không cho biết chiều quay. Ở đây một cách nhìn là không đủ.
:::

## Cần nghĩ thêm

::: answer exr:chr-c2-and-ci
(a) $M$ làm hai lần là $E$, vậy số ấy là 1 hoặc −1. (b) Ba lần đều là các hàng 1; 1 và 1; −1. (c) Không. (d) $\mathrm{C_2}$: $z$ ở $\mathrm A$, $x$ và $y$ ở $\mathrm B$. $\mathrm{C_i}$: cả ba ở $\mathrm{A_u}$. $\mathrm{C_s}$: $x$ và $y$ ở $\mathrm{A'}$, $z$ ở $\mathrm{A''}$.
:::

::: solution exr:chr-c2-and-ci
(a) Phép quay nửa vòng, phép nghịch đảo và phép gương, làm hai lần thì không thay đổi gì. Vậy $n^2 = 1$, và $n = 1$ hoặc $n = -1$.

(b) Bảng các phép giống nhau cho cả ba nhóm: $MM = E$. Vậy các con số giống nhau. Tên là $\mathrm A$ và $\mathrm B$ cho $\mathrm{C_2}$, $\mathrm{A_g}$ và $\mathrm{A_u}$ cho $\mathrm{C_i}$, và $\mathrm{A'}$ và $\mathrm{A''}$ cho $\mathrm{C_s}$.

(c) $M$ đưa $\mathbf{v} + \mathsf{D}(M)\mathbf{v}$ đến chính nó, vì hai phần đổi chỗ cho nhau. Nó đưa $\mathbf{v} - \mathsf{D}(M)\mathbf{v}$ đến mũi tên ngược lại. Một nửa tổng của hai mũi tên này là $\mathbf{v}$. Vậy mọi mũi tên đều ghép từ một mũi tên đứng yên và một mũi tên bị đảo ngược. Mỗi mũi tên trong hai mũi tên này là một mảnh có một hướng. Vì thế một bộ có hai hướng trở lên lúc nào cũng tách ra được.

(d) Phép quay nửa vòng quanh $z$ để yên $z$ và đảo ngược $x$ và $y$. Phép nghịch đảo đảo ngược cả ba. Gương trong mặt phẳng của $x$ và $y$ chỉ đảo ngược $z$.
:::

::: answer exr:chr-d2h-right-angles
(b) $\mathrm{B_{3g}}$. (d) Cả bảy tổng với các hàng khác đều tìm ra lỗi. Bình phương độ dài thì không.
:::

::: solution exr:chr-d2h-right-angles
(a) $\mathrm{B_{1u}}$ là 1; 1; −1; −1; −1; −1; 1; 1, còn $\mathrm{B_{2u}}$ là 1; −1; 1; −1; −1; 1; −1; 1. Các tích là 1; −1; −1; 1; 1; −1; −1; 1. Bốn tích dấu cộng và bốn tích dấu trừ, vậy tổng là 0.

(b) Các tích là hàng 1; −1; −1; 1; 1; −1; −1; 1. Đó là $\mathrm{B_{3g}}$. Hai hàng u cho một hàng g, vì với tâm ta có $(-1)(-1) = 1$.

(c) Trong một hàng g, nửa sau lặp lại nửa đầu. Trong một hàng u, nửa sau là nửa đầu nhân −1. Vậy các tích của nửa sau là các tích của nửa đầu nhân −1, và hai nửa triệt tiêu nhau.

(d) Con số sai lớn hơn 2 đơn vị. Trong tổng với một hàng khác, nó làm kết quả lệch đi 2 hoặc −2, vì ở cột này mọi hàng khác có 1 hoặc −1. Vậy cả bảy tổng đều sai. Bình phương của 1 và của −1 bằng nhau, nên bình phương độ dài vẫn là 8.
:::

::: answer exr:chr-first-numbers
(a) 1; 1; 1; 1; 2. (b) 1; 1; 1; 1; 2; 2. (c) 1; 1; 2; 3; 3, chẳng hạn methane.
:::

::: solution exr:chr-first-numbers
(a) Gọi $a$ là số các số hai và $b$ là số các số một. Số ba có bình phương là 9, quá lớn. $a + b = 5$ và $4a + b = 8$ cho $3a = 3$, vậy có một số hai.

(b) Nếu có số ba thì năm bình phương còn lại chỉ được 3, quá ít. $a + b = 6$ và $4a + b = 12$ cho $a = 2$.

(c) Số bốn có bình phương là 16, và để lại 8 cho bốn bình phương. Với $c$ số hai và $4 - c$ số một, $4c + 4 - c = 8$ đòi $3c = 4$, mà đó không phải là số nguyên. Vậy không có số bốn. Với hai số ba, còn lại 6 cho ba bình phương: 4, 1 và 1. Với một số ba, còn lại 15 cho bốn bình phương: $3c = 11$, không được. Không có số ba thì $3c = 19$, không được. Chỉ còn 1; 1; 2; 3; 3. Methane có 24 phép trong 5 lớp. Nhóm gồm 24 phép quay của một hình bát diện cũng có cột này.

(d) Bốn bình phương phải cộng lại bằng 6. $a + b = 4$ và $4a + b = 6$ cho $3a = 2$. Không có đáp số. Một nhóm có sáu phép thì có ba lớp hoặc sáu lớp.
:::

::: answer exr:chr-mean-test
(a) K: 3. L: 2. M: 5/6. N: 3. (b) M. (d) $(12 + 0 + 2)/6 = 7/3$.
:::

::: solution exr:chr-mean-test
(a) K: $(12 + 2 \cdot 0 + 3 \cdot 2)/6 = 18/6 = 3$. L: $(5 + 2 \cdot 2 + 3 \cdot 1)/6 = 12/6 = 2$. M: $(3 + 2 \cdot 1 + 0)/6 = 5/6$. N: $(9 - 1 + 1 + 3)/4 = 3$.

(b) M. Trung bình đếm các hình mẫu không bị phép nào làm thay đổi, nên nó là một số nguyên.

(c) Nó đếm các hình mẫu được mọi phép để yên. Với K: cả bốn nguyên tử cùng bước dọc theo trục. Hoặc cả ba nguyên tử hydrogen bước ra xa trục, dài như nhau. Hoặc nguyên tử nitơ bước lên và không có gì khác chuyển động. Đó là ba hình mẫu, và mọi hình mẫu đứng yên khác đều là tổng của chúng.

(d) 14/6 là 7/3. Phân số ấy đáng lẽ đã báo cho bạn biết.
:::

::: answer exr:chr-thirty-six
(a) Cả hai có bình phương độ dài là 3. (b) 2; −1; −1; 0; 0; 0, với bình phương độ dài $3 + 3 = 6$. (d) Chúng có cùng một số cho mọi phép của một lớp.
:::

::: solution exr:chr-thirty-six
(a) Theo thứ tự $E$, $C_3$, $C_3^2$, $\sigma_1$, $\sigma_2$, $\sigma_3$, dãy "12" là 0; $-\tfrac{\sqrt3}{2}$; $\tfrac{\sqrt3}{2}$; 0; $-\tfrac{\sqrt3}{2}$; $\tfrac{\sqrt3}{2}$, còn dãy "21" là 0; $\tfrac{\sqrt3}{2}$; $-\tfrac{\sqrt3}{2}$; 0; $-\tfrac{\sqrt3}{2}$; $\tfrac{\sqrt3}{2}$. Các tích là 0; −3/4; −3/4; 0; 3/4; 3/4, có tổng là 0. Mỗi bình phương độ dài là $4 \cdot \tfrac34 = 3$.

(b) Bạn được 2; −1; −1; 0; 0; 0. Đó là hàng $\mathrm E$, viết cho từng phép. Hai dãy vuông góc với nhau, nên các bình phương độ dài của chúng cộng lại, như trong một tam giác vuông: $3 + 3 = 6$.

(c) Dãy ấy là 0; 0; 0; 2; −1; −1. Với dãy toàn số 1: $2 - 1 - 1 = 0$. Với dãy các dấu: cũng thế, thêm dấu trừ, 0. Với hàng $\mathrm E$, tích nào cũng có một thừa số bằng không.

(d) Các hàng của bảng có một số cho mỗi lớp. Một dãy ghép từ chúng có ba số chọn tự do, nên ba mũi tên là đủ. Dãy ở (c) có 2; −1; −1 trên ba phép gương của cùng một lớp. Nó phân biệt được các phép gương với nhau, và không hàng nào của một cái bảng làm được điều này.
:::

::: answer exr:chr-other-book
(a) $\Gamma_5$ phải có −2 cho $C_2$. (b) $\mathrm{A_1}$, $\mathrm{A_2}$, $\mathrm{B_1}$, $\mathrm{B_2}$, $\mathrm E$. (c) $z$ ở $\Gamma_1$, $x$ và $y$ ở $\Gamma_5$. (d) $\mathrm{B_1}$ và $\mathrm{B_2}$ đổi chỗ cho nhau.
:::

::: solution exr:chr-other-book
(a) $\Gamma_1$ với $\Gamma_5$ cho $2 + 0 + 2 + 0 + 0 = 4$ thay vì 0. Ba hàng dấu kia với $\Gamma_5$ cũng cho 4, còn mọi đôi không có $\Gamma_5$ thì cho 0. Vậy lỗi nằm ở $\Gamma_5$. Với −2, cả bốn tổng bằng không. Bình phương độ dài là 8 trong cả hai trường hợp, nên không giúp được gì. Nghĩa của các con số cũng giúp ta: phép quay nửa vòng đảo ngược cả hai mũi tên của cặp, và như thế cho −2.

(b) $\Gamma_1$ là hàng toàn số 1, $\mathrm{A_1}$. $\Gamma_2$ có 1 khi quay một bước quanh trục chính và −1 cho $\sigma_\mathrm{v}$: $\mathrm{A_2}$. $\Gamma_3$ và $\Gamma_4$ có −1 cho bước quay này, vậy chúng là $\mathrm B$. $\sigma_\mathrm{v}$ cho 1 với $\Gamma_3$, đó là $\mathrm{B_1}$, và cho −1 với $\Gamma_4$, đó là $\mathrm{B_2}$. $\Gamma_5$ có hai hướng và là $\mathrm E$.

(c) Mũi tên $z$ dọc theo trục đứng yên trong mọi phép. Phép quay một phần tư vòng đưa $x$ đến $y$, nên hai mũi tên này là một cặp: 2 cho $E$, 0 cho phép quay một phần tư vòng, −2 cho phép quay nửa vòng, và 0 cho mỗi phép gương.

(d) $\mathrm{A_1}$, $\mathrm{A_2}$ và $\mathrm E$ có hai số bằng nhau ở hai cột cuối. Chỉ $\mathrm{B_1}$ và $\mathrm{B_2}$ hỏi gương nào là gương nào.
:::

::: answer exr:chr-oh-sums
(a) 55 tổng với 550 tích. (b) 6 tổng với 18 tích, chưa đến một phút, so với khoảng 25 phút. (c) 75 tích.
:::

::: solution exr:chr-oh-sums
(a) Mười hàng cho $10 \cdot 9/2 = 45$ đôi và 10 bình phương độ dài. Mỗi tổng trong 55 tổng có mười tích, mỗi lớp một tích.

(b) Ammonia có 3 đôi và 3 độ dài, mỗi cái ba tích: 18. Mỗi tích hai đến ba giây, vậy mất khoảng 45 s. Hình bát diện cần từ 1100 s đến 1650 s, tức là 18 đến 28 phút, chưa kể phần cộng.

(c) Một hàng g và một hàng u lúc nào cũng vuông góc với nhau (@exr:chr-d2h-right-angles). Hai hàng g cho gấp đôi tổng của bảng nhỏ, và hai hàng u cũng vậy. Vậy bảng nhỏ là đủ: 10 đôi và 5 độ dài, mỗi cái năm tích, tất cả 75. Việc này mất ba hoặc bốn phút.

(d) Nó tìm ra một con số sai đứng một mình, và phần lớn các trường hợp có hai số sai. Nó không cho bạn biết một cột có đúng tên hay không: hãy đổi tên hai lớp có cùng cỡ cho nhau, và mọi tổng vẫn như cũ. Nó cũng không nói gì về những nhóm khác.
:::

::: answer exr:chr-xef4-names
(a) Có, $5 + 2 \cdot 2 = 9$. (b) 1 và −1. (c) Theo các tên mới, $C_2'$ đi qua các nguyên tử fluorine, còn theo các tên cũ thì nó đi giữa chúng.
:::

::: solution exr:chr-xef4-names
(a) $15 - 6 = 9$. Danh sách có năm hàng một hướng và hai hàng hai hướng, vậy là $5 + 4 = 9$.

(b) Cho bốn nguyên tử theo vòng các dấu +, −, +, −. Phép quay nửa vòng quanh đường thẳng đi qua hai nguyên tử đối nhau để yên hai nguyên tử này và đổi chỗ hai nguyên tử kia, vốn có cùng dấu. Hình mẫu đứng yên: 1. Phép quay nửa vòng quanh đường thẳng đi giữa các nguyên tử đổi chỗ những nguyên tử cạnh nhau, mà chúng có dấu ngược nhau: −1.

(c) Bây giờ chuyển động này có tên $\mathrm{B_{1g}}$, với 1 cho $C_2'$. Vậy $C_2'$ là trục đi qua các nguyên tử. Trước đây nó có tên $\mathrm{B_{2g}}$, với −1 cho $C_2'$. Khi đó $C_2'$ là trục đi giữa chúng.

(d) $\mathrm{A_{1g}}$ có 1 cho cả hai loại phép quay nửa vòng, $\mathrm{A_{2u}}$ có −1 cho cả hai, và $\mathrm{E_u}$ có 0 cho cả hai. Nếu bạn đổi hai loại ấy cho nhau, trong các hàng này không có gì thay đổi.
:::

## Khó hơn

::: hint exr:chr-c3-needs-pairs
Với (b), $C_3$ làm ba lần là gì? Với (d), những số phức nào có luỹ thừa bậc ba bằng 1? Hãy vẽ chúng thành ba điểm trên một đường tròn.
:::

::: answer exr:chr-c3-needs-pairs
(a) Ba lớp, vậy là 1; 1; 1. (b) $n^3 = 1$, và chỉ $n = 1$ là số thực. (c) 2; −1; −1, với bình phương độ dài 6. (d) 1; $\omega$; $\omega^2$ và 1; $\omega^2$; $\omega$, với $\omega = -\tfrac12 + \tfrac{\sqrt3}{2}\,\mathrm i$.
:::

::: solution exr:chr-c3-needs-pairs
(a) Khi thứ tự không bao giờ quan trọng, $QRQ^{-1} = R$, và mỗi phép là một lớp riêng. Ba bình phương cộng lại bằng ba là 1, 1 và 1.

(b) $C_3$ làm ba lần là $E$, vậy $n^3 = 1$. $n^3 - 1 = (n - 1)(n^2 + n + 1)$, và thừa số thứ hai là $(n + \tfrac12)^2 + \tfrac34$. Với $n$ thực, nó không bao giờ bằng không.

(c) Muốn cắt được thì phải có một đường thẳng mà phép quay 120° đưa đến chính nó. Trong mặt phẳng không có đường nào như thế. Các đặc biểu là 2; −1; −1. Bình phương độ dài là $4 + 1 + 1 = 6$, gấp đôi số phép.

(d) Các nghiệm của $n^2 + n + 1 = 0$ là $\omega = -\tfrac12 + \tfrac{\sqrt3}{2}\,\mathrm i$ và số phức liên hợp của nó, cũng là $\omega^2$. Hai hàng là 1; $\omega$; $\omega^2$ và 1; $\omega^2$; $\omega$. Tổng của chúng là 2, $\omega + \omega^2 = -1$ và lại −1. Đó là cặp mũi tên. Khi lấy số liên hợp, hàng thứ nhất với chính nó là $1 + \omega\omega^* + \omega^2(\omega^2)^* = 3$, còn hàng thứ nhất với hàng thứ hai là $1 + \omega\,(\omega^2)^* + \omega^2\,\omega^* = 1 + \omega^2 + \omega = 0$. Nhiều cuốn sách in hai hàng này với một dấu ngoặc nhọn và gọi chúng là $\mathrm E$.
:::

::: hint exr:chr-order-never-counts
Với (a), hãy viết $QRQ^{-1}$ ra. Với (d), hãy xem @exr:chr-c2-and-ci (c): trước hết cắt bằng một phép. Rồi chỉ ra rằng các phép kia không đưa bạn từ mảnh này sang mảnh khác.
:::

::: answer exr:chr-order-never-counts
(b) Có bao nhiêu phép thì có bấy nhiêu hàng, và cột thứ nhất toàn số 1. (c) Từ chỗ toàn số 1 suy ra rằng số lớp bằng số phép.
:::

::: solution exr:chr-order-never-counts
(a) $QRQ^{-1} = RQQ^{-1} = R$. Vậy trong lớp của $R$ không có gì khác.

(b) Có $h$ lớp, vậy có $h$ hàng. $h$ bình phương của chúng cộng lại bằng $h$, và không bình phương nào nhỏ hơn 1. Vậy tất cả đều là 1.

(c) Nếu mọi bình phương là 1 và tổng của chúng là $h$, thì có $h$ hàng, và do đó có $h$ lớp. Khi ấy mỗi lớp chỉ có một phép. Vậy $QRQ^{-1} = R$ với mọi $Q$, và đó chính là $QR = RQ$.

(d) Lấy một phép $M$. Như ở @exr:chr-c2-and-ci, mỗi mũi tên là tổng của một mũi tên mà $M$ để yên và một mũi tên mà $M$ đảo ngược. Vậy không gian tách ra thành hai mảnh, mảnh "cộng" và mảnh "trừ" của $M$. Gọi $N$ là một phép khác, và cho $\mathbf{v}$ nằm trong mảnh cộng. Khi đó $\mathsf{D}(M)\,\mathsf{D}(N)\mathbf{v} = \mathsf{D}(N)\,\mathsf{D}(M)\mathbf{v} = \mathsf{D}(N)\mathbf{v}$, vậy $\mathsf{D}(N)\mathbf{v}$ cũng nằm trong mảnh cộng. Với mảnh trừ cũng thế. Vậy cả hai mảnh là những khối đối với mọi phép. Bây giờ hãy cắt mỗi mảnh bằng $N$, và cứ thế tiếp tục cho đến khi dùng hết các phép. Cuối cùng, mỗi phép cho cả một mảnh số 1 hoặc −1. Khi đó mỗi mũi tên trong mảnh ấy là một mảnh riêng, có một hướng.
:::

::: hint exr:chr-wheel-in-d3h
Với mỗi phép, hãy hỏi xem trục hay gương của nó chứa $z$, hay nằm ngang $z$. Với các chuyển động quay, hãy nhân số của mũi tên với dấu của thể tích.
:::

::: answer exr:chr-wheel-in-d3h
(b) $z$ ở $\mathrm{A_2''}$, còn $R_z$ ở $\mathrm{A_2'}$. (c) $x$, $y$: 2; −1; 0; 2; −1; 0, hàng $\mathrm{E'}$. $R_x$, $R_y$: 2; −1; 0; −2; 1; 0, hàng $\mathrm{E''}$. (d) Gương $\sigma_\mathrm{h}$.
:::

::: solution exr:chr-wheel-in-d3h
(a) Mũi tên $z$: $E$ và $C_3$ để yên nó, 1 và 1. Các phép quay nửa vòng quanh trục ngang đảo ngược nó, −1. $\sigma_\mathrm{h}$ và $S_3$ đảo ngược nó, −1 và −1. Các gương $\sigma_\mathrm{v}$ chứa nó, 1. Với chuyển động quay $R_z$, hãy nhân với dấu của thể tích, là 1 cho ba lớp đầu và −1 cho ba lớp cuối: 1; 1; −1; 1; 1; −1.

(b) Cả hai có một hướng và có 1 cho $C_3$: chữ cái là $\mathrm A$. Cả hai có −1 cho phép quay nửa vòng quanh trục ngang: số nhỏ là 2. $\sigma_\mathrm{h}$ đảo ngược $z$: hai dấu phẩy. Nó để yên bánh xe, vì bánh xe nằm phẳng trong gương: một dấu phẩy.

(c) Các tổng cho $x$ và $y$ là 2; −1 và 0 ở ba lớp đầu. Gương $\sigma_\mathrm{h}$ để yên cả hai mũi tên, 2. $S_3$ làm với chúng đúng như $C_3$, −1. Một gương $\sigma_\mathrm{v}$ để yên một hướng và đảo ngược hướng kia, 0. Với các chuyển động quay, ba số cuối nhận thêm dấu trừ: −2; 1; 0.

(d) Ở ammonia không có $\sigma_\mathrm{h}$. Ở boron trifluoride, $\sigma_\mathrm{h}$ để yên hai mũi tên $x$ và $y$, vì chúng nằm trong gương. Nó đảo ngược các chuyển động quay quanh chúng, vì nó chứa trục của các chuyển động ấy. Thêm một phép, và một hàng của cái bảng nhỏ tách ra thành hai hàng của cái bảng lớn hơn.
:::
