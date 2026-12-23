---
title: Hình dạng của điều chưa biết
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/03-the-shape-of-not-knowing.md
source_hash: 5cbdae1e
translator: agent:vi-2026-12
reviewed_by: ""
---

"Trong vòng 4 phần trăm" là một lời hứa về hai mép. Nó không nói gì về phần bên trong. Trong khoảng ấy, ống tiêm của bạn nằm ở đâu? Nếu phải đánh cược, bạn có đặt vào chỗ chính giữa không?

Bạn cần một khoảng cách điển hình, và nó phụ thuộc vào câu trả lời. Vậy hãy vẽ một bức hình về điều bạn biết, trong đó chỗ nào bạn cho là dễ xảy ra hơn thì vẽ cao hơn.

## Phẳng {#sec:bud-flat}

Bạn biết hai mép và không biết gì hơn. Khi đó không chỗ nào hơn chỗ nào, và bức hình là một khối phẳng. Bạn đã gặp nó rồi. Khi số hiện nhảy từng bước rộng $d$, giá trị thật có thể nằm bất cứ đâu trong bước ấy, và @eq:val-step cho khoảng cách điển hình $d/\sqrt{12}$. Trong cách suy ra công thức ấy, không có gì nhắc đến số hiện của cân. Nó đúng cho mọi khối phẳng có bề rộng $d$.

Một giới hạn ±$a$ là một khối rộng $2a$. Vậy
$$ u = \frac{2a}{\sqrt{12}} = \frac{a}{\sqrt{3}} = \qty{0.58}{}\,a. $$ {#eq:bud-flat}

Với các vạch của ống tiêm, đó là $4/\sqrt{3} = 2{,}3$ phần trăm, và với phỏng đoán của ta về cái cân là $2/\sqrt{3} = 1{,}2$ phần trăm. Nhiệt độ cần thêm một bước. Nước có 0,99878 g/mL ở 17 °C và 0,99754 g/mL ở 23 °C [@nistfluid2026]. Giá trị đầu cao hơn giá trị ở 20 °C 0,06 phần trăm, giá trị sau thấp hơn 0,07 phần trăm. Vậy $a$ là 0,06 phần trăm, và $u$ là 0,04 phần trăm.

Bản hướng dẫn đưa ra cùng quy tắc này cho mọi trường hợp chỉ biết các giới hạn [@jcgm2008, 4.3.7].

## Hình tam giác {#sec:bud-triangle}

Thường thì bạn biết nhiều hơn thế một chút. Hãng làm bình định mức nhắm vào đúng vạch. Phần lớn số bình làm ra nằm gần vạch, ít bình nằm gần mép, và những bình vượt ra ngoài mép thì bị loại bỏ. Khi đó chỗ giữa dễ xảy ra hơn hai mép, và khối phẳng là quá bi quan.

Khoảng cách điển hình nhỏ đi bao nhiêu? Hãy lấy hình đơn giản nhất có đỉnh ở giữa, tức hình tam giác. Ta có thể tính nó bằng tích phân. Nhưng có một cách chỉ dùng những gì bạn đã biết, và nó bắt đầu với hai con xúc xắc.

Một con xúc xắc cho hình phẳng: các số từ 1 đến 6 có khả năng như nhau. Bây giờ hãy gieo hai con rồi cộng lại. Có một cách để được 2 và một cách để được 12. Với 7 thì có sáu cách. @fig:bud-two-dice bày ra cả 36 cách, và hình tam giác hiện lên ở đó.

::: figure fig:bud-two-dice {fig=f3-05-two-dice width=0.85}
36 cách rơi của hai con xúc xắc, xếp theo tổng. Hai thứ phẳng cộng lại thành một hình tam giác.
:::

::: derivation der:bud-triangle (Khoảng cách điển hình của hình tam giác) {lean="none: dựa vào quy tắc bình phương của các sai số độc lập cộng lại với nhau"}
1. Lấy hai điều chưa chắc không liên quan gì đến nhau. Mỗi điều có hình phẳng, từ $-a/2$ đến $+a/2$.
2. Tổng của chúng nằm giữa $-a$ và $+a$. Cũng như với xúc xắc, nó hay nằm gần chỗ giữa, và hình của nó là một tam giác có nửa bề rộng $a$.
3. Theo @eq:bud-flat, bình phương của mỗi hình phẳng là $\frac{1}{3}\left(\frac{a}{2}\right)^2 = \frac{a^2}{12}$.
4. Hai điều này không liên quan gì đến nhau, nên bình phương của chúng cộng lại, như ở @eq:sca-squares-add: $\frac{a^2}{12} + \frac{a^2}{12} = \frac{a^2}{6}$.
5. Căn bậc hai là độ không đảm bảo đo chuẩn của hình tam giác:
$$ u = \frac{a}{\sqrt{6}} = \qty{0.41}{}\,a. $$ {#eq:bud-triangle}
:::

Hãy thử lại với xúc xắc. Với một con, trung bình của bình phương khoảng cách đến giá trị trung bình 3,5 là $\frac{35}{12} = 2{,}92$. Với hai con, bạn có thể đếm cả 36 trường hợp và được 5,83. Con số này gấp đôi, đúng như bước 4 nói. @fig:bud-flat-and-triangle đặt hai hình cạnh nhau, cùng với hình thứ ba mà lát nữa ta cần đến.

::: figure fig:bud-flat-and-triangle {fig=f3-05-flat-and-triangle width=0.95}
Ba bức hình cho "trong vòng ±a". Phẳng: mọi chỗ có khả năng như nhau. Tam giác: chỗ giữa dễ xảy ra hơn. Hai gai: hoặc mép này, hoặc mép kia. Đoạn đậm trên trục là một độ không đảm bảo đo chuẩn.
:::

Bạn chọn hình nào trong hai hình đầu? Khác nhau là 0,58 hay 0,41. Một tài liệu hướng dẫn cho các phòng thí nghiệm hoá học tính một bình định mức mà hãng ghi "100 mL ± 0,1 mL". Tài liệu ấy chọn hình tam giác, "vì trong một quá trình sản xuất hiệu quả, giá trị danh định dễ xảy ra hơn các giá trị ở mép" [@ellison2012, example A1]. Với ống tiêm của mình, ta giữ hình phẳng. Ta biết một giới hạn từ tiêu chuẩn và không biết gì về nhà máy. Không có chứng minh nào cho lựa chọn này hay lựa chọn kia. Hãy nói bạn đã chọn hình nào, để người đọc theo được.

## Hai gai {#sec:bud-two-spikes}

Bây giờ ta trở lại với thanh kim loại ở Chương 4. Nhãn của nó ghi 0,0678 phần trăm magnesium, và con số ấy nằm chính giữa kết quả của hai đợt đo. Một trong hai đợt là đúng, và ta không biết đợt nào. Khi đó giá trị thật nằm cao hơn nhãn 0,0011 phần trăm hoặc thấp hơn 0,0011 phần trăm, và không có gì ủng hộ chỗ chính giữa.

Đây là hình thứ ba: hai cái gai và một khoảng trống ở giữa. Khoảng cách điển hình của nó không cần tính. Nếu bạn lệch thì lần nào cũng lệch đúng $a$. Vậy $u = a = 0{,}0011$ phần trăm, không có căn nào làm nó nhỏ đi.

Nhưng bức hình ấy có đúng không? Có thể cả hai đợt đều sai, và sự thật nằm đâu đó ở giữa. Khi đó khối là phẳng, và $u = 0{,}0011/\sqrt{3} = 0{,}0006$ phần trăm. Bảng số liệu không cho biết. Ở Chương 4 ta chọn hai gai vì chúng hợp với điều ta biết: giữa hai đợt có gì đó đã thay đổi, và công việc trước hoặc sau chỗ thay đổi ấy có thể đã đúng. @fig:bud-rod-two-spikes vẽ cả hai bức hình.

::: figure fig:bud-rod-two-spikes {fig=f3-05-rod-two-spikes width=0.85}
Điều ta biết về độ dịch của thanh kim loại, vẽ theo hai cách. (a) Một trong hai đợt là đúng. (b) Sự thật nằm bất cứ đâu giữa hai đợt. Các chấm là trung bình của mỗi đợt. Dữ liệu: [@youden1984, Table 6].
:::

Bạn thấy rằng mỗi hình dạng là một câu nói về điều bạn biết. Nếu không nói được câu ấy thì bạn không có lí do để chọn hình ấy. Trong phần lớn trường hợp, việc chọn hình làm $u$ thay đổi chưa đến hai lần. Một dòng bị bỏ quên thì có thể làm nó thay đổi mười lần.

## Hai điều chưa chắc của một cái bình {#sec:bud-flask}

::: example ex:bud-flask (Một bình định mức trong phòng mát)
Một bình định mức 100 mL được làm cho 20 °C, và hãng cho phép sai 0,08 mL [@hughes1959]. Bạn đổ nước đến vạch trong một căn phòng từ 17 đến 23 °C. Ở 20 °C chỗ nước này sẽ có thể tích bao nhiêu, và bạn biết nó rõ đến đâu?

*Nhà sản xuất.* Ta biết một giới hạn, và hãng nhắm vào chỗ giữa. Ta chọn hình tam giác: $0{,}08/\sqrt{6} = 0{,}033$ mL.

*Nhiệt độ.* Từ 17 đến 23 °C, thể tích của cùng một chỗ nước thay đổi 0,12 phần trăm, nên $a = 0{,}062$ mL. Với ta, mọi nhiệt độ ở giữa có khả năng như nhau, và hình phẳng cho $0{,}062/\sqrt{3} = 0{,}036$ mL. Thuỷ tinh cũng nở ra, nhưng ít hơn nước rất nhiều, nên ta bỏ qua.

*Gộp lại.* Hai điều này không liên quan gì đến nhau: $\sqrt{0{,}033^2 + 0{,}036^2} = 0{,}048$ mL. Giá trị tốt nhất là chỗ giữa của cả hai khoảng, nên thể tích của nước là $100{,}00 \pm 0{,}05$ mL.
:::

Căn phòng góp vào nhiều ngang với nhà sản xuất (@fig:bud-flask-between-two-temperatures). Một cái bình tốt hơn chẳng giúp được mấy. Một cái nhiệt kế giúp được nhiều hơn mà lại rẻ hơn.

::: figure fig:bud-flask-between-two-temperatures {fig=f3-05-flask-between-two-temperatures width=0.85}
Thể tích của 100 mL nước ở 20 °C khi đem sang nhiệt độ khác. Dải màu là phần hãng làm bình cho phép. Trong căn phòng của ví dụ (giữa hai vạch mảnh), nước thay đổi bằng ba phần tư bề rộng của dải. Dữ liệu: [@nistfluid2026].
:::

## Đừng trả tiền hai lần {#sec:bud-pay-twice}

Còn một cái bẫy nữa. 20 lần bơm ở Chương 3 được cân trên một cái cân có bước số 0,1 g. Vậy bước số đã góp phần tạo nên con số 0,097 g rồi. Nếu bây giờ bạn thêm cho mỗi lần bơm một dòng về bước số, bạn tính cùng một thứ hai lần [@jcgm2008, 4.3.10].

Trong cốc của chương này, ta chỉ đọc cân hai lần, một lần ở điểm không và một lần sau lần bơm cuối. Mỗi lần đọc để lại $0{,}1/\sqrt{12} = 0{,}029$ g, và cả hai để lại $\sqrt{2} \times 0{,}029 = 0{,}04$ g, tức 0,08 phần trăm. Nói cho chặt chẽ thì một phần của nó đã nằm trong 0,097 g. Ta cứ để vậy, vì lát nữa bạn sẽ thấy điều đó chẳng thay đổi gì. Khi hai dòng như thế đều lớn, hãy tách chúng cho rõ: điều mà các lần lặp lại đã thấy thì không được có thêm dòng thứ hai.

::: check chk:the-shape-of-not-knowing
1. Một nhiệt kế đúng đến ±0,5 °C, và bạn không biết gì thêm. Độ không đảm bảo đo chuẩn của nó là bao nhiêu?
2. Vẫn nhiệt kế ấy, nhưng bạn biết rằng cứ mười cái thì chín cái đúng trong vòng ±0,2 °C. Hình phẳng bây giờ quá lớn hay quá nhỏ?
3. Gieo ba con xúc xắc rồi cộng lại. Hình thu được có còn là tam giác không? Bạn có thể xem lại @sec:where-the-bell-comes-from.
4. Một cái cân tự nhảy giữa hai chế độ chênh nhau 0,4 g, và bạn không biết nó đang ở chế độ nào. Bạn báo cáo trung bình của hai số. $u$ là bao nhiêu?
:::
