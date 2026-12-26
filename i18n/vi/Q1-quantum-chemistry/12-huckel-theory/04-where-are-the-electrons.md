---
title: Các electron ở đâu?
source: content/Q1-quantum-chemistry/12-huckel-theory/04-where-are-the-electrons.md
source_hash: 730b4120
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ bạn mới dùng các mức. Mỗi mức còn có hàm của nó, một danh sách với một con số cho mỗi nguyên tử. Trong các danh sách này có đáp án cho hai câu hỏi mà nhà hoá học nào cũng đặt ra. Điện tích ở đâu? Và những liên kết nào ngắn?

## Điện tích ở một nguyên tử {#sec:huc-charge}

Một electron trong hàm $\psi_j$ ở nguyên tử $r$ với xác suất $c_{jr}^2$. Bạn biết điều này từ Chương 7: các bình phương cộng lại bằng một, vì ở đây các độ xen phủ bằng không. Hãy cộng trên mọi electron, và bạn có số electron ở nguyên tử ấy:
$$ q_r = \sum_j n_j c_{jr}^2, $$ {#eq:huc-charge}
trong đó $n_j$ là 0, 1 hoặc 2, tức số electron trong mức $j$. Mỗi nguyên tử carbon góp một electron. Vậy điện tích của nó là $1 - q_r$, tính theo đơn vị điện tích nguyên tố.

Hãy làm điều đó cho cation allyl. Hàm thấp nhất có các hệ số ½, $1/\sqrt 2$ và ½. Trong đó có hai electron, nên ba nguyên tử có 0,5; 1 và 0,5 electron. Điện tích dương nằm ở hai *đầu*, mỗi đầu một nửa, còn nguyên tử ở giữa không có gì. Hai cách vẽ trong P1, với dấu cộng ở bên trái hoặc ở bên phải, cũng nói như thế, nhưng bạn cần cả hai mới thấy được (@sec:lew-two-drawings).

## Bậc của một liên kết {#sec:huc-bond-order}

Với liên kết thì bạn không bình phương một con số, mà nhân các con số của hai nguyên tử kề nhau.

::: definition def:huc-bond-order (Bậc liên kết trong đám mây) {lean="none: một tổng của các tích hệ số"}
Với hai nguyên tử kề nhau $r$ và $s$, *bậc liên kết* của đám mây là
$$ p_{rs} = \sum_j n_j c_{jr} c_{js}. $$ {#eq:huc-bond-order}
Nó bằng 1 với liên kết thứ hai của ethene. Cái khung góp thêm một liên kết nữa, không được tính ở đây.
:::

Một tích là dương nếu hai nguyên tử có cùng dấu trong $\psi_j$. Khi ấy electron giữ chúng lại với nhau. Nếu hai dấu ngược nhau, electron đẩy chúng ra xa nhau, và tích là âm (@fig:huc-squares-of-numbers).

::: figure fig:huc-squares-of-numbers {fig=q1-12-squares-of-numbers width=1}
Butadiene với hai hàm đầy của nó. Bình phương cho số electron ở một nguyên tử, tích cho liên kết. Hàm thứ hai đổi dấu ở giữa, và ở đó nó lấy đi một phần điều mà hàm thứ nhất đã dựng nên.
:::

Với butadiene, các hàm đầy có hệ số (0,372; 0,602; 0,602; 0,372) và (0,602; 0,372; −0,372; −0,602). Liên kết ngoài được $2(0{,}372 \cdot 0{,}602 + 0{,}602 \cdot 0{,}372) = 0{,}894$. Liên kết giữa được $2(0{,}602^2 - 0{,}372^2) = 0{,}447$. Vậy hai liên kết gần như là liên kết đôi, và liên kết giữa gần bằng nửa một liên kết đôi. Không ai nói cho cái bảng biết các liên kết đôi ở đâu. Nó tự tìm ra.

Có một phép thử chỉ tốn một dòng. Đám mây có năng lượng $\sum_r q_r\,\alpha + 2\sum p_{rs}\,\beta$, trong đó tổng thứ hai lấy trên các liên kết. Với butadiene, $2(0{,}894 + 0{,}447 + 0{,}894) = 4{,}47$, đúng như phải thế. Với benzene, cả sáu liên kết bằng nhau, và $2 \cdot 6 \cdot p = 8$ cho $p = 0{,}667$ mà không cần đến hệ số nào.

@fig:huc-bonds-of-naphthalene có một phân tử với bốn loại liên kết khác nhau. Trong P1 bạn sẽ vẽ ba hình cho nó, và hai trong ba hình có liên kết đôi giữa C1 và C2. Mô hình cho liên kết này bậc cao nhất. Các độ dài đo được cũng theo như vậy: 137,0 pm cho liên kết này và 141 hoặc 142 pm cho các liên kết khác [@nistgeometry2022].

::: figure fig:huc-bonds-of-naphthalene {fig=q1-12-bonds-of-naphthalene width=1}
Naphthalene. Độ đậm của mỗi nét tăng theo bậc liên kết trong mô hình, và con số bên cạnh là bậc ấy. Bên phải là các độ dài đo được, tính bằng picômét.
:::

## Azulene màu xanh {#sec:huc-azulene}

Naphthalene màu trắng và có mùi của những viên băng phiến ngày xưa. Azulene có cùng công thức, $\ce{C10H8}$. Nó cũng phẳng, cũng có hai vòng và năm liên kết đôi. Thế mà nó có màu xanh lam đậm. Chỗ khác nhau duy nhất là vị trí của liên kết ở giữa: nó chia vòng mười nguyên tử thành sáu và sáu, hoặc thành năm và bảy.

::: example ex:huc-azulene (Các điện tích trong azulene)
*Mỗi nguyên tử của azulene có bao nhiêu electron của đám mây?*

*Ma trận.* Mười nguyên tử và mười một liên kết. Máy tính tìm ra mười mức. Năm mức đầy: 2,310; 1,652; 1,356; 0,887 và 0,477. Tổng là $10\alpha + 13{,}364\beta$. Naphthalene có 13,683.

*Các điện tích.* @eq:huc-charge cho 1,173 electron ở C1 và C3; 1,047 ở C2 và 1,027 ở hai nguyên tử nằm giữa. Trong vòng bảy thì là 0,855 ở C4 và C8; 0,986 ở C5 và C7 và 0,870 ở C6.

*Đọc kết quả.* Năm nguyên tử của vòng nhỏ có tất cả thừa 0,45 electron, và số ấy bị thiếu ở vòng lớn. Cả hai vòng đều đi được một phần đường đến số sáu.
:::

Với naphthalene, cũng tổng ấy cho đúng 1 ở mọi nguyên tử (@fig:huc-charge-map-of-azulene). Trong mục cuối bạn sẽ biết vì sao, và bạn sẽ thấy điều đó mà không cần máy tính.

::: figure fig:huc-charge-map-of-azulene {fig=q1-12-charge-map-of-azulene width=1}
Số electron của đám mây ở mỗi nguyên tử. Trong naphthalene, nguyên tử nào cũng có một. Trong azulene, vòng năm có nhiều hơn và vòng bảy có ít hơn. Đĩa màu tím nghĩa là nhiều hơn một electron và đĩa màu đỏ là ít hơn, đĩa càng to thì chênh lệch càng lớn.
:::

Vậy azulene hẳn phải có một đầu dương và một đầu âm, và đúng như thế. Một phân tử chỉ gồm carbon và hydrogen mà có moment lưỡng cực 1,08 debye, hơn một nửa của nước. Naphthalene có số không [@wikipediaazulene2026]. Nhưng đừng vội mừng. Với các điện tích ở trên và các vòng phẳng đều đặn, bạn tính ra 6,5 debye. Chiều thì đúng, còn độ lớn thì sai sáu lần. Mô hình để cho điện tích dồn lại mà không phải trả giá gì, vì các electron của nó không đẩy nhau.

Còn màu xanh lam? Ánh sáng nâng một electron từ mức đầy cao nhất lên mức trống thấp nhất. Khoảng chênh trong mô hình là $1{,}236\beta$ với naphthalene và $0{,}878\beta$ với azulene. Điều đó có giúp, nhưng chưa đủ để đi từ vùng tử ngoại đến đầu đỏ của ánh sáng. Phần lớn hơn nằm trong các *hàm* (@fig:huc-why-azulene-is-blue).

::: figure fig:huc-why-azulene-is-blue {fig=q1-12-why-azulene-is-blue width=1}
Hai hàm ở đường biên của naphthalene và của azulene, vẽ theo bình phương: bao nhiêu phần của electron ở mỗi nguyên tử. Với naphthalene, hai bản đồ giống nhau. Với azulene, hàm trống nằm chủ yếu ở những chỗ mà hàm đầy gần bằng không.
:::

Sau khi có ánh sáng, một electron ở trong hàm dưới $h$ và một electron ở trong hàm trên $l$. Hai electron này có mặt ở *cùng* một nguyên tử thường xuyên đến mức nào, nếu spin của chúng vẫn tạo thành một cặp? Mô hình có một đáp án chính xác: với xác suất $2\sum_r h_r^2 l_r^2$. Với naphthalene, con số này là 0,30, và với azulene là 0,05. Hai electron ở cùng một nguyên tử đẩy nhau rất mạnh. Trong azulene, chúng có cách tránh xa nhau, nên trạng thái này rẻ. Một trạng thái rẻ thì nhận ánh sáng có bước sóng dài. Azulene lấy phần đỏ ra khỏi ánh sáng trắng, và phần xanh lam quay trở lại mắt bạn [@michl1976; @dunlop2023].

Hãy để ý xem mô hình đã làm gì ở đây. Nó không nói gì về lực đẩy, vì nó không biết đến lực đẩy. Nhưng nó cho ra hai hàm, và nhờ chúng mà *bạn* nói được lực đẩy nhỏ ở đâu. Các con số của Hückel thì thô. Các bản đồ của ông tốt hơn nhiều.

::: check chk:huc-bond-order
1. @fig:huc-check-bond-order có một phân tử với các bậc liên kết của nó. Liên kết nào ngắn nhất, và liên kết nào dài nhất?
2. Một phân tử phẳng có sáu nguyên tử carbon có tổng $6\alpha + 7{,}2\beta$ trong đám mây. Bạn được bao nhiêu nếu cộng bậc của mọi liên kết trong nó?
3. Hãy lấy một electron ra khỏi benzene. Bậc liên kết trung bình thay đổi thế nào?
4. Vòng năm có sáu electron. Điện tích ở mỗi nguyên tử là bao nhiêu?
:::

::: figure fig:huc-check-bond-order {fig=q1-12-check-bond-order width=0.9}
Cho @chk:huc-bond-order. Một mạch sáu nguyên tử carbon với các bậc liên kết của đám mây.
:::
