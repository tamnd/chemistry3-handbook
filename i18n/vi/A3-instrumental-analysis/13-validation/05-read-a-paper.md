---
title: Điều mà một bài báo bỏ qua
source: content/A3-instrumental-analysis/13-validation/05-read-a-paper.md
source_hash: 1be8bdb0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đường chuẩn hoàn hảo và câu trả lời sai cho trà {#sec:vad-perfect-line}

"Đường chuẩn rất đẹp, $R^2 = 0{,}9999$." Phần lớn bài báo về các phương pháp đều có những câu như thế. *Câu ấy có nói rằng kết quả cho trà của bạn là đúng không?*

Hãy nghĩ xem cái gì đã tạo ra đường chuẩn. Có người hoà tan caffeine tinh khiết trong nước, pha năm hoặc sáu độ đậm, rồi đo chúng. Đường chuẩn nói rằng máy trả lời đều đặn *với caffeine tinh khiết trong nước*. Không có giọt trà nào ở gần đó cả.

::: figure fig:vad-line {fig=a3-13-line-is-not-truth width=1}
Bên trái: một đường chuẩn gần như không có độ phân tán. Bên phải: một loại trà chứa 30 mg/L, còn phương pháp đọc 27. Cái lọc đã giữ lại một phần mười caffeine, và đường chuẩn không thể biết điều ấy. Một mô hình.
:::

Bây giờ hãy nghĩ đến con đường của trà. Trà được pha, để nguội, lọc và pha loãng. Ở bước nào cũng có thể mất đi thứ gì đó. Những chất khác trong trà có thể nâng tín hiệu lên hoặc đè nó xuống. Đường chuẩn không thấy gì trong những điều ấy, vì các dung dịch chuẩn chưa bao giờ đi con đường đó. $R^2$ đo xem các điểm bám theo một đường thẳng tốt đến đâu (@def:fit-r2). Nó không phải là phép thử cho mẫu.

## Thêm vào lượng mà bạn biết {#sec:vad-known-addition}

Làm sao bắt được chỗ mất mát, nếu không ai biết trong trà có bao nhiêu caffeine? *Phòng thí nghiệm thêm vào một ít.*

::: figure fig:vad-comes-back {fig=a3-13-known-amount-comes-back width=0.9}
Một loại trà trong hai bình của một phòng thí nghiệm. Một lượng caffeine đã biết được cho vào bình thứ hai *trước* mọi bước khác. Hiệu của hai kết quả là phần đã trở lại. Một mô hình.
:::

Phòng thí nghiệm chia trà vào hai bình và cho một lượng đã biết vào một bình. Cả hai đi qua mọi bước. Hai kết quả khác nhau đúng bằng phần trở lại của lượng đã thêm:

$$ R = \frac{\text{tìm được khi có thêm} - \text{tìm được khi không thêm}}{\text{lượng đã thêm}} . $$ {#eq:vad-recovery}

Ở @fig:vad-comes-back, trà cho 27 mg/L, và khi thêm 10 mg/L thì cho 36 mg/L. Vậy 9 phần trong 10 đã trở lại, và $R = 0{,}90$. Bây giờ ta biết có thứ gì đó lấy đi một phần mười. *Ta không cần biết trước về loại trà ấy, và cũng không cần một loại trà không có caffeine.*

Bạn đã biết mẹo này từ F3 (@sec:tru-known-addition). Lượng thêm phải được cho vào ngay từ đầu. Một lượng cho vào dung dịch đã làm xong thì không đi qua cái lọc, và nó không cho biết gì về chỗ mất mát. Mà ngay cả khi cho vào từ đầu, cách này cũng chưa hoàn hảo: caffeine nằm sâu trong lá trà đi ra chậm hơn caffeine vừa được khuấy vào một phút trước.

*Việc thêm chất này là việc của phòng thí nghiệm, và không ai uống trà ấy.* Caffeine tinh khiết dạng bột không phải thứ để trong nhà. FDA gọi nó là một mối đe doạ lớn đối với sức khoẻ. Thìa và cốc trong bếp không thể đong nó một cách an toàn, và đã có người chết vì nó [@fdacaffeinepowder2023].

::: example ex:vad-recovery (93 phần trăm có phải là mất mát không?)
Nhóm nghiên cứu cà phê đã thêm năm lượng đã biết vào cà phê rang và cà phê sống [@dasilva2025]. Trong lượng caffeine ấy, họ tìm lại được, tính bằng phần trăm:

| Lượng thêm, µg/mL | 20 | 30 | 40 | 50 | 60 | Trung bình |
| --- | --: | --: | --: | --: | --: | --: |
| rang | 92,5 | 90,4 | 96,7 | 92,8 | 94,7 | 93,4 |
| sống | 96,6 | 97,0 | 96,5 | 97,0 | 98,5 | 97,1 |

*Cà phê rang.* Năm con số phân tán 2,4, nên trung bình có độ không đảm bảo $2{,}4/\sqrt5 = 1{,}1$. Khoảng cách đến 100 là 6,6, gấp sáu lần độ không đảm bảo. Với năm giá trị thì hệ số là 2,78. Vậy sự mất mát là thật.

*Nó có quan trọng không?* Điều ấy tuỳ vào yêu cầu. Bài báo nêu một quy định chấp nhận từ 90 đến 107 phần trăm. Với một câu hỏi cần đến 2 phần trăm thì mất như vậy là quá nhiều, hoặc phải hiệu chỉnh cho nó.

*Hãy so với một bộ mười số cho 0,989 với độ lệch chuẩn 0,032* (do chúng tôi đặt ra). Độ không đảm bảo của trung bình là $0{,}032/\sqrt{10} = 0{,}010$, và khoảng cách đến 1 là 0,011. Đây không phải là một sự mất mát mà ai có thể thấy được.
:::

*Có thật* và *quan trọng* là hai câu hỏi. Câu thứ nhất được trả lời bằng độ phân tán, câu thứ hai bằng danh sách yêu cầu.

## Đọc như một thám tử {#sec:vad-detective}

Bây giờ hãy lấy một bài báo đã in. Bạn muốn biết con số của nó về trà có so được với con số của bạn không. Bạn đặt tám câu hỏi, và với mỗi câu, bạn tìm câu văn trả lời nó. Với ba bài báo thì được @fig:vad-tested.

::: figure fig:vad-tested {fig=a3-13-what-was-tested width=1}
Tám phép thử và ba bài báo mở. *Đồ uống*: đã cho thấy trên chính trà hoặc cà phê. *Tinh khiết*: đã cho thấy trên chất tinh khiết trong nước. Dấu chéo: bài viết nói rằng việc ấy không được làm, hoặc chúng tôi không tìm thấy lời nào về nó. Độ đúng ở đây nghĩa là một mẫu có hàm lượng đã biết từ nơi khác. Theo [@ayakdas2025], [@kalisz2024] và [@dasilva2025], không kể các phần bổ sung của chúng.
:::

Bài thứ nhất là bài về 68 loại trà mà bạn đã biết từ @lab:clm-caffeine-in-tea. Hãy nhìn chỗ trống của nó. Không có lượng đã biết nào được thêm vào, và không ai lắc thử phương pháp. Chính các tác giả nói như vậy, và họ nêu lí do: không có loại trà nào không có caffeine để thêm vào. Bạn vừa thấy rằng không cần đến nó cũng làm được.

Bài thứ hai trông khá hơn. Nó có độ thu hồi 97,9 phần trăm [@kalisz2024]. Hãy đọc tiếp xem con số ấy đo trên cái gì: *trên một dung dịch caffeine trong nước*, đã đi qua mọi bước. Vậy cái lọc cho caffeine đi qua. Còn những chất khác của trà có cản trở không thì không ai biết.

Bài thứ ba thêm chất vào cà phê thật và lắc thử phương pháp. Vì thế nó dạy cho chúng ta nhiều đến vậy, và cũng vì thế mà chúng ta tìm được một điểm yếu trong đó. Chỗ trống của nó là một chỗ khác: các lần đo lặp lại và việc lắc thử được làm với dung dịch tinh khiết, không phải với cà phê. *Một bài báo cho thấy nhiều hơn thì dễ bị bắt lỗi hơn. Nó vẫn là bài báo tốt hơn.*

Từ một chỗ trống thì suy ra được gì?

- Không suy ra được rằng con số sai. Lượng caffeine của 68 loại trà có thể đúng đến 2 phần trăm.
- Suy ra được rằng *bài báo không cho thấy* con số ấy đúng. Nếu con số của bạn chênh 10 phần trăm, bạn không nói được số nào lệch.
- Suy ra được việc còn phải làm: một phòng thí nghiệm sẽ thêm một lượng đã biết vào trà.

::: check chk:vad-missing-test
@fig:vad-check-missing có phần tóm tắt của một bài báo do chúng tôi đặt ra. Nó khẳng định bốn điều, và bài viết mô tả ba phép thử.

1. Điều khẳng định nào không có phép thử đằng sau?
2. Bạn sẽ đòi phép thử nào? Hãy nêu mẫu và nói so cái gì với cái gì.
3. Điều khẳng định ấy có sai không?
:::

::: figure fig:vad-check-missing {fig=a3-13-check-missing-test width=1}
Câu hỏi kiểm tra. Bốn điều khẳng định trong một phần tóm tắt do chúng tôi đặt ra, và những phép thử mà bài báo mô tả.
:::
