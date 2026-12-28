---
title: Một tấm bản đồ và một viên bi
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/01-a-map-and-a-ball.md
source_hash: 48f10817
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã vẽ nhiều giản đồ: một thung lũng, một ngọn đồi, một thung lũng. Đó là một hình vẽ tốt, và cũng vì nó mà rất nhiều người nghĩ rằng phân tử đi bộ dọc theo đường ấy. Không phải thế. Mục này trả lại cho đường ấy vùng đất của nó.

## Vùng đất dưới đường vẽ {#sec:dyn-land}

Lấy ba nguyên tử A, B và C xếp thành một hàng. B và C liên kết với nhau, còn A đến từ bên trái. Cuối cùng A và B liên kết với nhau, còn C đã đi. Hai khoảng cách nói lên tất cả về hàng này: khoảng cách từ A đến B, và khoảng cách từ B đến C. Hãy viết năng lượng ở mỗi cặp khoảng cách, và bạn có một tấm bản đồ.

::: figure fig:dyn-surface-with-contours {fig=o3-13-surface-with-contours width=1}
Một mô hình với các con số bịa ra: ba nguyên tử xếp thành hàng, mỗi nguyên tử 12 g/mol. Mỗi đường nối các chỗ có năng lượng bằng nhau, từ đường này sang đường kia là 10 kJ/mol. Thung lũng phía dưới bên phải là A cùng phân tử BC, và thung lũng phía trên bên trái là phân tử AB cùng C. Dấu chữ thập là đèo, cao 33 kJ/mol.
:::

::: definition def:dyn-surface (Bề mặt của một phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bề mặt thế năng** cho biết năng lượng ứng với mỗi cách sắp xếp các nguyên tử, khi các nguyên tử đứng yên. Các thung lũng là các chất. Đèo giữa hai thung lũng là một trạng thái chuyển tiếp.
:::

Có thể bạn đã biết điều này từ Tập P4 (@def:pas-surface). Ở đó tấm bản đồ chỉ có một công dụng. Ta tìm con đường thấp nhất qua nó, đưa độ cao của đèo vào một công thức và thu được một tốc độ. Trong chương này ta ở lại trên bản đồ.

Ba nguyên tử thành hàng cần hai khoảng cách. Chloride với iodomethane có sáu nguyên tử, và bản đồ của chúng có mười hai hướng. Không ai vẽ nổi. Nhưng một máy tính có thể đứng ở bất cứ điểm nào và hỏi: ở đây cao bao nhiêu, và đất dốc xuống phía nào?

## Giản đồ là một nhát cắt {#sec:dyn-cut}

Hãy đi từ thung lũng này sang thung lũng kia theo con đường thấp nhất. Ghi lại bạn đã đi bao xa và đang ở cao bao nhiêu. Rồi kéo thẳng con đường cong ấy ra. Đó chính là giản đồ trong sách của bạn.

::: figure fig:dyn-profile-is-a-cut {fig=o3-13-profile-is-a-cut width=1}
Mô hình của @fig:dyn-surface-with-contours. Bên trái: con đường thấp nhất qua đèo, vẽ vào bản đồ. Bên phải: độ cao dọc con đường ấy, sau khi kéo thẳng. Những gì nằm bên cạnh con đường thì không có mặt ở hình bên phải.
:::

Vậy một giản đồ *không* nói những gì?

- Trục của nó không có *thời gian*. Một viên bi có thể qua nửa đầu trong nháy mắt rồi ở lại nửa sau rất lâu.
- Nó không có *vận tốc*. Ngọn đồi không biết viên bi đã đến nhanh ra sao.
- Nó không có *hai bên*. Bạn không thấy được thung lũng hẹp hay rộng, con đường có uốn cong không, hay có một thung lũng thứ hai nấp sau khúc quanh không.

Trong con đường thấp nhất còn có một mẹo nữa. Đó là con đường của một người đi bộ cứ mỗi bước lại dừng, tìm chỗ đất thấp nhất và không hề có vận tốc. Phân tử thì có vận tốc.

## Cho một viên bi lăn {#sec:dyn-roll}

Bây giờ hãy đặt một viên bi lên bản đồ. Nó thay cho cả ba nguyên tử cùng lúc: chỗ của nó là hai khoảng cách, còn vận tốc của nó nói hai khoảng cách ấy đang thay đổi ra sao. Sườn dốc đẩy nó, và vận tốc sẵn có thì nó giữ. Phần còn lại là Newton.

::: definition def:dyn-trajectory (Quỹ đạo) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Quỹ đạo của phản ứng** là con đường mà một nhóm nguyên tử đi trên bề mặt của nó theo thời gian, với một lần khởi đầu: từng lúc một, các nguyên tử ở đâu và chuyển động nhanh ra sao.
:::

Giản đồ thuộc về một phản ứng. Quỹ đạo thuộc về đúng một lần gặp, và mỗi lần gặp có quỹ đạo riêng.

::: figure fig:dyn-ball-on-the-map {fig=o3-13-ball-on-the-map width=1 interactive=roll-the-ball}
Ba viên bi trên bản đồ mô hình. Viên bi 1 đến với 36 kJ/mol, đi thẳng dọc thung lũng, và nó qua được. Viên bi 2 có vẫn năng lượng ấy, nhưng một phần ba nằm trong dao động ngang thung lũng, và nó quay lại. Viên bi 3 có 80 kJ/mol, một phần tám nằm trong dao động. Nó chạy lên bức vách ở khúc quanh, và nó cũng quay lại.
:::

Hãy nhìn viên bi 1 và viên bi 2 trong @fig:dyn-ball-on-the-map. Đèo cao 33 kJ/mol, và cả hai viên bi đều có 36. Đối với giản đồ thì hai viên bi như nhau. Nhưng viên bi 2 có một phần năng lượng nằm trong chuyển động sai hướng. Khi nó đứng trước đèo, phần còn lại theo hướng có tác dụng thì quá ít.

Viên bi 3 là một bất ngờ. Nó có hơn hai lần năng lượng cần thiết, thế mà nó thất bại. Với vẫn dao động nhỏ ấy, một viên bi 36 kJ/mol qua được. Thung lũng có một khúc quanh, viên bi chạy nhanh, và đúng lúc tới khúc quanh thì dao động đưa nó về phía sai. Thế là nó chạy lên vách, như một chiếc xe trượt băng lỡ khúc cua. Nếu không có dao động, hoặc có vẫn dao động ấy nhưng về phía kia, thì nó qua được. Thêm năng lượng không phải lúc nào cũng giúp.

Hãy so sánh đường của viên bi 1 trước đèo và sau đèo. Nó đi vào dọc giữa thung lũng, và nó đi ra theo hình sóng. Nói bằng ngôn ngữ của nguyên tử: liên kết vừa được tạo ra đang dao động. Một phần năng lượng đi vào đó, và một cái máy có thể thấy điều này.

## Bản đồ của nhà hoá học thật {#sec:dyn-skewed}

Viên bi trên bản đồ của chúng ta có một bí mật nhỏ. Nếu bạn cho một viên bi thép lăn trên một bản đồ có hai khoảng cách vuông góc với nhau, nó không chuyển động như các nguyên tử. Nguyên tử B có mặt trong cả hai khoảng cách, nên khi khoảng cách này thay đổi thì khoảng cách kia cũng bị ảnh hưởng. Cách gỡ là vẽ bản đồ với hai trục tạo một góc nhỏ hơn, và góc ấy do các khối lượng quyết định.

::: figure fig:dyn-heavy-and-light-road {fig=o3-13-heavy-and-light-road width=1}
Vẫn bản đồ mô hình ấy, với các trục có tính đến khối lượng. Bên trái: ba khối lượng bằng nhau, 60 độ. Bên phải: khối lượng của Cl, $\ce{CH3}$ và I trên vẫn bề mặt mô hình ấy, 38 độ. Khi phần giữa nhẹ nằm giữa hai đầu nặng, con đường có một khúc quanh gắt.
:::

Với một hàng có các khối lượng $m_\mathrm{A}$, $m_\mathrm{B}$ và $m_\mathrm{C}$, góc ấy là
$$ \cos\beta = \sqrt{\frac{m_\mathrm{A}\,m_\mathrm{C}}{(m_\mathrm{A} + m_\mathrm{B})(m_\mathrm{B} + m_\mathrm{C})}} . $$ {#eq:dyn-skew}
Bạn không cần tự tìm ra công thức này, nhưng hãy xem nó nói gì. Ba khối lượng bằng nhau cho $\sqrt{1/4}$, tức là 60 độ. Khi một nguyên tử nhẹ nằm giữa hai nguyên tử nặng, căn ấy gần bằng một, và góc nhỏ. Hai thung lũng của bản đồ nằm gần như cạnh nhau, và một viên bi đi vào dọc thung lũng này không thể theo kịp khúc quanh như thế. Nó chạy quá đầu đường, nảy lên rồi quay lại, và thỉnh thoảng nó làm vậy hơn một lần. Trong mọi hình của chúng tôi, các viên bi đều lăn với khối lượng đúng, kể cả ở chỗ hai trục được vẽ vuông góc.

::: figure fig:dyn-check-what-the-road-shows {fig=o3-13-check-what-the-road-shows width=1}
Dành cho các câu hỏi. Một bản đồ mô hình và đường đi của hai viên bi, P và Q. Cả hai xuất phát trong thung lũng phía dưới bên phải.
:::

::: check chk:dyn-road
1. Viên bi nào trong hai viên bi ở @fig:dyn-check-what-the-road-shows đã tạo ra một phân tử mới?
2. Viên bi nào dao động nhiều hơn sau khúc quanh của nó? Với các nguyên tử thì điều này có nghĩa là gì?
3. Nhìn hình, bạn có thấy được viên bi nào cần nhiều thời gian hơn không?
4. Có người nói: "Trong giản đồ, sản phẩm đứng bên phải ngọn đồi, vậy nó đến sau." Trục ấy có phải là đồng hồ không?
:::
