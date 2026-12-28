---
title: Hãy cân nó
source: content/B1-biochemistry/13-finding-and-weighing-biomolecules/04-weigh-it.md
source_hash: 19317b32
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao cân một thứ mà không cái cân nào trên đời cảm thấy được? Bạn cho nó chạy đua. Đẩy hai người chạy như nhau, và người nhẹ đến trước. Dụng cụ là máy đo phổ khối lượng, và Tập A2 đã dựng nó lên (@sec:weigh-by-racing). Chỉ có một điều kiện. Người chạy phải bay qua chỗ chân không, và phải mang một điện tích.

## Một chuỗi biết bay {#sec:wgh-make-it-fly}

Protein không làm được điều nào trong hai điều ấy. Nó không thành khí khi bạn làm nóng nó; nó cháy nâu đi, như một quả trứng. Và cách thường dùng để tạo điện tích, tức là cho một electron nhanh đập vào, sẽ làm một phân tử lớn như thế vỡ thành mảnh.

Lối ra là một tia phun (@fig:wgh-spray). Protein được hoà tan trong nước có một ít acid, và chất lỏng ra khỏi một cái kim nhỏ có điện áp cao. Những giọt mang điện dương bay ra. Nước rời các giọt dưới dạng hơi còn điện tích ở lại, nên các giọt nhỏ dần và điện tích trong đó càng lúc càng chen chúc, và cuối cùng chúng vỡ thành những giọt nhỏ hơn. Sau nhiều vòng như thế, chút nước cuối cùng cũng đi mất. Thứ còn lại lơ lửng trong chân không là một chuỗi protein, với một số proton vẫn còn trên nó. Không có gì đập vào nó, và trong nó không có gì bị vỡ.

::: figure fig:wgh-spray {fig=b1-13-spray-of-drops width=1}
Từ trái sang phải: cái kim, một giọt nhỏ dần và chật dần, những giọt nhỏ hơn, và một protein với các proton của nó. Hình vẽ, không đúng tỉ lệ.
:::

John Fenn và nhóm của ông cho thấy vào năm 1988 rằng cách này dùng được cho protein, và nhờ đó ông được một phần giải Nobel năm 2002 [@nobelchemistry2002]. Một năm sau, họ đã cân được bằng cách này những protein lên đến 130 000 g/mol, và vẫn chưa thấy giới hạn nào [@fenn1989].

## Một họ pic {#sec:wgh-family}

Cho lysozyme đi qua tia phun. Bạn nghĩ sẽ có một pic, vì đó là một protein. Bạn nhận được cả một hàng (@fig:wgh-family).

::: figure fig:wgh-family {fig=b1-13-family-of-peaks width=1 interactive=protein-charge-finder}
Lysozyme sau tia phun, tính ra. Tất cả các pic này thuộc về một protein. Trên mỗi pic là số proton của nó. Trong bản đọc trên máy, bạn thử các điện tích cho các pic và xem khi nào các khối lượng khớp nhau.
:::

Hàng pic ấy từ đâu ra? Máy đo phổ khối lượng không thấy khối lượng $M$. Nó thấy khối lượng chia cho số điện tích, $m/z$. Lysozyme có 6 lysine, 11 arginine, một histidine và một đầu amino, và trên mỗi chỗ ấy có thể có một proton. Phân tử này ra khỏi tia phun với 9 proton, phân tử sau với 11. Mỗi proton đem đến một điện tích dương và cả khối lượng của chính nó, 1,0073 g/mol. Vậy một phân tử có $z$ proton đứng ở

$$ m = \frac{M + \qty{1.0073}{}\,z}{z}. $$ {#eq:wgh-mz}

Đó là câu trả lời cho câu hỏi thứ nhất của phần *Dự đoán*. Với mười proton, lysozyme đứng ở $14\,315{,}2/10 = 1431{,}5$. Một protein nặng xuống đến một chỗ mà ngay cả một máy nhỏ cũng thấy được.

Nhưng không pic nào có con số ghi trên mình. Làm sao bạn biết là mười? Một pic đơn độc sẽ không nói cho bạn biết. Thứ gì đó ở 1431,52 có thể là một phân tử 1430,5 với một proton, hoặc một phân tử 2861 với hai proton. *Hai* pic cạnh nhau thì nói được. Cả hai đến từ cùng một $M$, và pic bên trái có nhiều hơn đúng một proton. Thế là đủ:

$$ z = \frac{m_2 - \qty{1.0073}{}}{m_1 - m_2}, \qquad m_1 > m_2, $$ {#eq:wgh-charge}

và $z$ này thuộc về $m_1$, pic bên phải có $m/z$ lớn hơn. Bạn sẽ tự dẫn ra công thức ở @exr:wgh-derive-charge. Ý của nó gói trong một dòng: một phân tử càng có nhiều điện tích thì thêm một điện tích nữa càng ít làm nó dời đi, nên các pic bên trái đứng sát nhau hơn.

::: example ex:wgh-lysozyme-family (Điện tích nào, khối lượng nào?)
Hai pic cạnh nhau đứng ở 1590,46 và ở 1431,52. Điện tích của chúng là bao nhiêu, và protein nặng bao nhiêu?

*Lời giải.* Với $m_1 = 1590{,}46$ và $m_2 = 1431{,}52$

$$ z = \frac{\qty{1431.52}{} - \qty{1.0073}{}}{\qty{1590.46}{} - \qty{1431.52}{}} = \frac{\qty{1430.51}{}}{\qty{158.94}{}} = \qty{9.000}{}. $$

Pic ở 1590,46 có 9 proton, và pic cạnh nó có 10. Từ pic thứ nhất ta được khối lượng: $M = 9 \times (1590{,}46 - 1{,}0073) = 14\,305{,}1$ g/mol.

*Kiểm tra.* Pic thứ hai phải cho cùng một khối lượng. Đúng thế: $10 \times (1431{,}52 - 1{,}0073) = 14\,305{,}1$ g/mol. Và $z$ tự nó ra một số nguyên. Nếu không ra số nguyên thì hai pic không ở cạnh nhau, hoặc chúng không thuộc về cùng một protein.
:::

Nếu bạn đoán sai thì sao? Hãy lấy 8 cho pic thứ nhất và 9, 10, 11 cho các pic tiếp theo. Khi ấy bốn pic cho 12 716, rồi 12 875, 13 005 và 13 113 g/mol. Chúng không khớp với nhau. Với 9, cả bốn cho 14 305. Hình động cho bạn thử điều đó. *Một điện tích sai lộ ra ngay lập tức.*

## Một khối lượng trọn vẹn nói lên điều gì {#sec:wgh-whole-mass}

Hãy so với tổng của các phần. Nếu bạn cộng 129 gốc của lysozyme với một phân tử nước, bạn được 14 313,2 g/mol. Các pic đã cho 14 305,1. Thiếu mất tám. Đó không phải là sai số, vì máy tốt hơn thế nhiều. Lysozyme có tám cysteine, và mỗi liên kết disulfide lấy đi hai nguyên tử hydrogen, như Chương 3 đã cho thấy. Bốn liên kết, tám nguyên tử hydrogen: *cả bốn cầu nối đều đã đóng*. Một con số đã cho ta biết điều này, và không ai phải nhìn vào hình dạng.

Cũng bằng cách ấy, máy thấy bất cứ điều gì khác đã xảy ra với chuỗi. Thêm một nguyên tử oxygen thì hiện ra là thêm 16, thêm một nhóm phosphate là thêm 80, và thiếu một amino acid thì hiện ra là thiếu đúng khối lượng của nó. Và hai protein T và D của ta, vốn làm thành một vạch trong gel, bây giờ làm thành hai họ. Với 30 000 và 31 200 g/mol, chúng cách nhau rất xa.

Phương pháp này không làm được gì? Nó gặp khó khi phải đếm. Một pic cao gấp đôi không có nghĩa là có nhiều protein gấp đôi, vì protein này nhận proton dễ hơn protein kia. Và hai chuỗi có cùng những amino acid nhưng xếp theo thứ tự khác thì có cùng khối lượng. Muốn biết *thứ tự*, bạn cần bước tiếp theo.

## Cắt nó ra, và cân các mảnh {#sec:wgh-pieces}

Bạn tìm thấy một trang bị xé ra từ một cuốn sách. Cân nặng của nó không cho bạn biết đó là sách nào. Nhưng hãy cắt trang ấy sau mỗi dấu phẩy và cân các dải giấy, và bạn có một danh sách các con số mà không trang nào khác có.

Trypsin là một enzyme cắt một chuỗi theo cách ấy. Nó cắt ở phía acid của mỗi lysine và mỗi arginine, trừ khi gốc tiếp theo là proline [@wikipediatrypsin2026]. Ubiquitin có 76 gốc, và trypsin cắt nó thành 12 mảnh (@fig:wgh-cut). Khi biết một trình tự, bạn nói trước được những mảnh nào sẽ ra và mỗi mảnh nặng bao nhiêu.

::: figure fig:wgh-cut {fig=b1-13-cut-into-pieces width=1}
Chuỗi ubiquitin của người viết bằng chữ cái, với một vết cắt sau mỗi K và mỗi R. Bên dưới là mười hai mảnh và vị trí $m/z$ của mỗi mảnh khi có một proton. Tính ra từ trình tự.
:::

::: example ex:wgh-pieces (Cân nặng của một dải giấy)
Một mảnh của ubiquitin là LIFAGK. Nó đứng ở đâu khi có một proton?

*Lời giải.* Lấy khối lượng của các gốc, mỗi gốc với các đồng vị nhẹ nhất: L 113,0841; I 113,0841; F 147,0684; A 71,0371; G 57,0215; K 128,0950. Tổng là 629,3902. Một mảnh tự do có thêm một phân tử nước so với các gốc của nó, 18,0106, cho H ở một đầu và OH ở đầu kia. Và nó mang một proton, 1,0073. Tất cả là 648,4081.

*Kiểm tra.* Sáu gốc, mỗi gốc 110 g/mol, sẽ là 660, nên độ lớn là đúng. Ở đây ta dùng các đồng vị nhẹ nhất, vì một mảnh nhỏ cho thấy các đồng vị của nó thành những pic riêng, và pic đầu tiên là mảnh không có nguyên tử nặng nào. Với một protein nguyên vẹn, ta đã dùng các khối lượng trung bình.
:::

::: definition def:wgh-peptide-map (Bản đồ khối lượng peptide) {lean="none: một định nghĩa"}
Hãy cắt một protein bằng một enzyme cắt ở những chỗ đã biết, và đo khối lượng của các mảnh. Danh sách ấy là **bản đồ khối lượng peptide** của protein. Người ta so nó với những danh sách mà máy tính lập ra từ mọi trình tự đã biết, và protein nào có danh sách khớp nhất thì là ứng viên.
:::

::: figure fig:wgh-two-lists {fig=b1-13-list-against-list width=1}
Danh sách của ubiquitin, có thêm một độ tản mát nhỏ, đặt cạnh các danh sách tính ra của hai protein. Mỗi nét là một mảnh. Với ubiquitin, nét nào cũng tìm được bạn của mình. Với lysozyme thì không nét nào tìm được. Tính ra cho trang này.
:::

Một cái tên như thế chắc đến đâu? Một khối lượng là một nhân chứng yếu. Trong hàng nghìn protein, nhiều protein có một mảnh nào đó với khối lượng gần như thế. Giả sử một protein sai tình cờ khớp với một nét trong một trên năm mươi trường hợp. Khi ấy hai nét cùng tình cờ khớp trong một trên $50 \times 50 = 2500$ trường hợp, và năm nét trong khoảng một trên 300 triệu. Chính *số lượng* mảnh khớp nhau mới thuyết phục được. Vì vậy người ta cũng nói có bao nhiêu mảnh *không* khớp. Một protein có thể mang thêm một nhóm không có trong danh sách nào, và một mẫu có thể chứa hai protein.

Còn lại một câu hỏi cuối. Các chữ cái trong một mảnh đứng theo thứ tự nào? LIFAGK và IFLAGK nặng như nhau. Để biết, người ta cho các mảnh đang bay va chạm với một chất khí loãng. Chúng gãy phần lớn ở các liên kết peptide, và các bậc giữa những mẩu gãy đánh vần từng chữ cái một. Ngay cả khi ấy vẫn còn một cặp im lặng. L và I gồm cùng những nguyên tử, nên chúng có cùng khối lượng đến chữ số cuối cùng.

::: check chk:weigh-it
1. Một protein có 20 proton đứng ở 1501,0. Khối lượng của nó là bao nhiêu, tính đến hàng trăm gần nhất?
2. Trong một họ pic, các pic ở $m/z$ nhỏ đứng sát nhau hơn. Vì sao?
3. Một protein có sáu cysteine nhẹ hơn tổng các phần của nó 4 g/mol. Bạn nghĩ gì?
4. Hãy nhìn @fig:wgh-check-which. Trong ống có protein nào trong hai protein ấy?
:::

::: figure fig:wgh-check-which {fig=b1-13-check-which-protein width=0.95}
Cho câu hỏi kiểm tra 4. Năm mảnh có thêm một độ tản mát nhỏ, như một cái máy sẽ đo được (mô phỏng), và các mảnh tính ra của hai protein, P và Q. Tính ra cho trang này.
:::
