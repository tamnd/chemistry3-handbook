---
title: Quay và soi gương
source: content/F1-mathematics-for-chemists/08-vectors/05-turn-and-mirror.md
source_hash: 35d7db98
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai tệp gửi đến, và cả hai đều ghi "alanine". Trong hai tệp, các độ dài liên kết như nhau, các góc như nhau, và cặp nguyên tử nào cũng có cùng một khoảng cách. Thế mà một tệp là alanine của cơ thể bạn, còn tệp kia là ảnh trong gương của nó. Làm sao tìm ra từ các con số tệp nào là tệp nào?

Bạn có thể vẽ cả hai rồi quay một hình trong đầu. Vào một ngày tỉnh táo thì cách ấy được việc. Trong mục này, bạn học cách quay một phân tử trên giấy bằng một cái bảng nhỏ. Sau đó, bạn tìm ra một con số mà dấu của nó phân biệt được phép quay với tấm gương.

## Các mũi tên đơn vị đi đâu? {#sec:vec-turn}

Hãy quay một tờ giấy trên bàn 30°. Mọi điểm của nó đều di chuyển, và mỗi điểm di chuyển một kiểu. Nghe thì có vẻ nhiều việc. Nhưng một vị trí là tổng của các bước: $x$ lần mũi tên đơn vị sang phải, cộng $y$ lần mũi tên đơn vị lên trên. Khi cả tờ giấy quay, hai mũi tên đơn vị quay theo, còn số bước vẫn như cũ. Vậy bạn chỉ cần biết *hai mũi tên đơn vị* đi đâu.

::: derivation der:vec-rotation (Bảng của một phép quay) {lean="none: hai cái ngọn đọc từ hình vẽ, và một phép cộng"}
Quay một góc $\varphi$ ngược chiều kim đồng hồ quanh điểm không. Hãy nhìn @fig:vec-rotation-table.

1. *Mũi tên đơn vị thứ nhất,* (1; 0), vẫn dài 1, và bây giờ làm với trục thứ nhất góc $\varphi$. Ngọn của nó ở $(\cos\varphi, \sin\varphi)$.
2. *Mũi tên đơn vị thứ hai,* (0; 1), vẫn vuông góc với mũi tên thứ nhất. Ngọn của nó ở $(-\sin\varphi, \cos\varphi)$.
3. *Vị trí bất kì.* Lấy $x$ lần mũi tên mới thứ nhất và $y$ lần mũi tên mới thứ hai, rồi cộng từng thành phần:
$$ x' = x\cos\varphi - y\sin\varphi, \qquad y' = x\sin\varphi + y\cos\varphi. $$ {#eq:vec-turn}

Hãy viết bốn con số thành một ô vuông, mỗi mũi tên đơn vị một *cột*. Khi đó, mỗi *hàng* của ô vuông cho một toạ độ mới: số thứ nhất của hàng nhân với $x$, cộng số thứ hai nhân với $y$.

$$ \begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}. $$ {#eq:vec-turn-table}
:::

::: figure fig:vec-rotation-table {fig=f1-08-rotation-table width=1}
Phép quay 30°. Mỗi cột của bảng là chỗ mà một mũi tên đơn vị đi đến.
:::

Bạn không bao giờ phải học thuộc cái bảng này. Hãy hỏi mũi tên đơn vị thứ nhất đi đâu, và viết câu trả lời vào cột thứ nhất. Rồi làm như vậy với mũi tên thứ hai. Và hãy thử bảng với một góc mà bạn biết. Với 90°, bảng phải đưa (1; 0) đến (0; 1), và nó làm đúng như vậy.

Trong không gian có mũi tên đơn vị thứ ba, và bảng có thêm một cột và một hàng thứ ba. Khi quay quanh trục thứ ba, mũi tên này đứng yên tại chỗ. Vậy cột thứ ba là (0; 0; 1), và toạ độ thứ ba của mọi nguyên tử không đổi. Phép quay quanh một trục khác có những cột khác, nhưng ý thì vẫn thế: ba cột nói ba mũi tên đi đâu.

::: example ex:vec-turn-ammonia (Quay ammonia 120°)
Đặt trục thứ ba thẳng đứng đi qua nitơ. Khi đó, ammonia có các nguyên tử hydrogen ở

- H1: (−0,9377; 0; −0,3816),
- H2: (0,4689; −0,8121; −0,3816),
- H3: (0,4689; 0,8121; −0,3816).

Quay 120° quanh trục thẳng đứng. Bảng có $\cos 120° = -0{,}5$ và $\sin 120° = 0{,}86603$. Với H1, ta được
$$ x' = (-\qty{0.9377}{})(-\qty{0.5}{}) - 0 = \qty{0.4689}{}, \qquad y' = (-\qty{0.9377}{})(\qty{0.86603}{}) + 0 = -\qty{0.8121}{}. $$
Đó là chỗ cũ của H2. Cũng như vậy, H2 đến chỗ của H3, và H3 đến chỗ của H1. Nitơ ở điểm không thì đứng yên. @fig:vec-turn-120 vẽ điều này.
:::

::: figure fig:vec-turn-120 {fig=f1-08-turn-120 width=1}
Ammonia nhìn từ trên xuống, trước và sau phép quay 120°. Nếu không có các số ghi trên nguyên tử, bạn không phân biệt được hai hình.
:::

Một phép quay mà sau đó bạn không nhận ra được là một phép *đối xứng* của phân tử. Nước đá cũng có những phép như thế. Dòng của tệp mà ta đã bỏ qua ở đầu chương là cái tên ngắn cho một danh sách gồm 24 phép. Với danh sách này, từ một nguyên tử oxygen bạn có tất cả các nguyên tử oxygen khác.

## Phép quay giữ nguyên những gì {#sec:vec-keeps}

Khi bạn quay một mô hình trên bàn, các liên kết của nó vẫn còn nguyên. Cái bảng cũng phải cho thấy điều ấy. Hãy bình phương hai phương trình của @eq:vec-turn rồi cộng lại. Hai số hạng hỗn hợp triệt tiêu nhau, và $\cos^2\varphi + \sin^2\varphi = 1$ lo phần còn lại:
$$ x'^2 + y'^2 = x^2 + y^2. $$
Vậy mọi độ dài đều giữ nguyên. Với hai mũi tên, cũng những bước ấy cho $x_1'x_2' + y_1'y_2' = x_1x_2 + y_1y_2$. Vậy mọi tích vô hướng đều giữ nguyên, và cùng với nó là mọi góc.

Vì thế, các cách làm của chương này mới dùng được. Tệp của một phân tử có thể đến ở bất kì tư thế nào. Các con số trong đó mỗi lần một khác, còn các khoảng cách và các góc mà bạn tính ra thì như nhau.

## Tấm gương cũng giữ nguyên chúng {#sec:vec-mirror}

Bây giờ hãy đặt một tấm gương trước phân tử. Nếu gương nằm trên hai trục đầu thì toạ độ thứ ba đổi dấu, và chỉ có thế:
$$ (x, y, z) \;\to\; (x, y, -z). $$
Mũi tên đơn vị thứ ba đi đến $(0, 0, -1)$, còn hai mũi tên kia đứng yên. Đây cũng là một bảng có ba cột, như bảng của một phép quay. Nó giữ nguyên mọi độ dài, vì bình phương của $-z$ là bình phương của $z$. Nó cũng giữ nguyên mọi tích vô hướng. Vậy không một khoảng cách nào, không một góc nào trên đời nói được cho bạn biết rằng có người đã dùng gương. Đó là chỗ khó của hai cái tệp.

Bạn có nhớ một con số có dấu đổi khi đi từ phía này sang phía kia không? Tích hỗn tạp là một số như thế, trong @sec:vec-volume.

::: derivation der:vec-hand (Cái dấu phân biệt phép quay với tấm gương)
Lấy ba mũi tên $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$ không cùng nằm trong một mặt phẳng, và tích hỗn tạp của chúng, $T = \mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$. Nó cũng là con số $(\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}$ trong @eq:vec-volume, vì bạn có thể lấy mặt nào của hộp làm đáy cũng được.

1. *Tấm gương.* Viết $T$ bằng các thành phần. Đó là tổng của sáu tích, và mỗi tích có một thành phần thứ nhất, một thành phần thứ hai và một thành phần thứ ba, chẳng hạn $a_1 b_2 c_3$. Tấm gương đổi dấu của mọi thành phần thứ ba. Vậy mỗi tích trong sáu tích đổi dấu đúng một lần, và $T$ thành $-T$.
2. *Phép quay.* Độ lớn của $T$ là thể tích của cái hộp dựng trên ba mũi tên. Hộp giữ nguyên các cạnh và các góc, nên độ lớn này không đổi. Chỉ có dấu là có thể đổi. Nhưng bạn có thể quay chậm rãi, từ 0° đến hết góc. Khi đó, $T$ thay đổi mà không có bước nhảy nào. Muốn đi từ $+V$ đến $-V$, nó phải đi qua số không, mà điều ấy không bao giờ xảy ra. Vậy dấu không đổi.

Phép quay giữ nguyên tích hỗn tạp. Tấm gương đổi dấu của nó.
:::

::: lean der:vec-hand
**Một máy tính đã kiểm tra điều này.** Lean đã cho bốn nguyên tử di chuyển tuỳ ý, miễn là không có gì nhảy và cả sáu khoảng cách giữa chúng giữ nguyên. Nó đã kiểm tra rằng khi đó $T$ là cùng một con số ở mọi thời điểm. Nếu $T$ khác không thì không có chuyển động nào như thế đưa được ba mũi tên đến ảnh của chúng trong gương. Nó cũng đã kiểm tra rằng tấm gương đổi $T$ thành $-T$ với ba mũi tên bất kì. Việc phân tử cứng được đưa vào nguyên như thế. Khi một đầu của phân tử quay quanh một liên kết, các khoảng cách thay đổi, và mệnh đề này không nói gì về trường hợp đó.
:::

Vậy dấu của $T$ là một tính chất của phân tử, chứ không phải của tư thế. Bạn không bao giờ quay mà đến được một ảnh trong gương có dấu khác. @fig:vec-turn-and-mirror cho thấy điều này với một chiếc găng tay.

::: figure fig:vec-turn-and-mirror {fig=f1-08-turn-and-mirror width=1}
Một chiếc găng tay với ba mũi tên, theo thứ tự này: đến ngón cái, đến đầu găng, và từ lòng bàn tay ra phía bạn. Phép quay giữ nguyên dấu của tích hỗn tạp, còn tấm gương đổi dấu của nó.
:::

Bạn có thể thử một cái bảng cũng bằng cách ấy. Lấy ba cột của nó làm ba mũi tên và tính tích hỗn tạp của chúng. Với phép quay, kết quả là $+1$, và với tấm gương là $-1$. Với bảng của @eq:vec-turn-table, có thêm cột thứ ba, kết quả là $\cos^2\varphi + \sin^2\varphi = 1$. Nếu một chương trình đưa cho bạn một cái bảng và tích hỗn tạp là $-1$ thì nó đã làm ra ảnh trong gương của phân tử của bạn.

## Hai cái tệp {#sec:vec-two-files}

@fig:vec-mirror-molecules có cả hai dạng. Ta tính cái dấu cho từng dạng.

::: example ex:vec-alanine (Đây là alanine nào?)
Trong alanine, nguyên tử carbon ở giữa có bốn nhóm kề bên khác nhau: N, C của $\ce{COOH}$, C của $\ce{CH3}$, và H. Ta lấy ba nhóm đầu làm ba mũi tên đi ra từ nguyên tử ở giữa, theo thứ tự này. Đó là thứ tự ưu tiên của @ex:han-rank-alanine. Vị trí của các nguyên tử trong cả hai tệp là do tính toán, không phải do đo. Từ tệp thứ nhất, các mũi tên là, tính bằng Å,
$$ \mathbf{a} = (-\qty{0.617}{}\text{;}\; -\qty{1.257}{}\text{;}\; \qty{0.483}{}), \quad \mathbf{b} = (\qty{1.497}{}\text{;}\; \qty{0.051}{}\text{;}\; \qty{0.337}{}), \quad \mathbf{c} = (-\qty{0.729}{}\text{;}\; \qty{1.187}{}\text{;}\; \qty{0.614}{}). $$

1. *Tích có hướng.* $\mathbf{b}\times\mathbf{c} = (-0{,}369;\, -1{,}165;\, 1{,}814)$.
2. *Tích hỗn tạp.* $T = 0{,}227 + 1{,}464 + 0{,}876 = +2{,}57$, tính bằng $\text{Å}^3$.
3. *Tệp thứ hai.* Ở đó, mọi toạ độ thứ hai mang dấu ngược lại. Độ lớn vẫn thế, và $T = -2{,}57$.

*Dấu cộng nghĩa là gì?* Hãy thử một trường hợp dễ. Cho ba mũi tên là ba mũi tên đơn vị, theo thứ tự 1, 2, 3. Tích hỗn tạp của chúng là $+1$. Khi đó, nhóm thứ tư chỉ ra xa cả ba mũi tên, đến $(-1, -1, -1)$. Hãy nhìn vào tâm từ phía đối diện, từ $(1, 1, 1)$. Bạn thấy ba cái ngọn đi vòng *ngược* chiều kim đồng hồ. Vậy dấu cộng là ngược chiều kim đồng hồ, khi nhóm có thứ tự cuối cùng nằm ở phía sau. Bàn tay này có tên là *S*, và L-alanine, loại có trong protein, là như vậy. Tệp thứ nhất là L-alanine.
:::

::: figure fig:vec-mirror-molecules {fig=f1-08-mirror-molecules width=1 interactive=hand-of-alanine}
Hai dạng của alanine với ba mũi tên. Tích hỗn tạp là +2,57 với dạng bên trái và −2,57 với dạng bên phải, ở mọi tư thế.
:::

Hãy quay các phân tử trong hình chuyển động. Các toạ độ thay đổi ở mỗi bước, còn con số thì không. Một chương trình ghi *R* hay *S* cho một phân tử trong không gian cũng chỉ làm có thế. Nó xếp thứ tự bốn nhóm kề bên, lấy ba phép trừ, rồi nhìn vào một cái dấu.

Hydrogen peroxide của @sec:vec-twist-sign cũng thuộc về đây. Con số cho biết dấu của độ xoắn là $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c})$, với ba mũi tên dọc theo chuỗi. Đó là một tích hỗn tạp. Vậy tấm gương biến +113,7° thành −113,7°, và không có phép quay nào của cả phân tử làm được việc ấy. Nhưng còn một cách dễ hơn để đi từ dạng này sang dạng kia: quay *một đầu* quanh liên kết O-O. Với alanine, bạn sẽ phải bẻ gãy một liên kết.

::: pitfall pit:vec-equal-atoms (Các nguyên tử giống nhau thì không có thứ tự)
Bạn lấy ba nguyên tử hydrogen của ammonia làm ba mũi tên đi ra từ nitơ và được $T = -0{,}872$. Một người bạn lấy cùng phân tử ấy và được $+0{,}872$. Phải chăng ammonia vừa là bàn tay trái, vừa là bàn tay phải?

Không. Hai bạn đã đếm các nguyên tử hydrogen theo hai thứ tự khác nhau. Đổi chỗ hai mũi tên thì tích hỗn tạp đổi dấu. Ba H giống hệt nhau, nên không ai nói được thứ tự nào là đúng. Dấu chỉ có nghĩa khi ba mũi tên kết thúc ở những nguyên tử mà bạn phân biệt được.
:::

::: check chk:turn-and-mirror
1. Hãy viết bảng của phép quay 180° trong mặt phẳng. Vị trí (2; 1) đi đến đâu?
2. Có người đưa cho bạn bảng có các cột (0; 1) và (1; 0). Các mũi tên đơn vị đi đâu? Đó có phải là phép quay không?
3. Một tấm gương đổi dấu của $z$. Một tấm gương thứ hai đổi dấu của $y$. Cả hai cùng nhau đã làm gì với phân tử: một phép quay, hay một ảnh trong gương? Bạn cần quy tắc nào về dấu?
4. Trong tệp của một amino acid, mọi $x$ và mọi $y$ đều sai dấu. Phân tử có còn đúng không? Còn nếu cả ba toạ độ đều sai dấu?
:::

Một phép quay là một bảng số tác dụng lên một mũi tên và làm ra một mũi tên mới. Bây giờ bạn đã dùng những bảng như thế cho một phép quay và cho một tấm gương. Trong Chương 9, chúng có một cái tên, và bạn sẽ thấy rằng một phương trình phản ứng và các mức năng lượng của một phân tử cũng được viết theo cách ấy.
