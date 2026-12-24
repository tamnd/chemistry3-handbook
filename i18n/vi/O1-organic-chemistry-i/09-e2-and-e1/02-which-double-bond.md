---
title: Liên kết đôi nào?
source: content/O1-organic-chemistry-i/09-e2-and-e1/02-which-double-bond.md
source_hash: 5f725096
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là câu trả lời cho câu hỏi ở trang mở đầu. 2-Bromo-2-methylbutane có hai nguyên tử hydrogen bên trong và sáu nguyên tử bên ngoài. Theo may rủi, một phần tư lượng alkene sẽ đến từ các nguyên tử bên trong. Ở London, phần đo được là 71% [@dhar1948tertiary], như @fig:eli-chance cho thấy. Hai nguyên tử hydrogen bên trong cho nhiều alkene hơn gấp đôi sáu nguyên tử bên ngoài.

Bạn đã viết "ít hơn"? Đó là một ý hay. Các nguyên tử hydrogen bên ngoài nhiều hơn, và dễ với tới hơn. Vậy phải có điều gì đó chống lại số đếm, và nó phải mạnh.

::: figure fig:eli-chance {fig=o1-09-chance-against-measured width=1 interactive=alkene-counter}
Hai alkene từ 2-bromo-2-methylbutane ở 25 °C. Thanh thứ nhất là may rủi: 2 trong 8 nguyên tử hydrogen. Thanh thứ hai đo được với ethoxide (E2). Thanh thứ ba đo được khi không có base, và nó thuộc về Mục 9.4.
:::

## So sánh cho công bằng {#sec:eli-fair}

@fig:eli-chance so 71 với 25. Nhưng một nguyên tử hydrogen bên trong rời đi thường xuyên hơn một nguyên tử bên ngoài mấy lần? Câu hỏi này tốt hơn, vì nó cho bạn so sánh các phân tử có số nguyên tử hydrogen khác nhau.

::: derivation der:eli-preference-per-hydrogen {lean="none: một phép tính ngắn với hai tỉ số"}
**Độ ưu tiên tính cho mỗi hydrogen.** Gọi $n_\mathrm{in}$ là số nguyên tử hydrogen bên trong và $x_\mathrm{in}$ là phần alkene mà chúng cho. Với các nguyên tử bên ngoài, hãy viết $n_\mathrm{out}$ và $x_\mathrm{out}$. Mỗi nguyên tử hydrogen bên trong cho phần $x_\mathrm{in}/n_\mathrm{in}$, và mỗi nguyên tử bên ngoài cho $x_\mathrm{out}/n_\mathrm{out}$. Độ ưu tiên $q$ là phần này chia cho phần kia:

$$ q = \frac{x_\mathrm{in}/n_\mathrm{in}}{x_\mathrm{out}/n_\mathrm{out}} = \frac{x_\mathrm{in}}{x_\mathrm{out}}\cdot\frac{n_\mathrm{out}}{n_\mathrm{in}}. $$ {#eq:eli-preference}

Nếu chỉ có may rủi quyết định thì các phần đi theo số nguyên tử hydrogen, và $q = 1$.
:::

::: example ex:eli-per-hydrogen
**Bảy chọi một.** *Với ethoxide, 2-bromo-2-methylbutane cho 71,1% 2-methylbut-2-ene từ 2 nguyên tử hydrogen bên trong và 28,9% 2-methylbut-1-ene từ 6 nguyên tử bên ngoài. Độ ưu tiên lớn bao nhiêu? Tính cho mỗi nguyên tử hydrogen, hai ngọn đồi chênh nhau bao nhiêu?*

*Lời giải.* Theo @eq:eli-preference

$$ q = \frac{\qty{71.1}{}}{\qty{28.9}{}}\cdot\frac{6}{2} = \qty{2.46}{} \times 3 = \qty{7.4}{}. $$

Một nguyên tử hydrogen bên trong rời đi thường xuyên gấp 7,4 lần một nguyên tử bên ngoài. Ở 25 °C, thừa số này ứng với $2{,}48 \times \ln 7{,}4 = \qty{5.0}{kJ/mol}$ chênh nhau giữa hai ngọn đồi.

*Kiểm tra.* Đặt $q = 1$ vào công thức. Khi đó phần bên trong là $2/8 = 25$%, con số của may rủi. Với $q = 7{,}4$, nó là $2 \times 7{,}4/(2 \times 7{,}4 + 6) = 71$%, đúng như đo được.
:::

## Vì sao là nguyên tử bên trong? {#sec:eli-why-inner}

Lối bên trong có gì tốt hơn? Hãy so sánh hai alkene. 2-Methylbut-2-ene có ba nhóm carbon ở liên kết đôi, còn 2-methylbut-1-ene có hai. Càng nhiều nhóm ở liên kết đôi thì alkene càng bền. Bạn thấy được điều này qua nhiệt. Khi hydrogen cộng vào một alkene thì nhiệt toả ra, và alkene nào vốn đã nằm thấp hơn thì toả ít hơn. @fig:eli-branches-lower có các con số cho bốn alkene nhỏ. Chương 10 kể người ta đo chúng thế nào, và vì sao các nhóm lại giúp.

::: figure fig:eli-branches-lower {fig=o1-09-more-branches-lower width=1}
Bốn alkene có công thức $\ce{C4H8}$, và nhiệt toả ra khi mỗi chất nhận hydrogen [@linstrom2026]. Liên kết đôi càng có nhiều nhóm thì nhiệt còn lại để toả ra càng ít.
:::

Nhưng alkene nằm ở bên kia đèo, còn lựa chọn thì diễn ra trên đèo. Vậy vì sao alkene nằm thấp hơn lại có lợi? Hãy nhìn hai lối trong @fig:eli-two-hills. Trong giai đoạn E2, liên kết đôi đã tạo thành một nửa ở trên đèo. Điều gì giúp cả liên kết đôi thì cũng giúp một phần cho nửa liên kết đôi. Đó là ý của @mod:hil-hammond, và các con số khớp với nó. Hai alkene chênh nhau 6,4 kJ/mol, còn hai ngọn đồi chênh nhau 5,0 kJ/mol tính cho mỗi nguyên tử hydrogen.

::: figure fig:eli-two-hills {fig=o1-09-two-alkenes-two-hills width=1}
Hai lối từ một thung lũng, mỗi lối tính cho một nguyên tử hydrogen. Alkene thấp hơn có ngọn đèo thấp hơn, và phần lớn chỗ hơn của nó đã có ngay trên đèo.
:::

## Một quy tắc có tên {#sec:eli-rule}

Năm 1875 Alexander Zaitsev ở Kazan gom nhiều kết quả như thế vào một câu. Người đồng hương của ông là Alexander Popov đã nói một điều tương tự ba năm trước đó, nhưng quy tắc mang tên Zaitsev [@wikipediazaitsev2026].

::: definition def:eli-regioselectivity {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tính chọn lọc vị trí.** Một phản ứng có **tính chọn lọc vị trí** khi nó có thể xảy ra ở hai hay nhiều chỗ của một phân tử và ưu tiên một chỗ trong đó.
:::

::: model mod:eli-zaitsev (Zaitsev) {lean="none: một mô hình từ thí nghiệm"}
**Quy tắc Zaitsev** nói: khi một phản ứng tách có thể cho hai alkene, alkene chính có nhiều nhóm carbon hơn ở liên kết đôi. Quy tắc đúng với một base không lớn, và với một phân tử mà các nguyên tử hydrogen ở cả hai chỗ đều có thể đến đúng hình dạng cần thiết.
:::

Quy tắc này tốt đến đâu? Bảng tiếp theo có thêm hai bromide với ethoxide ở 25 °C [@dhar1948secondary].

| Bromide | Số hydrogen bên trong trên tổng số | Phần bên trong theo may rủi, % | Phần bên trong đo được, % | Độ ưu tiên $q$ |
|:-------------|:-------------|:-------------|:-------------|:-------------|
| 2-bromo-2-methylbutane | 2 trên 8 | 25 | 71 | 7,4 |
| 2-bromobutane | 2 trên 5 | 40 | 81 | 6,5 |
| 2-bromopentane | 2 trên 5 | 40 | 71 | 3,7 |

Lần nào lối bên trong cũng dẫn đầu. Nhưng nó không bao giờ có 100%, và độ ưu tiên không phải là một con số cố định. Các tác giả nói rằng một phần như thế có thể sai đến 3%. Vậy quy tắc cho bạn biết sản phẩm chính. Nó không nói rằng đó là sản phẩm duy nhất.

## Khi quy tắc đảo ngược {#sec:eli-large-base}

Quy tắc nói về một base không lớn. Còn một base lớn thì làm gì? Ion *tert*-butoxide mang ba nhóm methyl sát nguyên tử oxygen của nó. Nó phải đưa nguyên tử oxygen đến một nguyên tử hydrogen, mà giữa các nhánh của bromide thì ít chỗ. Các nguyên tử hydrogen bên ngoài đứng thoáng, như @fig:eli-large-base cho thấy.

::: figure fig:eli-large-base {fig=o1-09-a-large-base width=1}
2-Bromo-2,3-dimethylbutane với một base nhỏ và với một base lớn, mỗi nguyên tử vẽ to đúng bằng chỗ mà nó chiếm. Nguyên tử hydrogen mà base lấy có màu xanh lục. Ion nhỏ với tới nguyên tử bên trong. Ion lớn đến một nguyên tử bên ngoài dễ hơn.
:::

Với *tert*-butoxide, bromide này cho alkene bên ngoài nhiều gấp bốn lần alkene bên trong [@reusch2023e2]. Vậy sản phẩm chính là chất kia, và quy tắc sai.

Nhưng hãy công bằng với các con số nhỏ. Phân tử này có sáu nguyên tử hydrogen bên ngoài, ở hai nhóm methyl cạnh bromine, và một nguyên tử bên trong. Theo may rủi thì tỉ số sẽ là 6 chọi 1, còn thực tế là 4 chọi 1. Vậy $q = 6/4 = 1{,}5$. Tính cho một nguyên tử hydrogen, chỗ bên trong vẫn tốt hơn một chút. Base lớn đã lấy đi gần hết chỗ hơn ấy, và khi đó số đếm quyết định.

## Một liên kết không tạo thành được {#sec:eli-bridge}

Còn một giới hạn thứ hai, và nó cứng hơn. Trong bromide của @fig:eli-bridge, hai vòng chung nhau ba nguyên tử, và bromine đứng ở đầu cầu. Các láng giềng của nó có nguyên tử hydrogen. Đáng lẽ một base mạnh phải cho một alkene. Thế mà những cái cầu nhỏ như vậy không tạo liên kết đôi ở đầu cầu.

::: figure fig:eli-bridge {fig=o1-09-not-on-the-bridge width=1}
1-Bromobicyclo[2.2.1]heptane, một cái lồng có bảy nguyên tử carbon. Liên kết đôi ở đầu cầu cần ba nhóm nằm trong một mặt phẳng. Cái lồng giữ chúng trong hình một cái lều.
:::

Hãy nhìn nguyên tử carbon ở đầu cầu. Trong một alkene, mỗi nguyên tử carbon trong hai nguyên tử của liên kết đôi nằm cùng một mặt phẳng với ba láng giềng của nó. Cái lồng không cho phép điều đó. Nó kéo ba liên kết về một phía. Vậy liên kết đôi sẽ bị bẻ méo, và ngọn đèo cao quá mức. Julius Bredt viết ra điều này năm 1902 và một lần nữa năm 1924 cho các cầu nhỏ [@wikipediabredt2026].

Suốt một trăm năm quy tắc của ông đứng trong sách như một bức tường. Năm 2024 một nhóm ở California vẫn tạo ra được những alkene như thế, chỉ trong khoảnh khắc, và bắt chúng ngay bằng một bạn phản ứng [@mcdermott2024]. Quy tắc vẫn cho bạn biết nên chờ đợi điều gì: bạn sẽ không tìm thấy một alkene như thế làm sản phẩm trong bình.

::: misconception mis:eli-rule-is-law
"Theo quy tắc Zaitsev, sản phẩm là 2-methylbut-2-ene, vậy alkene kia không tạo thành." Một quy tắc gọi tên sản phẩm chính rất dễ bị đọc thành một định luật cấm phần còn lại. Nhưng ở dòng đầu của bảng, 29 trong 100 phân tử alkene đã đi lối kia. Một base lớn làm cho alkene "sai" thành chất chính, còn một cái lồng thì cấm alkene "đúng". Hãy nói ra phần và các điều kiện, đừng chỉ nói tên quy tắc (@sec:eli-rule).
:::

::: check chk:eli-main-alkene
1. @fig:eli-check-main có bốn bromide với một base nhỏ và mạnh. Trong mỗi trường hợp, alkene nào là chính?
2. Trong bốn chất, ở chất nào quy tắc không có gì để chọn?
3. Một bromide cho 60% alkene bên trong từ 2 nguyên tử hydrogen bên trong và 40% alkene bên ngoài từ 3 nguyên tử bên ngoài. Độ ưu tiên cho mỗi nguyên tử hydrogen bên trong là bao nhiêu?
4. Một bạn nói: "71% còn chưa đến ba phần tư, nên lối bên trong hầu như chẳng hơn gì." Bạn ấy đã quên đếm điều gì?
:::

::: figure fig:eli-check-main {fig=o1-09-check-main-alkene width=1}
Bốn bromide cho các câu tự kiểm tra.
:::
