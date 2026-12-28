---
title: Ghi chú
source: content/Q1-quantum-chemistry/14-what-is-missing/notes.md
source_hash: 0d78fb03
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1934, Wigner đã nghĩ về phần năng lượng này, cho các electron trong một kim loại. Cái tên *năng lượng tương quan* đến sau, với Löwdin năm 1955 [@wikipediaelectroniccorrelation2026]. Với bài báo của Löwdin, chúng tôi chỉ biết tên bài [@lowdin1955].
:::

::: note {for=history}
Năm 1927, Heitler và London bắt đầu từ đầu bên kia: với hai nguyên tử, mỗi nguyên tử một electron (Chương 11). Hàm của họ có đủ phần "quyết định" và không có chút "né nhau" nào. Một định thức thì không có cả hai. Vậy hai bức tranh cũ của $\ce{H2}$ là hai phía của @fig:mis-two-by-two-for-h2, và một lần trộn nối chúng lại.
:::

## Các con số của chúng tôi

Mọi phép tính của chương này do chúng tôi làm riêng cho sách này bằng chương trình PySCF, và phần lớn nằm trong `data/Q1/bonds-hf`. Một chương trình so các con số in ra với các bảng, và chưa có người nào làm việc ấy.

- *Một định thức* nghĩa là trong một phân tử, hai chiều spin có orbital như nhau, còn trong một nguyên tử thì các orbital được phép khác nhau. Khi ấy spin của nguyên tử không hoàn toàn thuần khiết, và năng lượng của nó không có phép sửa nào cho việc này.
- *Chùm tương tác* nghĩa là các thay đổi đơn và đôi cùng một ước lượng cho các thay đổi ba, gọi là CCSD(T). Với các liên kết, những electron bên trong không tham gia. Với phần còn thiếu của một nguyên tử, chúng có tham gia.
- *Tất cả các cấu hình* là tất cả những gì bộ hàm đã nêu tên tạo ra được. Với hai electron thì việc ấy dễ. Với nước, bộ 6-31G nhỏ, và năng lượng của nó còn xa năng lượng chính xác.
- *Các độ sâu đo được* là nhiệt tạo thành ở 25 °C [@cox1989], đưa về 0 K, cộng với dao động thấp nhất [@huberherzberg2026]. Các nguyên tử riêng rẽ của oxygen, fluorine, carbon và chlorine có vài mức nằm sát nhau vì spin của chúng. Chúng tôi không sửa cho điều đó. Nó làm một độ sâu thay đổi vài phần trăm electronvolt.
- Các con số cho $\ce{H2}$ với hai hàm được tính bằng tay từ tấm thẻ của Chương 13, và bằng một chương trình.

## Một câu hỏi còn bỏ ngỏ

Với nhiều phân tử, người ta đoán được những cấu hình nào đáng kể, còn với những phân tử khác thì không. Hợp chất có vài nguyên tử kim loại, một số trạng thái sau khi hấp thụ ánh sáng, và những liên kết đứt từng đôi một có hàng chục hay hàng nghìn trọng số lớn. Với chúng, đến nay chưa có phương pháp nào vừa đúng, vừa nhanh, vừa dễ dùng. Máy tính lượng tử có giúp được ở đây không, và khi nào, hiện nay chưa ai biết.

## Đọc tiếp ở đâu

Tập Q2 đưa một định thức vào công việc hằng ngày: bộ hàm nào, hình dạng nào, sai số nào. Tập Q3 đưa các cấu hình trở lại theo một thứ tự khôn ngoan. Tập Q4 làm việc với mật độ. Tập Q7 có trường hợp mà phần còn thiếu là *tất cả* những gì đang có: hai phân tử giữ lấy nhau mà không có liên kết nào.

## Những cuốn sách khác

Để đi tiếp từ đây, hãy tìm một giáo trình trình bày lần lượt các phương pháp của hàm sóng và bắt đầu bằng phương pháp Hartree-Fock. Hãy chọn cuốn có bài tập, và làm lại phân tử hydrogen trong bộ hàm nhỏ nhất. Nếu bạn thích tranh và những điều còn ngờ hơn là chương trình, hãy bắt đầu bằng bài báo về các orbital và các phép đo [@truhlar2019].

## Hãy nói chuyện về điều này

1. Một phương pháp cho một độ dài hoàn hảo vì một lí do sai. Với phân tử này, đó có phải là một phương pháp tốt không?
2. "Orbital chỉ là toán học." Tuổi trung bình của một lớp có phải cũng chỉ là toán học không?
3. Không ai tính được benzene một cách chính xác, ngay cả trong một bộ nhỏ. Vậy ta biết năng lượng của benzene theo nghĩa nào?

Và một điều để cho người khác xem. Hãy đưa cho hai người bạn một cái bảng có mười chiếc ghế đánh số, mỗi người một tờ giấy, và để một bức vách giữa họ. Mỗi người viết ra một chiếc ghế, làm nhiều lần. Đếm xem hai người chọn cùng một chiếc bao nhiêu lần. Rồi bỏ bức vách đi và cho họ tránh nhau. Trò chơi thứ nhất là một định thức.
