---
title: Ai với ai?
source: content/O2-organic-chemistry-ii/07-aldol-and-claisen/03-who-with-whom.md
source_hash: b5e41e15
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, mỗi phân tử gặp một phân tử cùng loại với mình. Bây giờ hãy cho hai loại khác nhau vào chung. Câu hỏi thứ nhất là bạn được bao nhiêu sản phẩm, và câu thứ hai là làm sao để chỉ được một.

## Một cái bảng có bốn ô {#sec:ald-count}

Lấy ethanal và propanal. Chất nào cũng có hydrogen alpha, nên chất nào cũng cho được. Chất nào cũng có một C=O mang một H, nên chất nào cũng nhận được. Hãy viết các bên cho ở cạnh và các bên nhận ở trên, và bạn có một cái bảng hai hàng hai cột.

::: derivation der:ald-count (Đếm các sản phẩm) {lean="none: một phép đếm các cặp"}
1. *Đánh dấu các bên cho.* Một phân tử cho được khi nó có ít nhất một H ở một carbon alpha. Gọi số phân tử loại này là $g$.
2. *Đánh dấu các bên nhận.* Aldehyde nào và ketone nào cũng nhận được. Gọi số ấy là $t$.
3. *Ghép cặp.* Bên cho nào cũng có thể gặp bất kì bên nhận nào, vậy có
$$N = g \times t$$
aldol. Hai bạn phản ứng đều làm được cả hai vai thì cho $2 \times 2 = 4$. Khi một trong hai không có hydrogen alpha, $g$ giảm còn 1 và $N$ còn 2. Một hỗn hợp ba chất đều làm được cả hai vai cho $3 \times 3 = 9$.

Ở đây không đếm các dạng trong không gian, và việc mất nước làm thay đổi các sản phẩm chứ không làm thay đổi số của chúng.
:::

::: figure fig:ald-four {fig=o2-07-table-of-four width=1 interactive=partner-picker}
Ethanal và propanal với một ít base. Hàng cho biết ai cho, cột cho biết ai nhận, và mỗi ô có một sản phẩm. Hãy chọn các bạn phản ứng khác và xem còn lại bao nhiêu ô.
:::

::: example ex:ald-four-products
**Bốn từ hai.** *Hãy gọi tên bốn aldol của ethanal và propanal. Những aldol nào có cùng công thức?*

*Lời giải.* Đi qua từng ô của @fig:ald-four.

| Bên cho | Bên nhận | Aldol | Số nguyên tử carbon |
| -------- | -------- | ------------------------------ | --- |
| ethanal | ethanal | 3-hydroxybutanal | 4 |
| ethanal | propanal | 3-hydroxypentanal | 5 |
| propanal | ethanal | 3-hydroxy-2-methylbutanal | 5 |
| propanal | propanal | 3-hydroxy-2-methylpentanal | 6 |

Aldol thứ hai và thứ ba đều có công thức $\ce{C5H10O2}$. Chúng là đồng phân.

*Kiểm tra.* Bên cho có ba nguyên tử carbon luôn để lại một nhánh $\ce{CH3}$ ở C2, còn bên cho có hai thì không để lại nhánh nào. Trong bảng, nhánh có ở hàng thứ ba và hàng thứ tư, và ở đó propanal cho. Tốt.
:::

Đó là câu hỏi ở đầu chương. Bạn có viết bốn không? Hai sản phẩm hay bị bỏ sót thường là hai chỗ mà một phân tử gặp loại của chính mình.

Một bình có bốn sản phẩm, tất cả sôi ở những nhiệt độ gần nhau, thì chẳng ai dùng được. Vì thế các nhà hoá học tìm những cặp có ít ô hơn. Có ba cách tốt.

## Một chất chỉ nhận {#sec:ald-only-takes}

Cách thứ nhất là một bạn phản ứng không cho được. Nó có một C=O nhưng không có H nào ở một carbon alpha (@fig:ald-only-takes).

::: figure fig:ald-only-takes {fig=o2-07-one-that-only-takes width=1}
Những bạn phản ứng không có hydrogen alpha. Methanal không hề có carbon alpha, chất thứ hai có một carbon alpha mang ba nhóm $\ce{CH3}$, còn ở benzaldehyde thì carbon alpha thuộc về một vòng và không có H.
:::

Methanal là chất nhỏ nhất trong số đó. Đó là một chất khí độc có thể gây ung thư, và ở đây nó chỉ ở trên giấy. Nó cũng là bên nhận nhanh nhất, vì không gì đẩy C=O của nó và không gì cản đường.

Với một bạn phản ứng loại này, cái bảng chỉ có một hàng. Còn lại hai ô, và ô thứ hai, bên cho với chính nó, có thể giữ cho nhỏ. Bằng cách nào? Hãy để bên cho luôn khan hiếm. Nếu bên nhận có rất nhiều còn bên cho vào từ từ, mỗi enolate tìm thấy một bên nhận trước khi tìm thấy một bên cho thứ hai. Đây là chuyện tốc độ, và bạn đã biết nó từ O1: số lần gặp tuỳ vào có bao nhiêu phân tử để gặp.

## Làm ra enolate trước {#sec:ald-enolate-first}

Cách thứ hai dùng cái bảng của Chương 6. Base amide biến một ketone thành enolate cho đến phân tử cuối cùng (@sec:alp-little-or-all). Bây giờ không còn bên cho nào nhận được nữa, vì một enolate thì chỗ nào cũng giàu, và không enolate nào khác tấn công nó. Rồi bạn phản ứng thứ hai mới vào. Nó chỉ gặp toàn enolate (@fig:ald-enolate-first). Một lời về mối nguy: các base loại này bốc cháy khi gặp nước và không khí ẩm, và chỉ người đã qua đào tạo mới làm việc với chúng.

::: figure fig:ald-enolate-first {fig=o2-07-make-the-enolate-first width=1}
Hai thời điểm trên một trục. Trước hết, toàn bộ bên cho thành enolate, và không có gì ở đó để nhận. Rồi bên nhận vào, và một sản phẩm tạo thành.
:::

Cách thứ ba không cần mẹo gì cả. Bên cho và bên nhận nằm trong cùng một phân tử, và chúng ta sẽ gặp nó ở bên dưới.

## Tách nó ra trên giấy {#sec:ald-cut}

Bây giờ hãy quay ngược công việc. Có người cho bạn xem một phân tử và hỏi nó được làm từ hai bạn phản ứng nào. Cho đến giờ, bạn đi xuôi từ các bạn phản ứng đến sản phẩm. Đi ngược cũng không khó hơn, vì bạn biết liên kết cuối cùng nằm ở đâu (@fig:ald-cut-aldol).

::: figure fig:ald-cut-aldol {fig=o2-07-cut-the-aldol width=1}
Một aldol được tách ra. Tìm C=O, đếm alpha và beta, rồi cắt giữa hai chỗ ấy. Carbon beta mang OH trở thành một C=O, còn carbon alpha nhận một H.
:::

1. Tìm C=O.
2. Đếm từ đó: alpha, beta. Một aldol có OH ở beta.
3. Cắt liên kết giữa alpha và beta.
4. Phía beta đã là bên nhận: đổi C−OH của nó thành C=O. Phía alpha đã là bên cho: viết một H vào chỗ cắt.

Với một enal hay một enone thì có thêm một bước ở trước. Hãy đặt nước trở lại trong ý nghĩ: H vào alpha và OH vào beta. Rồi cắt (@fig:ald-cut-enone). Khi làm quen rồi, bạn có thể cắt thẳng qua C=C. Phía alpha nhận hai nguyên tử H, và phía beta nhận một O.

::: figure fig:ald-cut-enone {fig=o2-07-cut-the-enone width=1}
Một enone được tách ra. Nhát cắt đi qua liên kết đôi, và carbon beta trở thành C=O của bên nhận.
:::

::: example ex:ald-carbons
**Từ enone đến các bạn phản ứng.** *Hai bạn phản ứng nào cho pent-3-en-2-one, $\ce{CH3-CO-CH=CH-CH3}$?*

*Lời giải.* C=O là C2. Carbon alpha là C3 và carbon beta là C4, và liên kết đôi nằm giữa chúng. Hãy cắt ở đó. Phía alpha là $\ce{CH3-CO-CH3}$, acetone. Phía beta là $\ce{O=CH-CH3}$, ethanal.

*Kiểm tra.* $3 + 2 = 5$ nguyên tử carbon. Bây giờ đi xuôi: acetone cho, và ethanal nhận, việc mà nó làm giỏi hơn một ketone. Khi đã mất nước, liên kết đôi nằm ở C3. Tốt.
:::

Cách đọc ngược một phân tử như thế có tên là *tổng hợp ngược*, và Chương 15 sống nhờ nó. Aldol là người bạn tốt nhất của cách đọc này: hễ thấy một OH ở beta, hay một C=C cạnh một C=O, là bạn đã tìm được một chỗ để cắt.

## Vòng năm và vòng sáu {#sec:ald-ring}

Một phân tử có hai nhóm C=O có thể cho bằng đầu này và nhận bằng đầu kia. Khi ấy nó tự cắn đuôi mình, và một vòng khép lại. Vòng nào? Hãy đếm các nguyên tử từ carbon alpha tấn công đến carbon C=O bị tấn công, tính cả hai.

::: figure fig:ald-ring {fig=o2-07-ring-of-five-or-six width=1}
Hexane-2,5-dione. Enolate ở C1 với tới C5 và cho một vòng năm nguyên tử. Enolate ở C3 cũng có thể với tới C5, nhưng khi ấy vòng chỉ có ba nguyên tử.
:::

Hexane-2,5-dione có hai loại carbon alpha (@fig:ald-ring). Từ C1 đến C5 có năm nguyên tử, và vòng ấy tốt. Từ C3 đến C5 có ba, và vòng như thế bị căng (@def:trn-ring-strain). Cả hai đều có thể tạo thành, nhưng aldol đi cả hai chiều. Vòng bị căng lại mở ra, và cuối cùng trong bình là vòng năm cạnh. Sau khi mất nước, đó là 3-methylcyclopent-2-en-1-one.

Lí do thứ hai là tốc độ. Trong một dung dịch loãng, hai đầu của cùng một phân tử gặp nhau thường xuyên hơn hẳn hai phân tử. Vậy trong dung dịch loãng, vòng thắng đôi, và đó là cách tốt thứ ba để có một sản phẩm.

::: figure fig:ald-check-cut {fig=o2-07-check-cut-three width=1}
Ba phân tử cho @chk:ald-partners. Mỗi phân tử được làm ra bằng một phản ứng aldol, có hoặc không có mất nước.
:::

::: check chk:ald-partners
1. Cắt ba phân tử trong @fig:ald-check-cut và gọi tên các bạn phản ứng.
2. Từ propanal và 2,2-dimethylpropanal có thể tạo thành bao nhiêu aldol? Hãy nói bạn muốn có aldol nào, và bạn sẽ cho từ từ bạn phản ứng nào vào.
3. Vì sao một enolate không tấn công một enolate thứ hai?
4. Ketone là bên nhận kém. Trong bảng bốn ô của acetone và ethanal, bạn nghĩ những ô nào sẽ gần như trống?
5. Hai người học cắt cùng một enone. Một người được hai bạn phản ứng có tổng cộng năm nguyên tử carbon, người kia được hai bạn có tổng cộng bốn. Enone có năm. Ai đã sai, và làm sao bạn biết mà không cần nhìn hình vẽ?
:::
