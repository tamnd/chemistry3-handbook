---
title: Nhóm nằm trong nhóm
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/04-groups-in-a-group.md
source_hash: e0fb368f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che hết bảng của ammonia, chỉ chừa khối ở góc trên bên trái, khối có $E$, $C_3$ và $C_3^2$. Cái bạn thấy lại là bảng đầy đủ của một nhóm. Bạn không cần gì ở bên ngoài nó. Một người chỉ biết quay, chưa bao giờ nghe nói đến gương, sống trong chín ô này mà chẳng thấy thiếu gì.

## Những nhóm nhỏ {#sec:mtb-subgroups}

::: definition def:mtb-subgroup (Nhóm con) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nhóm con** là một phần của một nhóm mà tự nó cũng là một nhóm: có hai phép thì có cả tích của chúng, có $E$, và có một phép thì có cả đường về của phép ấy.
:::

Bạn không cần thử lại các dấu ngoặc. Chúng không quan trọng trong nhóm lớn, nên cũng không quan trọng trong một phần của nó. Trong một nhóm có số phép hữu hạn, bạn còn không cần thử cả đường về. Hãy lặp lại một phép, và trước khi $E$ hiện ra, bạn đi qua đường về của phép ấy. Vậy việc duy nhất phải làm là xem phần ấy có khép kín không.

Muốn tìm mọi nhóm con của một nhóm nhỏ, hãy bắt đầu với một phép và lặp lại nó. Lần nào cũng được một nhóm con. Rồi lấy hai phép cùng nhau, và xem chúng làm ra những gì. Tiếp tục với ba phép, cho đến khi không còn gì mới.

::: example ex:mtb-count-of-subgroups (Sáu nhóm con của ammonia)
*Từ tay không:* chỉ có $E$. Đó là nhóm nhỏ nhất, và nhóm nào cũng có nó.

*Từ một phép:* $\sigma_1$ cho $E$, $\sigma_1$. Với $\sigma_2$ và $\sigma_3$ cũng thế. Phép quay $C_3$ cho $E$, $C_3$, $C_3^2$, và $C_3^2$ cho đúng ba phép ấy.

*Từ hai phép:* lấy $\sigma_1$ và $\sigma_2$. Cùng nhau, chúng làm ra $C_3$, rồi $C_3^2$, rồi $\sigma_3$. Bạn đã có đủ sáu phép. Một phép gương và một phép quay cũng làm ra đủ sáu phép.

Vậy có $1 + 3 + 1 + 1 = 6$ nhóm con, có một, hai, ba và sáu phép. Cả nhóm cũng được tính.

Một chương trình của chúng tôi đã làm như vậy với những nhóm lớn hơn. Các phép của nước có 5 nhóm con, của allene có 10, của boron trifluoride có 16 và của methane có 30, với những cái tên ở Chương 2.
:::

::: figure fig:mtb-subgroups {fig=f7-04-subgroups-of-ammonia width=0.85}
Sáu nhóm con trong các phép của ammonia. Mỗi đường nối đi từ một nhóm nhỏ lên một nhóm lớn hơn chứa nó.
:::

Những nhóm nhỏ này không phải là trò chơi với danh sách. Hãy thay một nguyên tử hydrogen của ammonia bằng một nguyên tử chlorine. Khi đó chỉ còn lại những phép giữ nguyên chỗ của nguyên tử này: $E$ và phép gương đi qua nó. Thay đổi nào của một phân tử mà để lại một số phép của nó thì để lại một nhóm con. Khi một phân tử bị uốn cong, khi một phân tử khác đến gần từ một phía, khi bạn bật một trường lên, bạn đi xuống theo một cái cây như ở @fig:mtb-subgroups. Chương 7 đi con đường ấy.

## Vì sao không có nhóm con bốn phép {#sec:mtb-lagrange}

Ta đã gặp các bậc 1, 2, 3 và 6. Có nhóm con nào bốn phép hay năm phép không? Bạn có thể thử mọi cách chọn bốn phép, và nếu trong đó phải có $E$ thì chỉ có mười cách. Nhưng hãy nhìn lại các số: 1, 2, 3 và 6 chính là các ước của 6. Dưới đây là lí do vì sao phải như thế, với mọi nhóm.

::: figure fig:mtb-rows {fig=f7-04-rows-of-equal-length width=1}
Cả sáu phép của ammonia, bày thành hàng. Hàng đầu là nhóm nhỏ. Mỗi hàng mới bắt đầu bằng một phép chưa có ở đó.
:::

::: derivation der:mtb-lagrange (Bậc của nhóm con là ước của bậc của nhóm)
Cho nhóm có $h$ phép và nhóm con có $g$ phép.

*Bày hàng đầu.* Hàng này chứa $g$ phép của nhóm con, $E$ đứng đầu.

*Bắt đầu một hàng mới.* Nếu một phép $Q$ của nhóm chưa có trên bàn, hãy làm nó sau mỗi phép của hàng đầu. Bạn được $Q$, rồi $Q$ sau phép thứ hai, cứ thế tiếp tục: lại là $g$ phép.

*Không phép nào đứng hai lần trong hàng mới.* Nếu $QR = QS$, thì đường về của $Q$ cho $R = S$. Đó là lập luận của @prop:mtb-each-once.

*Không phép nào của hàng mới có trong một hàng cũ.* Giả sử $QR$ bằng $PS$, trong đó $R$ và $S$ thuộc nhóm con và $P$ mở đầu hàng cũ hơn. Ở cả hai vế, hãy làm đường về của $R$ trước tiên: $Q = PSR^{-1}$. Phép $SR^{-1}$ thuộc nhóm con. Vậy $Q$ đã phải đứng trong hàng của $P$. Nhưng ta chọn $Q$ vì nó chưa có ở đó.

*Tiếp tục cho đến khi không còn gì.* Cuối cùng cả $h$ phép nằm trong những hàng đầy, dài $g$, và không phép nào có hai lần. Nếu có $m$ hàng thì
$$ h = m\,g . $$
:::

::: lean der:mtb-lagrange
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho mọi nhóm hữu hạn, không chỉ cho các phép của một phân tử. Mỗi hàng có số phép bằng số phép của nhóm con. Hai hàng có chung một phép thì là cùng một hàng. Bậc của nhóm bằng một số nguyên nhân với bậc của nhóm con. Việc các phép của phân tử của bạn làm thành một nhóm thì đưa vào làm giả thiết.
:::

Bước gánh sức nặng nằm ở chữ *đầy*. Không có định luật tự nhiên nào cấm bốn thứ nằm trong sáu thứ. Nhưng hễ bốn thứ ấy khép kín thì chúng kéo theo một hàng bốn thứ nữa, và không còn chỗ cho hàng ấy.

Bạn được thêm một món quà. Các lần lặp lại của một phép làm thành một nhóm con, và số phép trong đó là bậc của phép ấy. *Vậy bậc của mỗi phép là ước của bậc của nhóm.* Một phân tử có 24 phép có thể có phép quay bậc 3, 4 hoặc 6. Nó không thể có phép nào bậc 5. Và nếu có người nói rằng một phân tử có đúng năm phép, thì nó có một phép bậc 5, vì ngoài 1 ra không có số nào khác là ước của 5.

## Cái cây của methane {#sec:mtb-tree-methane}

::: figure fig:mtb-tree-methane {fig=f7-04-tree-of-methane width=1}
30 nhóm con trong 24 phép của methane thuộc mười một loại. Kí hiệu lớn là cái tên ở Chương 2. Con số nhỏ cho biết có bao nhiêu nhóm con thuộc loại này.
:::

Mỗi số phép ở @fig:mtb-tree-methane đều là ước của 24. Hãy đi lên theo một lối: từ một phép đến 2, đến 4, đến 8 rồi đến 24. Hoặc: 1, 3, 12, 24.

Bây giờ hãy đọc câu ấy theo chiều ngược lại. Số 12 là ước của 24, và có một nhóm con 12 phép: các phép quay của methane, không có các phép gương. Người ta dễ nghĩ rằng ước số nào cũng có nhóm con của nó. Không đúng. Hãy xem mười hai phép quay này như một nhóm riêng. Số 6 là ước của 12. Nhưng không có sáu phép nào trong số chúng khép kín: chương trình của chúng tôi đã tìm mọi nhóm con của mười hai phép ấy, và chúng có 1, 2, 3, 4 và 12 phép. Vậy quy tắc này nói "không" một cách chắc chắn, còn "có" thì nó không bao giờ nói.

::: figure fig:mtb-five-check {fig=f7-04-check-can-it-have-five width=0.85}
Cho phần tự kiểm tra: mười hai phép, và một lần thử bày chúng thành hàng năm.
:::

::: check chk:mtb-subgroup
1. Một nhóm có 12 phép. Có thể có nhóm con năm phép không? Chuyện gì xảy ra ở @fig:mtb-five-check?
2. Hãy tìm năm nhóm con trong bốn phép của nước: $E$, $C_2$ và hai phép gương ở 90°.
3. Một nhóm có bảy phép. Các phép của nó có thể có những bậc nào? Nó có thể có phép gương không?
4. Một phân tử có một phép $C_5$ và một phép gương. Nó có ít nhất bao nhiêu phép?
:::
