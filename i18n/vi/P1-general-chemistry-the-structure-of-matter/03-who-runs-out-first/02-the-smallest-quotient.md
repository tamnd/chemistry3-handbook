---
title: Thương nhỏ nhất
source: content/P1-general-chemistry-the-structure-of-matter/03-who-runs-out-first/02-the-smallest-quotient.md
source_hash: fac31855
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có bảy lát bánh mì và hai lát phô mai. Bạn làm được bao nhiêu cái bánh kẹp?

Hai cái. Bánh mì đủ cho ba cái, nhưng làm xong hai cái thì hết phô mai, và còn thừa ba lát bánh mì. Bây giờ đặt bốn lát phô mai bên cạnh bảy lát bánh mì. Lần này bánh mì hết trước, sau ba cái. Cả hai lần, số lát bánh mì đều nhiều hơn số lát phô mai, như bạn thấy trong @fig:lim-sandwich-boxes. Nhiều hơn mà chẳng giúp được gì.

::: figure fig:lim-sandwich-boxes {fig=p1-03-sandwich-boxes width=1}
Cùng bảy lát bánh mì mà kết cục khác nhau. Bên trái, phô mai hết trước. Bên phải, bánh mì hết trước, dù có nhiều hơn.
:::

Bạn đã nghĩ thế nào trong đầu? Bạn không so 7 với 4. Bạn hỏi mỗi thứ cùng một câu: ngươi đủ cho bao nhiêu cái bánh? Bánh mì trả lời $7/2 = 3{,}5$, phô mai trả lời $4/1 = 4$. Câu trả lời nhỏ hơn quyết định lúc phải dừng tay.

Phân tử cũng theo phép đếm ấy. Hộp bên trái trong @fig:lim-ammonia-box có bốn phân tử nitrogen và sáu phân tử hydrogen. Phản ứng là $\ce{N2 + 3H2 -> 2NH3}$, và ở đây nó xảy ra nhiều lần nhất có thể. Nitrogen đủ cho $4/1 = 4$ lần. Hydrogen đủ cho $6/3 = 2$ lần. Vậy phản ứng xảy ra hai lần. Hydrogen có nhiều phân tử hơn, mà hydrogen lại hết.

::: figure fig:lim-ammonia-box {fig=p1-03-ammonia-box-before-after width=1}
Trước và sau, khi phản ứng đã xảy ra hai lần. Chỗ nitrogen còn lại không có gì để phản ứng cùng. Hãy đếm nguyên tử: hộp nào cũng có tám nitrogen và mười hai hydrogen.
:::

## Quy tắc

::: definition def:lim-limiting (Chất phản ứng hết) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chất phản ứng hết** là chất tham gia hết trước khi phản ứng đi đến hết mức có thể. Nó quyết định mỗi sản phẩm tạo thành được nhiều nhất bao nhiêu. Chất tham gia nào còn lại thì gọi là *dư*. Sách tiếng Anh gọi chất phản ứng hết là *limiting reactant* hoặc *limiting reagent*, nghĩa như nhau.
:::

Muốn tìm ra nó, bạn cần hai phép chia, y như với bánh mì và phô mai.

::: derivation der:lim-smallest-quotient (Thương nhỏ nhất chấm dứt phản ứng)
Mỗi lần xảy ra, phản ứng lấy $a$ phân tử A và $b$ phân tử B. Lúc đầu ta có lượng chất $n_\mathrm{A}$ và $n_\mathrm{B}$, tính bằng mol. Cho phản ứng xảy ra $x$ mol lần, nghĩa là $x \times 6{,}022\times10^{23}$ lần. Khi ấy đã dùng hết $a\,x$ chất A và $b\,x$ chất B, nên còn lại
<!-- chb:allow U003 a, b and x are counts here, and the registry has other quantities for the three letters -->
$$ n_\mathrm{A} - a\,x \quad\text{và}\quad n_\mathrm{B} - b\,x $$
<!-- chb:allow U003 a, b and x are counts here, and the registry has other quantities for the three letters -->
Không chất nào còn lại ít hơn số không được. Lượng thứ nhất chưa xuống dưới không chừng nào $x \le n_\mathrm{A}/a$, lượng thứ hai chừng nào $x \le n_\mathrm{B}/b$. Cả hai điều kiện phải cùng đúng. Vậy $x$ lớn nhất có thể là thương nhỏ hơn trong hai thương:
$$ x_\text{max} = \text{số nhỏ hơn trong hai số } \frac{n_\mathrm{A}}{a} \text{ và } \frac{n_\mathrm{B}}{b}. $$ {#eq:lim-smallest}
Với $x$ này, một trong hai chất vừa đúng bằng không. Đó là chất phản ứng hết. Khi có ba chất tham gia trở lên, mỗi chất có một thương, và thương nhỏ nhất chấm dứt phản ứng.
:::

::: lean der:lim-smallest-quotient
**Máy tính đã kiểm tra điều này.** Lean là một chương trình kiểm tra chứng minh, từng bước một. Nó đã xét số chất tham gia tuỳ ý, với hệ số tuỳ ý lớn hơn không. Nó đã kiểm tra rằng $x$ lớn nhất mà không đưa lượng chất nào xuống dưới không chính là thương nhỏ nhất, và với $x$ ấy thì ít nhất một chất tham gia đã dùng hết. Lean không nói rằng một phản ứng có thật sẽ đi xa đến thế.
:::

Thương là số lần phản ứng có thể xảy ra nếu chỉ tính riêng chất ấy. Cứ nói thành lời như vậy thì bạn chẳng bao giờ phải học thuộc quy tắc nào.

Có hai lời dặn đi kèm. Quy tắc nói phản ứng *có thể* đi xa đến đâu. Có những phản ứng dừng sớm hơn, và tập P2 cho biết vì sao. Quy tắc cũng không nói gì về chuyện phản ứng nhanh hay chậm.

## Trở lại với năm cốc

Bây giờ đến lượt những cái cốc. Soda có hệ số 3, acid có hệ số 1. Mỗi cốc có \qty{0.02381}{mol} soda, nên thương của soda là $0{,}02381/3 = 0{,}00794$ mol, tức \qty{7.94}{mmol}. Một milimol là một phần nghìn mol. Với acid, bạn lấy khối lượng chia cho 192,123 g/mol rồi chia cho 1. @fig:lim-quotient-bars vẽ cả hai thương cho từng cốc.

::: figure fig:lim-quotient-bars {fig=p1-03-quotient-bars width=1}
Lượng chất chia cho hệ số, tính bằng mmol, cho năm cốc. Trong mỗi cặp, thanh ngắn hơn được tô kín. Thanh ấy chấm dứt phản ứng.
:::

Hãy đọc hình từ trái sang phải. Ở cốc 1, 2 và 3, thanh của acid ngắn hơn. Ở cốc 4 và 5 thì đến lượt thanh của soda, và thanh ấy bằng nhau trong cả hai cốc. Vậy cốc 4 và cốc 5 phải cho cùng một lượng khí, và đúng là như thế.

| Cốc | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Citric acid, g | 0,50 | 1,00 | 1,50 | 2,00 | 3,00 |
| Thương nhỏ hơn, mmol | 2,60 | 5,20 | 7,81 | 7,94 | 7,94 |
| Chất hết trước | acid | acid | acid | soda | soda |
| $\ce{CO2}$, g | 0,344 | 0,687 | 1,031 | 1,048 | 1,048 |

Để có hàng cuối, lấy thương nhỏ hơn nhân ba, vì mỗi lần phản ứng cho ba phân tử khí, rồi nhân với 44,009 g/mol.

::: example ex:lim-soda-acid (Hai cốc có cùng lượng soda)
Cốc 2 có 2,00 g soda và 1,00 g acid. Hai thương là
$$ \frac{\qty{0.02381}{}}{3}\ \unit{mol} = \qty{0.00794}{mol} \text{ cho soda}, \qquad \frac{\qty{1.00}{}}{\qty{192.123}{}}\ \unit{mol} = \qty{0.00520}{mol} \text{ cho acid}. $$
Thương của acid nhỏ hơn, vậy acid hết trước. Khí có $3 \times 0{,}005205 = 0{,}015615$ mol, nặng $0{,}015615 \times 44{,}009 = 0{,}687$ g.

Cốc 5 có cùng lượng soda, và 3,00 g acid. Bây giờ acid có $3{,}00/192{,}123 = 0{,}0156$ mol, chừng gấp đôi thương của soda. Soda hết trước. Khí có $3 \times 0{,}007936 = 0{,}02381$ mol, nặng 1,048 g. Lượng acid gấp ba chỉ cho lượng khí gấp chừng một lần rưỡi.
:::

Giờ thì bạn phân xử được cuộc biểu quyết rồi. Cốc 1 lặng vì hết acid. Soda vẫn còn, nên thêm *acid* thì cốc sủi bọt trở lại. Cốc 5 lặng vì hết soda. Acid còn nằm chờ, nên thêm *soda* thì cốc sủi bọt trở lại. Hai cốc trông giống hệt nhau mà cần hai thứ bột khác nhau. Cốc đã lặng không có nghĩa là chẳng còn gì. Nó chỉ thiếu một thứ.

## Chỗ gấp khúc

Hãy vẽ hàng cuối của bảng theo khối lượng acid, như trong @fig:lim-bend. Bạn được hai đoạn thẳng gặp nhau. Trên đoạn dốc, thêm chút acid nào là thêm phần khí của chút ấy. Trên đoạn nằm ngang thì không còn soda cho acid nữa.

::: figure fig:lim-bend {fig=p1-03-bend-in-the-line width=0.86 interactive=limit-lab}
Khối lượng khí tính được cho 2,00 g soda. Các con số là của năm cốc. Chỗ gấp khúc ở 1,525 g acid, nơi hai thứ bột hết cùng một lúc.
:::

Con số ở chỗ gấp khúc bạn đã gặp rồi. Đó là 1,525 g của @ex:lim-acid-for-soda, lượng acid mà soda cần. Ở chỗ gấp khúc, hai thương bằng nhau và không còn dư gì. Vậy nhìn vào chỗ gấp khúc là đo được một phương trình. Giả sử bạn không biết phương trình, bạn vẫn tìm được tỉ lệ của hai thứ bột từ đồ thị. Bằng cách này, bạn có thể tìm ra công thức của một chất rắn chưa biết.

## Hai đường đến một đáp án

Có người thích hỏi câu khác: soda cần bao nhiêu acid? Với 2,00 g soda thì cần 1,525 g. Có ít hơn thì acid hết. Có nhiều hơn thì soda hết. @fig:lim-two-roads vẽ cả hai đường cho cốc 2.

::: figure fig:lim-two-roads {fig=p1-03-two-roads width=1}
Hai con đường từ cùng những khối lượng đến cùng một đáp án. Đường trên so sánh hai thương. Đường dưới so sánh lượng cần với lượng đang có.
:::

Thích đường nào thì đi đường ấy. Đường dưới ngắn khi có hai chất tham gia. Đường trên tiện hơn khi có từ ba chất. Kết quả nào quan trọng thì đi cả hai, vì lỗi ở đường này sẽ không lặp lại ở đường kia.

## Mười gam và mười gam

Trong phần dự đoán, 10 g oxide sắt gặp 10 g carbon monoxide. Khí này độc, và phản ứng diễn ra trong lò kín của nhà máy thép chứ không phải trên bàn. Trên giấy thì nó là một bài thử rất hay.

::: example ex:lim-blast-furnace (Oxide sắt và carbon monoxide)
Phương trình là $\ce{Fe2O3 + 3CO -> 2Fe + 3CO2}$. Lượng chất là
$$ n(\ce{Fe2O3}) = \frac{\qty{10.0}{g}}{\qty{159.687}{g/mol}} = \qty{0.0626}{mol}, \qquad n(\ce{CO}) = \frac{\qty{10.0}{g}}{\qty{28.010}{g/mol}} = \qty{0.357}{mol}. $$
Hai thương là $0{,}0626/1 = 0{,}0626$ mol và $0{,}357/3 = 0{,}119$ mol. Thương của oxide sắt nhỏ hơn, vậy oxide sắt hết trước, còn carbon monoxide dư.

Mỗi lần phản ứng cho hai nguyên tử sắt, vậy có $2 \times 0{,}06262 = 0{,}1252$ mol sắt, nặng $0{,}1252 \times 55{,}845 = 6{,}99$ g.
:::

Trong @fig:lim-furnace-count, bạn thấy hai đống được so sánh theo ba cách.

::: figure fig:lim-furnace-count {fig=p1-03-furnace-count width=1}
Oxide sắt và carbon monoxide, mỗi chất 10,0 g. Khối lượng bằng nhau. Tính bằng mol thì carbon monoxide nhiều gần gấp sáu. Chia cho hệ số rồi thì nó nhiều chừng gấp đôi. Chỉ cặp cuối trả lời được câu hỏi.
:::

Bạn đã viết rằng carbon monoxide hết trước, vì phương trình cần tới ba phân tử? Nghĩ thế là tốt, và đã đi được nửa đường. Số ba đúng là phải tính đến, nhưng phân tử carbon monoxide nhẹ, nên trong 10 g có rất nhiều. Bạn đã viết rằng không còn dư gì, vì 10 bằng 10? Vậy là bạn đã so sánh gam. Khối lượng không tự quyết định được, hệ số cũng không. Hãy nhìn vào thương.

::: check chk:the-smallest-quotient
1. Một xưởng có 11 bánh xe và 4 khung xe. Xưởng lắp được bao nhiêu xe đạp, và còn thừa gì? Bạn đã so sánh hai thương nào?
2. Trong $\ce{2H2 + O2 -> 2H2O}$ có \qty{4.0}{mol} hydrogen và \qty{3.0}{mol} oxygen. Chất nào là chất phản ứng hết? Tạo thành được bao nhiêu nước?
3. Trong $\ce{4Fe + 3O2 -> 2Fe2O3}$, mỗi chất có \qty{1.0}{mol}. Một bạn nói: "Oxygen có hệ số nhỏ hơn, nên nó hết trước." Có đúng không?
4. Cốc 2 đã lặng. Sau đó cho thêm 1,00 g citric acid vào. Có thể thoát ra thêm bao nhiêu khí?
5. Trong cốc 4 có \qty{0.0238}{mol} soda mà chỉ có \qty{0.0104}{mol} acid. Vì sao soda vẫn hết trước?
:::
