---
title: Thấu kính của năm 1900
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/07-the-lens-of-1900.md
source_hash: 8c1437fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, thấu kính là do tính ra. Ở đây bạn vẽ một thấu kính từ số đo, và bạn thấy một sai số nhỏ của áp suất có thể gây ra chuyện gì.

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào đi hết trang này giúp chúng tôi.

## Hai chất lỏng gần như sinh đôi {#sec:fls-data-lens}

**Câu hỏi.** Đường thẳng có cho đúng cả *hơi* không? Và nếu các áp suất khớp đến một phần trăm, bạn có biết phần hơi cũng đến một phần trăm không? Bạn đoán: ______

::: lab lab:fls-lens-of-1900 (Vẽ một thấu kính từ một bảng số) {kind=data data=zawidzki-1900}

Bạn đọc, vẽ và tính. Bài này mất chừng 60 phút. Không ai làm lại các phép đo này ở nhà, vì cả hai cặp chất lỏng đều có hại.

Năm 1900, Jan von Zawidzki giữ một hỗn hợp lỏng ở nhiệt độ cố định và đo áp suất mà ở đó nó sôi. Ông cho một ít hơi ngưng thành chất lỏng, rồi tìm thành phần của nó qua cách nó bẻ cong ánh sáng [@zawidzki1900]. Đây là mười một trong mười chín hàng cho dibromopropane (A) và dibromoethane (B) ở 85,05 °C. Cả bảng nằm trong phần dữ liệu của cuốn sách này, dưới tên `zawidzki-1900`, mục `table-30`.

| $x_\mathrm{A}$, phần trăm | $y_\mathrm{A}$, phần trăm | $p$, mmHg |
| ---: | ---: | ---: |
| 0 | | 172,6 |
| 14,75 | 12,09 | 165,0 |
| 22,21 | 18,22 | 161,6 |
| 29,16 | 23,50 | 158,7 |
| 41,80 | 34,51 | 153,4 |
| 52,63 | 45,28 | 149,6 |
| 62,03 | 55,35 | 143,3 |
| 72,03 | 65,86 | 140,5 |
| 80,05 | 74,94 | 136,8 |
| 91,48 | 89,50 | 130,9 |
| 100 | | 127,2 |

**Phần 1. Vẽ nó.**

1. Đặt áp suất theo chiều đứng, từ 125 đến 175 mmHg, và phần của A theo chiều ngang. Với mỗi hàng, vẽ một điểm cho chất lỏng và một điểm cho hơi.
2. Chất lỏng nào dễ rời đi hơn, A hay B? Các điểm của hơi nằm về phía nào so với các điểm của chất lỏng?

**Phần 2. Thử đường thẳng.**

3. Với hàng có 52,63 phần trăm, tính áp suất mà đường thẳng cho. Áp suất đo được cách nó bao xa?
4. Cũng với hàng ấy, tính $y_\mathrm{A}$ từ @eq:fls-k-line rồi so với phần đo được.

**Phần 3. Tách một nguyên liệu.**

5. Một nguyên liệu có 50 phần trăm A đi vào một cái bồn có 85,05 °C và 149,6 mmHg. Hãy lấy hàng tương ứng trong *bảng* làm hai lớp. Bao nhiêu phần nguyên liệu là hơi?
6. Làm lại với hai lớp mà *đường thẳng* cho ở 149,6 mmHg.
7. Tác giả ghi sai số của một áp suất là 0,2 mmHg. Làm lại câu 6 lần nữa cho 149,2 và cho 150,0 mmHg. Bạn nhận ra điều gì?

:::

::: figure fig:fls-data-lens-of-1900 {fig=t1-07-data-lens-of-1900 width=1}
Hình vẽ của Phần 1. Vòng đặc là chất lỏng, vòng rỗng là hơi. Hai đường là đường thẳng và đường cong suy ra từ nó. Hãy che hình này cho đến khi bạn vẽ xong hình của mình.
:::

## Kết quả của chúng tôi {#sec:fls-data-answers}

*Phần 1.* B dễ rời đi hơn, vì áp suất hơi của B tinh khiết cao hơn. Hơi có ít A hơn chất lỏng, nên các điểm của hơi nằm về bên trái. Đó là thấu kính ở mục thứ ba, lật ngược lại và mỏng.

*Phần 2.* Đường thẳng cho $0{,}5263 \times 127{,}2 + 0{,}4737 \times 172{,}6 = 148{,}7$ mmHg, còn số đo là 149,6: chênh 0,9 mmHg, tức 0,6 phần trăm. Với hơi, chúng tôi tìm được $0{,}5263 \times 127{,}2/148{,}7 = 45{,}0$ phần trăm, còn số đo là 45,3. Vậy đường thẳng cho đúng cả hơi.

*Phần 3.* Từ bảng: $(0{,}500 - 0{,}526)/(0{,}453 - 0{,}526) = 0{,}36$. Từ đường thẳng: chất lỏng có 50,7 phần trăm và hơi có 43,1, vậy phần hơi là 0,09. Bên này nói một phần ba là hơi, bên kia nói hầu như không có hơi.

*Câu 7.* Ở 149,2 mmHg, đường thẳng cho 0,20. Ở 150,0 mmHg nó cho một số nhỏ hơn 0, nghĩa là bọt đầu tiên còn chưa xuất hiện. Chưa đến một mmHg mà quyết định giữa "không có hơi" và "một phần năm".

Vì sao phần hơi lại chao đảo đến thế, trong khi các thành phần thì yên như vậy? Vì thấu kính mỏng. Với nguyên liệu này, từ bọt đầu tiên đến giọt cuối cùng chỉ có 3,4 mmHg. Trong quãng ngắn ấy, hơi phải đi từ không có gì đến tất cả. Với propane và butane, quãng ấy gần 2 bar.

> **Phân tử giống nhau thì dễ tính và khó tách.** Đường thẳng đúng với chúng, và cũng chính vì lẽ ấy mà hai lớp gần như giống nhau. Với một bồn thật và nguyên liệu như thế, không ai đặt áp suất rồi trông mong được phần hơi mình muốn. Người ta đặt lượng nhiệt đi vào, và để áp suất tự ổn định.

## Cặp kia {#sec:fls-other-pair}

Còn nếu ai đó dùng đường thẳng cho một cặp *không* giống nhau? Hãy lấy carbon disulfide và acetone, 35 phần trăm và 65 phần trăm, trong một cái bồn ở 35,17 °C và 505 mmHg. Áp suất hơi của hai chất tinh khiết là 512,3 và 343,8 mmHg.

*Đường thẳng nói* rằng bọt đầu tiên xuất hiện ở 403 mmHg. Áp suất 505 mmHg cao hơn thế nhiều, vậy tất cả là chất lỏng.

*Bảng của năm 1900 nói* rằng ở 505,2 mmHg, chất lỏng có 12,1 phần trăm đứng dưới hơi có 37,9. Vậy phần hơi là $(0{,}350 - 0{,}121)/(0{,}379 - 0{,}121) = 0{,}89$. Gần như tất cả là hơi.

Cùng một cái bồn, cùng một nguyên liệu, và một trong hai bên sai từ đầu đến cuối. Không phép tính nào có lỗi. Chính *đường thẳng* là cái lỗi, và chỉ có số đo mới biết điều đó. Vì vậy hai chìa khoá cuối cùng trong @fig:fls-locks-of-the-split phải đến từ thí nghiệm.
