---
title: Rời đi muộn
source: content/P8-surface-and-colloid-chemistry/07-holes/04-late-to-leave.md
source_hash: 851824fe
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đổ đầy một cái xô rồi rót ra: ở mỗi độ cao, nó chứa cùng một lượng trên cả hai lượt. Bây giờ hãy cho hơi đi vào một chất rắn có lỗ rồi lấy ra. *Trên lượt về, chất rắn giữ nhiều hơn.* Áp suất vẫn thế, nhiệt độ vẫn thế, vậy mà có hai câu trả lời.

::: figure fig:por-loop {fig=p8-07-loop width=1}
Lên và xuống với nitơ ở 77 K. Trái: một chất rắn tính ra, có các lỗ tròn hở rộng 10 nm, 11 nm và 12 nm. Phải: các điểm đo của MCM-41 [@pygaps2026], có lỗ khoảng 3,3 nm. Cả hai đều có một cái vòng, nhưng vòng bên phải hẹp đến mức bạn phải tìm mới thấy.
:::

::: definition def:por-hysteresis (Trễ hấp phụ) {lean="none: một định nghĩa"}
Nếu ở cùng một áp suất, một chất rắn giữ nhiều khí hơn trên lượt xuống so với lượt lên, và lần nào làm lại cũng ra như vậy, thì ta nói đến **trễ hấp phụ**. Hai lượt tạo thành một cái vòng trên đường cong.
:::

"Lần nào làm lại cũng vậy" là một phần của định nghĩa. Một chất rắn chưa đủ thời gian để đến cân bằng cũng cho hai đường cong. Hãy đợi lâu hơn, và hai đường ấy nhập lại. Cái vòng thật thì còn mãi.

Bạn biết chữ "trễ" từ Chương 3, nơi mép giọt đứng yên được ở hai chỗ (@def:wtn-hysteresis). Ở đó cũng vậy, kết cục tuỳ vào đường đã đi. Chúng tôi đưa ra hai lí do cho cái vòng. Lí do thứ nhất chỉ cần một cái lỗ thẳng.

## Lí do thứ nhất: hai kiểu mặt {#sec:por-two-faces}

Trong định lí của mục trước, có một mặt lõm ở đầu khối chất lỏng. Nhưng trên lượt đi *lên*, cái mặt ấy từ đâu mà có? Lúc đầu cái lỗ trống. Trên thành có một lớp áo lỏng, và mặt của lớp áo này không phải là nửa quả cầu. Nó là mặt trong của một *cái ống*. Nó chỉ cong theo một hướng.

::: figure fig:por-two-faces {fig=p8-07-two-faces-up-and-down width=1}
Cùng một cái lỗ hở trên hai lượt. Trên: lượt đi lên, lớp áo có mặt hình ống, một độ cong. Dưới: lượt đi xuống, cái lỗ đầy có ở mỗi đầu một mặt như phía trong quả cầu, hai độ cong.
:::

Một mặt chỉ có một độ cong thì chỉ có một nửa sức kéo. Đó là @thm:crv-laplace cho một cái ống: $\gamma/r$ thay cho $2\gamma/r$. Vì thế cái lỗ phải đợi đến khi hơi đậm hơn.

::: theorem thm:por-loop (Một cái ống hở đầy muộn) {lean="none: một dòng suy ra từ hai công thức đã biết"}
Cho một lỗ tròn hở có bán kính trống $r$, như nhau trên cả hai lượt. Nó cạn ở $x_\mathrm{down}$ và đầy ở $x_\mathrm{up}$, với
$$ \ln x_\mathrm{down} = -\frac{l_\mathrm{K}}{r}, \qquad \ln x_\mathrm{up} = -\frac{l_\mathrm{K}}{2r}, \qquad\text{nên}\qquad x_\mathrm{down} = x_\mathrm{up}^{\,2}. $$ {#eq:por-loop}
Điều này đúng nếu trước $x_\mathrm{up}$ không có cái nút nào tình cờ hình thành.
:::

Chữ nhỏ down là lượt đi xuống, up là lượt đi lên.

::: proof
*Đi xuống.* Cái lỗ đầy có ở đầu một mặt như nửa quả cầu. Đây là @thm:por-condensation.

*Đi lên.* Lớp áo có mặt hình ống bán kính $r$. Áp suất thêm của nó là $-\gamma/r$, bằng một nửa của quả cầu, và logarit của áp suất hơi cũng theo đó mà bằng một nửa. Ở $x$ này, lớp áo vừa đúng ở cân bằng. Nếu bây giờ có thêm một phân tử ngồi xuống thì chỗ trống hẹp lại, $r$ nhỏ đi, và lớp áo cần một áp suất hơi *thấp hơn* áp suất đang có. Vì thế nó nhận thêm, lại hẹp hơn nữa, rồi lại nhận thêm nữa. Không gì chặn được việc ấy cho đến khi cái lỗ khép kín.
:::

Đây là câu chuyện giọt nước của Chương 2, lộn từ trong ra ngoài. Ở đó, một giọt đã vượt qua cỡ tới hạn thì lớn mãi. Ở đây, một lớp áo dày mãi cho đến khi nó khép kín cái lỗ.

Hãy thử quy tắc. Một cái lỗ cạn ở 0,81 thì đầy ở 0,90. Một cái lỗ cạn ở 0,64 thì đầy ở 0,80. Với các lỗ rộng, cả hai số đều gần 1, và vì thế ở đó cái vòng hẹp.

## Vì sao những lỗ nhỏ nhất hầu như không có vòng {#sec:por-chance}

Với MCM-41, quy tắc sai hẳn. Nó cạn ở gần 0,38, vậy đáng lẽ nó phải đầy ở gần 0,6. Thực ra nó đầy ở gần 0,39. Có gì không ổn? Hãy nhìn câu cuối của định lí.

Một cái nút có thể tình cờ hình thành. Các phân tử của lớp áo chuyển động suốt, và ở đâu đó lớp áo có thể phồng lên đến khi hai bên chạm nhau. Vừa có một cái nút là có hai mặt lõm như quả cầu, và cái lỗ đầy ngay. Vậy câu hỏi là: một cái nút giá bao nhiêu? Trong chốc lát nó cần thêm da mới, khoảng bằng $r^2$. Cái giá khoảng $\gamma r^2$. Hãy so nó với $kT$, món tiền lẻ mà phân tử nào cũng có trong túi. Từ $l_\mathrm{K}$, với nitơ ở 77 K, ta tìm được $\gamma/(kT) = \qty{8.3}{nm^{-2}}$. Khi ấy:

| bán kính trống $r$ | 1,0 nm | 2 nm | 3 nm | 5 nm | 10 nm |
| ------------------------ | -----: | -----: | -----: | -----: | -----: |
| giá của một cái nút, tính bằng $kT$, khoảng | 8 | 33 | 75 | 210 | 830 |

Table: Giá của một cái nút. Một ước lượng, có thể sai đến ba lần.

Thừa số $e^{-8}$ thì nhỏ, nhưng có nhiều chỗ và nhiều thời gian. Thừa số $e^{-210}$ nghĩa là không bao giờ. *Vì thế một cái lỗ 3 nm tìm được cái nút của nó, còn một cái lỗ 12 nm phải đợi đến khi lớp áo hết đường.* Đó là lí do cái vòng biến mất ở những lỗ nhỏ nhất. Đây cũng chính là ngọn đồi của Chương 2 (@sec:crv-the-hill).

## Lí do thứ hai: một cái cổ {#sec:por-neck-and-cave}

Phần lớn các lỗ không phải là ống thẳng. Trong một đống quả cầu hay một thứ gel khô có những cái hang với cổ hẹp.

::: figure fig:por-neck {fig=p8-07-neck-and-cave width=1}
Một cái hang ở sau một cái cổ. Trên lượt lên, cổ đầy trước và hang đầy sau. Trên lượt xuống, hang muốn cạn, nhưng cái cổ ở phía trước còn đầy. Khi cổ buông ra, cả hai cạn cùng lúc.
:::

Trên lượt *lên*, cổ đầy sớm và hang đầy muộn, mỗi bên ở áp suất của mình. Trên lượt *xuống*, hang muốn cạn trước, vì nó rộng. Nhưng chất lỏng của nó không có mặt thoáng nào. Cổ bị chất lỏng bịt kín, và hơi không có lối ra. Hang phải đợi đến khi cổ cạn. Vì thế lượt xuống cho biết bề rộng của *cổ*, còn lượt lên cho biết nhiều hơn về *hang*. Người ta gọi đó là sự nghẽn mao quản (pore blocking) [@rigby2026].

Điều này còn tuỳ kích thước. Nếu hang rộng chưa đến hai lần cổ thì cái cổ đầy cho hang sẵn một mặt lõm để bắt đầu, và cả hai đầy cùng lúc. Khi ấy đường cong trông như của một cái ống đơn giản [@rigby2026].

## Một cái bậc thuộc về chất khí {#sec:por-false-step}

Nếu cổ hẹp đến mức chỉ cạn ở $x = 0{,}2$ thì sao? Hang có đợi đến lúc ấy không? Không. Chất lỏng trong hang đang bị kéo mạnh, vì áp suất của nó thấp. Nó bị căng ra. Đến một lúc nào đó nó đứt, và một bọt khí mở ra ở giữa. Hang cạn đi qua cái cổ còn đầy, từng phân tử một, và cổ vẫn đầy.

Với nitơ ở 77 K, điều này xảy ra ở khoảng $x = 0{,}4$ đến 0,5, dù hang và cổ rộng bao nhiêu, miễn là cổ hẹp hơn khoảng 4 nm [@rigby2026].

::: figure fig:por-false-step {fig=p8-07-false-step-at-042 width=1}
Ba chất rắn tính ra, có hang 8 nm, 12 nm và 20 nm ở sau những cái cổ 3 nm. Trên lượt lên, chúng khác nhau. Trên lượt xuống, cả ba rơi ở cùng một chỗ, vì ở đó chất lỏng đứt. Ví dụ của chúng tôi.
:::

Vậy một chỗ rơi gần 0,45 trên lượt xuống là một lời cảnh báo. Đổi nó thành bề rộng, bạn được 3,7 nm cho *mọi* chất rắn như thế. Đó không phải là cái lỗ. Đó là độ bền của nitơ lỏng. Phép thử thì dễ: hãy nhìn lượt lên. Một cái lỗ 3,7 nm thật cho thấy bậc trên cả hai lượt, như MCM-41.

## Bạn đọc lượt nào? {#sec:por-which-way}

| Các lỗ là | Lượt lên cho biết | Lượt xuống cho biết |
| :-------------------- | :-------------------------- | :-------------------------- |
| hở, nhỏ hơn 4 nm | bề rộng, với mặt cầu | cũng vậy |
| hở và rộng hơn | bề rộng, với mặt ống | bề rộng, với mặt cầu |
| hang ở sau cổ | hang, một cách thô | cổ |
| hang, cổ dưới 4 nm | hang, một cách thô | không gì về chất rắn |

Table: Hai lượt của một cái vòng biết những gì. "Mặt cầu" nghĩa là @eq:por-condensation, và "mặt ống" là một nửa của nó.

Nếu bạn không biết các lỗ của mình thuộc kiểu nào thì phần lớn trường hợp lượt lên đáng tin hơn [@klobes2006]. Và nếu hai lượt cho cùng một bề rộng, mỗi lượt với mặt của mình, thì bạn đã biết thêm một điều về hình dạng.

::: check chk:por-loop
1. Một cái lỗ hở cạn ở $x = 0{,}49$. Nó đầy ở đâu?
2. Vì sao lớp áo trên thành chỉ có một độ cong?
3. Bạn đo một cái vòng, rồi đợi ở mỗi điểm một giờ thay vì một phút, và cái vòng chỉ còn rộng một nửa. Bạn nói gì về cái vòng ấy?
4. Trên lượt xuống, một chất rắn rơi ở $x = 0{,}45$. Trên lượt lên, trước 0,8 không có gì xảy ra. Nó có lỗ 3,7 nm không?
:::
