---
title: Cái cân kiểm tra ampe kế
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/08-copper-on-copper.md
source_hash: fc0fee0b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chỉ dành cho phòng thí nghiệm của trường phổ thông hoặc đại học.** Bể mạ chứa copper(II) sulfate và sulfuric acid, và cả hai đều có thể làm hỏng mắt. Trang này cho biết thí nghiệm cho thấy điều gì, nó hoạt động ra sao và xử lí các con số của nó thế nào. Hướng dẫn thao tác và kế hoạch an toàn là của phòng thí nghiệm nơi bạn học. Các số liệu dưới đây là số mô phỏng: một chương trình đã tạo ra chúng, không ai cân những lá đồng này cả.

::: lab lab:cor-copper-plates (Hai lá đồng) {kind=supervised data=copper-plates}

**Thí nghiệm cho thấy gì.** Một lá nặng thêm và lá kia nhẹ đi cùng một khối lượng, và khối lượng ấy ứng với điện tích. Vậy một cái cân và một chiếc đồng hồ kiểm tra được một ampe kế.

**Ý tưởng.** Hai lá đồng sạch treo trong một bể có $\ce{Cu^2+}$, như tấm bạc và chiếc thìa trong @fig:cor-plating-section. Một dòng điện không đổi vài phần mười ampe chạy trong một thời gian đã biết. Ở cathode, đồng từ bể ra bám vào lá, và ở anode cũng chừng ấy đồng đi vào bể. Cả hai lá được cân trước và sau, đã tráng và để khô, chính xác đến 1 mg.

$$ \text{ở cathode: } \ce{Cu^2+(aq) + 2e- -> Cu(s)}, \qquad \text{ở anode: } \ce{Cu(s) -> Cu^2+(aq) + 2e-} $$

::: safety {ghs=GHS05,GHS07,GHS09}

- **Mối nguy hiểm:** copper(II) sulfate. Nó gây tổn thương nghiêm trọng cho mắt và có hại nếu nuốt phải. Nó là chất độc mạnh cho mọi sinh vật dưới nước, và độc trong thời gian dài [@pubchem2026].
- **Mối nguy hiểm:** sulfuric acid. Nó gây bỏng da nặng và tổn thương mắt [@pubchem2026]. Phòng thí nghiệm pha sẵn bể mạ. Trong thí nghiệm này không ai pha hay làm loãng acid.
- **Mối nguy hiểm:** nguồn điện. Nó cho vài vôn, và do phòng thí nghiệm chọn. Không ai tự lắp thứ gì từ ổ điện trên tường.
- **Mặc và đeo:** kính bảo hộ suốt buổi, và loại găng tay cùng áo choàng mà phòng thí nghiệm của bạn quy định.
- **Bể để hở**, và dòng điện giữ nhỏ. Dòng điện lớn quá thì hydrogen thoát ra cùng với đồng, nên gần bể không được có ngọn lửa nào.
- **Vào mắt:** rửa ngay dưới vòi nước chảy, ít nhất 15 đến 20 phút, và tháo kính áp tròng. Sau đó gọi trung tâm chống độc [@poisoncontrol2026].
- **Đổ bỏ:** phòng thí nghiệm thu gom dung dịch trong bể và nước tráng đầu tiên. Không đổ thứ gì có đồng xuống bồn rửa.

:::

**Các số liệu mô phỏng.**

| Lần đo | Ampe kế, A | Thời gian, phút | Cathode nặng thêm, mg | Anode nhẹ đi, mg | Ghi chú trong sổ |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,200 | 10 | 39 | 39 | |
| 2 | 0,200 | 20 | 81 | 80 | |
| 3 | 0,200 | 30 | 122 | 120 | |
| 4 | 0,200 | 40 | 146 | 162 | tráng dưới tia nước mạnh, có thứ gì màu nâu trong khay bồn rửa |
| 5 | 0,300 | 20 | 122 | 122 | |

**Việc của bạn.**

1. Tính điện tích của mỗi lần đo từ ampe kế và đồng hồ, và tính lượng đồng mà @eq:cor-faraday hứa cho điện tích ấy.
2. Vẽ mười khối lượng theo điện tích. So sánh lần đo 3 và lần đo 5. Chúng nói gì về dòng điện nhỏ trong thời gian dài và dòng điện lớn hơn trong thời gian ngắn?
3. Ở lần đo nào hai lá đồng không khớp nhau? Ghi chú nói gì, và bạn bỏ khối lượng nào trong hai khối lượng?
4. Vẽ đường thẳng khớp nhất qua gốc toạ độ với chín khối lượng còn lại. Độ dốc của nó là $M/(zF)$. Với $z = 2$ và $M = \qty{63.546}{g/mol}$, bạn được $F$ bằng bao nhiêu, với sai số chuẩn bao nhiêu?
5. Làm lại bước 4 với cả mười khối lượng.
6. Giá trị của $F$ là cố định (@sec:cor-coulometer). Chín khối lượng của bạn không khớp với nó. Sai ở đâu?

:::

## So sánh

Hãy tự làm phần của mình trước.

- **Điện tích.** Năm lần đo có 120, 240, 360, 480 và 360 C. Định luật hứa 40, 79, 119, 158 và 119 mg.
- **Cùng điện tích.** Lần đo 3 và 5 có cùng điện tích và cùng lượng đồng, chênh nhau không quá 2 mg. Định luật chỉ biết đến tích $It$.
- **Lần đo 4.** Anode mất 162 mg còn cathode được 146 mg. Nguyên tử không biến mất, vậy 16 mg đồng phải nằm ở đâu đó, và ghi chú cho biết nên tìm ở chỗ nào. Hãy bỏ số của cathode. Số của anode trong cùng lần đo ấy vẫn tốt.
- **Chín khối lượng.** Độ dốc là 0,3368 ± 0,0011 mg/C, và $F$ ra 94 300 ± 300 C/mol.
- **Cả mười.** Bây giờ $F$ là 96 200 ± 1300 C/mol. Con số này gần với giá trị đúng, và đó là do may. Mảnh đồng bị rơi đã che mất lỗi kia, và chỉ sai số lớn hơn mới báo cho ta biết điều đó.
- **Sai ở đâu.** $F$ của bạn thấp hơn 2 phần trăm, cách giá trị cố định bảy lần sai số chuẩn. Hãy nhìn @fig:cor-lab-copper-line: điện tích càng nhiều thì đồng càng thừa nhiều. Một cái cân lệch điểm không thì không làm được như thế, vì khi trừ hai lần cân cho nhau thì chỗ lệch ấy mất đi. Một cái cân cho mọi khối lượng lớn hơn 2 phần trăm thì làm được, và năm lần đo này không phân biệt được nó với một ampe kế hỏng. Vậy trước hết hãy đặt lên cân một vật có khối lượng đã biết. Trong chương trình của chúng tôi thì cân đúng, và thời gian cũng đúng. Còn lại là ampe kế, nó chỉ thấp quá. Chương trình đã cho dòng điện thật lớn hơn số chỉ 2 phần trăm. Chúng tôi cũng đã chọn một lần chạy chương trình mà khoảng cách ấy rộng. Trong 19 lần chạy khác, khoảng cách nằm giữa hai và bảy lần sai số chuẩn, nên năm lần đo của chính bạn có thể vẫn để bạn phân vân.

::: figure fig:cor-lab-copper-line {fig=p2-12-lab-copper-line width=1}
Năm lần đo mô phỏng. Bên trái: lượng đồng theo điện tích mà ampe kế cho. Nhìn ở thang này thì mọi thứ đều ổn. Bên phải: cũng các khối lượng ấy trừ đi lượng mà định luật hứa, với một thang chi tiết hơn mười lần. Đường thẳng là đường khớp nhất với chín khối lượng.
:::

Độ phân tán cho bạn biết về những sai lệch thay đổi từ lần đo này sang lần đo khác. Ampe kế thì lần nào cũng sai như nhau, nên sai số chuẩn 300 C/mol không biết gì về nó. Bạn tìm ra được là nhờ có một giá trị từ nơi khác để so sánh. Ngày nay, định luật Faraday có ích cho phòng thí nghiệm chính là ở chỗ ấy: nó không còn đi tìm $F$ nữa. Nó kiểm tra các ampe kế.

## Thay đổi một điều

- Những bể đồng thật có một sai lệch mà chương trình của chúng tôi bỏ qua. Acid cùng với oxygen của không khí hoà tan một ít đồng của cả hai lá, cả khi không có dòng điện. Điều này làm số nặng thêm và số nhẹ đi thay đổi theo chiều nào? Làm sao thấy được nó khi so các lần đo có cùng điện tích mà thời gian khác nhau?
- Một ampe kế thứ hai trong cùng vòng dây chỉ 0,204 A khi chiếc thứ nhất chỉ 0,200 A. Chiếc nào đúng? Bạn nói được gì khi có đồng, và nói được gì khi không có?
- Giả sử hai lá bạc treo trong một bể bạc, với cùng dòng điện trong cùng thời gian. Các khối lượng tăng lên mấy lần, và điều đó làm sai số của phép cân thay đổi ra sao?
