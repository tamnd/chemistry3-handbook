---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/summary.md
source_hash: b5e0fc7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Chỗ nước của bạn nặng hơn 1,7 phần trăm, và có năm câu trả lời để chọn. Câu thứ năm đúng: với một ống tiêm và một cái cân nhà bếp, chỗ chênh như thế không có gì lạ. Bạn biết điều đó vì bạn đã lập một danh sách có năm dòng và cho mỗi dòng một độ lớn. Danh sách ấy còn nói cho bạn biết nên làm gì. Mười đồng xu đã dời kết quả đi, và một cốc nước thứ hai đã làm dòng lớn nhất biến mất.

- *Danh sách.* Viết công thức ra, và cho mỗi điều chưa chắc một chỗ trong đó, kể cả những điều bạn không hiệu chỉnh được (@mod:bud-inputs). "Sai số do con người" không có chỗ, vì nó không có độ lớn.
- *Hai cách để biết.* Bạn quan sát độ phân tán, hoặc bạn hỏi người biết (@def:bud-types). Một dòng không có con số nghĩa là số không, và đó là phỏng đoán táo bạo nhất.
- *Hình dạng.* Chỉ có giới hạn mà không biết gì thêm thì là một khối phẳng. Nếu khoảng giữa dễ xảy ra hơn, hãy lấy hình tam giác. Nếu chỉ có thể là giá trị này hoặc giá trị kia, hãy lấy hai gai.
- *Dòng lớn nhất.* Các bình phương cộng lại, nên một dòng bằng một phần ba dòng lớn nhất hầu như không đáng kể. Hãy sửa dòng lớn nhất, hoặc đổi câu hỏi để nó triệt tiêu.
- *Điều còn thiếu.* Danh sách chỉ chứa những gì người viết đã nghĩ đến. Một giá trị đã biết, độ phân tán của các lần đo lặp lại và một con đường thứ hai có thể cho thấy chỗ hổng của nó.

@fig:bud-summary-map vẽ con đường của một bảng thành phần, từ công thức đến buổi chiều tiếp theo.

::: figure fig:bud-summary-map {fig=f3-05-summary-map width=1}
Năm bước của một bảng thành phần, với cốc nước làm ví dụ. Mũi tên quay lại là phần mà nhiều người bỏ qua nhất.
:::

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng khi |
| ------------------------ | ------------ | ------------------------------ |
| $u = \frac{a}{\sqrt{3}}$ | @eq:bud-flat | bạn biết các giới hạn ±$a$ và không biết gì về bên trong |
| $u = \frac{a}{\sqrt{6}}$ | @eq:bud-triangle | khoảng giữa dễ xảy ra hơn hai mép, vì một lí do mà bạn nói ra được |
| $u = a$ | @sec:bud-two-spikes | giá trị thật nằm ở mép này hoặc ở mép kia |
| $u^2 = u_1^2 + u_2^2 + \dots$ | @eq:bud-shares | không đại lượng đầu vào nào phụ thuộc vào đại lượng khác; chỉ dùng phần trăm khi các đại lượng nhân hoặc chia cho nhau |
| $\frac{u_i^2}{u^2}$ | @eq:bud-shares | như trên; phần đóng góp của tất cả các dòng cộng lại bằng 1 |
| $\frac{\rho_1}{\rho_2} = \frac{D_1}{D_2}$ | @eq:bud-ratio | cả hai chất lỏng qua cùng một dụng cụ, trên cùng một cái cân, ở cùng một nhiệt độ |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $u_i$, $u$ | độ không đảm bảo đo chuẩn của một dòng, và của kết quả; ở đây phần lớn tính bằng phần trăm | @sec:two-ways-to-know |
| $a$ | một nửa bề rộng của khoảng giữa hai giới hạn, cùng đơn vị với đại lượng đầu vào | @sec:bud-flat |
| $k$ | hệ số trong công thức có giá trị tốt nhất là 1, không có đơn vị | @sec:bud-corrections |
| $D$, $J$ | số hiện của cân, và khối lượng của ca không, g | @sec:the-density-of-your-water |
| $V$ | thể tích theo các vạch, mL | @sec:bud-corrections |
| $\rho$ | khối lượng riêng, g/mL | @sec:a-formula-and-its-inputs |
| $s$, $N$ | độ lệch chuẩn của các lần đọc, và số lần đọc | @sec:bud-type-a |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và trả lời các câu này sau một ngày. Trong ngoặc là mục để đọc lại.

1. Làm thế nào để tìm ra một đại lượng đầu vào không có trong công thức? (@sec:bud-tree)
2. Ai có thể nói cho bạn biết về các vạch của một ống tiêm, và vì sao các lần đọc của chính bạn không làm được việc đó? (@sec:bud-type-b)
3. Nhà sản xuất ghi ±0,1 mL. Bạn phải quyết định điều gì trước khi con số ấy thành độ không đảm bảo đo chuẩn? (@sec:the-shape-of-not-knowing)
4. Vì sao một cái cân hoàn hảo hầu như không giúp được gì? (@sec:the-largest-line-rules)
5. Làm sao một ống tiêm có vạch sai vẫn so sánh tốt được hai chất lỏng? (@sec:bud-cancel)
6. Các lần đo lặp lại của bạn phân tán đúng như nói trước. Loại dòng bị thiếu nào vẫn có thể còn đó? (@sec:bud-three-tests)
