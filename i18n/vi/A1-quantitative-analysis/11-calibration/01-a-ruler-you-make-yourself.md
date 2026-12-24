---
title: Một cái thước do bạn tự làm
source: content/A1-quantitative-analysis/11-calibration/01-a-ruler-you-make-yourself.md
source_hash: 74622fa6
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái thước mua ở cửa hàng đã có sẵn vạch. Một cái máy đo thì không có vạch nào. Nó nói 0,231, và nếu bạn hỏi "0,231 của cái gì?" thì nó không có câu trả lời. Vậy bạn cho nó xem vài cái cốc mà bạn biết lượng chất bên trong, và ghi lại nó nói gì với mỗi cốc. Từ đó trở đi bạn đọc được những chỗ nằm giữa các vạch.

## Năm cốc, và một cốc không có gì {#sec:cal-five-and-blank}

Chương này có một ví dụ đi suốt từ đầu đến cuối. Đó là một chất màu vàng trong nước, đo trong một cuvette 1 cm. Các con số do chúng tôi đặt ra, nhưng chúng có cỡ mà một cái máy tốt ở trường phổ thông hay đại học cho.

Bạn hoà tan một lượng đã cân của chất màu tinh khiết và pha loãng nó thành năm cốc có 2, 4, 6, 8 và 10 mg/L. Đó là các *mẫu chuẩn*. Rồi bạn làm cốc thứ sáu có mọi thứ mà các cốc kia có, cùng thứ nước ấy, cùng số giọt dung dịch đệm ấy, và không có chất màu. Đó là *mẫu trắng*. Bạn đo cả sáu cốc (@fig:cal-five-standards):

| $c$, mg/L | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --: | --: | --: | --: | --: | --: |
| $A$ | 0,001 | 0,102 | 0,199 | 0,302 | 0,401 | 0,501 |

::: figure fig:cal-five-standards {fig=a1-11-five-standards-and-a-blank width=1}
Sáu cốc của lần hiệu chuẩn và mẫu. Mẫu phải nằm giữa các mẫu chuẩn chứ không nằm ở đầu hàng.
:::

@fig:cal-three-views cho thấy vì sao việc này có thể thành công: mỗi phân tử chất màu lấy đi phần ánh sáng của nó, dù bên cạnh nó là ai. Đó là một lời hứa về các phân tử, và sáu cái cốc là phép thử cho lời hứa ấy.

::: figure fig:cal-three-views {fig=a1-11-three-views-standards width=1}
Cùng một việc theo ba cách nhìn. Nhiều chất màu hơn thì cốc tối hơn, có nhiều phân tử hơn đứng chắn ánh sáng, và con số tăng lên từng bước đều nhau.
:::

::: definition def:cal-calibration-line (Đường chuẩn) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Đường chuẩn** là đường thẳng, hoặc đường cong, cho biết tín hiệu của một cái máy ở mỗi nồng độ của một chất. Người ta tìm nó từ các mẫu chuẩn, tức là từ những mẫu đã biết nồng độ. Nếu nó thẳng thì
$$ A = A_0 + B\,c . $$ {#eq:cal-line}
*Độ dốc* $B$ cho biết một đơn vị nồng độ cho bao nhiêu tín hiệu. Hằng số $A_0$ là tín hiệu của một mẫu không có gì bên trong.
:::

Đường tốt nhất qua sáu điểm có $B = 0{,}0500$ L/mg và $A_0 = 0{,}0010$, và các điểm phân tán quanh nó với $s = 0{,}0012$. Một mẫu có $A = 0{,}231$ thì có
$$ c = \frac{\qty{0.231}{} - \qty{0.001}{}}{\qty{0.0500}{}\ \mathrm{L/mg}} = \qty{4.60}{}\ \mathrm{mg/L} . $$

Mẫu trắng có xứng đáng có một chỗ trong bảng không? Thật dễ nói "không có chất màu thì không có tín hiệu" rồi đóng đinh đường thẳng vào số 0. Nhưng cái cốc không có gì cũng là một cái cốc như những cốc khác. Cuvette của nó có một vết xước, dung dịch đệm của nó có một chút màu, và số chỉ của nó cũng phân tán. Vậy mẫu trắng là một *điểm* của lần hiệu chuẩn chứ không phải một định luật. Nếu ai đó bắt đường thẳng đi qua số 0 trong khi cốc trống cho 0,020 thì các mẫu loãng phải trả giá. Một trong các bài tập cho thấy giá ấy là bao nhiêu (@exr:cal-find-the-lie).

## Theo thứ tự nào? {#sec:cal-order}

Bạn có sáu cốc trên bàn. Đo chúng từ cốc loãng đến cốc đậm thì thật tự nhiên. Làm thế cuvette cũng sạch hơn. Và đó là một cái bẫy.

Cứ cho là đèn của máy nóng dần lên, và mỗi số chỉ cao hơn số trước 0,002. Ta lấy sáu cốc hoàn hảo, không có sai số nào khác. Đo theo thứ tự 0, 2, 4, 6, 8, 10 thì chúng cho các điểm của một đường thẳng có độ dốc 0,051. Đường thẳng quá dốc 2 phần trăm, và *không điểm nào nằm lệch khỏi nó*. Sự trôi và chất màu cùng tăng với nhau, và không ai tách được chúng ra.

Đo cũng những cốc ấy theo thứ tự 6, 0, 10, 4, 2, 8. Bây giờ độ dốc là 0,0501, chỉ sai 0,3 phần trăm. Các điểm phân tán với 0,0041, hơn ba lần con số 0,0012 của bộ thật. Đó là tin tốt. Sự trôi không còn giả làm chất màu được nữa. Nó lộ ra thành một đám lộn xộn, và một đám lộn xộn thì làm bạn phải hỏi (@fig:cal-order).

::: figure fig:cal-order {fig=a1-11-order-by-chance width=1}
Một sự trôi 0,002 cho mỗi lần đo. Bên trái, các cốc được đo theo thứ tự từ loãng đến đậm. Bên phải, theo một thứ tự xáo trộn. Phía trên là đường thẳng, phía dưới là phần còn lại của mỗi điểm. Được tính ra.
:::

Cơ quan mà bạn sẽ gặp số liệu ở mục sau cũng nói như thế về thí nghiệm của chính họ. Các tải được đặt lên theo thứ tự tăng dần, vì vậy khó thấy được có sự trôi hay không [@nistloadcell2012]. Hãy xáo thứ tự. Hãy rút nó bằng một con xúc xắc hoặc bằng những lá bài, chứ đừng theo cảm giác. Và sau cốc cuối cùng, hãy đo lại cốc đầu tiên.

## Một chai hay một cầu thang {#sec:cal-dilution}

Có hai cách làm năm cốc ấy. Theo cách thứ nhất, mỗi cốc nhận phần của riêng nó từ một dung dịch gốc đậm. Theo cách thứ hai, bạn đi xuống một cầu thang: một nửa cốc thứ nhất thành cốc thứ hai, một nửa cốc thứ hai thành cốc thứ ba. @fig:cal-dilution cho thấy cả hai.

::: figure fig:cal-dilution {fig=a1-11-one-big-dilution-or-many width=1}
Hai cách pha loãng một dung dịch gốc. Một sai số ở bước màu đỏ đến một cốc ở bên trái, và đến mọi cốc phía dưới nó ở bên phải.
:::

Trên cầu thang, mỗi bước có sai số nhỏ của riêng nó, và mỗi cốc thừa hưởng sai số của mọi bước phía trên. Nếu một bước tốt đến 0,5 phần trăm thì cốc thứ năm tốt đến $\sqrt{5} \times 0{,}5 = 1{,}1$ phần trăm. Khi mỗi cốc nhận phần riêng của nó thì cốc nào cũng có 0,5 phần trăm. Vậy khi có thể thì hãy lấy các phần từ một dung dịch gốc. Hãy dùng cầu thang khi bạn phải đi xuống một nghìn lần, vì không ai lấy được một phần nghìn cốc bằng một pipette tốt trong một bước.

Có một sai số giống nhau ở cả hai cách, và đó là sai số tệ nhất. Nếu chính dung dịch gốc đậm hơn 3 phần trăm thì mọi cốc đều đậm hơn 3 phần trăm. Các điểm vẫn nằm trên một đường thẳng hoàn hảo, và trên tờ giấy không có gì mách cho bạn. Chỉ có một cách chống lại nó: một dung dịch gốc thứ hai, cân vào một ngày khác hoặc do một người khác, và một cốc của nó đứng lẫn trong các cốc kia. Nếu cốc này không nằm trên đường thẳng thì một trong hai dung dịch gốc sai.

::: check chk:cal-drift
1. Một sự trôi làm mỗi số chỉ *thấp hơn* số trước 0,002. Các cốc được đo từ loãng đến đậm. Độ dốc quá lớn hay quá nhỏ? Còn nếu đo từ đậm đến loãng thì sao?
2. Một người bạn lấy pipette không chuẩn cho cốc 6 mg/L. Đường thẳng thay đổi thế nào, và bạn có thấy được không?
3. Cái cân cho mọi khối lượng cao hơn 1 phần trăm. Bạn có thấy được điều đó ở các điểm không?
:::

## Đặt các cốc ở đâu {#sec:cal-where}

Tập F3 đã cho độ không đảm bảo đo của một giá trị đọc ngược (F3, @sec:fit-read-back). Với các chữ của chương này thì nó là
$$ u(c) = \frac{s}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(c - \bar{c})^2}{S_{cc}}} . $$ {#eq:cal-read-back}
Ở đây $N$ là số điểm trên đường thẳng, $M$ là số lần đo mẫu, $\bar{c}$ là nồng độ trung bình của các mẫu chuẩn, và $S_{cc} = \sum_i (c_i - \bar{c})^2$ nói các mẫu chuẩn trải ra rộng đến đâu. Bạn chọn ba trong số các đại lượng này trước khi làm cốc đầu tiên, và @fig:cal-place cho thấy lựa chọn của bạn làm gì.

::: figure fig:cal-place {fig=a1-11-place-the-points interactive=place-the-points width=1}
Sáu cốc giữa cốc loãng nhất và cốc đậm nhất, và dải trong đó một mẫu được đọc ngược. Độ phân tán lớn gấp mười lần trong ví dụ, để bạn nhìn thấy được. Trên bản in bạn thấy hai kế hoạch. Trên bản mạng bạn dời hai đầu và dời mẫu.
:::

Từ đó rút ra ba điều.

- *Mẫu phải nằm giữa các mẫu chuẩn.* Ở 4,60 mg/L, đo một lần, $u(c) = 0{,}026$ mg/L. Ở 10 mg/L nó là 0,030, và ở 20 mg/L, xa gấp đôi cốc cuối cùng, nó là 0,050.
- *Một khoảng rộng giữ đường thẳng chắc hơn một khoảng hẹp.* Độ trải $S_{cc}$ nằm ở mẫu số.
- *Công thức tin bạn.* Nó tin rằng đường thẳng cứ thẳng mãi. Vì vậy đi quá cốc cuối cùng thì tệ hơn nhiều so với những gì con số 0,050 nói. Nếu đường thật cong đi sau 10 mg/L thì công thức không biết gì về điều đó (@fig:cal-bracket).

::: figure fig:cal-bracket {fig=a1-11-bracket-not-reach width=1}
Hai mẫu trên một đường thẳng. Mẫu nằm giữa các cốc thì an toàn. Với mẫu kia thì chưa ai thử đường thẳng, và ở đây đường cong thật đã rời khỏi nó. Được tính ra.
:::

Bạn làm gì với một mẫu quá đậm? Bạn pha loãng nó, với một hệ số mà bạn biết, cho đến khi nó nằm giữa các cốc. Rồi bạn nhân kết quả với hệ số ấy.

Bao nhiêu cốc? Với một phương pháp mới, bản hướng dẫn cho dược phẩm đòi ít nhất năm nồng độ trải trên cả khoảng [@fdaq2r22024]. Nếu đường là thẳng thì hai cốc cũng đủ cho độ dốc, nhưng hai điểm thì lúc nào cũng nằm trên một đường thẳng. Mọi cốc ngoài hai cốc ấy có một việc duy nhất: cho đường thẳng một cơ hội để hỏng. Vậy hãy trải chúng đều ra khi bạn còn đang hỏi nó có thẳng không. Khi đã biết là thẳng, hãy đặt nhiều cốc hơn ở hai đầu (F3, @sec:fit-ends-hide).

::: check chk:cal-plans
@fig:cal-check-plans cho thấy ba kế hoạch cho cùng một công việc. Mẫu sẽ có khoảng 6 mg/L, và chưa ai biết đường có thẳng hay không.

1. Bạn chọn kế hoạch nào, và hai kế hoạch kia sai ở đâu?
2. Với kế hoạch nào thì bạn sẽ không bao giờ nhận ra một chỗ cong?
3. Bạn thêm gì vào kế hoạch tốt nhất nếu còn thời gian cho hai lần đo nữa?
:::

::: figure fig:cal-check-plans {fig=a1-11-check-plan-the-points width=1}
Dùng cho phần kiểm tra. Ba kế hoạch, mỗi kế hoạch sáu lần đo. Thanh xám là chỗ mà người ta chờ mẫu nằm vào.
:::

Bây giờ bạn đã có một cái thước. Nó có thẳng không?
