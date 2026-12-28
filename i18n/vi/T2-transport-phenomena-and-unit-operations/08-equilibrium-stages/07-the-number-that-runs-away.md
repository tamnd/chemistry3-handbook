---
title: Con số chạy mất
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/07-the-number-that-runs-away.md
source_hash: bc75335d
translator: agent:vi-2026-12
reviewed_by: ""
---

Cả chương này sống nhờ một con số, $\alpha$. Từ một phép đo, bạn tìm được nó tốt đến đâu? Và khi nào thì một con số là không đủ?

**Chưa có người nào làm thử.** Chúng tôi đã tính hết các phép tính, nhưng chưa có người đọc nào làm qua trang này giúp chúng tôi.

::: lab lab:eqs-zawidzki (Ba bảng số của năm 1900) {kind=data data=zawidzki-1900}

Bạn cần máy tính bỏ túi hoặc một chương trình bảng tính, và khoảng 45 phút. Không ai làm lại các phép đo này ở nhà, vì các chất lỏng ấy có hại.

**Các con số.** Tập T1 đã vẽ thấu kính của công trình này (@lab:fls-lens-of-1900). Ở đây bạn hỏi nó về $\alpha$. Jan von Zawidzki đã đo chất lỏng và hơi cân bằng với nhau ở một nhiệt độ [@zawidzki1900]. A là chất mà ông viết trước. Các bảng đầy đủ nằm trong dữ liệu của bộ sách này với tên `table-30` và `table-28`.

*Dibromopropane (A) và dibromoethane (B) ở 85,05 °C. A tinh khiết có 127,2 mmHg, B tinh khiết có 172,6 mmHg.*

| $x_\mathrm{A}$, phần trăm | $y_\mathrm{A}$, phần trăm |
| ---: | ---: |
| 2,02 | 1,85 |
| 14,75 | 12,09 |
| 29,16 | 23,50 |
| 41,80 | 34,51 |
| 52,63 | 45,28 |
| 62,03 | 55,35 |
| 80,05 | 74,94 |
| 91,48 | 89,50 |
| 96,41 | 96,41 |
| 98,24 | 99,39 |

*Carbon disulfide (A) và acetone (B) ở 35,17 °C.*

| $x_\mathrm{A}$, phần trăm | $y_\mathrm{A}$, phần trăm |
| ---: | ---: |
| 6,24 | 25,06 |
| 20,85 | 50,05 |
| 35,02 | 57,59 |
| 49,33 | 62,42 |
| 61,24 | 65,29 |
| 72,20 | 68,27 |
| 82,80 | 72,07 |
| 96,92 | 89,02 |

**Phần 1. Hai chất sinh đôi.**

1. Trong bảng thứ nhất, A là chất *khó* bay hơi hơn. Vậy hãy tính $\alpha$ của B so với A cho từng hàng: tỉ số giữa B và A trong hơi, chia cho chính tỉ số ấy trong chất lỏng.
2. Nếu định luật Raoult đúng thì phải ra bao nhiêu? Hãy dùng hai áp suất của chất tinh khiết.
3. Bây giờ cho $y_\mathrm{A}$ sai 0,2 phần trăm, lên và xuống. Tính lại các hàng có 2,02; 52,63 và 98,24 phần trăm. Trong mỗi hàng, $\alpha$ đã thành ra thế nào?
4. Bạn sẽ dùng những hàng nào để lấy trung bình, và không dùng những hàng nào? Hãy nói vì sao trước khi tính.

**Phần 2. Hai người lạ.**

5. Tính $\alpha$ của A so với B cho bảng thứ hai. Nó đi qua 1 ở giữa hai hàng nào?
6. Bạn bắt đầu với chất lỏng có 35 phần trăm A và đun sôi lại nhiều lần, lần nào cũng từ chút hơi đầu tiên. Cầu thang kết thúc ở đâu?
7. Bạn bắt đầu với 97 phần trăm A. Bây giờ chất nào trong hai chất dễ bay hơi hơn?

:::

## Chúng tôi đã tìm thấy gì {#sec:eqs-zaw-answers}

Hãy che phần này lại cho đến khi bạn có các con số của riêng mình.

*Phần 1.* Các hàng cho 1,09; 1,26; 1,34; 1,36; 1,34; 1,32; 1,34; 1,26; 1,00 và 0,34. Áp suất của chất tinh khiết nói $172{,}6/127{,}2 = 1{,}36$. Vậy phần giữa của bảng hợp với định luật Raoult, còn hai đầu thì chạy mất.

Sai số 0,2 phần trăm ở $y$ dời hàng ở giữa từ 1,34 đến 1,33 hoặc 1,35. Nó dời hàng đầu từ 1,09 đến 0,99 hoặc 1,23. Nó dời hàng cuối từ 0,34 đến 0,23 hoặc 0,46. Lí do nằm ở phép chia: gần cuối bảng, bạn chia cho $1 - y$, mà ở đó số này chỉ là 0,006.

*Nhưng hãy nhìn lại hàng cuối.* Dù có tính cả sai số này, nó cũng không đến gần 1,36. Muốn thế thì $y$ phải là 97,6 chứ không phải 99,4 phần trăm. Vậy có một điều khác không ổn trong hàng này, hoặc trong cách người ta tìm ra những phần nhỏ nhất. Chúng tôi không biết đó là gì. Một bảng số trung thực giữ lại hàng như thế, còn một người đọc trung thực thì bỏ nó ra khỏi trung bình và nói rõ là đã bỏ.

*Phần 2.* Các hàng cho 5,03; 3,80; 2,52; 1,71; 1,19; 0,83; 0,54 và 0,26. Giữa 61 và 72 phần trăm, con số đi qua 1. Bảng đầy đủ đặt chỗ ấy ở gần 66 phần trăm. Ở đó hơi và chất lỏng giống nhau (@sec:mix-azeotrope). Cầu thang đi từ 35 phần trăm leo lên chỗ này rồi dừng. Phía trên chỗ ấy, acetone là chất dễ bay hơi hơn. Vậy một chuỗi bắt đầu ở 97 phần trăm carbon disulfide cho thứ hơi có *ít* chất ấy hơn, và nó đi đến cùng một chỗ từ phía bên kia.

Một câu để giữ lại: **hãy hỏi $\alpha$ ở giữa bảng, và hãy hỏi xem nó có thật chỉ là một con số hay không.**

::: check chk:the-number-that-runs-away
1. Vì sao cùng một sai số ở $y$ làm được rất ít ở giữa bảng mà lại nhiều đến thế ở hai đầu bảng?
2. Một danh sách chỉ cho một số $\alpha$ duy nhất cho carbon disulfide và acetone. Bạn có dùng nó để tính một cái tháp không?
:::
