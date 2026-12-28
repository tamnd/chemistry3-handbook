---
title: Mẫu không phải là cánh đồng
source: content/E2-environmental-chemistry/13-measuring-a-trace/03-the-sample-is-not-the-field.md
source_hash: e74de826
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái chai sạch, giới hạn thấp, và thiết bị là loại tốt nhất mua được. Nó đo những gì nằm trong lọ. Còn bạn thì muốn biết điều gì đó về ngọn đồi, con sông hay cả năm. Ở giữa là một chuỗi những cái thìa.

## Một gam cho một ngọn đồi {#sec:trc-one-gram}

Sau một nhà máy cũ có một ngọn đồi 5000 tấn. Có người lấy từ đó về một túi một kilôgam. Một thìa từ cái túi đi vào cối nghiền, và một gam từ cối nghiền đi vào lọ. Bản báo cáo có ba chữ số. Nó nói về một phần trong năm tỉ phần của ngọn đồi (@fig:trc-one-gram).

::: figure fig:trc-one-gram {fig=e2-13-one-gram-of-a-hill width=1}
Từ ngọn đồi đến cái lọ. Ở mỗi bước có người đã chọn, và ở mỗi bước phần lớn vật liệu bị bỏ lại. Thiết bị chỉ thấy gam cuối cùng.
:::

Tập A1 có lí thuyết về cái thìa: một mẫu tốt là mẫu mà ở đó hạt nào cũng có cơ hội như nhau (@def:qst-representative). Ở đây ta cần phần gây đau đầu nhất khi gặp lượng vết. Một lượng vết trong đất hay trong bụi thường không trải đều như đường trong trà. Nó nằm trong vài hạt, như nho khô trong bánh: một mảnh sơn cũ, một giọt hắc ín, một mẩu vụn của viên thuốc.

::: example ex:trc-one-grain (Mảnh sơn không có ở đó)
Trong một cái túi, mỗi kilôgam có một mảnh sơn chì cũ, giữa một triệu hạt cát. Bạn lấy một gam. Khả năng mảnh sơn đi theo là bao nhiêu? Và nếu tính trung bình mỗi gam có một mảnh thì sao?

*Trước hết hãy đoán:* Với câu thứ hai, nhiều người nói: vậy thì tôi chắc chắn có nó.

*Phép tính:* Một gam là một phần nghìn của một kilôgam. Vậy khả năng là 1 trên 1000, và trong 999 trên 1000 trường hợp bản báo cáo của bạn nói "sạch". Khi trung bình mỗi gam có một mảnh, có thìa được hai hay ba mảnh, và có thìa không được mảnh nào. Khả năng không được mảnh nào là
$$ P_0 = \mathrm{e}^{-1} = \qty{0.37}{} . $$

*Điều này có nghĩa là:* dù trung bình thìa của bạn có một mảnh, bạn vẫn bỏ sót nó ở 37 trên 100 thìa. Và một cái thìa may mắn có được nó thì cho thấy nhiều hơn cái túi rất nhiều. Không thìa nào trong hai thìa ấy nói thật, và không thiết bị nào chữa được điều này (@fig:trc-grains).
:::

::: figure fig:trc-grains {fig=e2-13-grains-in-a-spoon width=1}
Sáu cái thìa từ một túi, trung bình mỗi thìa một mảnh. Máy tính đã múc các thìa này với một điểm xuất phát cố định, vậy hình là mô phỏng. Hãy đếm các mảnh, và nghĩ xem bản báo cáo cho từng thìa sẽ thế nào.
:::

Nếu trung bình thìa của bạn có $n$ hạt thuộc loại hiếm, thì khả năng không được hạt nào là $\mathrm{e}^{-n}$. Công thức đúng khi các hạt nằm rải rác ngẫu nhiên và cái thìa chỉ là một phần nhỏ của cái túi.

| Số hạt trung bình trong thìa, $n$ | 0,1 | 1 | 2 | 3 | 5 |
| --- | --: | --: | --: | --: | --: |
| Khả năng không được hạt nào, phần trăm | 90 | 37 | 14 | 5 | 0,7 |

Có hai cách chữa. Lấy một cái thìa lớn hơn. Hoặc nghiền mịn cái túi rồi trộn đều, trước khi lấy một gam. Khi ấy mảnh sơn thành một nghìn mẩu vụn, và gam nào cũng được vài mẩu. Vì thế một phòng thí nghiệm đất tốt có cái cối nghiền ngay ở cửa, và vì thế cối được lau sạch giữa hai túi.

## Mỗi giờ cũng là một chỗ lấy mẫu {#sec:trc-days}

Một con sông và không khí của một con phố thì tự trộn lấy. Ở đó bạn không cần cối nghiền. Nhưng chúng thay đổi theo thời gian, mà một cái chai đầy trong một phút. Ai sáng nào cũng đến lúc chín giờ thì biết nhiều về chín giờ (@sec:qst-river).

Với không khí thật thì chuyện này tệ đến đâu? Ta thử được, vì có những nơi mà giờ nào cũng có người nhìn. Hãy lấy trạm ở Riverside từ Chương 5, với bụi mịn của năm 2024 [@epaairdata2026]. Trạm có giá trị trung bình cho 359 ngày. Bây giờ giả sử thị trấn có ít tiền hơn, và cứ sáu ngày mới có một người đến thay tấm lọc. Có sáu cách bắt đầu, vào ngày 1 tháng 1, ngày 2 tháng 1 và cứ thế. Mỗi cách cho một dãy trung thực gồm sáu mươi ngày.

::: figure fig:trc-six-starts {fig=e2-13-six-starts width=1}
Một năm của một con phố, và sáu thị trấn có ít tiền hơn. Mỗi hàng là một dãy cứ sáu ngày có một tấm lọc, bắt đầu từ một ngày khác nhau của tháng Một. Thang bên trái là trung bình của dãy, và bên phải bạn thấy dãy ấy bắt được bao nhiêu ngày trên 35 µg/m³. Cả năm có tám ngày. Tính từ những giờ đã đo [@epaairdata2026].
:::

Với *trung bình của năm*, cả sáu dãy đều tốt. Chúng cho từ 12,0 đến 13,5 µg/m³, còn cả năm cho 12,6 (@fig:trc-six-starts). Sáu mươi ngày là đủ để biết trung bình, sai không quá một phần mười.

Với *những ngày tệ nhất*, chúng kém. Năm ấy có tám ngày trên 35 µg/m³. Một dãy không bắt được ngày nào, hai dãy bắt được một, và ba dãy bắt được hai. Nhân với sáu, như phải làm, thì các thị trấn báo cáo 0, 6 hoặc 12 ngày tệ. Ngày cao nhất của năm có 56 µg/m³, và năm trong sáu thị trấn không bao giờ nghe nói đến nó.

Vậy một kế hoạch tốt cho câu hỏi này lại kém cho câu hỏi kia. Một ngày hiếm cũng như mảnh sơn trong cái thìa.

## Câu hỏi trước, cái chai sau {#sec:trc-question}

Một kế hoạch lấy mẫu là câu trả lời cho một câu hỏi. Trước khi hỏi "mấy mẫu?", bạn hỏi "để làm gì?"

| Câu hỏi | Nó cần gì | Nó không cần gì |
| --- | --- | --- |
| Trong cả năm, dòng sông mang bao nhiêu? | nhiều mẫu nhỏ, rải ra mọi giờ và mọi trận lũ, trộn chung trong một bình cũng được | giá trị cao nhất |
| Có ngày nào vượt giới hạn không? | từng ngày, hoặc một máy lấy mẫu không bao giờ nghỉ | ba chữ số |
| Ở đây có chút nào chất ấy không? | mẫu từ những chỗ có lẽ tệ nhất | một trung bình công bằng |
| Nửa nào của cánh đồng tệ hơn? | cùng một kế hoạch ở cả hai nửa, cùng một cái thìa, trong cùng một ngày | giá trị thật |
| Việc sửa chữa có ích không? | những chỗ như nhau trước và sau, và một chỗ bên cạnh không sửa chữa gì | một phương pháp mới, tốt hơn, ở giữa chừng |

Hãy nhìn hàng cuối. Một phương pháp tốt hơn ở giữa một dãy là món quà làm gãy dãy ấy. Ở @sec:trc-limit-moves, bạn đã thấy nó gây ra điều gì. Nếu buộc phải đổi phương pháp, hãy đo bằng cả hai trong một thời gian.

Làm sao biết sai số lớn nhất của bạn nằm ở đâu? Lấy hai chai ở một chỗ, chai này sau chai kia. Lấy hai lọ từ một chai. Nếu hai chai khác nhau nhiều hơn hai lọ, thì một thiết bị tốt hơn không giúp được bạn (@law:qst-two-scatters). Với phần lớn các cánh đồng thì đúng là như vậy. Tiền nên dành cho nhiều chuyến đi hơn.

::: check chk:trc-plans
Trong @fig:trc-check-samples, bốn người có kế hoạch, và mỗi người có một câu hỏi.

1. Kế hoạch nào hợp với câu hỏi của nó? Với những kế hoạch kia, hãy nói chỗ nào hỏng.
2. Người ở bên ao không tìm thấy gì trong ba chai. Hãy viết câu mà cô ấy được phép nói.
3. Trung bình thìa của bạn có ba mảnh. Cứ 100 thìa thì mấy thìa không có mảnh nào?
:::

::: figure fig:trc-check-samples {fig=e2-13-check-samples width=1}
Cho câu tự kiểm tra. Bốn câu hỏi, và những chỗ hoặc những lúc có người lấy mẫu. Các chấm là mẫu. Những chỗ sẫm màu là điều không ai biết. Hình vẽ.
:::
