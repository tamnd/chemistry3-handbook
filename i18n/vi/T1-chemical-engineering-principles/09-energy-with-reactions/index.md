---
title: Năng lượng khi có phản ứng
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/index.md
source_hash: 824a2e6b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:enr-opening-two-chimneys {fig=t1-09-opening-two-chimneys width=1}
Một buổi sáng băng giá. Hai ngôi nhà sưởi bằng khí đốt. Trên một ống khói có đám mây trắng dày, trên ống khói kia thì hầu như không có.
:::

Buổi sáng băng giá, âm năm độ. Hai ngôi nhà đứng cạnh nhau, và cả hai đều sưởi bằng khí đốt. Trên ngôi nhà bên trái có một đám mây trắng dày. Trên ngôi nhà bên phải bạn chỉ thấy một dải mờ mỏng, và nó bắt đầu ở phía trên miệng ống khói chừng một cánh tay.

"Nhìn kìa," ông chủ nhà bên phải nói. "Nhà ấy đang thổi tiền lên trời."

Trong hai ngôi nhà, nhà nào đốt nhiều khí hơn để có cùng hơi ấm (@fig:enr-opening-two-chimneys)? Hãy chọn một nhà rồi mới đọc tiếp.

Đó là ngôi nhà bên phải, nhà có dải mờ mỏng. Theo phép tính của chúng tôi, nó cần nhiều khí hơn khoảng 14 phần trăm. Còn đám mây trắng thì không phải là khói. Đến cuối Mục 9.3, bạn sẽ tự tính ra được cả hai câu này, chỉ với một cái bảng và một cây bút chì.

::: figure fig:enr-three-views-boiler {fig=t1-09-three-views-boiler width=1}
Nồi hơi của một ngôi nhà. Bạn thấy gì, các phân tử làm gì, và cuốn sổ nói gì.
:::

Ở Chương 8, một dòng nóng lên vì có thứ khác truyền nhiệt cho nó. Bây giờ nhiệt đến từ chính dòng ấy. Methane và oxygen đi vào hộp, còn carbon dioxide và nước đi ra (@fig:enr-three-views-boiler). Bảng hơi nước không giúp được gì ở đây. Bạn cần một loại bảng thứ hai, và Tập P2 đã đặt nó vào tay bạn rồi: nhiệt tạo thành.

Trong mọi bước của một nhà máy, những bước có phản ứng chuyển nhiều năng lượng nhất. Chúng sưởi ấm nhà cửa, chúng làm nhà máy chạy, và chúng quyết định cái máy phải to đến đâu. Có những phản ứng lại phải được *làm nguội* suốt ngày đêm, nếu không thì chúng vượt khỏi tay người vận hành.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phép cân bằng năng lượng cho một cái hộp có phản ứng bên trong, từ một bảng nhiệt tạo thành;
- nói được một hoá đơn hay một tờ quảng cáo đang dùng nhiệt trị nào trong hai nhiệt trị;
- tìm ra phần mà ống khói mang đi, từ hai số đo;
- nói vì sao đám mây trắng không phải là khói, và nó cho biết gì về nồi hơi;
- tính nhiệt độ của một ngọn lửa không mất nhiệt, và nói vì sao ngọn lửa thật nguội hơn;
- nói một nhà máy ammonia toả ra bao nhiêu nhiệt, và điều gì xảy ra khi không ai lấy nhiệt ấy đi.

## Bạn đã sẵn sàng chưa?

1. Carbon cháy thành carbon monoxide, và carbon monoxide cháy thành carbon dioxide. Bạn biết nhiệt của cả hai bước. Làm thế nào để có nhiệt khi carbon cháy một mạch thành carbon dioxide?
2. Một mol methane cháy với 20 phần trăm không khí dư. Những khí nào đi ra, và mỗi khí bao nhiêu mol?
3. Một dòng đều đặn 2 kg/s đi qua một cái hộp, và khi ra nó có thêm 50 kJ/kg. Bao nhiêu nhiệt đã đi vào hộp?

Đây là câu trả lời. Ở câu 1, bạn cộng chúng lại. Đi đường nào không quan trọng, chỉ điểm đầu và điểm cuối là quan trọng (@sec:hea-hess-law). Ở câu 2, đi ra có 1 mol carbon dioxide, 2 mol nước, 0,40 mol oxygen và 9,03 mol nitơ, tổng cộng 12,43 mol. (Chương 4 đã đếm chúng. Khung bên dưới đếm lại trong hai dòng.) Ở câu 3 là 100 kW (@thm:enf-flow).

> **Khí trong ống khói.** Một mol methane cần 2 mol oxygen. Với 20 phần trăm dư, nó nhận 2,4 mol, nên còn thừa 0,4 mol. Cứ một mol oxygen thì có $79/21 = 3{,}76$ mol nitơ đi cùng, và như thế là $2{,}4 \times 3{,}76 = 9{,}03$ mol. Đó là hỗn hợp khí mà chúng ta sẽ theo dõi suốt cả chương.

> **Nhiệt tạo thành.** $\Delta_\mathrm{f}H^\circ$ là nhiệt khi tạo ra một mol chất từ các nguyên tố của nó, tất cả ở 25 °C và 1 bar (@def:hea-formation). Một nguyên tố ở dạng thường gặp thì có giá trị bằng 0, vì chẳng phải tạo ra gì cả.

> **Dấu.** Thứ gì đi *vào* hộp thì dương, như ở Chương 8. Một ngọn lửa toả nhiệt ra có $\dot Q$ âm.

## Dự đoán

Một ngọn lửa khí đốt nhận vừa đúng lượng không khí nó cần. Rồi có người cho nó nhiều không khí gấp đôi. Trước hay sau thì toàn bộ khí cũng cháy hết. Bây giờ ngọn lửa nóng hơn, nóng như cũ, hay nguội hơn?

Hãy ghi câu trả lời của bạn và một câu nêu lí do. Lời giải ở @sec:enr-air-cools.
