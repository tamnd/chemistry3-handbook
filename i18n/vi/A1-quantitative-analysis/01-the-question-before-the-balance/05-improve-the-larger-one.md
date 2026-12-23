---
title: Hãy sửa cái lớn hơn
source: content/A1-quantitative-analysis/01-the-question-before-the-balance/05-improve-the-larger-one.md
source_hash: 470df92a
translator: agent:vi-2026-12
reviewed_by: ""
---

Cuối năm, một phòng thí nghiệm còn thừa ít tiền. Thiết bị cũ phân tán 1 phần trăm, còn thiết bị mới sẽ phân tán 0,1 phần trăm. Các mẫu thì phân tán 5 phần trăm, như xưa nay vẫn thế. Họ có nên mua không?

## Lại một góc vuông {#sec:qst-square}

May rủi của cái thìa không biết gì về độ nhiễu của máy dò. Hai nguyên nhân riêng rẽ, nên chúng đứng vuông góc với nhau, như ở @fig:qst-two-scatters.

::: figure fig:qst-two-scatters {fig=a1-01-two-scatters-one-square width=1}
Độ phân tán do lấy mẫu nằm ngang, độ phân tán do phương pháp dựng đứng, và cạnh dài là cái bạn thấy trong kết quả của mình. Bên trái là 5 phần trăm và 1 phần trăm, bên phải là 5 phần trăm và 0,1 phần trăm.
:::

::: law law:qst-two-scatters (Hai độ phân tán) {evidence=lab:qst-two-colours lean="none: một mệnh đề về mẫu và phương pháp, có được nhờ đo; phần toán của nó là law:prp-squares của Tập F3"}
Nếu may rủi của việc lấy mẫu và sai số của phương pháp riêng rẽ với nhau thì bình phương các độ lệch chuẩn của chúng cộng lại:
$$ s^2 = s_\text{samp}^2 + s_\text{meth}^2 . $$ {#eq:qst-two-scatters}
:::

Ở đây $s_\text{samp}$ là phần do lấy mẫu (sampling), còn $s_\text{meth}$ là phần do phương pháp (method). Với thiết bị cũ, $s = \sqrt{5^2 + 1^2} = 5{,}10$ phần trăm. Với thiết bị mới, $s = \sqrt{5^2 + 0{,}1^2} = 5{,}00$ phần trăm. Thiết bị mới tốt gấp mười lần, mà kết quả chỉ tốt hơn một phần năm mươi. @fig:qst-better-instrument đặt nó cạnh hai cách tiêu tiền khác.

::: figure fig:qst-better-instrument {fig=a1-01-better-instrument-no-help width=1}
Cách nào có ích? Ba cách tiêu tiền, và độ phân tán còn lại sau mỗi cách. Thanh đầu là hôm nay, với 5 phần trăm do lấy mẫu và 1 phần trăm do phương pháp.
:::

Nếu họ lấy bốn mẫu chứ không phải một, 5 phần trăm trở thành 2,5 phần trăm, và $s = \sqrt{2{,}5^2 + 1^2} = 2{,}69$ phần trăm. Giá phải trả là đi bộ xa hơn và thêm ba cái túi. @fig:qst-improve cho thấy cạnh dài thay đổi theo ra sao.

::: figure fig:qst-improve {fig=a1-01-improve-slider interactive=improve-slider width=1}
Tam giác cho những con số bạn chọn. Ở bản in, phần lấy mẫu giảm từ 5 xuống 2,5 rồi xuống 1 phần trăm, còn phương pháp đứng yên ở 1. Ở bản web bạn tự kéo cả hai cạnh.
:::

Hãy thử nhiều lần với @fig:qst-improve cho đến khi bạn quen với nó. Chừng nào một cạnh còn dài hơn ba lần cạnh kia thì cạnh ngắn hầu như không đáng kể: $\sqrt{3^2+1^2} = 3{,}16$. Bạn có thể quên nó đi. Khi hai cạnh dài gần bằng nhau, đó là lúc phải nghĩ đến cả hai.

## Làm sao tách được hai phần {#sec:qst-apart}

Bạn chỉ thấy cạnh dài. Muốn tìm hai cạnh ngắn, bạn cần hai kiểu lặp lại, và người ta hay lẫn lộn hai kiểu này.

Ở kiểu thứ nhất, *một* mẫu được phân tích đi phân tích lại: một túi được nghiền thành bột mịn, trộn đều, rồi đo mười phần mẫu lấy từ đó. Chỗ khác nhau duy nhất là phương pháp, vậy bạn được $s_\text{meth}$. Ở kiểu thứ hai, *mười mẫu* được lấy từ thửa ruộng, và mỗi mẫu đo một lần. Bây giờ cả hai nguyên nhân cùng tác động, và bạn được $s$. Còn lại chỉ là một phép trừ, trừ các bình phương.

::: example ex:qst-split (Thửa ruộng thêm vào bao nhiêu)
Mười phần của một mẫu đất đã trộn kĩ phân tán 1,0 mg/kg. Mười mẫu từ mười chỗ trong thửa ruộng, mỗi mẫu đo một lần, phân tán 2,6 mg/kg. (Các con số do chúng tôi đặt ra.) Độ phân tán do lấy mẫu là bao nhiêu?

$$ s_\text{samp} = \sqrt{\qty{2.6}{}^2 - \qty{1.0}{}^2} = \sqrt{\qty{5.76}{}} = \qty{2.4}{} \text{ mg/kg.} $$

Đó không phải là 1,6. Nếu lấy 2,6 trừ 1,0 thì bạn quên mất góc vuông, và bạn nghĩ thửa ruộng đều hơn thật.
:::

Một bản báo cáo viết "đo năm lần" không cho bạn biết đó là kiểu lặp lại nào. Nếu cả năm lần đều lấy từ cùng một bình thì độ phân tán nhỏ là lời khen dành cho cái bình.

## Trở lại con tàu {#sec:qst-back}

Bây giờ bạn đọc lại được @fig:qst-shares. Ba phần của ngô là $214{,}0$; $56{,}3$ và $4{,}6$, tính bằng (µg/kg)². Phần thứ hai, ở đây gọi là chia mẫu, gồm việc nghiền và việc chọn 50 g. Các con số này đã là bình phương, nên bạn được phép cộng chúng, và được phép thay một số rồi xem điều gì xảy ra.

| Việc có thể làm | Lấy mẫu | Chia mẫu | Phân tích | $s$ theo µg/kg |
| --- | --- | --- | --- | --- |
| hôm nay, một mẫu 1,13 kg | 214,0 | 56,3 | 4,6 | 16,6 |
| một thiết bị hoàn hảo | 214,0 | 56,3 | 0 | 16,4 |
| bốn mẫu 1,13 kg, nghiền chung | 53,5 | 56,3 | 4,6 | 10,7 |
| một mẫu 20 kg | 12,1 | 56,3 | 4,6 | 8,5 |

Thiết bị hoàn hảo, thứ không ai mua được, bớt đi một phần trăm. Cái túi to hơn làm độ phân tán còn một nửa. Và sau đó, hãy nhìn xem bây giờ phần nào lớn nhất: việc nghiền. Vậy khoản tiền tiếp theo dành cho một máy nghiền tốt hơn, hoặc cho một phần bột lớn hơn. Công việc cứ thế mà đi, lúc nào cũng nhắm vào cạnh dài nhất, và bạn dừng khi con số đã đủ tốt cho câu hỏi.

Ngoài đời, $8{,}5$ µg/kg vẫn là một nỗi ngờ lớn khi giới hạn là 20. Vì thế những người đặt quy định không chỉ đặt giới hạn. Họ còn ghi rõ xiên lấy mẫu phải cắm ở bao nhiêu chỗ và phải gom được bao nhiêu kilôgam. Quy định về cái túi là một phần của giới hạn.

## Một nồi từ bốn mẫu {#sec:qst-pool}

Bốn mẫu là bốn lần đi. Có phải cũng là bốn lần phân tích không? Không. Người ta có thể nghiền chung cả bốn rồi phân tích hỗn hợp một lần, và cái nồi chung ấy có trung bình của cả bốn (@fig:qst-pool). Với $n$ mẫu trong một nồi

$$ s^2 = \frac{s_\text{samp}^2}{n} + s_\text{meth}^2 . $$ {#eq:qst-pool}

::: figure fig:qst-pool {fig=a1-01-pool-of-four width=1}
Bốn mẫu, phân tích từng mẫu hoặc phân tích từ một nồi chung. Trung bình như nhau. Nồi chung chỉ tốn một lần phân tích, và nó không nói gì về việc bốn mẫu khác nhau đến đâu.
:::

Nếu phương pháp tốt hơn việc lấy mẫu nhiều thì cách này gần như tốt bằng bốn lần phân tích, với một phần tư giá tiền. Nhưng hãy nhìn trong hình xem bạn mất gì. Một trong bốn mẫu có 70 mg/kg, mà giới hạn là 50. Nồi chung nói 28, và ai cũng ngủ ngon. Trung bình là câu trả lời đúng cho câu "Trong thửa ruộng có bao nhiêu?" và là câu trả lời sai cho câu "Có góc nào xấu không?".

Bạn thấy chuyện này dẫn về đâu: về động từ đầu tiên. Bạn có được trộn các mẫu hay không là tuỳ câu hỏi mà người ta đã đặt ra.

::: check chk:qst-where-to-spend
@fig:qst-check-spend có ba tam giác từ ba phòng thí nghiệm.

1. Phòng nào trong ba phòng nên mua thiết bị tốt hơn?
2. Phòng nào nên lấy nhiều mẫu hơn?
3. Ở phòng thứ ba, cả hai cạnh đều là 3 phần trăm. Tổng trở thành bao nhiêu nếu bạn làm một cạnh còn một nửa? Nếu làm cả hai cạnh còn một nửa?
:::

::: figure fig:qst-check-spend {fig=a1-01-check-where-to-spend width=1}
Cho phần tự kiểm tra. Cạnh nằm ngang là lấy mẫu, cạnh dựng đứng là phương pháp, cả hai theo phần trăm.
:::
