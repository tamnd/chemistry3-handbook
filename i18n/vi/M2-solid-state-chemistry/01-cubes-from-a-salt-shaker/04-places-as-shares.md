---
title: Vị trí viết bằng phần của cạnh
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/04-places-as-shares.md
source_hash: 6fdd613f
translator: agent:vi-2026-12
reviewed_by: ""
---

Tệp thông tin của một tinh thể trong cơ sở dữ liệu không có hình nào. Nó có sáu con số cho cái hộp và một danh sách ngắn các vị trí. Với muối, danh sách chỉ có hai dòng. Từ mấy con số ấy, bạn vẽ được tinh thể, tìm được hàng xóm của mỗi ion và tính được mọi khoảng cách. Chỉ cần một ý hay để viết ra các vị trí.

## Từ 0 đến 1 {#sec:cub-from-zero-to-one}

::: definition def:cub-fractional (Toạ độ phân số) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy bắt đầu ở một đỉnh của ô mạng. **Toạ độ phân số** $x$, $y$, $z$ của một nguyên tử cho biết phải đi bao xa dọc theo các cạnh $a$, $b$ và $c$ để đến chỗ nó, mỗi số tính bằng phần của độ dài cạnh ấy. Chính đỉnh này là $(0, 0, 0)$, và tâm của ô là $(\tfrac12, \tfrac12, \tfrac12)$.
:::

Một phần thì không có đơn vị. Đó là chỗ mạnh của nó: khi tinh thể nóng lên và cái hộp nở ra chút ít, các con số vẫn đúng, và chúng như nhau cho mọi chất rắn có cùng hình mẫu. Muối và silver chloride (bạc clorua) khác nhau ở $a$. Danh sách của chúng thì giống nhau.

::: figure fig:cub-shares {fig=m2-01-shares-of-an-edge width=1}
Ba lối đi đến cùng một điểm $(\tfrac12, \tfrac12, 0)$. Đi nửa $a$ rồi nửa $b$, hoặc ngược lại, hoặc đi thẳng. Thứ tự không quan trọng.
:::

Hai quy tắc làm cho danh sách ngắn lại.

**Đi một bước trọn vẹn thì không có gì thay đổi.** Vị trí $(0, 0, 0)$ và vị trí $(1, 0, 0)$ cùng một loại, chỉ cách nhau một ô. Vì vậy ta cộng hay trừ những số nguyên cho đến khi mỗi toạ độ nằm từ 0 đến dưới 1. Tám đỉnh của ô chỉ cần một dòng, $(0, 0, 0)$, và đó lại là phép đếm theo phần: tám lần một phần tám.

**Bạn được bắt đầu ở bất cứ đâu.** Hãy cộng cùng ba con số vào mọi vị trí trong danh sách, và bạn vẫn có tinh thể ấy, chỉ khác đỉnh gốc. Trong cuốn sách này chloride nằm ở $(0, 0, 0)$, trong cuốn sách kia lại là sodium. Cả hai đều đúng.

::: figure fig:cub-coordinates {fig=m2-01-coordinates-of-salt width=1}
Tám ion của khối lập phương muối, tô đậm. Các quả bóng nhạt là bản sao của chúng. Bốn dòng là bốn điểm của mạng F. Trong mỗi dòng, $x$ của sodium bằng $x$ của chloride cùng dòng cộng $\tfrac12$, và số 1 thì viết thành 0. Đó là cái cặp của mục trước, viết bằng số.
:::

## Khoảng cách từ một danh sách {#sec:cub-distances}

Trong khối lập phương, đường đi từ chỗ này đến chỗ kia gồm ba đoạn vuông góc với nhau. Nếu các phần hơn kém nhau $\Delta x$, $\Delta y$ và $\Delta z$ thì định lí Pythagoras trong không gian cho
$$ r = a\sqrt{(\Delta x)^2 + (\Delta y)^2 + (\Delta z)^2}. $$ {#eq:cub-length}

Có một cái bẫy. Hàng xóm gần nhất thường nằm trong ô bên cạnh. Một ion sodium ở $(\tfrac34, 0, 0)$ không cách chloride gần nhất ba phần tư cạnh, dù có một ion chloride ở $(0, 0, 0)$. Còn một ion chloride khác ở $(1, 0, 0)$, và ion này chỉ cách một phần tư. Vậy trước hết hãy đưa mỗi hiệu về khoảng từ $-\tfrac12$ đến $\tfrac12$, bằng cách cộng hoặc trừ 1.

::: example ex:cub-caesium (Một ion trong cái lồng tám ion)
**Caesium chloride (xesi clorua).** *Ô mạng của CsCl là khối lập phương cạnh 412,3 pm [@cod9008789]. Chloride nằm ở $(0, 0, 0)$ và caesium ở $(\tfrac12, \tfrac12, \tfrac12)$. Hai ion cách nhau bao xa, mỗi ion có bao nhiêu hàng xóm, và ô mạng có bao nhiêu đơn vị công thức?*

*Lời giải.* Cả ba hiệu đều là $\tfrac12$. Với $a = \qty{412.3}{pm}$, khoảng cách là
$$ r = a\sqrt{\tfrac14 + \tfrac14 + \tfrac14} = \frac{\sqrt{3}}{2}\,a = \qty{357.1}{pm}, $$
tức là nửa đường chéo xuyên qua lòng khối lập phương. Mỗi hiệu có thể là $+\tfrac12$ hoặc $-\tfrac12$, không tuỳ thuộc vào hai hiệu kia. Như thế có $2 \times 2 \times 2 = 8$ ion chloride quanh một ion caesium, mỗi đỉnh một ion. Quanh một ion chloride cũng có 8 ion caesium, vì nhìn từ đầu kia thì các hiệu vẫn thế.

Danh sách có hai dòng, một Cs⁺ và một Cl⁻. Vậy ô mạng chứa một đơn vị công thức.

*Kiểm tra.* Khoảng cách kế tiếp là một cạnh, 412,3 pm, giữa hai ion cùng loại. Nó dài hơn 357,1 pm, vậy tám ion kia đúng là gần nhất.
:::

::: figure fig:cub-caesium {fig=m2-01-caesium-chloride-cell width=1}
Ô mạng của CsCl với một cây thước đặt trên nửa đường chéo. Hộp có một ion ở tâm, vậy mà mạng của nó là P chứ không phải I: ion ở tâm khác loại với các ion ở đỉnh. Các quả bóng vẽ nhỏ để thấy vị trí. Tệp 9008789.
:::

Hãy đọc lại lời chú thích ấy một lần nữa. "Có thứ gì đó ở tâm" chưa phải là "mạng có tâm khối". Muốn là mạng I, bước từ đỉnh đến tâm phải đưa tinh thể về trùng với chính nó. Trong CsCl, bước ấy đặt caesium lên chloride.

Với muối, cùng phép tính ấy cho một bảng nhỏ. Hãy bắt đầu ở một ion chloride tại $(0, 0, 0)$, trong khối lập phương cạnh 564,01 pm.

| Hiệu | Bao nhiêu | Ion | Khoảng cách, pm |
| ---------------- | --------- | --------- | ------------ |
| $(\tfrac12, 0, 0)$ và mọi bộ tương tự | 6 | Na⁺ | 282,0 |
| $(\tfrac12, \tfrac12, 0)$ và mọi bộ tương tự | 12 | Cl⁻ | 398,8 |
| $(\tfrac12, \tfrac12, \tfrac12)$ và mọi bộ tương tự | 8 | Na⁺ | 488,4 |

"Mọi bộ tương tự" nghĩa là mọi thứ tự của ba con số và mọi cách chọn dấu. Dòng đầu có 3 chỗ để đặt $\tfrac12$ và 2 dấu, nên $3 \times 2 = 6$. Dòng thứ hai có 3 chỗ để đặt số 0 và $2 \times 2$ cách chọn dấu, nên là 12. Đây là đoạn đầu của cái tổng dài các lực hút và lực đẩy mà bạn đã gặp ở Tập I1 (@def:cyc-madelung-constant). Một tệp thông tin cho bạn mọi số hạng của tổng ấy.

::: check chk:places-as-shares
1. @fig:cub-check-cell có ba ô mạng A, B, C và một danh sách bốn vị trí. Danh sách ấy là của ô nào?
2. Sau khi bạn dời đỉnh gốc đi $(\tfrac12, 0, 0)$, tâm cũ của ô, $(\tfrac12, \tfrac12, \tfrac12)$, có toạ độ nào?
3. Trong khối lập phương có $a = 400$ pm, hai nguyên tử nằm ở $(0{,}1;\ 0;\ 0)$ và $(0{,}9;\ 0;\ 0)$. Chúng cách nhau bao xa?
:::

::: figure fig:cub-check-cell {fig=m2-01-check-which-cell width=1}
Cho câu tự kiểm tra 1. Danh sách gồm các nguyên tử cùng loại ở $(0, 0, 0)$, $(\tfrac12, \tfrac12, 0)$, $(\tfrac12, 0, \tfrac12)$ và $(0, \tfrac12, \tfrac12)$. Mọi quả bóng nằm trên vách đều được vẽ ra.
:::
