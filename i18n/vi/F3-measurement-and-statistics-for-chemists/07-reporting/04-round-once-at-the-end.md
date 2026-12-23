---
title: Làm tròn một lần, ở cuối
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/04-round-once-at-the-end.md
source_hash: 9f4629c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một khối lập phương bằng kim loại có cạnh 1,24 cm và khối lượng 5,15 g. Khối lượng riêng của nó là bao nhiêu? Hai sinh viên cùng tính, và một người thích những con số gọn gàng. (Khối kim loại do chúng tôi nghĩ ra, hai sinh viên cũng vậy.) Đáp số của họ là 2,70 và 3,1 g/cm³. Một bảng kim loại sẽ chỉ họ đến hai chỗ khác nhau.

Không ai bấm nhầm máy tính. Một người làm tròn mỗi con số ngay khi nó hiện ra, còn người kia đợi đến cuối.

## Một chuỗi những con số gọn gàng {#sec:rep-chain}

::: example ex:rep-round-early (Một khối kim loại và hai cách tính)
Cạnh là 1,24 cm và khối lượng là 5,15 g, với độ không đảm bảo đo chuẩn 0,01 cm và 0,01 g. Tìm khối lượng riêng, trước hết với mọi chữ số, rồi với hai chữ số sau mỗi bước.

1. *Mọi chữ số.* Thể tích là $1{,}24^3 = 1{,}906624$ cm³. Khối lượng riêng là $5{,}15/1{,}906624 = 2{,}7011$ g/cm³.
2. *Hai chữ số sau mỗi bước.* Cạnh thành 1,2 cm. Một mặt có $1{,}2 \times 1{,}2 = 1{,}44$, vậy 1,4 cm². Thể tích là $1{,}4 \times 1{,}2 = 1{,}68$, vậy 1,7 cm³. Khối lượng thành 5,2 g, và $5{,}2/1{,}7 = 3{,}06$, vậy 3,1 g/cm³.
3. *Độ không đảm bảo.* Cạnh chưa chắc 0,81 phần trăm. Nó vào phép tính ba lần, lần nào cũng với cùng một sai số, nên thể tích chưa chắc 2,4 phần trăm. 0,2 phần trăm của khối lượng hầu như không thêm gì. Tất cả là 0,066 g/cm³.

Kết quả là 2,70 ± 0,07 g/cm³, sau dấu ± là độ không đảm bảo đo chuẩn. Cách gọn gàng dừng ở chỗ lệch sáu lần độ không đảm bảo ấy.
:::

Hãy xem bước đầu của cách thứ hai. Nó bớt của cạnh 0,04 cm, tức 3 phần trăm. Thể tích chứa cạnh ba lần, nên đã mất 9 phần trăm trước khi có ai chia cho cái gì. Sau đó còn bốn lần làm tròn nữa. Ba lần đẩy khối lượng riêng lên cao thêm, và một lần, từ 1,68 lên 1,7, kéo nó lại 1 phần trăm. Cuối cùng nó cao hơn thật 15 phần trăm. Trong một chuỗi khác, có thể nhiều sai số hơn đã triệt tiêu nhau. Cái hại là ở đó: bạn không bao giờ biết mình đang có loại chuỗi nào. @fig:rep-round-early vẽ cả hai con đường.

::: figure fig:rep-round-early {fig=f3-07-round-early width=1}
Cùng một khối kim loại trên hai con đường. Con đường trên giữ mọi chữ số và làm tròn một lần. Con đường dưới làm tròn mỗi con số đến hai chữ số. Các con số màu nâu đỏ đã mất đi một phần.
:::

## Giữ thừa mấy chữ số là đủ? {#sec:rep-spare-digits}

Bạn không thể viết ra vô số chữ số, mà cũng không cần. @eq:rep-rounding cho biết một lần làm tròn tốn bao nhiêu. Nếu trên đường đến kết quả bạn làm tròn $k$ lần, mỗi lần đến bước $d$ tính theo đơn vị của kết quả, thì bình phương của cả $k$ khoản ấy cộng lại:

$$ u_\mathrm{total} = u\,\sqrt{1 + \frac{k}{12}\left(\frac{d}{u}\right)^2}. $$ {#eq:rep-many-roundings}

Lấy bước bằng một phần mười độ không đảm bảo, $d = u/10$. Mười hai lần làm tròn làm độ không đảm bảo tăng nửa phần trăm. Một trăm lần làm nó tăng 4 phần trăm. Vậy chỉ cần giữ thừa một chữ số so với kết quả cuối là đủ cho hầu như mọi phép tính bằng tay, còn giữ thừa hai thì bạn khỏi phải nghĩ đến chuyện này (@fig:rep-cost-of-many).

::: figure fig:rep-cost-of-many {fig=f3-07-cost-of-many width=0.85}
Độ không đảm bảo lớn thêm bao nhiêu sau nhiều lần làm tròn dọc đường, với các bước bằng $u$, bằng nửa $u$ và bằng một phần mười $u$. Với một phần trăm $u$ thì đường ấy trùng với trục, không phân biệt được.
:::

Nhưng điều này chỉ đúng nếu các sai số làm tròn không biết gì về nhau. Khi cùng một số đã làm tròn được dùng đi dùng lại, như cạnh của khối kim loại, sai số của nó lần nào cũng trở lại với cùng một dấu. Khi đó chính các khoản mất cộng lại, chứ không phải bình phương của chúng. Một con số bạn dùng nhiều lần, như khối lượng mol hay hệ số của một dung dịch, đáng được giữ thừa hai chữ số hơn cả.

Trong thực tế, bạn để máy làm việc đó. Một ô của bảng tính giữ chừng 15 chữ số, dù nó cho thấy bao nhiêu. Khi bạn bảo nó hiện hai chữ số thập phân, chỉ hình ảnh thay đổi. Chữ số mất đi khi có người đọc hình ảnh ấy, viết 1,24 ra giấy rồi gõ vào bảng tính sau. Nếu một con số phải đi xa, hãy để ô sau trỏ về ô đầu. Một cuốn sổ tay của nhiều cơ quan Hoa Kì về đo phóng xạ nói điều này trong nửa dòng: chỉ nên làm tròn kết quả cuối cùng [@marlap2004, 19.3.9].

Cái bẫy thứ hai là làm tròn hai lần. Thể tích 20,8446 mL hôm nay thành 20,845, và ngày mai thành 20,85. Làm một bước thì nó là 20,84. Chỗ chênh nhỏ, nhưng lần nào chuyện này xảy ra nó cũng lệch về cùng một phía.

Số đọc thô cũng không phải là ngoại lệ. Hãy ghi đúng những gì dụng cụ cho thấy, cả số không ở cuối. Một burette đọc đến 0,05 mL cho 20,90 mL chứ không phải 20,9.

## Làm tròn cả một danh sách thì sao {#sec:rep-rounded-lists}

Cho đến đây chỉ một con số bị làm tròn. Tệ hơn là khi cả một danh sách bị làm tròn trước khi có ai xem độ phân tán của nó.

Thanh hợp kim của Youden có 100 kết quả, từ 0,062 đến 0,082 phần trăm magnesium [@youden1984, Table 6]. Chúng được ghi theo từng bước 0,001. Giả sử một người ưa gọn gàng đã cắt chúng còn hai chữ số thập phân, vì "phần trăm mà có hai chữ số thập phân là đủ". @fig:rep-rounded-to-steps có cả hai danh sách.

::: figure fig:rep-rounded-to-steps {fig=f3-07-rounded-to-steps width=0.85}
Một trăm kết quả của thanh hợp kim, mỗi kết quả một chấm. Ở trên, theo các bước của báo cáo. Ở dưới, sau khi làm tròn đến hai chữ số thập phân. Hai hình tam giác là hai trung bình.
:::

Chỉ còn ba đống, và 85 trên 100 kết quả nằm trong một đống. Trung bình đã dời từ 0,0678 lên 0,0691 phần trăm. Một lí do là cái bẫy bạn vừa gặp: có chín kết quả ở 0,065, và cả chín đều được làm tròn lên. Độ dời trông nhỏ cho đến khi bạn so nó với độ chắc chắn mà trung bình từng có: độ không đảm bảo đo chuẩn của trung bình là 0,0003 phần trăm, nên việc làm tròn đã dời nó hơn bốn lần độ ấy. Độ lệch chuẩn tăng từ 0,0030 lên 0,0038. Nếu các kết quả nằm sát nhau hơn một chút, tất cả đã rơi vào một đống, và độ lệch chuẩn sẽ bằng không.

Vì sao danh sách đầu đủ tốt, dù nó cũng đã được làm tròn? Bước của nó bằng một phần ba độ lệch chuẩn. Các số đọc khi thì rơi về phía này của một bước, khi thì về phía kia, và trong trung bình các sai số làm tròn triệt tiêu nhau. Với bước 0,01 chúng không có cơ hội ấy. Kết luận dễ nhớ: *bước của một danh sách phải nhỏ hơn độ phân tán của nó*. Vậy chính các số đọc quyết định phải mịn đến đâu, và một nửa độ lệch chuẩn là an toàn.

::: check chk:round-once
1. Năm lần chuẩn độ giấm cần 20,90; 20,85; 20,85; 20,80 và 20,95 mL. Bảng tính cho thấy trung bình 20,87, độ lệch chuẩn 0,0570088 và độ không đảm bảo đo chuẩn 0,0254951. Hãy viết kết quả. Nếu có người làm tròn $s$ thành 0,06 trước thì độ không đảm bảo sẽ ra bao nhiêu?
2. Một người bạn làm tròn 7,3449 thành 7,345, hôm sau thành 7,35, và cho báo cáo thành 7,4. Báo cáo phải ghi số nào, nếu nó có chỗ cho một chữ số thập phân?
3. Bạn cộng 48 khối lượng, mỗi khối lượng được làm tròn đến 0,1 g. Các lần làm tròn đã đem vào tổng độ không đảm bảo đo chuẩn bao nhiêu? Trong trường hợp xấu nhất, chúng đẩy tổng đi được bao xa?
4. "Tôi cho cả mười một chữ số, nên không gì mất được." Bạn trả lời thế nào?
:::

Giờ con số đã sẵn sàng ra ngoài. Nó hiếm khi đi một mình. Nó vào một bảng cùng những số khác, hoặc thành một điểm trong đồ thị.
