---
title: Hàng nhân hàng
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/03-row-times-row.md
source_hash: 299c575e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 6, bạn đã nhân một hàng với một hàng dấu và được một hàng khác. Bạn có thể nhân hai hàng bất kì, từng số một. Kết quả ấy có nghĩa gì, và trong đó có những gì?

## Hai thứ cùng một lúc {#sec:apt-two-things}

Hãy lấy hai thứ nằm trong cùng một phân tử, mỗi thứ có hàng riêng. Đó có thể là một đám mây electron loại này đứng cạnh một mũi tên loại kia, hoặc hai dao động cùng chạy một lúc. Hãy mô tả chúng bằng các con số: $f_1, f_2, \dots$ cho thứ thứ nhất và $g_1, g_2, \dots$ cho thứ thứ hai. Rồi lập mọi tích $f_1g_1$, $f_1g_2$ và cứ thế tiếp. Các tích này làm thành một bộ riêng, vì một phép đưa các tích đến các tích.

Đặc biểu của bộ này là gì? Giả sử một phép biến $f_1$ thành $D_{11}f_1 + \dots$ và biến $g_1$ thành $D'_{11}g_1 + \dots$. Khi đó $f_1g_1$ trở thành $D_{11}D'_{11}f_1g_1 + \dots$, và tích $D_{11}D'_{11}$ đứng trên đường chéo. Cộng trên mọi cặp: $(D_{11} + D_{22} + \dots)(D'_{11} + D'_{22} + \dots)$. Tổng đường chéo của các tích bằng tích của hai tổng đường chéo.

::: definition def:apt-row-times-row (Hàng nhân hàng) {lean="none: một định nghĩa, lí do nằm trong đoạn văn đứng trước"}
Tích của hai hàng là bộ có đặc biểu cho mỗi phép là $\chi(R)\,\chi'(R)$, tức là tích của hai đặc biểu. Sách gọi nó là **tích trực tiếp** và viết $\mathrm{E}\times\mathrm{E}$ hoặc $\mathrm{E}\otimes\mathrm{E}$.
:::

::: figure fig:apt-row-row {fig=f7-07-row-times-row width=1}
Hai hàng của ammonia, nhân với nhau từng cột một. Cỡ của các lớp không có vai trò gì ở đây. Chúng chỉ xuất hiện sau, khi bạn tách cái tích ra.
:::

Tích của hai hàng là một bộ, và không phải lúc nào cũng là một hàng. $\mathrm{E}\times\mathrm{E}$ có các đặc biểu 4; 1; 0. Không hàng nào bắt đầu bằng 4.

::: example ex:apt-e-times-e (Trong $\mathrm{E}\times\mathrm{E}$ có gì?)
*Công thức.* $\mathrm{A_1}$: $(4 + 2\cdot1 + 0)/6 = 1$. $\mathrm{A_2}$: $(4 + 2 - 0)/6 = 1$. $\mathrm{E}$: $(8 - 2 + 0)/6 = 1$. Vậy $\mathrm{E}\times\mathrm{E} = \mathrm{A_1} + \mathrm{A_2} + \mathrm{E}$.

*Đó là những tích nào?* Lấy hai mũi tên ngang trục, $(x_1, y_1)$ và $(x_2, y_2)$. Có thể lập bốn tích: $x_1x_2$, $x_1y_2$, $y_1x_2$ và $y_1y_2$.

- $x_1x_2 + y_1y_2$ là tích vô hướng của hai mũi tên. Nó do các độ dài và một góc làm thành, mà không phép nào làm thay đổi những thứ này. Đó là $\mathrm{A_1}$.
- $x_1y_2 - y_1x_2$ cho biết phải quay bao xa để đi từ mũi tên thứ nhất đến mũi tên thứ hai, và quay theo chiều nào. Phép gương đảo ngược chiều ấy. Đó là $\mathrm{A_2}$, hàng của bánh xe.
- Còn lại hai tích, $x_1x_2 - y_1y_2$ và $x_1y_2 + y_1x_2$. Chúng là cặp $\mathrm{E}$.

*Nếu hai mũi tên là một*, thì $x_1y_2 - y_1x_2 = 0$, và $\mathrm{A_2}$ biến mất. Còn lại là $x^2 + y^2$ và cặp $x^2 - y^2$, $2xy$. Bạn gặp lại chúng ở cột cuối của cái bảng in sẵn (@fig:chr-printed).
:::

::: figure fig:apt-products {fig=f7-07-table-of-products width=0.85}
Mọi tích của các hàng của ammonia. Hai phía của đường chéo giống nhau, vì thứ tự của hai thừa số không bao giờ quan trọng.
:::

## Chẵn và lẻ {#sec:apt-even-odd}

Nếu phân tử có tâm, thì một phần của cái tích chẳng tốn công gì. Hàng g có cùng một số cho một phép và cho phép ấy sau phép nghịch đảo, còn hàng u có số ngược lại. Vậy các dấu đối với tâm nhân với nhau như cộng và trừ:
$$ \mathrm{g}\times\mathrm{g} = \mathrm{g}, \qquad \mathrm{g}\times\mathrm{u} = \mathrm{u}, \qquad \mathrm{u}\times\mathrm{u} = \mathrm{g} . $$

::: figure fig:apt-even-odd {fig=f7-07-even-times-odd width=1}
Một hình mẫu chẵn, một hình mẫu lẻ, và tích của chúng. Từng ô một, cộng nhân trừ thành trừ. Cái tích đổi dấu khi đi qua tâm, nên nó lẻ.
:::

## Khi nào trong tích có hàng thứ nhất? {#sec:apt-first-row}

Hãy nhìn lại @fig:apt-products. Hàng thứ nhất, $\mathrm{A_1}$, xuất hiện ba lần, và lần nào cũng nằm trên đường chéo. Có phải là tình cờ không?

Hãy hỏi trung bình. Số lần hàng thứ nhất có mặt trong tích của hàng $i$ với hàng $j$ bằng trung bình các đặc biểu của tích ấy, $\frac1h\sum_R \chi_i(R)\chi_j(R)$. Nhưng tổng này chính là tổng của các góc vuông (@prop:chr-right-angles). Nó bằng $h$ với một hàng và chính nó, và bằng 0 với hai hàng khác nhau.

::: proposition prop:apt-only-with-itself (Muốn có hàng thứ nhất, phải nhân một hàng với chính nó) {lean="none: đây là quy tắc về các góc vuông, đọc theo cách khác"}
Tích của hai hàng chứa hàng thứ nhất của bảng đúng một lần nếu hai hàng ấy là một, và không lần nào nếu chúng khác nhau.
:::

*Quy tắc này đúng ở mọi nơi các góc vuông đúng*: ta đã kiểm tra chúng cho mỗi bảng của tập sách này, còn với ammonia thì bạn đã làm bằng tay.

::: figure fig:apt-only-itself {fig=f7-07-first-row-only-with-itself width=0.85}
Hàng thứ nhất có mặt mấy lần trong một tích, với mười hàng của hình bát diện. Nó có mặt một lần trên đường chéo, và không có ở chỗ nào khác.
:::

Quy tắc này nghe như một nhận xét nhỏ về các cái bảng. Thật ra nó là lí do của phần lớn các số 0 trong hoá học. Chương 9 nhân hai trạng thái của một phân tử với một cú đẩy của ánh sáng, và hỏi trong tích có hàng thứ nhất không. Nếu không có, ánh sáng đi qua và chẳng có gì xảy ra.

::: figure fig:apt-check-product {fig=f7-07-check-product width=0.85}
Cho phần tự kiểm tra: một tích của hai hàng của ammonia, với các ô còn trống.
:::

::: check chk:apt-product
1. Hãy điền vào các ô trong @fig:apt-check-product. Đó là hàng nào?
2. Với nước, $\mathrm{B_1}\times\mathrm{B_2}$ là gì? Còn $\mathrm{B_1}\times\mathrm{B_1}$?
3. Một phân tử có tâm. Hàng thứ nhất có thể có mặt trong tích của một hàng g với một hàng u không? Hãy nêu lí do mà không dùng bảng nào.
4. Với ammonia, $\mathrm{E}\times\mathrm{E}\times\mathrm{E}$ có bao nhiêu hướng? Trong đó có mấy lần $\mathrm{A_1}$?
:::
