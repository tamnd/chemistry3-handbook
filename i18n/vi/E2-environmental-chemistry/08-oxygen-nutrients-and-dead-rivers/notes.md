---
title: Ghi chú
source: content/E2-environmental-chemistry/08-oxygen-nutrients-and-dead-rivers/notes.md
source_hash: 1bc46130
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bản báo cáo của Streeter và Phelps ghi năm 1925, nhưng con sông trong đó là sông Ohio của năm 1914. Cơ quan Y tế Công cộng Hoa Kỳ đã cho người mang chai đi trên sông hơn một năm. Hai tác giả viết hằng số của mình là $k = 0{,}100$ với logarit cơ số mười, cho một ngày ở 20 °C. Trong chương này nó là $0{,}100 \times 2{,}303 = 0{,}23$. Khi so các con số của những báo cáo cũ, trước hết hãy tìm xem họ dùng logarit nào [@streeterphelps1925].
:::

::: note {for=history}
Ngay trong bản báo cáo đầu tiên, công thức đã gặp giới hạn của nó. Trên sông Illinois vào các mùa hè 1921 và 1922, ở một đoạn sông nhu cầu giảm còn 85 phần trăm, và phép tính cho 81. Như thế là tốt. Nhưng ở đoạn kế tiếp, nhu cầu lại *tăng*, mà ở đó không có đường ống nào. Hai tác giả nghi là do cây cỏ hiển vi, vì ở chỗ ấy con sông gần như là một cái hồ [@streeterphelps1925]. Họ đã tìm ra điều mà @sec:bod-bloom nói đến, và họ in nó ra ngay bên cạnh thành công của mình.
:::

::: note {for=history}
Nước sông Delaware gần Philadelphia đã xấu từ khi các phép đo bắt đầu. Uỷ ban viết rằng đến giữa thế kỉ hai mươi, đoạn sông giữa Chester và Philadelphia thường không có oxygen từ tháng 5 đến tháng 10. Quy tắc đầu tiên năm 1967 là một sự nhân nhượng. Với 38 dặm sông, nó thậm chí không đòi nước phải đủ tốt cho cá sinh sôi. Năm 2015, uỷ ban báo cáo rằng dù vậy họ vẫn tìm thấy dấu hiệu của cá con ở đoạn này, nhưng chưa đủ để gọi là đã đạt mục tiêu [@drbc2024]. Con sông đã đi trước quy tắc của nó.
:::

## Các con số của chúng tôi

- **Độ bão hoà** lấy từ Bảng 6.2-2 của USGS [@rounds2020], dựa trên một đường khớp với các phép đo của những người khác. Các hàng nằm trong `data/A1/oxygen-in-water`.
- **279 mg trong một lít không khí** là số tính ra cho không khí khô ở 20 °C và 1013 hPa với 20,95 phần trăm oxygen. Khi ấy trong nước ở 20 °C có một $\ce{O2}$ cho khoảng 195 000 phân tử nước. Hình vẽ làm tròn thành 200 000.
- **Con sông của các ví dụ** là tự nghĩ ra. Chúng tôi chọn $k_\mathrm{d} = 0{,}3$ và $k_\mathrm{r} = 0{,}6$ mỗi ngày vì các con số ra tròn. Đồ thị đã tính hai lần, một lần bằng công thức và một lần bằng những bước mười giây. Hai lần khớp nhau đến ba chữ số.
- **Oxygen mới từ không khí và độ ấm.** 2,4 phần trăm cho mỗi độ là giả định của chúng tôi. Các hàng cho 25 °C và 10 °C trong @sec:bod-change sẽ thay đổi nếu bạn lấy một con số khác.
- **Con tảo** $\ce{C106H263O110N16P}$ là một công thức để làm phép tính. Không con tảo nào có nó. Tỉ lệ của C, N và P là một trung bình của đại dương. Hydrogen và oxygen được chọn sao cho tảo làm từ nước, carbon dioxide, ammonia và phosphoric acid. Tảo thật có nhiều chất béo hơn và ít nước hơn, nên nhu cầu oxygen của chúng khác đi vài phần trăm.
- **Phosphorus của một người,** 2,7 g trong một ngày, lấy từ một bảng của EPA năm 2002, như một bài của Đại học Florida đã dẫn [@lusk2011]. Ở những nước có đồ ăn khác và xà phòng khác, con số cũng khác.
- **Sông Stour** do một máy đo duy nhất đo ở một nơi duy nhất. Cơ quan ấy ghi rằng các giá trị chưa kiểm tra. Các trang của dịch vụ không nêu múi giờ. Chúng tôi lấy giờ Greenwich, thường dùng cho những bản ghi như thế, khi tính lúc Mặt Trời mọc và lặn của các dải xám. Nếu đó là giờ đồng hồ của nước Anh thì các dải nằm sớm một giờ.
- **Sông Delaware.** Chúng tôi đọc trung vị của từng năm từ một hình trong báo cáo. Một giá trị có thể sai khoảng 0,1 mg/L. Các chấm không phải là một bảng của uỷ ban.
- **Vịnh Mexico.** Các diện tích đọc từ biểu đồ của chính nhóm đi đo. Năm 1989 và năm 2016 không có giá trị. Trung bình 13 600 km² gồm 38 năm.
- **Phosphorus từ các cánh đồng,** 0,09 triệu tấn từ phân bón đi vào sông suối, là phép tính của chính chúng tôi, 5 phần trăm của 1,8 triệu. Bản báo cáo nói "nói chung chưa đến 5 phần trăm".

## Một câu hỏi còn mở

Có thể làm cho một cái hồ quên đi không? Phosphorus của năm mươi năm nằm trong bùn, và mỗi mùa hè không có oxygen lại trả về một phần. Người ta đã thử bơm không khí vào nước sâu, phủ đất sét lên bùn, và nạo bùn đi. Chúng tôi không tìm thấy nghiên cứu nào so các cách này trên nhiều hồ và nhiều năm, và ở đây chúng tôi không nói cách nào tốt nhất. Định luật của cái kho cho biết bạn phải hỏi gì: trong bùn có bao nhiêu, mỗi năm bao nhiêu đi ra, và bao nhiêu bị chôn hẳn.

## Từ đây đi tiếp

Khi oxygen đã hết thì vi sinh vật làm gì, E6 sẽ kể, ở nơi bùn hoá đen. Một cánh đồng giữ nitơ của mình ra sao, và mất nó ra sao, thì ở E7. Chương 9 đứng xa hơn một chút về phía hạ lưu của cũng con sông này, nơi một thị trấn làm nước uống, còn Chương 12 để vi sinh vật làm việc cho ta. Tảo dựng đường từ ánh sáng thế nào là một chương của B5. Trong hồ ai ăn ai là chuyện của Biology 3.0.

## Cùng trao đổi

1. Hai thị trấn chung một con sông, và mỗi nơi đều giữ đúng quy tắc của mình. Nếu con sông chết ở giữa hai nơi thì ai phải trả tiền?
2. Một thị trấn chỉ có tiền cho một việc: lấy ammonia ra khỏi nước thải, hoặc trả cho các nhà nông bên suối để họ chừa một dải cỏ cạnh nước. Trước khi bỏ phiếu, bạn muốn biết điều gì?
3. Giả sử bột giặt không có phosphate giặt kém sạch hơn một chút. Ích lợi cho một cái hồ phải lớn đến đâu thì bạn chịu mặc một chiếc áo ngả xám? Ai có quyền quyết định việc này?

Và một điều để cho người khác xem. Hãy nhờ một người bạn vẽ oxygen của một con sông ở dưới một thị trấn. Đừng nói hình nào đúng. Rồi hỏi: "Ở chỗ nào thì nước nhận nhiều không khí nhất?" Hãy nhìn xem ngón tay chỉ đi đâu.
