---
title: Những kim loại đếm lẫn nhau
source: content/I3-organometallic-chemistry/02-counting-to-18/04-metals-that-count-each-other.md
source_hash: 4dade685
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử manganese dùng chung một cặp. Đó là một phỏng đoán từ một phép cộng. Tinh thể có đồng ý không?

## Một đôi không có gì ở giữa {#sec:ctn-manganese-pair}

::: figure fig:ctn-pair {fig=i3-02-pair-of-manganese width=1 interactive=pair-of-manganese}
$\ce{Mn2(CO)10}$, vẽ từ một tinh thể [@cod2103865]. Hai nguyên tử kim loại cách nhau 290 pm, và giữa chúng không có nguyên tử nào khác. Bốn carbon monoxide của nửa này chĩa vào các khe của nửa kia. Trên màn hình, bạn quay được phân tử.
:::

Có. Hai nguyên tử manganese cách nhau 290,3 pm, và không có cầu nối nào. Đó là một liên kết dài, gần gấp đôi liên kết giữa hai nguyên tử carbon trong một paraffin. Nhưng ở đó không có gì khác giữ được hai nửa với nhau. Người ta đã đo rất cẩn thận đám mây electron trong tinh thể này, và tìm thấy giữa hai kim loại thứ mà họ gọi là một liên kết cộng hoá trị [@cod2103865].

Hãy quay phân tử trong đầu và nhìn dọc theo liên kết. Các nguyên tử carbon của nửa này đứng trên các khe của nửa kia. Nhờ thế chúng tránh được nhau. Bạn thấy đấy, đó là cảnh chật chội mà vanadium không thể nào gỡ nổi.

Một chi tiết để dành cho sau này. Nguyên tử carbon ở phía đối diện với kim loại kia nằm gần manganese của nó hơn (182 pm) so với bốn nguyên tử ở bên (186 pm). Phép đếm coi cả năm như nhau, còn phân tử thì không. Chương 3 có lí do.

## Ba thành vòng, bốn thành đống {#sec:ctn-triangle}

Bây giờ đến osmium, nằm dưới sắt hai hàng, ở nhóm 8. Với năm phân tử carbon monoxide, nó sẽ có 18. Nhưng một carbonyl osmium mà nhiều người biết lại có công thức $\ce{Os3(CO)12}$. Tính cho mỗi kim loại là bốn phân tử carbon monoxide. Vậy $8 + 8 = 16$, thiếu hai electron. Một láng giềng sẽ mang đến một. Hai láng giềng mang đến hai. Ba nguyên tử mà nguyên tử nào cũng có hai láng giềng: đó là một tam giác.

::: figure fig:ctn-triangle {fig=i3-02-triangle-and-tetrahedron width=1}
Bên trái là ba nguyên tử osmium, mỗi nguyên tử có bốn carbon monoxide, từ một tinh thể [@cod4343647]. Bên phải là bộ khung của $\ce{Rh4(CO)12}$, trong đó mỗi kim loại có ba kim loại bên cạnh. Ở bên phải, carbon monoxide không được vẽ ra.
:::

Với rhodium, nhóm 9, và ba carbon monoxide cho mỗi kim loại, ta có $9 + 6 = 15$. Thiếu ba. Bốn nguyên tử mà nguyên tử nào cũng có ba láng giềng: đó là một hình tứ diện. Công thức là $\ce{Rh4(CO)12}$.

Hãy nhìn xem chuyện gì vừa xảy ra. Ta không biết gì về hình dạng cả. Công thức cho ta biết mỗi kim loại có bao nhiêu bạn ghép, và với ít nguyên tử như thế thì chỉ có một hình làm được điều đó.

## Một phép cộng cho cả đống {#sec:ctn-cluster-sum}

Với một phân tử lớn, đếm mọi kim loại cùng một lúc thì dễ hơn. Bạn biết cách làm rồi, từ P1. Ở đó, nguyên tử nào cũng đếm được tám, cặp dùng chung được cả hai bạn ghép đếm, và ta được số cặp dùng chung (@der:lew-bond-count). Với 18, ý ấy cũng dùng được.

::: proposition prop:ctn-bonds-in-a-cluster (Liên kết giữa các kim loại) {lean="none: một quy tắc đếm dựa trên hai giả định về liên kết, nêu trong bài"}
Một phân tử có $n$ nguyên tử kim loại. Gọi $e$ là số electron của mọi kim loại cộng với số electron mà mọi láng giềng mang đến, trừ đi điện tích, và không tính gì cho các liên kết giữa kim loại với nhau. Nếu mỗi kim loại đếm được 18, và nếu mỗi liên kết giữa các kim loại là một cặp do hai kim loại dùng chung, thì số liên kết ấy là

$$b = \frac{18n - e}{2}.$$
:::

::: derivation der:ctn-bonds-in-a-cluster (Những cặp được đếm hai lần) {lean="none: tổng được viết đầy đủ"}
Hãy cộng số đếm của mọi kim loại. Theo giả định, tổng đó là $18n$. Trong tổng này, một electron chỉ thuộc về một kim loại thì có mặt một lần. Hai electron của một cặp giữa các kim loại có mặt hai lần, mỗi bạn ghép một lần. Vậy cứ mỗi cặp trong $b$ cặp thì tổng lớn hơn $e$ là 2:

$$18n = e + 2b.$$

Giải ra $b$. Hai giả định nằm ở dòng thứ nhất và dòng thứ ba, và nếu một trong hai không đúng thì kết quả có thể sai.
:::

::: example ex:ctn-triangle (Tam giác osmium)
*Câu hỏi.* $\ce{Os3(CO)12}$ có bao nhiêu liên kết giữa các kim loại?

*Electron.* Ba osmium mang đến $3 \times 8 = 24$, và mười hai carbon monoxide mang đến 24. Vậy $e = 48$.

*Liên kết.* $(3 \times 18 - 48)/2 = (54 - 48)/2 = 3$.

*Có đúng thế không?* Ba nguyên tử với ba liên kết là một tam giác. Tinh thể có ba khoảng cách giữa các nguyên tử osmium: 287,4; 287,5 và 288,2 pm [@cod4343647]. Chúng bằng nhau, sai khác trong vòng 1 pm.
:::

Với $\ce{Mn2(CO)10}$, phép tính cho $(36 - 34)/2 = 1$, và với $\ce{Rh4(CO)12}$ nó cho $(72 - 60)/2 = 6$, đúng sáu cạnh của một hình tứ diện.

::: figure fig:ctn-cluster-table {fig=i3-02-sum-for-a-cluster width=1}
Sáu phân tử có từ hai nguyên tử kim loại trở lên. Số electron, số liên kết mà phép tính báo trước, và số cặp kim loại đứng cạnh nhau trong phân tử.
:::

Một carbon monoxide làm cầu giữa hai kim loại mang đến cho mỗi bên một electron, cộng lại là hai. Vì vậy, với $e$ thì phân tử carbon monoxide nằm ở đầu hay ở giữa cũng thế. Điều đó tiện, và cũng là một giới hạn. $\ce{Fe2(CO)9}$ có ba cầu, và hai nguyên tử sắt cách nhau 252 pm [@reinhold2007]. Phép tính cho một liên kết. Cặp ấy nằm giữa hai nguyên tử sắt, hay đi vòng qua ba cái cầu, phép tính không thể biết. Nó đếm số cặp chứ không nhìn thấy chỗ nào cả.

## Phép tính sai ở đâu {#sec:ctn-octahedron}

Dòng cuối của @fig:ctn-cluster-table không khớp.

::: figure fig:ctn-octahedron {fig=i3-02-octahedron-says-twelve width=1}
Sáu nguyên tử rhodium đứng ở các đỉnh của một hình bát diện. Nó có mười hai cạnh. Phép tính cho mười một liên kết.
:::

::: example ex:ctn-where-the-sum-fails (Sáu kim loại)
*Câu hỏi.* $\ce{Rh6(CO)16}$ có bao nhiêu liên kết giữa các kim loại, và số ấy có khớp với một hình bát diện không?

*Electron.* $6 \times 9 + 16 \times 2 = 54 + 32 = 86$.

*Liên kết.* $(6 \times 18 - 86)/2 = (108 - 86)/2 = 11$.

*Hình bát diện* có 12 cạnh, và trong phân tử, cả mười hai cặp láng giềng đều đứng cạnh nhau. Vậy phép tính cho thiếu một liên kết.

*Điều đó nghĩa là gì?* Không ai lấy mất một cạnh nào. Một trong hai giả định bị sai. Trong cái lồng này, không phải cặp nào cũng nằm giữa đúng hai kim loại. Các cặp trải ra khắp cả lồng, như sáu electron trải ra khắp vòng benzene.
:::

Có những cái lồng bằng boron cũng như vậy, và chúng có một phép tính riêng. Nó thuộc về một tập sau, I9. Với ta, thấy được ranh giới là đủ: đến hình tứ diện thì phép tính với 18 dùng tốt, còn từ hình bát diện trở đi thì bạn không nên tin nó.

Sau phân tử này có một câu chuyện. Suốt nhiều năm, người ta ghi công thức của nó là $\ce{Rh4(CO)11}$. Năm 1963, một tinh thể cho thấy sáu nguyên tử kim loại và mười sáu phân tử carbon monoxide [@coreydahlbeck1963]. Làm sao một công thức lại sai đến thế? @exr:ctn-wrong-formulas để bạn tự tìm ra.

::: misconception mis:ctn-eleven-means-a-gap (Mười một liên kết, vậy thiếu một cạnh)
"Phép tính cho 11. Vậy trong $\ce{Rh6(CO)16}$ phải có một cạnh không có liên kết."

Nghĩ thế là tin phép tính hơn tin tinh thể. Cả mười hai cạnh đều có mặt, và không cạnh nào đặc biệt (@sec:ctn-octahedron). Khi một quy tắc và một phép đo không khớp nhau, quy tắc phải quay về xưởng sửa, và thứ cần xem trước tiên là các giả định của nó.
:::
