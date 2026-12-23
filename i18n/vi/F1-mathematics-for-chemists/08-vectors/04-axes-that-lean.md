---
title: Những trục nghiêng
source: content/F1-mathematics-for-chemists/08-vectors/04-axes-that-lean.md
source_hash: 51f9fe14
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương này, hai nguyên tử kề bên một nguyên tử oxygen trong nước đá ra khoảng cách 2,31 Å và 3,48 Å. Bạn đã bỏ phiếu: cả hai số đều đúng, hoặc máy tính sai, hoặc hai khoảng cách bằng nhau và cả hai số đều sai. Còn một dòng của tệp chưa dùng đến. Dòng ấy ghi `_cell_angle_gamma 120`.

Hai cạnh của cái hộp không gặp nhau ở góc vuông. Chúng nghiêng ra xa nhau, với góc 120°. Định lí Pythagoras cần một góc vuông, mà chưa ai hỏi xem có góc vuông hay không.

## Phần của một cạnh {#sec:vec-shares}

Tinh thể là một cái hộp lặp lại theo ba hướng. Ba cạnh của hộp là ba mũi tên, và ta gọi chúng là $\mathbf{a}$, $\mathbf{b}$ và $\mathbf{c}$. Chúng không nhất thiết dài bằng nhau, cũng không nhất thiết vuông góc với nhau. Tệp cho ba độ dài $a$, $b$, $c$ và ba góc. Góc giữa $\mathbf{a}$ và $\mathbf{b}$ là $\gamma$, góc giữa $\mathbf{a}$ và $\mathbf{c}$ là $\beta$, và góc giữa $\mathbf{b}$ và $\mathbf{c}$ là $\alpha$. Mỗi góc mang chữ của cạnh mà nó không chạm tới.

::: definition def:vec-fractional (Toạ độ phân số) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Toạ độ phân số** $x$, $y$, $z$ của một nguyên tử là phần của ba cạnh. Đường đi từ góc hộp đến nguyên tử là
$$ \mathbf{r} = x\,\mathbf{a} + y\,\mathbf{b} + z\,\mathbf{c}. $$ {#eq:vec-fractional}
:::

Vậy 0,3333; 0,6667; 0,0618 là lời chỉ đường. Hãy đi một phần ba cạnh thứ nhất, rồi hai phần ba cạnh thứ hai *theo hướng của chính nó*, rồi một phần nhỏ của cạnh thứ ba. Các số này không có đơn vị. Đơn vị của chúng là cạnh hộp.

@fig:vec-leaning-axes vẽ hai bước đầu. Trên các trục vuông góc, nguyên tử sẽ ở cách góc hộp 3,36 Å. Trên các trục thật, bước thứ hai đi ngược sang trái đúng bằng quãng mà bước thứ nhất đã đi sang phải. Vậy trong hình vẽ, nguyên tử nằm ngay phía trên góc hộp, và chỉ cách 2,60 Å.

::: figure fig:vec-leaning-axes {fig=f1-08-leaning-axes width=1 interactive=lean-the-axes}
Cùng những phần ấy, 1/3 và 2/3, trên các trục vuông góc và trên các trục của nước đá. Bạn nhìn từ trên xuống mặt đáy của hộp. Độ dài tính bằng Å.
:::

::: remark rem:vec-next-box (Cùng một nguyên tử trong hộp kế bên)
Cộng 1 vào một phần, và bạn đến đúng chỗ ấy trong hộp kế bên. Vậy 0,9382 và −0,0618 là cùng một loại vị trí, cách nhau một hộp. Một phần bằng 1,27 không phải là lỗi, và một phần âm cũng không phải là lỗi. Khi tìm nguyên tử gần nhất của một nguyên tử, bạn phải nhìn cả vào các hộp xung quanh. Nguyên tử kề bên thứ hai ở đầu chương có $x = -0{,}3333$, nên nó nằm trong hộp bên trái.
:::

## Thêm ba số hạng {#sec:vec-metric}

Bây giờ đến khoảng cách. Đường đi từ nguyên tử này đến nguyên tử kia vẫn là tổng của ba bước dọc theo các cạnh. Ta đã biết cách lấy độ dài của một mũi tên từ chính nó: nhân vô hướng nó với chính nó.

::: derivation der:vec-metric (Khoảng cách trên những trục nghiêng)
Gọi $x$, $y$ và $z$ là *hiệu* của các phần của hai nguyên tử. Đường đi giữa hai nguyên tử là $\mathbf{d} = x\,\mathbf{a} + y\,\mathbf{b} + z\,\mathbf{c}$.

1. *Khai triển.* Bình phương của độ dài là $\mathbf{d}\cdot\mathbf{d}$. Ba số hạng nhân với ba số hạng là chín tích. Ba tích là một cạnh nhân với chính nó. Sáu tích còn lại là ba cặp, mỗi cặp được đếm hai lần.
2. *Đặt các cạnh vào.* Một cạnh nhân với chính nó cho $a^2$. Một cặp cho $\mathbf{a}\cdot\mathbf{b} = ab\cos\gamma$, theo @eq:vec-dot. Vậy
$$ d^2 = \underbrace{x^2a^2 + y^2b^2 + z^2c^2}_{\text{Pythagoras}} + \underbrace{2xy\,ab\cos\gamma + 2xz\,ac\cos\beta + 2yz\,bc\cos\alpha}_{\text{mỗi cặp cạnh nghiêng một số hạng}}. $$ {#eq:vec-metric}
3. *Kiểm tra.* Khi cả ba góc đều bằng 90° thì các côsin bằng không, và định lí Pythagoras trở lại.
:::

Bạn đã thấy điều này rồi. Với hai cạnh, và với phần thứ ba bằng không, nó là định lí côsin, @eq:vec-cosines. Dấu trừ ở đó đã thành dấu cộng, vì ở đây bước thứ hai bắt đầu từ ngọn của bước thứ nhất. Sáu con số $a$, $b$, $c$, $\alpha$, $\beta$, $\gamma$ là tất cả những gì một tinh thể cần nói về các trục của nó.

Phần lớn tinh thể không cần đến cả dòng ấy. Sau đây là phần còn lại của @eq:vec-metric trong bốn loại hộp.

| hộp | các góc | bình phương của khoảng cách |
|---|---|---|
| hình lập phương | ba lần 90° | $a^2(x^2 + y^2 + z^2)$ |
| ba cạnh khác nhau, đứng thẳng | ba lần 90° | $x^2a^2 + y^2b^2 + z^2c^2$ |
| nước đá: $a = b$, $c$ đứng thẳng | 90°, 90°, 120° | $a^2(x^2 + y^2 - xy) + z^2c^2$ |
| không có gì bằng nhau | tuỳ ý | cả sáu số hạng |

Với nước đá, cặp nghiêng duy nhất là $\mathbf{a}$ và $\mathbf{b}$, và $2\cos 120° = -1$. Vậy dòng của nó là
$$ d^2 = a^2(x^2 + y^2 - xy) + c^2z^2. $$ {#eq:vec-ice}

## Kết quả bỏ phiếu {#sec:vec-ice}

::: example ex:vec-ice (Bốn nguyên tử kề bên một oxygen trong nước đá)
Các cạnh là $a = \qty{4.506}{Å}$ và $c = \qty{7.346}{Å}$. Nguyên tử ở (1/3; 2/3; 0,0618).

1. *Nguyên tử kề bên thứ nhất,* (2/3; 1/3; −0,0618). Các hiệu là $x = \frac13$, $y = -\frac13$, $z = -0{,}1236$. Khi đó $x^2 + y^2 - xy = \frac19 + \frac19 + \frac19 = \frac13$, và
$$ d^2 = \frac{\qty{4.506}{}^2}{3} + (\qty{0.1236}{} \times \qty{7.346}{})^2 = \qty{6.768}{} + \qty{0.824}{} = \qty{7.592}{}, \qquad d = \qty{2.755}{Å}. $$
2. *Nguyên tử kề bên thứ hai,* (−1/3; 1/3; −0,0618). Bây giờ $x = -\frac23$, $y = -\frac13$, và $x^2 + y^2 - xy = \frac49 + \frac19 - \frac29 = \frac13$. Phần còn lại vẫn thế, nên lại có $d = \qty{2.755}{Å}$.
3. *Nguyên tử thứ ba,* (2/3; 4/3; −0,0618), có $x = \frac13$, $y = \frac23$, và $\frac19 + \frac49 - \frac29 = \frac13$. Cũng là 2,755 Å.
4. *Nguyên tử ngay phía trên,* (1/3; 2/3; 0,4382). Chỉ còn $z = 0{,}3764$, và $d = 0{,}3764 \times 7{,}346 = \qty{2.765}{Å}$.
:::

Vậy những người chọn ý thứ ba đã đúng. Hai khoảng cách bằng nhau, và cả 2,31 lẫn 3,48 đều sai. Sai số không nhỏ, và nó khác nhau ở hai trường hợp. @fig:vec-wrong-distance cho thấy vì sao. Với nguyên tử thứ nhất, hai bước trên mặt đáy đi gần như cùng một hướng, nên đường đi thật dài hơn kết quả của Pythagoras. Với nguyên tử thứ hai, hai bước đi gần như ngược nhau, nên đường đi thật ngắn hơn.

::: figure fig:vec-wrong-distance {fig=f1-08-wrong-distance width=1}
Các bước đến hai nguyên tử kề bên, trên mặt đáy của hộp. Đường đi thật là 2,60 Å trong cả hai trường hợp. Pythagoras sẽ cho 2,12 Å với nguyên tử thứ nhất và 3,36 Å với nguyên tử thứ hai. Bước nhỏ đi xuống, 0,91 Å, còn phải tính thêm.
:::

Bốn nguyên tử kề bên ở cách 2,755 và 2,765 Å. Chúng có đứng như bốn cái que trong viên đất nặn không? Tích vô hướng cũng trả lời được câu này, khi có thêm cặp cạnh nghiêng. Với hai đường đi có các phần $x$, $y$, $z$ và $x'$, $y'$, $z'$, cũng phép khai triển ấy cho
$$ \mathbf{d}\cdot\mathbf{d}' = a^2\Bigl(xx' + yy' - \tfrac12(xy' + yx')\Bigr) + c^2zz'. $$

Với hai nguyên tử kề bên đầu tiên, kết quả là $-\frac{a^2}{6} + 0{,}824 = -2{,}560$, tính bằng $\text{Å}^2$. Chia cho $d^2 = 7{,}592$. Côsin là −0,3371, và góc là 109,7°. Giữa một nguyên tử phía dưới và nguyên tử phía trên, góc là 109,2°. Hãy so với 109,47°. Mỗi oxygen trong nước đá nằm ở giữa một tứ diện gần như hoàn hảo, như trong @fig:vec-ice-neighbours. Bạn đã tìm ra điều này từ năm con số của một tệp chữ, chỉ với một cây bút chì.

::: figure fig:vec-ice-neighbours {fig=f1-08-ice-neighbours width=0.85}
Một nguyên tử oxygen trong nước đá với bốn nguyên tử kề bên. Mọi khoảng cách tính bằng Å.
:::

::: pitfall pit:vec-bare-numbers (Ba con số chưa phải là một vị trí)
Có người gửi cho bạn "O ở 0,333; 0,667; 0,062", và chỉ thế thôi. Chỗ ấy có gần góc hộp không? Bạn không nói được. Nếu tính bằng ångström trên các trục vuông góc, nguyên tử ở cách điểm không 0,75 Å. Nếu là phần của các cạnh nước đá, nó ở cách 2,64 Å. Trong một tinh thể khác, cũng ba số ấy cho một khoảng cách khác nữa.

Một danh sách toạ độ cần có các trục của nó: ba độ dài và ba góc. Đừng bao giờ chép các con số mà bỏ các trục lại. @fig:vec-bare-numbers có cùng những con số trên ba bộ trục.
:::

::: figure fig:vec-bare-numbers {fig=f1-08-bare-numbers width=1}
Cặp số (1/3; 2/3) trên ba mặt đáy. Các con số thì như nhau, còn vị trí thì không.
:::

## Trong hộp có bao nhiêu chỗ? {#sec:vec-volume}

Thể tích của một cái hộp là diện tích đáy nhân với chiều cao. Khi hộp nghiêng, như trong @fig:vec-cell-volume, bạn phải cẩn thận ở hai chỗ. Đáy là một hình bình hành, và chiều cao không phải là độ dài của cạnh thứ ba. Cả hai đều đã có trong chương này.

::: derivation der:vec-volume (Thể tích của một cái hộp nghiêng)
1. *Đáy.* Diện tích hình bình hành của $\mathbf{a}$ và $\mathbf{b}$ là độ dài của $\mathbf{a}\times\mathbf{b}$, theo @eq:vec-cross-length.
2. *Chiều cao.* Nó được đo vuông góc với đáy. Mũi tên $\mathbf{a}\times\mathbf{b}$ đứng vuông góc với đáy, nên chiều cao là bóng của $\mathbf{c}$ trên mũi tên này.
3. *Tích.* Một độ dài nhân với bóng của một mũi tên khác trên nó là một tích vô hướng:
$$ V = (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}. $$ {#eq:vec-volume}
:::

::: lean der:vec-volume
**Một máy tính đã kiểm tra điều này.** Lean đã đo tập hợp mọi điểm trong hộp và kiểm tra rằng thể tích của tập hợp ấy là độ lớn của con số trong @eq:vec-volume, với ba cạnh bất kì. Nó cũng đã kiểm tra @eq:vec-metric cho ba cạnh bất kì và ba hiệu bất kì, và dòng ngắn cho nước đá, @eq:vec-ice. Trong dòng ấy, các góc 90°, 90° và 120° được đưa vào nguyên như thế. Việc nước đá thật có các góc ấy là kết quả của những phép đo.
:::

::: figure fig:vec-cell-volume {fig=f1-08-cell-volume width=0.9}
Một cái hộp nghiêng. Thể tích của nó là diện tích đáy nhân với chiều cao thẳng đứng $h$, chứ không nhân với cạnh $c$.
:::

Con số này gọi là tích hỗn tạp của ba mũi tên. Nó âm khi $\mathbf{c}$ và $\mathbf{a}\times\mathbf{b}$ chỉ về hai phía khác nhau của đáy. Khi tính thể tích thì bạn bỏ dấu đi. Trong mục tiếp theo, cái dấu sẽ là điều chính.

::: example ex:vec-ice-density (Khối lượng riêng của nước đá, tính từ cái hộp)
Trong nước đá, cạnh $c$ đứng thẳng, nên chiều cao là $c$. Đáy có diện tích $a^2 \sin 120° = 4{,}506^2 \times 0{,}8660 = \qty{17.58}{Å^2}$. Vậy
$$ V = \qty{17.584}{} \times \qty{7.346}{} = \qty{129.2}{Å^3} = \qty{1.292e-22}{cm^3}. $$
Tệp ghi rằng trong hộp có bốn phân tử nước. Một mol phân tử nước có khối lượng 18,015 g. Bốn phân tử có khối lượng
$$ m = 4 \times \frac{\qty{18.015}{g/mol}}{\const[4]{N_A}} = \qty{1.197e-22}{g}. $$
Khối lượng riêng là $1{,}197/1{,}292 = \qty{0.926}{g/cm^3}$.

*So sánh.* Một xentimét khối nước đá ở 0 °C có khối lượng 0,917 g [@iapws2009, Table 6]. Tinh thể của ta ở 243 K, lạnh hơn 30 độ, và nước đá lạnh thì chiếm ít chỗ hơn một chút. Vậy một phần của sự chênh lệch là có thật, và cả sự chênh lệch chỉ là 1 phần trăm. Với một đáy vuông góc, bạn sẽ được $4{,}506^2 \times 7{,}346 = \qty{149.2}{Å^3}$ và 0,802 g/cm³. Một cái cân và một cái thước đủ cho bạn biết rằng số ấy sai.
:::

Nước lỏng có 1,00 g/cm³. Vậy tinh thể nhẹ hơn, và tệp cho thấy chỗ trống nằm ở đâu. Hãy nhìn từ trên xuống dọc theo cạnh $c$, như trong @fig:vec-ice-rings. Các nguyên tử oxygen đứng thành vòng sáu, lớp này đúng trên lớp kia, và ở giữa mỗi vòng thì trống. Đó là những cái kênh chạy suốt tinh thể. Khi nước đá tan, các vòng vỡ ra và các phân tử dời vào những chỗ trống. Toàn bộ câu chuyện có trong @sec:the-hydrogen-bond.

::: figure fig:vec-ice-rings {fig=f1-08-ice-rings width=0.85}
Nước đá nhìn từ trên xuống, dọc theo cạnh $c$. Mặt đáy nghiêng của một hộp được tô đậm. Mỗi đường là một liên kết hydrogen giữa hai nguyên tử oxygen. Giữa mỗi vòng có một cái kênh.
:::

## Khi các trục đứng thẳng {#sec:vec-salt}

Muối ăn thì dễ hơn. Hộp của nó là một hình lập phương có cạnh 5,6402 Å [@swanson1953]. Một ion $\ce{Na+}$ nằm ở góc hộp, và ở giữa mỗi cạnh có một ion $\ce{Cl-}$.

::: example ex:vec-salt (Ba khoảng cách trong muối ăn)
Hãy bắt đầu từ $\ce{Na+}$ ở góc và nhìn đến ba loại ion kề bên gần nhất, như trong @fig:vec-salt-neighbours.

- Dọc theo cạnh, ở (1/2; 0; 0), có một $\ce{Cl-}$. Khoảng cách của nó là $\frac a2 = 2{,}820$ Å.
- Ở giữa một mặt, ở (1/2; 1/2; 0), có một $\ce{Na+}$ khác, cách $\frac a2\sqrt2 = 3{,}988$ Å.
- Ở giữa hình lập phương, ở (1/2; 1/2; 1/2), lại có một $\ce{Cl-}$, cách $\frac a2\sqrt3 = 4{,}885$ Å.

Bình phương của ba khoảng cách tỉ lệ với nhau như 1, 2 và 3. Ion gần nhất mang điện tích trái dấu, ion kế tiếp mang điện tích cùng dấu, và ion thứ ba lại mang điện tích trái dấu.
:::

::: figure fig:vec-salt-neighbours {fig=f1-08-salt-neighbours width=0.85}
Một hình lập phương nhỏ của muối ăn, bằng một phần tám cái hộp. Từ $\ce{Na+}$ ở phía trước có các đường đi đến ba loại ion kề bên. Độ dài tính bằng Å.
:::

Căn bậc hai của 2 và căn bậc hai của 3 là do dùng định lí Pythagoras một lần và hai lần. Trong hình lập phương, các số hạng của cạnh nghiêng bằng không, và bạn có thể quên chúng đi. Trong mọi tinh thể khác, hãy đọc ba góc trước đã.

::: check chk:axes-that-lean
1. Một tinh thể có $a = b = \qty{5.00}{Å}$ và $\gamma = 90°$. Hai nguyên tử có các hiệu $x = 0{,}3$, $y = 0{,}4$, $z = 0$. Chúng cách nhau bao xa? Còn khi $\gamma = 120°$ thì bao xa?
2. Với hai bước nghiêng nào thì số hạng của cạnh nghiêng làm khoảng cách dài hơn so với Pythagoras?
3. Trong nước đá, đường chéo dài của mặt đáy, từ (0; 0) đến (1; −1), dài bao nhiêu? Còn đường chéo ngắn, từ (0; 0) đến (1; 1)?
4. Tích hỗn tạp của ba mũi tên $(1, 0, 0)$, $(0, 1, 0)$ và $(5, 7, 1)$ bằng bao nhiêu? Hộp có thể tích bao nhiêu, và vì sao số 5 và số 7 không quan trọng?
:::

Bây giờ bạn đo được trong mọi cái hộp. Danh sách mục tiêu còn lại một điều. Ta đã dời các mũi tên, nhưng chưa quay một phân tử nào. Một phép quay thay đổi mọi toạ độ cùng một lúc, mà không thay đổi khoảng cách nào và góc nào. Một việc như thế thì viết ra bằng cách nào?
