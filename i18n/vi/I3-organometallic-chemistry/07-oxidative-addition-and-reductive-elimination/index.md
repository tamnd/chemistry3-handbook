---
title: Cộng oxi hoá và tách khử
source: content/I3-organometallic-chemistry/07-oxidative-addition-and-reductive-elimination/index.md
source_hash: 37444d02
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:oxa-opening {fig=i3-07-opening-yellow-comes-back width=1}
Một dung dịch màu vàng nhận một chất khí và chuyển sang màu cam. Một khí trơ cuốn chất khí thứ nhất ra, và màu vàng trở lại [@wikipediavaska2026]. Đây là hình vẽ để xem. Phức iridium trong bình có nhãn ghi độc nếu nuốt phải, dính vào da hoặc hít phải [@wikipediavaska2026]. Hydrogen, chất khí của trang sau, bắt cháy trong không khí hết sức dễ dàng [@pubchem2026]. Iodomethane, xuất hiện ở Mục 4, độc nếu nuốt phải hoặc hít phải và bị nghi gây ung thư [@pubchemiodomethane2026].
:::

Hãy đọc mối nguy hiểm trong chú thích trước đã. Đó là lí do vì sao chương này có bút chì mà không có bình.

Rồi hãy nhìn hai mũi tên. Năm 1961, Lauri Vaska và J. W. DiLuzio mô tả một chất rắn màu vàng có iridium bên trong [@cottonvaska2013]. Dung dịch của chất ấy làm được một việc mà tế bào máu cũng làm được: nó lấy oxygen từ không khí, rồi trả oxygen lại. Màu sắc cho bạn biết oxygen đang ở đâu. Vàng là không có, cam là có. Khi người ta cho một khí trơ cuốn qua chất lỏng, hoặc làm ấm nó, màu vàng trở lại [@wikipediavaska2026].

Đó là một điều hay, nhưng oxygen thì lúc nào cũng sẵn sàng bám vào một kim loại. Vậy ta hãy đòi hỏi nhiều hơn. Cũng dung dịch ấy còn nhận cả *hydrogen*, và cũng trả hydrogen lại [@cottonvaska2013]. Khi người ta xem hydrogen đã đi đâu, họ thấy hai nguyên tử đã rời nhau. Mỗi nguyên tử nằm trên kim loại với một liên kết riêng.

Bây giờ hẳn bạn thấy không yên. Liên kết trong phân tử hydrogen thuộc loại mạnh. Kéo đứt một mol liên kết ấy tốn 436 kJ [@cox1989]. Hydrogen trong một bình kín ở nhiệt độ phòng không vỡ thành nguyên tử, một năm cũng không mà một triệu năm cũng không. Trong cái bình này thì có, mà không có ngọn lửa, không có tia lửa, cũng không có nhiệt. Ít lâu sau, hai nguyên tử lại tìm thấy nhau và bơi đi như chưa có gì xảy ra.

*Ai đã trả 436 kilôjun, và ai nhận lại số ấy?*

Câu trả lời là một bước duy nhất. Nó có một cái tên dài, và lúc đầu cái tên ấy đánh lừa hầu như tất cả mọi người. Gần như mọi chu trình ở các chương sau đều bắt đầu bằng bước này, và cũng bằng bước này, chạy ngược lại, gần như mọi chu trình đều trao sản phẩm của mình ra.

## Mục tiêu

Sau chương này, bạn có thể:

- nhận ra bước này qua ba thay đổi của nó: cộng hai, cộng hai, cộng hai;
- nói phức nào làm được bước này và phức nào không;
- đọc từ hình dạng của một sản phẩm xem hydrogen đã đến với kim loại bằng cách nào;
- đọc từ một phương trình tốc độ và một entropy xem iodomethane đã đến bằng cách nào;
- đoán trước khi nào bước này chạy ngược lại, và hai láng giềng nào ra đi.

## Bạn đã sẵn sàng chưa?

Bạn cần ba điều.

*Mười sáu trong một hình vuông.* Một hình vuông phẳng của một kim loại có tám electron d thì có 16 electron quanh kim loại, và một đám mây ở phía trên và phía dưới mặt phẳng vẫn trống (@sec:ctn-square). Một phức có 16 thường có một vị trí trống, còn một phức có 18 thì không (@def:ctn-empty-place).

*Tấn công từ phía sau.* Một bạn phản ứng có cặp electron đến với một nguyên tử carbon từ phía đối diện với nhóm rời. Ba láng giềng còn lại của carbon lật ngược như chiếc ô trong gió (@sec:sub-from-behind, @def:sub-walden-inversion).

*Hai phần của một hàng rào.* Hàng rào $\Delta G^\ddagger$ có một phần do năng lượng và một phần do trật tự: $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$. Một $\Delta S^\ddagger$ âm nhiều cho biết đỉnh đồi có trật tự hơn lúc đầu nhiều, chẳng hạn vì hai phân tử tự do đã thành một (@def:pas-entropy-of-activation, @law:pas-eyring).

1. Hãy đếm các electron quanh kim loại trong $\ce{IrCl(CO)(PPh3)2}$, trong đó Ph là vòng $\ce{C6H5}$. Iridium thuộc nhóm 9.
2. Số oxi hoá của iridium trong đó là bao nhiêu?
3. Một hàng rào có $\Delta H^\ddagger = 50$ kJ/mol và $\Delta S^\ddagger = -100$ J/(mol K). $\Delta G^\ddagger$ ở 300 K cao bao nhiêu?
4. Phần nào trong hai phần lớn lên khi nhiệt độ tăng?

Các câu trả lời là: $9 + 1 + 2 + 4 = 16$; 1; 80 kJ/mol; phần có entropy, vì trong đó có $T$.

## Dự đoán

Một kim loại đứng ở giữa một hình vuông. Một phân tử hydrogen đến, và cuối cùng mỗi nguyên tử hydrogen có liên kết riêng với kim loại.

1. Nếu cả hai nguyên tử hydrogen đến *cùng nhau*, cuối cùng chúng đứng cạnh nhau, hay ở hai phía đối diện của kim loại?
2. Bây giờ một phân tử $\ce{CH3-I}$ đến với một hình vuông như thế. Nó đến với đầu carbon đi trước, và dọc đường iodide buông ra. Cuối cùng iodide ở đâu?

Hãy viết hai câu trả lời của bạn ra. Mỗi câu một hình vẽ nhỏ là đủ.
