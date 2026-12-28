---
title: Ghi chú
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/notes.md
source_hash: 86f12a67
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Những chương trình nhỏ thuộc dự án này tính ra các đường thẳng, các bước, các chiều cao và các đường cong. Phép rửa với $K$ = 1,2, hai hệ số $k_\mathrm{g}$ và $k_\mathrm{w}$, 100 m² bề mặt vòng, các tốc độ, các tỉ số của acid, các nhiệt độ trong vòng kín và mọi cái giá là số tròn của chính chúng tôi.

Những con số sau đây không phải của chúng tôi. Hằng số Henry của mười chất khí lấy từ một bộ sưu tập lớn, để mở [@sander2023]. Với phần lớn chất khí, bộ này liệt kê nhiều giá trị, và chúng tôi lấy một dòng cho mỗi chất. $K$ của @ex:abx-biogas được tính từ dòng của carbon dioxide. Một số nhà máy thật thuộc loại này làm việc dưới 10 °C và mỗi lít nước mang đi 2,5 đến 3 g carbon dioxide [@wikipediabiogas2026]. Lượng nước ít nhất của chúng ta, ở 25 °C và 10 bar, sẽ mang 6 g. Tháp thật dùng nhiều hơn lượng ít nhất, và chúng tôi không biết con số 2,5 đến 3 g ấy ứng với áp suất nào.

Sự sặc trong @fig:abx-pressure-before-flooding là một mô hình của chính chúng tôi. Một màng nước chảy xuống trên các vách phẳng, khí cọ vào nó theo số hạng quán tính của định luật tầng hạt ở Chương 6, và màng nước chiếm chỗ của khí. Mô hình bỏ qua giọt, sóng và những chỗ các vòng chạm nhau. Giới hạn của nó là chỗ không còn tìm được một màng nước chảy ổn định nữa. Đừng xây thứ gì dựa vào nó.

## Những gì chúng tôi chưa mở

Các sách gọi @eq:abx-kremser là công thức Kremser. Chúng tôi không tìm thấy bài báo nào mang tên này mà chúng tôi mở được, và cách suy ra ở đây là của chính chúng tôi. Còn ba bài báo nữa mà chúng tôi chỉ biết qua nhan đề. Năm 1924, Lewis và Whitman viết về việc một chất khí đi vào qua hai lớp màng [@lewiswhitman1924]. Năm 1935, Chilton và Colburn viết về một cách thiết kế tháp có vật đệm [@chiltoncolburn1935]. Năm 1938, ba tác giả báo cáo tháp đệm bị sặc ở những tốc độ nào [@sherwood1938].

Những gì chúng tôi nói về các vòng, amine, bình trộn, khí sinh học và các nhà máy khí đốt xưa lấy từ những bài viết tổng quát. Chúng tôi chỉ đọc một phần của chúng, và chưa mở các bài báo ở phía sau.

## Đôi lời về từ ngữ

::: note {for=teachers}
Nhiều sách viết $m$ cho $K$ của chúng tôi, và $A$ cho hệ số rửa $\Phi$. Chúng tôi cần $A$ cho diện tích, và $\Phi$ còn dùng cho hai chất lỏng ở @sec:abx-liquid. Ở đó, có sách dùng $E$.

Hệ số tổng trong chương này nhìn từ phía khí. Cũng có thể nhìn nó từ phía chất lỏng. Khi ấy số đơn vị là một số khác, chiều cao của một đơn vị cũng khác, nhưng tích của chúng thì vẫn thế. Khi so hai cuốn sách, trước hết hãy xem mỗi cuốn đếm theo phía nào.

$N$ đếm các cú nhảy và $N_\mathrm{tu}$ đếm các đoạn trượt. Người học hay coi chúng là cùng một số, vì trong các ví dụ quen thuộc cả hai đều gần 5. Hãy để họ tính cả hai cho $\Phi$ = 3, rồi cho $\Phi$ = 1.
:::

## Chương này dẫn đến đâu

Chương 12 cho một chất khí ở lại trên bề mặt của một chất rắn, và ở đó tầng hạt đầy dần từ một đầu. Tập A3 dùng tỉ số giữa hai chất lỏng ở một pH chọn trước. Tập T6 có chất khí phản ứng ngay trong màng. Tập T10 lấy kim loại ra khỏi nước bằng một chất lỏng thứ hai. Carbon dioxide của các nhà máy điện, cùng với chi phí, có trong Tập T21 và Tập E16.

## Các sách khác

Nếu bạn mở một cuốn sách khác, trước hết hãy nhìn đường thẳng và đường cong, rồi mới nhìn công thức. Nhiều sách mở đầu bằng các giản đồ cho chiều cao của một đơn vị, mỗi vật đệm một giản đồ. Đó là những công thức thực nghiệm, mỗi công thức có phạm vi của nó. Bức tranh của chương này cho bạn biết cần giản đồ nào: cái cho phía khí, hay cái cho phía chất lỏng.

## Hãy trò chuyện

1. Một thành phố của thế kỉ 19 đã bán thứ mà các tháp rửa của nó lấy ra. Hãy nêu một khí thải ngày nay có chứa thứ mà sẽ có người mua. Ai phải đồng ý?
2. "Nhà máy của chúng tôi sạch, chúng tôi rửa ra hết." Bạn hỏi tiếp những câu gì?
3. Suốt ngày, cơ thể bạn lấy oxygen từ không khí vào một chất lỏng. Tháp ở đâu, các vòng là gì, và cái gì đóng vai amine?

Và một trò để cả lớp cùng làm. Hãy bày @lab:abx-counters-in-bowls ra cùng với khung an toàn của nó, và để mỗi người viết lời đoán cho cả hai cách lên một mẩu giấy. Rồi cho hai nhóm thi với nhau, mỗi nhóm một cách.
