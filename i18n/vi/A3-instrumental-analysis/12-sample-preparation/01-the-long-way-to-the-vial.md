---
title: Đường dài đến lọ nhỏ
source: content/A3-instrumental-analysis/12-sample-preparation/01-the-long-way-to-the-vial.md
source_hash: 1b9524cc
translator: agent:vi-2026-12
reviewed_by: ""
---

## Từ 25 kilôgam đến một phần trăm mililít {#sec:pre-the-way}

Bao trà nặng 25 kg. Máy đo lấy 10 micrôlít, tức là chưa đến một giọt. Giữa hai đầu ấy là một con đường qua nhiều bàn tay (@fig:pre-the-way). Hãy lấy ngón tay đi theo nó một lần.

::: figure fig:pre-the-way {fig=a3-12-field-to-vial width=1}
Con đường của mẫu trà. Các lượng là một mô hình. Mỗi mũi tên là một lựa chọn của ai đó, và phần lớn các lựa chọn được làm trước khi máy đo được bật lên.
:::

Có người lấy 500 g từ trong bao. Một cái cối xay nghiền chỗ ấy thành bột, và một cái thìa lấy 2,0 g bột. Caffeine đi từ bột vào 100 mL nước. Một ít nước này được làm sạch rồi cho vào một cái chai nhỏ có nắp, gọi là *lọ nhỏ*. Một cây kim hút 10 µL từ lọ. Và đến lúc này máy đo mới bắt đầu làm việc.

Máy đã thấy bao nhiêu của bao trà? 10 µL là một phần 10 000 của 100 mL. Vậy nó mang caffeine của 0,2 mg trà. Đó là một phần 125 triệu của bao. Con số trong báo cáo nói về mẩu vụn này. Con số ấy cũng đúng cho cả bao, đó là một lời hứa, và chính các bước trước máy đo phải giữ lời hứa ấy.

::: definition def:pre-sample-preparation (Chuẩn bị mẫu) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Chuẩn bị mẫu** là tất cả những gì người ta làm với mẫu từ lúc lấy mẫu đến lúc máy đo đọc nó: chia nhỏ, nghiền, sấy, hoà tan, làm sạch, làm đặc lên hoặc loãng đi, và cho vào lọ.
:::

Vài bước trong số này bạn đã biết từ các tập khác. A1 cho thấy lấy mẫu thế nào để nó nói thay được cho toàn bộ ([[representative-sample|mẫu đại diện]]), và làm thế nào để đưa một chất rắn vào dung dịch. Ở đây ta hỏi các bước ấy làm gì với *con số*, và bước nào đáng để bạn chăm chút.

## Ba điều không màn hình nào cho thấy {#sec:pre-three-things}

Ở mỗi mũi tên của @fig:pre-the-way có thể xảy ra ba chuyện.

- *Mất đi một ít.* Caffeine ở lại trong lá ướt, trên giấy lọc hoặc trên thành bình. Con số quá thấp.
- *Lọt vào một ít.* Cối xay, nước, cái chai hoặc mẫu trước mang vào một ít chất ấy, hoặc một chất khác trông giống hệt. Con số quá cao.
- *Phần lấy ra không giống toàn bộ.* Trong thìa có nhiều bụi hơn so với trong bao. Con số có thể quá cao hoặc quá thấp, và lần sau lại là một con số khác.

Hai chuyện đầu đẩy về một phía. Đó là [[bias|độ chệch]]. Chuyện thứ ba phần lớn là độ phân tán. Bây giờ hãy hỏi câu hỏi của tập này: *nếu bước ấy diễn ra đúng thì máy sẽ chỉ gì?* Nó sẽ chỉ một con số khác, cũng vững như thế, cũng nhiều chữ số như thế. Không đèn nào nhấp nháy. Một cái máy đo một mẫu đã hỏng thì vẫn đo hoàn hảo.

Vậy mỗi chuyện trong ba chuyện cần một nhân chứng riêng, và nhân chứng phải đi cả con đường cùng với mẫu. Một lượng đã biết, thêm vào từ đầu, cho thấy cái gì mất đi (@def:sep-recovery). Một bình rỗng đi qua mọi bước cho thấy cái gì lọt vào (@sec:pre-blank-goes-along). Còn các lần đo lặp lại bắt đầu từ cái bao, chứ không phải từ lọ nhỏ, cho thấy các phần khác nhau đến mức nào.

## Sai số cộng lại theo bình phương {#sec:pre-squares}

Trở lại với bao trà. Phòng thí nghiệm đã tìm độ phân tán của từng đoạn đường. Lấy mẫu: 5 phần trăm. Chuẩn bị, từ bột đến lọ nhỏ: 2 phần trăm. Máy đo mới: 0,5 phần trăm. Dung dịch chuẩn mà người ta đem so với máy: 0,2 phần trăm. Độ phân tán của kết quả là bao nhiêu?

::: example ex:pre-which-step (Bước nào quyết định?)
Bốn phần không biết gì về nhau, nên các bình phương của chúng cộng lại (@eq:sca-squares-add):

$$ s = \sqrt{5^2 + 2^2 + \qty{0.5}{}^2 + \qty{0.2}{}^2} = \sqrt{\qty{29.29}{}} = \qty{5.41}{} \text{ phần trăm.} $$

Bây giờ trên bàn có ba lời chào hàng, giá như nhau.

1. *Một máy đo hoàn hảo*, không có sai số nào. Khi ấy $s = \sqrt{25 + 4 + 0{,}04} = 5{,}39$ phần trăm.
2. *Một cách chuẩn bị tốt hơn*, sai số còn một nửa. Khi ấy $s = \sqrt{25 + 1 + 0{,}29} = 5{,}13$ phần trăm.
3. *Một cách lấy mẫu tốt hơn*, sai số còn một nửa. Khi ấy $s = \sqrt{6{,}25 + 4 + 0{,}29} = 3{,}25$ phần trăm.

*Có hợp lí không?* Riêng phần lớn nhất đã là 5 phần trăm. Chừng nào phần ấy còn đó thì không gì đưa được tổng xuống dưới 5.
:::

::: figure fig:pre-errors {fig=a3-12-error-of-each-step width=1}
Bốn sai số vẽ thành hình vuông, với cạnh 5, 2, 0,5 và 0,2 phần trăm. Cái cộng lại là *diện tích*. Máy đo là hình vuông nhỏ, còn dung dịch chuẩn thì gần như không thấy. Một mô hình.
:::

Hãy nhìn các diện tích ở @fig:pre-errors. Sai số của máy đo nhỏ hơn sai số lấy mẫu mười lần, và diện tích của nó nhỏ hơn một trăm lần. Cái máy mới đã làm cho một hình vuông nhỏ nhỏ thêm. Vì thế không ai thấy được nó trong bản báo cáo (@fig:pre-offers).

::: figure fig:pre-offers {fig=a3-12-better-instrument-same-report width=1}
Sai số của bản báo cáo trước và sau ba lời chào hàng. Chỉ một trong ba là thấy được mà không cần thước. Một mô hình.
:::

Nhà thống kê William Youden đã rút ra từ đây một quy tắc. Nếu độ phân tán của việc lấy mẫu lớn hơn ba lần độ phân tán của phương pháp thì cải tiến phương pháp là vô ích [@harveyac21]. Bạn có thể thử. Với hai phần 3 và 1, tổng là $\sqrt{9 + 1} = 3{,}16$, và một phương pháp hoàn hảo sẽ đưa nó xuống 3,00. Lợi được 5 phần trăm của sai số, và sẽ không ai nhận ra. Vậy quy tắc cho đồng tiền là: *bắt đầu với phần lớn nhất, và dừng khi nó không còn là phần lớn nhất.*

## Làm sao biết các phần? {#sec:pre-how-to-know}

Không ai đưa sẵn cho bạn bốn con số ấy. Bạn tìm chúng bằng cách đo lặp lại, và cái khéo là bắt đầu lặp lại ở những chỗ khác nhau của con đường.

- *Đọc cùng một lọ mười lần.* Trong độ phân tán chỉ có máy đo.
- *Lấy mười thìa từ cùng một thứ bột,* và đưa mỗi thìa đến một lọ riêng. Bây giờ trong đó có cả việc chuẩn bị và máy đo.
- *Lấy mười túi từ trong bao.* Bây giờ trong đó có tất cả.

::: example ex:pre-three-rows (Ba loạt đo lặp lại)
Ba loạt có độ phân tán 0,5, 2,1 và 5,4 phần trăm. Mỗi phần lớn bao nhiêu?

Loạt thứ hai chứa việc chuẩn bị và máy đo, và bình phương của nó là tổng hai bình phương ấy. Vậy riêng việc chuẩn bị có $\sqrt{2{,}1^2 - 0{,}5^2} = 2{,}04$ phần trăm. Cũng theo cách ấy, việc lấy mẫu có $\sqrt{5{,}4^2 - 2{,}1^2} = 4{,}97$ phần trăm.

*Có hợp lí không?* Cả hai con số chỉ nhỏ hơn con số của loạt mình một chút. Lại là phần lớn nhất quyết định.
:::

Một phòng thí nghiệm đọc một lọ mười lần rồi in ra 0,5 phần trăm thì không nói dối về máy đo. Nhưng người đọc báo cáo muốn biết về cái bao. *Các lần đo lặp lại bắt đầu từ đâu?* là câu nên hỏi trước mọi độ không đảm bảo mà bạn thấy.

Và một lời nhắc. Ba loạt đo chỉ cho thấy độ phân tán. Nếu *lần nào* lá trà cũng giữ lại một phần mười caffeine thì cả ba mươi kết quả đều thấp hơn thật đúng một phần mười ấy, và chúng rất khớp nhau. Đo lặp lại bao nhiêu lần cũng không tìm ra độ chệch. Chỉ một nhân chứng mới tìm ra.

::: check chk:pre-which-step
Ba phòng thí nghiệm đã đo các phần của sai số (@fig:pre-check-step).

1. Mỗi nơi có tiền cho một lần cải tiến, làm một phần giảm còn một nửa. Mỗi nơi nên bỏ tiền vào đâu?
2. Ở một phòng thí nghiệm, hai phần lớn bằng nhau. Nếu chỉ giảm một nửa ở một phần thì được lợi bao nhiêu?
3. Máy đo của nơi nào đủ tốt cho mọi việc của cả năm nay?
:::

::: figure fig:pre-check-step {fig=a3-12-check-which-step width=1}
Dùng cho @chk:pre-which-step. Các phần của sai số ở ba phòng thí nghiệm, tính bằng phần trăm. Một mô hình.
:::

Vậy câu trả lời cho câu hỏi mở đầu là thế này. Năm phần trăm ấy là cái bao. Sang năm phòng thí nghiệm có thể giảm nó còn một nửa, và không cần máy đo nào cho việc ấy. Cần một cái cối xay, một mặt sàn sạch và một kế hoạch tốt hơn cho cái thìa.
