---
title: Đường thẳng biết xoay
source: content/E4-geochemistry/07-radioactive-clocks/03-a-line-that-turns.md
source_hash: "9e40fad0"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nhiều khoáng vật từ một khối nóng chảy {#sec:wcl-several}

Một khoáng vật cho một phương trình với hai ẩn. Nếu bạn lấy thêm một khoáng vật nữa của cùng hòn đá thì sao? Nó mang theo $x$ riêng và $y$ riêng. Nó có cùng tuổi. Và nếu may mắn, nó có cùng $y_0$. Khi đó có hai phương trình cho hai ẩn, và không ai phải đoán nữa.

Đó có phải là may mắn không? Hãy nghĩ đến khối nóng chảy. Nó là một chất lỏng, và các nguyên tử của nó đi lại khắp nơi. Strontium-86 và strontium-87 có cùng các electron và cùng bán kính, và với một tinh thể thì chúng là cùng một ion. Vì thế tinh thể nào lớn lên từ khối nóng chảy này cũng nhận strontium-86 và strontium-87 theo tỉ số của khối nóng chảy. Mọi khoáng vật bắt đầu với cùng một $y_0$.

Rubidium là một nguyên tố khác, với điện tích khác và kích thước khác. Mica nhận nhiều rubidium, vào chỗ của kali. Feldspar có calcium nhận ít rubidium và nhiều strontium. Vậy mọi khoáng vật của hòn đá bắt đầu với *cùng* $y$ và *khác* $x$. Trên hình vẽ, chúng nằm cạnh nhau trên một đường nằm ngang.

## Đường thẳng xoay {#sec:wcl-the-line-turns}

Bây giờ hãy để thời gian trôi. Một lần phân rã làm gì với một điểm?

Một nguyên tử rubidium-87 mất đi, một nguyên tử strontium-87 sinh ra. Số nguyên tử strontium-86 giữ nguyên. Vậy $x$ giảm một bước nhỏ, và $y$ tăng đúng một bước như thế.

::: figure fig:wcl-each-point {fig=e4-07-each-point-climbs width=1}
Một lần phân rã, nhìn trên hình vẽ. Nguyên tử mẹ bớt đi một, nên điểm lùi một bước sang trái. Nguyên tử con thêm một, nên điểm lên một bước. Trong cùng một thời gian, một điểm có rubidium gấp mười lần đi số bước gấp mười lần.
:::

Mỗi năm, cùng một phần của mọi rubidium-87 phân rã. Một điểm nằm xa bên phải có nhiều rubidium-87, đi nhiều bước, và lên cao. Một điểm gần trục đứng hầu như không dịch. Còn một khoáng vật không có chút rubidium nào thì sẽ mãi ở nguyên chỗ cũ, tại $y_0$.

::: figure fig:wcl-line-turns {fig=e4-07-the-line-turns width=1 interactive=the-line-turns}
Bốn khoáng vật tự nghĩ ra, bắt đầu với cùng một tỉ số, 0,705. Theo thời gian, mỗi điểm đi lên và lùi một chút sang trái. Chúng vẫn nằm trên một đường thẳng, và đường thẳng xoay quanh chỗ nó gặp trục. Trên màn hình, một con trượt cho thời gian trôi. Đây là một mô hình.
:::

Đó là điều @eq:wcl-line nói. Với mọi khoáng vật của hòn đá, $y_0$ và $t$ như nhau, nên
$$ y = y_0 + s\,x \qquad\text{với}\qquad s = e^{\lambda t} - 1 $$
là phương trình của một đường thẳng. *Độ dốc tăng theo thời gian. Điểm bắt đầu không bao giờ dịch.*

Hãy lấy chữ cái bạn đã viết ra. B đúng. A quên rằng một chiếc đồng hồ có nhiều nguyên tử mẹ hơn thì sinh ra nhiều nguyên tử con hơn. C đúng với một khoáng vật và sai với hai. Tỉ số cũ vẫn còn đó, ở chỗ đường thẳng gặp trục. Nó chưa bao giờ mất. Một khoáng vật không nói ra được nó, còn một đường thẳng thì nói được.

::: definition def:wcl-isochron (Đường đẳng thời) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đường đẳng thời** là đường thẳng chứa các điểm $(x, y)$ của nhiều mẫu đã bắt đầu vào cùng một lúc, với cùng một tỉ số $y_0$, và từ đó vẫn kín. Tiếng Anh gọi là *isochron*, từ tiếng Hi Lạp có nghĩa là "cùng thời gian".
:::

Lật ngược độ dốc lại, bạn có tuổi:
$$ t = \frac{\ln(1 + s)}{\lambda}. $$ {#eq:wcl-age}

::: figure fig:wcl-slope-to-age {fig=e4-07-slope-to-age width=1}
Từ độ dốc đến tuổi, với rubidium và strontium. Đường cong gần như thẳng, vì mới có rất ít rubidium-87 phân rã. Dấu trên hình là độ dốc của các thiên thạch ở @sec:wcl-fourteen. Tính từ @eq:wcl-age.
:::

::: example ex:wcl-granite (Một khối granite sau 300 triệu năm)
Một khối granite tự nghĩ ra bắt đầu với $y_0 = 0{,}7050$. Sau 300 triệu năm, các tỉ số trong những khoáng vật của nó là bao nhiêu?

*Độ dốc.* $\lambda t = 1{,}395 \times 10^{-11} \times 0{,}300 \times 10^{9} = 0{,}00418$, và $s = e^{\lambda t} - 1 = 0{,}00419$.

*Các điểm*, với $y = 0{,}7050 + 0{,}00419\,x$ và với $x$ của ngày hôm nay:

| $x$ | 0,1 | 0,5 | 2 | 5 | 10 | 60 |
|:--|--:|--:|--:|--:|--:|--:|
| $y$ | 0,7054 | 0,7071 | 0,7134 | 0,7260 | 0,7469 | 0,957 |

*Nhìn lại.* Khoáng vật có $x = 0{,}1$ đã dịch ở chữ số thập phân thứ tư. Nó là một chiếc đồng hồ tồi, nhưng nó cho thấy tỉ số ban đầu gần như chẳng cần tính. Mica có $x = 60$ đã dịch một phần ba tỉ số của nó. Vậy bạn cần khoáng vật ở cả hai đầu: một để giữ điểm bắt đầu, và một để cho thấy độ dốc.
:::

## Mười bốn mẫu từ trời rơi xuống {#sec:wcl-fourteen}

Trong những năm 1960, hai nhà khoa học là Rama Murthy và William Compston đã đo các mẩu của năm thiên thạch đá. Có mẫu là đá nguyên mẩu, có mẫu là *giọt tròn* (chondrule), những hạt tròn nhỏ đã cho chondrite cái tên của chúng (@def:wtc-chondrite). Với mỗi mẫu, họ ghi $x$ và $y$ [@murthy1964].

::: example ex:wcl-two-points (Hai hạt của một hòn đá)
Giọt tròn I của thiên thạch Peace River có $x = 0{,}787$ và $y = 0{,}7478$. Giọt tròn III có $x = 0{,}478$ và $y = 0{,}7267$. Chúng bắt đầu khi nào?

*Độ dốc.*
$$ s = \frac{\qty{0.7478}{} - \qty{0.7267}{}}{\qty{0.787}{} - \qty{0.478}{}} = \frac{\qty{0.0211}{}}{\qty{0.309}{}} = \qty{0.0683}{}. $$

*Tuổi.* $t = \ln(1{,}0683)/(1{,}395 \times 10^{-11}) = 4{,}7 \times 10^{9}$ năm.

*Tỉ số ban đầu.* $y_0 = 0{,}7267 - 0{,}0683 \times 0{,}478 = 0{,}6941$.

*Nhìn lại.* Hai điểm bao giờ cũng nằm trên một đường thẳng. Vì thế trong ví dụ này, không có gì báo được cho ta biết là có chỗ sai. Muốn vậy bạn cần một điểm thứ ba.
:::

::: figure fig:wcl-fourteen {fig=e4-07-fourteen-samples width=1}
Mười bốn mẫu của năm thiên thạch với đường thẳng khớp tốt nhất. Dấu rỗng: một trong hai giá trị nằm trong ngoặc ở bản báo cáo. Số liệu từ [@murthy1964].
:::

Bây giờ lấy cả mười bốn. Đường thẳng khớp tốt nhất là đường của Tập F3 (@def:fit-best-line). Nó có độ dốc 0,0659 và gặp trục ở 0,6997. Vậy
$$ t = \frac{\ln(\qty{1.0659}{})}{\qty{1.395e-11}{}} = \qty{4.57e9}{}\ \text{năm}. $$
Bạn có thể tự tính phép tính này. Mười bốn cặp số và các tổng nằm ở trang cột mốc của tập này (@lab:wea-a-date-and-a-rain).

Hãy dừng lại một chút để nghĩ xem đây là chuyện gì. Có người lấy những hòn đá từ trời rơi xuống, đo hai tỉ số trong mỗi hòn, rồi đặt một cây thước lên các điểm. Kết quả là thời điểm các mảnh rắn của hệ Mặt Trời hình thành. Không ai phải biết lúc ban đầu trong chúng có gì. Đường thẳng nói luôn cả điều đó: 0,6997.

## Một đường thẳng chắc đến đâu? {#sec:wcl-doubt}

Các điểm không nằm trên đường thẳng. Chúng lệch khỏi nó.

::: figure fig:wcl-misses {fig=e4-07-misses-of-the-line width=1}
Mỗi mẫu nằm cao hơn hay thấp hơn đường khớp tốt nhất bao nhiêu, theo đơn vị 0,001. Tính từ các điểm của [@murthy1964].
:::

Độ lệch lớn nhất là 0,0049, còn một độ lệch điển hình là 0,0029. Vậy một bộ mười bốn mẫu khác sẽ cho một đường thẳng hơi khác. Khác bao nhiêu? Độ phân tán của các điểm cho độ dốc độ không đảm bảo đo chuẩn $u(s) = 0{,}0042$ (@der:fit-slope-error). Với tuổi, điều đó có nghĩa là
$$ u(t) = \frac{u(s)}{\lambda\,(1+s)} = \frac{\qty{0.0042}{}}{\qty{1.395e-11}{} \times \qty{1.066}{}} = \qty{0.28e9}{}\ \text{năm}. $$ {#eq:wcl-doubt}

::: figure fig:wcl-many-lines {fig=e4-07-many-lines-fit width=1 interactive=many-lines-fit}
Hai mươi đường thẳng khớp với mười bốn điểm gần như tốt đến mức độ phân tán cho phép, và tuổi theo mỗi đường. Trên màn hình, một con trượt vẽ từng đường một. Đây là một mô hình: các đường được chọn ngẫu nhiên theo độ không đảm bảo của độ dốc và của tỉ số ban đầu.
:::

Tuổi là $4{,}57 \pm 0{,}28$ Ga. Trong dấu ± này có gì, và không có gì?

- *Có trong đó* là một độ không đảm bảo đo chuẩn do độ phân tán của các điểm. Cứ ba lần thì khoảng một lần giá trị thật nằm ngoài khoảng này.
- *Không có trong đó* là độ không đảm bảo của chu kì bán rã. Nếu chu kì bán rã sai một phần trăm thì mọi tuổi của chiếc đồng hồ này sai một phần trăm, và dù có bao nhiêu mẫu cũng không thấy được điều đó.
- *Không có trong đó* là câu hỏi liệu mọi mẫu có bắt đầu cùng lúc hay không. Các điểm phân tán nhiều hơn mức của một phép đo tốt. Vậy có thể chúng đã không bắt đầu cùng lúc.

Hãy so sánh. Tuổi tốt nhất của Trái Đất là 4,54 Ga, với độ không đảm bảo dưới một phần trăm. Nó đến từ một chiếc đồng hồ khác, uranium và chì [@usgsage2007]. Năm 1956, Clair Patterson được 4,55 ± 0,07 Ga, cũng nhờ chì [@wikipediaearthage2026]. Đường thẳng của chúng ta hợp với cả hai. Độ không đảm bảo của nó lớn hơn, và nó nói cùng một điều.

*Thêm mẫu thì có ích, nhưng một khoảng rộng hơn còn có ích hơn.* Hãy lấy riêng sáu mẫu của Peace River.

::: figure fig:wcl-narrow {fig=e4-07-narrow-and-wide width=1}
Trái: sáu mẫu của một thiên thạch, có lượng rubidium gần nhau. Phải: cả mười bốn mẫu. Phần tô màu cho thấy đường thẳng có thể xoay đến đâu. Số liệu từ [@murthy1964].
:::

Trị số $x$ của chúng chỉ chạy từ 0,48 đến 0,79. Đường thẳng qua chúng có thể xoay nhiều mà vẫn không lệch các điểm bao nhiêu, và tuổi thành $5{,}1 \pm 1{,}2$ Ga. Các thiên thạch có ít rubidium giữ đầu trái của đường thẳng tại chỗ. Một cây thước đặt trên hai điểm tựa gần nhau thì chông chênh.

## Đường thẳng coi điều gì là đương nhiên {#sec:wcl-assumes}

Một đường đẳng thời không cần ai đoán tỉ số ban đầu. Nhưng nó cần ba điều khác [@wikipediaisochron2026].

1. *Một điểm bắt đầu.* Mọi mẫu có cùng $y_0$. Với các khoáng vật từ một khối nóng chảy, điều này rất đáng tin. Với những hòn đá từ nhiều nơi khác nhau, đó là một khẳng định cần có lí do.
2. *Một thời điểm.* Mọi mẫu bắt đầu cùng lúc.
3. *Một cánh cửa đóng.* Từ đó đến nay không có gì vào và không có gì ra.

Nếu một trong ba điều không đúng, phần lớn trường hợp các điểm rời khỏi đường thẳng, và bạn thấy được. Đó là chỗ mạnh của phương pháp: nó mang theo chuông báo động của chính nó. Nhưng chuông có thể không kêu. Hai khối nóng chảy trộn vào nhau cũng cho các điểm nằm trên một đường thẳng, và khi ấy độ dốc của nó không nói gì về thời gian. @exr:wcl-mixing đưa ra một đường như thế, và cho thấy làm sao nhận ra nó.

::: figure fig:wcl-check-isochron {fig=e4-07-check-read-an-isochron width=1}
Dùng cho phần tự kiểm tra bên dưới. Bốn khoáng vật của một hòn đá tự nghĩ ra.
:::

::: check chk:wcl-isochron
1. Đọc tỉ số ban đầu và độ dốc từ @fig:wcl-check-isochron. Hòn đá bao nhiêu tuổi?
2. Khoáng vật thứ năm của hòn đá có $x = 6{,}0$ và $y = 0{,}840$. Nó có khớp không? Chuyện gì có thể đã xảy ra với nó?
3. Một tỉ năm trước, bức hình này trông thế nào? Từ đó đến nay điểm nào đã dịch nhiều nhất?
:::
