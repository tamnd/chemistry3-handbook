---
title: Từ giai đoạn đến phương trình
source: content/P4-chemical-kinetics/04-one-step-or-many/03-from-steps-to-equations.md
source_hash: b6f35b33
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở F1, Chương 3, bạn đã lập một bảng cho nhà bếp của trường: mỗi món ăn một cột, mỗi nguyên liệu một hàng, và trong mỗi ô là lượng nguyên liệu mà món ấy cần. Chính cái bảng ấy dùng được cho các giai đoạn. Một cột là một giai đoạn. Một hàng là một chất. Trong ô là số hạt của chất ấy mà một sự kiện tạo ra, có dấu trừ nếu sự kiện dùng nó.

Hãy lấy một danh sách ngắn mà bạn sẽ gặp lại ở Chương 6. A biến thành I rồi trở lại, và thỉnh thoảng một B lấy mất I:
$$ (1)\;\; \mathrm{A} \longrightarrow \mathrm{I}, \qquad (-1)\;\; \mathrm{I} \longrightarrow \mathrm{A}, \qquad (2)\;\; \mathrm{I} + \mathrm{B} \longrightarrow \mathrm{P}. $$
Ở đây chiều nghịch là một giai đoạn riêng, mang số $-1$.

::: figure fig:ste-table {fig=p4-04-table-of-steps width=1}
Bảng của danh sách. Một ô chứa số hạt mà một sự kiện tạo ra, và nó âm khi sự kiện dùng hết chất ấy. Ô trống là số 0. Trên đầu mỗi cột là tốc độ của giai đoạn.
:::

## Đọc một hàng, được một phương trình {#sec:ste-read-a-row}

Mỗi cột có một tốc độ, và bạn biết viết nó, vì đó là một giai đoạn (@law:ste-rate-of-a-step): $r_1 = k_1[\mathrm{A}]$, $r_{-1} = k_{-1}[\mathrm{I}]$ và $r_2 = k_2[\mathrm{I}][\mathrm{B}]$. Bây giờ hãy đi dọc theo hàng của I. Giai đoạn 1 tạo ra một, giai đoạn $-1$ dùng một, giai đoạn 2 dùng một:
$$ \frac{\mathrm{d}[\mathrm{I}]}{\mathrm{d}t} = r_1 - r_{-1} - r_2 = k_1[\mathrm{A}] - k_{-1}[\mathrm{I}] - k_2[\mathrm{I}][\mathrm{B}]. $$

::: figure fig:ste-column-to-equation {fig=p4-04-from-column-to-equation width=1}
Một hàng trở thành một phương trình như thế nào. Mỗi số trong hàng được nhân với tốc độ ở đầu cột của nó, rồi các tích được cộng lại.
:::

Chỉ có thế thôi. Không giai đoạn nào bị quên, vì giai đoạn nào cũng có cột của nó. Không dấu nào phải đoán, vì dấu đã nằm trong ô.

::: law law:ste-equations-from-steps (Các phương trình tốc độ của một danh sách giai đoạn) {evidence=lab:ste-counters lean="none: đếm xem mỗi sự kiện tạo ra và dùng những gì, cho một hỗn hợp có thể tích không đổi"}
Trong một hỗn hợp có thể tích không đổi, gọi $r_j$ là tốc độ của giai đoạn $j$, và cho mỗi sự kiện của nó tạo ra $\nu_{ij}$ hạt của chất $i$, trong đó $\nu_{ij}$ âm khi sự kiện dùng các hạt ấy. Khi đó với mỗi chất
$$ \frac{\mathrm{d}c_i}{\mathrm{d}t} = \sum_j \nu_{ij}\, r_j. $$ {#eq:ste-equations-from-steps}
:::

Ở P2, bạn chia một độ dốc cho một con số và có *cái* tốc độ của phản ứng. Với nhiều giai đoạn thì cách ấy không dùng được nữa. Một chất có độ dốc, một giai đoạn có tốc độ, và "tốc độ của phản ứng" chỉ là một cách nói rõ ràng khi các chất nấp bên trong luôn có ít (Chương 6).

::: example ex:ste-five-steps (Hydrogen và bromine, năm giai đoạn)
Chương 10 cần danh sách này. Một phân tử bromine mở thành hai nguyên tử (1). Một nguyên tử bromine lấy một H từ $\ce{H2}$ (2), và nguyên tử hydrogen lấy một Br từ $\ce{Br2}$ (3). Một nguyên tử hydrogen cũng có thể tấn công sản phẩm (−2). Hai nguyên tử bromine lại ghép với nhau (−1). Hãy viết phương trình tốc độ của HBr và của H.

Trước hết là cái bảng. Năm cột là các giai đoạn, theo thứ tự trong lời văn.

| | $\ce{Br2 -> 2Br}$ | $\ce{Br + H2 -> HBr + H}$ | $\ce{H + Br2 -> HBr + Br}$ | $\ce{H + HBr -> H2 + Br}$ | $\ce{2Br -> Br2}$ |
| ------ | ------ | ------ | ------ | ------ | ------ |
| tốc độ | $k_1[\ce{Br2}]$ | $k_2[\ce{Br}][\ce{H2}]$ | $k_3[\ce{H}][\ce{Br2}]$ | $k_{-2}[\ce{H}][\ce{HBr}]$ | $k_{-1}[\ce{Br}]^2$ |
| $\ce{H2}$ | 0 | −1 | 0 | +1 | 0 |
| $\ce{Br2}$ | −1 | 0 | −1 | 0 | +1 |
| HBr | 0 | +1 | +1 | −1 | 0 |
| H | 0 | +1 | −1 | −1 | 0 |
| Br | +2 | −1 | +1 | +1 | −2 |

Rồi đến các hàng:
$$ \frac{\mathrm{d}[\ce{HBr}]}{\mathrm{d}t} = k_2[\ce{Br}][\ce{H2}] + k_3[\ce{H}][\ce{Br2}] - k_{-2}[\ce{H}][\ce{HBr}], $$
$$ \frac{\mathrm{d}[\ce{H}]}{\mathrm{d}t} = k_2[\ce{Br}][\ce{H2}] - k_3[\ce{H}][\ce{Br2}] - k_{-2}[\ce{H}][\ce{HBr}]. $$
Hai phương trình chỉ khác nhau ở một dấu, dấu của $k_3$: giai đoạn này tạo ra một chất và dùng chất kia. Trong hàng của Br có các số 2 và −2, vì một sự kiện của giai đoạn 1 tạo ra hai nguyên tử.
:::

Bạn giải được những phương trình như thế bằng máy tính, theo từng bước thời gian nhỏ (F5), và F1 có phương pháp: độ dốc nhân thời gian, lặp đi lặp lại. Trong hình động, bạn tự ghép một danh sách, và bảng cùng các đường cong lớn lên theo nó.

::: figure fig:ste-build {fig=p4-04-build-a-mechanism width=1 interactive=build-a-mechanism}
Một danh sách do bạn dựng. Hãy bật và tắt bốn giai đoạn. Mỗi giai đoạn thêm một cột vào bảng, và các đường cong được tính từ phương trình của các hàng. Các hằng số tự đặt ra.
:::

## Những tổng mà không giai đoạn nào thay đổi được {#sec:ste-sums-that-stay}

Trước khi tin một hệ phương trình, hãy thử nó. Phép thử tốt nhất chỉ mất hai phút. Nguyên tử không biến mất, nên có những tổng của các hàng phải bằng 0 ở *mọi* cột.

Hãy đếm nguyên tử hydrogen trong bảng của @ex:ste-five-steps: hai lần hàng của $\ce{H2}$, cộng hàng của HBr, cộng hàng của H. Các cột cho $0$, $-2+1+1 = 0$, $1-1 = 0$, $2-1-1 = 0$ và $0$. Vậy $2[\ce{H2}] + [\ce{HBr}] + [\ce{H}]$ không đổi trong suốt phản ứng, dù các hằng số có là bao nhiêu. Với bromine cũng thế: $2[\ce{Br2}] + [\ce{HBr}] + [\ce{Br}]$.

::: figure fig:ste-stays-constant {fig=p4-04-what-stays-constant width=1}
Hai tổng của các hàng, lấy từ bảng của hydrogen và bromine. Mỗi tổng bằng 0 ở mọi cột, nên không giai đoạn nào thay đổi được nó. Một tổng đếm nguyên tử hydrogen, tổng kia đếm nguyên tử bromine.
:::

Còn tổng nào nữa không? Năm chất có năm hàng. Nếu ba trong các cột là độc lập thì những thay đổi của cả hỗn hợp có ba hướng, và còn lại $5 - 3 = 2$ tổng không bao giờ đổi. Ở đây các cột 1, 2 và 3 độc lập, còn hai cột kia chính là hai cột đầu với dấu ngược lại. Vậy có hai tổng, và không có tổng thứ ba.

::: figure fig:ste-check-one-row {fig=p4-04-check-one-row width=1}
Cho câu hỏi 1 và 2 của phần kiểm tra. Bảng của một danh sách có một chất giúp việc E. Còn thiếu một hàng.
:::

Trong một danh sách có chất xúc tác, một trong các tổng đếm chất giúp việc ấy. Lúc nào nó cũng ở đâu đó, hoặc tự do hoặc đã gắn, nên *phần tự do cộng phần đã gắn* là không đổi. Tổng này gánh một nửa Chương 11.

::: check chk:from-steps-to-equations
1. Hãy điền hàng còn thiếu ở @fig:ste-check-one-row.
2. Hãy viết phương trình tốc độ của E cho danh sách này. Tổng nào có E bên trong mà không bao giờ thay đổi?
3. Với $\ce{2A -> P}$, một học sinh viết phương trình $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k[\mathrm{A}]^2$, với $k$ như trong @law:ste-rate-of-a-step. Còn thiếu gì, và bạn thấy nó ở đâu trong bảng?
4. Trong một bảng cho các chất có thật, một cột cho +1 khi bạn cộng số nguyên tử oxygen. Bạn biết ngay điều gì?
:::

Cho đến giờ, mỗi chiều nghịch có một cột riêng, với một hằng số riêng. Nhưng hai chiều của một giai đoạn không phải là hai người xa lạ. Chiều này có biết gì về chiều kia không?
