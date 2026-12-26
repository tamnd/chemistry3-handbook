---
title: Thêm vào rồi đọc ngược
source: content/A1-quantitative-analysis/11-calibration/05-add-and-read-backwards.md
source_hash: d3090862
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một món súp, bạn không biết trong đó có gì, và không có món súp thứ hai nào không có chất màu. Cái thước làm trong nước thì không vừa. Vậy hãy để món súp tự làm ra cái thước của nó.

## Món súp là cái thước của chính nó {#sec:cal-additions}

Hãy lấy năm phần súp bằng nhau. Phần thứ nhất để nguyên như thế. Vào các phần kia bạn thêm 1, 2, 3 và 4 mg/L chất màu, rồi bạn làm đầy cả năm đến cùng một thể tích. Bây giờ cốc nào cũng có cùng một món súp, vì thế có cùng một bạn cặp, và mỗi phân tử chất màu bị làm yếu đi theo cùng một cách. Bạn đo chúng:

| Thêm vào, mg/L | 0 | 1 | 2 | 3 | 4 |
| --- | --: | --: | --: | --: | --: |
| Tín hiệu | 0,080 | 0,120 | 0,160 | 0,200 | 0,240 |

Thêm một miligam trong một lít thì được thêm 0,040. Đó là độ dốc *trong món súp này*, và không ai phải nói cho bạn biết nó. Cốc thứ nhất cho 0,080 khi chưa thêm gì. Vậy trong nó phải có sẵn bao nhiêu chất màu? Bằng lượng cho 0,080 với độ dốc này, tức là 2,0 mg/L.

Trên giấy thì trông còn đẹp hơn. Hãy vẽ đường thẳng và cho nó chạy tiếp về bên trái, xuống đến chỗ mà tín hiệu sẽ bằng 0 (@fig:cal-run-back). Nó gặp trục tại $-2{,}0$. Bạn sẽ phải lấy đi 2,0 mg/L thì mới không còn gì.

::: figure fig:cal-run-back {fig=a1-11-run-back-to-zero width=1}
Phương pháp thêm chuẩn. Đường thẳng qua năm cốc chạy ngược về trục. Khoảng cách từ số 0 đến chỗ cắt là lượng đã có sẵn lúc đầu.
:::

::: definition def:cal-standard-addition (Phương pháp thêm chuẩn) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Một lần thêm chuẩn** là một lượng đã biết của chất mà bạn đo, được cho vào một phần của chính mẫu. Trong *phương pháp thêm chuẩn*, nhiều phần nhận những lượng thêm khác nhau, và đường thẳng qua các tín hiệu của chúng cho cả độ dốc trong nền mẫu này lẫn lượng chất có trong mẫu.
:::

Vì sao kết quả đúng, dù súp làm tín hiệu yếu đi? Không phải vì những lần thêm sửa chữa điều gì. Súp vẫn cứ làm tín hiệu yếu đi. Mẹo là ở chỗ nó làm yếu chất màu mới thêm và chất màu cũ với cùng một hệ số, và hệ số ấy tự mất đi.

::: law law:cal-additions-meet-the-axis (Các lần thêm gặp trục ở đúng lượng chất) {evidence=lab:cal-the-blue-unknown}
Một mẫu có nồng độ $c_0$ của một chất. Tín hiệu tỉ lệ với nồng độ tổng cộng, với một độ dốc $k$ như nhau ở mọi phần. Khi ấy đường thẳng của tín hiệu theo nồng độ thêm vào $x$ gặp trục tại $x = -c_0$, dù $k$ là bao nhiêu.
:::

::: derivation der:cal-crossing (Vì sao độ dốc không quan trọng)
1. Một phần đã được thêm $x$ có tất cả là $c_0 + x$. Tín hiệu của nó là $S = k\,(c_0 + x)$.
2. Đó là một đường thẳng theo $x$, có độ dốc $k$ và độ cao $k c_0$ tại $x = 0$.
3. Nó bằng 0 khi $k\,(c_0 + x) = 0$. Vì $k$ khác 0 nên $x = -c_0$.
:::

::: lean der:cal-crossing
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng đường thẳng cắt trục tại $-c_0$ và không cắt ở chỗ nào khác, với mọi độ dốc $k$ khác không. Nó cũng kiểm tra rằng hai phần mẫu có lượng thêm khác nhau là đủ: hai tín hiệu của chúng cho ra $c_0$, và không cần biết $k$. Việc tín hiệu tỉ lệ với nồng độ tổng, với cùng một $k$ trong mọi phần mẫu, thì đưa vào làm giả thiết. Chỉ thí nghiệm của bạn mới kiểm tra được điều đó.
:::

@fig:cal-additions-slider cho bạn thấy điều đó. Bạn làm món súp đặc hơn, đường thẳng ngày càng thoải, và chỗ cắt không nhúc nhích.

::: figure fig:cal-additions-slider {fig=a1-11-additions-slider interactive=additions-slider width=1}
Ba món súp có cùng 2,0 mg/L chất màu. Mỗi món làm tín hiệu yếu đi một cách khác, và mọi đường thẳng gặp nhau ở một điểm. Trên bản mạng bạn thay đổi món súp bằng một thanh trượt.
:::

::: example ex:cal-additions (Món súp, có kèm thanh)
Đường tốt nhất qua năm điểm có độ dốc 0,040 L/mg và độ cao 0,080. Các điểm của máy này phân tán với 0,0012. Kết quả là bao nhiêu, và nó tốt đến đâu?

*Giá trị.* $c_0 = 0{,}080/0{,}040 = 2{,}00$ mg/L. Đường thẳng của nước đã nói 1,60.

*Thanh.* Ta đọc ngược ở độ cao 0, và không ai đo độ cao ấy, nên không có số hạng $1/M$. Trung bình của các lượng thêm là 2, $S_{cc} = 4 + 1 + 0 + 1 + 4 = 10$, và chỗ cắt cách trung bình ấy 4:
$$ u = \frac{\qty{0.0012}{}}{\qty{0.040}{}}\sqrt{\frac{1}{5} + \frac{4^2}{10}} = \qty{0.030}{} \times \qty{1.34}{} = \qty{0.040}{}\ \mathrm{mg/L} . $$

*Có hợp lí không?* Thanh này dài hơn thanh từ đường thẳng của nước, 0,028 mg/L. Chỗ cắt nằm ngoài các điểm, và ở đó dải thì rộng. Bạn trả giá bằng một thanh dài hơn, và bạn thoát khỏi một sai số 0,40.
:::

Các lần thêm nên lớn bao nhiêu? Nếu lần lớn nhất chỉ bằng lượng có trong súp thì thanh là 0,058 mg/L. Gấp đôi thì nó là 0,040, và gấp bốn thì 0,031. Gấp đôi là một kế hoạch tốt. Quá mức ấy nhiều thì đường thẳng có thể cong đi, hoặc bạn cặp có thể cạn.

Có một cái giá phải trả. Một đường thẳng của nước dùng được cho bốn mươi món súp, còn ở đây mỗi món súp cần năm cốc của riêng nó. Vậy trước hết hãy làm phép thử với một lần thêm. Nếu nó tìm lại được 100 phần trăm thì cứ ở lại với nước.

## Điều mà các lần thêm không sửa được {#sec:cal-additions-fail}

Chứng minh trên có ba điều kiện, và điều kiện nào cũng có thể hỏng.

**Tín hiệu phải tỉ lệ.** Nếu món súp có màu của riêng nó thì nó cộng 0,020 vào mọi cốc. Đường thẳng dời lên, độ dốc không đổi, và chỗ cắt đi từ $-2{,}0$ đến $-2{,}5$. Bây giờ kết quả lớn hơn 25 phần trăm, với một đường thẳng mà điểm nào cũng nằm ngay ngắn trên đó (@fig:cal-additions-fail). *Các lần thêm sửa được phần nghiêng chứ không sửa được phần dời.* Với phần dời bạn cần một mẫu trắng, như trước đây.

::: figure fig:cal-additions-fail {fig=a1-11-what-additions-cannot-mend width=1}
Một phần nền 0,020 trong mỗi cốc. Đường thẳng vẫn thẳng như trước, và chỗ cắt đã dời đi một phần tư.
:::

**Đường thẳng phải thẳng, xuống đến tận cùng.** Bạn đọc ở một chỗ mà bạn không có điểm nào, và ở @sec:cal-where chúng tôi đã nói rằng như thế là nguy hiểm. Ở đây ta cố ý làm thế, vì ta biết một điều về chỗ ấy: không có chất màu nào thì không có tín hiệu nào của chất màu.

**Chất màu mới phải cư xử như chất màu cũ.** Thứ bạn thêm vào vốn nằm trong một cái chai sạch. Thứ có trong súp thì có thể nằm bên trong một mẩu cà rốt, và ánh sáng không bao giờ gặp nó. Lần thêm không nhìn thấy điều đó. Vậy hãy cho chất màu mới thêm đủ thời gian để tìm được bạn cặp, và trước hết hãy đưa mẫu vào một dung dịch trong suốt (Chương 2).

Còn một điều nữa thuộc về chỗ này, vì nó rất dễ bị quên. Mỗi lần thêm đem theo một ít chất lỏng. Nếu bạn không làm đầy mọi phần đến cùng một thể tích thì cốc cuối loãng hơn cốc đầu. @exr:cal-volume-grows cho thấy điều này làm bạn mất gì.

## Một người chạy bên cạnh {#sec:cal-runner}

Có những sai số khác nhau ở mỗi cốc. Một ít mẫu còn sót trong phễu. Lần này ống tiêm hút ít hơn 4 phần trăm. Ngọn lửa chập chờn. Các lần thêm không giúp gì được, vì phần nào cũng có sự không may của riêng nó.

Hãy nghĩ đến một người chạy. Hôm nay cô ấy có sung sức không? Chỉ riêng thời gian thì không nói được, vì có gió. Nhưng nếu một người bạn chạy bên cạnh cô, một người bạn mà cô biết tốc độ, thì cả hai chạy trong cùng một ngọn gió. Chỗ chênh nhau giữa hai người nói cho cô nhiều hơn cái đồng hồ (@fig:cal-runner).

::: figure fig:cal-runner {fig=a1-11-runner-at-your-side width=1}
Hai chất đi cùng một con đường và mất cùng một tỉ phần. Các lượng ở cuối nói được ít, còn tỉ số của chúng cho biết tỉ số lúc đầu.
:::

::: definition def:cal-internal-standard (Chất nội chuẩn) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Chất nội chuẩn** là một chất thứ hai vốn không có trong mẫu. Bạn cho cùng một lượng đã biết của nó vào mọi mẫu và mọi mẫu chuẩn, càng sớm càng tốt, và bạn dùng *tỉ số* của hai tín hiệu thay cho một tín hiệu.
:::

::: example ex:cal-internal (Mười lăm phần trăm rơi xuống sàn)
Một cốc có 5,0 mg/L chất màu và 5,0 mg/L một chất màu thứ hai cho hai tín hiệu 0,250 và 0,200. Sau đó, một mẫu nhận 5,0 mg/L chất màu thứ hai ngay từ đầu. Rồi nó được lọc và rót từ cốc này sang cốc khác, và 15 phần trăm chất lỏng bị mất và được thay bằng nước. Cuối cùng hai tín hiệu là 0,170 và 0,170. Trong mẫu đã có bao nhiêu chất màu thứ nhất?

*Hệ số.* Khi hai nồng độ bằng nhau, chất màu thứ nhất cho tín hiệu gấp $0{,}250/0{,}200 = 1{,}25$ lần chất thứ hai.

*Mẫu.* Tỉ số hai tín hiệu của nó là $0{,}170/0{,}170 = 1{,}00$. Vậy tỉ số hai nồng độ là $1{,}00/1{,}25 = 0{,}80$, và $c = 0{,}80 \times 5{,}0 = 4{,}0$ mg/L.

*Có hợp lí không?* Không có người bạn ấy thì bạn đã nói $0{,}170/0{,}050 = 3{,}4$ mg/L, và con số này thấp hơn 15 phần trăm. Sự mất mát đã đánh vào cả hai tín hiệu với cùng một hệ số 0,85, và tỉ số không nhúc nhích.
:::

@fig:cal-ratio-stays cho thấy mười lượt của một phương pháp như thế. Từng tín hiệu riêng lẻ nhảy vài phần trăm, còn tỉ số gần như nằm ngang.

::: figure fig:cal-ratio-stays {fig=a1-11-ratio-stays width=1}
Mười lượt đo một mẫu. Hai tín hiệu nhảy cùng nhau, vì mỗi lượt mất một tỉ phần khác nhau. Tỉ số của chúng phân tán 0,6 phần trăm. Số liệu mô phỏng.
:::

Cách này chỉ thành công với đúng người bạn. Người ấy phải chạy trong cùng một ngọn gió. Chất thứ hai phải giống chất thứ nhất ở mọi điều có thể xảy ra trên đường: nó phải tan, bám, bay hơi và đi qua cái lọc theo cùng một cách. Và nó phải khác ở một điều, nếu không thì máy không phân biệt được hai chất. Người bạn tốt nhất là cùng phân tử ấy với vài nguyên tử nặng hơn bên trong, cho một cái máy cân các phân tử. Tập A3 có những cái máy như thế. Và nếu chất ấy đã có sẵn trong mẫu thì nó không phải là đúng người bạn, vì khi ấy bạn không biết có bao nhiêu.

::: check chk:cal-which-way
@fig:cal-check-which-way tả ba mẫu. Hãy chọn một cách cho mỗi mẫu: đường thẳng làm trong nước, phương pháp thêm chuẩn, hay chất nội chuẩn. Nêu lí do trong một câu.
:::

::: figure fig:cal-check-which-way {fig=a1-11-check-which-way width=1}
Dùng cho phần kiểm tra. Ba mẫu và những gì người ta biết về chúng.
:::

Cho đến giờ mọi mẫu của ta đều cho một tín hiệu. Bạn nói gì khi hầu như không có tín hiệu nào?
