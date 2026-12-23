---
title: Trung bình có trọng số
source: content/S13-atoms-and-the-periodic-table/04-atoms-on-a-scale/03-the-mean-with-weights.md
source_hash: e6892c89
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy giải câu đố của cái bảng trên tường. Bây giờ bạn đã biết các nguyên tử chlorine qua hai đỉnh của chúng: 34,97 u và 36,97 u, với 76 và 24 nguyên tử trong một trăm. Khối lượng trung bình của một nguyên tử là bao nhiêu?

@fig:iso-three-views-chlorine-gas cho thấy câu hỏi từ đâu ra. Trong một ống khí chlorine, hai loại nguyên tử lẫn vào nhau, và không con mắt nào thấy được điều đó. Chlorine độc, nên ống được đóng kín.

::: figure fig:iso-three-views-chlorine-gas {fig=s13-04-three-views-chlorine-gas width=1}
Chlorine trong ba cách nhìn. Trong mười sáu nguyên tử ở hình giữa có bốn nguyên tử nặng.
:::

## Một trăm nguyên tử, cộng lại {#sec:iso-one-hundred}

Trung bình là tổng của tất cả, chia cho số lượng của chúng. Vậy hãy lấy một trăm nguyên tử, như trong @fig:iso-hundred-atoms, và cộng khối lượng của chúng lại.

::: figure fig:iso-hundred-atoms {fig=s13-04-hundred-atoms width=1}
Một trăm nguyên tử chlorine, chia thành hai đống rồi cộng lại. Mọi khối lượng đều tính theo u.
:::

76 nguyên tử nhẹ có tất cả 2657,7 u. 24 nguyên tử nặng có 887,3 u. Tổng là 3545,0 u cho một trăm nguyên tử, vậy là 35,45 u cho một nguyên tử.

Nó đây rồi, con số trên tường. Đó là khối lượng của một nguyên tử *tính trung bình*.

Nhiều người lại tính một thứ khác. Họ lấy hai khối lượng, 34,97 và 36,97, cộng lại rồi chia cho 2. Như thế được 35,97. Cách ấy đúng nếu hai đồng vị có tỉ lệ bằng nhau. Nhưng số nguyên tử nhẹ nhiều gấp ba lần, và nguyên tử nào cũng có một phiếu. @fig:iso-plain-or-weighted đặt hai kết quả trên cùng một đường thẳng.

::: figure fig:iso-plain-or-weighted {fig=s13-04-plain-or-weighted width=1}
Hai trung bình của cùng hai khối lượng. Chỉ trung bình có trọng số là khớp với con số trên tường.
:::

Một trung bình trong đó mỗi giá trị được tính theo tỉ lệ của nó gọi là *trung bình có trọng số*. Chúng tôi phát biểu nó một lần bằng lời và một lần bằng công thức.

::: law law:iso-weighted-mean (Khối lượng trung bình của các nguyên tử một nguyên tố) {evidence=lab:iso-beans}
Nhân khối lượng của mỗi đồng vị với tỉ lệ của nó, rồi cộng mọi tích lại. Tổng ấy là khối lượng trung bình của một nguyên tử.

Viết thành công thức, với các khối lượng $m_1$, $m_2$, v.v. và các tỉ lệ $x_1$, $x_2$, v.v. viết dưới dạng số thập phân:
$$ \overline{m} = x_1 m_1 + x_2 m_2 + x_3 m_3 + \dots $$ {#eq:iso-weighted-mean}
Các tỉ lệ cộng lại được 1.
:::

::: lean law:iso-weighted-mean
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng trung bình này lúc nào cũng nằm giữa đồng vị nhẹ nhất và đồng vị nặng nhất. Nó kiểm tra với số đồng vị bất kì, khi đồng vị nào cũng có một tỉ lệ nào đó và các khối lượng không bằng nhau hết cả.
:::

Gạch ngang trên chữ $m$ có nghĩa là "trung bình". Ở đây tỉ lệ 75,80 phần trăm được viết là 0,7580.

::: example ex:iso-chlorine (Con số trên tường của chlorine)
Chlorine có hai đồng vị: 34,969 u với 75,80 phần trăm và 36,966 u với 24,20 phần trăm. Theo @eq:iso-weighted-mean
$$ \overline{m} = \qty{0.7580}{} \times \qty{34.969}{u} + \qty{0.2420}{} \times \qty{36.966}{u} = \qty{26.507}{u} + \qty{8.946}{u} = \qty{35.45}{u}. $$

*Có khớp không?* Trung bình phải nằm giữa 34,97 và 36,97, và gần đồng vị có tỉ lệ lớn hơn. Cả hai điều đều đúng.
:::

::: example ex:iso-neon (Ba đồng vị)
Neon có 19,992 u với 90,48 phần trăm, 20,994 u với 0,27 phần trăm và 21,991 u với 9,25 phần trăm. Lần này có ba tích:
$$ \overline{m} = \qty{0.9048}{} \times \qty{19.992}{u} + \qty{0.0027}{} \times \qty{20.994}{u} + \qty{0.0925}{} \times \qty{21.991}{u} = \qty{20.18}{u}. $$
Bảng trên tường ghi 20,180. Đồng vị ở giữa chỉ góp thêm 0,057 u. Nếu bạn quên nó, các tỉ lệ không còn cộng lại được 1.
:::

## Chỗ mà cái thanh nằm ngang {#sec:iso-seesaw}

Bạn cũng có thể thấy trung bình mà không cần làm phép cộng. Trong @fig:iso-seesaw-of-chlorine, một cái thanh nhẹ mang một thang khối lượng. 76 nguyên tử nhẹ nằm ở 34,97 và 24 nguyên tử nặng nằm ở 36,97. Phải đặt chân đỡ ở đâu để thanh nằm ngang?

::: figure fig:iso-seesaw-of-chlorine {fig=s13-04-seesaw-of-chlorine width=1}
Hai đống trên một cái thanh. Mỗi ô vuông nhỏ là một nguyên tử. Thanh nằm ngang khi chân đỡ đứng ở chỗ trung bình.
:::

Giống như hai đứa trẻ trên cái bập bênh. Đứa nhẹ hơn ngồi xa ra ngoài hơn. Ở đây chân đỡ cách đống lớn 0,48 u và cách đống nhỏ 1,52 u. Đống nhỏ có cánh tay dài hơn. Trên thanh này nguyên tử nào cũng tính là một, dù nhẹ hay nặng. Khối lượng của nó là chỗ đứng của nó trên thang, chứ không phải sức kéo của nó.

Vậy bạn có thể đặt trung bình lên đường thẳng trước khi tính. Nó nằm *giữa* các đồng vị, và nó nằm *gần đống có nhiều nguyên tử hơn*. Trong @fig:iso-weights-on-a-bar các tỉ lệ thay đổi, và chân đỡ dịch theo.

::: figure fig:iso-weights-on-a-bar {fig=s13-04-weights-on-a-bar width=1 interactive=weights-on-a-bar}
Ba hỗn hợp của cùng hai đồng vị. Trong một trăm nguyên tử có mười, năm mươi và chín mươi nguyên tử nặng.
:::

@fig:iso-mean-between-ends cho thấy sáu nguyên tố trong thiên nhiên. Hãy tìm lá cờ trong mỗi hàng. Nó không bao giờ đứng ở ngoài, và nó đứng gần cái đĩa to hơn.

::: figure fig:iso-mean-between-ends {fig=s13-04-mean-between-ends width=1}
Các đồng vị của sáu nguyên tố. Đĩa to hơn nghĩa là tỉ lệ lớn hơn, và lá cờ là trung bình.
:::

## Điều cái bảng trên tường nói, gọn trong một từ {#sec:iso-relative-atomic-mass}

::: definition def:iso-relative-atomic-mass (Nguyên tử khối) {lean="none: tên gọi của một trung bình đã chia cho một đơn vị"}
**Nguyên tử khối** của một nguyên tố là khối lượng trung bình của các nguyên tử của nó, chia cho 1 u. Đó là một con số không có đơn vị.
:::

Với chlorine, khối lượng trung bình là 35,45 u, còn nguyên tử khối là 35,45. Trong tiếng Anh nó có tên là "relative atomic mass", và từ "relative" nghĩa là "so với": con số cho biết nguyên tử trung bình nặng gấp bao nhiêu lần một phần mười hai nguyên tử carbon-12. Bảng trên tường in con số này, nên ở đó bạn không thấy đơn vị nào.

::: misconception mis:iso-each-atom (Con số trên tường có phải là khối lượng của từng nguyên tử không?)
*"Một nguyên tử chlorine có khối lượng 35,45 u."* Không nguyên tử nào có khối lượng ấy, như @fig:iso-misconception-each-atom cho thấy. Con số thuộc về một đám đông. Giả sử các gia đình trên phố nhà bạn trung bình có 1,6 đứa con. Bạn sẽ không gặp sáu phần mười đứa trẻ.

Nhưng với một đám đông thì con số ấy đúng, như @sec:iso-one-hundred đã cho thấy. Một nhúm muối ăn có nhiều nguyên tử chlorine đến mức khối lượng của chúng cộng lại y như thể nguyên tử nào cũng có 35,45 u.
:::

::: figure fig:iso-misconception-each-atom {fig=s13-04-misconception-each-atom width=1}
Hai mươi nguyên tử chlorine, một lần sai và một lần đúng. Với 5 nguyên tử nặng trong 20, trung bình là 35,47, gần 35,45.
:::

Ở đây bromine (brom) giăng một cái bẫy. Bảng trên tường ghi 79,90. Số ấy gần bằng 80, nên nó trông như khối lượng của bromine-80. @fig:iso-bromine-trap cho thấy có gì ở đó: không hề có bromine-80, mà có 79 và 81 với tỉ lệ gần bằng nhau.

::: figure fig:iso-bromine-trap {fig=s13-04-bromine-trap width=1}
Phổ khối lượng của bromine, với từng nguyên tử riêng. Trung bình rơi vào khoảng trống.
:::

::: pitfall pit:iso-share-of-atoms (Tỉ lệ của cái gì?)
Tỉ lệ của một đồng vị đếm nguyên tử. Nó không phải là phần khối lượng. Trong 100 g chlorine không có 75,8 g chlorine-35, mà chỉ có 74,8 g. Các nguyên tử nặng góp nhiều khối lượng hơn một chút so với số lượng của chúng. Chỗ chênh lệch nhỏ với chlorine và lớn với hydrogen, vì ở đó một đồng vị có khối lượng gấp đôi đồng vị kia.
:::

::: check chk:the-mean-with-weights
1. Hãy trở lại với dự đoán của bạn về cái túi có 75 hạt đậu 35 mg và 25 hạt đậu 37 mg. Tính trung bình.
2. Chân đỡ đứng ở đâu trên thanh nếu hai đồng vị có tỉ lệ bằng nhau?
3. Một nguyên tố có hai đồng vị 10,0 u và 11,0 u, và khối lượng trung bình là 10,8 u. Đồng vị nào có tỉ lệ lớn hơn? Hãy nói mà không cần tính.
:::
