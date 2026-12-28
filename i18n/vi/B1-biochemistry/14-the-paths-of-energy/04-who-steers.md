---
title: Ai cầm lái?
source: content/B1-biochemistry/14-the-paths-of-energy/04-who-steers.md
source_hash: d0e77e67
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn ăn ba bữa một ngày, còn các tế bào của bạn làm việc suốt ngày suốt đêm. Bạn chạy lên cầu thang, và chỉ trong một giây, cơ ở chân bạn dùng ATP nhiều hơn hẳn trước đó. Vậy mà ATP trong cơ không cạn giữa đường. Chẳng có ai ngồi giữa tế bào mà theo dõi các con số. Thế thì việc ấy diễn ra thế nào?

## Bồn nước, không phải cái lọ {#sec:nrg-tub}

Hãy nhìn hai bình nước mà trông như chẳng có gì xảy ra (@fig:nrg-tub). Trong cái lọ kín, nước đứng yên vì không có gì vào và không có gì ra. Ở cái bồn, vòi đang mở và lỗ thoát cũng mở. Mực nước đứng yên vì vào bao nhiêu thì ra bấy nhiêu.

::: figure fig:nrg-tub {fig=b1-14-flow-not-balance width=1}
Hai mực nước không nhúc nhích. Bên trái, một cái lọ kín ở cân bằng: không có gì được làm ra, và không lấy được gì. Bên phải, một cái bồn có vòi và lỗ thoát: dòng chảy đều, và mực nước giữ nguyên chừng nào cả hai còn mở.
:::

Cái thứ nhất là *cân bằng*. Cái thứ hai là *trạng thái dừng* (@sec:mbl-steady). Với một ga trên bản đồ của ta, điều đó có nghĩa là chất ấy được làm ra nhanh bao nhiêu thì được dùng đi nhanh bấy nhiêu:

$$ \text{tốc độ vào} = \text{tốc độ ra}, \qquad \text{nên lượng của nó không đổi.} $$ {#eq:nrg-steady}

Chỉ nhìn các lượng thì bạn không phân biệt được hai trường hợp. Nhưng hãy thử lấy ra một thứ gì đó. Từ cái lọ ở cân bằng, bạn không lấy được công, vì $\Delta G$ bằng không. Còn cái bồn thì quay được một cối xay. Một tế bào sống là cái bồn: thức ăn đi vào, CO₂ và nhiệt đi ra, và mọi ga trên đường có một mực gần như không đổi. Khi khoá vòi lại, các mực tụt dần về cân bằng. Đó là một tế bào không còn sống nữa.

Hãy vặn nhỏ vòi một chút. Mực nước tụt xuống. Nó có tụt đến hết không? Trong một cái bồn thật, nước bên trên lỗ thoát ít đi thì đẩy yếu đi, nước chảy ra ít hơn, và mực nước đứng lại ở chỗ thấp hơn. Enzyme cũng làm như vậy chừng nào các túi của nó chưa đầy: ít cơ chất hơn thì tốc độ nhỏ hơn. Vì thế phần lớn các mực trong tế bào tự tìm được chỗ mới. Đó là câu trả lời đầu tiên cho câu hỏi ai cầm lái, và là câu trả lời rẻ nhất. Nhưng với cách này, mỗi thay đổi lại làm mực nào cũng lên xuống theo.

## Chỗ hẹp {#sec:nrg-narrow}

Mười bước nối nhau, bước này sau bước kia. Bước nào quyết định dòng chảy? Hãy lấy tuyến nhỏ nhất mà vẫn cho thấy câu hỏi ấy. Cơ chất S đứng ở một nồng độ cố định $s$. Enzyme thứ nhất làm ra A từ S, và enzyme thứ hai biến A thành sản phẩm:

$$ \text{S} \rightleftharpoons \text{A} \to \text{P}, \qquad r_1 = e_1\Big(s - \frac{a}{K}\Big), \qquad r_2 = e_2\,a. $$ {#eq:nrg-two-steps}

Ở đây $e_1$ và $e_2$ là lượng của hai enzyme, còn $a$ là nồng độ của A. Bước thứ nhất đi ngược lại được, bước thứ hai thì không. Ở trạng thái dừng, hai tốc độ bằng nhau, và đó là dòng chảy $J$. Giải ra $a$, bạn được

$$ J = \frac{s}{\dfrac{1}{e_1} + \dfrac{1}{K e_2}}. $$ {#eq:nrg-flow}

Công thức này có dạng của dòng điện qua hai điện trở mắc nối tiếp. Mỗi bước có điện trở riêng, và các điện trở cộng lại.

::: example ex:nrg-narrow (Nhiều gấp đôi một enzyme)
Trong tuyến nhỏ của ta, $s = 1$, $e_1 = 1$ và $Ke_2 = 9$, theo đơn vị của mô hình. Dòng chảy đổi thế nào nếu tế bào làm ra gấp đôi enzyme thứ nhất? Còn nếu gấp đôi enzyme thứ hai?

*Lời giải.* Trước đó: $J = 1/(1 + 1/9) = 0{,}90$. Với enzyme thứ nhất gấp đôi: $1/(0{,}5 + 0{,}111) = 1{,}64$, tức hơn 82 phần trăm. Với enzyme thứ hai gấp đôi: $1/(1 + 0{,}056) = 0{,}95$, tức hơn 5 phần trăm.

*Kiểm tra.* Nếu gấp đôi cả hai thì dòng chảy phải gấp đôi: $1/(0{,}5 + 0{,}056) = 1{,}80$. Đúng vậy.
:::

::: figure fig:nrg-narrow {fig=b1-14-narrow-place width=0.95}
Dòng chảy theo lượng của một enzyme, khi enzyme kia không đổi. Thêm enzyme ở chỗ hẹp thì lúc đầu giúp nhiều, về sau giúp ít hơn, vì khi ấy bước kia trở thành chỗ hẹp. Tính từ mô hình nhỏ.
:::

Vậy đúng là có một thứ giống như chỗ hẹp. Đó là bước có điện trở lớn nhất, và thường là một trong số ít bước có $\Delta G$ xuống sâu. Nhưng hãy nhìn lại @fig:nrg-narrow. Nếu bạn nới nó ra, chỗ hẹp chuyển sang một bước khác. Trong những tuyến thật có mười hay hai mươi bước, điện trở chia ra cho vài bước. "Bước chậm *duy nhất*" là lời mở đầu hay và lời kết luận dở.

## Sản phẩm làm chậm chính khởi đầu của nó {#sec:nrg-feedback}

Tế bào có thể thay đổi lượng enzyme. Nó cũng làm vậy, nhưng muốn có enzyme mới thì phải dựng lên từng gốc một, và enzyme cũ thì phải tháo đi. Có một cách nhanh hơn. Enzyme vẫn ở đó, còn một phân tử nhỏ ngồi xuống trên nó và làm nó chậm lại. Phân tử nào? Tốt nhất là chính chất sắp bị thừa.

::: definition def:nrg-feedback (Sự ức chế ngược) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **sự ức chế ngược**, sản phẩm ở cuối con đường là chất ức chế của một enzyme ở đầu con đường. Khi có nhiều sản phẩm thì nó được làm ra ít đi.
:::

Trường hợp nổi tiếng đầu tiên là amino acid isoleucine. Vi khuẩn làm ra nó từ threonine qua năm bước. Năm 1956, Edwin Umbarger báo cáo rằng isoleucine làm chậm enzyme *đầu tiên* trong năm enzyme, enzyme nhận threonine [@umbarger1956]. Các bước ở giữa hoàn toàn không cảm thấy nó (@fig:nrg-loop).

::: figure fig:nrg-loop {fig=b1-14-brake-loop width=1}
Năm bước từ threonine đến isoleucine. Sản phẩm cuối ngồi xuống trên enzyme đầu tiên, ở một chỗ riêng bên cạnh cái túi. Khi ấy enzyme này làm việc chậm hơn, và ở giữa không có gì dồn lại.
:::

Isoleucine trông hơi giống threonine, nhưng nó không ngồi vào túi của threonine. Nó có chỗ riêng trên enzyme, và từ chỗ ấy nó giữ enzyme ở một dạng chậm hơn [@wikipediathreoninelyase2026]. Bạn đã biết cả hai nửa của chuyện này. Chất ức chế có chỗ riêng nằm ở Chương 9, còn một chỗ ngồi làm đổi dạng của những chỗ khác nằm ở Chương 6 (@def:hbn-allosteric). Enzyme không biết isoleucine dùng để làm gì. Nó có một chỗ vừa với phân tử này, thế thôi.

Tuyến của đường cũng có một cái phanh như vậy ở bước đầu tiên. Glucose phosphate làm chậm chính enzyme làm ra nó [@wikipediaglycolysis2026]. Khi các ga kế tiếp đã đầy, không còn đường nào nhận phosphate nữa, và không ATP nào bị tiêu vào việc ấy.

## Cái phanh làm gì {#sec:nrg-brake}

Có phải phanh làm cho dòng chảy nhỏ đi không? Đó chỉ là một nửa câu chuyện. Ta hãy tính. Sản phẩm P được làm ra với một tốc độ giảm đi khi có nhiều P, và được dùng với một tốc độ tăng theo P:

$$ \text{làm ra: } \frac{2}{1 + P^h}, \qquad \text{dùng: } kP. $$ {#eq:nrg-brake}

Đây là một mô hình có đơn vị riêng: $P = 1$ là mực bình thường, và lúc đầu $k = 1$. Số $h$ cho biết phanh dốc đến đâu. Đó là một hệ số Hill (@def:hbn-hill-number). Để so sánh, ta có một tuyến không phanh, lúc nào cũng làm ra 1.

::: example ex:nrg-brake (Mức dùng tụt còn một nửa)
Bỗng nhiên tế bào chỉ cần một nửa, nên $k$ từ 1 xuống 0,5. Khi không có phanh, $P$ đứng lại ở đâu? Với phanh $h = 4$ thì ở đâu? Khi ấy dòng chảy là bao nhiêu?

*Lời giải.* Khi không có phanh, vẫn làm ra 1, nên $0{,}5P = 1$ và $P = 2$. Sản phẩm tăng gấp đôi, còn dòng chảy vẫn là 1. Với phanh thì
$$ \frac{2}{1 + P^4} = \qty{0.5}{}P, \qquad \text{nên} \qquad P + P^5 = 4 . $$
Thử 1,2: $1{,}2 + 2{,}49 = 3{,}69$, quá nhỏ. Thử 1,25: $1{,}25 + 3{,}05 = 4{,}30$, quá lớn. Chỗ đúng là $P = 1{,}23$. Dòng chảy là $0{,}5 \times 1{,}23 = 0{,}61$.

*Kiểm tra.* Đặt vào tốc độ có phanh, $2/(1 + 1{,}23^4) = 0{,}61$ lại ra đúng số ấy.
:::

::: figure fig:nrg-with-without {fig=b1-14-with-and-without-brake width=1 interactive=strong-and-weak-brake}
Sản phẩm theo thời gian, khi mức dùng tụt còn một nửa ở thời điểm 2. Không phanh thì nó tăng gấp đôi. Với phanh $h = 4$, nó tăng 23 phần trăm rồi dừng. Tính từ mô hình nhỏ. Trên màn hình, bạn thay đổi mức dùng và cái phanh.
:::

Hãy xem cái phanh đã làm gì. Mực gần như ở nguyên chỗ cũ, còn *dòng chảy* đã đi theo nhu cầu. Không có phanh thì ngược lại: dòng chảy ở nguyên, còn mực thì chạy mất. Vậy cái phanh dùng để *cho khớp* nhiều hơn là để dừng.

Cũng tuyến ấy làm việc được theo chiều kia. Khi mức dùng tăng gấp đôi, $k = 2$, sản phẩm chỉ tụt xuống 0,75, và dòng chảy lên 1,51. Ai đã đạp ga? Chẳng ai cả. Có ít P hơn, nên ít enzyme bị P ngồi lên hơn.

| Phanh | $P$ khi dùng một nửa | dòng chảy | $P$ khi dùng gấp đôi | dòng chảy |
| -------------- | ----------: | ----------: | ----------: | ----------: |
| không có | 2,00 | 1,00 | 0,50 | 1,00 |
| $h = 1$ | 1,56 | 0,78 | 0,62 | 1,24 |
| $h = 2$ | 1,38 | 0,69 | 0,68 | 1,36 |
| $h = 4$ | 1,23 | 0,61 | 0,75 | 1,51 |

Table: Mô hình khi mức dùng còn một nửa và khi tăng gấp đôi. Phanh dốc hơn thì giữ mực tốt hơn, và để dòng chảy đi theo tốt hơn. Số tính được.

Không cái phanh nào giữ mực *thật đúng* một chỗ. Mực phải nhích một chút, vì chính cái nhích ấy là tín hiệu. Nếu mực không lên, enzyme chẳng có lí do gì để chậm lại.

## Bước nào có phanh? {#sec:nrg-which-step}

Bản đồ của ta có nhiều bước. Cái phanh đứng đúng chỗ khi bước ấy có ba tính chất.

- *Nó là bước đầu tiên của tuyến riêng của nó.* Những gì theo sau chỉ dẫn đến sản phẩm này và không dẫn đến đâu khác. Phía sau phanh không có gì dồn lại, còn phía trước là một chất vẫn có những lối khác để đi.
- *Nó xuống sâu.* Một bước ở gần cân bằng thì chạy cả hai chiều, và bớt một ít enzyme ở đó chẳng thay đổi mấy. Ba thác nước ở @fig:nrg-ten-steps chính là những bước có phanh [@wikipediaglycolysis2026].
- *Nó có enzyme riêng, và lối về không dùng enzyme này.* Nhờ thế tế bào hãm được việc tháo rời mà để việc dựng lên tự do. Vì vậy hai lối ở @fig:nrg-down-up không dùng chung tất cả các bước.

Bây giờ bạn cũng nói được ATP cầm lái ra sao. Nhiều ATP làm chậm một bước sớm trên tuyến của đường. AMP làm bước ấy nhanh hơn, mà AMP có mặt ở chỗ nhiều ATP đã bị tiêu [@wikipediaglycolysis2026]. Tế bào nào tiêu tiền thì có thêm enzyme của mình bắt tay vào làm tiền mới. Đó là câu trả lời cho cái cầu thang. Ở chân bạn, mức dùng ATP nhảy vọt lên, ADP và một ít AMP xuất hiện, và cùng với chúng, đường đã mở.

::: check chk:who-steers
1. @fig:nrg-check-demand cho thấy cùng một sản phẩm trong hai tế bào. Ở thời điểm 3, mức dùng nó thay đổi, và thay đổi như nhau trong cả hai. Mức dùng tăng hay giảm? Tuyến nào trong hai tuyến có phanh?
2. Hai ga đứng yên suốt một giờ. Làm sao biết chúng ở cân bằng hay ở trong một dòng chảy đều?
3. Một tế bào làm ra gấp mười lần enzyme của bước 7, bước nằm gần cân bằng. Theo bạn, dòng chảy sẽ ra sao?
4. Có người nói: "Phanh giữ cho sản phẩm luôn ở đúng một mực." Vì sao điều này không thể đúng?
:::

::: figure fig:nrg-check-demand {fig=b1-14-check-demand-rises width=0.9}
Cho câu 1 của phần tự kiểm tra. Sản phẩm trước và sau một thay đổi, trong tế bào V và trong tế bào W. Tính từ mô hình nhỏ.
:::
