---
title: Đơn vị, lưu lượng và thành phần
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/index.md
source_hash: ad6352c4
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ucf-opening-tanker-and-spoon {fig=t1-02-opening-tanker-and-spoon width=1}
Một xe bồn chở 20 tấn sữa, một thìa cà phê, một vòi nước nhà bếp và một chiếc đồng hồ. Chúng đứng cạnh nhau ở đây chỉ vì chương này cần cả bốn.
:::

Một xe bồn chở 20 tấn sữa đến nhà máy sữa (@fig:ucf-opening-tanker-and-spoon). Sữa trắng, lỏng và nặng, nhưng 20 tấn sữa thì khó hình dung lắm. Chừng ấy là bao nhiêu? Đong được bao nhiêu thìa cà phê? Và vòi nước nhà bạn phải chảy bao lâu mới đầy một cái bồn như thế?

Hai người ngồi xuống với tờ giấy và trả lời. Người thứ nhất viết: *bốn triệu thìa*. Người thứ hai viết: *khoảng hai ngày*. Bạn nhìn hai mẩu giấy trong @fig:ucf-two-slips. Ai đúng?

::: figure fig:ucf-two-slips {fig=t1-02-two-slips width=1}
Hai câu trả lời cho cùng một xe bồn. Hãy đọc chữ cuối cùng trên mỗi mẩu giấy.
:::

Cả hai đều đúng. Họ thậm chí không trái ý nhau, vì họ trả lời hai loại câu hỏi. Người thứ nhất *đếm*: có chừng này sữa ở đây. Người thứ hai nhìn vào một thứ đang *chảy*, và hỏi mất bao lâu.

Trên giấy, hai loại ấy trông giống nhau. "20 000 lít" và "450 lít mỗi giờ" đều là một con số có chữ lít đi kèm. Vì thế người ta đem chúng ra cộng, so sánh và lẫn lộn chúng, rồi một nhà máy trên giấy làm ra nhiều sữa gấp đôi chỗ sữa đã đưa vào. Có một chữ thứ hai cũng gây rắc rối như vậy: *phần trăm*. Câu "Bánh mì có 38 phần trăm nước" nghe đã trọn vẹn. Nhưng đó là 38 phần trăm của cả ổ bánh, hay là 38 g cho mỗi 100 g phần khô của bánh? Bạn sẽ thấy hai cách hiểu ấy khác nhau nhiều.

Ở Chương 1, bạn đã vẽ các mũi tên. Trong chương này, các mũi tên có những con số của mình, và mỗi con số có những chữ phải đi cùng nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt một lượng với một lưu lượng, và dùng thời gian để đổi từ cái này sang cái kia;
- đo một lưu lượng bằng ca đong và đồng hồ, và nói được số đo ấy chắc đến đâu;
- đổi một lưu lượng giữa khối lượng, thể tích và số mol, và tìm tốc độ trong ống;
- đổi một thành phần từ số mol sang khối lượng rồi đổi ngược lại;
- nói được một phần trăm là phần trăm của cái gì, và là ướt hay khô;
- chọn một cơ sở tính toán làm cho bài toán ngắn lại, rồi nhân kết quả lên cho lưu lượng thật.

## Bạn đã sẵn sàng chưa?

1. Một mol nước nặng 18,0 g. Có bao nhiêu mol trong 90 g nước?
2. Một lít dầu ăn nặng 0,92 kg. 5 L dầu nặng bao nhiêu?
3. Một người bạn đo cái bàn bằng thước và nói "1,4372 m". Trong các chữ số ấy, bạn tin được mấy chữ số?

Đây là các câu trả lời. Câu 1 là 5,0 mol. Câu 2 là 4,6 kg. Ở câu 3, bạn tin ba chữ số, có lẽ bốn: cái thước chỉ đến milimét, và mép bàn cũng không sắc nét hơn thế. Tập P1 nói về mol trong Chương 2 và về khối lượng riêng trong Chương 1. Tập F3 có một chương về các chữ số đáng tin.

> **Một mol khí.** Một mol là $6{,}022\times10^{23}$ hạt. Một mol của bất kì khí loãng nào cũng chiếm gần như cùng một thể tích, dù phân tử của nó là gì. Ở 0 °C và 1 bar, thể tích ấy là 22,7 L. Khí ấm cần nhiều chỗ hơn, còn khí bị nén cần ít chỗ hơn. Với lượng chất $n$ trong thể tích $V$ ở áp suất $p$ và nhiệt độ $T$ tính bằng kelvin, ta có $pV = nRT$. Chương 13 của Tập P1 kể người ta đã tìm ra điều này như thế nào. Ở đây bạn chỉ cần dùng nó.

## Dự đoán

Vòi nước nhà bếp của bạn làm đầy một ca đong trong 4 giây. Có người thay đoạn ống cuối cùng bằng một đoạn có đường kính chỉ bằng một nửa, rồi vặn vòi đến khi ca lại đầy trong 4 giây. Nước trong đoạn ống hẹp chảy nhanh như trước, nhanh gấp đôi hay nhanh gấp bốn? Hãy viết ra câu trả lời và một lí do. Bạn sẽ gặp phép đo ở @sec:ucf-narrow-and-wide.
