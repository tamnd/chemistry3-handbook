---
title: Từ một mong muốn đến một câu hỏi
source: content/A3-instrumental-analysis/14-choose-your-instrument/01-from-a-wish-to-a-question.md
source_hash: de561123
translator: agent:vi-2026-12
reviewed_by: ""
---

## Năm con số trước khi nghĩ đến máy {#sec:pik-five-numbers}

"Trà này có tốt không?" Đó là một mong muốn. Không cái máy nào trả lời được, vì không cái máy nào biết người hỏi hiểu chữ tốt ra sao.

Hãy hỏi lại. Tốt để làm gì? Người ấy nói: "Tôi muốn biết một cốc trà này có nhiều caffeine hơn cốc cà phê buổi sáng của tôi không." Thế đã khá hơn. Bây giờ bạn biết chất nào, và biết rằng sẽ có một phép *so sánh*. Nếu cà phê có nhiều gấp đôi thì một câu trả lời sai số một phần năm cũng cho thấy điều ấy.

Cứ hỏi tiếp cho đến khi có năm câu trả lời, và cố cho mỗi câu một con số:

1. *Cái gì?* Chất nào hay nguyên tố nào, trong mẫu nào?
2. Bạn dự đoán có *khoảng bao nhiêu*? Một phần trăm, một phần nghìn, một phần triệu?
3. Câu trả lời phải *chắc đến đâu*? Nó được phép sai bao nhiêu?
4. Sẽ có *bao nhiêu mẫu*, hôm nay và tháng sau?
5. *Khi nào phải xong*, và với bao nhiêu tiền?

::: figure fig:pik-wish-and-question {fig=a3-14-wish-and-question width=1}
Một mong muốn đi vào ở bên trái, và năm con số đi ra ở bên phải. Không con số nào là tên của một cái máy.
:::

Câu trả lời thứ ba là câu người ta hay quên. Nó cũng là câu quyết định nhiều nhất. Nếu con số về trà được phép sai một phần tư thì một cách rẻ tiền là đủ. Nếu nó chỉ được phép sai một phần trăm thì bạn cần nhiều cốc, các dung dịch chuẩn tốt và một ngày dài.

Làm sao tìm ra sai số được phép? Đừng hỏi "có thể tốt đến đâu?" Hãy hỏi "người ta sẽ *làm gì* với con số ấy?" Nếu câu trả lời 20 và câu trả lời 25 dẫn đến cùng một việc thì sai số 5 chẳng hại gì. @sec:vad-question-to-number đã làm điều này với một ranh giới không được vượt qua. Ở đó quy tắc là: sai số được phép bằng một phần ba khoảng cách đến ranh giới @eq:vad-third.

::: figure fig:pik-five-numbers {fig=a3-14-five-numbers width=1}
Năm câu trả lời cho ba người ở quầy. Các con số ở hàng thứ ba có được nhờ hỏi xem người ta sẽ làm gì với kết quả.
:::

## Một loại trà, hai câu hỏi {#sec:pik-one-tea-two-questions}

Ở đây có một cái bẫy. Người khách nói: "Tôi muốn biết trong trà có bao nhiêu caffeine." *Trà* là gì?

Đó có thể là chất lỏng trong đúng cái cốc này. Khi ấy bạn lấy ra một ít rồi đo, và thế là xong. Đó cũng có thể là "một cốc trà này, như sáng nào tôi cũng pha". Đấy là một câu hỏi khác. Cốc trà ngày mai sẽ không giống hệt: một thìa lá khác, thêm một phút, nước nóng hơn một chút.

Trong một nghiên cứu năm 2025, cùng một loại trà xanh được pha hai lần theo cùng một cách. Hai lượng caffeine phân tán 12,7 phần trăm của trung bình [@ayakdas2025]. Một cái máy tuyệt vời tìm ra lượng caffeine trong một cốc với sai số vài phần trăm. Ở đây nó chẳng giúp được gì, vì chính *các cốc* khác nhau. Muốn trả lời câu hỏi thứ hai, bạn phải pha thêm cốc.

Bao nhiêu cốc? Giả sử một cốc phân tán 12,7 phần trăm, và toàn bộ phần việc với máy có sai số 3 phần trăm (một mô hình). Trung bình của $n$ cốc có sai số

$$ u = \sqrt{\frac{\qty{12.7}{}^2}{n} + 3^2}\ \text{phần trăm}. $$ {#eq:pik-cups}

Một cốc cho 13 phần trăm, hai cốc cho 9,5, bốn cốc cho 7,0 và chín cốc cho 5,2. Nếu ± 10 phần trăm là đủ thì hai cốc là được. Con số phân tán này lấy từ *một* cặp cốc, nên bản thân nó cũng chỉ là một chỉ dẫn thô.

Hãy nhìn xem điều gì vừa xảy ra. Câu hỏi thứ nhất cần một cốc và một lượt đo. Câu hỏi thứ hai cần ít nhất hai cốc. Cái máy thì vẫn là một. Lời văn của câu hỏi đã làm thay đổi kế hoạch, và nếu chỉ nhìn cái máy thì không ai thấy được điều ấy.

::: law law:pik-rule (Điều gì đứng trước) {lean="none: một quy tắc của nghề, không phải một phát biểu toán học"}
Khi chọn máy, hãy xem ba điều trước khi xem giới hạn phát hiện của nó: sai số mà câu trả lời được phép có, nền mẫu, và số mẫu. Giới hạn chỉ quan trọng khi lượng bạn dự đoán nằm gần nó.
:::

"Gần" ở đây là dưới khoảng mười lần giới hạn. Ở gần giới hạn, nhiễu của mẫu trắng chiếm một phần lớn số đọc. Ở cao hơn nhiều thì nhiễu ấy không còn đáng kể. @sec:det-low-enough đã kể câu chuyện này với sắt trong nước máy.

::: check chk:pik-better-question
Hãy nhìn @fig:pik-check-better-question.

1. Câu hỏi nào trong ba câu có thể đem đo ngay như nó được viết?
2. Mỗi câu trong hai câu còn lại thiếu điều gì?
3. Bạn của bạn muốn biết "lượng sắt trong con sông". Hãy hỏi lại hai câu.
:::

::: figure fig:pik-check-better-question {fig=a3-14-check-better-question width=1}
Dùng cho @chk:pik-better-question. Ba người hỏi về nước.
:::
