---
title: Quả cầu hay tấm phẳng
source: content/B1-biochemistry/11-lipids-and-membranes/02-ball-or-sheet.md
source_hash: db90a632
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cho thật nhiều phân tử có một đầu và một đuôi vào nước. Các đuôi tụ lại, các đầu ở phía ngoài. Có nhiều cách làm được như vậy. Xà phòng tạo thành những quả cầu nhỏ. Lipid của lòng đỏ trứng tạo thành những tấm phẳng. Cái gì quyết định? Đó là hình dạng của phân tử.

## Con số quyết định {#sec:lip-packing}

Chỉ cần ba số đo của một phân tử. Đầu che một diện tích $a$ trên bề mặt. Các đuôi chiếm một thể tích $v$. Và một đuôi không thể dài hơn $l$, chiều dài của nó khi duỗi thẳng.

Hãy nghĩ đến một quả cầu có $N$ phân tử. Các đuôi lấp đầy nó, nên $\tfrac{4}{3}\pi r^3 = N v$. Các đầu phủ kín nó, nên $4 \pi r^2 = N a$. Chia đẳng thức thứ nhất cho đẳng thức thứ hai:

$$ \frac{r}{3} = \frac{v}{a}, \qquad\text{nên}\qquad r = \frac{3v}{a} . $$

Giữa quả cầu không rỗng. Phải có đuôi nào đó vươn tới tâm, nên $r$ không thể lớn hơn $l$. Từ đó $v/(a\,l) \le 1/3$. Cũng cách đếm ấy, với một cái que dài ta được $r = 2v/a$ và ranh giới $1/2$, còn với một lớp phẳng ta được độ dày $v/a$ và ranh giới 1.

::: law law:lip-packing (Số xếp) {lean="none: đếm bằng thể tích và diện tích; diện tích của đầu không phải một độ dài cố định"}
Với một phân tử có các đuôi chiếm thể tích $v$, chiều dài duỗi thẳng $l$ và diện tích $a$ cho mỗi đầu, hãy lập con số
$$ p = \frac{v}{a\,l} . $$ {#eq:lip-packing}
Khi $p$ không quá 1/3, các phân tử có thể tạo thành quả cầu. Từ 1/3 đến 1/2 chúng tạo thành que, từ 1/2 đến 1 chúng tạo thành tấm phẳng, và trên 1 thì lớp phân tử cong theo chiều ngược lại, với các đầu ở bên trong.
:::

Nói bằng lời: $p$ so sánh một phân tử với một chiếc hộp. Nắp hộp là đầu, và hộp sâu bằng chiều dài của đuôi. Một hình nón chiếm một phần ba chiếc hộp, và nhiều hình nón đứng cạnh nhau khép thành quả cầu. Một phân tử chiếm hơn nửa chiếc hộp thì tạo thành tấm phẳng (@fig:lip-cone).

::: figure fig:lip-cone {fig=b1-11-cone-and-cylinder width=1}
Hai hình dạng và phần chúng chiếm. Hình nón có đầu rộng và một đuôi mảnh, và nhiều hình nón khép thành quả cầu. Hình gần như một hình trụ có hai đuôi dưới một đầu, và nó tạo thành tấm phẳng. Hai chiếc hộp cho thấy con số $p$.
:::

Với các đuôi, ta cần $v$ và $l$. Cho một mạch có $n$ nguyên tử carbon, các giá trị trong bảng, tính bằng nanômét, là [@nagy2022]:

$$ v = \qty{0.0274}{} + \qty{0.0269}{}\,n, \qquad l = \qty{0.15}{} + \qty{0.1265}{}\,n . $$ {#eq:lip-tail-size}

Một nanômét là 10 Å, và trong chương này ta dùng nm.

::: example ex:lip-shape (Một đuôi hay hai đuôi)
**Phân tử nào tạo thành quả cầu: một phân tử kiểu xà phòng có một đuôi 12 nguyên tử carbon, hay một phospholipid có hai đuôi 16 nguyên tử?** *Hãy lấy 0,60 nm² cho đầu của phân tử thứ nhất và 0,65 nm² cho đầu của phân tử thứ hai [@bionumbersarea2026]. Số 0,60 là do chúng tôi chọn, và ta sẽ thử lại nó ở dưới.*

*Một đuôi.* $v = 0{,}0274 + 0{,}0269 \times 12 = 0{,}350$ nm³ và $l = 0{,}15 + 0{,}1265 \times 12 = 1{,}67$ nm. Vậy $p = 0{,}350/(0{,}60 \times 1{,}67) = 0{,}35$, sát ranh giới của quả cầu.

*Hai đuôi.* $v = 2 \times (0{,}0274 + 0{,}0269 \times 16) = 0{,}916$ nm³ và $l = 2{,}17$ nm. Vậy $p = 0{,}916/(0{,}65 \times 2{,}17) = 0{,}65$. Đó là một tấm phẳng.

*Quả cầu có bao nhiêu phân tử?* Một quả cầu bán kính $l$ đủ chỗ cho $\tfrac{4}{3}\pi \times 1{,}67^3/0{,}350 = 56$ đuôi. Bề mặt của nó đủ chỗ cho $4\pi \times 1{,}67^2/0{,}60 = 58$ đầu. Hai con số khớp nhau, vậy số 0,60 của ta không tệ.

*So với tự nhiên.* Một phân tử loại này, có 12 nguyên tử carbon và một đầu sulfate, đã được nhiều nhóm đếm. Họ thấy 54 đến 74 phân tử trong một quả cầu [@hamley2024].
:::

Bây giờ là một điều bất ngờ. Hãy cho đuôi dài ra: $v$ tăng, nhưng $l$ cũng tăng. Từ 8 đến 18 nguyên tử carbon, thương số $v/l$ chỉ nằm giữa 0,209 và 0,211 nm². Vậy độ dài triệt tiêu! Còn lại là một quy tắc bạn có thể nhớ trong đầu:

$$ p \approx \frac{\qty{0.21}{nm^2} \times \text{số đuôi}}{a} . $$

::: figure fig:lip-slide {fig=b1-11-slide-the-tail interactive=slide-the-tail width=1}
Con số $p$ cho một đuôi và cho hai đuôi, theo diện tích của đầu. Bốn vùng là quả cầu, que, tấm phẳng và cong ngược. Trên màn hình, bạn chọn số đuôi, độ dài của đuôi và cái đầu. Hãy thử ra khỏi vùng "tấm phẳng" mà chỉ thay đổi độ dài.
:::

Đuôi thứ hai làm $p$ gấp đôi, và đó là lí do tế bào dùng lipid có hai đuôi. Đầu nhỏ cũng làm $p$ lớn hơn. Độ dài thì làm việc khác: nó quyết định tấm màng dày bao nhiêu.

## Đếm tấm màng {#sec:lip-count}

::: definition def:lip-bilayer (Lớp kép lipid) {lean="none: một định nghĩa"}
Một **lớp kép lipid** là một tấm gồm hai lớp phân tử lipid trong nước. Các đuôi của hai lớp gặp nhau ở giữa, còn các đầu quay về phía nước ở cả hai bên.
:::

::: figure fig:lip-ball-sheet {fig=b1-11-ball-and-sheet-cut width=1}
Một quả cầu gồm 56 phân tử một đuôi và một mảnh của tấm phẳng, cả hai được cắt ra và vẽ cùng một tỉ lệ. Trong hình không có chỗ nào rỗng: các đuôi lấp đầy phần giữa.
:::

Nó dày bao nhiêu? Trong một lớp phẳng, mỗi phân tử có diện tích $a$ và lấp chỗ ấy bằng thể tích $v$ của các đuôi, nên phần đuôi dày $v/a = 0{,}916/0{,}65 = 1{,}41$ nm. Hai lớp có 2,8 nm dầu. Giá trị đo được là khoảng 3 nm cho phần như dầu và khoảng 4 nm cho cả màng [@bionumbersthickness2026]. Ta đã dùng một thể tích và một diện tích, và được một độ dày khớp với số đo.

Hãy nhìn lại lần nữa. Đuôi duỗi thẳng dài 2,17 nm, còn trong tấm màng nó chỉ có 1,41 nm. Đó là 0,65 phần, và lại chính là $p$. Vậy các đuôi trong tấm màng không duỗi thẳng. Chúng nhàu lại, và @sec:lip-flow sẽ dùng đến điều này.

::: example ex:lip-count (Một vi khuẩn có bao nhiêu lipid?)
**Bao nhiêu?** *Hãy lấy vi khuẩn mẫu của Chương 1, rộng 1 µm và dài 2 µm, hai đầu tròn. Mỗi đầu lipid che 0,65 nm².*

*Diện tích.* Phần giữa là một cái ống có $\pi \times 1 \times 1 = 3{,}14$ µm². Hai đầu tròn ghép lại thành một quả cầu có $\pi \times 1^2 = 3{,}14$ µm². Cộng lại là 6,28 µm², và cả hai lớp có 12,6 µm².

*Đếm.* Một µm² là $10^6$ nm². Vậy $12{,}6 \times 10^6/0{,}65 = 1{,}9 \times 10^7$. Đó là 19 triệu phân tử.

*Một cách khác.* Khối lượng khô của vi khuẩn mẫu là 0,30 pg, và một phần mười trong đó là lipid, tức 0,030 pg. Với khoảng 760 g/mol, ta có $0{,}030 \times 10^{-12}/760 \times 6{,}022 \times 10^{23} = 2{,}4 \times 10^7$, tức 24 triệu. Hai con số gần nhau đến mức mà những ước tính như vậy có thể đạt được.

*Ta đã bỏ qua điều gì?* Protein chiếm khoảng một nửa diện tích của một màng thật [@bionumberslipids2026]. Khi ấy một nửa số lipid của ta không có chỗ trong tấm này. Và một số vi khuẩn có thêm một tấm thứ hai bọc quanh tấm thứ nhất. Sai sót thứ nhất làm con số nhỏ đi, sai sót kia làm nó lớn lên.
:::

::: example ex:lip-red-cell (Cái bàn của Gorter và Grendel)
**Lớp da của các hồng cầu trong một mililít máu rộng bao nhiêu?** *Mỗi microlít có khoảng 5 triệu tế bào, và mỗi tế bào có khoảng 136 µm² bề mặt [@wikipediaredcell2026].*

Một mililít có $5 \times 10^9$ tế bào. Lớp da của chúng có $5 \times 10^9 \times 136 \times 10^{-12} = 0{,}68$ m². Một lớp mỏng chỉ dày một phân tử, làm từ toàn bộ lipid của chúng, sẽ có diện tích gấp đôi, tức 1,36 m². Đó là mặt một cái bàn làm việc, từ một mililít.

*Điểm hay của thí nghiệm.* Không ai phải biết kích thước của một phân tử. Lấy một diện tích chia cho một diện tích khác, ta được một con số không có đơn vị, và con số ấy là số lớp.
:::

## Vì sao nó không có mép {#sec:lip-edge}

Cái gì giữ tấm màng lại? Bây giờ bạn tính được. Hãy kéo một phospholipid ra khỏi màng, vào trong nước. Các đuôi của nó nằm sát nhau như một sợi to, có tiết diện 0,42 nm² và dài 2,17 nm. Mặt bên của sợi này khoảng 5 nm². Trong nước, mỗi nm² bề mặt như dầu tốn khoảng 10 kJ/mol (Chương 2). Vậy cái giá là khoảng 50 kJ/mol, tức 20 lần $RT$. Phần phân tử ở ngoài nước vào cỡ $\mathrm{e}^{-20}$, khoảng hai trên một nghìn triệu. Không liên kết nào giữ phân tử ấy. *Nước không cho nó ra.*

Cũng phải trả cái giá ấy ở một cái mép, vì ở đó đuôi của hàng cuối chạm vào nước. Làm sao một tấm màng bỏ được mép của mình? Nó có thể khép lại thành một quả cầu (@fig:lip-edge).

::: figure fig:lip-edge {fig=b1-11-why-the-edge-closes width=1}
Một mảnh phẳng có mép, một cái chén và một quả cầu đã khép kín. Mép có màu đỏ ở chỗ các đuôi chạm nước. Nó ngắn dần khi tấm màng cong lại, và ở quả cầu thì nó không còn nữa. Trong quả cầu có nước. Đây là một tấm màng bọc quanh, không phải quả cầu nhỏ chỉ có một lớp.
:::

::: remark rem:lip-size (Vì sao một tấm lớn phải khép lại)
Một miếng tròn bán kính $R$ có mép dài $2 \pi R$, nên cái giá của mép tăng theo kích thước. Uốn cong cũng tốn. Mỗi mảnh nhỏ của quả cầu tốn một phần tỉ lệ với $1/r^2$, và diện tích là $4\pi r^2$. Hai thứ triệt tiêu, nên uốn một quả cầu lớn cũng tốn bằng uốn một quả cầu nhỏ. Vậy một miếng nhỏ có thể cứ phẳng, còn từ một cỡ nào đó trở lên thì khép lại có lợi hơn. Quả cầu có cùng diện tích với miếng tròn khi $4 \pi r^2 = \pi R^2$, tức $r = R/2$.
:::

Đây là điều mà một bức tường gạch không làm được. Hãy chọc một lỗ trên tấm màng: lỗ ấy có mép. Tấm màng khép nó lại, cũng vì lí do trên và chẳng cần ai giúp. Hãy kéo tấm màng ở hai phía cho đến khi phần cổ thật mảnh: cái cổ có thể khép lại, và ta có hai quả cầu. Một tế bào tách thành hai thì cần những protein thắt cái cổ ấy lại. Nó không cần ai khâu. Chỉ có kéo căng là nó chịu kém. Khi diện tích tăng quá vài phần trăm, nước tới được các đuôi, và tấm màng rách [@wikipediabilayer2026].

::: check chk:lip-ball-or-sheet
@fig:lip-ball-or-sheet có bốn phân tử, từ A đến D, bên cạnh mỗi phân tử là diện tích của đầu.

1. Hãy tính $p$ bằng quy tắc ngắn. Phân tử nào tạo thành quả cầu, và phân tử nào tạo thành tấm phẳng?
2. Phân tử nào có đầu nhỏ so với các đuôi của nó? Nó làm gì khi chỉ có một mình loại nó?
3. Người ta trộn phân tử A vào một tấm làm từ phân tử C, lúc đầu một ít, sau đó ngày càng nhiều. Cuối cùng tấm ấy ra sao?
:::

::: figure fig:lip-ball-or-sheet {fig=b1-11-check-ball-or-sheet width=1}
Cho @chk:lip-ball-or-sheet. Bốn phân tử vẽ bằng kí hiệu: số đuôi và diện tích của đầu.
:::
