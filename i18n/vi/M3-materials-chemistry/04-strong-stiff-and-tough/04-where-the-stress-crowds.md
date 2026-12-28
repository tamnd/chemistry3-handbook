---
title: Chỗ ứng suất chen nhau
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/04-where-the-stress-crowds.md
source_hash: 54e9967a
translator: agent:vi-2026-12
reviewed_by: ""
---
Cho đến giờ, milimét vuông nào của thanh cũng làm việc như nhau. Điều đó đúng với một thanh nhẵn, và hầu như không đúng với đồ vật thật nào. Đồ vật thật có lỗ bắt vít, có góc, có bậc và có vết xước. Lực kéo làm gì ở những chỗ ấy?

## Đường lực {#sec:tou-lines-of-force}

Hãy khoan một lỗ tròn vào một tấm rộng rồi kéo. Cứ cho là cái lỗ lấy đi một phần mười bề rộng. Vậy phần còn lại phải chịu thêm một chút, khoảng một phần mười. *Câu chuyện chỉ có thế thôi sao?*

Không, vì phần còn lại không chia đều cho nhau. Hãy nghĩ đến một dòng suối có một tảng đá to. Phần nước đáng lẽ chảy qua chỗ tảng đá phải đi vòng, và sát bên tảng đá thì nước chảy nhanh nhất. Trong một tấm vật liệu, lực cũng làm gần như thế. Hãy vẽ những đường sao cho giữa hai đường cạnh nhau, lực được truyền đi luôn bằng nhau. Đó là các *đường lực*. Chỗ nào chúng chen nhau thì ứng suất cao.

::: figure fig:tou-lines-of-force {fig=m3-04-lines-of-force-round-a-hole width=1 interactive=tou-lines-of-force}
Đường lực trong ba tấm rộng. Khe hẹp lấy đi ít vật liệu hơn lỗ tròn nhiều, vậy mà ở hai đầu nó các đường chen nhau dữ hơn hẳn. Trên màn hình, bạn ép dẹt được cái lỗ.
:::

Các đường không đi ngang qua cái lỗ trống được. Mọi đường đáng lẽ đi qua đó phải lách qua ở hai bên. Ở xa, chúng còn chẳng biết là có một cái lỗ.

## Ba lần, dù lỗ to hay nhỏ {#sec:tou-three-at-a-hole}

Ở mép lỗ thì lớn hơn bao nhiêu? Với một lỗ tròn trong một tấm rộng, E. Kirsch đã tính ra câu trả lời từ lâu [@wikipediastressconcentration2026]. Ở khoảng cách $x$ tính từ tâm của một lỗ bán kính $R$, trên đường vuông góc với lực kéo, ứng suất là
$$ \sigma(x) = \sigma\Bigl(1 + \frac{1}{2}\frac{R^2}{x^2} + \frac{3}{2}\frac{R^4}{x^4}\Bigr) . $$ {#eq:tou-kirsch}

Chúng tôi không dẫn ra công thức này, nhưng ta thử được nó. Ở mép thì $x = R$, và dấu ngoặc bằng $1 + \tfrac12 + \tfrac32 = 3$. *Gấp ba lần ứng suất*, và cỡ của cái lỗ đã biến mất. Lỗ kim hay ô cửa sổ tàu thuỷ thì cũng là ba.

::: figure fig:tou-three-at-a-hole {fig=m3-04-three-at-a-hole width=1}
Ứng suất bên cạnh một lỗ tròn, tính từ @eq:tou-kirsch. Ở mép nó cao, và cách tâm ba bán kính thì nó gần như bình thường.
:::

::: derivation der:tou-missing-force (Sổ tính có cân không?)
Cái lỗ không chịu gì. Vậy phần tấm ở mỗi bên phải chịu thêm, và phần thêm phải đúng bằng phần mà nửa cái lỗ đáng lẽ đã chịu. Với mỗi milimét bề dày, phần ấy là $\sigma R$.

*Cộng phần ứng suất thêm* từ mép ra đến rất xa:
$$ \int_R^\infty\!\Bigl(\frac{1}{2}\frac{R^2}{x^2} + \frac{3}{2}\frac{R^4}{x^4}\Bigr)\sigma\,\mathrm{d}x = \sigma\Bigl(\frac{1}{2}\frac{R^2}{R} + \frac{3}{2}\frac{R^4}{3R^3}\Bigr) = \sigma\Bigl(\frac{R}{2} + \frac{R}{2}\Bigr) = \sigma R . $$

Sổ cân, đúng đến niutơn cuối cùng. Ở một cái lỗ chẳng có gì mất đi. Chỉ là các hàng xóm gần nhất phải trả.
:::

## Bây giờ hãy làm nó nhọn {#sec:tou-make-it-sharp}

Hãy ép dẹt cái lỗ tròn cho đến khi nó thành một khe nằm ngang so với lực kéo. Các đường phải rẽ quanh một đầu nhọn, và ở @fig:tou-lines-of-force chúng chen nhau ở đó còn dữ hơn. Quy tắc này mang tên Inglis [@wikipediastressconcentration2026]. Nó cần hai độ dài: nửa chiều dài $a$ của khe, và bán kính $r$ ở đầu khe.

::: definition def:tou-stress-concentration (Sự tập trung ứng suất) {lean="none: một định nghĩa, kèm một kết quả của lí thuyết đàn hồi được nêu ra"}
**Sự tập trung ứng suất** ở một cái lỗ được đo bằng ứng suất lớn nhất ở mép lỗ chia cho ứng suất ở xa. Với một khe nằm ngang so với lực kéo, có nửa chiều dài $a$ và bán kính $r$ ở đầu khe,
$$ \frac{\sigma_\text{mép}}{\sigma} = 1 + 2\sqrt{\frac{a}{r}} . $$ {#eq:tou-inglis}
:::

Hãy thử với lỗ tròn. Ở đó $a = r$, và ta lại được $1 + 2 = 3$. Tốt.

::: example ex:tou-hole (Một khe trong một tấm)
*Câu hỏi.* Một tấm rộng bị kéo với 20 MPa. Nó có một lỗ tròn 20 mm. Một tấm khác có một khe dài 20 mm, hai đầu khe có bán kính 0,05 mm. Ứng suất ở mép của mỗi thứ lớn bao nhiêu?

*Lỗ tròn.* Hệ số là 3, vậy là 60 MPa.

*Khe.* Ở đây $a = \qty{10}{mm}$ và $a/r = 10/0{,}05 = 200$. Căn của nó là 14,1, và hệ số là $1 + 2\times14{,}1 = 29$. Ứng suất là $29\times20 = \qty{590}{MPa}$, làm tròn đến hàng chục.

*Nhìn lại.* Hai cái lỗ rộng bằng nhau. Ở tấm thứ hai thiếu ít vật liệu hơn, mà nó nguy hiểm hơn nhiều: 590 MPa lớn hơn sức chịu của mọi thanh trong lớp học. *Điều đáng kể không phải là phần vật liệu bị thiếu. Đó là cái đầu nhọn.*
:::

::: figure fig:tou-sharp-end {fig=m3-04-sharp-end-high-stress width=1}
Hệ số ở đầu một khe dài 20 mm, tính từ @eq:tou-inglis. Khi đầu khe nhọn hơn một trăm lần, ứng suất cao hơn mười lần.
:::

## Người thiết kế dùng nó thế nào {#sec:tou-round-corners}

Hãy nhìn quanh và tìm những góc trong. Cửa sổ tàu thuỷ và cửa sổ máy bay có góc tròn. Chỗ mũ đinh vít nối với thân cũng vậy, và chỗ đổi cỡ của một cái trục cũng vậy. Không ai làm thế cho đẹp. Góc tròn cho các đường lực rẽ từ từ.

::: figure fig:tou-round-corner {fig=m3-04-round-corner-of-a-window width=1}
Cùng một cửa sổ, một lần có góc vuông và một lần có góc tròn. Các đường được vẽ bằng tay.
:::

Làm ngược lại cũng được việc. Một vết khía nhỏ ở mép gói khoai tây chiên bảo vết rách phải bắt đầu ở đâu, và khi ấy bạn chỉ cần một lực nhỏ. Vết khía là một đầu nhọn mà có người *muốn* có.

## Có gì đó không khớp {#sec:tou-riddle}

Hãy đi tiếp với quy tắc ấy. Một vết nứt thật trong kính nhọn đến mức kính có thể nhọn: ở đầu nó có một liên kết, và liên kết kế bên đã đứt. Vậy hãy lấy khoảng cách giữa hai nguyên tử làm bán kính, 0,25 nm. Với một vết nứt 20 mm, hệ số là
$$ 1 + 2\sqrt{\frac{\qty{10}{mm}}{\qty{0.25}{nm}}} = 12\,650 . $$

Một cửa kính có vết nứt dài thường vẫn đứng trong khung nhiều tuần. Trọng lượng của chính nó và gió kéo với một ứng suất, chẳng hạn, 1 MPa. Ở đầu vết nứt, con số đó thành 12 650 MPa. Không thứ kính nào chịu nổi như vậy. Đáng lẽ tấm kính phải rơi ngay ngày đầu.

Nó đã không rơi. Vậy hỏi về ứng suất lớn nhất là chưa đúng câu. Theo nó thì vết nứt nào cũng phải chạy, mà phần lớn vết nứt đứng yên. Ta cần một câu hỏi khác, và người tìm ra nó là Griffith.

::: figure fig:tou-check-where-it-tears {fig=m3-04-check-where-it-tears width=1}
Cho câu tự kiểm tra 1. Ở mỗi tấm, một trong hai chỗ rách trước. Các tấm rộng hơn trong hình vẽ nhiều.
:::

::: check chk:tou-where-the-stress-crowds
1. Ở mỗi tấm trong @fig:tou-check-where-it-tears, vết rách bắt đầu ở 1 hay ở 2? Nêu lí do, mỗi tấm một câu.
2. Một lỗ tròn 5 mm được khoan rộng thành 10 mm, trong một tấm rộng một mét. Ứng suất lớn nhất ra sao? Còn trong một dải hẹp thì sao?
3. Một khe dài 8 mm và hai đầu có bán kính 0,5 mm. Hệ số của nó là bao nhiêu? Hệ số giảm bao nhiêu khi người ta khoan hai đầu thành bán kính 2 mm và chiều dài tăng thành 11 mm?
:::
