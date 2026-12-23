---
title: Thứ tự của công việc
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/03-the-order-of-the-work.md
source_hash: 3978ab89
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy viết 100 kết quả của thanh kim loại lên 100 tấm thẻ rồi xáo lên. Sau đó xếp các thẻ bằng nhau chồng lên nhau, và bạn có cái đống màu xám ở @fig:tru-list-and-order. Nó có một cái bướu, trung bình 0,0678 phần trăm và độ lệch chuẩn 0,0030 phần trăm. Không có gì đáng ngờ cả.

Bây giờ lật các tấm thẻ lại. Mặt sau có ghi vòng đo. Bạn chia thẻ thành hai đống, và đống của vòng thứ hai nằm lệch về bên trái.

::: figure fig:tru-list-and-order {fig=f3-04-list-and-order width=1 interactive=list-and-order}
Cùng 100 kết quả, hai lần. Bên trái chúng đã bị xáo, bên phải chúng được chia theo vòng đo. Trong hình động, bạn có thể lật các tấm thẻ và đẩy vòng thứ hai sang phải cho đến khi hai đống khớp nhau. Số liệu: [@youden1984, Table 6].
:::

Việc xáo thẻ đã phá mất điều gì? Không phải trung bình, cũng không phải độ lệch chuẩn, vì chúng không đổi khi các tấm thẻ đổi chỗ. Cái đã mất là thời gian. Một danh sách kết quả chứa nhiều hơn các con số của nó, và thứ tự là một phần trong đó. Khi sắp danh sách theo độ lớn, bạn vứt phần này đi.

Vậy hãy ghi các số đọc theo đúng thứ tự chúng đến, kèm giờ ở bên cạnh. Mỗi số đọc chỉ tốn thêm một giây. Nếu giữa trưa có chuyện gì xảy ra với cái cân của bạn, danh sách ấy là nhân chứng duy nhất.

## Ngửa hay sấp {#sec:tru-count-signs}

Trước khi đổ lỗi cho máy móc, ta phải nghe phía bên kia. Có thể chẳng có chuyện gì xảy ra cả, và vòng thứ hai thấp hơn chỉ là ngẫu nhiên. Trong 38 cặp, kết quả thứ nhất cao hơn, trong 8 cặp là kết quả thứ hai, và trong 4 cặp chúng bằng nhau. Ngẫu nhiên có làm được thế không?

Giả sử giữa hai vòng không có gì thay đổi. Khi ấy cả hai kết quả của một cặp đến từ cùng một đám đông, và làm cái nào trước cũng như nhau. Vậy số lần kết quả thứ nhất cao hơn sẽ ngang với số lần kết quả thứ hai cao hơn. Đó chính là tung đồng xu. Câu hỏi bây giờ là: tung đồng xu 46 lần, có một mặt hiện ra 38 lần trở lên thì hiếm đến đâu?

Trước khi đếm cho 46 cặp, hãy nhìn năm cặp. Ở đó mọi hàng nằm vừa một trang giấy, và bạn đếm được bằng ngón tay (@fig:tru-signs-of-five).

::: figure fig:tru-signs-of-five {fig=f3-04-signs-of-five width=1}
Tất cả $2^5 = 32$ hàng dấu mà năm cặp có thể cho, xếp theo số dấu lên. Nếu không có gì thay đổi, hàng nào cũng dễ gặp như hàng nào. Hai khung chứa các hàng có nhiều nhất một dấu lên và các hàng có nhiều nhất một dấu xuống. Chúng chiếm $6 + 6 = 12$ trong 32 hàng, nên bốn chọi một hầu như không nói lên điều gì.
:::

::: derivation der:tru-signs (Khả năng để số đếm lệch hẳn về một phía)
Ta chỉ dùng hướng của mỗi hiệu, không dùng độ lớn của nó.

1. Bốn cặp bằng nhau không bênh phía nào, nên ta bỏ chúng ra. Còn lại 46 cặp.
2. Nếu không có gì thay đổi, mỗi cặp đi xuống hoặc đi lên với khả năng $\frac12$, và không cặp nào biết về các cặp kia. Vậy mọi hàng gồm 46 dấu đều dễ gặp như nhau. Có $2^{46} = 70\,368\,744\,177\,664$ hàng.
3. Bao nhiêu hàng trong số này có 8 dấu lên hoặc ít hơn? Có một hàng không có dấu lên nào, có 46 hàng với một dấu lên, $46 \cdot 45/2 = 1035$ hàng với hai dấu lên, và cứ thế cho đến tám. Tổng là 325 374 515.
4. Nếu đếm được 38 dấu lên và 8 dấu xuống, ta cũng nghi ngờ y như vậy. Vậy ta lấy cả những hàng ấy, và con số tăng gấp đôi.
5. Khả năng cần tìm là tỉ phần của các hàng này trong tất cả các hàng:
$$ P = \frac{2 \cdot \qty{325374515}{}}{2^{46}} = \qty{9.2e-6}{}. $$ {#eq:tru-signs}
:::

::: lean der:tru-signs
**Máy tính đã kiểm tra điều này.** Lean đã đếm các hàng. Trong tất cả các hàng gồm 46 dấu, $2 \cdot 325\,374\,515$ hàng có 8 dấu lên trở xuống hoặc 38 dấu lên trở lên. Như thế là chưa đến một trong 100 000 hàng. Việc mọi hàng dễ gặp như nhau được đưa vào nguyên như thế. Đó là điều ta muốn nói với "không có gì thay đổi", và phép đếm đem chính nó ra thử.
:::

Như vậy là khoảng 108 000 thanh kim loại mới có một. @fig:tru-forty-six-tosses cho thấy thanh kim loại này nằm xa ra ngoài đến đâu. Ngẫu nhiên có thể làm được thế, nhưng chẳng ai dám cược vào đó. Vậy ta bỏ ý nghĩ rằng không có gì thay đổi.

::: figure fig:tru-forty-six-tosses {fig=f3-04-forty-six-tosses width=0.85}
Trong 46 lần tung, đồng xu ngửa bao nhiêu lần. Gần như mọi trường hợp nằm từ 13 đến 33. Ở 38 vẫn có cột, nhưng nó thấp quá nên không nhìn thấy.
:::

Youden đếm theo cách khác. Ông chia đều các cặp bằng nhau cho hai phía và được 40 chọi 10 [@youden1984]. Khi ấy khả năng là $2{,}4\times10^{-5}$, lớn hơn một chút, và quyết định vẫn thế.

Đếm dấu thì không cần đường cong hình chuông, không cần độ lệch chuẩn, và bạn nhẩm được trong lúc làm việc. Phải lệch đến đâu mới đủ? Với ít cặp thì nó chẳng bao giờ nói được nhiều. Trong 6 cặp, cả 6 phải về cùng một phía, và ngay cả thế cũng xảy ra một cách ngẫu nhiên, cứ 32 lần có một. Bảng này cho giới hạn khi có nhiều cặp hơn. Đó là những số đếm nhỏ nhất có khả năng dưới 5 phần trăm.

| Số cặp không bằng nhau | Một phía có ít nhất | Khả năng, nếu không có gì thay đổi |
| -------- | -------- | -------- |
| 6 | 6 | 3,1 % |
| 8 | 8 | 0,8 % |
| 10 | 9 | 2,1 % |
| 16 | 13 | 2,1 % |
| 24 | 18 | 2,3 % |
| 32 | 23 | 2,0 % |

Giới hạn 5 phần trăm là một thói quen, không phải một định luật của thiên nhiên. Cứ đếm dấu trong nhiều ngày tốt, thỉnh thoảng sẽ có một ngày trông xấu chỉ do ngẫu nhiên. Chương 8 nói về những giới hạn như thế và chúng đáng giá đến đâu.

## Độ dời lớn bao nhiêu? {#sec:tru-size-of-shift}

Các dấu nói rằng có gì đó đã thay đổi. Chúng không nói thay đổi bao nhiêu, vì ta đã vứt độ lớn đi. Vậy hãy lấy 50 hiệu, kết quả thứ nhất trừ kết quả thứ hai. @fig:tru-fifty-differences cho xem chúng. Chúng phân tán, như lẽ thường, nhưng chúng không phân tán quanh số không.

::: figure fig:tru-fifty-differences {fig=f3-04-fifty-differences width=0.85}
50 hiệu giữa kết quả thứ nhất và thứ hai của cùng một điểm. Thanh ở dưới trục là trung bình với độ không đảm bảo đo chuẩn của nó. Số liệu: [@youden1984, Table 6].
:::

::: example ex:tru-order (Một độ dời và độ không đảm bảo của nó)
Ta tính theo phần nghìn của một phần trăm magnesium. 50 hiệu có trung bình 2,20 và độ lệch chuẩn 3,65. Theo @law:sca-mean-of-many, trung bình của 50 hiệu có độ không đảm bảo đo chuẩn
$$ u = \frac{\qty{3.65}{}}{\sqrt{50}} = \qty{0.52}{}. $$
Vậy độ dời là $2{,}20 \pm 0{,}52$, tức $0{,}0022 \pm 0{,}0005$ phần trăm magnesium. Nó cách số không $2{,}20/0{,}52 = 4{,}2$ lần độ không đảm bảo của chính nó. Dấu và độ lớn nói giống nhau: ngẫu nhiên là một lời giải thích tồi.
:::

Ta chưa hề hỏi điểm 7 của khúc 20 có bao nhiêu magnesium. Mỗi điểm chỉ được so với chính nó, và giá trị thật của nó biến mất khỏi hiệu. Vì thế ta thấy được một độ dời 0,0022 phần trăm, dù không biết một giá trị thật nào.

Cái gì đã thay đổi? Kim loại không mất magnesium khi nằm trong ngăn kéo. Youden chỉ viết rằng có thể máy móc hay môi trường quanh máy đã dời đi một chút. Ông không biết gì hơn, và chúng ta cũng vậy. Ta vẫn chưa nói được vòng nào trong hai vòng gần giá trị thật hơn.

## Điều đã cứu thanh kim loại {#sec:tru-plan}

Nhân tiện, các nhà hoá học ấy muốn biết một chuyện khác. Kim loại có như nhau ở mọi điểm không? Chỉ khi ấy nó mới dùng làm chuẩn cho các phòng thí nghiệm khác được. Độ dời có làm hỏng câu trả lời không?

Nó đã có thể làm hỏng. Giả sử họ lập kế hoạch như sau. Trong vòng thứ nhất, phân tích các điểm từ 1 đến 5 của mỗi khúc, mỗi điểm hai lần. Trong vòng thứ hai, làm như thế với các điểm từ 6 đến 10. Cũng là 100 lần phân tích, mỗi điểm hai lần, mà công việc lại dễ sắp xếp hơn. Nhưng giờ thì độ dời chỉ rơi vào các điểm từ 6 đến 10. Chúng sẽ có vẻ ít magnesium hơn các điểm kia 0,0022 phần trăm, và người ta sẽ đổ lỗi cho kim loại (@fig:tru-two-plans).

::: figure fig:tru-two-plans {fig=f3-04-two-plans width=1}
Một khúc kim loại chỗ nào cũng như nhau, và một cái máy dời đi 0,0022 phần trăm giữa hai vòng. Bên trái, điểm nào cũng có mặt trong cả hai vòng. Bên phải, mỗi điểm được làm hai lần trong cùng một vòng. Độ phân tán không vẽ ở đây.
:::

Trong kế hoạch thật, vòng nào cũng có đủ mọi điểm. Vậy độ dời hạ thấp một kết quả của mỗi điểm, và khi so các điểm với nhau thì nó biến mất. Những người lập kế hoạch này không biết là sẽ có độ dời. Họ chỉ lo sao cho không điểm nào phải chịu thiệt hơn các điểm khác.

Những thứ bạn muốn so sánh thì nên ở trong cùng một vòng. Bạn thử một loại phân bón trên mười chậu cây. Nếu bạn tưới và đo năm chậu có phân bón vào thứ Hai, năm chậu kia vào thứ Sáu, thì trong hiệu của bạn có cả thời tiết của tuần ấy.

## Số không biết đi {#sec:tru-drift}

Thanh kim loại cho ta thấy một bậc, từ vòng thứ nhất sang vòng thứ hai. Đi chậm chậm là một kiểu thay đổi khác. Cân ấm dần lên trong lúc bạn làm việc, và số không của nó nhích lên một chút từ lần cân này sang lần cân sau. Đó là [độ trôi]{.idx}.

Bạn muốn biết viên bi thép B nặng hơn viên bi thép A bao nhiêu. Cân hiện 20,04 g với A, rồi 20,17 g với B. B có nặng hơn 0,13 g không? Bạn đặt A lên đĩa một lần nữa, và lần này cân hiện 20,10 g. Vẫn viên bi ấy mà nặng thêm 0,06 g trong lúc bạn cân hai lần.

Đừng bực. Lần cân A thứ hai chính là thứ bạn cần. Nếu số không đi đều, thì ở giữa khoảng thời gian ấy viên bi A sẽ hiện trung bình của hai giá trị, 20,07 g. Mà ở giữa khoảng thời gian ấy, chính B đang nằm trên đĩa. @fig:tru-drift-a-b-a cho thấy điều đó.

::: figure fig:tru-drift-a-b-a {fig=f3-04-drift-a-b-a width=0.8 interactive=drift-a-b-a}
Cân A, rồi B, rồi lại A. Đường thẳng đi qua hai giá trị của A và cho biết A sẽ hiện bao nhiêu vào lúc cân B. Trong hình động, bạn thay đổi được tốc độ trôi. Các con số là do chúng tôi đặt ra.
:::

::: derivation der:tru-drift (A, B rồi lại A) {lean="none: một trung bình và một hiệu của ba số hiện"}
Ở lần cân thứ nhất, số không sai đi $z$, và từ lần cân này sang lần cân sau nó dời cùng một bước $g$.

1. Ba số hiện là $R_1 = m_\mathrm{A} + z$, rồi $R_2 = m_\mathrm{B} + z + g$, rồi $R_3 = m_\mathrm{A} + z + 2g$.
2. Trung bình của hai lần cân A là $\dfrac{R_1 + R_3}{2} = m_\mathrm{A} + z + g$. Nó chứa đúng $z + g$ như $R_2$.
3. Lấy $R_2$ trừ trung bình ấy, và cả số không lẫn bước đi của nó đều biến mất:
$$ m_\mathrm{B} - m_\mathrm{A} = R_2 - \frac{R_1 + R_3}{2}. $$ {#eq:tru-drift}
:::

::: example ex:tru-drift (Hai viên bi thép)
Với ba số hiện ấy,
$$ m_\mathrm{B} - m_\mathrm{A} = \qty{20.17}{g} - \frac{\qty{20.04}{g} + \qty{20.10}{g}}{2} = \qty{0.10}{g}. $$
Riêng hai số hiện đầu đã cho 0,13 g, tức là dư 30 phần trăm. Mỗi lần cân, số không đi $g = 0{,}06/2 = 0{,}03$ g.
:::

Công thức đòi hai điều. Độ trôi phải đều, và ba lần cân phải cách đều nhau về thời gian. Nếu bạn uống một tách trà giữa lần thứ hai và lần thứ ba thì điểm giữa không còn ở giữa nữa.

## Ba tuần với một quả cầu thuỷ tinh {#sec:tru-globe}

Lord Rayleigh không làm nhanh như thế được. Mùa thu năm 1892, ông nạp không khí vào quả cầu của mình để tìm khối lượng của nó, khoảng 2,4 g, và ông muốn biết đến một phần mười miligam. Ông cân quả cầu khi không có không khí rồi khi có không khí, và giữa hai lần cân là một ngày hoặc hơn. Trong thời gian ấy, số không của cân có thể đi đâu cũng được.

Vậy ông cân quả cầu rỗng, đầy, rỗng, đầy, suốt ba tuần [@rayleigh1893]. Ở @fig:tru-globe-walks bạn thấy cả hai dãy lần cân. Các quả cân nằm cùng phía với quả cầu, nên quả cầu rỗng cần nhiều quả cân hơn quả cầu đầy.

::: figure fig:tru-globe-walks {fig=f3-04-globe-walks width=1}
Số quả cân mà Rayleigh phải thêm vào bên quả cầu năm 1892, tính bằng miligam trên một giá trị cố định: 2,9080 g cho quả cầu rỗng và 0,5320 g cho quả cầu đầy. Giữa ngày 4 và ngày 7 tháng 10, khoá của quả cầu được bôi mỡ mới. Số liệu: [@rayleigh1893].
:::

Nếu không có gì thay đổi, các chấm nâu sẽ nằm trên một đường ngang. Chúng đi lên đi xuống đến 0,7 mg, và sau ngày 4 tháng 10 chúng nhảy hơn một miligam. Giữa lúc ấy, khoá của quả cầu được bôi mỡ mới. Nhưng hãy nhìn các chấm xanh. Chúng cũng nhảy. Thay đổi ấy có trong các lần cân rỗng và cả trong các lần cân đầy, nên nó biến mất khỏi hiệu.

Rayleigh so mỗi lần quả cầu đầy với trung bình của lần cân rỗng ngay trước và lần cân rỗng ngay sau. Đó là A, B, A. Cách này giúp được bao nhiêu? Với bảng số của ông, ta thử được những cách rẻ hơn. Người vội vàng sẽ cân quả cầu rỗng một lần, lúc bắt đầu, rồi dùng con số ấy suốt ba tuần. @fig:tru-globe-three-ways cho thấy kết quả.

::: figure fig:tru-globe-three-ways {fig=f3-04-globe-three-ways width=0.9}
Khối lượng của không khí trong quả cầu, tính theo ba cách từ cùng một bảng số. Mỗi chấm là một lần nạp khí. Số liệu: [@rayleigh1893].
:::

Với một lần cân rỗng duy nhất, bảy kết quả phân tán 0,81 mg. Với lần cân rỗng cuối cùng trước mỗi lần nạp, độ phân tán là 0,33 mg, và với cả hai hàng xóm thì chỉ còn 0,16 mg. Vẫn cái cân ấy, vẫn quả cầu ấy và vẫn đôi tay ấy. Độ phân tán nhỏ đi năm lần là nhờ thứ tự của công việc.

Có hai chi tiết đáng xem. Sau lần nạp cuối cùng, ngày 15 tháng 10, ông không có lần cân quả cầu rỗng nào nữa, và ông nói rõ điều đó. Còn trong bài báo năm 1894, một lần nạp, ngày 1 tháng 1, nổi lên vì nặng quá. Ông giải thích được một phần: lại thiếu lần cân rỗng ở phía sau [@rayleigh1894].

## Trộn thứ tự {#sec:tru-mix}

A, B, A dùng tốt cho hai vật. Còn nếu bạn có tám mẫu, bốn mẫu loại A và bốn mẫu loại B, và một cái máy cứ mỗi lần đo lại nhích lên 0,2 mg? Thứ tự tiện tay là AAAABBBB. Khi ấy mọi mẫu B đều đến muộn, và B trông nặng hơn 0,8 mg dù A và B như nhau.

Hãy đổi loại liên tục, ABABABAB, và chỉ còn 0,2 mg, vì mẫu B nào cũng vẫn đến sau mẫu A của nó một chỗ. Bây giờ đảo cặp thứ hai và cặp thứ ba: ABBABAAB. Bốn mẫu A đứng ở các chỗ 1, 4, 6 và 7, bốn mẫu B đứng ở các chỗ 2, 3, 5 và 8. Cả hai nhóm chỗ đều có tổng là 18. Vậy một độ trôi đều cho hai loại phần như nhau, và không còn lại gì (@fig:tru-order-mixed).

::: figure fig:tru-order-mixed {fig=f3-04-order-mixed width=1}
Tám lần đo trong khi số không tăng lên cùng một bước mỗi lần. Cầu thang là sai số của từng lần đo. Bên phải là hiệu giả giữa hai trung bình của B và A.
:::

Nhưng ai bảo bạn là độ trôi đều? Có thể căn phòng lạnh buổi sáng, ấm buổi trưa rồi lại lạnh buổi tối. Một cách sắp khéo léo chống được độ trôi mà bạn đã nghĩ đến khi sắp. Để chống mọi độ trôi khác, có một cách đơn giản. Hãy viết tên các mẫu lên những tấm thẻ, xáo thẻ, rồi làm theo thứ tự hiện ra. Đó gọi là [ngẫu nhiên hoá]{.idx}.

Sau đó độ trôi vẫn còn. Nhưng giờ nó rơi vào A và B không theo kế hoạch nào, nên không còn đẩy riêng một bên lên nữa. Nó đã đổi từ độ chệch thành độ phân tán. Mà độ phân tán là kẻ địch dễ chịu hơn: bạn thấy nó trong các số đọc, và nó nhỏ đi khi bạn lặp lại công việc.

::: check chk:the-order-of-the-work
1. Có người đưa bạn mười số đọc, sắp từ nhỏ nhất đến lớn nhất. Câu hỏi nào của mục này bạn không còn hỏi được nữa?
2. Tám hũ mật ong đậy kín được cân trong hai ngày. Ngày thứ hai, bảy hũ nhẹ hơn và một hũ nặng hơn. Như thế đã đủ để nói là có gì đó thay đổi chưa?
3. Cân hiện 5,012 g với A, 5,030 g với B và 5,008 g với A. B nặng hơn bao nhiêu, và số không đi về hướng nào?
4. Bạn so sánh hai hãng khăn giấy, mỗi hãng năm tờ, và bạn có một ca nước cứ ấm dần lên trong buổi chiều. Bạn thử mười tờ ấy theo thứ tự nào?
:::
