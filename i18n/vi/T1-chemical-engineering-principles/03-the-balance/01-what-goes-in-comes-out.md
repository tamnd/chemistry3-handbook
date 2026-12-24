---
title: Cái gì vào thì phải ra
source: content/T1-chemical-engineering-principles/03-the-balance/01-what-goes-in-comes-out.md
source_hash: c920e115
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáng thứ hai trong ví của bạn có 20 đồng. Trong ngày có 15 đồng vào và 12 đồng ra. Tối thứ hai trong ví có bao nhiêu? Bạn nói ngay là 23, chẳng cần nghĩ lâu.

Bạn vừa dùng ba thứ. Bạn có một đường khép kín: cái ví. Bạn có một khoảng thời gian: từ sáng đến tối. Và bạn tin chắc rằng tiền không tự mọc ra trong ví. Với ba thứ này, bạn làm được phép cân bằng cho cả một nhà máy đường.

::: figure fig:mbl-purse {fig=t1-03-purse width=1}
Cái ví như một chiếc hộp có đường bao. Bên phải là chỗ mà cách so sánh này không còn đúng: trong nhà máy hoá chất, một chất có thể được tạo ra hoặc bị dùng hết ở bên trong đường bao.
:::

So sánh với cái ví thì dễ hiểu, nhưng đến một chỗ thì nó không còn đúng (@fig:mbl-purse). Trong ví không có đồng tiền nào được đúc ra. Còn trong một cái hộp có phản ứng hoá học, một *chất* có thể được tạo ra ở bên trong, và một chất khác có thể bị dùng hết. Lát nữa ta sẽ nói đến chuyện đó.

## Một câu và một phương trình {#sec:mbl-the-sentence}

::: figure fig:mbl-look-here-first {fig=t1-03-look-here-first width=1}
Hãy nhìn vào đây trước. Đường nét chấm khép kín. Một mũi tên cắt nó khi đi vào, một mũi tên cắt nó khi đi ra, và phần màu xám là những gì ở bên trong.
:::

Hãy xem @fig:mbl-look-here-first bằng ngón tay. Đi theo đường nét chấm trọn một vòng. Ngón tay bạn đã gặp những mũi tên nào? Chỉ hai mũi tên ấy được tính. Bạn không cần biết trong hộp xảy ra chuyện gì.

::: definition def:mbl-mass-balance (Cân bằng vật chất) {lean="none: định nghĩa một phép cân bằng, không có gì để chứng minh"}
Hãy chọn một đường khép kín và một khoảng thời gian. **Cân bằng vật chất** là phép cân bằng của mọi khối lượng cắt đường ấy trong khoảng thời gian ấy:
$$ \text{tích lại} = \text{vào} - \text{ra} . $$ {#eq:mbl-mass}
*Tích lại* là độ thay đổi của những gì ở bên trong. Nó dương khi lúc cuối bên trong có nhiều hơn lúc đầu.
:::

Khoảng thời gian có thể là một đêm, một giờ hay một giây. Nếu bạn lấy một giờ, "vào" là khối lượng đi vào trong giờ ấy. Khi đó bạn có thể viết bằng lưu lượng: vào 1000 kg/h, ra 950 kg/h, vậy mỗi giờ tích lại 50 kg.

Trong câu này không có lời nào về những gì xảy ra trong hộp. Đó chính là sức mạnh của nó. Cái hộp có thể đun, khuấy, ép hay làm đông. Bạn vẫn tính được cho một cỗ máy mà bạn chưa bao giờ thấy bên trong.

## Bốn số hạng cho một chất {#sec:mbl-four-terms}

Với toàn bộ khối lượng, câu ấy có ba từ. Với một chất, nó có năm từ, vì phản ứng có thể tạo ra chất ấy hoặc dùng hết nó.

::: theorem thm:mbl-general (Phép cân bằng của một chất) {lean="none: một định luật tự nhiên cho khối lượng và nguyên tử, còn với một chất thì là định nghĩa của tạo ra và tiêu hao"}
Với mỗi chất, một đường khép kín và một khoảng thời gian,
$$ \text{tích lại} = \text{vào} - \text{ra} + \text{tạo ra} - \text{tiêu hao} . $$ {#eq:mbl-general}
Với toàn bộ khối lượng, và với các nguyên tử của từng nguyên tố, *tạo ra* và *tiêu hao* đều bằng không trong mọi biến đổi hoá học. Với riêng một chất, chúng bằng không khi không có phản ứng nào dùng hay tạo ra chất ấy ở bên trong đường bao.
:::

::: figure fig:mbl-four-terms {fig=t1-03-four-terms width=1}
Bốn số hạng, và tác động của chúng lên lượng chứa bên trong. Hai số hạng cắt đường bao. Hai số hạng kia xảy ra ở bên trong.
:::

Ở @fig:mbl-four-terms, hai mũi tên làm đầy cái hộp và hai mũi tên làm vơi nó. *Vào* và *ra* cắt đường bao. *Tạo ra* và *tiêu hao* không cắt gì cả, vì thế người ta hay quên chúng. Hãy nghĩ đến một cây nến trong hộp kín. Không có carbon dioxide đi vào, không có carbon dioxide đi ra, vậy mà lúc cuối vẫn có nhiều hơn. Nó đã được tạo ra. Còn sáp nến thì bị tiêu hao. Toàn bộ khối lượng trong hộp không đổi lấy một miligam.

Trong chương này không có phản ứng nào. Ta làm khô, đun cô, trộn, tách và rửa. Vì thế ta gạch bỏ hai số hạng, và lần nào cũng nói rõ lí do: *không có phản ứng*. Chương 4 sẽ đưa chúng trở lại.

::: figure fig:mbl-check-which-terms {fig=t1-03-check-which-terms width=1}
Câu hỏi tự kiểm tra. Bốn cái hộp. Với chất ghi dưới mỗi hộp, số hạng nào trong bốn số hạng bằng không?
:::

Hãy dừng ở @fig:mbl-check-which-terms trước khi đọc tiếp. Che phần trả lời của @chk:mbl-first-account lại, và ghi ra những số hạng bằng không cho từng hộp.

## Phép cân bằng đầu tiên: một lát bánh đang khô {#sec:mbl-first-account}

::: figure fig:mbl-water-goes-into-the-air {fig=t1-03-water-goes-into-the-air width=1}
Các phân tử nước rời vỏ bánh và bay vào giữa các phân tử của không khí. Trong hình có nhiều phân tử nước hơn trong không khí của một gian bếp, để bạn nhìn thấy chúng.
:::

Bánh mì gồm phần khô và nước. Để ngoài không khí, một số phân tử nước rời khỏi vỏ bánh (@fig:mbl-water-goes-into-the-air). Chúng không biến thành không khí. Chúng vẫn là phân tử nước, một nguyên tử oxygen với hai nguyên tử hydrogen, và bay lẫn giữa các phân tử khác. Bạn không thấy chúng, vì từng phân tử riêng lẻ quá nhỏ. Tinh bột, chất đạm và muối thì không bay được. Chúng ở lại trong bánh.

::: example ex:mbl-bread (Phần còn lại của lát bánh ở đâu?)
*Câu hỏi.* 100 g bánh mì có 38 phần trăm nước. Bánh khô dần, đến khi nước chỉ còn chiếm 12 phần trăm của phần còn lại. Còn lại bao nhiêu, và phần kia ở đâu?

*Đường bao* đi quanh miếng bánh. Có một mũi tên cắt nó: nước, trên đường đi ra.

*Phần khô.* Lúc đầu có $100 - 38 = 62$ g. Không có phần khô nào vào hay ra, nên lúc cuối vẫn có 62 g.

*Lúc cuối.* Bây giờ nước là 12 phần trăm của cả miếng, nên phần khô là 88 phần trăm. Miếng bánh còn lại nặng
$$ \frac{\qty{62}{g}}{\qty{0.88}{}} = \qty{70.5}{g} . $$

*Toàn bộ khối lượng.* Phần kia đã đi qua đường bao:
$$ \qty{100}{g} - \qty{70.5}{g} = \qty{29.5}{g} . $$

*Kiểm tra bằng nước.* Lúc đầu có 38 g nước. Lúc cuối có 12 phần trăm của 70,5 g, tức là 8,5 g. Hiệu là 29,5 g. Kết quả khớp, mà trước đó ta chưa hề dùng đến nước.
:::

::: figure fig:mbl-dry-bread-ties {fig=t1-03-dry-bread-ties width=1}
Vẫn lát bánh ấy, vẽ thành hai thanh. Phần sẫm, tức phần khô, dài bằng nhau ở cả hai. Nó nối hai thanh lại với nhau.
:::

@fig:mbl-dry-bread-ties cho thấy vì sao bài này ngắn như vậy. Bạn không bắt đầu từ nước, dù câu hỏi là về nước. Bạn bắt đầu từ phần *không có chuyện gì xảy ra với nó*. Ở Chương 2 nó mang tên "thứ đi thẳng qua". Từ đây trở đi ta gọi nó là *mối nối*.

Còn ổ bánh ở trang đầu thì sao? Nó mất 40 g, mà chỉ có nước bay được. Vậy lúc này 40 g nước đang ở trong không khí của gian bếp, hoặc đã theo cửa sổ ra ngoài. Nếu buổi tối ổ bánh có 38 phần trăm nước thì nó có 434 g phần khô. Buổi sáng, phần ấy là 434 trên 660 g. Lúc này ổ bánh có 34 phần trăm nước. Nó khô hơn một chút, nhưng chưa phải là bánh cũ.

Có giữ lại được 40 g ấy không? Được. Hãy đặt ổ bánh vào một cái hộp có nắp. Khi đó đường bao đi quanh cái hộp, không có gì cắt nó, và cái cân chỉ cùng một số suốt đêm. @lab:mbl-bread làm đúng như thế với một lát bánh.

::: check chk:mbl-first-account
1. Trở lại @fig:mbl-check-which-terms. Ở mỗi hộp trong bốn hộp, những số hạng nào bằng không?
2. Trong một bồn có 300 kg nước. Trong một giờ có 120 kg vào và 150 kg ra. Tích lại bao nhiêu, và lúc cuối trong bồn có bao nhiêu?
3. 100 g lát táo tươi có 85 phần trăm nước. Chúng khô dần, đến khi nước còn chiếm 20 phần trăm của phần còn lại. Lúc ấy chúng nặng bao nhiêu?
4. Một người bạn nói: "Tôi phơi 100 g bánh mì từ 38 xuống 12 phần trăm, vậy nó mất 26 g." Sai ở chỗ nào?
:::
