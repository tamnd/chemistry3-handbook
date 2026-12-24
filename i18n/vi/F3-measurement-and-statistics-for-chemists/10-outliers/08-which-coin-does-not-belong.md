---
title: Đồng xu nào không cùng loại?
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/08-which-coin-does-not-belong.md
source_hash: ce4fa662
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lên kế hoạch cho bài thực hành này trên giấy. Chưa ai cân hai mươi đồng xu ấy, và mọi khối lượng in ở đây đều là mô phỏng.

## Câu hỏi

Bạn có một đống đồng xu, đồng nào cũng mang cùng một con số. Chúng có thuộc về một đám không?

Nhìn bên ngoài thì bạn không biết được. Cái cân cho bạn hai mươi con số, và một hay vài số có thể nằm xa các số còn lại. Khi đó bạn làm điều mà chương này đã làm trên giấy. Bạn đánh dấu những số nằm xa theo một quy tắc đã viết trước, rồi bạn tìm nguyên nhân. Và ở đây, hiếm khi được thế, bạn có nhiều cơ hội tìm thấy nó, vì trên đồng xu nào cũng có năm đúc.

Hãy viết lời đoán của bạn trước khi bắt đầu: ______ trong hai mươi đồng xu của tôi nằm xa, vì ______.

::: lab lab:odd-coins (Đồng xu nào không cùng loại?) {kind=home kit=kitchen,measuring materials="coin 20 pieces, pocket-scale 1 piece, magnet 1 piece"}

Bạn cân hai mươi đồng xu cùng loại, tìm những đồng nằm xa và đi tìm nguyên nhân. Bài này mất chưa đến một giờ.

::: safety

Hãy đọc phần này trước. Ở đây không có gì nóng hay độc, nhưng ba thứ trên bàn bạn nguy hiểm cho trẻ em nếu nuốt phải.

- **Ai có mặt:** trong phòng không có trẻ nhỏ, không có em nào dưới sáu tuổi, và không có thú nuôi. Trẻ dưới mười hai tuổi chỉ làm khi có người lớn ở ngay bên cạnh. Dọn sạch bàn trước khi cho các em nhỏ vào.
- **Mặc gì:** không cần gì đặc biệt. Ở đây không có gì bắn hay văng vào mắt được, nên kính bảo hộ cứ để trong hộp.
- **Các đồng xu:** không bao giờ cho đồng xu vào miệng, vì nó có thể làm tắc đường thở. Đếm số đồng xu trước và sau bài thực hành, rồi ghi lại cả hai con số. Không ai cắt, nung hay cạo đồng xu.
- **Nam châm:** một số đồng xu có thép bên trong. Một nam châm và một mẩu thép có thể hút nhau xuyên qua thành ruột và làm ruột bị thương nặng [@poisoncontrolmagnets2026]. Vì vậy hãy lấy một nam châm to và yếu từ cửa tủ lạnh, không bao giờ dùng loại nhỏ mà mạnh, và không bao giờ dùng hai cái. Đếm nó cùng với các đồng xu.
- **Pin:** cân nhỏ thường có pin cúc áo. Một viên pin mắc trong họng trẻ nhỏ gây tổn thương nặng trong vòng hai giờ [@poisoncontrolbattery2026]. Vì vậy nắp pin luôn đóng kín, và sau bài thực hành, cân được cất ở nơi trẻ nhỏ không với tới.
- **Vứt bỏ:** không có gì. Các đồng xu trở lại ví, nam châm trở lại cửa tủ lạnh. Rửa tay, vì đồng xu đã qua tay nhiều người.
- **Nếu có chuyện không ổn:** khi có người đã nuốt phải đồng xu, nam châm hay pin, hoặc có thể đã nuốt, hãy gọi ngay số cấp cứu của nước bạn và đến bệnh viện. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Đừng chờ đến khi thấy đau. Không làm cho người ấy nôn. Ghi số vào đây trước khi bắt đầu: ______

:::

**Trên bàn.**

| Đồ vật | Cần chú ý gì |
| --- | --- |
| Hai mươi đồng xu cùng loại | đồng xu nhỏ nhất ở nơi bạn sống thường là tốt nhất; gặp đồng nào lấy đồng ấy, cũ và mới |
| Cân bỏ túi | bước số 0,01 g |
| Nam châm | một cái, to và yếu |
| Tờ giấy có hai mươi ô, đánh số từ 1 đến 20 | mỗi đồng xu một ô |
| Bút chì và một bảng hai mươi dòng | các cột cho số thứ tự, khối lượng, khối lượng lần hai, năm, nam châm |

**Trước khi cân.**

1. Đếm các đồng xu. Trộn chúng, rồi đặt mỗi đồng vào một ô trên tờ giấy. Chưa nhìn năm đúc. Người nào biết trước đồng xu lạ thì đọc cân bằng con mắt khác.
2. Viết quy tắc của bạn lên trên bảng: "Tôi gọi một đồng xu là nằm xa khi nó cách trung vị hơn 3,5 bề rộng. Bề rộng là 1,4826 MAD." Và viết: "Không đồng xu nào bị bỏ ra vì khối lượng của nó."

@fig:odd-lab-sheet-of-fields cho thấy cái bàn trông thế nào ở bước 3.

::: figure fig:odd-lab-sheet-of-fields {fig=f3-10-lab-sheet-of-fields width=1}
Đồng xu thứ ba đang ở trên cân, và ô của nó trên tờ giấy còn trống cho đến khi nó trở về. Quy tắc đứng phía trên bảng, còn các cột cho khối lượng lần hai, năm và nam châm thì tạm để trống. Các số hiện là của những đồng xu mô phỏng của chúng tôi.
:::

**Cân.**

3. Bật cân và chờ năm phút. Với mỗi đồng xu, hãy đưa cân về số 0, đặt đồng xu vào giữa đĩa cân, chờ màn hình đứng yên, rồi ghi lại mọi chữ số. Sau đó trả đồng xu về ô của nó.
4. Tìm trung vị, MAD và những đồng xu nằm xa (xem phần "Phân tích" bên dưới).
5. Cân mỗi đồng xu nằm xa lần thứ hai, và cân lại thêm hai đồng không nằm xa. Bây giờ bạn biết khối lượng ấy là của đồng xu hay do bạn làm nhầm.

**Tìm nguyên nhân.**

6. Đọc năm đúc và ghi vào bảng.
7. Dời cái cân sang một bên. Đưa nam châm lại gần từng đồng xu, từ phía trên, và ghi "dính" hoặc "nằm yên".
8. Đếm các đồng xu và nam châm.

:::

## Hai mươi đồng xu của chúng tôi

Nếu bạn không có cân, hoặc các đồng xu của bạn đều giống nhau, hãy dùng số liệu của chúng tôi. Đó là những đồng một cent của Hoa Kỳ do máy tính tạo ra, theo thứ tự cân, tính bằng gam:

| Đồng xu | | | | | |
| --- | --- | --- | --- | --- | --- |
| 1 đến 5 | 2,47 | 3,10 | 2,48 | 3,06 | 2,57 |
| 6 đến 10 | 2,48 | 2,44 | 2,53 | 2,51 | 2,49 |
| 11 đến 15 | 2,47 | 2,47 | 2,49 | 2,55 | 2,56 |
| 16 đến 20 | 3,06 | 2,42 | 2,50 | 2,43 | 2,50 |

Năm đúc đến sau, như trong bài thực hành của chính bạn.

## Phân tích

1. **Các chấm.** Kẻ một đường có thang tính bằng gam và chấm một chấm cho mỗi đồng xu. Hãy nhìn nó trước khi tính.
2. **Điểm giữa và bề rộng.** Xếp các khối lượng theo thứ tự. Trung vị nằm giữa số thứ 10 và số thứ 11. Rồi tìm MAD bằng @eq:odd-mad và bề rộng bằng @eq:odd-robust-s.
3. **Những số nằm xa.** Mỗi đồng xu cách trung vị bao nhiêu bề rộng? Đánh dấu những đồng nằm ngoài 3,5.
4. **Cách kia.** Tính trung bình, $s$ và $G$ bằng @eq:odd-grubbs. Với hai mươi số đọc, giới hạn ở mức 5 phần trăm là 2,71. Phép thử có đánh dấu đúng những đồng xu ấy không?

Với các đồng xu của chúng tôi, trung vị là 2,495 g, MAD là 0,030 g và bề rộng là 0,044 g. Ba đồng xu nằm rất xa, cách 12,7; 12,7 và 13,6 bề rộng (@fig:odd-lab-coins-on-a-line).

::: figure fig:odd-lab-coins-on-a-line {fig=f3-10-lab-coins-on-a-line width=1}
Hai mươi đồng xu mô phỏng. Thanh ngang đi một bề rộng về mỗi phía của trung vị. Trung bình đứng ở bên phải đám, nơi không có đồng xu nào.
:::

Còn phép thử Grubbs thì sao? Trung bình là 2,58 g, $s = 0{,}22$ g, nên $G = (3{,}10 - 2{,}58)/0{,}22 = 2{,}40$. Số này thấp hơn 2,71. Phép thử không tìm thấy gì, dù một đứa trẻ cũng sẽ chỉ tay vào ba chấm ấy. Chúng che cho nhau (@sec:odd-masking). Nếu chỉ có một đồng xu cũ giữa mười chín đồng mới thì $G$ khoảng 4, và nếu có hai thì khoảng 2,9. Đồng thứ ba làm phép thử không còn thấy gì (@fig:odd-lab-goes-blind).

::: figure fig:odd-lab-goes-blind {fig=f3-10-lab-goes-blind width=0.8}
Một đồng xu nặng cách trung bình của hai mươi đồng bao xa, theo đơn vị $s$, khi có từ một đến năm đồng nặng. Tính cho hai loại đồng xu không có chút phân tán nào. Càng nhiều đồng xu nặng thì phép thử càng thấy ít.
:::

## Bây giờ đến năm đúc

Đây là năm đúc của các đồng xu ấy, theo cùng thứ tự:

| Đồng xu | | | | | |
| --- | --- | --- | --- | --- | --- |
| 1 đến 5 | 2021 | 1979 | 2007 | 1975 | 1984 |
| 6 đến 10 | 2007 | 1987 | 1999 | 2014 | 1989 |
| 11 đến 15 | 2010 | 1996 | 2013 | 2011 | 2011 |
| 16 đến 20 | 1970 | 2000 | 1983 | 2014 | 1990 |

Ba đồng xu nằm xa là ba đồng cũ nhất (@fig:odd-lab-years). Khối lượng không tăng dần theo tuổi, như khi đồng xu bám thêm hay mòn bớt kim loại trong ví. Chỉ có một bậc, và nó nằm giữa năm 1979 và năm 1983.

::: figure fig:odd-lab-years {fig=f3-10-lab-years width=1}
Cũng những đồng xu ấy, vẽ theo năm đúc. Ở mỗi phía của năm 1982, khối lượng nằm ngang. Những đồng xu nằm xa không phải do cân nhầm. Chúng là một loại đồng xu khác.
:::

Đây là một nguyên nhân, và bạn kiểm tra được nó trong sách. Đến tháng Chín năm 1982, đồng cent có 95 phần trăm đồng và nặng 3,11 g. Từ tháng Mười năm 1982, nó là kẽm dưới một lớp vỏ đồng mỏng và nặng 2,50 g [@wikipediapennyus2026]. Chúng tôi đã đưa hai khối lượng này vào phép mô phỏng, cùng với độ phân tán 0,03 g. Một đồng cent năm 1982 có thể thuộc loại này hay loại kia, và cái cân cho bạn biết là loại nào.

Vậy bạn báo cáo gì? Một trung bình duy nhất 2,58 g không mô tả đồng xu nào cả. Có hai đám, và mỗi đám có dòng riêng: 17 đồng mới hơn với trung bình 2,49 g và $s = 0{,}04$ g, và 3 đồng cũ hơn với trung bình 3,07 g và $s = 0{,}02$ g. Không đồng xu nào bị vứt đi. Đám xu chỉ có thêm một cái tên thứ hai.

## Điều bạn thấy, điều các hạt làm, điều các kí hiệu nói

**Bạn thấy:** hai đồng xu cùng cỡ và cùng màu, và một đồng nhẹ hơn một phần năm.

**Các hạt:** một nguyên tử kẽm nặng hơn một nguyên tử đồng một chút. Nó có 65,4 đơn vị khối lượng nguyên tử, còn đồng có 63,5. Vậy nếu đồng xu mới có số nguyên tử bằng đồng xu cũ thì nó phải nặng hơn. Vậy nó phải có ít nguyên tử hơn, và bạn đếm được chúng:

$$ N_\text{cũ} = \frac{\qty{3.11}{g}}{\qty{63.64}{g/mol}}\times\qty{6.022e23}{mol^{-1}} = \qty{2.94e22}{}, $$

$$ N_\text{mới} = \frac{\qty{2.50}{g}}{\qty{65.33}{g/mol}}\times\qty{6.022e23}{mol^{-1}} = \qty{2.30e22}{}. $$

Hai khối lượng mol là trung bình của mỗi hỗn hợp. Cả hai đồng xu đều rộng 19,05 mm và dày 1,52 mm [@wikipediapennyus2026]. Vậy ở chỗ đồng xu cũ có 100 nguyên tử thì đồng xu mới có 78. Trong kẽm, các nguyên tử chiếm nhiều chỗ hơn (@fig:odd-lab-same-size).

::: figure fig:odd-lab-same-size {fig=f3-10-lab-same-size width=0.8}
Một đồng cent cũ và một đồng cent mới, và một ô vuông cùng cỡ lấy từ mỗi đồng, vẽ phẳng. Ô ấy có 81 nguyên tử trong đồng và 64 nguyên tử trong kẽm, và số chấm có cùng tỉ số như cả hai đồng xu. Không vẽ theo tỉ lệ: một đồng xu thật có khoảng $10^{22}$ nguyên tử.
:::

**Nam châm:** trong thép của một số đồng xu, các nguyên tử sắt là những nam châm nhỏ, và chúng xếp thẳng hàng khi có một nam châm lớn lại gần. Trong đồng và kẽm không có gì xếp thẳng hàng, và bạn không thấy lực hút nào.

**Các kí hiệu:** $G$ hỏi một đồng xu cách trung bình bao xa, và cây thước của nó là $s$. Trung vị và MAD hỏi đồng xu ấy cách đám bao xa. Với một đồng xu nằm xa, cả hai đều thấy nó. Với ba đồng, chỉ cách thứ hai thấy.

## So sánh với các nước khác

Cái cân không thấy hết mọi thứ. Đồng penny của Anh đổi từ đồng thiếc sang thép có vỏ đồng vào năm 1992, và khối lượng của nó vẫn là 3,56 g [@wikipediapennyuk2026]. Hãy cân hai mươi đồng như thế, và bạn thấy một đám, không có đồng xu nào nằm xa. Rồi nam châm đến, và một số đồng dính vào nó còn một số thì không (@fig:odd-lab-magnet).

::: figure fig:odd-lab-magnet {fig=f3-10-lab-magnet width=1}
Bốn đồng xu trên cân và bên nam châm, với khối lượng lấy từ bản mô tả của chúng [@wikipediapennyus2026; @wikipediapennyuk2026]. Cái cân phân biệt được hai đồng cent, còn nam châm thì không. Với hai đồng penny thì ngược lại.
:::

Vậy "không có giá trị bất thường" nghĩa là không có trong đúng tính chất này. Một đồng xu không cùng loại có thể nằm ngay giữa đám.

Đồng 1 cent của euro là thép có vỏ đồng trong mọi năm, nặng 2,30 g [@wikipediaeurocent2026]. Nếu bạn có hai mươi đồng này, bạn chờ đợi một đám, và đồng nào cũng dính. Đó cũng là một kết quả. Hãy ghi trung vị, bề rộng và "không có đồng xu nào ngoài 3,5 bề rộng".

## Không thành công?

Đây là những nguyên nhân chúng tôi dự đoán, vì chưa ai gửi kết quả cho chúng tôi.

- **MAD bằng 0.** Bước số của cân bạn quá thô, và hơn một nửa số đồng xu hiện cùng một con số. Khi đó, theo quy tắc của bạn, mọi đồng khác đều "nằm xa". Hãy đặt mỗi lần năm đồng xu lên cân, hoặc dùng số liệu của chúng tôi.
- **Trong lần cân thứ hai, một đồng xu nằm xa trở về với đám.** Khi đó đồng xu vẫn tốt, và số đọc đầu là do làm nhầm. Có lẽ đồng xu chạm vào bàn, hoặc số 0 đã cũ. Bây giờ bạn biết nguyên nhân. Hãy báo cáo cả hai số đọc và nói bạn dùng số nào.
- **Khối lượng tăng dần hay giảm dần theo thứ tự cân.** Cái cân bị trôi. Hãy đưa cân về số 0 trước mỗi đồng xu.
- **Một đồng xu nằm xa, mà cả năm đúc lẫn nam châm đều không giải thích được.** Hãy nhìn kĩ nó. Có thể nó đến từ một nước khác, hoặc nó mòn nhiều hay bẩn. Nếu không tìm thấy gì, hãy nói như vậy. Nó ở lại trong bảng với lời chú "nằm xa, không tìm thấy nguyên nhân".

## Thay đổi một điều

Khung an toàn vẫn đúng cho những việc này: đếm các đồng xu, một nam châm yếu, không có trẻ nhỏ trong phòng.

- Cân một đồng xu trong đám hai mươi lần, thay vì hai mươi đồng mỗi đồng một lần. Bề rộng có nhỏ hơn không? Phần chênh ra thuộc về các đồng xu chứ không thuộc về cái cân.
- Lấy các đồng xu nằm xa ra từng đồng một, đồng xa nhất trước, và tính $G$ sau mỗi bước. Khi nào thì phép thử tỉnh dậy?
- Trước hết hãy phân loại các đồng xu bằng cách sờ và nhìn màu, che năm đúc đi. Rồi so với cái cân. Bạn đoán đúng bao nhiêu đồng?
