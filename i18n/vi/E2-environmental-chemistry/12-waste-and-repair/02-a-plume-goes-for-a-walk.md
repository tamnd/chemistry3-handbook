---
title: Một vệt ô nhiễm đi dạo
source: content/E2-environmental-chemistry/12-waste-and-repair/02-a-plume-goes-for-a-walk.md
source_hash: 41a58a40
translator: agent:vi-2026-12
reviewed_by: ""
---

## Dưới đó không có con sông nào {#sec:wst-no-river}

Hãy vẽ nước ngầm. Lấy một tờ giấy, vẽ một bãi cỏ, rồi cho thấy nước ở đâu. Hãy làm trước khi đọc tiếp.

Các nhà nghiên cứu người Áo đã nhờ 177 học sinh khoảng 13 tuổi làm việc này, cùng 73 sinh viên sắp thành giáo viên. 47 phần trăm học sinh vẽ một con sông dưới lòng đất, và 15 phần trăm vẽ một cái hồ. Trong số sinh viên, 30 phần trăm vẽ sông và 31 phần trăm vẽ hồ. Nước giữa các hạt và trong các khe nứt, tức là câu trả lời đúng, chỉ có ở 3 phần trăm học sinh và 11 phần trăm sinh viên [@unterbruner2016]. Vậy nếu trên giấy của bạn có một con sông thì bạn cũng không lẻ loi.

::: figure fig:wst-between-grains {fig=e2-12-water-between-grains width=1}
Trái: một nắm cát ướt, phóng to. Nước lấp đầy các khe, và nó phải đi vòng qua từng hạt. Phải: hình ảnh mà nhiều người có trong đầu. Hình vẽ.
:::

Dưới một độ sâu nào đó, mọi khe của đất đều đầy nước. Đó là nước ngầm, và chỉ có thế thôi (@fig:wst-between-grains). Trong cát, các khe chiếm khoảng 30 phần trăm chỗ. Vậy một mét khối đất này chứa 300 lít nước. Nếu gọi nó là cái hồ thì đó là một cái hồ đầy đá.

Vì thế nó chậm. Cục Khảo sát Địa chất Hoa Kỳ gọi 1 foot một ngày, tức là 30 cm, là tốc độ cao đối với nước ngầm, và ở đầu chậm họ nêu 1 foot trong mười năm. Sông thì đi khoảng 1 foot trong một *giây* [@usgsgroundwater1998].

## Độ dốc, đất, khe hở {#sec:wst-water-speed}

Điều gì làm nó nhanh hơn? Ba điều, và bạn đoán được cả ba. Lấy một ống nước tưới vườn nhồi đầy cát. Nâng một đầu lên cao hơn, nước ra nhiều hơn. Thay cát bằng sỏi, nước ra nhiều hơn. Còn điều thứ ba thì hơi lạ: cùng một lượng nước lại đi *nhanh hơn* khi giữa các hạt có ít chỗ hơn, giống như con sông ở khúc hẹp.

::: law law:wst-water-speed (Nước ngầm đi nhanh đến đâu) {evidence=xp:wst-borden lean="none: một định luật thực nghiệm"}
$$ v = \frac{K\,i}{\varepsilon} $$ {#eq:wst-water-speed}
Ở đây $v$ là tốc độ của nước, $i$ là độ dốc của mặt nước ngầm (cứ đi một mét thì nó hạ xuống bao nhiêu mét), $\varepsilon$ là tỉ lệ chỗ trống dành cho các khe, còn $K$ là độ dẫn nước của đất, tính bằng m/s. Nó nói đất này cho nước đi qua dễ đến đâu.
:::

Chữ $K$ hoa là một chữ không may, vì trông nó giống $K_\mathrm{d}$ mà chẳng liên quan gì. Trong chương này, $K$ không có chỉ số luôn là độ dẫn nước. Nó vào khoảng $10^{-3}$ m/s với cát thô, $10^{-4}$ với cát và $10^{-6}$ với đất bụi. Với sàn đất sét của bãi chôn lấp, quy định đòi $10^{-9}$. Có thể đo nó bằng cách bơm thử ở giếng, hoặc bằng một mẫu đất trong phòng thí nghiệm. Định luật đúng cho dòng chảy chậm và êm, mà nước ngầm thì gần như lúc nào cũng thế. Nó từ đâu ra, và quanh một cái giếng thì xảy ra điều gì, đó là chuyện của E6.

::: example ex:wst-walk (Dưới khoảng sân)
Cát dưới sân có $K = 1{,}0\times10^{-4}$ m/s và 30 phần trăm khe hở. Mặt nước ngầm hạ 5 m trên 1000 m. Mỗi ngày nước đi được bao xa, và mỗi năm?

Trước hết hãy đoán: chắc chắn chậm hơn ốc sên. Nhưng chậm hơn bao nhiêu?

Phép tính: $v = 1{,}0\times10^{-4} \times 0{,}005 / 0{,}30 = 1{,}67\times10^{-6}$ m/s. Một ngày có 86 400 s, nên mỗi ngày là 0,144 m. Trong 365 ngày là 53 m.

*Điều này có nghĩa là:* 6 mm trong một giờ. Đầu kim giờ của chiếc đồng hồ đeo tay cũng đi nhanh cỡ ấy. Bạn có thể ngồi bên cạnh cả buổi chiều mà không thấy gì. Nhưng nó đi suốt ngày đêm, và trong năm mươi năm nó đi 2,6 km. Từ khoảng sân của chúng ta đến giếng của ngôi làng bên có khi còn gần hơn thế.
:::

::: figure fig:wst-plume-years {fig=e2-12-plume-in-years width=1 interactive=walk-the-plume}
Khoảng sân nhìn từ trên xuống, sau 1, 10 và 50 năm. Màu xanh là quãng nước đã đi từ ngày rò. Màu đỏ là chỗ của dung môi, và đó là câu chuyện của @sec:wst-slower. Trong hình động, bạn đặt độ dốc, loại đất và số năm. Tính cho khoảng sân tự nghĩ ra bằng @eq:wst-water-speed.
:::

## Một đám mây có nguồn {#sec:wst-plume}

Nước đi ngang chỗ rò mang theo một ít dung môi, hôm nay, ngày mai và ngày kia cũng vậy. Thế nên cái hình thành không phải là một giọt lẻ loi bơi đi. Nó là một cái lưỡi dài, và một đầu của nó nằm ở nguồn.

::: definition def:wst-plume (Vệt ô nhiễm) {lean="none: một định nghĩa"}
**Vệt ô nhiễm** là phần nước ngầm, hoặc phần không khí, mang một chất đi khỏi nguồn của nó.
:::

Có một vệt mà mắt bạn quen nhìn: khói sau một ống khói. Khói trong gió toả rộng rất nhanh. Còn vệt trong lòng đất thì vẫn hẹp, vì nước không cuộn xoáy. Nó đi vòng qua từng hạt, một chút sang trái, một chút sang phải. Vậy là dọc đường vệt rộng thêm một chút và loãng đi một chút, chỉ thế thôi.

*Đây có phải chỉ là một câu chuyện?*

::: experiment xp:wst-borden (Một đám mây dưới cánh đồng)
Năm 1982, một nhóm nghiên cứu cho 12 m³ nước có vài chất đã biết vào lớp cát dưới một cánh đồng ở Borden, Canada. Rồi họ đi theo nó. Họ có hơn 5000 điểm lấy mẫu trong đất, và trong ba năm họ lấy hơn 19 900 mẫu [@mackay1986]. Đám mây đi với tốc độ đều, đúng như định luật nói. Và nó còn làm một điều khác. Các chất không đi cùng nhau. Muối đi trước, còn các dung môi ở lại phía sau.
:::

Hãy giữ điều này cho mục sau.

*Cái khó nằm ở nguồn.* Tetrachloroethene nặng hơn nước, 1,63 kg một lít, và một lít nước chỉ hoà tan được 150 mg [@gavaskar2000]. Vậy một chỗ rò lớn không nổi trên nước ngầm như xăng. Nó chìm vào nước, từng giọt một, cho đến khi gặp một lớp quá khít, ví dụ đất sét. Nó nằm đó và tan ra từ từ. 150 mg/L nghe thì ít. Nhưng giới hạn cho nước uống ở Hoa Kỳ là 0,005 mg/L [@epadrinking2026], tức là ít hơn 30 000 lần.

::: check chk:wst-wells
@fig:wst-check-plume cho thấy một nguồn, những đường nối các chỗ mặt nước ngầm cao bằng nhau, và ba cái giếng.

1. Nước đi theo hướng nào: dọc theo các đường ấy, hay cắt ngang chúng?
2. Giếng nào gặp dung môi trước tiên, và giếng nào không bao giờ gặp, nếu không có gì thay đổi?
3. Bây giờ ngôi làng ở C bơm nhiều nước gấp đôi trước đây. Câu trả lời của bạn cho câu 2 có thể khác đi không? Vì sao?
:::

::: figure fig:wst-check-plume {fig=e2-12-check-plume width=1}
Một tấm bản đồ. Các đường mảnh nối những chỗ mặt nước ngầm cao bằng nhau, tính bằng mét. Dấu chấm là nguồn. A, B và C là các giếng. Tự nghĩ ra, cho @chk:wst-wells.
:::
