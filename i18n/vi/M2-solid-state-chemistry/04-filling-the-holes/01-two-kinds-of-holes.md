---
title: Hai loại hốc
source: content/M2-solid-state-chemistry/04-filling-the-holes/01-two-kinds-of-holes.md
source_hash: 35274030
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phần tư của sự xếp chặt là chỗ trống (xem @eq:ccp-seventy-four). Chỗ trống ấy không phải là một cái hang lớn. Nó bị cắt thành rất nhiều căn phòng nhỏ, và chỉ có hai loại phòng.

## Bốn quả hay sáu quả {#sec:hol-four-or-six}

Hãy bày một lớp khít lên bàn. Đặt một quả bóng của lớp tiếp theo vào một chỗ trũng. Nó tựa lên ba quả khác. Giữa bốn quả ấy có một căn phòng nhỏ (@fig:hol-small-hole-large-hole, ở giữa).

Bây giờ hãy nhìn một chỗ trũng còn trống. Không quả bóng nào nằm trên nó. Nhưng có ba quả của lớp trên đứng quanh nó. Ba quả ở dưới, ba quả ở trên, và hai tam giác quay ngược nhau. Giữa sáu quả ấy là một căn phòng rộng hơn.

::: figure fig:hol-small-hole-large-hole {fig=m2-04-small-hole-large-hole width=1 interactive=small-hole-large-hole}
Hai lớp khít nhìn từ trên xuống, và hai căn phòng giữa chúng. Các quả bóng được vẽ nhỏ để bạn nhìn được vào trong. Ở hình động, bạn chọn một cái hốc, nâng lớp trên lên và xoay cái chồng.
:::

Hãy nối tâm của bốn quả bóng. Bạn được một khối có bốn mặt, là hình tứ diện. Hãy nối tâm của sáu quả. Bạn được một khối có tám mặt, là hình bát diện. Tên của các hốc lấy từ hai khối này.

::: definition def:hol-tetrahedral (Hốc tứ diện) {lean="none: một định nghĩa, không có gì để chứng minh"}
[[tetrahedral-hole>|Hốc tứ diện]] của một sự xếp chặt là căn phòng giữa bốn quả bóng đều chạm vào nhau. Tâm của nó cách đều tâm của bốn quả, và bốn tâm ấy là các đỉnh của một *hình tứ diện*.
:::

::: definition def:hol-octahedral (Hốc bát diện) {lean="none: một định nghĩa, không có gì để chứng minh"}
[[octahedral-hole>|Hốc bát diện]] của một sự xếp chặt là căn phòng giữa sáu quả bóng, ba quả của một lớp và ba quả của lớp tiếp theo. Tâm của nó cách đều tâm của sáu quả, và sáu tâm ấy là các đỉnh của một *hình bát diện*.
:::

Hãy cẩn thận với các tên gọi. **Hốc tứ diện** có bốn quả bóng làm vách, còn **hốc bát diện** chỉ có sáu, không phải tám. Số tám là số mặt. Vì hai tên ấy dài, chúng tôi cũng nói *hốc nhỏ* và *hốc lớn*. Trong mọi hình của chương này, hốc nhỏ có màu cam và hốc lớn có màu xanh lục.

Không có loại thứ ba. Mỗi chỗ trũng giữa hai lớp hoặc bị che, và khi ấy cái hốc dưới đó là hốc nhỏ, hoặc còn trống, và khi ấy cái hốc là hốc lớn.

## Mỗi quả bóng hai hốc nhỏ và một hốc lớn {#sec:hol-two-and-one}

Có bao nhiêu hốc? Số quả bóng trong một tinh thể thì không ai đếm xuể, và số hốc cũng vậy. Nhưng *tỉ lệ* thì có câu trả lời.

::: derivation der:hol-two-and-one (Mỗi quả bóng có hai hốc nhỏ và một hốc lớn) {lean="none: một phép đếm trên hình vẽ; các con số suy ra từ những chỗ trũng của một lớp khít"}
Hãy lấy tầng nằm giữa hai lớp khít. Cho mỗi lớp có $n$ quả bóng.

1. *Hốc nhỏ dưới một quả bóng.* Quả nào của lớp trên cũng nằm trên ba quả của lớp dưới. Như vậy có $n$ hốc nhỏ.
2. *Hốc nhỏ trên một quả bóng.* Hãy lật ngược cái chồng. Bây giờ quả nào của lớp dưới cũng nằm trên ba quả của lớp trên. Như vậy có thêm $n$ hốc nữa.
3. *Hốc lớn.* Lớp dưới có $2n$ chỗ trũng, mỗi quả bóng hai chỗ (@sec:ccp-hollows). Lớp trên che mất $n$ chỗ. Mỗi chỗ trong $n$ chỗ còn lại là một hốc lớn.

Vậy mỗi tầng có $2n$ hốc nhỏ và $n$ hốc lớn. Trong chồng, mỗi lớp có một tầng, và một lớp có $n$ quả bóng. Cứ một quả bóng thì có hai hốc nhỏ và một hốc lớn.
:::

Trong cả lập luận này không có chỗ nào dùng đến lớp thứ ba. Vậy các con số đúng cho chồng lập phương, cho chồng lục phương và cho mọi chồng ở giữa.

Có thể chia cho mỗi quả bóng những cái hốc *của riêng nó* không? Có. Hãy lấy hốc nhỏ ngay trên quả bóng, hốc nhỏ ngay dưới nó, và hốc lớn ở bên cạnh, cao hơn nửa tầng (@fig:hol-two-and-one-for-each-ball). Rồi làm tiếp với quả bên cạnh. Không hốc nào bị lấy hai lần, và không hốc nào bị bỏ lại.

::: figure fig:hol-two-and-one-for-each-ball {fig=m2-04-two-and-one-for-each-ball width=1}
Một quả bóng với ba cái hốc của nó. Bên phải: một chồng nhìn từ bên cạnh. Có thể dời đường viền quanh một quả bóng và các hốc của nó sang bất kì quả nào khác.
:::

Đây là hình nên giữ trong đầu. *Các hốc thuộc về các quả bóng.* Chúng không thuộc về ô mạng. Ô mạng là cái hộp do chúng ta vẽ ra, và ta vẽ nó to hơn hay nhỏ hơn đều được.

## Các hốc trong khối lập phương {#sec:hol-in-a-cube}

Dù vậy, chúng ta vẫn đếm theo ô mạng, vì các tệp được viết theo ô mạng. Vậy trong khối lập phương của đồng, các hốc nằm ở đâu?

::: figure fig:hol-holes-of-the-cube {fig=m2-04-holes-of-the-cube width=1}
Chồng lập phương với ô mạng của nó. Bên trái: các hốc lớn, một ở giữa khối lập phương và một ở giữa mỗi cạnh. Bên phải: các hốc nhỏ, một ở giữa mỗi phần tám của khối.
:::

Hãy nhìn vào tâm của khối lập phương trong @fig:hol-holes-of-the-cube. Tâm của sáu mặt đứng quanh nó ở khoảng cách $\frac12a$. Đó là sáu hàng xóm làm thành một hình bát diện, nên đây là hốc lớn. Điểm giữa của một cạnh cũng là chỗ y như thế, trong một ô mạng khác.

Bây giờ cắt khối lập phương thành tám khối nhỏ cạnh $\frac12a$. Mỗi khối nhỏ có bóng ở bốn trong tám đỉnh, và không có hai quả nào trong bốn quả ấy nằm ở hai đầu một cạnh. Tâm của nó có bốn hàng xóm ở khoảng cách $\frac{\sqrt3}{4}a$. Vậy đó là hốc nhỏ.

::: example ex:hol-count (Ô mạng của đồng có bao nhiêu hốc?)
*Hốc lớn.* Hốc ở giữa khối lập phương tính là 1. Có mười hai cạnh, và mỗi cạnh thuộc về bốn ô mạng. Tổng là $1 + 12\cdot\frac14 = 4$.

*Hốc nhỏ.* Cả tám hốc đều nằm bên trong. Tổng là 8.

*Kiểm tra.* Ô mạng có $8\cdot\frac18+6\cdot\frac12 = 4$ quả bóng. Vậy phải có bốn hốc lớn và tám hốc nhỏ, theo @der:hol-two-and-one. Khớp.
:::

Viết bằng toạ độ: các hốc lớn ở $(\frac12,\frac12,\frac12)$, $(\frac12,0,0)$, $(0,\frac12,0)$ và $(0,0,\frac12)$. Ở các hốc nhỏ, toạ độ nào cũng là $\frac14$ hoặc $\frac34$.

## Hàng xóm của một cái hốc {#sec:hol-near-holes}

Hai chồng có số hốc như nhau. Các hốc có nằm theo cùng một cách không? Không, và chuyện này sẽ quan trọng.

Trước hết là các hốc lớn. Trong chồng lục phương A B A B, chỗ trũng trống lúc nào cũng nằm trên chữ C. Vậy các hốc lớn đứng thành cột, hốc này ngay trên hốc kia. Từ hốc này đến hốc sau là một lớp, $\sqrt{2/3}\,d = 0{,}816\,d$. Ở đây $d$ là khoảng cách giữa hai quả bóng chạm nhau. Trong chồng lập phương, chữ cái trống đổi từ tầng này sang tầng khác. Ở đó hốc lớn gần nhất nằm ở khoảng cách $d$.

Với các hốc nhỏ thì khác nhau nhiều hơn. Trong chồng A B A, hãy lấy lớp giữa. Ngay trên một quả bóng B có một hốc nhỏ, và ngay dưới nó cũng có một hốc nhỏ. Trong chồng lập phương cũng thế. Nhưng bây giờ hãy nhìn *chỗ trũng* của lớp B có một quả A ở trên và một quả A ở dưới. Mỗi quả ấy làm thành một hốc nhỏ với cùng ba quả bóng B. Hai cái hốc có chung tam giác này, và chúng chỉ cách nhau $0{,}408\,d$. Trong chồng lập phương, không có hai hốc nhỏ nào gần nhau hơn $0{,}707\,d$.

| Hai hốc cùng loại gần nhau nhất, tính theo $d$ | Lập phương | Lục phương |
| ----------------------------- | -----: | -----: |
| hốc lớn đến hốc lớn | 1,000 | 0,816 |
| hốc nhỏ đến hốc nhỏ | 0,707 | 0,408 |

Hãy nhớ con số cuối cùng. Hai ion cùng điện tích mà chỉ cách nhau 0,408 khoảng cách của các quả bóng ư? Nghe có vẻ đắt. Mục sau cho thấy một chỗ trống trong bảng các cấu trúc, và lí do của nó nằm ở đây.

::: figure fig:hol-check-find-the-hole {fig=m2-04-check-find-the-hole width=1}
Cho phần tự kiểm tra: bốn chỗ trong khối lập phương của chồng lập phương.
:::

::: check chk:two-kinds-of-holes
1. Trong các chỗ P, Q, R và S ở @fig:hol-check-find-the-hole, chỗ nào là hốc, và thuộc loại nào? Hãy cho toạ độ của chúng.
2. Một người bạn đếm được 13 hốc lớn trong khối lập phương của đồng. Bạn ấy đã đếm cái gì, và số đúng là bao nhiêu?
3. Một chồng có các chữ cái A B A C. Cứ 1000 quả bóng thì có bao nhiêu hốc nhỏ và bao nhiêu hốc lớn?
:::

Bạn đã có những căn phòng trống và số phòng. Bây giờ hãy mời khách vào.
