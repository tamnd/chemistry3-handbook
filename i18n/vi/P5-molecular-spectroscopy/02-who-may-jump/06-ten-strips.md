---
title: Mười dải
source: content/P5-molecular-spectroscopy/02-who-may-jump/06-ten-strips.md
source_hash: 571fe0f1
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài này trên giấy. Một chương trình đã làm các phép tính, và chưa có bạn đọc nào làm chúng thay chúng tôi.

## Câu hỏi

Tích phân nghe như chuyện của người chuyên môn. Thật ra nó là một tổng có nhiều phần nhỏ, và mười phần là đủ để thấy nó có bằng 0 hay không. Vậy hãy cộng một moment lưỡng cực chuyển mức bằng tay, và tự tay kiểm tra bằng bút chì rằng một cánh cửa đang đóng.

Trước khi bắt đầu, hãy viết hai dự đoán cho một cái hộp dài 1. Tổng cho bước 1 lên 2 sẽ là ______. Tổng cho bước 1 lên 3 sẽ là ______.

::: lab lab:jmp-ten-squares (Mười dải và hai cánh cửa) {kind=activity materials=none}

Bạn cần một cây bút chì, giấy kẻ ô và một máy tính đơn giản. Bài này mất khoảng 40 phút. @fig:jmp-lab-table là tờ làm bài. Cái hộp được cắt thành mười dải, mỗi dải rộng 0,1. Cho điểm giữa của mỗi dải, tờ này ghi vị trí $x$ và độ cao của ba trạng thái thấp nhất.

::: figure fig:jmp-lab-table {fig=p5-02-lab-tables-of-steps width=1}
Tờ làm bài. Hai hàng đầu của các tích đã điền sẵn, còn tám hàng chờ bạn.
:::

1. **Dấu trước.** Vẽ một hàng mười dải cho bước nhảy từ 1 lên 2, và đánh dấu điểm giữa. Lần này hãy tính vị trí từ điểm giữa, nên bên trái mang dấu trừ và bên phải mang dấu cộng. Với mỗi dải, chỉ viết dấu của tích ba thừa số: trạng thái 1, vị trí, trạng thái 2. @fig:jmp-lab-signs cho thấy những dải đầu tiên.
2. **Làm như thế cho bước 1 lên 3.** Bây giờ bạn nói được tổng nào sẽ bằng 0 chưa?

::: figure fig:jmp-lab-signs {fig=p5-02-lab-plus-minus width=0.9}
Bước 1 cho ba dải đầu của mỗi bước nhảy. Dấu của ba thừa số, và dấu của tích.
:::

3. **Bây giờ đến độ lớn.** Chép lại tờ làm bài. Ở đây, vị trí tính từ tường trái, từ 0,05 đến 0,95. Với mỗi dải, nhân độ cao của trạng thái 1, vị trí và độ cao của trạng thái 2. Giữ ba chữ số.
4. **Tổng.** Cộng mười tích, kể cả dấu, rồi nhân tổng với 0,1, tức là bề rộng của một dải.
5. **Làm bước 3 và 4 cho bước nhảy 1 lên 3.**
6. **Dời mốc 0.** Tính vị trí từ điểm giữa, từ −0,45 đến 0,45, rồi làm lại tổng cho bước 1 lên 2. Hãy dự đoán trước: kết quả có thay đổi không?

:::

## So sánh

Hãy làm phần của mình trước. Đây là các tích của chúng tôi, với vị trí tính từ tường trái.

| $x$ | 1 lên 2 | 1 lên 3 | $x$ | 1 lên 2 | 1 lên 3 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0,05 | 0,005 | 0,007 | 0,55 | −0,339 | −0,970 |
| 0,15 | 0,109 | 0,134 | 0,65 | −0,934 | −0,180 |
| 0,25 | 0,353 | 0,250 | 0,75 | −1,058 | 0,750 |
| 0,35 | 0,503 | −0,097 | 0,85 | −0,620 | 0,762 |
| 0,45 | 0,277 | −0,794 | 0,95 | −0,092 | 0,134 |

*Từ 1 lên 2*, tổng là −1,796, và kết quả là −0,180. Tích phân chính xác là $-16/(9\pi^2) = -0{,}1801$. Mười dải là đủ cho ba chữ số.

*Từ 1 lên 3*, tổng là −0,004, và kết quả là −0,0004. Nếu không làm tròn các độ cao đến hai chữ số, nó sẽ bằng đúng 0.

*Với mốc 0 ở giữa*, các tích cho bước 1 lên 2 là −0,044; −0,255; −0,352; −0,215 và −0,031 ở bên trái, và đúng năm con số ấy ở bên phải, theo thứ tự ngược lại. Cả mười đều âm. Tổng lại là −1,79, và kết quả là −0,180.

**Các con số nói gì.** Với mốc 0 ở giữa, bạn thấy lí do của mỗi kết quả. Với bước 1 lên 2, hai bên đẩy về cùng một hướng. Với bước 1 lên 3, mỗi dải ở bên trái có một dải tương ứng ở bên phải, trái dấu với nó. Không dải nào bằng 0, mà tổng thì bằng 0. Cửa đóng vì hai nửa triệt tiêu nhau, không phải vì ở đó không có gì.

**Nếu số của bạn khác.** Nếu tổng cho bước 1 lên 2 ra gần +4,29, bạn đã đánh rơi các dấu trừ ở nửa bên phải. Nếu nó gần +1,25, bạn mới chỉ cộng nửa bên trái. Nếu tổng cho bước 1 lên 3 không gần 0, hãy xem lại dấu của trạng thái 3 trong khoảng từ 0,35 đến 0,65.

**Thay đổi một điều.** Làm tổng cho bước 2 lên 3 với mốc 0 ở giữa. Chỉ cần một nửa số dải là đủ, nếu bạn biết nửa kia làm gì. So sánh với @exr:jmp-two-to-three.
