---
title: Bốn ý nghĩ trấn an quá sớm
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/06-wrong-about-trueness.md
source_hash: 43cd1588
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi ý nghĩ trong bốn ý nghĩ dưới đây khiến bạn thôi tìm quá sớm. Chúng không ngớ ngẩn. Mỗi ý đúng về một chuyện nào đó, và biết là chuyện gì thì có ích. Hãy trả lời câu hỏi trong khung trước khi đọc tiếp.

::: misconception mis:tru-agreement (Các kết quả gần nhau chưa có nghĩa là kết quả đúng)
Ba lần phân tích một mẫu cho 54,8; 55,3 và 54,6. (Các con số là do chúng tôi đặt ra.) Kết quả ấy có dễ đúng hơn kết quả của một phòng thí nghiệm có 50, 58 và 55 không?

Bạn có thể thử điều này trên 18 phòng thí nghiệm có thật. NIST gửi cho tất cả cùng một thứ bơ đậu phộng, trong đó họ đã đo cadmium rất cẩn thận: 55,9 ± 0,9 µg/kg [@barber2020, Table 2-2]. Mỗi phòng gửi lại ba kết quả. @fig:tru-agree-and-off vẽ độ phân tán của ba kết quả về phía phải, và khoảng cách từ trung bình của chúng đến giá trị của NIST về phía trên. Nếu các kết quả gần nhau có nghĩa là kết quả đúng, thì các chấm bên trái phải nằm gần đường đứt nét. Chúng không nằm như thế. Phòng D022 có độ phân tán nhỏ, 1,2 µg/kg, mà trung bình thấp quá 12,6. Chín phòng có các kết quả gần nhau nhất thường lệch 2,6, còn chín phòng kia lệch 2,2. (Hãy lấy khoảng cách đứng giữa trong chín khoảng cách.) Hai phòng phân tán nhiều nhất thấp quá 5,9 và 8,8. Vậy độ phân tán rộng là một lời cảnh báo, còn độ phân tán hẹp chẳng hứa hẹn gì.

Các kết quả gần nhau cho thấy một bàn tay vững. Điều đó đáng có, vì thiếu nó thì bạn chẳng thấy được một độ chệch nhỏ nào. Nhưng nó mới chỉ là nửa đầu, như bốn cái cân của @sec:four-targets cho thấy.
:::

::: figure fig:tru-agree-and-off {fig=f3-04-agree-and-off width=0.85}
Cadmium trong một thứ bơ đậu phộng, 18 phòng thí nghiệm, mỗi phòng ba kết quả. Còn bốn phòng nữa tham gia nhưng không có ở đây. Một phòng chỉ gửi hai kết quả, và hai phòng không gửi con số nào mà chỉ ghi "nhỏ hơn". Phòng cuối cùng phân tán 28 và thấp quá 39, và báo cáo đánh dấu nó là một kết quả có thể lạc loài. Số liệu: [@barber2020, Table 2-2].
:::

::: misconception mis:tru-more-digits (Hiện nhiều chữ số hơn không làm con số đúng hơn)
Một cái cân trong bếp hiện 150 g cho quả táo, và một cái khác hiện 153,27 g. Cái nào gần giá trị thật hơn?

Bạn không nói được. Trong cả hai hình ở @fig:tru-more-digits, hai cái cân đều hiện như thế, mà mỗi lần một cái khác đúng. Các chữ số cho biết cân chia câu trả lời của nó mịn đến đâu. Người làm ra cân quyết định điều đó, và chúng chẳng tốn bao nhiêu. Nếu số không của cái cân thứ hai sai đi 3 g, thì mọi chữ số mịn màng của nó là chữ số mịn màng của một con số sai. Điều mà nhiều chữ số hơn thật sự cho bạn là dễ *nhìn thấy* độ chệch hơn, một khi bạn đặt lên đĩa một khối lượng đã biết (@sec:tru-known-value).
:::

::: figure fig:tru-more-digits {fig=f3-04-more-digits width=1}
Hai cái cân và một quả táo. Cái hộp là số hiện có ít chữ số, còn đường mảnh là số hiện có nhiều chữ số. Đường đứt nét là khối lượng của quả táo, thứ mà bạn không nhìn thấy. Ở (a) cái cân ít chữ số đúng, ở (b) thì cái kia đúng. Các con số là do chúng tôi đặt ra.
:::

::: misconception mis:tru-calibrated (Đã hiệu chuẩn không có nghĩa là chính xác tuyệt đối)
"Nhiệt kế này đã được hiệu chuẩn." Vậy bạn có tin được mọi con số nó hiện không?

Hãy hỏi khi nào, ở chỗ nào trên thang, và tốt đến đâu. Hiệu chuẩn là so một dụng cụ với những giá trị đã biết, ở vài điểm và trong một ngày. Giữa hai điểm, bạn giả sử rằng không có chuyện gì lạ, và từ ngày ấy đến nay dụng cụ có thể đã trôi đi (@fig:tru-calibrated-at-points). Các giá trị đã biết có độ không đảm bảo của riêng chúng, và số hiệu chính thu được cũng vậy (@sec:tru-doubt-of-correction). Một giấy chứng nhận tốt nói đủ những điều này. Riêng chữ "đã hiệu chuẩn" thì chỉ nói rằng có người đã xem qua.
:::

::: figure fig:tru-calibrated-at-points {fig=f3-04-calibrated-at-points width=0.85}
Sai số của một nhiệt kế đã được kiểm tra ở ba điểm (các chấm). Giấy chứng nhận cho các chấm, và người dùng nối chúng bằng các đoạn thẳng. Hai đường cong là sai số thật, vào ngày kiểm tra và một năm sau. Các con số là do chúng tôi đặt ra.
:::

::: misconception mis:tru-blank-waste (Mẫu trắng không phải là một mẫu bỏ phí)
Bạn có thời gian cho mười lần phân tích và có chín mẫu. Một người bạn nói: "Làm hai lần một mẫu đi, còn hơn là làm một cái bình chẳng có gì." Bạn ấy nói đúng không?

Lần phân tích thứ hai của một mẫu cho bạn biết về độ phân tán. Mẫu trắng cho bạn biết về một thứ có mặt trong cả chín kết quả (@sec:tru-blank). Trong lần chuẩn độ ở @ex:tru-blank, nó là 0,7 phần trăm, lớn hơn nhiều so với độ phân tán của buret, và lặp lại mẫu nào cũng không thấy được nó. Nếu bạn chưa bao giờ làm mẫu trắng cho phương pháp này, hãy làm một mẫu. Nếu bạn đã làm hai mươi mẫu và chúng luôn như nhau, thì hôm nay bạn ấy có thể đúng.
:::
