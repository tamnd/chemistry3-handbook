---
title: Hai quả cầu trên giấy
source: content/Q2-computational-chemistry/09-balls-and-springs/07-two-balls-on-paper.md
source_hash: "b8c33087"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi tính mọi con số bằng một chương trình. Chưa ai làm bài này bằng bút chì cho cuốn sách.

## Câu hỏi

Hai nguyên tử argon đứng yên cách nhau 0,45 nm. Chúng hút nhau, gặp nhau rồi nảy ra. Bạn là cái máy tính. Chúng làm gì nếu bạn tính bằng những bước ngắn, và nếu mỗi bước dài gấp năm thì sao? Hãy viết ra phỏng đoán cho cả hai.

::: lab lab:spr-two-balls (Hai quả cầu trên giấy kẻ ô) {kind=activity materials=none}

Bạn cần giấy kẻ ô, một cây bút chì và một cái thước 20 cm. Máy tính bỏ túi thì đỡ công, nhưng không có cũng làm được. Các bước ngắn mất khoảng 40 phút, các bước dài mất năm phút.

**Tờ giấy.** Kẻ một vạch dài 20 cm ở phía trên. Đầu trái của nó là 300 pm, đầu phải là 500 pm. Vậy *1 mm trên giấy là 1 pm giữa hai nguyên tử*. Ở dưới nó, làm mười một hàng, mỗi hàng cho một khoảnh khắc từ 0,0 đến 1,0 ps, như trong @fig:spr-lab-sheet. Rồi lập một bảng bốn cột: khoảng cách $r$, tốc độ $v$, cú hích $a$, và $r$ của hàng sau.

**Những đơn vị đỡ tốn công.** Đếm thời gian bằng số bước. Khi đó tốc độ là số milimet mà dấu chấm đi được trong một bước. Cú hích là phần mà cặp cộng thêm vào tốc độ này trong một bước 0,1 ps. Nó đến từ @eq:spr-push, và bạn đọc nó ở đây:

| $r$, pm | cú hích $a$ | năng lượng, kJ/mol | $r$, pm | cú hích $a$ | năng lượng, kJ/mol |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 300 | 380 | 14,12 | 390 | 0,3 | −0,98 |
| 310 | 234 | 8,11 | 400 | −1,6 | −0,97 |
| 320 | 144 | 4,40 | 410 | −2,7 | −0,92 |
| 330 | 88 | 2,12 | 420 | −3,2 | −0,86 |
| 340 | 53 | 0,74 | 430 | −3,4 | −0,80 |
| 350 | 31 | −0,09 | 440 | −3,3 | −0,73 |
| 360 | 17,5 | −0,57 | 450 | −3,2 | −0,66 |
| 370 | 8,9 | −0,82 | 460 | −3,0 | −0,60 |
| 380 | 3,6 | −0,94 | | | |

Lấy dòng gần nhất với khoảng cách của bạn. Nếu hai quả cầu bay ra xa ngoài bảng, lấy số không.

**Các bước ngắn.**

1. Bắt đầu với $r = 450$, $v = 0$ và $a = -3{,}2$. Đặt một dấu chấm vào hàng đầu.
2. Khoảng cách mới là $r + v + \tfrac12a$. Đặt một dấu chấm vào hàng sau.
3. Đọc cú hích mới ở khoảng cách mới.
4. Tốc độ mới là tốc độ cũ cộng trung bình của cú hích cũ và cú hích mới.
5. Trở lại ý 2, cho đến khi cả mười một hàng đều có dấu chấm. Nối các dấu chấm.

**Các bước dài.** Lấy một tờ giấy mới. Một bước 0,5 ps dài gấp năm, nên một cú hích cộng thêm tốc độ gấp năm, và tốc độ ấy tác động lâu gấp năm. Trong đơn vị của ta, mỗi cú hích lớn gấp 25: nhân mọi con số của bảng với 25. Lại bắt đầu ở $r = 450$, $v = 0$ và $a = -80$, rồi làm ba bước.

**Năng lượng.** Với hàng cuối của mỗi tờ, tính năng lượng. Chuyển động có $v^2/1000$ kJ/mol với các bước ngắn, và $v^2/25\,000$ với các bước dài. Cộng thêm năng lượng của cặp lấy từ bảng.

:::

::: figure fig:spr-lab-sheet {fig=q2-09-lab-marbles-on-paper width=1}
Tờ giấy sau hai bước. Ở phần tô màu, hai quả cầu đẩy nhau ra xa.
:::

## Bạn sẽ tìm thấy gì {#sec:spr-lab-found}

Hãy làm các bước của mình trước. Đây là các bước của chúng tôi, với cùng cái bảng:

| thời gian, ps | 0,0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 | 1,0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $r$, pm | 450 | 448 | 444 | 436 | 424 | 410 | 392 | 375 | 362 | 366 | 379 |
| $v$, mm mỗi bước | 0 | −3 | −7 | −10 | −13 | −16 | −17 | −15 | −5 | 9 | 15 |

Table: Các bước ngắn, làm tròn đến số nguyên. Làm tròn cách khác thì bạn có thể lệch 1 hoặc 2 pm.

Lúc đầu các dấu chấm đi chậm, rồi nhanh dần. Từ 0,8 đến 0,9 ps, hai quả cầu quay đầu. Lúc cuối, chuyển động có $15^2/1000 = 0{,}22$ kJ/mol, còn cặp có −0,94. Tổng là −0,72, còn lúc đầu là −0,66. Phần lệch chủ yếu đến từ cái bảng của bạn, vì nó chỉ có một cú hích cho mỗi 10 pm. Với cú hích chính xác, tổng kết thúc ở −0,68.

*Các bước dài.* Bước thứ nhất đi từ 450 đến 410 pm. Trông rất ổn. Bước thứ hai đi đến khoảng 302 pm. Không quả cầu nào với năng lượng này đến được đó: ở 300 pm cặp có +14 kJ/mol, mà ta bắt đầu với −0,66. Bảng cho một cú hích $25\times380 = 9500$. Bước thứ ba kết thúc ở gần 9700 pm. Trên giấy của bạn, dấu chấm này nằm cách đầu trái của vạch 9,4 mét, ở phía bên kia một bức tường. Năng lượng chuyển động khoảng 3500 kJ/mol.

Quy tắc không đổi gì cả, chỉ có bước là đổi. Hai quả cầu đã đi *xuyên qua* phần dốc của bức tường chỉ trong một bước, vì giữa chừng không ai nhìn đến lực đẩy. Đó chính là chuyện đã xảy ra với cái hộp ở Mục 5 (@sec:spr-break).

## Thay đổi một điều

- Đi tiếp các bước ngắn cho đến 1,8 ps. Hai quả cầu phải trở lại 450 pm và nghỉ ở đó một khoảnh khắc. Bạn đến gần được bao nhiêu? Chúng tôi được 440 pm ở 1,6 ps với cái bảng, và gần 450 với cú hích chính xác.
- Lấy một bước 0,2 ps, để mỗi cú hích lớn gấp bốn. Hai quả cầu có nảy ra không? Chúng trở lại xa đến đâu? Chúng tôi được 456 pm.
- Quay ngược thời gian. Ở hàng cuối của các bước ngắn, đổi dấu của $v$, rồi đi tiếp. Sau mười bước nữa bạn phải trở lại chỗ xuất phát. @exr:spr-time-runs-back hỏi vì sao.
