---
title: Có phải là ngẫu nhiên không?
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/07-is-it-chance.md
source_hash: 3fdc2571
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bạn cần một cây bút chì, giấy kẻ ô và một máy tính bỏ túi. Hãy dành khoảng 40 phút, và rủ thêm một người bạn nếu được.

## Mười khối {#sec:sur-ten-blocks}

::: lab lab:sur-is-it-chance (Có phải là ngẫu nhiên không?) {kind=data data=count-model}

Chương trình của chúng tôi đã đếm 200 phút, trong mười khối, mỗi khối 20 phút. Đây là những con số của một mô hình, không phải một phép đo. Trong chín khối, trung bình đằng sau các con số là như nhau. Trong một khối, chúng tôi đã đổi nó. *Khối nào, và bạn có thể chắc đến đâu?*

| Khối | 20 phút, phút này tiếp phút kia |
| :-- | :-- |
| A | 14, 6, 8, 6, 9, 6, 13, 8, 5, 9, 14, 7, 8, 11, 4, 6, 8, 3, 5, 9 |
| B | 7, 11, 11, 9, 8, 11, 8, 7, 11, 10, 8, 6, 7, 8, 10, 6, 7, 9, 10, 5 |
| C | 10, 10, 10, 5, 8, 8, 5, 7, 7, 12, 7, 9, 7, 9, 10, 8, 11, 5, 4, 11 |
| D | 11, 8, 16, 6, 15, 7, 6, 7, 11, 11, 5, 1, 16, 11, 12, 5, 13, 6, 12, 7 |
| E | 10, 13, 5, 7, 11, 8, 8, 3, 7, 9, 10, 14, 9, 9, 5, 13, 6, 5, 12, 10 |
| F | 5, 13, 8, 4, 16, 12, 12, 7, 10, 4, 7, 6, 15, 9, 9, 8, 5, 8, 9, 13 |
| G | 14, 12, 11, 11, 8, 8, 12, 10, 14, 15, 11, 12, 14, 10, 9, 16, 8, 9, 19, 15 |
| H | 7, 14, 9, 11, 7, 5, 4, 3, 7, 7, 8, 4, 11, 7, 14, 7, 9, 10, 5, 7 |
| I | 10, 9, 7, 11, 6, 12, 6, 8, 6, 17, 8, 11, 8, 3, 7, 5, 11, 19, 13, 9 |
| J | 15, 14, 9, 10, 10, 9, 9, 12, 8, 12, 7, 7, 11, 9, 9, 8, 10, 10, 7, 14 |

1. *Đoán trước.* Hãy nhìn bảng trong một phút, không tính gì cả. Viết ra khối mà bạn nghi, và lí do của bạn.
2. *Vẽ một khối.* Chọn một khối. Vẽ một biểu đồ cột: số 1, số 2, số 3 và cứ thế xuất hiện mỗi số bao nhiêu lần? Chỉ với 20 con số, bạn có thấy một ngọn đồi không?
3. *Vẽ tất cả.* Đưa cả 200 con số vào một biểu đồ cột. Chia việc với bạn của bạn: một người đọc, một người gạch. Đỉnh ở đâu?
4. *Thử căn bậc hai.* Tính trung bình của khối bạn chọn và trung bình của các bình phương khoảng cách đến nó. Hai số ấy có gần bằng nhau không?
5. *Cộng lại.* Tính tổng của từng khối. Một tổng cũng là một số đếm. Độ không chắc của nó là bao nhiêu? Tổng nào nằm quá xa các tổng kia?
6. *Phán đoán.* Nó nằm ngoài bao nhiêu lần độ không chắc? Bạn đã nhìn mười khối chứ không phải một. Điều đó có làm thay đổi mức chắc chắn của bạn không?

:::

Đừng đọc tiếp khi bạn chưa viết ra câu trả lời cho bước 5.

## So sánh {#sec:sur-blocks-compare}

**Lời đoán.** Nhiều người chỉ vào khối D, vì nó có một số 1 và hai số 16, hay vào khối I với số 17 và số 19 của nó. Những con số lẻ loi kì quặc thu hút ánh mắt. Chúng nói lên rất ít.

**Biểu đồ.** Hai mươi con số cho một chiếc lược gãy răng chứ không cho ngọn đồi nào. Hai trăm con số cho một ngọn đồi có đỉnh ở 7 đến 9 và một cái đuôi dài hơn về bên phải. Cả 200 con số có trung bình 9,05.

**Căn bậc hai.** Trong một khối đơn lẻ, hai số ấy có thể khác nhau nhiều. Đây là hai ví dụ. Khối B có trung bình 8,45 và trung bình các bình phương 3,35, còn khối D có 9,30 và 15,9. Cả hai đều là ngẫu nhiên thật sự. Hai mươi con số ấn định một trung bình thì tốt, còn ấn định một độ phân tán thì tồi. Với cả 200 con số, trung bình các bình phương là 10,45, gần với trung bình, nhưng lớn hơn một chút. Một phần của chỗ dư này đến từ khối đã bị đổi.

**Các tổng.**

| Khối | A | B | C | D | E | F | G | H | I | J |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Tổng | 159 | 169 | 163 | 186 | 174 | 180 | 238 | 156 | 186 | 200 |

Một tổng gần 180 có độ không chắc $\sqrt{180} = 13$. Phần lớn các khối nằm trong một hay hai bước như thế. Khối G có 238, cao hơn quá bốn bước. Chính là nó. Chúng tôi đã cho nó trung bình 12 thay vì 9.

**Lời phán đoán.** Một bước hơn bốn lần thì hiếm khi do ngẫu nhiên, ít hơn một trường hợp trong mười nghìn. Có mười khối thì khả năng một khối nào đó làm được điều ấy tăng lên mười lần, vẫn ít hơn một phần nghìn. Vậy G đứng vững. Khối J với 200 nằm cao hơn một bước rưỡi. Nếu bạn đã nghi nó thì bạn sai, và chỉ nhìn chính khối ấy thì bạn không thể biết được điều này.

*Hãy nhìn lại lời đoán của bạn.* Trong khối G không có con số nào kì quặc, trừ số 19. Cái làm nó lộ ra là nó hầu như không có số nhỏ. Một trung bình đã đổi thì không la lớn. Nó chỉ hiện ra khi bạn cộng lại.

## Đổi một thứ {#sec:sur-blocks-change}

Hãy cắt khối G thành hai nửa, mỗi nửa mười phút, và làm như thế với hai khối khác. Một nửa có 90 thì độ không chắc là 9,5. Với mười phút cho mỗi khối, bạn có còn tìm ra sự thay đổi không? Và với 20 phút, bạn tìm được một thay đổi nhỏ đến đâu: một trung bình 11, 10, hay 9,5?
