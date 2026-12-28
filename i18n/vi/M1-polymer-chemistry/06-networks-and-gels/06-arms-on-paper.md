---
title: Những cánh tay trên giấy
source: content/M1-polymer-chemistry/06-networks-and-gels/06-arms-on-paper.md
source_hash: fd9f7b13
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần hai tờ giấy, một cây bút chì và bốn mươi lăm phút. Các chữ số được in sẵn trong sách này. Không phải trộn gì cả.

## Câu hỏi {#sec:gel-lab-question}

Với khả năng nào thì một cái cây thôi không dừng nữa? Bạn trồng hai mươi cái cây nhỏ với một khả năng thấp và hai mươi cái với một khả năng cao, rồi bạn đếm.

::: lab lab:gel-arms-on-paper (Những cánh tay trên giấy) {kind=activity kit=kitchen materials="paper 2 pieces"}

Bạn cần các chữ số trong @fig:flr-lab-digits-sheet. Mỗi chữ số trả lời một câu hỏi: cánh tay này có liên kết nối không? Trong Phần A, các chữ số 0, 1 và 2 nghĩa là *có*, vậy $p = 0{,}3$. Trong Phần B, các chữ số từ 0 đến 6 nghĩa là *có*, vậy $p = 0{,}7$.

Chấm đầu tiên là thế hệ 1. Một cái cây *dừng trong ba thế hệ* khi nó không có chấm nào ở thế hệ 4.

1. *Đoán trước.* Trong Phần A, bao nhiêu trong 20 cái cây sẽ dừng trong ba thế hệ? Còn trong Phần B? Viết cả hai con số ra.
2. *Một cái cây.* Vẽ một chấm có ba cánh tay. Đọc ba chữ số, mỗi cánh tay một chữ số. Một chữ số *có* cho một chấm mới ở đầu cánh tay. Một chữ số *không* đóng cánh tay lại bằng một vạch ngắn.
3. Mỗi chấm mới có hai cánh tay. Đọc cho mỗi cánh tay một chữ số, từ trái sang phải. Đó là thế hệ 3.
4. Làm thêm một lần nữa cho các chấm của thế hệ 3, và bạn có thế hệ 4. Dừng ở đó, kể cả khi cái cây vẫn đang lớn.
5. Ghi số chấm trong các thế hệ từ 1 đến 4. Chẳng hạn 1, 1, 2, 2.
6. *Phần A.* Bắt đầu với chữ số đầu tiên của trang. Trồng 20 cái cây, hết cây này đến cây khác, không bỏ sót chữ số nào.
7. *Phần B.* Bắt đầu với chữ số đầu tiên của hàng thứ tư. Lại trồng 20 cái cây. Bạn có thể viết số thay cho chấm khi tờ giấy sắp kín.

:::

::: figure fig:gel-lab-one-tree {fig=m1-06-lab-one-tree width=1}
Cái cây thứ ba của Phần A với các chữ số của nó. Một cánh tay có 0, 1 hoặc 2 thì đi tiếp, còn mọi chữ số khác đóng nó lại. Cái cây có 1, 1, 2 và 2 chấm, và nó chưa dừng.
:::

Một phép thử cho Phần A: cái cây thứ nhất đọc các chữ số 3, 4 và 6, và nó dừng ngay. Cái cây thứ hai đọc 0, 3, 3, 6 và 9.

## Phân tích {#sec:gel-lab-analysis}

8. Trong mỗi phần, bao nhiêu cái cây đã dừng trong ba thế hệ? So với điều bạn đoán.
9. Cộng số chấm của thế hệ 2 trên cả 20 cái cây, và làm như vậy cho thế hệ 3 và 4. Từ thế hệ này sang thế hệ sau, tổng thay đổi theo hệ số nào? Phép đếm nói gì, $2p$?
10. Phần nào ở dưới điểm gel, và phần nào ở trên?
11. Trong Phần B, một vài cái cây vẫn sẽ dừng nếu bạn cho chúng lớn tiếp. Làm sao nhận ra một cái cây đang gặp nguy?
12. Viết ba câu: tờ giấy cho thấy gì, bạn đã giả thiết gì, và tờ giấy không cho thấy được gì.

## Chúng tôi đã thấy gì {#sec:gel-lab-found}

Hãy tự làm trước đã. Đây là kết quả của chúng tôi, do một chương trình đếm. **Chưa có người nào làm thử.**

| | Phần A, $p = 0{,}3$ | Dự đoán | Phần B, $p = 0{,}7$ | Dự đoán |
| ---------------------------- | ------ | ------ | ------ | ------ |
| cây đã dừng | 16 | 15,3 | 1 | 1,2 |
| chấm trong thế hệ 1 | 20 | 20 | 20 | 20 |
| chấm trong thế hệ 2 | 17 | 18 | 42 | 42 |
| chấm trong thế hệ 3 | 10 | 10,8 | 57 | 58,8 |
| chấm trong thế hệ 4 | 7 | 6,5 | 77 | 82,3 |

Table: Hai mươi cái cây với mỗi khả năng, từ các chữ số của @fig:flr-lab-digits-sheet, và trung bình mà phép đếm cho khi thử vô số lần.

::: figure fig:gel-lab-twenty-trees {fig=m1-06-lab-twenty-trees width=1}
Số chấm trong mỗi thế hệ của cả 20 cái cây cộng lại. Các cột: từ các chữ số. Các dấu: theo phép đếm. Bên trái $p = 0{,}3$, bên phải $p = 0{,}7$.
:::

*Phần A.* Tổng giảm xuống. Phép đếm hứa rằng trung bình mỗi bước có hệ số 0,6. Với ít chấm như thế thì các hệ số nhảy lung tung: của chúng tôi là 0,59 và 0,7.

*Phần B.* Tổng tăng lên, theo hệ số 1,36 và 1,35, còn phép đếm hứa 1,4.

*Khả năng dừng.* Một cánh tay phải dừng trong số thế hệ được phép. Với bước cuối cùng, khả năng ấy là $1 - p$. Sớm hơn một bước thì nó là $(1-p) + p(1-p)^2$, và cứ thế. Với một cái cây có ba cánh tay, kết quả là 77 phần trăm trong Phần A và 6 phần trăm trong Phần B.

*Mọi thế hệ.* Hãy cho các cây của Phần B lớn mãi. Theo @eq:gel-loose thì $(0{,}3/0{,}7)^3 = 0{,}079$ số cây dừng lại, tức là một hoặc hai trong 20. Một cái cây đã qua được những bước đầu thì có nhiều cánh tay tự do, và khi ấy nó hầu như không bao giờ dừng.

*Tờ giấy không cho thấy được gì.* Trên giấy, không cánh tay nào gặp một cánh tay khác của chính cây mình. Trong một chiếc cốc thì chuyện ấy xảy ra, và @sec:gel-ring-wastes nói nó gây ra điều gì.
