---
title: Một pi đổi lấy một sigma
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/01-one-pi-for-one-sigma.md
source_hash: f5db9a29
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bồn styrene (stiren) đang biến thành polystyrene (polistiren) thì nóng lên. Không ai đưa nhiệt ấy vào. Nó đến từ chính sự lớn lên: mỗi đơn vị nối vào mạch toả ra một chút, và trong một cái bồn có nhiều đơn vị đến mức không ai đếm nổi.

Bạn thấy được nhiệt ấy từ đâu ra khi so sánh các liên kết trước và sau. Monomer có một liên kết đôi giữa hai nguyên tử carbon, gồm một liên kết sigma và một liên kết pi. Trong mạch thì liên kết pi không còn nữa, và hai nguyên tử carbon ấy chỉ nối với nhau bằng liên kết sigma. Thay vào chỗ của nó là một liên kết sigma mới, nối sang đơn vị tiếp theo.

::: figure fig:cei-three-views {fig=m1-08-three-views-acrylic width=1}
Thuỷ tinh hữu cơ theo ba cách nhìn. Bạn thấy một khối trong suốt. Bạn hình dung một mạch có hai nhóm ở mỗi nguyên tử carbon thứ hai. Bạn viết mắt xích trong dấu ngoặc. Các quả cầu của mạch thay cho đơn vị chứ không phải cho nguyên tử.
:::

## Hai liên kết và một ước đoán {#sec:cei-two-bonds}

Vậy sự lớn lên là một cuộc đổi chác: một liên kết pi lấy một liên kết sigma. Cái nào trong hai cái đáng giá hơn?

Năng lượng của một liên kết, lấy trung bình trên nhiều phân tử, là 83 kcal/mol cho $\ce{C-C}$ và 146 kcal/mol cho $\ce{C=C}$ [@bondenergies2026]. Theo đơn vị của chúng ta, đó là 347 và 611 kJ/mol. Vậy một liên kết đôi *kém* hai liên kết đơn. Nửa thứ hai của nó, liên kết pi, chỉ đáng giá $611 - 347 = 264$ kJ/mol, còn liên kết đơn mới thì đáng giá 347.

::: figure fig:cei-pi-becomes-sigma {fig=m1-08-pi-becomes-sigma width=1}
Cuộc đổi chác tính bằng năng lượng. Mở một liên kết pi tốn 264 kJ/mol, và một liên kết sigma mới trả lại 347 kJ/mol. Tính từ các năng lượng liên kết trung bình.
:::

::: example ex:cei-heat-from-bonds (Nhiệt của sự lớn lên từ hai con số)
Một mol liên kết đôi toả ra bao nhiêu nhiệt khi trở thành mạch?

Một $\ce{C=C}$ biến mất và hai $\ce{C-C}$ vào thay: cái còn lại giữa hai nguyên tử, và cái nối sang bên cạnh. Vậy
$$ \Delta H \approx E(\ce{C=C}) - 2E(\ce{C-C}) = 611 - 2 \times 347 = \qty{-83}{kJ/mol}. $$ {#eq:cei-heat-from-bonds}
Dấu trừ nói rằng nhiệt đi ra ngoài. Không liên kết nào khác đổi loại, nên không có gì khác vào phép cộng.

Tính bằng kilocalo thì bạn được $146 - 166 = -20$ kcal/mol, tức $-84$ kJ/mol. Hai kết quả chỉ khác nhau ở chỗ làm tròn.
:::

Đây là một ước đoán thô, và nó không biết gì về monomer. Với ethene (etilen), với styrene và với thuỷ tinh hữu cơ, nó đều cho cùng một số 83 kJ/mol. Bạn sẽ thấy điều đó sai, và cách nó sai lại là phần có ích nhất.

## Dụng cụ nói gì {#sec:cei-what-the-instrument-says}

Năm 1950, Donald Roberts ở National Bureau of Standards tại Washington gom các giá trị nhiệt đã công bố vào một bảng [@roberts1950heats]. Một số đến từ một nhiệt lượng kế, trong đó monomer biến thành polymer. Số khác đến từ nhiệt cháy của monomer và của polymer: đốt cả hai, và hiệu số là nhiệt của bước nằm giữa chúng. Đó là định luật Hess đang làm việc (@law:hea-hess).

::: figure fig:cei-heats {fig=m1-08-heats-of-eight-monomers width=1}
Nhiệt mà tám monomer toả ra khi nối vào mạch, tính cho một mol đơn vị. Số đo, lấy từ bảng năm 1950 [@roberts1950heats, pages 222 to 224]. Đường nét đứt là ước đoán của @ex:cei-heat-from-bonds. Hai dấu của α-methylstyrene (α-metylstiren) thuộc về các mạch ngắn có trung bình 15 và 7,5 đơn vị. Giá trị của propene (propen) được đo ở −74,5 °C.
:::

Hãy nhìn đầu thấp trước. Styrene cho 69,9 kJ/mol và methyl methacrylate cho 54,4. Ước đoán từ hai liên kết nói là 83. Với α-methylstyrene thì chưa còn được một nửa ước đoán. Tất cả các monomer này đều mở cùng một loại liên kết pi và đóng cùng một loại liên kết sigma. Vậy phần nhiệt còn thiếu không nằm ở hai liên kết ấy, và ta phải tìm nó ở các nhóm bên cạnh. @sec:crowded-monomers làm việc đó.

Các monomer chỉ có mặt ở đây như những con số trong một bảng. Vài chất trong số chúng là chất độc, và chỉ nhà máy mới làm việc với chúng. Chất dẻo đã làm xong là một chất khác.

::: figure fig:cei-estimate-and-measure {fig=m1-08-estimate-and-measure width=1}
Ước đoán và số đo đặt cạnh nhau. Cột cuối là phần nhiệt mà ước đoán hứa nhưng không đến. Các giá trị là số đo [@roberts1950heats], các hiệu số là kết quả tính.
:::

Với ethene thì trạng thái có ý nghĩa. Khi chất khí biến thành polymer rắn, 106,3 kJ/mol đi ra [@roberts1950heats, page 222]. Số này lớn hơn ước đoán. Nhưng một phần của nhiệt ấy không dính dáng gì đến liên kết: một chất khí trở thành chất rắn cũng toả nhiệt. Nếu coi cả hai đều là chất khí thì cũng bảng ấy có 93,3 kJ/mol, lấy từ một phép tính. Các năng lượng trung bình của @eq:cei-heat-from-bonds được lập cho chất khí, và so với con số này thì ước đoán thấp hơn 10 kJ/mol.

::: pitfall pit:cei-per-mole-of-what (Cho mỗi mol của cái gì?)
Nhiệt của sự lớn lên được tính cho một mol *đơn vị*, không phải cho một mol mạch. Một mạch có 1000 đơn vị đã toả nhiệt của nó 1000 lần. Với một mol mạch như thế, nhiệt sẽ là 70 000 kJ, và không ai viết như vậy. Khi so sánh hai bài báo, bạn cũng hãy nhìn các trạng thái, vì "lỏng sang rắn" và "khí sang khí" là hai con số khác nhau.
:::

## Một lời cảnh báo bằng con số {#sec:cei-a-warning}

70 kJ/mol nghĩa là gì trong một cái bồn? Sự lớn lên khi ấm lên thì chạy nhanh hơn, chạy nhanh hơn thì mỗi giây toả nhiều nhiệt hơn, và cứ thế nó có thể vượt khỏi tầm kiểm soát. Các nhà máy sợ điều này. Con số tiếp theo là một lời cảnh báo. Đó là điểm cuối tính được khi không sôi, không làm nguội và không mất mát, chứ không phải điều mà ai đó để cho xảy ra.

::: example ex:cei-heat-without-cooling (Nếu nhiệt không thoát ra được chút nào)
Styrene lỏng nguyên chất ở 25 °C biến hết thành polystyrene, và toàn bộ nhiệt ở lại bên trong. Nó nóng đến đâu?

Nhiệt là 69,9 kJ cho một mol đơn vị. Nó phải làm nóng polymer vừa hình thành. Polystyrene nhận vào bao nhiêu thì người ta đã đo và ghi vào bảng: từ 25 °C đến 327 °C, một mol đơn vị nhận $81{,}1 - 19{,}4 = 61{,}7$ kJ [@gaur1982styrene, page 323]. Vậy ở 327 °C vẫn còn dư 8 kJ.

Chất lỏng sẽ nóng thêm hơn 300 K. Từ rất lâu trước đó monomer đã sôi, và hơi của nó thì cháy được.
:::

Vì thế không nhà máy nào để một khối lớn monomer nguyên chất lớn lên mà không có lối ra cho nhiệt. Họ cho nó lớn lên trong những giọt nhỏ có nước bao quanh, hoặc trong một màng mỏng, hoặc họ cho monomer vào từ từ để lúc nào cũng không có nhiều. Cách nào cũng là giữ cho nhiệt và bề mặt đi với nhau. Không cách nào là việc của nhà bếp hay của trường học.

::: figure fig:cei-hazard {fig=m1-08-heat-of-growth-is-a-hazard width=1}
Vì sao làm nguội là một cuộc chạy đua. Nhiệt sinh ra ở khắp nơi trong khối chất, nhưng chỉ thoát ra được qua vách. Khi cái bình rộng gấp đôi, nó chứa nhiều nhiệt gấp tám, mà vách của nó chỉ lớn gấp bốn. Tính cho một hình lập phương.
:::

Ngày 31 tháng 1 năm 2006, một nhà máy ở Morganton, bang North Carolina, thua cuộc chạy đua này. Nhà máy làm phụ gia cho sơn từ các monomer acrylic, và hôm ấy họ muốn một mẻ lớn hơn một chút so với công thức. Nhiệt toả ra nhanh hơn gấp đôi mức thường ngày, và như thế là nhanh hơn mức mà bộ ngưng tụ mang đi được. Hơi dung môi thoát ra khỏi bình phản ứng và phát nổ. Một công nhân thiệt mạng và 14 người bị thương. Những người điều tra thấy rằng các biện pháp bảo vệ cơ bản chống lại việc mất kiểm soát như thế đã không có [@csb2007].

::: check chk:one-pi-for-one-sigma
1. Một liên kết pi trở thành một liên kết sigma. Cái nào đáng giá hơn, và phần chênh lệch đi đâu?
2. Hãy nhìn @fig:cei-check-which-gives-more. Monomer nào trong hai monomer toả nhiều nhiệt hơn cho một mol đơn vị, và vì sao ước đoán của @ex:cei-heat-from-bonds không giúp được bạn?
3. Một mạch đã lớn từ 500 lên 1000 đơn vị. Nhiệt của một bước đã đi ra bao nhiêu lần?
4. Vì sao một cái bồn lớn nóng hơn một cái chai nhỏ đựng cùng chất lỏng?
:::

::: figure fig:cei-check-which-gives-more {fig=m1-08-check-which-gives-more width=1}
Cho câu 2 của phần tự kiểm tra. Hai monomer. Chúng khác nhau một nhóm methyl.
:::
