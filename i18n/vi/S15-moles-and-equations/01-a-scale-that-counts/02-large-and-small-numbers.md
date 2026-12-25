---
title: Số lớn và số nhỏ
source: content/S15-moles-and-equations/01-a-scale-that-counts/02-large-and-small-numbers.md
source_hash: a5cc3980
translator: agent:vi-2026-12
reviewed_by: ""
---

Một túi gạo có 50 000 hạt. Đó là một số năm và bốn số không, và bạn đọc được ngay. Một giọt nước có 1 670 000 000 000 000 000 000 phân tử. Bạn có đọc được số này không? Bạn có bấm nó vào máy tính mà không nhầm không?

Chẳng ai làm được. Đếm số không vừa chán vừa dễ sai. Vì vậy chúng ta để một con số nhỏ đếm các số không thay mình.

## Mỗi số không là một bậc {#sec:gra-zeros}

Hãy bắt đầu từ 1 rồi nhân với mười, nhân mãi: 10; 100; 1000. Mỗi lần bạn được thêm một số không. Trên đường thẳng ở @fig:gra-zeros-as-steps, mỗi số không là một bậc sang phải, và bậc nào cũng rộng như nhau.

::: figure fig:gra-zeros-as-steps {fig=s15-01-zeros-as-steps width=1}
Thêm một số không là thêm một bậc sang phải. Con số nhỏ viết ở trên cao đếm các bậc.
:::

Chúng ta viết 1000 là $10^3$ và đọc là "mười mũ ba". Số 3 ở trên cao nói: ba bậc tính từ 1, hay ba số không. Nó gọi là số mũ. Còn 50 000 là năm lần 10 000, nên đó là $5 \times 10^4$.

Đường thẳng ấy cũng đi về bên trái. Mỗi bậc sang trái là chia cho mười: 0,1; rồi 0,01; rồi 0,001. @fig:gra-small-numbers-too vẽ các số ấy.

::: figure fig:gra-small-numbers-too {fig=s15-01-small-numbers-too width=1}
Bên trái số 1 là các số nhỏ. Ba bậc sang trái là một phần nghìn. Dấu trừ nói "sang trái", chứ không nói "ít hơn cả không có gì".
:::

Vậy 0,001 là $10^{-3}$, và một hạt gạo có $2{,}0 \times 10^{-2}$ g. Một số có dấu trừ ở số mũ là số nhỏ, nhưng nó không phải số âm. Không có hạt gạo nào nặng ít hơn số không.

@fig:gra-slide-the-exponent đặt bảy vật lên đường thẳng này. Nguyên tử ở cách một mét mười bậc về bên trái, và ngọn núi cao nhất ở cách một mét bốn bậc về bên phải.

::: figure fig:gra-slide-the-exponent {fig=s15-01-slide-the-exponent width=1 interactive=slide-the-exponent}
Bảy vật trên một đường thẳng đo chiều dài, mỗi vật ở bậc gần nó nhất: một nguyên tử, một con virus, một sợi tóc, một hạt gạo, một em bé, một sân bóng đá và ngọn núi cao nhất [@wikipediavirus2026; @bionumbershair2026; @nadvornikova2018; @wikipediafootballpitch2026; @wikipediaeverest2026]. Trên web, bạn trượt dọc đường thẳng, và vật có kích thước ấy hiện ra.
:::

Hãy nghĩ xem đường thẳng này che đi điều gì. Từ nguyên tử đến sợi tóc có sáu bậc, và từ sợi tóc đến sân bóng cũng có sáu bậc. Vậy sợi tóc so với nguyên tử thì cũng như sân bóng so với sợi tóc. Trên giấy, hai quãng ấy dài bằng nhau.

## Viết số và đọc số {#sec:gra-write-and-say}

Một số viết theo cách này có hai phần. Phần thứ nhất nằm giữa 1 và 10, và cho biết có bao nhiêu. Phần thứ hai là một luỹ thừa của mười, và cho biết lớn đến cỡ nào. Với 1670, bạn đi ba bậc từ 1,67, nên đó là $1{,}67 \times 10^3$.

::: figure fig:gra-how-to-say-it {fig=s15-01-how-to-say-it width=1}
Năm con số của chương này, viết theo ba cách. Cột cuối là lời bạn đọc lên.
:::

Hãy nhìn số người ở @fig:gra-how-to-say-it. Năm 2024, đó là 8,2 tỉ người [@un2024]. Một tỉ là một nghìn triệu, $10^9$. Tiếng Anh gọi số ấy là *billion*. Trong vài ngôn ngữ khác, một từ đọc nghe giống như thế lại có nghĩa là một triệu triệu. Còn luỹ thừa của mười thì ở đâu cũng có cùng một nghĩa. Đó là thêm một lí do để dùng nó.

Phần lớn máy tính có một phím cho "nhân mười mũ". Trên phím ghi EE, EXP hoặc $\times 10^x$. Với $5 \times 10^4$, bạn bấm 5, rồi phím này, rồi 4. Đừng bấm thêm số 10, nếu không con số của bạn lớn gấp mười. Hãy thử ngay với $5 \times 10^4$, và xem máy có hiện 50 000 không.

## Nhân bằng cách cộng các bậc {#sec:gra-add-steps}

1000 nhân 100 bằng bao nhiêu? Ba số không và hai số không là năm số không. Trên đường thẳng, bạn đi ba bậc rồi đi thêm hai bậc nữa, như trong @fig:gra-add-the-steps:
$$ 10^3 \times 10^2 = 10^5. $$
Muốn nhân các luỹ thừa của mười, hãy cộng các số mũ. Muốn chia, hãy lấy số mũ thứ nhất trừ số mũ thứ hai: $10^5 / 10^2 = 10^3$. Đi sang trái là đi với dấu trừ.

::: figure fig:gra-add-the-steps {fig=s15-01-add-the-steps width=1}
Hai phép tính trên đường thẳng. Ở trên: ba bậc và hai bậc. Ở dưới: khối lượng của tất cả các hạt trong túi, bốn bậc sang phải và hai bậc sang trái.
:::

Hãy thử với gạo. Có $5 \times 10^4$ hạt, và mỗi hạt có $2 \times 10^{-2}$ g. Hai phần đầu cho $5 \times 2 = 10$, và các bậc cho $4 - 2 = 2$. Vậy khối lượng là $10 \times 10^2$ g, tức là 1000 g. Túi gạo đã trở lại.

::: example ex:gra-drop-for-everybody (Một giọt cho tất cả mọi người)
Một phân tử nước có khối lượng $3{,}0 \times 10^{-23}$ g. (Chương 2 kể con số này từ đâu ra.) Hai mươi giọt là 1 mL, nên một giọt có 0,050 g. Tất cả 8,2 tỉ người trên thế giới chia nhau một giọt nước. Mỗi người được bao nhiêu phân tử?

*Đoán.* Trước hết hãy viết ra một con số. Chưa đến một? Một nghìn?

*Giải.* Trước hết, hãy đếm số phân tử trong giọt nước, bằng cách cân:
$$ N = \frac{\qty{0.050}{}\ \text{g}}{\qty{3.0e-23}{}\ \text{g}} = \qty{1.67e21}{}. $$
Rồi chia cho mọi người:
$$ \frac{\qty{1.67e21}{}}{\qty{8.2e9}{}} = \qty{2.0e11}{}. $$

*Nhìn lại.* Hãy kiểm tra các bậc mà không dùng máy tính. $10^{21}$ chia cho $10^{9}$ là $10^{12}$, và $1{,}67 / 8{,}2$ là khoảng 0,2. Vậy $0{,}2 \times 10^{12} = 2 \times 10^{11}$ là đúng. Từ một giọt nước, mỗi người được hai trăm tỉ phân tử. @fig:gra-drop-shared vẽ cuộc chia ấy.
:::

::: figure fig:gra-drop-shared {fig=s15-01-drop-shared width=0.95}
Một giọt nước, chia cho tất cả mọi người. Hai con số trong hai ô là hai bước của ví dụ.
:::

Bước thứ nhất của ví dụ chẳng có gì mới. Bạn đã cân tất cả, rồi chia cho khối lượng của một. Vẫn là túi gạo, chỉ khác là không ai nhìn thấy hạt.

::: check chk:large-and-small-numbers
1. @fig:gra-check-power có hai hàng thẻ. Hãy xếp các số ở mỗi hàng theo thứ tự từ nhỏ đến lớn.
2. Hãy viết 0,0004 và 730 000 bằng luỹ thừa của mười.
3. $2 \times 10^5 \times 3 \times 10^{-2}$ bằng bao nhiêu?
4. Một bạn học sinh nói: "$10^{-23}$ là số âm, nên một phân tử có khối lượng ít hơn cả không có gì." Bạn nói gì với bạn ấy?
:::

::: figure fig:gra-check-power {fig=s15-01-check-power width=0.9}
Dùng cho câu 1. Số đứng đầu trên thẻ có thể đánh lừa bạn. Hãy nhìn các bậc trước.
:::
