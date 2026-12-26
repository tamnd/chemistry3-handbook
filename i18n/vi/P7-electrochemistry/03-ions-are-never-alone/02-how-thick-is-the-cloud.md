---
title: Đám mây dày bao nhiêu?
source: content/P7-electrochemistry/03-ions-are-never-alone/02-how-thick-is-the-cloud.md
source_hash: 91e236fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Đám mây có điện tích −1, và ta biết nó mỏng nhất ở đâu: ở xa. Nhưng nó rộng một nanômét hay một mét? Hãy đoán trước đã, chỉ với cái thước $r_\mathrm{c}$.

## Đoán trên mặt sau phong bì {#sec:com-envelope}

Vẽ một quả cầu cỡ $L$ quanh ion. Với $n$ ion trong một mét khối, khoảng $nL^3$ ion nằm trong đó. Lực kéo trong đó cỡ $r_\mathrm{c}/L$ của $k_\mathrm{B}T$, và con xúc xắc lệch đi chừng ấy. Phần dư trong quả cầu là số ion nhân với độ lệch:
$$ nL^3 \cdot \frac{r_\mathrm{c}}{L} = n r_\mathrm{c} L^2. $$ {#eq:com-envelope}
Đám mây đã đủ khi phần dư này vào khoảng 1. Như vậy $L \approx 1/\sqrt{n r_\mathrm{c}}$. Với 0,010 mol/L và $n = 1{,}2\times10^{25}$ m⁻³, đó là 11 nm.

Bạn sẽ thấy số này lớn hơn thật 3,5 lần. Điều đó không quan trọng lắm. Hãy nhìn dạng của nó. Bề dày tỉ lệ với một chia cho *căn* của nồng độ, và ta chỉ dùng đúng hai sự thật: số ion tăng theo $L^3$, và lực kéo giảm theo $1/L$. Muối nhiều gấp bốn thì đám mây chỉ còn dày một nửa.

## Bốn bước đến độ dài {#sec:com-four-steps}

Bây giờ ta làm cẩn thận. Điện thế trung bình ở khoảng cách $r$ đến ion là $\varphi(r)$. Ta tìm đường cong này. @fig:com-path-of-the-derivation có bản đồ của cả đường đi. Mỗi bước cần một giả thiết, và nhớ bốn giả thiết thì đáng hơn nhớ phần đại số ở giữa chúng.

::: figure fig:com-path-of-the-derivation {fig=p7-03-path-of-the-derivation width=1}
Đường đi từ lực kéo đến độ dài. Dưới mỗi bước ghi điều ta giả thiết ở đó.
:::

::: derivation der:com-boltzmann-poisson (Từ xác suất và điện trường đến đám mây) {lean="none: một chuỗi giả thiết vật lí"}
Ta lấy một muối có các ion một điện tích, và $n$ ion mỗi loại trong một mét khối. Ion ở giữa là một điểm có điện tích $z_\mathrm{B}e$.

**Bước 1, xác suất.** Ở khoảng cách $r$, một ion dương có năng lượng $e\varphi$, và một ion âm có $-e\varphi$. Theo quy tắc của xác suất
$$ n_+(r) = n\,\mathrm{e}^{-e\varphi/k_\mathrm{B}T}, \qquad n_-(r) = n\,\mathrm{e}^{+e\varphi/k_\mathrm{B}T}. $$ {#eq:com-chance}
Ta giả thiết rằng một ion chỉ cảm thấy điện thế *trung bình*.

**Bước 2, điện tích.** Trong mỗi mét khối có điện tích $q = e(n_+ - n_-)$. Ta giả thiết rằng điện tích này trải đều trên mỗi mặt cầu quanh ion.

**Bước 3, đường thẳng thay cho đường cong.** Ở nơi $e\varphi$ nhỏ so với $k_\mathrm{B}T$, ta có $\mathrm{e}^{-x} \approx 1 - x$. Khi ấy hai số một mất đi, và
$$ q = -\frac{2ne^2}{k_\mathrm{B}T}\,\varphi. $$ {#eq:com-charge-line}
Điện thế càng lớn thì càng nhiều điện tích ngược dấu.

**Bước 4, điện trường.** Lấy một lớp vỏ mỏng giữa $r$ và $r + \mathrm{d}r$ (@fig:com-law-of-the-field). Điện trường là độ giảm của điện thế, $-\varphi'$. Điện trường nhân với diện tích mặt cầu tăng thêm một lượng theo điện tích trong lớp vỏ: $\mathrm{d}(-4\pi r^2 \varphi') = 4\pi r^2 q\,\mathrm{d}r/(\varepsilon_\mathrm{r}\varepsilon_0)$. Ta giả thiết rằng nước là một chất liền, có một con số $\varepsilon_\mathrm{r}$.

**Mẹo.** Viết $u = r\varphi$. Khi ấy $-r^2\varphi' = u - r\,u'$. Lấy đạo hàm thêm một lần, hai số hạng mất đi và còn lại $-r\,u''$. Đưa nó vào bước 4, với $q$ lấy từ bước 3:
$$ u'' = \frac{u}{\lambda_\mathrm{D}^2}, \qquad \lambda_\mathrm{D}^2 = \frac{\varepsilon_\mathrm{r}\varepsilon_0k_\mathrm{B}T}{2ne^2}. $$ {#eq:com-u}
Hàm nào lấy đạo hàm hai lần thì lại ra chính nó? Hàm mũ. Một nghiệm tăng theo $r$, và ở xa thì nó không thể đúng. Vậy $u = C\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. Sát ion thì chưa có đám mây nào, và $\varphi$ phải là điện thế của ion trần, từ đó $C = z_\mathrm{B}e/(4\pi\varepsilon_\mathrm{r}\varepsilon_0)$.
:::

::: figure fig:com-law-of-the-field {fig=p7-03-law-of-the-field width=1}
Một lớp vỏ mỏng quanh ion. Các đường sức đi vào qua mặt trong và đi ra qua mặt ngoài. Số đi ra ít hơn số đi vào, vì vài đường kết thúc ở điện tích âm nằm giữa hai mặt.
:::

Không phải muối nào cũng có ion một điện tích. Nếu bạn làm bốn bước với nhiều loại ion, mỗi loại góp vào $n_\mathrm{B}z_\mathrm{B}^2$: một lần vì điện tích mà nó mang, và một lần vì lực kéo mà nó cảm thấy. Tổng của chúng bằng hai lần lực ion. *Vì thế số điện tích được tính bình phương.* Ta viết $I_m$ cho lực ion, $I_m = \frac12\sum_\mathrm{B} m_\mathrm{B}z_\mathrm{B}^2$, vì hai lí do. Chữ $I$ trong tập này là dòng điện. Còn các bảng cho lượng muối trong mỗi kilôgam nước. Trong dung dịch loãng ở 25 °C, giá trị theo mol/kg và giá trị theo mol/L khác nhau 0,3 phần trăm.

::: definition def:com-debye-length (Độ dài của đám mây) {lean="none: một định nghĩa"}
**Độ dài Debye** của một dung dịch muối là
$$ \lambda_\mathrm{D} = \sqrt{\frac{\varepsilon_\mathrm{r}\varepsilon_0RT}{2F^2\rho I_m}}, $$ {#eq:com-length}
với $\rho$ là khối lượng riêng của nước. Nó thuộc về dung dịch chứ không thuộc về một ion.
:::

::: law law:com-cloud (Một ion trong đám mây của nó)
Trong dung dịch loãng, điện thế trung bình quanh một ion có số điện tích $z_\mathrm{B}$ là
$$ \varphi(r) = \frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\,r}\;\mathrm{e}^{-r/\lambda_\mathrm{D}}. $$ {#eq:com-cloud}
:::

::: lean law:com-cloud
**Máy tính đã kiểm tra điều này.** Lean kiểm tra phần toán học sau bốn bước. Hãy lấy bước 4 cho những lớp vỏ mỏng, với một điện tích tỉ lệ với điện thế. Đường cong của @eq:com-cloud tuân theo nó. Nếu điện thế còn tắt dần ở xa ion, và ở sát ion thì nó là điện thế của điện tích điểm trần, thì không có đường cong nào khác làm được như thế. Chính bốn bước ấy thì đưa vào làm giả thiết. Đó là những giả thiết về tự nhiên, và chúng chỉ tốt cho dung dịch loãng.
:::

Thừa số thứ nhất là ion trần. Thừa số thứ hai là đám mây, và nó cho biết bạn còn thấy bao nhiêu phần của ion. Ở một độ dài Debye còn 37 phần trăm, ở ba độ dài còn 5 phần trăm (@fig:com-screened-potential).

::: figure fig:com-screened-potential {fig=p7-03-screened-potential width=1}
Điện thế quanh một ion dương trong nước ở 25 °C: ion trần, và ion trong đám mây của dung dịch 0,010 mol/kg. Thang bên phải tính nó theo đơn vị $k_\mathrm{B}T/e$. Số tính ra.
:::

::: example ex:com-thickness (Ba đám mây)
Đám mây trong muối ăn 0,10; 0,010 và 0,00010 mol/kg ở 25 °C dày bao nhiêu?

*Lời giải.* Lấy $\varepsilon_\mathrm{r} = 78{,}4$ và $\rho = \qty{997}{kg/m^3}$. Với 0,10 mol/kg, phần trên dưới dấu căn là $78{,}4 \times 8{,}854\times10^{-12} \times 8{,}314 \times 298{,}15 = 1{,}721\times10^{-6}$. Phần dưới là $2 \times 96485^2 \times 997 \times 0{,}10 = 1{,}856\times10^{12}$. Căn của tỉ số là $9{,}63\times10^{-10}$ m, tức 0,963 nm. Loãng hơn mười lần thì dày gấp $\sqrt{10} = 3{,}16$: 3,04 nm. Loãng hơn dung dịch đầu một nghìn lần thì được 30,4 nm.

*Cách thứ hai.* A1 có dạng ngắn $\qty{0.304}{nm}/\sqrt{I}$ @eq:act-thickness. Với 0,010 nó cho 3,04 nm.
:::

Một phân tử nước rộng khoảng 0,3 nm. Vậy đám mây trong dung dịch 0,10 mol/kg dày ba phân tử, và khi muối chỉ còn một phần nghìn thì nó dày một trăm phân tử. @fig:com-cloud-to-scale cho thấy bốn đám mây. Hãy nhìn ion ở giữa: nó không thay đổi. Đám mây không phải tính chất của ion. Đó là việc mà *nước cùng với muối của nó* làm quanh bất kì điện tích nào.

::: figure fig:com-cloud-to-scale {fig=p7-03-cloud-to-scale width=1}
Bốn đám mây trên một thang. Vòng tròn có bán kính $\lambda_\mathrm{D}$, còn ion được vẽ cỡ 0,1 nm. Chỗ nào điện tích trung bình dày hơn thì màu sẫm hơn, tính riêng cho từng đám mây.
:::

::: figure fig:com-cloud-dial {fig=p7-03-cloud-dial width=1}
Số ion âm và ion dương trung bình ở mỗi khoảng cách đến một ion dương, so với số ở xa. Khe giữa hai đường cong là đám mây. Tính với đường thẳng của bước 3.
:::

## Phần lớn điện tích nằm ở đâu {#sec:com-shells}

Đám mây dày đặc nhất ở đâu? Sát ion, vì ở đó điện thế cao nhất. Phần lớn điện tích của nó nằm ở đâu? Đó là một câu hỏi khác. Sát ion thì hầu như không có chỗ. Một lớp vỏ ở khoảng cách $r$ có diện tích $4\pi r^2$, nên điện tích trong nó tỉ lệ với $r\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. Số này nhỏ ở gần ion và nhỏ ở xa. Đỉnh của nó nằm đúng ở $r = \lambda_\mathrm{D}$.

::: figure fig:com-shells-and-sum {fig=p7-03-shells-and-sum width=1}
Bên trái: điện tích của mỗi lớp vỏ. Đỉnh nằm ở một độ dài Debye. Bên phải: tổng của mọi lớp vỏ từ ion ra đến $r$. Nó tiến đến −1. Số tính ra.
:::

Bên phải của @fig:com-shells-and-sum là một phép thử cho cả chuỗi suy luận. Ở @sec:com-sum-is-one bạn đã biết, không cần đại số, rằng đám mây phải có điện tích −1. Không ai mách điều này cho công thức. Nếu bạn cộng các lớp vỏ của nó,
$$ -\int_0^\infty \frac{r}{\lambda_\mathrm{D}^2}\,\mathrm{e}^{-r/\lambda_\mathrm{D}}\,\mathrm{d}r = -1. $$ {#eq:com-sum}
Nồng độ nào cũng cho ra số ấy. Tính đến khoảng cách $r$, tổng là $-1 + (1 + r/\lambda_\mathrm{D})\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$, và các con số ở trang trước là từ đây mà ra.

## Đường thẳng phải trả giá gì {#sec:com-straight-line}

Bước 3 đổi một đường cong thành một đường thẳng. Ta được phép làm thế ở nơi $x = e\varphi/k_\mathrm{B}T$ nhỏ. Nó có nhỏ không? Với cái thước của ta, $x = (r_\mathrm{c}/r)\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. Lấy 0,10 mol/kg.

| $r$, nm | $x$ | $\mathrm{e}^{-x}$ | $1 - x$ | điện tích, đường cong so với đường thẳng |
| --- | --- | --- | --- | --- |
| 3,0 | 0,011 | 0,989 | 0,989 | 1,00 |
| 1,0 | 0,253 | 0,777 | 0,747 | 1,01 |
| 0,5 | 0,850 | 0,427 | 0,150 | 1,13 |

Ở nửa nanômét, đường thẳng là một bản sao tồi của $\mathrm{e}^{-x}$. Nó nói 0,150 trong khi đường cong có 0,427 (@fig:com-exponential-made-straight). Nhưng cột cuối làm ta bất ngờ: *điện tích* chỉ sai 13 phần trăm. Điện tích cần hiệu của hai loại ion, $\mathrm{e}^{x} - \mathrm{e}^{-x}$. Đường thẳng cho quá ít ion âm và cũng cho quá ít ion dương. Trong hiệu, phần lớn hai chỗ sai ấy mất đi. Viết thành chuỗi, nó bắt đầu bằng $2x + x^3/3$. Trong đó không có bình phương, nên chỗ sai đầu tiên chỉ đến cùng luỹ thừa ba của $x$.

::: figure fig:com-exponential-made-straight {fig=p7-03-exponential-made-straight width=1}
Bên trái: đường cong và đường thẳng, có đánh dấu chỗ của một ion ở 0,5 và 1,0 nm trong dung dịch 0,10 mol/kg. Bên phải: hiệu của hai đường cong so với hiệu của hai đường thẳng. Khe nhỏ hơn nhiều. Số tính ra.
:::

May mắn này có lúc hết. Quanh một ion có ba điện tích, $x$ lớn gấp ba, 2,55 ở nửa nanômét. Ở đó đường cong có điện tích gấp 2,5 lần đường thẳng. Và một muối mà các ion của chính nó có 2 và 1 điện tích thì không làm mất số hạng bình phương. Vậy lí thuyết này tốt cho dung dịch loãng và điện tích nhỏ, và ta biết phải trách bước nào.

## Căn bậc hai, không phải căn bậc ba {#sec:com-root-or-cube}

Có một lối khác rất hấp dẫn. Trong nước muối 0,010 mol/L các ion cách nhau 4,4 nm. Sao không nói rằng láng giềng gần nhất là một ion âm ở khoảng cách ấy, như trong tinh thể? Khi ấy năng lượng tỉ lệ với một chia cho khoảng cách trung bình, tức là với căn bậc *ba* của nồng độ. Trong bài báo năm 1923, Debye và Hückel đã nói vì sao lối này hỏng: nhiệt làm nhoè cái trật tự mà một tinh thể sẽ có [@wikipediadebyehuckel2026].

::: figure fig:com-root-or-cube {fig=p7-03-root-or-cube width=1}
Bên trái: bức tranh của tinh thể, với một láng giềng đứng yên. Bên phải: năng lượng của một ion theo nồng độ trong cả hai bức tranh, cho bằng nhau ở 0,010 mol/kg. Muối nhiều gấp mười thì một bức tranh cho hệ số 2,15 và bức kia cho 3,16. Số tính ra.
:::

Trong tinh thể, mỗi láng giềng đứng yên ở chỗ của nó. Trong nước thì cả *số* láng giềng trong quả cầu lẫn *độ lệch* của xúc xắc đều đáng kể. Trên mặt sau phong bì, hai thứ gộp lại cho $nL^2$. Khi muối nhiều gấp mười, tinh thể nói năng lượng gấp 2,15 lần, còn đám mây nói 3,16 lần (@fig:com-root-or-cube). Chương 1 đã có một trường hợp như thế. Từ 0,0001 đến 0,0010 mol/L, phần độ dẫn điện bị mất của hydrochloric acid tăng 3,2 lần. Số ấy hợp với căn bậc hai, và @sec:com-brakes sẽ trở lại chuyện này. Nhưng hãy cẩn thận với những phép thử như vậy: người lập bảng đã dùng một căn bậc hai để làm trơn các điểm của mình, nên cái bảng không phải là trọng tài vô tư.

::: check chk:how-thick-is-the-cloud
1. Đám mây trong $\ce{KCl}$ 0,0010 mol/kg dày bao nhiêu? Còn trong $\ce{MgSO4}$ 0,0010 mol/kg?
2. Đám mây dày đặc nhất ở sát ion, còn phần lớn điện tích của nó nằm ở $\lambda_\mathrm{D}$. Làm sao cả hai cùng đúng? Hãy tìm một ví dụ trong đời sống.
3. Bạn đun nóng nước. Hãy kể hai thứ trong @eq:com-length thay đổi theo nhiệt độ, và nói mỗi thứ đẩy $\lambda_\mathrm{D}$ theo chiều nào.
4. Trong bốn giả thiết, bạn sẽ nghi ngờ giả thiết nào trước tiên ở quanh $\ce{Al^3+}$, và giả thiết nào khi ở sát một ion bất kì?
:::
