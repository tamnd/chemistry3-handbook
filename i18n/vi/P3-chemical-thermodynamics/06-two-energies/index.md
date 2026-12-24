---
title: Hai năng lượng cho nhà hoá học
source: content/P3-chemical-thermodynamics/06-two-energies/index.md
source_hash: d3313647
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:gib-opening-two-bags {fig=p3-06-opening-two-bags width=1}
Hai chiếc túi kín. Trái: một túi giữ ấm tay, mặt trước và mặt sau. Sắt, nước, than và không khí làm nó nóng 55 đến 70 °C trong tối đa 8 giờ, theo chữ in trên túi. Phải: một túi lạnh dùng ngay. Túi này chứa urea và một túi nước nhỏ. Ảnh: Suricata, CC BY-SA 3.0; Donald Trung Quoc Don, CC BY-SA 4.0.
:::

Trong ngăn kéo của một hiệu thuốc có hai chiếc túi. Một chiếc dành cho bàn tay lạnh trong túi áo khoác: ở ngoài không khí, nó nóng lên và nóng như thế hàng giờ. Nó nóng quá, không được để lâu trên da: theo chữ in trên túi, nó chỉ dùng cho bàn tay, và chỉ trong thời gian ngắn. Chiếc kia dành cho cái đầu gối bị đau. Khi túi nước nhỏ bên trong vỡ ra, chưa đến một phút sau nó đã lạnh như nước trong tủ lạnh. @fig:gib-opening-two-bags cho thấy cả hai. Hai túi đều kín, và trong chương này chúng cứ kín như thế. Chữ in trên túi nóng dặn không được mở miếng đệm ra, còn chữ in trên túi lạnh dặn để xa trẻ em.

Trong túi nóng, sắt bị gỉ. Trong túi lạnh, một chất rắn tan vào nước. Biến đổi này toả nhiệt, biến đổi kia thu nhiệt, và chẳng ai phải đẩy biến đổi nào cả. Nếu bạn chỉ hỏi về nhiệt thì hai chiếc túi không có gì chung.

Chương 4 cho một cách phán xét sòng phẳng. Ghi entropy của túi, ghi entropy của căn phòng, rồi cộng lại. Cách ấy đúng, nhưng phiền: ai hỏi về một chiếc túi lại phải giữ thêm một cuốn sổ cho cái ngăn kéo, cái bàn và không khí của cả thành phố. Có con số nào chỉ thuộc về chiếc túi, nằm sẵn trong bảng, và đã trả xong phần của căn phòng không?

Có hai con số như thế, một cho những thứ để ngoài không khí và một cho những thứ trong bình thép kín. Chúng không chỉ quyết định chiều của biến đổi. Chúng còn cho biết bạn lấy ra được bao nhiêu công, và chúng tìm ra một entropy từ một độ dài. Và chúng cho thấy vì sao nước là nước đá khi ở dưới 0 °C và là chất lỏng khi ở trên đó.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra năng lượng Gibbs và năng lượng Helmholtz từ định luật thứ hai, và nói khi nào thì hỏi năng lượng nào;
- tính công lớn nhất mà một biến đổi có thể cho, và nói vì sao nhiệt không phải là giới hạn;
- đọc một nhiệt độ và một năng lượng từ một tiếp tuyến, và đi từ năng lượng này sang năng lượng khác;
- tìm độ biến thiên entropy bằng một cái thước và một cái nhiệt kế;
- nói năng lượng Gibbs thay đổi thế nào theo nhiệt độ và theo áp suất.

## Bạn đã sẵn sàng chưa?

Từ Chương 4, bạn cần bất đẳng thức Clausius: một hệ nhận nhiệt $\mathrm{d}q$ ở nhiệt độ $T$ thì được thêm ít nhất là entropy $\mathrm{d}q/T$. Đó là @eq:one-clausius. Từ Chương 2, bạn cần enthalpy, $H = U + pV$. Ở áp suất không đổi, độ biến thiên của nó chính là nhiệt, khi không có công nào ngoài công của không khí.

Tập P2 đã dùng quy tắc $\Delta G = \Delta H - T\,\Delta S$ (@eq:why-gibbs). Ở đó nó đến từ hai cái cột. Ở đây ta hỏi nó dùng được vào việc gì, và nó dừng lại ở đâu.

Chương 6 của tập F1 có phần giải tích. Một đạo hàm riêng là độ dốc của một mặt cong khi ta vặn một trong hai cái núm, và @sec:var-alpha-kappa có hai đạo hàm như thế cho nước. Lấy hai độ dốc theo thứ tự nào cũng được (@thm:var-schwarz). Nếu điều này nghe lạ tai, hãy xem các hình ở đó trước. Ta không dùng gì sâu hơn thế.

## Dự đoán

Một sợi dây cao su treo trên móc và mang một quả nặng, như trong hình vẽ @fig:gib-rubber-warm-and-cold. Không ai cần dựng lại cảnh này: James Joule đã đo nó vào năm 1859. Dây cao su ấm lên. Quả nặng đi lên, đi xuống, hay đứng yên?

Hãy viết ra câu trả lời của bạn và một lí do. Nghĩ đến một sợi dây thép thì không giúp bạn đoán đúng đâu. @sec:gib-rubber có các con số của Joule.
