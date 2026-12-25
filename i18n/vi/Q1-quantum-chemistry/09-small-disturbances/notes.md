---
title: Ghi chú
source: content/Q1-quantum-chemistry/09-small-disturbances/notes.md
source_hash: 9e57f77e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phương pháp này già hơn nguyên tử của các nhà hoá học. Cơ học về các đường đi đã có nó từ trước, cho một vật chuyển động theo cách đã biết và bị một cái khác kéo một chút. Erwin Schrödinger nhắc đến điều này trong bài báo thứ ba của mình năm 1926. Ông dựng bậc một cho các sóng, nói rằng các bậc tiếp theo cũng đi theo cách ấy, và xét cả trường hợp các mức bằng nhau [@schrodinger1928].
:::

::: note {for=history}
Mục đích của bài báo ấy là sự tách vạch mà Johannes Stark đã thấy năm 1913 [@stark1913]. Chúng tôi đọc bản dịch tiếng Anh năm 1928. Bài báo của chính Epstein năm 1916 thì chúng tôi chưa đọc. Chúng tôi biết nó qua những gì Schrödinger nói về nó. Với bức thư của Stark, chúng tôi đọc phần đầu, trên trang của tạp chí.
:::

::: note {for=history}
Stark nhận Giải Nobel Vật lí của năm 1919. Từ năm 1924, ông ủng hộ Hitler, và ông là một trong những người đứng đầu một phong trào muốn đuổi các nhà vật lí Do Thái ra khỏi các viện của Đức [@wikipediastark2026]. Phép đo của ông tốt, và ông đã gây hại lớn cho người khác. Một cuốn sách dùng tên ông thì nên nói cả hai điều.
:::

## Các con số đến từ đâu

Các con số cho cái hộp, cho hydrogen và cho cặp mức là do chúng tôi tự tính. Hộp có sàn nghiêng và hộp có bướu được giải theo hai cách: bằng một ma trận gồm nhiều đường sin, và bằng những đoạn của nghiệm chính xác được ghép khớp với nhau. Độ phân cực hoá của hydrogen được tìm bằng tổng qua các trạng thái, bằng đám mây chính xác, và từ một ma trận lớn trong một trường yếu. Các hệ số của @eq:nud-long-series được tính lần lượt từng bậc bằng phân số của các số nguyên. Bậc hai cho hai electron ở một hạt nhân, −0,1577 hartree, đến từ một phép tính với 50 hàm có chứa khoảng cách giữa hai electron.

Đơn vị của trường, $\qty{5.142e11}{V/m}$, hartree và bohr là các giá trị của CODATA 2022 [@codata2022]. Năng lượng của các ion và các khoảng chênh nhỏ trong hydrogen lấy từ Cơ sở dữ liệu phổ nguyên tử của NIST [@kramida2024]. Bảng của bài thực hành với số liệu ở trong thư mục dữ liệu `soft-atoms`, cùng với chương trình nhỏ lấy các giá trị của nó về.

## Một câu hỏi còn mở

Làm sao cộng một chuỗi trở nên xấu? Với hydrogen trong trường, người ta biết những cách viết lại các số hạng để tổng cho mức đúng, và cả thời gian cho đến khi electron ra đi. Với một phân tử có nhiều electron, hai bậc đầu được dùng hằng ngày, với trường trung bình của Chương 13 làm bài toán chưa bị nhiễu loạn. Các bậc tiếp theo giúp ích hay làm hại thì không ai biết trước khi thử, và mỗi phân tử mỗi khác. Một phép thử rẻ cho biết trước điều đó sẽ rất đáng giá.

## Đi tiếp đến đâu

Chương 10 lấy hai mức bằng nhau ở hai proton, và sự trộn hết mức của @sec:nud-full-mixing làm nên một liên kết. Chương 12 đặt một nguyên tử khác vào một vòng carbon (cacbon), và bậc một cho biết nó đáng kể ở chỗ nào. Tập Q2 dùng bậc hai cho phần lực đẩy giữa các electron mà Chương 13 bỏ ra ngoài. Tập Q3 để trường dao động theo thời gian, và khi ấy nó làm electron nhảy. Tập Q7 tính lực hút giữa hai nguyên tử khí hiếm.

## Những cuốn sách khác

Bốn bài báo của Schrödinger nằm trong một tập tiếng Anh năm 1928, và có thể đọc nó trên các trang của Internet Archive [@schrodinger1928]. Bài thứ ba bắt đầu với ý nghĩ đơn giản rồi trở nên khó. Với ma trận 2×2, hãy trở lại Tập F1, Chương 9, và Chương 7 của tập này.

## Để trò chuyện

1. Một người bạn nói: "Mọi thứ hoá học tính ra đều là gần đúng, vậy không có gì trong đó là chắc chắn." Bạn trả lời thế nào, với hai bức tường của @ex:nud-hydrogen-in-a-field trong tay?
2. Còn ở những việc nào khác bạn dùng một bài toán đã giải và thêm một chút? Hãy nghĩ đến một công thức nấu ăn cho bốn người khi có năm người đến, hoặc một tấm bản đồ và một con đường đang bị chặn.
3. Hai người có ý kiến gần như nhau, và một người bị đẩy nhẹ. Khi nào một cú đẩy nhỏ thay đổi được nhiều? So với hai mức thì phép so sánh này có công bằng không, và đến đâu thì nó thôi đúng?

Và một điều để kể lại. Hãy hỏi một người ở nhà xem quả bóng bay có điện tích làm gì với một mẩu giấy không có điện tích, và vì sao. Rồi kể câu chuyện về đám mây biết nghiêng, với hai hình vẽ: một nguyên tử tròn, và một nguyên tử có hai đầu trong một trường mạnh hơn ở một bên.
