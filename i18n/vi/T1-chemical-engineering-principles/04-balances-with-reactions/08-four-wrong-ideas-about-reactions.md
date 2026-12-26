---
title: Bốn quan niệm sai về cân bằng khi có phản ứng
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/08-four-wrong-ideas-about-reactions.md
source_hash: 4e78d83f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mỗi khung, hãy dừng lại sau câu hỏi và tự trả lời trước khi đọc tiếp.

::: misconception mis:rxb-moles-stay (Nguyên tử thì còn, số mol thì không)
"Phương trình đã cân bằng, vậy bên phải có bao nhiêu mol thì bên trái có bấy nhiêu mol." Với $\ce{N2 + 3H2 -> 2NH3}$ có đúng thế không?

Không. Bên trái có 4 mol, bên phải có 2 mol (@fig:rxb-error-moles-stay). *Cân bằng* nghĩa là mỗi loại nguyên tử có số lượng như nhau ở hai bên, ở đây là 2 của nitơ và 6 của hydrogen. Chúng làm thành bao nhiêu phân tử lại là chuyện khác. Trong bảng của bạn, các hàng nguyên tử và hàng khối lượng phải khớp. Các hàng phân tử thì không cần (@sec:rxb-rows-that-close).

Người ta đọc một phương trình như thế nào? Ở một trường đại học tại Nam Phi, phần lớn sinh viên chưa hiểu hết cách đếm các lượng [@huddle1996]. Trong một nghiên cứu khác, 156 sinh viên xem hình một cái hộp có phân tử còn thừa, và phải viết phương trình cho nó [@sanger2005]. Chúng tôi mới chỉ đọc phần tóm tắt của hai bài báo. Không bài nào hỏi đúng câu hỏi của chúng tôi.
:::

::: figure fig:rxb-error-moles-stay {fig=t1-04-error-moles-stay width=1}
Bên trái: ý nghĩ sai, đã gạch chéo. Không thể có bốn phân tử đi ra, vì không đủ nguyên tử cho chúng. Bên phải: cách đếm đúng.
:::

::: misconception mis:rxb-conversion-is-yield (Phản ứng nhiều chưa phải là thu được nhiều)
Một nhà máy báo cáo: "90 phần trăm nguyên liệu đã phản ứng." Nhà máy ấy làm ra bao nhiêu sản phẩm?

Bạn không nói được. 90 phần trăm ấy là độ chuyển hoá. Nếu một nửa thành chất thải thì hiệu suất là 45 phần trăm (@fig:rxb-error-conversion-is-yield). Độ chuyển hoá hỏi cái gì đã *mất đi*, hiệu suất hỏi cái gì đã *có được*. Hai con số chỉ bằng nhau khi tất cả phần đã phản ứng đều thành sản phẩm, tức là khi độ chọn lọc bằng 100 phần trăm (@sec:rxb-square). Với các phương trình của Tập P1 thì đúng là thế, và có lẽ quan niệm này từ đó mà ra.
:::

::: figure fig:rxb-error-conversion-is-yield {fig=t1-04-error-conversion-is-yield width=1}
Vẫn hình vuông ấy vẽ hai lần, với cùng bề rộng. Quan niệm sai lấy cả dải làm hiệu suất. Hiệu suất chỉ là phần dưới của dải.
:::

::: misconception mis:rxb-more-air-is-better (Nhiều không khí hơn chưa hẳn tốt hơn)
"Ngọn lửa cần oxygen. Vậy càng nhiều không khí thì nó cháy càng tốt." Bạn có mở cửa lấy không khí của nồi hơi hết cỡ không?

Đến một mức nào đó thì câu này đúng, và dưới mức ấy đó là chuyện sống còn: thiếu không khí, ngọn lửa sinh ra carbon monoxide. Nhưng khi khí đốt đã cháy hết, thêm không khí chẳng đem lại gì. Nó vào thì lạnh, được đun nóng, rồi đi ra qua ống khói. Máy đo cho thấy nó dưới dạng oxygen còn thừa (@sec:rxb-backwards). Chương 9 sẽ đếm xem bao nhiêu nhiệt đi theo nó. Còn việc chỉnh nồi hơi là việc của người được đào tạo, có trong tay máy đo carbon monoxide.
:::

::: misconception mis:rxb-smoke-weighs-nothing (Khói có khối lượng)
Một chiếc xe hơi đốt 40 kg xăng trên một chặng đường dài. Cuối chặng, bình xăng cạn, và chẳng có gì nằm lại trên đường. Chiếc xe đã thải đi 40 kg chăng?

Nó đã thải đi nhiều hơn hẳn, khoảng 125 kg carbon dioxide và khoảng 50 kg hơi nước. Chất khí có khối lượng, và mỗi nguyên tử carbon đã mang theo hai nguyên tử oxygen. Thứ bay lên không phải là thứ không có khối lượng. Nó chỉ nhẹ hơn *cùng một thể tích* không khí lạnh ở xung quanh. Hình mở đầu chương này là câu trả lời cho mắt, và @sec:rxb-heavier-smoke là câu trả lời cho cây bút chì.
:::

Quan niệm thứ nhất gần với điều mà hai nghiên cứu kia tìm hiểu. Với ba quan niệm còn lại, chúng tôi không tìm thấy nghiên cứu nào. Chúng tôi biết chúng từ những chỗ dễ nhầm khi làm các phép tính này.
