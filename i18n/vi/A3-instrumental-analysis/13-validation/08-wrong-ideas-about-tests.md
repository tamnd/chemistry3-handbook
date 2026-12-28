---
title: Những quan niệm sai về các phép thử
source: content/A3-instrumental-analysis/13-validation/08-wrong-ideas-about-tests.md
source_hash: e44edbe8
translator: agent:vi-2026-12
reviewed_by: ""
---

Với hai ý đầu, chúng tôi đã tìm một nghiên cứu và không tìm được. Việc mọi người nghĩ như vậy là phỏng đoán của người viết. Với ý thứ ba thì đã có những nghiên cứu.

::: misconception mis:vad-good-name (Máy tốt thì không cần thử)
Nó có tên tuổi lừng lẫy, nó đắt hơn một chiếc ô tô, và nó có giấy chứng nhận. Vậy các con số của nó đúng, và thử nó là xúc phạm nó.

Máy trả lời đúng câu hỏi được đặt cho nó: lúc này có bao nhiêu ánh sáng đến. Nó không biết rằng có người đã đổ nhầm dung môi, rằng dung dịch chuẩn đã để một năm, hay rằng cái lọc giữ lại thứ gì. Ở @sec:vad-hot-day, cái máy hoàn hảo, mà caffeine thì thiếu.

Và ngay bên trong máy, mọi thứ cũng thay đổi. Cái cột ở @fig:vad-old-column cũng có giấy chứng nhận khi giao đến. Tờ giấy ấy đúng vào buổi sáng đầu tiên.

*Một câu tốt hơn:* "Tên tuổi cho tôi biết tôi có cái máy nào. Phép thử sáng nay cho tôi biết hôm nay nó làm được gì (@sec:vad-morning-test)."
:::

::: figure fig:vad-good-name {fig=a3-13-misconception-good-name width=0.9}
Một cái máy có ngôi sao vàng, một đường chuẩn hoàn hảo và một con số sai. Sai số đã vào từ trước khi đến máy, cùng với cái lọc.
:::

::: misconception mis:vad-high-r2 (R² cao thì phương pháp đúng)
0,9999 gần bằng 1, và 1 là hoàn hảo. Vậy phương pháp đúng đến 99,99 phần trăm.

Hãy làm một phép tính nhỏ. Lấy một đường chuẩn có $R^2 = 0{,}9999$, và dùng nó cho một loại trà mất một phần mười ở cái lọc. Kết quả thấp hơn sự thật 10 phần trăm. Bây giờ hãy làm cho các dung dịch chuẩn kém đi, để $R^2$ giảm xuống 0,999. Kết quả vẫn thấp hơn 10 phần trăm. Hai con số ấy không liên quan gì đến nhau (@fig:vad-line).

Và $R^2$ không phải là bao nhiêu phần sự thật. Nó so độ phân tán quanh đường thẳng với cả khoảng trải rộng của các điểm. Lấy các điểm cách xa nhau hơn thì nó tăng, dù không có gì tốt lên (@sec:fit-other-range).

*Một câu tốt hơn:* "Đường chuẩn thẳng với những dung dịch chuẩn tinh khiết. Điều gì xảy ra với mẫu của tôi thì tôi biết từ một lượng thêm đã biết (@sec:vad-known-addition)."
:::

::: misconception mis:vad-repeats-make-true (Đo lặp lại đủ nhiều thì trung bình sẽ đúng)
Một số đọc có thể sai, nhưng trung bình của một trăm số đọc thì phải đúng.

Sinh viên năm đầu học vật lí thường nhìn các số đọc theo một trong hai cách: mỗi số là một điểm riêng, hoặc tất cả là một bộ có trung bình và có độ trải rộng [@buffler2001]. Chúng tôi chỉ đọc phần tóm tắt. Cách thứ hai tốt hơn, và nó có thể dẫn vào một cái bẫy mới. Độ trải rộng cho thấy các số đọc nằm cách *nhau* bao xa. Nó không cho thấy tất cả chúng nằm cách sự thật bao xa.

Hãy nhìn @fig:vad-clouds. Nếu một nhóm đo lặp lại, chấm của nhóm tiến gần đường chéo hơn. Nó không tiến gần chỗ cắt nhau ở giữa. Một dung dịch chuẩn quá loãng thì một trăm lần vẫn quá loãng. Đo lặp lại làm $s_\text{in}$ nhỏ đi, và không chạm được vào $s_\text{between}$.

*Một câu tốt hơn:* "Đo lặp lại cho tôi biết tôi phân tán bao nhiêu. Còn tôi có đúng không thì phải nhờ dung dịch chuẩn của người khác cho biết (@sec:vad-two-numbers)."
:::
