---
title: Tìm dòng lạ
source: content/Q2-computational-chemistry/12-how-wrong-is-it/08-find-the-odd-line.md
source_hash: "594b6257"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Nó mất khoảng 40 phút, cho một người hoặc hai người. Chưa có người nào làm thử cho chúng tôi.

## Câu hỏi

Hai mươi con số nằm trong một bảng, và ba con số trong đó sai. Chính chúng tôi đã đổi chúng. Bạn có tìm ra chúng không, khi không có chương trình và không tra cứu gì?

::: lab lab:err-find-the-odd-line (Hai mươi dòng, ba dòng sai) {kind=activity materials=none}

Bạn cần một cây bút chì và giấy kẻ ô. Đây là một danh sách con số, và bạn chỉ cầm đến nó mà thôi.

Tờ giấy ở @fig:err-lab-sheet có năng lượng Gibbs cho bước đi của hai mươi phân tử từ pha khí vào $\ce{H2O}$, tính bằng kJ/mol ở 298 K. Số nhỏ hơn không nghĩa là phân tử ưa ở trong chất lỏng. Các dòng bị trộn lẫn, như trong một danh sách thật được gộp từ vài bài báo.

**Trước khi bắt đầu.** Hãy viết ra điều bạn đoán. Một dòng sai sẽ tự để lộ mình thế nào?

**Tìm.**

1. *Xếp* các phân tử theo loại. Đuôi của tên giúp bạn: -ane, -ene, -ol, -one.
2. Trong mỗi loại, xếp chúng theo số nguyên tử carbon.
3. *Vẽ* cho mỗi loại một đồ thị: trục ngang là số nguyên tử carbon, trục đứng là năng lượng.
4. Hãy nhìn các bước từ phân tử này sang phân tử kế tiếp. Chúng lớn bao nhiêu?
5. Đánh dấu mọi dòng mà bạn không tin. Viết một lí do bên cạnh mỗi dấu. "Trông lạ" thì chưa đủ.
6. Với mỗi dòng đã đánh dấu, hãy viết ra điều bạn chờ đợi từ các hàng xóm của nó, kèm một khoảng.
7. *Làm thám tử.* Loại sơ suất nào có thể đã làm ra con số sai? Ở đây giấu ba loại khác nhau.

**Dừng ở đây và đếm.** Bạn đã đánh dấu hơn ba dòng chưa? Nếu có, hãy chọn ba dòng mà bạn chắc nhất. Nếu bạn đánh dấu ít hơn thì cứ để như vậy.

**Cùng một người bạn.** Hãy lấy mười bảy dòng tốt từ bảng bạn đã xếp và đổi ba dòng khác theo một cách mới. Đưa danh sách cho bạn của mình.

:::

::: figure fig:err-lab-sheet {fig=q2-12-lab-find-the-odd-line width=1}
Tờ giấy. Mười bảy trong hai mươi dòng là giá trị đo được từ bảng của chương này, còn ba dòng đã bị chúng tôi đổi.
:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi.

Ba dòng sai là heptane, butan-1-ol và oct-1-ene.

| Dòng | Trên tờ giấy | Chờ đợi từ các hàng xóm | Trong tệp | Sơ suất |
| --- | ---: | ---: | ---: | --- |
| heptane | −11,2 | khoảng +11,1 | +11,2 | thừa một dấu trừ |
| butan-1-ol | −17,9 | −19,7 | −19,7 | hai chữ số đổi chỗ |
| oct-1-ene | 1,9 | khoảng 7,6 | 8,0 | con số vẫn còn tính bằng kcal/mol |

*Heptane* là dòng dễ. Mọi alkane đều đứng trên số không, và một alkane nằm sâu bên dưới thì không thể thuộc về chúng.

*Oct-1-ene* thì khó hơn. Tự nó, giá trị 1,9 không phải là không thể. Nhưng các hàng xóm của nó leo lên chậm, 5,5; 5,8; 6,6, và cái kế tiếp không nên tụt xuống. Nếu bạn chia 8,0 cho 4,184, bạn tìm ra chỗ sơ suất.

*Butan-1-ol* là dòng khó. Nó chỉ lệch 1,8 kJ/mol. Bạn tìm ra nó vì các alcohol khác đi lên theo những bước rất đều, khoảng 0,6 cho mỗi nguyên tử carbon. Trong một đồ thị của cả hai mươi dòng thì không ai thấy được.

*Bạn có đánh dấu acetone không?* Nhiều alcohol và ketone ở gần nhau, và tờ giấy không có ketone nào với bốn nguyên tử carbon, nên dãy của acetone có một chỗ trống ngay sau dòng đầu tiên. Acetone là đúng. Một dòng có thể hơi lạ mà vẫn thật.

*Điều mà thám tử không làm được.* Bạn đã tìm ra những sơ suất phá vỡ một quy luật. Một dòng có sai số đi theo quy luật thì vẫn giấu mình. Với một dòng như thế, chỉ bài báo cũ mới giúp được (@sec:err-one-line).
