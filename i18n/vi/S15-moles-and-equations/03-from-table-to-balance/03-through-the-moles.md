---
title: Tấm bản đồ
source: content/S15-moles-and-equations/03-from-table-to-balance/03-through-the-moles.md
source_hash: 20492016
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái cân cho số gam. Nhà hoá học thì nghĩ bằng số hạt. Nằm giữa hai bên là mol. Trong mục này, cả ba có mặt trên một tấm bản đồ, và mọi phép tính của sách này là những chuyến đi trên đó.

## Ba chỗ và hai lối đi {#sec:tbl-places}

::: figure fig:tbl-map-empty {fig=s15-03-map-empty width=1}
Tấm bản đồ. Ba chỗ và hai lối đi. Lối nào cũng dẫn vào giữa.
:::

- **Bên trái:** khối lượng $m$ tính bằng gam. Cái cân cho biết nó.
- **Ở giữa:** số mol $n$. Không máy nào chỉ ra nó. Bạn phải tính.
- **Bên phải:** số hạt $N$. Không ai đếm được nó.

Trên lối bên trái có khối lượng mol $M$. Một mol có $M$ gam. Vậy hãy hỏi: khối lượng trên cân gấp mấy lần $M$? Đó là một phép chia.

$$ n = \frac{m}{M} $$ {#eq:tbl-amount}

Trên lối bên phải có con số lớn, 6,02 × 10²³ cho mỗi mol. Chương 2 đã đi lối này: $N = n\,N_\mathrm{A}$.

Khi quay về, bạn đi đúng những lối ấy. Lúc đó phép chia trở thành phép nhân, và phép nhân trở thành phép chia.

Bạn có thấy không có lối nào đi thẳng từ chỗ bên trái sang chỗ bên phải không? Đó là cố ý.

::: law law:tbl-map (Hãy đi qua số mol) {lean="none: một cách sắp xếp phép tính, không có gì để chứng minh"}
Muốn đi từ số gam đến số hạt, hoặc ngược lại, hãy đi qua số mol. Đi lối thứ nhất trước, rồi mới đến lối kia. Ở giữa, hãy dừng lại và nói to: "đây là ... mol ...".
:::

::: figure fig:tbl-cross-the-map {fig=s15-03-cross-the-map width=1 interactive=cross-the-map}
Một chuyến đi trên bản đồ: từ 4,0 g đường đến số phân tử của nó. Chuyến đi phải qua chỗ ở giữa.
:::

::: example ex:tbl-spoon-of-sugar (Một thìa đường có bao nhiêu phân tử?)
Một thìa cà phê gạt ngang chứa khoảng 4,0 g đường, C₁₂H₂₂O₁₁. Khối lượng mol của đường là 342,3 g/mol.

**Bằng lời.** Trước hết hãy hỏi 4,0 g là bao nhiêu mol. Rồi hỏi ngần ấy mol là bao nhiêu phân tử.

**Lối thứ nhất.**
$$ n = \frac{\qty{4.0}{g}}{\qty{342.3}{g/mol}} = \qty{0.0117}{mol}\ \text{phân tử đường}. $$

**Lối thứ hai.**
$$ N = \qty{0.0117}{mol} \times \qty{6.02}{} \times 10^{23}\ \text{cho mỗi mol} = \qty{7.0}{} \times 10^{21}. $$

**Kiểm tra bằng ước lượng.** 4 g là khoảng một phần trăm của 342 g, nên đó là khoảng một phần trăm mol. Một phần trăm của 6 × 10²³ là 6 × 10²¹. Như vậy là khớp.
:::

Trong một thìa cà phê có bảy nghìn tỉ tỉ phân tử. @fig:tbl-three-views-spoon cho thấy cái thìa theo ba cách nhìn: điều bạn thấy, các hạt là gì, và các kí hiệu nói gì.

::: figure fig:tbl-three-views-spoon {fig=s15-03-three-views-spoon width=1}
Một thìa đường theo ba cách nhìn. Hình này sai ở phần giữa: nó vẽ 6 phân tử thành những khối, còn trong thìa có 7,0 × 10²¹ phân tử.
:::

::: example ex:tbl-glass-of-water (Bạn uống bao nhiêu mol?)
Một cốc đầy một nửa chứa 90 g nước.

**Bằng lời.** 90 g gấp mấy lần 18,0 g?

**Với đơn vị.**
$$ n = \frac{\qty{90}{g}}{\qty{18.0}{g/mol}} = \qty{5.0}{mol}\ \text{phân tử nước}. $$

**Kiểm tra bằng ước lượng.** Năm ngụm 18 mL là 90 mL. Đúng rồi.
:::

## Hãy để đơn vị kiểm tra bạn {#sec:tbl-units}

Ở đây phải chia hay phải nhân? Bạn không cần mẹo nào cả. Hãy viết các đơn vị ra, rồi gạch đi thứ có mặt ở cả trên lẫn dưới vạch phân số. @fig:tbl-units-cancel cho thấy điều đó. Nếu đơn vị còn lại đúng là đơn vị bạn cần thì bạn đã đặt phép tính đúng.

::: figure fig:tbl-units-cancel {fig=s15-03-units-cancel width=1}
Vẫn hai con số ấy, một lần chia và một lần nhân. Chỉ một trong hai kết quả có đơn vị mol.
:::

Tháng 7 năm 1983, một chiếc máy bay chở khách hết nhiên liệu khi đang ở rất cao trên bầu trời Canada. Có nhiều nguyên nhân, và một trong số đó là một đơn vị. Nhiên liệu được đo bằng lít, còn chiếc máy bay mới thì tính bằng kilôgam. Con số mà người ta dùng, 1,77, là số pound trong một lít, và một pound chưa bằng nửa kilôgam. Vì thế trong bình có chưa đến một nửa số nhiên liệu ghi trên giấy. Các phi công cho máy bay lượn xuống một căn cứ không quân cũ gần Gimli. Trên máy bay có 69 người, và không ai bị thương nặng [@lockwood1985].

Còn một cách kiểm tra nữa, và nó không cần bút chì. Gam thì nhiều, mol thì ít. Ngay cả những nguyên tử nhẹ nhất, nguyên tử hydrogen, cũng có 1,008 g trong một mol. Vậy số mol lúc nào cũng nhỏ hơn số gam.

::: figure fig:tbl-which-way-to-divide {fig=s15-03-which-way-to-divide width=1}
Kiểm tra bằng độ lớn. Phép tính nào cũng bắt đầu với 10 g muối ăn. Phép tính trên ra một phần nhỏ của một mol. Phép tính dưới ra nhiều muối đến mức bạn không mang nổi.
:::

::: example ex:tbl-times-or-divided (Một ví dụ có lỗi)
Một học sinh có 10 g muối ăn và viết:
$$ n = 10 \times \qty{58.44}{} = \qty{584}{mol}. $$

**Kết quả ấy dẫn đến đâu?** Hãy tính ngược lại. Một mol muối ăn có 58,44 g. Vậy 584 mol có 584 × 58,44 g = 34 000 g. Đó là 34 kg, cả một bao muối. Vậy mà trên cân chỉ có 10 g.

**Sai ở đâu?** Đơn vị cho thấy điều đó. "g nhân g/mol" không phải là mol.

**Sửa lại.**
$$ n = \frac{\qty{10}{g}}{\qty{58.4}{g/mol}} = \qty{0.17}{mol}\ \text{NaCl}. $$

**Kiểm tra bằng ước lượng.** 10 g là khoảng một phần sáu của 58 g, và một phần sáu mol là 0,17 mol.
:::

::: misconception mis:tbl-triangle (Lấy ngón tay che đi)
Nhiều sách giáo khoa có một tam giác chứa $m$, $n$ và $M$. Bạn lấy ngón tay che một chữ, và tam giác cho biết phải làm gì với hai chữ còn lại. Nó giúp bạn bấm đúng phím trên máy tính cầm tay. Nhưng mỗi phép tính mới lại cần một tam giác mới, và tam giác không nói được *vì sao* bạn chia. Đơn vị thì nói được (@sec:tbl-units). @fig:tbl-misconception-triangle đặt cho cả hai cùng một câu hỏi. Chúng tôi không tìm thấy nghiên cứu nào so sánh hai cách, nên đây là lựa chọn của chúng tôi: sách này vẽ bản đồ.
:::

::: figure fig:tbl-misconception-triangle {fig=s15-03-misconception-triangle width=1}
Hai cách trợ giúp và một câu hỏi. Bản đồ chỉ cho bạn lối đi qua chỗ ở giữa.
:::

## Mỗi thứ mười gam {#sec:tbl-ten-grams}

Bây giờ bạn trả lời được câu hỏi ở đầu chương. Ba đống, mỗi đống 10 g. Đống nào có nhiều hạt nhất?

::: figure fig:tbl-pick-a-gram {fig=s15-03-pick-a-gram width=1 interactive=pick-a-gram}
Nước, muối ăn và đường, mỗi thứ 10 g. Các cột cho biết số mol. Số hạt cũng theo đúng tỉ lệ ấy.
:::

Nước có 10/18,0 = 0,56 mol, muối ăn có 0,17 mol, và đường có 0,029 mol. Vậy nước đứng đầu, rồi đến muối ăn, rồi đến đường. Một phân tử đường nặng gấp 19 lần một phân tử nước. Cùng một khối lượng thì hạt càng nặng càng cần ít.

::: misconception mis:tbl-heavier-is-more (Nhiều gam hơn thì nhiều hạt hơn)
*"Cả hai đều có 10 g, nên cả hai có số phân tử bằng nhau."* Câu này chỉ đúng khi các hạt nặng bằng nhau. Hãy nghĩ đến 1 kg đậu và 1 kg dưa hấu, rồi trở lại ba đống ở @sec:tbl-ten-grams. @fig:tbl-misconception-heavier-is-more cho thấy điều ấy với đường và nước.

Lỗi này rất dễ mắc. Năm 1983, một kì thi ở Singapore hỏi 342 thí sinh rằng khí nào có nhiều phân tử nhất: 2 g hydrogen, 2 g helium (heli), 14 g nitơ (nitrogen), 20 g oxygen hay 50 g chlorine (clo). Khoảng một nửa trả lời đúng: đó là hydrogen, H₂, với 1 mol. Nhưng cứ 100 người thì có 28 người chọn chlorine, chất có khối lượng lớn nhất [@goh1987]. Bạn thử tính xem: 50 g Cl₂, với 70,9 g/mol, chỉ là 0,71 mol.
:::

::: figure fig:tbl-misconception-heavier-is-more {fig=s15-03-misconception-heavier-is-more width=1}
Khối lượng bằng nhau mà số hạt không bằng nhau. Cứ một phân tử đường thì có 19 phân tử nước. Hình này sai về kích thước: phân tử đường được vẽ thành một khối.
:::

::: check chk:through-the-moles
1. Trong @fig:tbl-check-map, một lối đi bị mất kí hiệu, và một chỗ còn trống. Hãy điền cả hai.
2. 8,4 g baking soda (muối nở), NaHCO₃, với 84,0 g/mol, là bao nhiêu mol?
3. Bạn biết số phân tử trong một giọt nước và muốn tìm khối lượng của nó. Hãy nói to hai bước, kèm theo tên của chỗ ở giữa.
:::

::: figure fig:tbl-check-map {fig=s15-03-check-map width=1}
Một chuyến đi từ số gam đến số hạt với nước, còn hai chỗ phải điền.
:::
