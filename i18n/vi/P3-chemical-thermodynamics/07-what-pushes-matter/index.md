---
title: Cái gì đẩy vật chất?
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/index.md
source_hash: 8a453b79
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pot-opening-three-cylinders {fig=p3-07-opening-three-cylinders width=1}
Nửa lít nước, nửa lít cồn, và thứ mà chúng cho khi ở chung, tại 20 °C. Đây là hình vẽ, với các thể tích được tính từ bảng năm 1913 [@osborne1913].
:::

Hơn một trăm năm liền, các chính phủ gặp rắc rối với một thứ đồ uống. Họ muốn đánh thuế phần cồn ở trong đó, chứ không đánh thuế phần nước. Nhìn một cái thùng thì không biết mỗi thứ có bao nhiêu. Nhưng cồn nhẹ hơn nước, nên người kiểm tra có thể cân một thể tích đã biết rồi tra phần còn lại trong một cái bảng. Khi ấy, mọi chuyện đều trông vào cái bảng [@osborne1913, page 330].

Ở Washington, Nathan Osborne, Elmer McKelvy và Henry Bearce làm một bảng mới. Họ làm khô cồn cho đến khi không còn dấu vết nào của nước, cân cồn rồi cho vào nước, và đo khối lượng riêng của 23 hỗn hợp cùng với cồn tinh khiết. Cuối cùng, họ không nghĩ ra được lí do nào cho một sai số lớn hơn 0,00004 g/mL [@osborne1913, page 428]. Chương này sẽ dùng trang bảng của họ, có 101 hàng, mỗi phần trăm một hàng.

Trong bảng ấy có một chuyện khó tin. Hãy nghĩ đến nửa lít nước và nửa lít cồn, đều ở 20 °C. Bảng cho khối lượng của mỗi thứ, 499,1 g và 394,7 g. Bảng cũng cho khối lượng riêng của hỗn hợp mà chúng tạo thành, 0,92652 g/mL. Chia ra, ta được thể tích 965 mL. Không phải một lít. Trên giấy, 35 mL đã biến mất, như trong @fig:pot-opening-three-cylinders.

Không có gì bị đổ, và không có gì bay vào không khí. Khối lượng vẫn là 893,8 g. Vậy một lít ấy không mất vật chất, nó mất chỗ. Mất chỗ của ai? Cồn bị ép lại, hay nước, hay cả hai? Câu hỏi nghe có vẻ ngớ ngẩn, vì trong hỗn hợp không ai chỉ được vào nước mà nói "phần này là của bạn". Vậy mà nó có câu trả lời, với một con số cho mỗi chất.

Cũng cách hỏi ấy sẽ làm được một việc lớn hơn. Ở Chương 6, năng lượng Gibbs cho ta biết cả một hệ đi về phía nào. Bây giờ ta hỏi năng lượng Gibbs ấy là của ai. Một mol nước góp vào đó bao nhiêu, trong một li rượu vang, trong một đám mây, trong một chiếc lá? Phần góp này có một cái tên và một chữ cái, $\mu$, và nó trả lời câu hỏi ở tên chương. Nhiệt đi đến nơi có nhiệt độ thấp hơn. Vật chất đi đến nơi có $\mu$ thấp hơn.

::: figure fig:pot-three-views-last-millilitres {fig=p3-07-three-views-last-millilitres width=1}
Một hỗn hợp, ba góc nhìn. Bạn thấy ít đi 35 mL. Các hạt nằm khít nhau hơn, trong một hình vẽ chỉ là phỏng đoán chứ không phải ảnh chụp. Các kí hiệu cho mỗi chất một thể tích riêng ứng với một mol.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói thế hoá học của một chất là gì, và đọc nó trên một đường cong như một độ dốc;
- đoán trước một giọt nước, một tinh thể hay một chất khí sẽ đi về phía nào, kể cả khi quy tắc "từ nơi nhiều đến nơi ít" bị sai;
- tính xem $\mu$ thay đổi bao nhiêu theo áp suất của chất khí hoặc theo nồng độ trong dung dịch loãng;
- tìm hai thể tích riêng phần của một hỗn hợp bằng một cái thước đặt theo tiếp tuyến, và dùng giá trị này để kiểm tra giá trị kia;
- tính cái giá của một ion đi qua bức tường có điện áp giữa hai bên.

## Bạn đã sẵn sàng chưa?

1. Ở nhiệt độ và áp suất không đổi, năng lượng Gibbs của một hệ kín thay đổi thế nào khi có điều gì đó tự xảy ra? Chương 6 đã nêu lí do.
2. Thể tích của một chất khí là $V = nRT/p$. $(\partial V/\partial n)_{T,p}$ bằng bao nhiêu? Đạo hàm riêng có trong tập F1, Chương 6.
3. Viết $\ln 50 - \ln 5$ thành một logarit và cho biết giá trị của nó.
4. $RT$ ở 25 °C lớn bao nhiêu, tính bằng kJ/mol?

Các câu trả lời là: nó giảm, cho đến khi không giảm được nữa; $RT/p$, tức là thể tích của một mol; $\ln 10 = 2{,}303$; 2,479 kJ/mol. Hãy giữ con số cuối cùng ở gần bạn. Gần như trang nào của chương này cũng cần nó.

## Dự đoán

Một cốc nước tinh khiết và một cốc nước muối bão hoà đứng cạnh nhau dưới một chiếc hộp trong suốt. Trong hộp không có gì khác, và hộp đóng kín. Một tuần sau bạn quay lại. Hai mực nước đã ra sao? Hãy chọn trước khi đọc tiếp, và viết ra lí do.

- **A.** Không có gì xảy ra. Hai cốc không chạm vào nhau.
- **B.** Cả hai cùng hạ một chút, vì nước bay hơi.
- **C.** Một cốc đã hạ xuống và cốc kia đã dâng lên.

Nếu chọn C, hãy nói rõ cốc nào. Câu trả lời ở @sec:pot-two-cups, còn @lab:pot-two-cups-one-box cho bạn hỏi thẳng hai chiếc cốc.
