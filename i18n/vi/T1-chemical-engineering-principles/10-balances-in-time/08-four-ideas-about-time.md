---
title: Bốn ý nghĩ sai về thời gian
source: content/T1-chemical-engineering-principles/10-balances-in-time/08-four-ideas-about-time.md
source_hash: fedc800a
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mỗi khung, hãy dừng lại sau câu hỏi và trả lời trước khi đọc tiếp.

::: misconception mis:tim-level-follows-flow (Mực nước không đi theo dòng vào)
Dòng vào của một cái bể nhỏ dần suốt buổi chiều. Mực nước làm gì?

Chưa thể nói được. Nếu dòng vào vẫn còn nằm trên dòng ra thì mực nước lên, chỉ là lên chậm hơn (@fig:tim-error-level-copies-flow). Nhiều người vẽ mực nước như một bản chép của dòng vào: dòng xuống, mực nước xuống. Trong một nghiên cứu với 173 sinh viên của hai trường đại học nổi tiếng, chỉ 44 phần trăm tìm ra lúc cửa hàng đông nhất, dù gần như ai cũng đọc được các dòng [@cronin2009]. Lượng chứa không đi theo *dòng chảy*. Nó đi theo *hiệu* của các dòng, và nó là tổng của hiệu ấy theo thời gian (@sec:tim-two-flows).
:::

::: figure fig:tim-error-level-copies-flow {fig=t1-10-error-level-copies-flow width=1}
Dòng vào giảm, dòng ra giữ nguyên. Đường cong bị gạch chéo là ý nghĩ sai, một bản chép của dòng vào. Đường kia là lượng chứa.
:::

::: misconception mis:tim-clean-after-mean-time (Sau thời gian lưu trung bình, bể chưa sạch)
Cho 100 L nước sạch chảy qua một bể khuấy đều 100 L. Còn lại bao nhiêu muối?

37 phần trăm. Muối sẽ hết sạch nếu nước mới đẩy nước cũ đi trước mặt mình, như trong một ống nước. Trong bể khuấy đều, nước mới trộn với nước cũ và cũng ra đi (@fig:tim-error-mean-time-is-end). Ba bể nước vẫn để lại 5 phần trăm, và muốn còn một phần trăm bạn cần 4,6 bể (@sec:tim-mean-time).
:::

::: figure fig:tim-error-mean-time-is-end {fig=t1-10-error-mean-time-is-end width=1}
Đường bị gạch chéo là ý nghĩ sai: "đổ đầy nước một lần là sạch hết". Điều ấy đúng với một ống nước. Đường cong thì đúng với bể khuấy đều.
:::

::: misconception mis:tim-steady-means-nothing (Dừng không có nghĩa là không có gì xảy ra)
Mực nước trong một cái xô đã một giờ không nhúc nhích. Có phải vòi đang khoá?

Có thể. Nhưng cũng có thể vòi đang mở, và một chỗ rò lấy đi đúng chừng ấy. Chỉ nhìn mực nước thì bạn không phân biệt được. *Trạng thái dừng* nói rằng lượng chứa không đổi. Nó không nói gì về các dòng. Trong chính cơ thể bạn, mỗi ngày khoảng mười phần trăm lượng nước được thay (@sec:tim-lakes), mà cân nặng của bạn không cho thấy điều đó. @lab:tim-leaking-bottle được lập ra để thấy điều này.
:::

::: misconception mis:tim-double-flow-double-level (Dòng vào gấp đôi, mực nước chưa chắc gấp đôi)
Mực nước trong một bể bị rò đứng ở 5 cm. Người ta mở vòi cho dòng chảy gấp đôi. Mực nước đi đến đâu?

Đến 20 cm, nếu chỗ rò tuân theo quy tắc căn (@sec:tim-crossing). Gấp đôi chỉ đúng khi dòng ra là một *phần* cố định của lượng chứa, như muối trong bể khuấy đều hay carbon dioxide trong căn phòng (@thm:tim-to-rest). Vậy trước khi nhân đôi bất cứ thứ gì, hãy hỏi dòng ra phụ thuộc vào lượng chứa như thế nào.
:::

Về ý nghĩ thứ nhất, chúng tôi đã đọc một nghiên cứu. Về ba ý nghĩ kia, chúng tôi không tìm được nghiên cứu nào mà mình đã đọc. Chúng tôi đưa chúng vào đây vì đó là những lỗi mà các phép tính này dễ dẫn đến.
