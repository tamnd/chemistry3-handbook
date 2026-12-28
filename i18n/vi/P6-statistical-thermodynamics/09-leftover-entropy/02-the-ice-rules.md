---
title: Các quy tắc của nước đá
source: content/P6-statistical-thermodynamics/09-leftover-entropy/02-the-ice-rules.md
source_hash: caab6489
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 0 K, nước đá còn sót lại được cái gì? Ở đó chẳng còn gì chuyển động để mà dừng lại. Nhưng một vật có thể đứng yên ở *một trong nhiều* tư thế. Vậy hãy xem các nguyên tử đứng ra sao.

## Mạng của các nguyên tử oxygen {#sec:lef-net}

Các nguyên tử oxygen trong nước đá có chỗ cố định. Mỗi nguyên tử có bốn láng giềng, cách nó 276 pm, ở bốn đỉnh của một tứ diện. Hãy xoay mẩu nước đá trong @fig:lef-net và tìm một nguyên tử có đủ bốn đường nối.

::: figure fig:lef-net {fig=p6-09-oxygen-net-of-ice width=1 interactive=p6-09-oxygen-net-of-ice}
Một mẩu nước đá, chỉ vẽ các nguyên tử oxygen. Mỗi nguyên tử bên trong có bốn láng giềng. Các nguyên tử ở mép thì thiếu mất vài láng giềng. Nguyên tử màu xanh ở hai hình là cùng một nguyên tử. Bên trái, bốn đường nối của nó có màu cam, một đường lên trên và ba đường xuống dưới. Bên phải, các đường nối của một vòng sáu nguyên tử có màu cam. Trong hình động, bạn xoay được mẩu nước đá.
:::

Mạng này không có lựa chọn nào. Viên đá nào cũng có cùng một mạng, trừ vài lỗi. Nếu nước đá chỉ gồm các nguyên tử oxygen thì cuốn sổ của nó bắt đầu bằng số không.

## Hai quy tắc cho các nguyên tử hydrogen {#sec:lef-two-rules}

Một nguyên tử hydrogen nằm trên đường nối giữa hai nguyên tử oxygen. Nó liên kết với một trong hai, và đứng ở chừng một phần ba quãng đường. Với nguyên tử oxygen kia, nó tạo một liên kết hydrogen. Vậy trên đường nối của mình, nó có hai chỗ, mỗi chỗ gần một đầu.

::: definition def:lef-ice-rules (Hai quy tắc của nước đá)
1. Trên mỗi đường nối giữa hai nguyên tử oxygen láng giềng có đúng một nguyên tử hydrogen.
2. Gần mỗi nguyên tử oxygen có đúng hai nguyên tử hydrogen.
:::

::: figure fig:lef-two-rules {fig=p6-09-two-rules width=1}
Hai quy tắc của nước đá, vẽ phẳng. Trái: một nguyên tử hydrogen trên mỗi đường nối. Phải: mỗi nguyên tử oxygen có hai nguyên tử hydrogen ở gần và hai ở xa.
:::

Quy tắc thứ hai chỉ nói rằng tinh thể gồm các phân tử nước, $\ce{H2O}$, chứ không gồm $\ce{OH-}$ và $\ce{H3O+}$. Quy tắc thứ nhất nói rằng các láng giềng giữ nhau bằng liên kết hydrogen. Cả hai quy tắc cộng lại vẫn để ngỏ nhiều điều. Chúng không nói hai nguyên tử hydrogen *nào* ở gần.

::: example ex:lef-six-ways (Sáu cách của một phân tử)
Một phân tử có bốn đường nối, và hai nguyên tử hydrogen của nó chiếm hai đường. Nguyên tử hydrogen thứ nhất có bốn đường để chọn, nguyên tử thứ hai có ba. Như thế là 12. Nhưng hai nguyên tử giống nhau, nên mỗi cặp đường đã bị đếm hai lần. Vậy có
$$ \frac{4\times3}{2} = 6 $$
cách.

*Nhìn lại.* Đây là câu trả lời cho câu hỏi đầu của phần dự đoán. Bạn đã nói 4 chăng? Có lẽ khi ấy bạn nghĩ đến bốn đỉnh, mỗi đỉnh một cách.
:::

::: figure fig:lef-six-ways {fig=p6-09-six-ways-to-turn width=1 interactive=p6-09-six-ways-to-turn}
Một phân tử nước ở giữa bốn láng giềng, theo sáu cách mà nó có thể nằm. Trong hình động, bạn chọn một cách và xoay hình.
:::

Nếu phân tử nào cũng được tự do chọn trong sáu cách của mình thì một mol nước đá sẽ giữ lại $R\ln6 = 14{,}9$ J/(K mol). Khoảng hụt chưa bằng một phần tư con số này. Vậy lựa chọn không thể tự do. Mỗi đường nối thuộc về hai phân tử, và việc phân tử này làm thì ràng buộc phân tử kia.

## Các lỗi {#sec:lef-faults}

Một tinh thể thật thỉnh thoảng phạm quy tắc. Một đường nối có thể có hai nguyên tử hydrogen, hoặc không có nguyên tử nào (@fig:lef-faults). Một nguyên tử oxygen có thể có ba nguyên tử hydrogen ở gần, hoặc chỉ một. Mỗi lỗi như thế tốn năng lượng, nên các lỗi rất hiếm: thừa số ở Chương 2 lo việc ấy. Nhưng chúng quan trọng. Trong một tinh thể không có lỗi nào, không một phân tử riêng lẻ nào quay được, vì lần quay nào cũng phạm quy tắc thứ nhất trên ít nhất hai đường nối. *Các lỗi là những cánh cửa để tinh thể đổi từ cách này sang cách khác.* Ta sẽ trở lại chuyện này ở @sec:lef-help.

::: figure fig:lef-faults {fig=p6-09-faults-in-ice width=1}
Bốn lỗi trong nước đá. Một đường nối có hai nguyên tử hydrogen, một đường nối không có nguyên tử nào, một nguyên tử oxygen có ba nguyên tử ở gần, và một nguyên tử oxygen chỉ có một. Trong chương này, ta chỉ đếm những cách không có lỗi nào.
:::

::: check chk:lef-find-the-fault
@fig:lef-check-fault vẽ một mẩu nước đá phẳng. Trong đó có hai chỗ sai. Hãy tìm chúng. Ở mỗi chỗ, quy tắc nào bị phạm?
:::

::: figure fig:lef-check-fault {fig=p6-09-check-find-the-fault width=0.8}
Cho @chk:lef-find-the-fault. Chín phân tử trên một tấm phẳng. Những đường nối đi ra khỏi tấm còn dẫn đến các láng giềng không vẽ ở đây.
:::
