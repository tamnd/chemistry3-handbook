---
title: Chất khí nuôi một nửa chúng ta
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/06-ammonia.md
source_hash: 85317be3
translator: agent:vi-2026-12
reviewed_by: ""
---

Cây cần nitơ, và không khí thì đầy nitơ. Nhưng cây không dùng được $\ce{N2}$. Phải có ai đó biến nó thành một hợp chất khác trước đã, và con đường ngắn nhất là
$$ \ce{N2(g) + 3H2(g) <=> 2NH3(g)}. $$ {#eq:far-ammonia}
Quanh năm 1900, nhiều nhà hoá học đã thử phản ứng này, và phần lớn chẳng thu được gì. Bây giờ ta có đủ công cụ để thấy điều gì đã cản đường họ.

## Lạnh thì đi xa {#sec:far-cold-far}

::: example ex:far-ammonia (Hằng số khi lạnh và khi nóng) {assume="constant-H-S"}
Với
$$ \ce{N2(g) + 3H2(g) <=> 2NH3(g)} $$
bảng số [@wagman1968] có $\Delta_\mathrm{f}H^\circ(\ce{NH3(g)}) = \qty{-46.11}{kJ/mol}$, $\Delta_\mathrm{f}G^\circ(\ce{NH3(g)}) = \qty{-16.45}{kJ/mol}$, và số không cho các đơn chất. Vậy
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.06 kJ/mol away -->
$$ \Delta H^\circ = \qty{-92.22}{kJ/mol}, \qquad \Delta G^\circ = \qty{-32.90}{kJ/mol}, $$
và ở 25 °C
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.06 kJ/mol away -->
$$ K = \mathrm{e}^{\qty{32.90}{}/\qty{2.479}{}} = \qty{5.8e5}{}. $$
Cho 450 °C, tức là 723 K, hãy dùng @eq:far-van-t-hoff. Hiệu của $1/T$ là $-1{,}971\times10^{-3}$ trên mỗi kelvin:
$$ \ln\frac{K_2}{\qty{5.8e5}{}} = -\frac{\qty{92220}{}}{\qty{8.314}{}} \times \qty{1.971e-3}{} = \qty{-21.86}{}, \qquad K_2 = \qty{1.9e-4}{}. $$
:::

Từ 25 °C đến 450 °C, hằng số giảm đi ba tỉ lần. Lí do vẫn là lí do quen thuộc. Phản ứng toả nhiệt, và bốn phân tử khí trở thành hai. Entropy của khí giảm, và càng nóng thì phần mất ấy càng nặng. Trong @fig:far-ammonia-zero bạn thấy cả hai phía. Ở gần 190 °C, $\Delta G^\circ$ đi qua số không, và $K$ bằng 1.

::: figure fig:far-ammonia-zero {fig=p2-05-ammonia-zero width=0.8}
$\Delta G^\circ$ cho hai mol ammonia, tính từ bảng, với cùng $\Delta H^\circ$ và $\Delta S^\circ$ ở mọi nhiệt độ. Lạnh thì có lợi cho ammonia, nóng thì có lợi cho hai đơn chất.
:::

Những con số này có nghĩa gì với khí trong một cái bình? Hãy tìm phần $y$ của các phân tử là ammonia ở lúc cuối.

::: derivation der:far-ammonia (Phần ammonia ở lúc cuối)
Lấy một phần nitơ và ba phần hydrogen, đúng như trong phương trình. Tỉ lệ ấy giữ nguyên, vì chúng phản ứng với nhau cũng theo tỉ lệ ấy. Nếu ammonia chiếm phần $y$ của khối khí thì phần còn lại, $1 - y$, gồm một phần tư là $\ce{N2}$ và ba phần tư là $\ce{H2}$. Ở áp suất chung $p$, tính bằng bar,
$$ K = \frac{(yp)^2}{\dfrac{(1-y)p}{4}\left(\dfrac{3(1-y)p}{4}\right)^3} = \frac{256}{27}\,\frac{y^2}{(1-y)^4\,p^2}. $$
Lấy căn bậc hai rồi sắp xếp lại:
$$ \frac{y}{(1-y)^2} = \qty{0.325}{}\,p\,\sqrt{K}. $$ {#eq:far-ammonia-part}
:::

::: lean der:far-ammonia
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng phần $y$ khớp với hằng số khi và chỉ khi nó khớp với @eq:far-ammonia-part, với con số chính xác $\sqrt{27}/16$ ở chỗ của 0,325. Nó cũng kiểm tra rằng vế trái của phương trình này tăng theo $y$. Vậy mỗi áp suất có nhiều nhất một giá trị $y$, và áp suất lớn hơn thì cho nhiều ammonia hơn. Lean coi các khí là lí tưởng, và nó không kiểm tra khí thật khác đến đâu.
:::

Đây là một phương trình bậc hai theo $y$. Ở 25 °C và 1 bar, vế phải là 247, và $y = 0{,}94$. Gần như toàn bộ khí sẽ thành ammonia. Ở 450 °C và 1 bar, vế phải là 0,0044, và $y$ là 0,4 phần trăm. Một nhà hoá học đun nóng hai khí này ở áp suất thường thì hầu như không thu được gì.

Con số 0,4 phần trăm đúng đến đâu? Năm 1923, Alfred Larson và Richard Dodge cho hai khí đi qua một chất xúc tác ở 450 °C cho đến khi không còn gì thay đổi, và họ đi đến đó từ cả hai phía [@larson1923]. Ở 10 atm, họ tìm được 2,04 phần trăm ammonia. Từ đó $K = 4{,}2\times10^{-5}$, *nhỏ hơn* số của ta khoảng bốn lần. Ở đây đường thẳng @eq:far-line quá đơn giản. Trên một quãng dài 425 độ, $\Delta H^\circ$ không giữ nguyên, vì nhiệt dung của ammonia khác với nhiệt dung của hai đơn chất. Nếu dùng nhiệt dung trong bảng thì giá trị tính được trở thành $3{,}6\times10^{-5}$, gần với phép đo. Từ đây trở đi, ta dùng các giá trị đo được. Bài thực hành trên giấy của chương này cũng làm việc với chúng. @fig:far-ammonia-share đặt ba bình cạnh nhau. Trong bình lạnh, gần như tất cả là ammonia, còn trong bình nóng thì hầu như không có. Bình thứ ba nóng bằng bình thứ hai, nhưng chịu áp suất 200 bar. Hãy nhớ lấy nó.

::: figure fig:far-ammonia-share {fig=p2-05-ammonia-share width=1}
Năm trăm phân tử lấy từ một bình đã yên, xếp theo loại, ammonia được tô màu. (a) Tính từ bảng. (b), (c) Tính với hằng số đo được ở 10 atm năm 1923.
:::

## Nóng thì đi nhanh {#sec:far-warm-fast}

Lạnh thì được nhiều ammonia nhất. Vậy sao không cứ để lạnh? Vì ở nhiệt độ phòng chẳng có gì xảy ra. Bạn có thể để nitơ và hydrogen cạnh nhau suốt một đời người. Liên kết trong $\ce{N2}$ là một trong những liên kết bền nhất, và Chương 6 cho thấy một ngọn đồi như thế làm phản ứng chậm đi ra sao. Đi xa đến đâu và đi nhanh đến đâu là hai câu hỏi khác nhau, và ở đây chúng kéo về hai phía ngược nhau.

Fritz Haber kể lại chuyện này trong bài giảng nhận giải Nobel [@haber1920]. Ở gần 1000 °C, với chất xúc tác là sắt, nhóm của ông thu được cùng một lượng ammonia từ cả hai phía. Lượng ấy nằm giữa 1/200 và 1/80 của một phần trăm. Nếu ta kéo dài đường thẳng của Larson và Dodge đến nhiệt độ đó thì @eq:far-ammonia-part cho khoảng 1/190 phần trăm. Ở áp suất thường, người ta phải làm việc dưới khoảng 300 °C, mà ở đó không chất xúc tác nào đủ nhanh. Năm 1905, ông cho rằng làm tiếp cũng vô ích.

@fig:far-far-against-fast chỉ ra lối thoát. Có ba cách, và cách nào cũng dựa vào chương này.

::: figure fig:far-far-against-fast {fig=p2-05-far-against-fast width=1}
Phần ammonia ở lúc cuối, cho một phần nitơ và ba phần hydrogen. Các dải xám đánh dấu vùng mà một chất xúc tác đủ nhanh: sắt ở gần 1000 °C trong những lần thử đầu tiên, osmium và uranium giữa 500 °C và 600 °C [@haber1920]. Các đường cong được tính từ đường thẳng đi qua những hằng số đo ở 10 atm [@larson1923].
:::

**Nén.** Bốn phân tử trở thành hai, nên áp suất giúp ta. Trong @eq:far-ammonia-part, $p$ là một thừa số. Ở 450 °C, 0,2 phần trăm khi 1 bar trở thành 24 phần trăm khi 200 bar. Haber chọn 200 atm vì máy nén của ông không làm được hơn thế. @fig:far-ammonia-yield là bản đồ của mọi lựa chọn.

::: figure fig:far-ammonia-yield {fig=p2-05-ammonia-yield width=1 interactive=ammonia-yield}
Phần trăm ammonia ở lúc cuối, vẽ như độ cao trên bản đồ. Áp suất cao và nhiệt độ thấp dẫn lên dốc. Thanh màu cam là lựa chọn của những nhà máy đầu tiên, 200 bar và 500 °C đến 600 °C. Bản đồ coi các khí là lí tưởng. Ở 100 bar, giá trị đo được cao hơn khoảng một điểm phần trăm, và khoảng cách này lớn dần theo áp suất.
:::

**Tìm chất xúc tác tốt hơn.** Nó không làm thay đổi lúc cuối, nhưng nhờ nó mà một nhiệt độ thấp hơn cũng đủ nhanh. Osmium và uranium làm việc được giữa 500 °C và 600 °C. Về sau các nhà máy dùng sắt có thêm vài chất phụ, và ngày nay sắt vẫn được dùng.

**Lấy sản phẩm ra và cho phần còn lại đi thêm một vòng.** Mỗi lần khí đi qua chất xúc tác, Haber được chừng 5 phần trăm. Nghe thật ít. Nhưng khi làm lạnh, ammonia hoá lỏng sớm hơn hai khí kia rất nhiều. Vì thế có thể rút nó ra, còn nitơ và hydrogen quay lại từ đầu. Cuối cùng gần như toàn bộ khí được dùng hết, dù không lần nào phản ứng đi xa. @fig:far-haber-loop đi theo khối khí một vòng.

::: figure fig:far-haber-loop {fig=p2-05-haber-loop width=1}
Khí đi vòng tròn. Chỉ có ammonia rời khỏi đó, ở thể lỏng, và nitơ cùng hydrogen mới vào thay chỗ nó. Một nhà máy thời nay chạy vòng này ở 138 bar đến 345 bar và làm lạnh đến 0 °C để lấy ammonia ra [@epa1995].
:::

Tất cả những việc này diễn ra trong thép dày, sau những bức tường. Hydrogen ở 200 bar mà rò ra thì cháy, còn ammonia thì độc. Đây không phải là phản ứng cho một xưởng nhỏ.

## Nó dùng để làm gì {#sec:far-what-for}

Khoảng ba phần tư lượng ammonia trở thành phân bón [@epa1995, for the United States]. Vậy có bao nhiêu người sống nhờ nó? Điều này chỉ ước lượng được, vì không ai có thể cho lịch sử diễn ra hai lần. Người ta so sánh mùa màng khi có và khi không có phân bón ấy. Một nghiên cứu như thế thấy rằng vào năm 2008, khoảng 48 trong 100 người được nuôi sống nhờ nó, và các ước lượng khác nằm giữa 40 và 50 [@ritchie2017]. @fig:far-fed-by-ammonia vẽ họ thành từng người.

::: figure fig:far-fed-by-ammonia {fig=p2-05-fed-by-ammonia width=0.8}
Một trăm người của năm 2008. Những người được tô màu sống nhờ nitơ từ phản ứng này, theo ước lượng trong [@ritchie2017].
:::

Nếu bạn ăn những thứ mà phần đông mọi người ăn thì một phần đáng kể nitơ trong cơ bắp của bạn đã từng đi qua một chất xúc tác nóng. Haber được trao giải Nobel vì phản ứng này. Ông cũng chính là người tổ chức các cuộc tấn công bằng khí độc của quân đội Đức trong Chiến tranh thế giới thứ nhất [@nobel1918]. Hiểu biết về vật chất không tự chọn xem nó được dùng vào việc gì. Những người nắm nó trong tay thì có.

::: check chk:ammonia
1. Tại sao nhiệt độ thấp hơn thì ở lúc cuối được nhiều ammonia hơn, và tại sao các nhà máy không chạy ở 100 °C?
2. Dùng @eq:far-ammonia-part với $\sqrt{K} = 0{,}0038$ cho 500 °C. Ở 200 bar, phần nào của khối khí là ammonia?
3. Khí trong vòng có lẫn một ít argon từ không khí. Chuyện gì xảy ra với argon, nếu không ai xả bớt khí ra ngoài?
:::
