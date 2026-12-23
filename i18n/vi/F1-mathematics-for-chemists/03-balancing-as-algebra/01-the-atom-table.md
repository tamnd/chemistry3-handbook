---
title: Bảng nguyên tử
source: content/F1-mathematics-for-chemists/03-balancing-as-algebra/01-the-atom-table.md
source_hash: 8ea65c6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bếp dã ngoại đốt propane (propan), $\ce{C3H8}$, với oxygen của không khí. Nếu ngọn lửa đủ không khí thì có hai chất đi ra: carbon dioxide và nước. Một phân tử propane cần bao nhiêu phân tử oxygen?

Hãy thử theo cách bạn quen. Một propane có ba nguyên tử carbon, và mỗi $\ce{CO2}$ lấy một nguyên tử. Vậy có ba $\ce{CO2}$. Một propane có tám nguyên tử hydrogen, và mỗi phân tử nước lấy hai. Vậy có bốn $\ce{H2O}$. Còn oxygen thì sao? Có người nói bốn phân tử. Ta hãy đếm bằng @fig:bal-oxygen-excess.

::: figure fig:bal-oxygen-excess {fig=f1-03-oxygen-excess width=1}
Các nguyên tử oxygen có chấm trắng. Với bốn $\ce{O2}$ thì vào 8 mà ra 10. Với năm $\ce{O2}$ thì vào 10 và ra 10.
:::

Ba $\ce{CO2}$ có $3 \cdot 2 = 6$ nguyên tử oxygen, còn bốn $\ce{H2O}$ có $4 \cdot 1 = 4$. Đi ra là mười. Với bốn $\ce{O2}$, đi vào chỉ có tám. Hai nguyên tử sẽ phải từ hư không mà ra. Với năm $\ce{O2}$, đi vào là mười, và không còn thừa gì:

::: reaction rxn:bal-propane (Ngọn lửa propane)
$$
\ce{C3H8 + 5O2 -> 3CO2 + 4H2O}
$$
:::

@fig:bal-propane-three-views cho thấy phản ứng này theo ba cách nhìn của bộ sách. Bên phải các kí hiệu có một thứ mới: một cột bốn con số, hai số trong đó có dấu trừ.

::: figure fig:bal-propane-three-views {fig=f1-03-propane-three-views width=1}
Ngọn lửa propane theo ba cách nhìn. (a) Cái bếp. (b) Một propane và năm phân tử oxygen thành ba carbon dioxide và bốn nước. (c) Phương trình, rồi đến chính các số ấy kèm dấu.
:::

## Dấu trừ cho những gì đi vào {#sec:bal-signs}

Một phương trình có hai vế, và bạn phải đếm từng vế. Có một cách chỉ cần đếm một lần. Hãy cho mỗi chất một con số. Những gì đi vào thì đếm với dấu trừ, những gì đi ra thì đếm với dấu cộng. Với ngọn lửa:

| $\ce{C3H8}$ | $\ce{O2}$ | $\ce{CO2}$ | $\ce{H2O}$ |
| --- | --- | --- | --- |
| $-1$ | $-5$ | $+3$ | $+4$ |

Con số như thế là số tỉ lượng, kí hiệu $\nu$, chữ Hi Lạp nuy. Tập P2 cũng dùng các số này ở @sec:balancing-is-linear. Chúng có nghĩa gì? Chúng cho biết số phân tử mỗi loại thay đổi thế nào khi phản ứng xảy ra một lần. Bớt một propane, bớt năm oxygen, thêm ba carbon dioxide, thêm bốn nước (@fig:bal-one-change).

::: figure fig:bal-one-change {fig=f1-03-one-change width=0.85}
Một lần phản ứng làm số phân tử mỗi loại thay đổi thế nào. Đi xuống là mất đi, đi lên là tạo thành.
:::

Bây giờ câu "vào bao nhiêu nguyên tử oxygen thì ra bấy nhiêu" trở nên ngắn hơn. Mọi thay đổi cộng lại phải bằng không:

$$ 2 \cdot (-5) + 2 \cdot 3 + 1 \cdot 4 = -10 + 6 + 4 = 0. $$

Với bốn $\ce{O2}$, tổng là $-8 + 6 + 4 = 2$. Nó khác không, và nó nói nhiều hơn một chữ "sai". Nó nói rằng bên phải thừa hai nguyên tử oxygen. Ta gọi con số này là phần thừa của oxygen.

## Một bảng cho cả phản ứng {#sec:bal-table}

Các số 2, 2 và 1 trong tổng ấy từ đâu ra? Đó là số nguyên tử oxygen trong $\ce{O2}$, trong $\ce{CO2}$ và trong $\ce{H2O}$, đọc từ công thức. Chúng không phụ thuộc vào phản ứng hay vào điều ta đoán. Vậy hãy viết chúng ra một lần, cho mọi nguyên tố, trong một cái bảng.

::: figure fig:bal-atom-table {fig=f1-03-atom-table width=1}
Bảng nguyên tử của ngọn lửa propane. Cột xanh là một phân tử propane: 3 C, 8 H và không có O. Hàng đỏ là một nguyên tố: nó cho biết oxygen có thể ở đâu.
:::

::: definition def:bal-atom-matrix (Ma trận nguyên tử) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Ma trận nguyên tử** $A$ của một phản ứng có mỗi nguyên tố một hàng và mỗi chất một cột. Số nằm ở hàng của một nguyên tố và cột của một chất cho biết một hạt của chất ấy có bao nhiêu nguyên tử của nguyên tố ấy. Nếu có ion tham gia, thêm một hàng ghi điện tích của mỗi hạt.
:::

Ma trận là từ của toán học cho một bảng số xếp thành hàng và cột. Có những nhà hoá học gọi bảng này là ma trận thành phần. Tập P2 nói về chính cái bảng ấy ở @sec:eqp-composition-matrix.

Hãy đọc @fig:bal-atom-table theo cả hai chiều. Một cột là một phân tử. Đi dọc cột thứ nhất, bạn đọc được 3, 8, 0: đó là $\ce{C3H8}$ viết bằng kí hiệu khác. @fig:bal-column làm việc ấy cho cả bốn chất. Một hàng là một định luật. Đi ngang hàng cuối, bạn đọc được mọi chỗ mà sự bảo toàn oxygen phải để mắt tới. Hoá học nằm ở các cột, còn sổ sách nằm ở các hàng.

::: figure fig:bal-column {fig=f1-03-column-is-a-molecule width=1}
Mỗi phân tử được tháo rời, rồi các nguyên tử được xếp theo loại. Các số đếm ở dưới là cột của phân tử ấy trong bảng. Không số nào trong cột phụ thuộc vào phản ứng.
:::

## Bảng nhân cột {#sec:bal-machine}

Bây giờ hãy đặt cái bảng và cột số cạnh nhau. Ta cho chúng làm việc với nhau theo một quy tắc đơn giản. Lấy một hàng. Đi dọc theo hàng ấy từ trái sang, đồng thời đi xuống theo cột số. Nhân từng cặp, rồi cộng các tích. Với hàng của oxygen và lần đoán có bốn $\ce{O2}$:

$$ 0 \cdot (-1) + 2 \cdot (-4) + 2 \cdot 3 + 1 \cdot 4 = 2. $$

Lại là phần thừa của oxygen. Hãy làm như thế với hàng của carbon: $3 \cdot (-1) + 0 \cdot (-4) + 1 \cdot 3 + 0 \cdot 4 = 0$. Rồi với hàng của hydrogen: $8 \cdot (-1) + 0 \cdot (-4) + 0 \cdot 3 + 2 \cdot 4 = 0$. Ba hàng cho ba con số. Đó là phần thừa của C, của H và của O.

::: figure fig:bal-machine {fig=f1-03-machine width=1}
Cái bảng làm việc như một cỗ máy. Một cột số đi vào, và phần thừa của mỗi nguyên tố đi ra. Trái: lần đoán có bốn $\ce{O2}$. Phải: năm.
:::

Quy tắc này có tên là [tích của một ma trận với một cột]{.idx}, viết là $A\nu$, không có dấu gì giữa hai chữ. @fig:bal-machine cho thấy nó với hai lần đoán. Bây giờ nói điều ta muốn thật dễ. Không nguyên tử nào sinh ra và không nguyên tử nào mất đi (@law:eqp-conservation), nên mọi phần thừa phải bằng không:

$$ A\nu = 0. $$ {#eq:bal-kernel}

Số không ở bên phải là một cột toàn số không, mỗi hàng một số. Đừng để dòng ngắn ngủi ấy làm bạn sợ. Bằng bốn kí hiệu, nó nói: với mỗi nguyên tố, nhân dọc theo hàng, cộng lại, và được không. Cân bằng một phương trình là tìm những cột $\nu$ làm được điều đó.

::: check chk:bal-machine
Lấy phản ứng tạo ammonia (amoniac) với các cột $\ce{N2}$, $\ce{H2}$, $\ce{NH3}$. Hãy viết bảng nguyên tử của nó. Rồi thử cột $(-1, -2, 2)$. Phần thừa của mỗi nguyên tố là bao nhiêu?
:::

## Gấp đôi, một nửa và chiều ngược lại {#sec:bal-multiples}

Nếu $(-1, -5, 3, 4)$ cân bằng thì $(-2, -10, 6, 8)$ có cân bằng không? Mỗi tích trong mỗi tổng lớn gấp đôi. Vậy tổng là hai lần không, tức là không. Với một nửa cũng thế: $(-\tfrac12, -\tfrac52, \tfrac32, 2)$ cân bằng. Không có nửa phân tử propane, nhưng có nửa mol, và ta được phép đọc phương trình theo mol. Với mười bình propane hay với một tỉ phân tử, các tổng cũng bằng không.

Nhân với $-1$, bạn được $(1, 5, -3, -4)$. Mọi dấu đều đổi. Đó là phản ứng theo chiều ngược lại: carbon dioxide và nước đi vào, propane và oxygen đi ra. Về phía các nguyên tử thì mọi thứ vẫn khớp. Chưa ngọn lửa nào làm chuyện ấy, và $A\nu = 0$ chẳng hề biết. Cái bảng đếm nguyên tử. Nó không nói phản ứng đi theo chiều nào, cũng không nói phản ứng có xảy ra hay không.

::: pitfall pit:bal-formula (Đừng động vào công thức)
<!-- chb:allow Q002 the guess of the text, two oxygen atoms short -->
Trong $\ce{C3H8 + 4O2 -> 3CO2 + 4H2O}$, oxygen sai hai nguyên tử. Người ta dễ muốn sửa bằng cách đặt $\ce{O3}$ hay $\ce{H2O2}$ vào đâu đó. Nhưng như thế không phải là cân bằng ngọn lửa. Bạn đã viết về ozone, hoặc về hydrogen peroxide, mà đó là những chất khác. Bạn được đổi các số $\nu$. Còn các số trong bảng là của tự nhiên.
:::

## Một hàng cho điện tích {#sec:bal-charge-row}

Khi nhà hoá học thả một mẩu nhôm vào dung dịch có ion copper, kim loại đồng mọc lên trên mẩu nhôm. Nhôm đi vào nước dưới dạng $\ce{Al^3+}$. Các cột là $\ce{Al}$, $\ce{Cu^2+}$, $\ce{Al^3+}$ và $\ce{Cu}$. Trước hết hãy đếm nguyên tử:

| | $\ce{Al}$ | $\ce{Cu^2+}$ | $\ce{Al^3+}$ | $\ce{Cu}$ |
| --- | --- | --- | --- | --- |
| Al | 1 | 0 | 1 | 0 |
| Cu | 0 | 1 | 0 | 1 |

Cột $(-1, -1, 1, 1)$ cho không ở cả hai hàng. Một nhôm vào và một nhôm ra, đồng cũng vậy. Thế đã cân bằng chưa? Hãy nhìn phía trái của @fig:bal-charge-row.

::: figure fig:bal-charge-row {fig=f1-03-charge-row width=1}
Hai lần thử với cùng bốn loại hạt. Trái: mỗi loại một hạt. Hai điện tích dương đi vào và ba điện tích dương đi ra. Phải: hai nhôm và ba đồng. Sáu đi vào và sáu đi ra.
:::

Hai điện tích dương đi vào, và ba đi ra. Không phản ứng nào làm được thế. Điện tích được bảo toàn, cũng như nguyên tử. Vậy cái bảng cần thêm một hàng, và nó được lập giống các hàng kia: điện tích của một hạt mỗi chất.

| | $\ce{Al}$ | $\ce{Cu^2+}$ | $\ce{Al^3+}$ | $\ce{Cu}$ |
| --- | --- | --- | --- | --- |
| Al | 1 | 0 | 1 | 0 |
| Cu | 0 | 1 | 0 | 1 |
| điện tích | 0 | 2 | 3 | 0 |

Với cột $(-1, -1, 1, 1)$, hàng mới cho $2 \cdot (-1) + 3 \cdot 1 = 1$. Thừa một điện tích. Với $(-2, -3, 2, 3)$, nó cho $2 \cdot (-3) + 3 \cdot 2 = 0$, và hai hàng nguyên tử vẫn bằng không. Vậy đây là phương trình:

$$ \ce{2Al + 3Cu^2+ -> 2Al^3+ + 3Cu}. $$

Ion âm có số âm ở hàng điện tích: $-1$ cho $\ce{Cl-}$, $-2$ cho $\ce{SO4^2-}$. Nếu mọi hạt đều trung hoà thì cả hàng là số không, và bạn có thể bỏ nó đi.

Bây giờ ta kiểm tra được bất kì lần đoán nào bằng một cái bảng. Điều ta chưa làm được là tìm ra đáp án mà không phải đoán gì. Đó là việc của mục sau.
