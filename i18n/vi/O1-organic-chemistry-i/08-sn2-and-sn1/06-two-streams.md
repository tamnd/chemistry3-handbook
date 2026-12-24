---
title: Hai dòng cùng lúc
source: content/O1-organic-chemistry-i/08-sn2-and-sn1/06-two-streams.md
source_hash: e063c6a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một dự đoán từ trang đầu của chương này: bốn bromide trong alcohol ấm có pha nước, cùng với một base, từ chất ít chật nhất đến chất chật nhất. Các tốc độ đi thế nào? Bây giờ bạn có thể tự suy ra. Các nhánh làm lối SN2 chậm đi và làm lối SN1 nhanh lên. Vậy dọc theo hàng này, một lối đi xuống và lối kia đi lên. Nhưng cái bình không hỏi bạn đang nghĩ đến lối nào. Một bromide ở giữa hàng thì làm gì?

## Hai cái ống từ một bể {#sec:sub-streams}

Hãy lấy 2-bromopropane trong ethanol có 20% nước ở 55 °C. Base trong bình này tạo ra các ion hydroxide. Một số phân tử bromide gặp một ion như thế và phản ứng với nó. Những phân tử khác phản ứng mà không cần nó. Hãy nghĩ đến một cái bể có hai cái ống, như trong @fig:sub-two-streams.

::: figure fig:sub-two-streams {fig=o1-08-two-streams width=1}
2-Bromopropane với ba lượng base. Bề rộng của mỗi ống là phần của nó trong tốc độ, tính từ các hằng số của năm 1940 [@bateman1940]. Chỉ ống có base rộng ra khi có nhiều base hơn.
:::

Mỗi phân tử ra theo ống này hoặc ống kia. Không ống nào lấy bớt của ống kia, nên hai tốc độ cộng lại với nhau. Ống bên trái chỉ cần bromide, và tốc độ của nó là $k\,c_\mathrm{RX}$. Ống bên phải cần cả hai bạn phản ứng, và tốc độ của nó là $k_2\,c_\mathrm{Nu}\,c_\mathrm{RX}$.

::: law law:sub-rate-sum (Tốc độ của hai dòng cộng lại với nhau) {evidence=lab:sub-line-with-intercept lean="none: mỗi phân tử ra theo một trong hai dòng, nên hai tốc độ được cộng lại"}
Khi một chất RX phản ứng cùng lúc theo cách không cần tác nhân nucleophile và theo cách có nó, tốc độ của nó là
$$ r = (k + k_2\,c_\mathrm{Nu})\,c_\mathrm{RX}. $$ {#eq:sub-rate-sum}
Ở đây $k$ là hằng số của dòng không có tác nhân nucleophile, tính bằng 1/s, và $k_2$ là hằng số của dòng có nó, tính bằng L/(mol s).
:::

Làm sao tìm được hai hằng số này trong một bình thật? Hãy đọc lại dấu ngoặc trong @eq:sub-rate-sum. Đó là một đường thẳng: một phần cố định, và một phần tăng theo lượng base. Vì vậy các nhà hoá học đo tốc độ với nhiều lượng base rồi vẽ đường thẳng, như trong @fig:sub-line.

::: figure fig:sub-line {fig=o1-08-line-with-an-intercept width=1}
Dấu ngoặc của 2-bromopropane theo lượng base, vẽ từ hai hằng số đã in [@bateman1940]. Đường thẳng không bắt đầu từ 0.
:::

Khi không có base, đường thẳng ở 0,237, và đó là dòng không có base. Độ dốc là hằng số của dòng có base. Một đường thẳng đi qua 0 có nghĩa là chỉ có một dòng. Một đường nằm ngang cũng vậy, nhưng khi đó là dòng kia.

::: example ex:sub-equal-streams
**Khi nào hai dòng bằng nhau?** *Với 2-bromopropane, $k = 0{,}237 \times 10^{-5}$ 1/s và $k_2 = 4{,}75 \times 10^{-5}$ L/(mol s). Với lượng base nào thì hai dòng chở như nhau? Và ở 1 mol/L thì bao nhiêu phần đi với base?*

*Lời giải.* Hai dòng bằng nhau khi $k = k_2\,c_\mathrm{Nu}$. Vậy $c_\mathrm{Nu} = k/k_2 = 0{,}237/4{,}75 = \qty{0.050}{mol/L}$.

Ở 1 mol/L, dòng có base là 4,75, và tất cả là $4{,}75 + 0{,}237 = 4{,}99$, cả hai tính bằng $10^{-5}$ 1/s. Phần ấy là $4{,}75/4{,}99 = 95\,\%$.

*Kiểm tra.* Ở 1 mol/L có lượng base gấp 20 lần so với điểm bằng nhau. Vậy hai dòng như 20 với 1, và $20/21$ là 95%.
:::

Vậy cũng một bromide ấy, trong cùng dung môi và ở cùng nhiệt độ, đi phần lớn theo lối này hoặc phần lớn theo lối kia. Lượng base quyết định điều đó. @fig:sub-share có phần này cho cả bốn bromide.

::: figure fig:sub-share {fig=o1-08-share-slider width=1 interactive=share-slider}
Phần của dòng có base, với bốn bromide trong ethanol có 20% nước ở 55 °C, tính từ các hằng số của năm 1940 [@bateman1940]. Các chấm là chỗ hai dòng bằng nhau. Thang ở dưới đi theo luỹ thừa của mười.
:::

Các đường cong có cùng dạng, nhưng chúng ở những chỗ khác nhau. Với bromomethane, một chút base là đủ để chiếm phần lớn. Với 2-bromo-2-methylpropane, bốn tác giả không đo được dòng nào với hydroxide, nên đường của nó nằm ở 0.

Xin nhắc một điều về các tên gọi. Dòng *không có base* không phải chính là SN1. Khi không có base, trong bình vẫn còn nước và ethanol, và chúng cũng có thể đến từ phía sau. Với bromomethane, các tác giả cho rằng gần như toàn bộ dòng này là SN2 với dung môi. Với 2-bromopropane thì một phần là như vậy, và đó là cách đọc thứ hai của con số 83% của 2-bromooctane ở @sec:sub-sn1-hand. Với 2-bromo-2-methylpropane thì gần như toàn bộ dòng là SN1 [@bateman1940]. Một đường thẳng như @fig:sub-line không thấy được chỗ khác nhau này, vì dung môi có mặt trong bình nào cũng với cùng một lượng rất lớn.

## Giảm rồi lại tăng {#sec:sub-down-up}

Bây giờ là câu trả lời cho dự đoán của bạn. @fig:sub-down-up có cả hai dòng cho cả bốn bromide, với 1 mol/L base.

::: figure fig:sub-down-up {fig=o1-08-down-and-up-again width=1}
Bốn bromide trong ethanol có 20% nước và 1 mol/L base ở 55 °C, từ các hằng số của năm 1940 [@bateman1940]. Mỗi vạch đi lên là một thừa số mười. Chu kì bán huỷ ở trên cùng là của cả hai dòng gộp lại.
:::

Tốc độ giảm, rồi lại tăng. Dòng có base giảm 12,5 lần từ bromide thứ nhất đến bromide thứ hai, và 36 lần đến bromide thứ ba. Dòng không có base vẫn nhỏ ở ba chất, rồi nhảy lên hơn 4000 lần. Bromide thứ ba thì chậm, vì nó quá chật cho lối này và có quá ít nhánh cho lối kia.

::: example ex:sub-down-and-up
**Các chu kì bán huỷ.** *Mất bao lâu để một nửa mỗi bromide hết đi theo hai dòng này, với 1 mol/L base?*

*Lời giải.* Lượng base được giữ ở 1 mol/L, nên dấu ngoặc của @eq:sub-rate-sum là một con số cố định. Khi đó phản ứng có chu kì bán huỷ là $0{,}693/(k + k_2 c_\mathrm{Nu})$. Với bromomethane, số này là $0{,}693/0{,}0214 = \qty{32}{s}$. Với bromoethane, nó là $0{,}693/0{,}00171 = \qty{405}{s}$, tức 6,8 phút. Với 2-bromopropane, nó là $0{,}693/(4{,}99 \times 10^{-5})$, tức $\qty{13900}{s}$, hay 3,9 giờ. Với 2-bromo-2-methylpropane, nó là $0{,}693/0{,}0101 = \qty{69}{s}$.

*Kiểm tra.* 2-Bromopropane có dấu ngoặc nhỏ nhất và chu kì bán huỷ dài nhất. Từ dấu ngoặc thứ hai đến dấu ngoặc thứ ba là 34 lần, và $6{,}8 \times 34$ phút là 231 phút, tức 3,9 giờ.
:::

Những số này chỉ tính phản ứng thế. Trong bình thật, một phần của hai bromide cuối cùng lúc ấy trở thành alkene, nên chúng hết nhanh hơn thế này. Chương 9 cộng thêm các dòng ấy.

Nếu chỉ đo bromomethane và 2-bromo-2-methylpropane, bạn đã tìm được 32 s và 69 s. Trông như một phản ứng duy nhất, với một ảnh hưởng nhỏ của các nhánh. Hai chất ở giữa cho thấy con đường đã đổi.

## Làm sao tìm ra đó là lối nào? {#sec:sub-evidence}

Bạn có một bromide mới và một cái bình. Bạn không thể nhìn theo từng phân tử trong đó. Nhưng hai lối để lại những dấu vết khác nhau, và bạn đã gặp tất cả trong chương này. @fig:sub-evidence gom chúng vào một bảng.

::: figure fig:sub-evidence {fig=o1-08-evidence-table width=1}
Năm câu hỏi cho một cái bình, và câu trả lời của hai lối.
:::

Không dòng nào của bảng tự nó là đủ. Một đường nằm ngang theo lượng base nói rằng base không có trong giai đoạn chậm, nhưng dung môi vẫn có thể ở đó. Một tay đã lật nói rằng bạn phản ứng đến từ phía sau, nhưng trong nước khoảng 70% cũng làm thế khi đi lối SN1. Vậy hãy dùng ít nhất hai câu hỏi không phụ thuộc vào nhau. Nếu chúng khớp nhau, bạn có thể tin câu trả lời. Nhóm ở London đã đặt tốc độ, tay và dung môi cạnh nhau theo cách này.

::: misconception mis:sub-either-or
"Mỗi chất có cơ chế riêng của nó." Một bảng có một ô cho mỗi chất làm bạn nghĩ như thế. @fig:sub-either-or cho thấy cái ô ấy sai ở đâu. 2-Bromopropane đi cả hai lối trong cùng một bình, và lượng base đổi phần của dòng có base từ 17 đến 95%. Dòng kia cũng không phải là một ngăn kéo, vì với dung môi thì một phần của nó là SN2. Vậy hãy hỏi "mỗi lối bao nhiêu, trong bình này?" và trả lời bằng @eq:sub-rate-sum, như trong @sec:sub-streams.
:::

::: figure fig:sub-either-or {fig=o1-08-error-either-or width=1}
Bên trái, ý sai: một cái tủ có hai ngăn kéo. Bên phải: các dòng của cùng một bromide với bốn lượng base, tính từ các hằng số của năm 1940.
:::

::: check chk:sub-which-way
1. @fig:sub-check-way có ba chất tưởng tượng, lúc đầu chỉ có một tay. Với mỗi chất, hãy nói nó đi lối nào, và dùng cả đường thẳng lẫn tay.
2. Trong bình C, bạn phản ứng có 0,3 mol/L. Phần nào đi với bạn phản ứng? Số phân tử đã lật đếm được có khớp với phần này không?
3. Ở 0,02 mol/L base, phần nào của 2-bromopropane đi với base?
4. Vì sao 2-bromopropane chậm nhất trong bốn bromide của @fig:sub-down-up?
5. Bạn muốn mọi phân tử của một bromide bậc hai đều lật. Bạn đòi hỏi gì ở tác nhân nucleophile, ở lượng của nó và ở dung môi?
:::

::: figure fig:sub-check-way {fig=o1-08-check-which-way width=1}
Ba chất tưởng tượng cho các câu tự kiểm tra. Mỗi điểm là tốc độ chia cho lượng của chất, theo một đơn vị riêng. Các tay được đếm ở 0,3 mol/L.
:::
