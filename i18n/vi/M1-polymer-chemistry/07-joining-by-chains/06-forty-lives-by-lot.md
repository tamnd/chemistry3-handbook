---
title: Bốn mươi cuộc đời bốc thăm
source: content/M1-polymer-chemistry/07-joining-by-chains/06-forty-lives-by-lot.md
source_hash: 2c4be0b9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số dưới đây đến từ một chương trình và từ một phép tính. Chưa có ai làm bài này cho chúng tôi.

## Câu hỏi {#sec:rdc-lab-question}

Bạn cầm một túi mạch chết và không có gì khác. Nhìn vào túi ấy, bạn có thấy được các mạch đã kết thúc từng mạch một hay từng đôi không?

::: lab lab:rdc-life-by-dice (Một cuộc đời bằng xúc xắc) {kind=activity kit=kitchen materials="paper 2 pieces, dice 1 piece"}

Một con xúc xắc là một mạch đang lớn. Bạn cần một giờ, hoặc nửa giờ nếu làm cùng một bạn. Trong phòng không có trẻ dưới sáu tuổi và không có thú nuôi, không cho xúc xắc vào miệng, và bạn đếm lại xúc xắc trước và sau khi chơi. Nếu không có xúc xắc, hãy dùng các chữ số trong @fig:rdc-lab-digits, từ trái sang phải.

**Luật chơi.**

1. *Khởi đầu.* Mạch chưa có đơn vị nào.
2. *Một lần gieo* là một đơn vị. Nếu ra 1 đến 5 thì mạch đã nhận đơn vị này và sống tiếp. Nếu ra 6 thì nó cũng đã nhận đơn vị ấy, rồi nó chết.
3. *Độ dài* là số lần gieo, tính cả lần ra 6.

**Việc của bạn.**

1. Hãy đoán trước: mạch trung bình sẽ dài bao nhiêu? Độ dài nào sẽ hay gặp nhất?
2. Tạo ra bốn mươi cuộc đời. Viết các độ dài thành một hàng, theo thứ tự chúng xuất hiện.
3. Tính trung bình số. Rồi bình phương từng độ dài, cộng các bình phương, và chia cho số đơn vị. Đó là trung bình khối. Chia hai số cho nhau để được Đ.
4. Bây giờ mọi mạch đều kết thúc bằng cách nối với nhau. Cộng độ dài thứ nhất với thứ hai, thứ ba với thứ tư, và cứ thế. Bạn có hai mươi mạch.
5. Tính lại cả hai trung bình và Đ.
6. Vẽ hai dãy cột, một cho bốn mươi mạch và một cho hai mươi mạch.

:::

::: figure fig:rdc-dice-life {fig=m1-07-dice-life width=1}
Năm cuộc đời đầu tiên của danh sách in sẵn. Mỗi ô vuông là một lần gieo, và số 6 kết thúc hàng.
:::

::: figure fig:rdc-lab-digits {fig=m1-07-lab-digits width=1}
Các lần gieo xúc xắc cho bạn đọc không có xúc xắc: 241 lần, và chúng đủ cho bốn mươi cuộc đời. Do một chương trình bốc ra.
:::

::: figure fig:rdc-lab-sheet {fig=m1-07-lab-sheet-of-lives width=1}
Một tờ giấy để ghi các độ dài. Mỗi hàng ghi hai cuộc đời và tổng của chúng.
:::

## Chúng tôi thấy gì {#sec:rdc-lab-found}

Hãy làm phần của bạn trước. Đây là kết quả của danh sách in sẵn.

| | Bốn mươi cuộc đời | Hai mươi đôi | Định luật, bốn mươi | Định luật, từng đôi |
| --- | --- | --- | --- | --- |
| số đơn vị | 241 | 241 | | |
| $X_\mathrm{n}$ | 6,03 | 12,05 | 6 | 12 |
| $X_\mathrm{w}$ | 11,59 | 18,81 | 11 | 17 |
| Đ | 1,92 | 1,56 | 1,83 | 1,42 |

Trung bình tăng gấp đôi. Phải thế thôi, vì chúng ta chỉ nối những gì đã có. Cái mới là Đ. Nó *giảm*. Nếu bạn nối hai mạch bằng cách bốc thăm thì một mạch ngắn thường gặp một bạn dài hơn. Hai mạch ngắn đi với nhau thì hiếm, và hai mạch dài cũng thế. Các tổng giống nhau hơn các phần.

Các con số của bạn sẽ khác. Trong mười lần làm bài này thì chín lần trung bình nằm giữa 4,7 và 7,5, Đ của bốn mươi mạch nằm giữa 1,5 và 2,2, và Đ của các đôi nằm giữa 1,2 và 1,65. Chúng tôi cho một chương trình chơi 20 000 lần. Vậy hai khoảng ấy chồng lên nhau, và bốn mươi cuộc đời có thể đánh lừa bạn. Nhưng trong cùng một lần chơi thì gần như lúc nào các đôi cũng có Đ nhỏ hơn. Trong một gam chất dẻo có $10^{19}$ mạch, và ở đó không còn gì phân tán.

*Độ dài nào hay gặp nhất?* Một đơn vị. Thật khó tin, và đó chính là đám đông mà bạn đã biết từ Chương 5.

## Lại là đám đông của Flory {#sec:rdc-flory-again}

Hãy nhìn xem con xúc xắc làm gì. Ở mỗi lần gieo, mạch lớn thêm với khả năng 5/6, hoặc nó chết. Trong Chương 5, một người đi dọc theo một mạch đã xong, và ở mỗi đơn vị người ấy hỏi: có liên kết nối sang đơn vị tiếp theo không? Khả năng ấy là $p$. Ở đây, tại mỗi đơn vị mạch tự hỏi: mình lớn thêm, hay mình chết? Khả năng lớn thêm là

$$ q = \frac{k_\mathrm{p}[\mathrm{M}]}{k_\mathrm{p}[\mathrm{M}] + 2k_\mathrm{t}[\mathrm{M}\bullet]} = \frac{\nu}{1 + \nu} . $$ {#eq:rdc-chance}

Câu hỏi thì khác, còn phép tính thì vẫn thế. Vậy đường cong cũng vẫn thế (@fig:rdc-flory-again), với $q$ ở chỗ của $p$. Có một điều khác hẳn. Trong kiểu từng bước, $p$ là phần công việc đã xong, và nó phải bằng 0,99 thì mạch mới dài. Ở đây $q$ đã gần 1 ngay từ giây đầu tiên.

::: figure fig:rdc-flory-again {fig=m1-07-flory-again width=1}
Phần khối lượng nằm trong các mạch của mỗi độ dài, cho các mạch kết thúc từng mạch một với $q = 0{,}98$. Đó là đường cong của Chương 5 với $p = 0{,}98$. Kết quả tính.
:::

Với các mạch kết thúc từng mạch một, Đ đi về 2 khi chúng dài. Với các đôi, nó đi về 1,5. Nếu phần $\lambda$ của những cái chết có trao một nguyên tử hydrogen thì nó ở khoảng giữa:

$$ \text{Đ} = \frac{(3 - \lambda)(1 + \lambda)}{2} . $$ {#eq:rdc-width}

::: figure fig:rdc-pairs-narrower {fig=m1-07-pairs-are-narrower width=1}
Độ đa phân tán của các mạch dài theo phần $\lambda$ của những cái chết có trao một nguyên tử hydrogen. Hai dấu là styrene và methyl methacrylate. Kết quả tính.
:::

Phương trình này cho 1,60 với styrene và 1,93 với methyl methacrylate. Đừng mong tìm thấy đúng các số ấy trong một cái bình thật sau một ngày. Khi monomer ít dần, các mạch được làm ra ngắn dần, và một hỗn hợp mạch dài với mạch ngắn thì rộng hơn. Một mẫu của nhà máy thường có Đ từ 2 đến 5, hoặc hơn nữa. Số 1,5 thuộc về một khoảnh khắc.
