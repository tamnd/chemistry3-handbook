---
title: Quá trình Haber-Bosch
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/index.md
source_hash: a45bb46b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hab-opening {fig=t4-04-opening-a-steel-tower width=1}
Một tháp tổng hợp ammonia (amoniac) đang treo trên cần cẩu. Hãy tìm người đứng ở góc dưới bên phải. Trong một cái ống như thế, nitơ và hydrogen (hiđro) trở thành ammonia.
:::

Cái ống trong @fig:hab-opening cao bằng một ngôi nhà, và toàn bộ là thép dày. Khi nó làm việc, khí bên trong nóng chừng 450 °C và ép ra với áp suất gấp khoảng hai trăm lần áp suất không khí.

Tất cả chỉ vì một phân tử có bốn nguyên tử, NH₃. Có cần nhiều sức đến thế không?

Các bảng số nói là không. Chúng nói rằng ammonia là phía *bền*. Ở 25 °C và 1 bar, nitơ và hydrogen đáng lẽ phải thành 94 phần trăm ammonia, nếu chúng có bao nhiêu thời gian cũng được. Không cần nóng, không cần nén, không cần thép.

Có điều, chẳng ai đợi được lâu như vậy. Một cái bình ở 25 °C để cả năm vẫn không có ammonia, và một chất xúc tác tốt của nhà máy cũng không giúp gì ở đó. Ở 450 °C, chính chất xúc tác ấy làm việc trong vài giây. Nhưng ở nhiệt độ này và 1 bar, phản ứng dừng lại khi mới có 2 phân tử trong một nghìn là ammonia.

::: figure fig:hab-three-views {fig=t4-04-three-views-of-the-synthesis width=1}
Cùng một quá trình, nhìn ba lần: cái tháp, các phân tử trên sắt, và sổ sách của nhiệt.
:::

Vậy đây là câu hỏi của chương. *Vì sao phải nóng, nếu lạnh thì tốt hơn?* Câu trả lời có ba phần, và phần nào cũng nhìn thấy được từ bên ngoài: một cái cửa sổ, một cái vòng và một cầu thang. Nhờ ba thứ ấy, nhà máy đưa được gần hết khí của mình vào ammonia, tuy không lượt nào làm nổi việc đó (@fig:hab-three-views).

Chuyện này đáng để bạn bỏ thời gian. Nitơ trong khoảng một nửa lương thực của thế giới đã đi qua một cái tháp như thế [@ritchie2017]. Một phần của nó lúc này đang nằm trong cơ bắp của bạn.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính xem ở một nhiệt độ và một áp suất thì có thể có bao nhiêu ammonia, và so với một bảng số của năm 1923;
- vẽ cái cửa sổ mà nhà máy làm việc được trong đó, và nói điều gì đóng từng cạnh lại;
- nói chất xúc tác làm gì, và điều gì nó không bao giờ làm được;
- tính xem một cái vòng được lợi bao nhiêu và dòng xả của nó tốn bao nhiêu;
- nói vì sao tháp tổng hợp có nhiều tầng xúc tác với chỗ làm mát ở giữa;
- so một nhà máy với mức năng lượng nhỏ nhất có thể.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng toả nhiệt. Bạn làm nó nóng hơn và đợi cho đến khi nó yên. Bạn thấy nhiều sản phẩm hơn trước, hay ít hơn?
2. Trong một lượt, 20 phần trăm khí phản ứng. Phần còn lại được đưa trở về và đi vào lần nữa, và không thứ gì bị bỏ đi. Cuối cùng bao nhiêu phần trăm khí đã phản ứng?
3. Một phản ứng có $\Delta H^\circ = -46{,}1$ kJ/mol và $\Delta S^\circ = -99{,}4$ J/(K mol). Ở nhiệt độ nào thì $K = 1$?

Đây là các câu trả lời. Ở câu 1, bạn thấy ít hơn (@sec:far-heat). Ở câu 2 là toàn bộ, vì không có lối ra nào khác. Ở câu 3 là $46{\,}100/99{,}4 = 464$ K, tức 191 °C, và dưới nhiệt độ này thì sản phẩm thắng (@prop:rfm-turning).

> **Hằng số cân bằng.** Đó là một con số chỉ phụ thuộc vào nhiệt độ. Áp suất không thay đổi nó, và chất xúc tác cũng không (@law:far-mass-action, @sec:far-what-for).

> **Nguyên lí Le Chatelier.** Tăng áp suất thì có lợi cho phía có ít phân tử khí hơn (@sec:far-piston). Ở đây phía ấy là ammonia: hai phân tử của hỗn hợp thành một.

> **Dòng tuần hoàn và dòng xả.** Dòng tuần hoàn đưa trở về phần chưa phản ứng. Dòng xả là một dòng nhỏ đi ra ngoài, để một chất không bao giờ phản ứng khỏi dồn lại (@def:rec-recycle, @def:rec-purge).

> **Một chương để đọc, không phải để làm thử.** Hydrogen dưới áp suất, thép nóng và ammonia là việc của nhà máy, với những người được đào tạo. Không trang nào ở đây nói phải làm thế nào. Cả hai bài thực hành chỉ cần giấy và máy tính bỏ túi.

## Dự đoán

Một hãng có chất xúc tác mới. Ở cùng nhiệt độ và cùng áp suất, nó tốt gấp mười lần chất cũ. Khi cân bằng thì có thể có thêm bao nhiêu ammonia: gấp mười lần, thêm một chút, hay không thêm gì?

Hãy viết ra câu trả lời của bạn và một câu nói lí do. @sec:hab-same-end có lời giải.
