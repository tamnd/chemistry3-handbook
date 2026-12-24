---
title: Khi quy tắc không còn đúng
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/06-when-the-rule-fails.md
source_hash: 921f8fc8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Những mái nhà nghiêng {#sec:cpl-roof}

Hãy nhìn vòng của 4-ethylphenol một lần nữa. Hai vạch đôi, vậy bốn vạch cao bằng nhau? Trong đường cong đo được, chúng cao 0,86; 0,93; 1,00 và 0,92, từ trái sang. Các vạch trong cao hơn các vạch ngoài một chút. Nếu bạn đặt thước lên hai đỉnh của mỗi cặp, bạn được hai đường dốc đi lên về phía nhau, như hai bên của một mái nhà.

Lúc đầu, điều này giúp ích. Cái lược của hai bạn cặp *nghiêng* về phía nhau, nên một cái lược cho bạn biết bạn cặp của nó đứng ở phía nào. Nhưng mái nhà cũng là một lời cảnh báo. Nó nói rằng hai tín hiệu không ở xa nhau. Khi chúng đến gần nhau hơn, mái nhà dốc hơn, và chẳng mấy chốc bạn không đếm được nữa.

Thế nào là "gần"? Khoảng cách tính bằng ppm không nói gì ở đây. Hãy so khoảng cách của hai tín hiệu *tính bằng héc*, $\Delta\nu$, với bước $J$ của chúng, cũng tính bằng héc. Cặp số ấy quyết định.

## Hai spin trong một khung {#sec:cpl-two-spins}

Với hai hạt nhân, bài toán giải được chính xác, chỉ cần một cái bảng hai hàng và hai cột. Tập F1 có giải một bảng loại này (@sec:eig-levels). Nếu bạn bỏ qua khung này, hãy mang theo @eq:cpl-two-spins.

::: derivation der:cpl-two-spins (Bốn vạch, chính xác) {lean="none: một bảng hai nhân hai, được giải trong bài"}
1. *Bốn trạng thái.* Hai hạt nhân A và B, mỗi hạt nhân lên hoặc xuống: cả hai lên, cả hai xuống, lên và xuống, xuống và lên. Ta viết năng lượng bằng héc. Tần số trung bình của hai hạt nhân là $\nu_0$, và chúng cách nhau $\Delta\nu$.

2. *Cùng hướng.* Cả hai lên và cả hai xuống là hai trạng thái riêng. Tương tác cho mỗi trạng thái $+\tfrac14J$.

3. *Ngược hướng.* "A lên, B xuống" và "A xuống, B lên" nhận $-\tfrac14J$. Năng lượng của chúng khác nhau $\Delta\nu$. Nhưng chúng không phải là trạng thái riêng. Tương tác có thể lật cả hai spin cùng một lúc, một lên và một xuống, và việc đó gần như không tốn gì khi hai hạt nhân gần giống nhau. Vậy hai trạng thái ấy trộn vào nhau. Trong bảng, phần trộn là $\tfrac12J$:
$$ -\tfrac14J + \begin{pmatrix} +\tfrac12\Delta\nu & \tfrac12J \\ \tfrac12J & -\tfrac12\Delta\nu \end{pmatrix} . $$

4. *Các năng lượng.* Các giá trị riêng của bảng là $\pm\tfrac12D$, với
$$ D = \sqrt{\Delta\nu^2 + J^2} . $$

5. *Các vạch.* Mỗi vạch là một bước nhảy lật một spin. Từ "cả hai xuống" đến từng trạng thái trộn, và từ mỗi trạng thái trộn đến "cả hai lên", có bốn bước nhảy. Khoảng cách của chúng đến chính giữa là
$$ \pm\tfrac12(D + J) \quad\text{và}\quad \pm\tfrac12(D - J) . $$

6. *Các chiều cao.* Một trạng thái trộn là $c$ lần trạng thái này cộng $s$ lần trạng thái kia, với $c^2 + s^2 = 1$ và $2cs = J/D$. Trong một bước nhảy, hai phần cộng lại hoặc chống nhau, và chiều cao đi theo bình phương: $(c \pm s)^2 = 1 \pm 2cs$. Vậy các vạch trong có $1 + J/D$, các vạch ngoài có $1 - J/D$.
:::

::: law law:cpl-two-spins (Hai hạt nhân tương tác) {lean="none: được giải trong khung ở trên"}
Hai hạt nhân cách nhau $\Delta\nu$ và có bước $J$ cho bốn vạch quanh điểm giữa của chúng. Với $D = \sqrt{\Delta\nu^2 + J^2}$, đó là
$$ \begin{aligned} \text{ngoài:}\quad & \pm\tfrac12(D + J), & \text{chiều cao } 1 - J/D, \\ \text{trong:}\quad & \pm\tfrac12(D - J), & \text{chiều cao } 1 + J/D. \end{aligned} $$ {#eq:cpl-two-spins}
:::

Hãy nhìn hai đầu của công thức này. Nếu hai tín hiệu ở xa nhau, $J/D$ gần bằng 0. Cả bốn vạch cao bằng nhau, và bạn có hai vạch đôi gọn gàng. Nếu hai độ chuyển dịch *bằng nhau*, thì $D = J$. Các vạch ngoài có chiều cao bằng 0, còn hai vạch trong cùng đứng ở chính giữa. Còn lại một vạch. Đó là lí do vì sao ba hydrogen giống nhau của nhóm $\ce{CH3}$ không cho thấy cái lược nào giữa chúng với nhau (@sec:cpl-own-group). Với hai hạt nhân, khung ở trên đã chứng minh điều đó. Với ba hạt nhân thì điều đó cũng đúng, và chúng tôi không chứng minh ở đây.

::: figure fig:cpl-roof-slider {fig=a2-08-roof-slider width=1 interactive=roof-slider}
Hai bạn cặp có bước 8 Hz tiến lại gần nhau. Từ trên xuống, khoảng cách của chúng là 200, 40, 20 và 0 Hz. Bước giữ nguyên, các vạch ngoài mờ dần, và cuối cùng còn một vạch. Trên màn hình, bạn tự dời chúng. Tính với @eq:cpl-two-spins.
:::

::: example ex:cpl-roof (Mái nhà của 4-ethylphenol dốc bao nhiêu?)
*Khoảng cách.* $(6{,}882 - 6{,}519) \times 500 = 182$ Hz, và $J = 8{,}0$ Hz. Vậy $D = \sqrt{182^2 + 8{,}0^2} = 182$ Hz.

*Các chiều cao.* $J/D = 0{,}044$. Vạch ngoài so với vạch trong là $(1 - 0{,}044)/(1 + 0{,}044) = 0{,}92$.

*Phép đo.* $0{,}86/0{,}93 = 0{,}92$ ở bên trái, và $0{,}92/1{,}00 = 0{,}92$ ở bên phải. Mái nhà có thật, và nó dốc đúng như tính.
:::

## Bốn vạch mà không phải vạch bốn {#sec:cpl-no-quartet}

Hãy lấy $J = 8$ Hz và khoảng cách 20 Hz. Các vạch đứng ở $\pm14{,}8$ và $\pm6{,}8$ Hz, với chiều cao 0,63 và 1,37. Nhỏ, lớn, lớn, nhỏ. Trông có giống một vạch bốn không? Hãy so hai hình trong @fig:cpl-no-quartet.

::: figure fig:cpl-no-quartet {fig=a2-08-four-lines-no-quartet width=1}
Bên trái, hai hydrogen là bạn cặp và đứng gần nhau. Bên phải, một vạch bốn thật, của một nhóm có ba láng giềng giống nhau. Hãy đo các khoảng cách trước khi đếm. Tính với bước 8 Hz.
:::

- Trong vạch bốn, cả ba khoảng cách bằng nhau. Ở đây chúng là 8,0; 13,5 và 8,0 Hz.
- Trong vạch bốn, các chiều cao theo tỉ lệ 1 và 3. Ở đây là 1 và 2,2.
- Vạch bốn cần một bạn cặp có ba hydrogen ở chỗ khác trên phổ. Ở đây không có, vì cả hai bạn cặp đều nằm trong hình.

Phép thử thứ ba là tốt nhất. Một cái lược không có bạn cặp phải làm bạn dừng lại.

## Ở đây tôi được đếm không? {#sec:cpl-may-i-count}

| $\Delta\nu/J$ | vạch ngoài so với vạch trong | Bạn được làm gì |
| ---: | ---: | --- |
| từ 20 trở lên | trên 0,90 | Đếm, và đo bước. |
| 10 | 0,82 | Đếm. Mái nhà rất dễ thấy. |
| 5 | 0,67 | Với hai bạn cặp đơn lẻ, bạn vẫn đọc được bước. Với nhóm lớn hơn, hãy đếm cẩn thận. |
| 2 đến 3 | 0,4 đến 0,5 | Đừng đếm. Hãy dùng @eq:cpl-two-spins hoặc máy tính. |
| từ 1 trở xuống | dưới 0,2 | Bạn thấy một hoặc hai vạch, bên cạnh có những vạch rất nhỏ. |

Giới hạn 10 là một thói quen, không phải định luật. Bản thân bước gần như không hề gì. Trong @eq:cpl-two-spins, khoảng cách giữa một vạch ngoài và vạch trong bên cạnh nó luôn đúng bằng $J$. Cái bị sai là số vạch, các chiều cao, và chỗ của tín hiệu, vì chỗ ấy không còn ở giữa vạch đôi của nó.

Có hơn hai hạt nhân thì số vạch cũng tăng nhanh. Bốn hydrogen của catechol có $\Delta\nu = 34$ Hz và các bước từ 8 Hz trở xuống, và cả bốn trò chuyện với nhau. Danh sách có mười vạch trong hai nhóm, và không ai gọi tên được từng vạch một. "Hai và hai hydrogen, ở gần nhau, mỗi nhóm là ảnh gương của nhóm kia" là tất cả những gì bạn nên đọc ra từ đó, và chừng ấy đủ để nhận ra kiểu.

Bạn làm được gì? Hãy sang một nam châm mạnh hơn. Khoảng cách tính bằng héc tăng lên, bước giữ nguyên, nên tỉ số tốt hơn (@fig:cpl-check-simple). Đó là lí do thứ hai khiến nhà hoá học trả tiền cho những nam châm lớn. Một dung môi khác cũng có thể giúp, vì nó dời các độ chuyển dịch (Chương 7). Còn nếu hai hydrogen giống nhau vì đối xứng thì không gì giúp được, vì khi ấy chẳng có gì để thấy.

::: check chk:cpl-simple
@fig:cpl-check-simple có ba cặp bạn cặp.

1. Với cặp nào bạn được dùng quy tắc đơn giản? Hãy tính $\Delta\nu/J$.
2. Cặp B được đưa sang một máy 1000 MHz. Ở đó tỉ số của nó là bao nhiêu?
3. Bốn vạch có các khoảng cách 7, 12 và 7 Hz. Đó có phải là vạch bốn không? Nêu hai lí do.
:::

::: figure fig:cpl-check-simple {fig=a2-08-check-is-it-simple width=1}
Cho bài tự kiểm tra. Ba cặp ở 500 MHz, với độ chuyển dịch và bước của chúng. Tự đặt cho trang này.
:::
