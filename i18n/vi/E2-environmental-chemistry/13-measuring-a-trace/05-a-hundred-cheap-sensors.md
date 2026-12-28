---
title: Một trăm cảm biến rẻ
source: content/E2-environmental-chemistry/13-measuring-a-trace/05-a-hundred-cheap-sensors.md
source_hash: b5eaa2c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một trạm công cộng đo bụi mịn đứng trong căn chòi riêng của nó. Một thành phố có vài trạm, và nhiều thị trấn không có trạm nào. Trong mười năm qua, trên thị trường xuất hiện một cái hộp to bằng nắm tay, chỉ cần một ổ cắm điện và giá chừng bằng một chiếc xe đạp. Hàng nghìn người đã treo một cái lên tường nhà, và mọi cái hộp đưa con số của mình lên cùng một bản đồ. Đó là một món quà, hay chỉ là tiếng ồn?

## Một tia sáng đỏ và một cái quạt {#sec:trc-beam}

Cái hộp không cân bụi. Một cái quạt nhỏ hút không khí qua một tia sáng đỏ, và một con mắt ở bên cạnh thấy ánh sáng mà các hạt hắt về phía nó (@fig:trc-beam). Nhiều bụi thì nhiều ánh sáng. Một chương trình đổi ánh sáng thành micrôgam. Muốn thế, nó phải giả định các hạt to bao nhiêu, nặng bao nhiêu và sáng đến đâu. Nhà sản xuất đã làm việc này một lần cho mọi cái hộp, với không khí của vài thành phố ở Trung Quốc [@barkjohn2021]. Con phố của bạn có thể có thứ bụi khác.

::: figure fig:trc-beam {fig=e2-13-red-beam width=1}
Hai con đường đến cùng một đơn vị. Bên trái là trạm: không khí đi qua một tấm lọc suốt một ngày, rồi người ta cân tấm lọc. Bên phải là cái hộp: các hạt bay ngang một tia sáng đỏ, và một con mắt đo ánh sáng hắt sang bên. Hình vẽ, không theo tỉ lệ.
:::

Vậy cái hộp đo ánh sáng và *nói* micrôgam. Chừng nào ánh sáng và khối lượng còn đi đôi với nhau thì việc này chạy tốt. Khi chúng tách nhau ra, cái hộp sai, và nó sai theo cùng một kiểu ở mọi nơi có loại bụi ấy.

## Bên cạnh trạm {#sec:trc-beside}

Làm sao biết được? Bạn treo cái hộp bên cạnh một trạm và chờ.

::: experiment xp:trc-beside-the-station (Bốn mươi chín cái hộp)
- **Đã làm gì:** 49 cái hộp như thế ở 15 bang của Hoa Kỳ được treo cạnh các trạm công cộng, từ 2017 đến 2020. Ở một số trạm có hai hay ba hộp treo cạnh nhau, nên có khoảng 40 trạm. Những ngày mà hai bộ đếm bên trong hộp không khớp nhau thì bỏ ra ngoài. Mỗi ngày có trung bình của trạm và trung bình của hộp: 12 246 cặp.
- **Đã thấy gì:** trạm có trung bình 8,5 µg/m³, và hộp có 13,4. Vậy hộp đọc cao hơn 4,8. Trong từng ngày, nó còn lệch thêm khoảng 7 về phía trên hay phía dưới mức ấy.
- **Điều đó nghĩa là gì:** cái hộp đi theo được các ngày, nhưng thang đo của nó sai. Trong 49 cái hộp, 46 cái có trung bình quá cao.
- **Điều nó không thể cho thấy:** một cái hộp cư xử ra sao trong thứ bụi không có mặt ở phép thử. Hơn một nửa số cặp đến từ Iowa và California.
- **Nguồn:** Barkjohn và các đồng nghiệp, 2021, cùng số liệu mở của họ [@barkjohn2021]. Các giá trị trung bình do chúng tôi tính từ bảng trong `data/E2/cheap-sensor`.
:::

::: figure fig:trc-station {fig=e2-13-sensor-against-station width=1}
Mỗi chấm là một ngày của một cái hộp. Nếu hộp đọc đúng, mọi chấm sẽ nằm trên vạch. Đám chấm đi theo vạch và nằm phía trên nó. Cứ tám ngày chúng tôi vẽ một ngày. Một chấm, với 60 ở trạm và 123 trong hộp, nằm ngoài hình. Đo được [@barkjohn2021].
:::

## Những ngày ẩm {#sec:trc-humid}

Vì sao lại quá cao? Bạn thấy được một lí do nếu xếp các ngày theo độ ẩm (@fig:trc-humid). Dưới 30 phần trăm, hộp gần như đúng. Trên 70 phần trăm, nó chỉ gấp đôi lượng thật.

Muối trong không khí của thành phố hút nước, như muối trong lọ vào một ngày ẩm. Hạt muối phồng lên thành giọt. Một giọt lớn hơn hắt nhiều ánh sáng hơn sang bên, nên hộp báo nhiều bụi hơn. Tấm lọc của trạm thì trước hết nằm một ngày trong không khí có độ ẩm từ 30 đến 40 phần trăm, rồi mới được đem cân [@cfr50appendixl2023]. Nước ở trong hộp là có thật, nhưng đó không phải là thứ mà luật gọi là bụi.

::: figure fig:trc-humid {fig=e2-13-humid-days width=1}
Hộp nói bao nhiêu cho mỗi micrôgam của trạm, vào những ngày có độ ẩm khác nhau. Các thanh đặc là hộp như lúc mua về, và vạch mảnh đánh dấu chỗ mà nó sẽ đúng. Các dấu rỗng là hộp sau khi hiệu chỉnh. Độ ẩm là độ ẩm bên trong hộp. Tính từ các cặp [@barkjohn2021].
:::

Điều gì một cái hộp lần nào cũng làm sai theo cùng một kiểu thì ta lấy ra được. Nhóm tác giả đã thử nhiều công thức và chọn một công thức giản dị:
$$ c = \qty{0.524}{}\,c_\text{hộp} - \qty{0.0862}{}\,H + \qty{5.75}{} . $$ {#eq:trc-correction}
Ở đây $c$ và $c_\text{hộp}$ tính bằng µg/m³, còn $H$ là độ ẩm tương đối tính bằng phần trăm, đo trong hộp. Trong các con số này không có lí thuyết nào. Chúng là những con số khớp với các cặp nhất.

::: example ex:trc-correct (Một buổi tối ẩm)
Hộp của bạn chỉ 42 µg/m³ khi độ ẩm là 68 phần trăm. Bạn tin con số nào?

*Trước hết hãy đoán:* Những ngày ẩm thì hộp đọc khoảng gấp đôi. Vậy chắc là hơn 20 một chút.

*Phép tính:* $0{,}524\times 42 - 0{,}0862\times 68 + 5{,}75 = 22{,}0 - 5{,}9 + 5{,}8 = 21{,}9$ µg/m³.

*Điều này có nghĩa là:* đó là một ngày trung bình chứ không phải một ngày tệ. Trong phép thử, 96 trên 100 giá trị đã hiệu chỉnh cách trạm không quá 5 µg/m³. Vậy hãy nói "22, hơn kém 5".
:::

Bản đồ khói cháy rừng của Hoa Kỳ cho thấy những cái hộp như thế bên cạnh các trạm, sau phép hiệu chỉnh này [@barkjohn2021].

## Một trăm cái sửa được điều gì {#sec:trc-hundred}

Giả sử không ai nói với bạn về phép hiệu chỉnh. Bạn có một trăm cái hộp và lấy trung bình của chúng. Bây giờ thì chắc phải đúng rồi chứ?

::: law law:trc-mean (Một trung bình sửa được điều gì) {evidence=xp:trc-beside-the-station lean="none: một phát biểu về sai số của thiết bị; việc các bình phương cộng lại là law:prp-squares của Tập F3"}
Cho $n$ số đọc, mỗi số có cùng một độ lệch chung $b$ và một độ phân tán $s$ của riêng nó, và độ phân tán của số này không biết gì về độ phân tán của số kia. Khi ấy sai số điển hình $E$ của trung bình là
$$ E = \sqrt{b^2 + \frac{s^2}{n}} . $$ {#eq:trc-mean}
Nhiều số đọc hơn làm phần thứ hai nhỏ đi. Chúng không làm gì được phần thứ nhất.
:::

::: example ex:trc-sensors (Một cái hộp, một trăm cái hộp)
Trong phép thử, độ lệch chung là 4,8 µg/m³, và độ phân tán quanh nó là 7,4. Sai số của một cái hộp lớn bao nhiêu, và của trung bình một trăm cái thì sao?

*Trước hết hãy đoán:* Bạn đã viết ra một câu trước khi vào chương: mười lần, một trăm lần, hay chẳng tốt lên chút nào.

*Phép tính:* Với một cái hộp, $E = \sqrt{4{,}8^2 + 7{,}4^2} = 8{,}8$ µg/m³. Với một trăm cái, $E = \sqrt{4{,}8^2 + 7{,}4^2/100} = 4{,}9$.

*Điều này có nghĩa là:* tốn gấp một trăm lần tiền, mà sai số chưa giảm được một nửa. Cả trăm cái đều sai về cùng một phía, và chúng đồng ý với nhau. Một đám đông đồng ý với nhau không phải là một đám đông nói đúng (@fig:trc-many).
:::

::: figure fig:trc-many {fig=e2-13-many-wrong width=1}
Sai số điển hình của trung bình của $n$ cái hộp. Các chấm trên là hộp như lúc mua về, và chúng dừng lại ở độ lệch chung. Các chấm dưới là hộp đã hiệu chỉnh, và chúng tiếp tục giảm. Mỗi chấm là một trò chơi gồm 4000 lần rút từ các cặp đã đo, và các đường là @eq:trc-mean. Trên cả hai thang, mỗi bước là một lần nhân.
:::

Hãy so sánh hai cách chữa. Thêm chín mươi chín cái hộp nữa đưa sai số từ 8,8 xuống 4,9. Một cái hộp bên cạnh trạm trong vài tháng, cùng công thức rút ra từ đó, đưa nó xuống 2,5. *Một người hàng xóm nói đúng đáng giá hơn một trăm người đồng ý với nhau.*

Và đường dưới trong @fig:trc-many hứa hẹn quá nhiều. Nó đúng khi độ phân tán của mỗi hộp là của riêng hộp ấy. Nhưng hai cái hộp trong một thung lũng thở cùng một thứ bụi, và chúng sai cùng nhau. Trong phép thử, sau khi hiệu chỉnh, mỗi cái hộp vẫn giữ một độ lệch của riêng mình. Ở ba trong năm cái, độ lệch ấy không quá 1 µg/m³. Ở năm trong 49 cái, nó hơn 2, và ở một cái nó hơn 5. Vậy một trăm cái hộp đã hiệu chỉnh trong một thị trấn sẽ không biết được lượng bụi chính xác tới 0,25 µg/m³, dù căn bậc hai có nói gì.

## Một mạng lưới thêm được điều gì {#sec:trc-network}

Vậy chúng dùng được vào việc gì? Vào mọi câu hỏi cần một *nơi chốn* hay một *giờ* hơn là cần một micrôgam đúng.

- Đêm nay khói đi về đâu? Một trăm cái hộp cho thấy điều đó, còn ba cái trạm thì không.
- Con phố của tôi có tệ hơn phố bên cạnh không? Hai cái hộp cùng loại, trước hết treo cạnh nhau một tuần rồi tách ra, nói được điều đó. Độ lệch của chúng như nhau, nên khi lấy hiệu thì nó mất đi.
- Vào giờ nào thì không khí trong bếp tệ nhất? Một cái hộp cho thấy giờ ấy, dù số micrôgam của nó sai.

Còn chúng không dùng được vào việc gì? Vào câu hỏi có vượt một giới hạn hay không. Với câu hỏi ấy bạn cần cái trạm.

Và có thứ bụi mà một cái hộp như thế hầu như không thấy. Các hạt to, như trong một cơn bão bụi từ cánh đồng khô, hắt ánh sáng khác với các hạt nhỏ, và khi ấy hộp chỉ quá ít [@barkjohn2021]. Vì thế bước đầu tiên bao giờ cũng vậy: treo nó bên cạnh một trạm. Sau đó, hãy tin nó cho nơi này và cho thứ bụi này. Điều mà người ta còn tranh luận nằm ở @sec:trc-ledger.

::: check chk:trc-sensors
1. Vào một buổi tối ẩm, mọi cái hộp trong thị trấn chỉ 30 µg/m³, còn cái trạm duy nhất chỉ 15. Một người hàng xóm nói: "Bốn mươi chọi một." Bạn nói gì?
2. Mười cái hộp treo cạnh nhau trong một căn phòng. Các số đọc nằm giữa 11 và 13 µg/m³. Bây giờ bạn biết điều gì, và không biết điều gì?
3. Hai cái hộp chưa hiệu chỉnh trả lời được câu hỏi nào, và không trả lời được câu hỏi nào?
:::
