---
title: Nhiều lò xo
source: content/P4-chemical-kinetics/09-a-molecule-alone/04-many-springs.md
source_hash: c1f0dbce
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử nóng có đủ năng lượng để mở ra, thế mà nó dao động mười nghìn lần rồi mới mở. Nó đợi cái gì?

Hãy nghĩ về một phân tử như những quả cầu có lò xo ở giữa (@fig:alo-springs-in-a-molecule). $\ce{N2O5}$ có 7 nguyên tử. Nó có thể dao động theo $3 \times 7 - 6 = 15$ kiểu, và ở phần lớn các kiểu ấy có nhiều nguyên tử cùng chuyển động. Cú va của hạt kia làm rung cả phân tử. Nhưng chỉ có *một* trong các kiểu dao động mở được phân tử: kiểu kéo cây cầu $\ce{N-O-N}$ rời ra. Năng lượng đã ở trong nhà, nhưng chưa ở đúng phòng.

::: figure fig:alo-springs-in-a-molecule {fig=p4-09-springs-in-a-molecule width=0.97 interactive=springs-in-a-molecule}
$\ce{N2O5}$ với các liên kết là lò xo. Một liên kết của cây cầu được đánh dấu: nó mở ra ở đây. Trên trang web bạn có thể xoay nó.
:::

## Hãy tung các gói {#sec:alo-portions}

Ta hãy biến nó thành một trò chơi. Năng lượng đến thành từng gói bằng nhau, và có $m$ gói. Phân tử có $s$ lò xo. Các gói đi từ lò xo này sang lò xo khác mãi không dừng (@fig:alo-portions-walk). Phân tử mở ra khi có ít nhất $n$ gói ở trong *đúng một* lò xo quan trọng. Chuyện ấy xảy ra thường đến đâu?

::: figure fig:alo-portions-walk {fig=p4-09-portions-walk width=1}
Mười gói trong năm lò xo, ở sáu lúc. Lò xo được đánh dấu mở ra khi nó giữ năm gói. Ở hình cuối cùng thì đúng như thế. Tính bằng một cuộc đi ngẫu nhiên.
:::

Ta cần một ván cược: *mọi cách chia các gói đều có khả năng như nhau.* Khi ấy câu hỏi chỉ còn là một câu hỏi về phép đếm.

::: derivation der:alo-springs (Đếm số cách) {lean="none: một phép đếm các cách sắp xếp"}
*Bước 1. Mọi cách.* Hãy xếp $m$ gói thành một hàng, và đặt $s - 1$ bức vách vào giữa chúng, để có $s$ căn phòng. Mỗi thứ tự của các gói và các vách là một cách. Trong hàng có $m + s - 1$ vật, và $s - 1$ vật trong đó là vách. Vậy số cách là
$$ W(m, s) = \binom{m + s - 1}{s - 1}. $$

*Bước 2. Những cách tốt.* Hãy đặt $n$ gói vào lò xo quan trọng, và để chúng ở đó. $m - n$ gói còn lại muốn đi đâu thì đi, kể cả vào lò xo này. Như thế là $W(m - n, s)$ cách.

*Bước 3. Phần.*
$$ P = \frac{W(m - n, s)}{W(m, s)} = \frac{(m-n+1)(m-n+2)\cdots(m-n+s-1)}{(m+1)(m+2)\cdots(m+s-1)}. $$ {#eq:alo-portions}

*Bước 4. Gói nhỏ.* Giả sử có hàng nghìn gói, và mỗi gói rất nhỏ. Khi ấy các số 1, 2, 3 cộng thêm không đáng kể, và mỗi thừa số trong $s - 1$ thừa số là $(m-n)/m = 1 - n/m$. Phần của các gói là phần của năng lượng, $n/m = E_0/E$.
:::

::: law law:alo-springs (Năng lượng trong một lò xo) {evidence=lab:alo-fall-off lean="none: một phép đếm các cách sắp xếp và giới hạn của nó"}
Một phân tử giữ năng lượng $E$ trong $s$ lò xo bằng nhau, và mọi cách chia năng lượng đều có khả năng như nhau. Khả năng để một lò xo đã chọn giữ ít nhất $E_0$ là
$$ P = \left(1 - \frac{E_0}{E}\right)^{s-1}. $$ {#eq:alo-springs}
Nó giảm nhanh theo số lò xo và tăng nhanh theo năng lượng dư. Các lò xo thật thì không bằng nhau, và các gói của chúng không nhỏ. Vì vậy $s$ là một con số mà bạn tìm bằng cách khớp, và nó nhỏ hơn số kiểu dao động thật.
:::

::: example ex:alo-portions (Cần năm gói)
*Mười gói, năm lò xo.* Có $W(10, 5) = \binom{14}{4} = 1001$ cách. Trong $W(5, 5) = \binom{9}{4} = 126$ cách, lò xo đã chọn có năm gói hoặc nhiều hơn. Phần ấy là 0,126, tức một phần tám.

| số lò xo | có mười gói | chỉ có sáu gói | mười gói, theo công thức cho gói nhỏ |
| --- | --- | --- | --- |
| 2 | 0,545 | 0,286 | 0,500 |
| 3 | 0,318 | 0,107 | 0,250 |
| 5 | 0,126 | 0,024 | 0,063 |
| 10 | 0,022 | 0,002 | 0,002 |

*Hãy đọc một cột từ trên xuống.* Nhiều lò xo hơn, và năng lượng lạc mất trong nhà. *Hãy đọc một hàng từ trái sang.* Với sáu gói thì chỉ còn dư một gói. Phần ấy giảm đi, hai lần với hai lò xo và mười một lần với mười lò xo. Cột cuối cho thấy rằng mười gói là không nhiều nếu có mười lò xo.
:::

::: figure fig:alo-share-in-one-spring {fig=p4-09-share-in-one-spring width=0.97}
Phần của những cách tốt theo số lò xo, khi có mười gói và khi có sáu gói. Lò xo được đánh dấu cần năm gói. Hình tính ra.
:::

::: figure fig:alo-throw-the-portions {fig=p4-09-throw-the-portions width=0.95 interactive=throw-the-portions}
Một trò chơi để thử phép đếm. Trên trang web, bạn tung mười gói vào năm lò xo, hết lần này đến lần khác, và đếm xem lò xo được đánh dấu có năm gói bao nhiêu lần. Trên bản in: kết quả của 200 lần tung đầu tiên.
:::

## Thời gian {#sec:alo-spring-time}

Một phần chưa phải là một thời gian. Để có thời gian, ta nói: cứ mỗi dao động thì các gói lại được trộn lại từ đầu. Một dao động mất khoảng $10^{-13}$ s. Vậy phân tử nóng gieo xúc xắc $10^{13}$ lần trong một giây, và hằng số của nó là
$$ k_2(E) = \nu\left(1 - \frac{E_0}{E}\right)^{s-1}, \qquad \nu \approx 10^{13}\ \text{đến}\ 10^{14}\ \mathrm{s}^{-1}. $$ {#eq:alo-k-of-e}

Đây là chỗ mà định luật đơn giản đã quá đơn giản. Nó có *một* con số $k_2$ cho mọi phân tử nóng. Thật ra $k_2$ phụ thuộc vào năng lượng, và phụ thuộc mạnh.

::: example ex:alo-energy-to-spare (Hơn mức đủ một chút)
*Lấy sáu lò xo. Phần nào của các dao động là tốt, nếu phân tử có 1,15; 1,5; 2 hoặc 3 lần ngưỡng?*

| năng lượng | $1 - E_0/E$ | phần, luỹ thừa 5 | một dao động tốt trong |
| --- | --- | --- | --- |
| $1{,}15\,E_0$ | 0,130 | 0,000038 | 26 000 |
| $1{,}5\,E_0$ | 0,333 | 0,0041 | 240 |
| $2\,E_0$ | 0,500 | 0,031 | 32 |
| $3\,E_0$ | 0,667 | 0,13 | 8 |

*Điều này nói gì?* Phần lớn các phân tử nóng chỉ có hơn ngưỡng một chút, vì năng lượng thì hiếm. Chúng đợi hàng chục nghìn dao động. Đó là điều ta đã gặp ở @ex:alo-gift. Một số ít nhận được món quà lớn thì mở ra gần như ngay lập tức. Đó là hai loại của @sec:alo-lower-and-wider.
:::

::: figure fig:alo-more-energy-more-haste {fig=p4-09-more-energy-more-haste width=0.97}
Phần của các dao động tốt theo năng lượng, với 3, 6 và 12 lò xo. Tính từ @eq:alo-springs.
:::

Bây giờ hãy cho cùng một năng lượng, 1,5 lần ngưỡng, vào các phân tử có cỡ khác nhau. Với 2 lò xo, thời gian đợi trung bình là 0,3 ps. Với 3 lò xo là 0,9 ps, với 6 là 24 ps, và với 12 là 18 *nanô giây* (@fig:alo-large-molecule-waits). Một phân tử lớn có thể mang nhiều năng lượng hơn hẳn mức nó cần để vỡ, và trong một thời gian dài không có gì xảy ra.

::: figure fig:alo-large-molecule-waits {fig=p4-09-large-molecule-waits width=0.97}
Một phân tử nóng tồn tại bao lâu? Trong mọi trường hợp năng lượng là 1,5 lần ngưỡng, và chỉ có số lò xo thay đổi. Tính với $10^{13}$ dao động trong một giây.
:::

## Vì sao điểm giữa dịch đi {#sec:alo-centre-moves}

Hãy trở lại với hai cái đồng hồ. Điểm giữa của vùng suy giảm là áp suất mà ở đó cả hai reo vào khoảng cùng một lúc. Phân tử nhỏ vỡ ra trong một phần nghìn tỉ của giây. Muốn chặn nó lại thì phải va vào nó trong chừng ấy thời gian, và việc này cần một chất khí đặc. Phân tử lớn đợi hàng nanô giây hoặc lâu hơn, nên thỉnh thoảng một cú va là đủ.

::: figure fig:alo-why-the-half-pressure-moves {fig=p4-09-why-the-half-pressure-moves width=1}
Đợi lâu thì cần ít cú va. Bên trái, một phân tử nhỏ trong khí đặc. Bên phải, một phân tử lớn trong khí loãng. Cả hai đều ở điểm giữa của vùng suy giảm của mình.
:::

Vậy *phân tử càng lớn thì điểm giữa càng thấp.* Bạn sẽ thấy điều này bằng những con số thật ở mục sau. Với các phân tử ba nguyên tử, điểm giữa ở trên mười lần áp suất của không khí. Với phân tử năm nguyên tử duy nhất trong bảng, nó bằng một nửa áp suất ấy. Với các phân tử lớn, bạn phải hút thật lâu và thật mạnh, và các giai đoạn của chúng có bậc một trong mọi cái bình thường dùng. Vì thế câu đố của năm 1920 mới là một câu đố: các nhà hoá học làm việc với những phân tử cỡ vừa trong khí đặc.

Còn một hiệu ứng thứ hai, và nó đi cùng chiều. Nhiều lò xo làm cho các phân tử nóng *hay gặp hơn*. Với một lò xo, phần có nhiều hơn $E_0$ là $\mathrm{e}^{-E_0/RT}$. Với $s$ lò xo thì có nhiều cách hơn để giữ năng lượng, và với một ngưỡng cao, phần ấy được nhân thêm với khoảng
$$ \frac{1}{(s-1)!}\left(\frac{E_0}{RT}\right)^{s-1}. $$ {#eq:alo-more-common}

::: example ex:alo-many-carriers (Nhiều phân tử nóng hơn Arrhenius nghĩ)
*Cho $E_0/RT = 40$. Với 3, 5 và 8 lò xo thì được giúp thêm bao nhiêu lần?* Với 3 lò xo là $40^2/2 = 800$. Với 5 lò xo là $40^4/24 = 1{,}1 \times 10^5$, và với 8 lò xo là $40^7/5040 = 3{,}3 \times 10^7$.

*Có thấy điều này không?* Với $\ce{N2O5}$ trong nitơ, cứ $2{,}3 \times 10^9$ cú va thì có một món quà, tức là một phần $4 \times 10^{-10}$. Riêng hàm mũ, với $E_0/RT = 37{,}2$, là $7 \times 10^{-17}$. Vậy quà hay gặp gấp sáu *triệu* lần so với khi có một lò xo. Thừa số của @eq:alo-more-common có độ lớn này với 7 đến 8 lò xo.

*Nhưng* hình dạng của đường cong đòi 5 hoặc 6, còn phân tử thì có 15 kiểu dao động. Một con số $s$ không làm nổi mọi việc. Các gói của những lò xo cứng thì quá lớn nên không chuyền tay nhau được ở nhiệt độ phòng, vì vậy những lò xo này đứng ngoài. Một lí thuyết tốt hơn đếm các gói thật của từng lò xo (P14).
:::

Đó là một sự giúp đỡ lớn trong những năm 1920. Định luật đầu tiên của Lindemann, với một lò xo, cho quá ít phân tử nóng. Năm 1926 Hinshelwood cho thấy rằng năng lượng trong nhiều kiểu dao động chữa được điều này [@hinshelwood1926]. Rồi Rice và Ramsperger năm 1927, và Kassel năm 1928, thêm vào nửa còn lại: năng lượng còn phải đến *một chỗ* [@rice1927; @kassel1928]. Tên của ba người, cùng với tên của Marcus, người về sau đếm cả các trạng thái ở trên đèo, nằm trong tên của lí thuyết dùng ngày nay. Nó được gọi là RRKM.

::: figure fig:alo-two-chemists-1928 {fig=p4-09-two-chemists-1928 width=1}
Ba cái tên của năm 1927 và 1928, và một ý nghĩ: năng lượng phải đến một chỗ. Đây là hình vẽ, không phải chân dung.
:::

## Ván cược {#sec:alo-the-bet}

Ta đã nói rằng mọi cách chia năng lượng đều có khả năng như nhau. Điều này có đúng không? Nó nói rằng năng lượng vào ở một đầu của phân tử thì sau vài dao động đã ở khắp nơi, và rằng phân tử đã *quên* nó bị va vào chỗ nào. Với phần lớn các phân tử thì ván cược này tốt, vì việc mở ra cần hàng nghìn dao động còn việc lan ra chỉ cần vài dao động. Nó trở nên đáng ngờ khi một phân tử mở ra nhanh đến mức năng lượng không kịp lan. Người ta đã tìm những trường hợp như thế, và chúng hiếm. Nếu ván cược đúng, một nhà hoá học không thể chọn một liên kết rồi làm đứt nó bằng cách cho năng lượng vào đó. Năng lượng không ở lại đấy.

::: check chk:many-springs
1. Bốn gói, hai lò xo, lò xo thứ nhất cần ba gói. Hãy viết ra mọi cách. Phần ấy lớn bao nhiêu, và @eq:alo-portions nói gì?
2. Một phân tử nóng có gấp hai lần ngưỡng. Với 8 lò xo, nó tồn tại lâu gấp bao nhiêu lần so với 4 lò xo?
3. Hãy xếp ba phân tử ở @fig:alo-check-springs theo thứ tự, từ áp suất ở điểm giữa cao nhất đến thấp nhất.
4. "Phân tử lớn có nhiều liên kết hơn, nên nó vỡ sớm hơn." Ở đây điều gì đúng, và điều gì sai?
:::

::: figure fig:alo-check-springs {fig=p4-09-check-springs width=0.97}
Dành cho câu hỏi 3 của phần tự kiểm tra. Ba phân tử có ngưỡng gần bằng nhau.
:::

Bạn đã tháo rời một phân tử. Bây giờ hãy cho cuốn phim chạy ngược.
