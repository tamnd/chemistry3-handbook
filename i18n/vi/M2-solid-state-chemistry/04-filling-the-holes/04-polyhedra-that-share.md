---
title: Những khối đa diện có phần chung
source: content/M2-solid-state-chemistry/04-filling-the-holes/04-polyhedra-that-share.md
source_hash: 23ca2846
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chồng có các hốc được lấp là một cách nhìn tinh thể. Có một cách thứ hai. Hãy quên các quả bóng đi, và quanh mỗi ion kim loại vẽ cái khối mà các hàng xóm của nó làm thành. Tinh thể trở thành một bộ xếp hình gồm những khối bát diện và tứ diện.

## Đỉnh, cạnh hay mặt {#sec:hol-corner-edge-face}

Một khối bát diện gồm các ion oxide quanh titanium (titan) có sáu đỉnh. Trong tinh thể, mỗi ion oxide thuộc về nhiều hơn một ion titanium. Vậy các khối bát diện phải nối nhau ở đâu đó. Hai khối nối nhau bằng cách nào được?

Chỉ có ba cách (@fig:hol-corner-edge-face). Chúng có chung một đỉnh, hoặc hai đỉnh tức là một cạnh, hoặc ba đỉnh tức là một mặt.

::: figure fig:hol-corner-edge-face {fig=m2-04-corner-edge-face width=1}
Hai khối bát diện theo ba cách. Đơn vị là khoảng cách từ tâm của một khối bát diện đến đỉnh của nó. Hai tâm lại gần nhau dần: 2,00; 1,41 và 1,15.
:::

::: definition def:hol-linked-polyhedra (Các đa diện nối nhau) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong cách vẽ bằng [[linked-polyhedra|các đa diện nối nhau]], mỗi ion của một loại được thay bằng cái khối mà các đỉnh là những hàng xóm gần nhất của nó. Tinh thể được mô tả bằng hình dạng của các khối và bằng những phần chung của chúng. **Các đa diện nối nhau** nói cùng những điều như danh sách các nguyên tử, nhưng mắt thấy ngay cái khung.
:::

::: law law:hol-sharing (Có phần chung thì hai tâm lại gần nhau) {lean="none: hai hình tam giác vuông, viết đầy đủ trong phần chữ bên dưới"}
Cho khoảng cách từ tâm một hình bát diện lí tưởng đến đỉnh của nó là 1. Hai hình bát diện có chung một đỉnh thì hai tâm cách nhau nhiều nhất là 2. Có chung một cạnh thì khoảng cách là $\sqrt2 = 1{,}41$, có chung một mặt thì là $\frac{2}{\sqrt3} = 1{,}15$. So với khoảng cách thứ nhất, đó là 1; 0,707 và 0,577.
:::

Các con số ấy từ đâu ra? Cạnh của hình bát diện như thế là $\sqrt2$. Từ tâm đến điểm giữa của một cạnh là $\sqrt{1-\frac12} = 0{,}707$, và tâm của hai hình bát diện chung cạnh cách nhau gấp đôi số này. Các đỉnh của một mặt cách tâm của mặt $\sqrt2/\sqrt3 = 0{,}816$. Vậy mặt cách tâm khối $\sqrt{1-\frac23} = 0{,}577$, và bạn lại lấy gấp đôi.

Bạn đã gặp những con số này trong các chồng. Trong chồng lập phương, các hốc lớn đã lấp của muối có chung cạnh. Trong chồng lục phương, các hốc của cùng một cột có chung mặt. Đó chính là chỗ khác nhau giữa muối và nickel arsenide.

## Rutile trong một câu {#sec:hol-rutile}

Rutile là một dạng của titanium dioxide (titan đioxit). Chất bột trắng trong sơn tường thường là nó. Ô mạng của nó là một cái hộp có đáy vuông, 459,3 pm nhân 459,3 pm, và chỉ cao 295,9 pm [@cod9004141]. Titanium nằm ở các đỉnh và ở tâm. Cả bốn ion oxide của ô mạng suy ra từ một con số duy nhất.

::: example ex:hol-rutile (Sáu khoảng cách từ một con số)
Trong rutile, oxide nằm ở $(x,x,0)$, và bài báo cho $x = 0{,}3051$. (Ở đây $x$ là một chỗ trong ô mạng, tính bằng phần của cạnh $a$. Nó không phải là bán kính của người khách như ở @sec:hol-two-triangles.) Oxide cách titanium bao xa?

*Titanium ở đỉnh.* Khoảng cách nằm dọc theo đường chéo của đáy:
$$ \sqrt2\cdot\qty{0.3051}{}\cdot\qty{459.3}{pm} = \qty{198.2}{pm} . $$
Có hai khoảng cách như thế, ở hai phía đối nhau.

*Titanium ở tâm ô mạng.* Các hiệu toạ độ là $(\frac12-x)\,a = 89{,}5$ pm hai lần và $\frac12c = 148{,}0$ pm:
$$ \sqrt{2\cdot\qty{89.5}{}^2+\qty{148.0}{}^2}\ \text{pm} = \qty{194.7}{pm} . $$
Có bốn khoảng cách như thế.

*Kiểm tra.* Tổng các bán kính là $60{,}5+136 = 196{,}5$ pm, và trung bình của sáu khoảng cách là 195,9 pm. Ô mạng chứa hai đơn vị TiO₂, nên khối lượng riêng là
$$ \frac{2\cdot\qty{79.87}{g/mol}}{\qty{6.022e23}{mol^{-1}}\cdot\qty{6.242e-23}{cm^3}} = \qty{4.25}{g/cm^3} . $$
:::

Vậy titanium có một khối bát diện, hơi méo một chút. Bây giờ hãy xem các khối bát diện có gì chung. Dọc theo cạnh ngắn của ô mạng, chúng làm thành một chuỗi, và khối nào cũng có hai cạnh đối nhau chung với hai khối kế bên. Rồi mỗi chuỗi nối với bốn chuỗi khác, chỉ bằng đỉnh (@fig:hol-rutile-chains).

::: figure fig:hol-rutile-chains {fig=m2-04-rutile-chains width=1 interactive=rutile-chains}
Rutile vẽ bằng các khối bát diện nối nhau. Bên trái: một chuỗi có các cạnh chung. Ở giữa: một chuỗi với bốn chuỗi bên cạnh. Bên phải: tinh thể nhìn từ trên xuống, ở đó mỗi chuỗi là một hình vuông.
:::

Đó là cả tinh thể trong một câu: *những chuỗi khối bát diện có cạnh chung, nối với nhau ở đỉnh*. Hãy thử nói điều ấy bằng toạ độ, và bạn sẽ cần một cái bảng.

## Từ phần chung đến công thức {#sec:hol-count-shares}

Hình vẽ này cũng cho công thức. Bạn đếm như trong một ô mạng, theo phần. Một ion thuộc về hai khối bát diện thì mỗi khối tính một nửa. Nếu ba khối bát diện gặp nhau ở nó thì mỗi khối tính một phần ba.

::: example ex:hol-formula (Ba công thức không cần ô mạng)
*Mỗi đỉnh thuộc về hai khối bát diện.* Khi ấy mỗi khối có riêng $6\cdot\frac12 = 3$ đỉnh, và công thức là MX₃. Rhenium trioxide (reni trioxit) được dựng như thế [@cod1010031].

*Mỗi đỉnh thuộc về ba khối.* Khối bát diện có riêng $6\cdot\frac13 = 2$ đỉnh. Công thức là MX₂. Trong rutile bạn đếm: mỗi ion oxide chạm hai khối bát diện của một chuỗi và một khối của chuỗi khác. Trong một lớp của cadmium iodide, nơi mọi khối bát diện nằm phẳng cạnh nhau và có cạnh chung với sáu khối khác, con số cũng như vậy.

*Mỗi đỉnh thuộc về sáu khối.* Khối bát diện có riêng $6\cdot\frac16 = 1$ đỉnh. Công thức là MX, và đó là muối.

*Kiểm tra bằng các điện tích.* Re⁶⁺ và 3 O²⁻, Ti⁴⁺ và 2 O²⁻, Na⁺ và Cl⁻. Mọi tổng đều bằng không.
:::

::: figure fig:hol-count-the-shares {fig=m2-04-count-the-shares width=1}
Từ phần chung đến công thức. Hãy đếm xem có bao nhiêu khối bát diện gặp nhau ở một đỉnh.
:::

Hãy nhìn rutile và cadmium iodide thêm một lần. Chúng có cùng công thức MX₂, cùng những khối bát diện và cùng một phần cho mỗi đỉnh. Vậy mà chúng là hai tinh thể khác nhau. Công thức không biết phần chung là gì, nó chỉ biết bao nhiêu lần.

## Giá của một mặt chung {#sec:hol-price-of-a-face}

Trong rutile, mỗi khối bát diện có hai trong mười hai cạnh là cạnh chung, và không có mặt chung nào. Đó có phải là ngẫu nhiên không?

Quy tắc thứ ba của Pauling nói là không. Hai ion có điện tích +4 đẩy nhau, và một mặt chung đưa chúng lại gần. Với những điện tích trần, năng lượng tỉ lệ với một chia cho khoảng cách. Chung một cạnh thì tốn gấp $1/0{,}707 = 1{,}41$ lần chung một đỉnh, chung một mặt thì gấp 1,73 lần.

Tính bằng kilôjun, với 195,9 pm từ titanium đến oxygen, một cặp điện tích +4 có 5670 kJ/mol khi chung một đỉnh, 8020 khi chung một cạnh và 9830 khi chung một mặt. Đừng coi những con số này là năng lượng thật. Các ion oxide ở giữa làm lực đẩy yếu đi, và các điện tích không trọn vẹn. Hãy chỉ lấy *thứ tự*.

Các tinh thể nói gì? Trong số những cặp nối nhau ở 5000 oxide, 63 phần trăm chung một đỉnh, 27 phần trăm chung một cạnh và chỉ 10 phần trăm chung một mặt [@george2020].

::: figure fig:hol-share-of-each-link {fig=m2-04-share-of-each-link width=1}
Các cặp đa diện trong khoảng 5000 oxide nối nhau như thế nào [@george2020]. Nếu chỉ tính những đa diện có không quá 8 đỉnh thì mặt chung chiếm chưa đến 2 phần trăm.
:::

Quy tắc đúng như một xu hướng. Và có những tinh thể chịu trả giá. Trong corundum, Al₂O₃, từng cặp khối bát diện có chung một mặt [@cod1000017]. Hai phần ba số hốc lớn trong một chồng lục phương được lấp, và lấp cách nào cũng không tránh được hết các mặt chung. Nhưng hãy nhìn các khoảng cách. Trong những khối bát diện lí tưởng, hai ion nhôm sẽ cách nhau 221 pm. Tệp cho 265,5 pm. Cả hai ion đã lùi ra xa mặt chung, về phía còn trống. Bây giờ ba ion oxide cách chúng 186 pm và ba ion cách 197 pm.

Sapphire làm xước gần như mọi loại đá khác [@wikipediacorundum2026], mà các khối bát diện của nó có chung mặt. Vậy chữ "kém bền" trong một quy tắc là một lời so sánh. Nó không phải là một lời phán xét.

## Một oxide, ba toà nhà {#sec:hol-three-titanias}

Titanium dioxide có hơn một cấu trúc. Trong các khoáng vật có ba: rutile, brookite [@cod9004137] và anatase [@cod9008213]. Cả ba đều là TiO₂. Cả ba đều dựng từ những khối bát diện. Ở cả ba, một ion oxide thuộc về ba ion titanium.

::: figure fig:hol-three-titanias {fig=m2-04-three-titanias width=1}
Mỗi dạng một khối bát diện, với những khối có cạnh chung với nó: hai trong rutile, ba trong brookite, bốn trong anatase.
:::

| Dạng của TiO₂ | Số cạnh chung của mỗi khối bát diện | Ti đến Ti gần nhất, pm | Khối lượng riêng, g/cm³ |
| ----------- | -----: | -----: | -----: |
| rutile | 2 | 296 | 4,25 |
| brookite | 3 | 295 và 306 | 4,13 |
| anatase | 4 | 304 | 3,89 |

Càng nhiều cạnh chung thì khối lượng riêng càng thấp. Đó có phải là một định luật không? Với ba tinh thể thì không ai nên nói thế. Đó là một điều quan sát được, và nó hợp với ý rằng những khoảng cách ngắn giữa các ion titanium phải được trả bằng chỗ trống ở nơi khác.

Ba toà nhà dựng từ cùng những viên đá thì có tính chất khác nhau, dù phép phân tích hoá học không thấy khác biệt nào. Vì vậy cuốn sách này hỏi "cấu trúc nào?" ngay khi có ai nói "titanium dioxide".

::: figure fig:hol-check-what-formula {fig=m2-04-check-what-formula width=1}
Cho phần tự kiểm tra: hai lưới phẳng gồm những hình vuông. Ở giữa mỗi hình vuông có một ion kim loại, ở mỗi đỉnh có một X.
:::

::: check chk:polyhedra-that-share
1. @fig:hol-check-what-formula vẽ hai lưới phẳng. Mỗi lưới có công thức gì?
2. Hai khối bát diện lí tưởng, từ tâm đến đỉnh 200 pm, có chung một mặt. Hai tâm cách nhau bao xa? Trong một tinh thể thật thì bạn nghĩ sẽ thấy điều gì?
3. Hãy mô tả rutile bằng một câu, rồi suy ra công thức từ câu ấy.
:::
