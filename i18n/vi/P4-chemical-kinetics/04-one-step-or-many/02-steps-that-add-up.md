---
title: Các giai đoạn cộng lại
source: content/P4-chemical-kinetics/04-one-step-or-many/02-steps-that-add-up.md
source_hash: 26e48f05
translator: agent:vi-2026-12
reviewed_by: ""
---

Ozone phân huỷ khi trong không khí có một ít nitrogen monoxide. Hai giai đoạn làm việc ấy, và ngay từ đầu phải có sẵn một nguyên tử oxygen:
$$ \ce{NO + O3 -> NO2 + O2}, \qquad \ce{NO2 + O -> NO + O2}. $$
Hãy cộng chúng như cộng hai dòng của một phép tính. Mọi thứ ở vế trái gom sang trái, mọi thứ ở vế phải gom sang phải:
$$ \ce{NO + O3 + NO2 + O -> NO2 + O2 + NO + O2}. $$
$\ce{NO}$ có ở cả hai vế, và $\ce{NO2}$ cũng vậy. Gạch chúng đi thì còn lại $\ce{O3 + O -> 2O2}$. Cái bị gạch đi vẫn đã có mặt ở đó. Chỉ là bạn không thấy nó trong tổng.

::: figure fig:ste-steps-cancel {fig=p4-04-steps-cancel width=1}
Hai giai đoạn trong khung của chúng, và bên dưới là tổng, không có khung. Cái gì có ở cả hai vế thì bị gạch đi.
:::

## Tạo ra rồi dùng, dùng rồi tạo ra {#sec:ste-two-kinds-of-hidden}

Hai chất đã bị gạch đi, và chúng không cùng một loại. Hãy theo từng chất qua hai dòng, theo thứ tự các sự kiện. $\ce{NO2}$ được *tạo ra* trước và bị *dùng* sau. $\ce{NO}$ bị *dùng* trước và được *tạo ra* lại sau. Chất thứ nhất là chất trung gian (@def:fas-intermediate). Chất thứ hai là [[catalyst|chất xúc tác]]: lúc đầu phải có nó, và lúc cuối nó lại có mặt.

::: figure fig:ste-hidden {fig=p4-04-hidden-made-and-used width=1}
Lượng của một chất nấp bên trong, theo thời gian phản ứng. Một chất trung gian bắt đầu từ 0, tăng lên, rồi trở về 0. Trong tập sách này, nó luôn có cùng một màu tím.
:::

::: figure fig:ste-catalyst-or-intermediate {fig=p4-04-catalyst-or-intermediate width=1}
Vẫn hai giai đoạn ấy, đọc hai lần. Một mũi tên đi theo $\ce{NO}$ từ chỗ nó bị dùng đến chỗ nó trở lại, và một mũi tên khác đi theo $\ce{NO2}$ từ chỗ nó được tạo ra đến chỗ nó bị dùng.
:::

Người ta biết hằng số của hai giai đoạn này, và cũng biết hằng số của giai đoạn trực tiếp $\ce{O + O3 -> 2O2}$. Tính bằng $\unit{cm^3/s}$ cho mỗi cặp hạt, chúng là $1{,}8 \times 10^{-14}$, $1{,}0 \times 10^{-11}$ và $8{,}0 \times 10^{-15}$ ở 25 °C [@atkinson2004, trang 1463 và 1464]. Một nguyên tử oxygen gặp một $\ce{NO2}$ thì phản ứng dễ gấp một nghìn lần so với khi gặp một $\ce{O3}$. Vậy một ít $\ce{NO2}$ có thể làm được nhiều việc. Chính vì thế mà tổng nói cho ta biết ít đến vậy: có hay không có chất giúp việc, tổng vẫn là một.

## Mỗi giai đoạn chạy bao nhiêu lần {#sec:ste-how-often}

Trong danh sách cho $\ce{N2O5}$ ở P2 (@mech:fas-n2o5), có một giai đoạn chạy hai lần cho mỗi lượt của phương trình. Ở đó chúng ta nhìn là thấy. Với một danh sách dài hơn, bạn cần một phương pháp.

Gọi $w_j$ là số lần mà giai đoạn $j$ chạy. Một chất nấp bên trong phải vừa khít: được tạo ra bao nhiêu lần thì bị dùng bấy nhiêu lần. Với $\ce{NO3}$, giai đoạn 1 tạo ra một, giai đoạn 2 dùng một và giai đoạn 3 dùng một. Vậy $w_1 - w_2 - w_3 = 0$. Với $\ce{NO}$, giai đoạn 2 tạo ra một và giai đoạn 3 dùng một, nên $w_2 - w_3 = 0$. Các số nguyên nhỏ nhất là $w_2 = w_3 = 1$ và $w_1 = 2$. Với chúng, tổng là
$$ \ce{2N2O5 + 2NO2 -> 4NO2 + O2 + 2NO2}, $$
và hai $\ce{NO2}$ bị gạch đi. Phương trình của bạn học sinh hiện ra.

::: figure fig:ste-how-often {fig=p4-04-how-often-each-step width=1}
Mỗi giai đoạn chạy bao nhiêu lần cho một lượt của phương trình. Hai chất nấp bên trong quyết định các con số: mỗi chất phải được tạo ra đúng bằng số lần nó bị dùng.
:::

Các con số này là số đếm cho một lượt của phương trình. Chúng không nói gì về nhanh hay chậm. Giai đoạn đầu của $\ce{N2O5}$ chạy tới chạy lui nhiều lần trước khi giai đoạn 2 xảy ra một lần. Khi cân đối, bạn chỉ đếm hiệu: chiều thuận trừ chiều nghịch.

::: pitfall pit:ste-adds-up (Cộng lại đúng thì chưa đủ)
Một danh sách cộng lại cho đúng phương trình: đó là phép thử đầu tiên và cũng là phép thử yếu nhất. Trong một buổi tối, bạn nghĩ ra được mười danh sách cho một phương trình bất kì, và tất cả đều cộng lại đúng. Danh sách nào không đúng thì bị loại. Danh sách nào đúng thì mới chỉ được cho vào cửa.
:::

::: check chk:steps-that-add-up
1. Hãy cộng ba giai đoạn ở @fig:ste-check-adds-up. Chúng có cho phương trình đứng bên dưới không?
2. Trong danh sách ở câu 1, những chất nào nấp bên trong, và có chất nào là chất xúc tác không?
3. Một danh sách có các giai đoạn $\ce{A -> X}$, $\ce{X -> Y}$ và $\ce{Y -> A}$. Tổng là gì, và danh sách này làm gì?
4. Có người cộng $\ce{Br2 -> 2Br}$, $\ce{Br + H2 -> HBr + H}$ và $\ce{H + Br2 -> HBr + Br}$, mỗi giai đoạn một lần. Trong tổng có cái gì đáng lẽ không nên có? Bạn được phép bỏ giai đoạn nào trong ba giai đoạn ra khỏi tổng?
:::

::: figure fig:ste-check-adds-up {fig=p4-04-check-adds-up width=0.8}
Cho câu hỏi 1 và 2 của phần kiểm tra. Ba giai đoạn với các chất tự đặt ra, và một phương trình.
:::

Phép cộng cho biết lúc cuối cái gì đã mất. Bây giờ bạn muốn biết *trong khi* phản ứng thì có những gì, từng giây một. Muốn thế, danh sách phải trở thành một hệ phương trình.
