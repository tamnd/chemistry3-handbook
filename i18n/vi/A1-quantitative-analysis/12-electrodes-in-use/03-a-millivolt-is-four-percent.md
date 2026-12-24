---
title: Một milivôn là bốn phần trăm
source: content/A1-quantitative-analysis/12-electrodes-in-use/03-a-millivolt-is-four-percent.md
source_hash: 44be70ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vôn kế rẻ tiền đọc một cục pin 1,5 V đến một milivôn. Như thế tốt hơn một phần mười phần trăm, và ta gọi đó là chính xác. Một milivôn chính xác đến đâu khi nó đến từ một điện cực?

## Logarit cho và lấy {#sec:elc-one-millivolt}

Điện áp đi theo logarit của hoạt độ. Đó là một món quà: cái que đọc một acid mạnh và một base yếu trên cùng một thang nhỏ, và các con số không bao giờ dài ra. Nhưng món quà có giá của nó, và bạn trả trên đường về.

::: figure fig:elc-log-stretches {fig=a1-12-log-stretches width=1}
Những bước bằng nhau tính bằng milivôn, và chúng là gì khi tính bằng nồng độ. Phía trên, một thang tính bằng mV. Phía dưới, chính các vạch ấy trên một thang nồng độ. Các bước lớn dần, và mỗi bước lớn hơn bước trước cùng một *số lần*.
:::

Trên đường về từ điện áp đến nồng độ, bạn phải nâng số mười lên một luỹ thừa (@fig:elc-log-stretches). Một bước nhỏ của điện áp trở thành một *số lần* của nồng độ. Số lần ấy ở đâu cũng như nhau, trong dung dịch loãng cũng như trong dung dịch đặc.

::: example ex:elc-one-millivolt (Một milivôn đáng giá bao nhiêu)
Số chỉ của một điện cực hoàn hảo ở 25 °C sai 1,0 mV. Hoạt độ sai bao nhiêu?

*Một điện tích:* $10^{1{,}0/59{,}16} = 1{,}040$, tức là 4,0 phần trăm.

*Hai điện tích:* độ dốc chỉ còn 29,58 mV. $10^{1{,}0/29{,}58} = 1{,}081$, tức là 8,1 phần trăm.
:::

Một quy tắc để tính nhẩm: *bốn phần trăm cho mỗi milivôn và mỗi điện tích*. Nó tốt cho đến hai hoặc ba milivôn. Với sai số lớn hơn, hãy dùng luỹ thừa (@fig:elc-percent). Tính theo đơn vị pH thì 0,01 là 2,3 phần trăm; 0,02 là 4,7 phần trăm; 0,05 là 12 phần trăm và 0,1 là 26 phần trăm.

::: figure fig:elc-percent {fig=a1-12-millivolt-to-percent width=0.98}
Sai số của hoạt độ theo sai số của điện áp, cho các ion có một và có hai điện tích ở 25 °C. Cả hai trục đều chia theo luỹ thừa của mười. Các chấm ở 0,1; 1 và 5 mV.
:::

Trong một phép đo thật, sai số lớn đến đâu? Cùng một cái que trong cùng một cốc lặp lại được đến chừng 0,1 mV vào một ngày tốt trời. Đó là 0,4 phần trăm. Nhưng bạn so sánh hai cốc, dung dịch đệm và mẫu, và ở cái nút của điện cực so sánh, mỗi cốc tạo ra điện áp nhỏ của riêng nó. David Harvey cho con số ±1 mV cho phép so sánh này, trong trường hợp tốt nhất [@harveyacpotentiometry2026]. Vậy 4 phần trăm là một kết quả tốt, và một burette với một điểm cuối rõ ràng thì tốt hơn gấp mười.

Thế thì vì sao người ta vẫn dùng điện cực? Vì nhiều câu hỏi không cần tốt hơn. "Con sông này có chua không?" "Sữa đã hỏng chưa?" Khoảng pH từ 4 đến 9 là 100 000 lần về lượng acid. So với thế, 5 phần trăm chẳng là gì. Khi câu hỏi cần một phần trăm hoặc ít hơn, hãy dùng điện cực theo một cách khác: để tìm một *điểm cuối*. Ở đó điện áp không cần phải đúng. Nó chỉ cần nhảy lên (Chương 5), hoặc nằm trên một đường thẳng (@sec:elc-gran).

## Nó đếm những ion hăm hở {#sec:elc-activity}

Đây là một thí nghiệm trên giấy. Hai cái cốc, mỗi cốc có calcium chloride 1,00 mmol/L. Trong cốc thứ hai còn có thêm muối ăn 0,10 mol/L. Một điện cực calcium đứng trong cốc này rồi đứng trong cốc kia. Bạn chờ đợi điều gì?

::: figure fig:elc-activity {fig=a1-12-activity-not-amount width=0.98}
Một điện cực calcium trong cùng một lượng calcium, trong nước và trong nước muối. Điện áp được tính từ mức ứng với hoạt độ bằng 1. Được tính ra bằng quy tắc Davies.
:::

Lượng calcium như nhau, mà điện áp giảm 9,7 mV (@fig:elc-activity). Trong cốc thứ nhất, lực ion là 0,003 mol/L, và $\gamma = 0{,}787$. Trong cốc thứ hai, nó là 0,103 mol/L, và $\gamma = 0{,}370$ (@eq:act-davies). Điện cực thấy các hoạt độ, $0{,}79 \times 10^{-3}$ và $0{,}37 \times 10^{-3}$. Ai lấy cốc thứ nhất làm chuẩn và cốc thứ hai làm mẫu thì tìm được 0,47 mmol/L. Điện cực không làm gì sai. Câu hỏi đã được đặt không khéo.

Có một cách chữa, và Chương 6 đã hứa với bạn điều đó. Bạn không cần biết $\gamma$. Bạn chỉ cần làm cho nó *như nhau* trong mọi cốc. Hãy cho vào mỗi dung dịch chuẩn và mỗi mẫu thật nhiều một thứ muối ngồi không, nhiều đến mức muối của chính mẫu không còn đáng kể. Khi đó hoạt độ là một phần cố định của nồng độ, ở đâu cũng cùng một phần, và nó nhập vào điểm 0 của đường thẳng. Từ đó trở đi, đường thẳng cho nồng độ.

Thứ muối ấy không được làm gì? Nó không được mang theo chính ion cần đo, nó không được bắt lấy ion ấy, và nó không được là đối thủ ở điện cực. Các phòng thí nghiệm mua được một hỗn hợp như thế cho fluoride. Nó giữ lực ion, nó giữ pH, và nó giữ lại sắt và nhôm, những thứ sẽ giấu fluoride đi. Bạn gặp nó ở @sec:elc-fluoride.

## Con số đi dạo {#sec:elc-drift}

Bạn hiệu chuẩn lúc chín giờ, và lúc mười giờ cùng dung dịch đệm ấy chỉ 6,93 thay vì 6,86. Không ai chạm vào thứ gì. Thuỷ tinh ấm lên một chút, một ít potassium chloride rỉ ra ngoài, protein từ sữa bám lên lớp da. Đường thẳng đã dịch đi. Cuộc đi chậm chạp này được gọi là [sự trôi]{.idx}.

::: figure fig:elc-drift {fig=a1-12-drift-in-an-hour width=0.98}
Một giờ với một cái que. Các chấm lớn là số chỉ của cùng một dung dịch đệm lúc đầu và lúc cuối. Các chấm nhỏ là các mẫu như đã đọc, và các dấu chéo là giá trị đã hiệu chỉnh. Các con số do chúng tôi đặt ra.
:::

Bạn không thấy được sự trôi trong mẫu, vì bạn không biết mẫu. Bạn thấy nó trong dung dịch đệm. Vì thế hãy đo lại dung dịch đệm lúc cuối, và trong một dãy đo dài thì cả ở giữa (@fig:elc-drift). Khi dung dịch đệm trở về trong mức bạn cần, chẳng hạn 0,02, thì mọi thứ ở giữa hai lần ấy đều tốt. Khi không, bạn có thể chia phần chênh lệch ra theo thời gian. Sau 20 trong 60 phút, một phần ba của 0,07 đã đến, nên bạn bớt đi 0,02. Làm thế là giả sử cái que đi đều bước, mà chẳng ai hứa điều ấy. Nếu sự trôi lớn, hãy làm lại cả dãy.

Thói quen này còn dùng được rộng hơn nhiều. Chương 14 dựng cả một hệ thống từ nó.

## Trên bàn {#sec:elc-on-the-table}

Giữa quả cầu thuỷ tinh và cái hộp có một sợi dây gần như không mang dòng điện nào. Một sợi dây như thế là một cái ăng-ten. Một bàn tay ở gần dây cáp, một cái đèn, một động cơ hay một ống tay áo nylon làm các điện tích chạy qua chạy lại, và khi trên đường có một trăm megaôm thì chỉ vài điện tích cũng đã là mấy milivôn (@fig:elc-table).

::: figure fig:elc-table {fig=a1-12-cable-near-the-lamp width=1}
Cái gì quấy rầy một số chỉ ở trên bàn, và cái gì giúp được. Hình vẽ.
:::

Cái gì giúp được? Dây cáp có một tấm lưới kim loại bọc quanh. Hãy để nó ngắn và nằm yên, xa dây điện của đèn. Quả cầu phải ướt ở bên ngoài, đến tận phía trên cái nút, và không bao giờ khô trong ngăn kéo: lớp da trương nước chính là phần làm việc. Hãy tráng que giữa hai cốc và chạm nhẹ cho giọt cuối rơi ra. Đừng chà nó, vì chà xát mang điện tích đến. Hãy khuấy nhẹ, và lần nào cũng khuấy như nhau, vì cái nút cảm thấy dòng chảy. Và hãy chờ cho đến khi con số đứng yên. Trong dung dịch loãng, việc này có thể mất vài phút.

Vậy một máy đo hứa được điều gì? Ô cửa có hai chữ số sau dấu phẩy, hoặc ba. Yung Chi Wu và các đồng nghiệp viết rằng một máy đo có thể được đọc đến 0,001, và ý nghĩa của con số thì kém chắc chắn hơn thế nhiều. Với mưa acid và với các chất lỏng của cơ thể, họ dẫn những báo cáo nói rằng sai số thường lớn đến 0,5, và họ quy lỗi cho cái nút [@wu1988]. Vì vậy, hãy chỉ viết pH với hai chữ số thập phân khi bạn đã hiệu chuẩn bằng hai dung dịch đệm ở hai bên mẫu, ở nhiệt độ của mẫu, và khi một dung dịch đệm đo lúc cuối cho kết quả đúng.

::: check chk:elc-how-sure
Hãy dùng @fig:elc-check-sure.

1. Máy của bạn lặp lại được đến 0,02 đơn vị. Đó là bao nhiêu phần trăm của lượng acid?
2. Một câu hỏi cần lượng acid đến 10 phần trăm. Bạn phải biết pH tốt đến đâu?
3. Một điện cực calcium sai 1 mV. Hãy đọc sai số tính bằng phần trăm. Vì sao nó không phải là sai số của một điện cực pH?
4. Một người bạn đo được pH 7,00 và pH 5,00 rồi nói: "Con số thứ hai được biết rõ hơn, vì nó nhỏ hơn." Bạn nói gì?
:::

::: figure fig:elc-check-sure {fig=a1-12-check-how-sure width=0.98}
Dùng cho phần kiểm tra. Sai số của hoạt độ tính bằng phần trăm, theo sai số của pH (phía dưới) và của điện áp (phía trên), cho các ion có một và có hai điện tích.
:::
