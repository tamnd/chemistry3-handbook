---
title: Nhiều biến số
source: content/F1-mathematics-for-chemists/06-many-variables/index.md
source_hash: f10790f7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:var-full-bottle {fig=f1-06-full-bottle width=1}
Một cái chai thép, bổ dọc. Nước đầy đến tận nắp, và trong chai không có không khí. Rồi nó ấm thêm mười kelvin. Áp suất bên trong là bao nhiêu?
:::

Hãy hình dung một cái chai bằng thép dày. Có người đã đổ nước vào đến giọt cuối cùng, để dưới nắp không còn chút không khí nào, rồi vặn kín. Nước ở 25 °C, và nó ép lên thép với áp suất 1 bar, như không khí bên ngoài. Bây giờ cái chai nằm dưới nắng cho đến khi nước lên 35 °C.

Cái chai này phải ở lại trong đầu bạn thôi. Không ai nên đổ đầy một cái chai thật như thế, vì nó có thể vỡ tung, và bạn sẽ sớm thấy vì sao. Nhưng áp suất bên trong là bao nhiêu? Ba người bạn có câu trả lời.

Một người biết về chất khí. Anh ấy nói: thêm mười kelvin vào 298 K là 3 phần trăm, nên áp suất tăng 3 phần trăm, lên 1,03 bar. Người thứ hai đã tra xem nước nở ra bao nhiêu. Khi đi từ 25 lên 35 °C, một lít nước lớn thêm 3,0 mL, chưa đầy một thìa cà phê [@nistfluid2026]. Sẽ chẳng có gì đáng kể xảy ra. Người thứ ba nhìn @fig:var-full-bottle hồi lâu rồi hỏi lại: "Cái chai có lớn thêm được không?" Hãy bỏ phiếu:

1. Khoảng 1,03 bar.
2. Hầu như không hơn 1 bar, vì nước nở ra ít quá.
3. Gấp nhiều lần 1 bar.
4. Phải biết thêm nữa thì mới nói được.

Các bảng tra cho khoảng 70 bar [@nistfluid2026]. Một cột nước cao 700 mét cũng ép mạnh chừng ấy. Nước cần thêm 3,0 mL, và thép không cho. Vậy thành chai phải ép cho đến khi nước vừa chỗ, mà nước thì rất khó nén.

Bây giờ hãy nghĩ đến một cái cốc hở đặt cạnh cái chai. Nó đựng cùng thứ nước ấy, và nắng làm nó ấm thêm đúng mười kelvin ấy. Ở đó nước lấy đủ 3,0 mL của mình, mực nước dâng lên một chút, và áp suất không thay đổi gì cả.

Vậy mỗi kelvin làm áp suất của nước tăng bao nhiêu? Với cái chai, khoảng 7 bar. Với cái cốc, bằng không. Cả hai câu trả lời đều đúng, và cả hai đều nói về cùng thứ nước ở cùng nhiệt độ. Chỗ khác nhau là cái gì được *giữ nguyên* trên đường đi: thể tích trong cái chai, áp suất trong cái cốc.

Các độ dốc của Chương 4 chỉ có một đầu vào. Bạn dời thời gian, và nồng độ đi theo. Đa số đại lượng của hoá học có từ hai đầu vào trở lên, và khi đó một độ dốc chỉ là nửa câu nói, chừng nào bạn chưa cho biết cái gì được giữ nguyên. Có lẽ bạn đã thấy kí hiệu $\left(\frac{\partial p}{\partial T}\right)_V$ trong một cuốn sách nhiệt động lực học, rồi gấp sách lại. Nó cũng là một độ dốc như mọi độ dốc khác. Chữ $V$ nhỏ đứng sau dấu ngoặc cho biết bạn đang nhìn cái chai chứ không phải cái cốc.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một đại lượng có hai đầu vào như một mặt, và cắt nó thành những đường cong chỉ có một đầu vào;
- tìm một đạo hàm riêng từ một công thức hoặc từ một bảng số, và nói rõ cái gì được giữ nguyên;
- cộng các phần của một biến thiên nhỏ lại, và nói tổng ấy tốt đến đâu;
- tìm ra một đại lượng chỉ phụ thuộc vào trạng thái, hay còn phụ thuộc vào đường đi;
- đi từ một độ dốc ở thể tích không đổi sang một độ dốc ở áp suất không đổi;
- tìm điểm thấp nhất của một mặt, và nói xem nó có liên quan gì đến đường thẳng tốt nhất đi qua các điểm.

## Bạn đã sẵn sàng chưa?

1. Độ dốc của $5x$ và của $5/x$ là gì? Các quy tắc nằm trong tấm thẻ ở @sec:slo-card.
2. Một mol khí lí tưởng ở 300 K và có 20 L. Áp suất của nó là bao nhiêu bar? Hãy dùng $p = nRT/V$ với $R = \qty{0.08314}{L.bar/(K.mol)}$.
3. Một chất khí đẩy pit-tông với áp suất không đổi 1,2 bar, và thể tích của nó tăng từ 10 L lên 15 L. Nó thực hiện bao nhiêu công? Một lít nhân một bar là 100 J, như ở @sec:are-work.
4. Một bảng cho 1,206 bar ở 290 K và 1,289 bar ở 310 K. Độ dốc trung bình là bao nhiêu, kèm đơn vị?

Các câu trả lời là 5 và $-5/x^2$; \qty{1.25}{bar}; \qty{600}{J}; \qty{0.00415}{bar/K}, tức là 4,15 mbar/K.

## Dự đoán

Một mol khí lí tưởng đi từ 10 L đến 20 L. Lúc đầu nó ở 25 °C và lúc cuối cũng ở 25 °C, và nó đi chậm. Có hai cách:

- *Đường A.* Một bể nước giữ khí ở 25 °C suốt thời gian ấy, và pit-tông đi lên trong khi áp suất giảm.
- *Đường B.* Trước hết khí được đun nóng ở áp suất không đổi cho đến khi có 20 L. Rồi pit-tông bị khoá lại, và khí nguội về 25 °C.

Trên hai đường, chất khí có thực hiện cùng một công không? Nếu không thì đường nào nhiều hơn? Còn nhiệt đi vào thì sao? Hãy viết câu trả lời của bạn ra, kèm một lí do. @sec:state-or-path sẽ trở lại với nó.
