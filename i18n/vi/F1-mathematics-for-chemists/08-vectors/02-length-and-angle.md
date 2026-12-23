---
title: Độ dài và góc
source: content/F1-mathematics-for-chemists/08-vectors/02-length-and-angle.md
source_hash: 8c5a01eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn gửi cho bạn chín con số, là vị trí của ba nguyên tử trong phân tử nước. Bạn ấy không nói liên kết dài bao nhiêu, cũng không nói góc bằng bao nhiêu. Bạn ấy nói rằng bạn đã có cả hai rồi.

Bạn ấy nói đúng, và bạn lấy được hai số ấy ra mà không cần thước hay thước đo góc. Độ dài cần định lí Pythagoras. Góc cần thêm một ý nữa, và hoá ra ý ấy còn ngắn hơn độ dài.

## Pythagoras, hai lần {#sec:vec-length}

Trên trang giấy, độ dài là cạnh dài của một tam giác vuông. Trong không gian, mũi tên có ba thành phần. Hãy hình dung một cái hộp có các cạnh dài bằng ba thành phần ấy, như trong @fig:vec-pythagoras-twice. Mũi tên đi từ một góc hộp đến góc xa nhất.

::: figure fig:vec-pythagoras-twice {fig=f1-08-pythagoras-twice width=0.85}
Độ dài của một mũi tên trong hộp cần hai tam giác vuông. Tam giác thứ nhất nằm trên đáy. Tam giác thứ hai đứng trên cạnh dài của tam giác thứ nhất.
:::

::: derivation der:vec-length (Độ dài của một mũi tên) {lean="none: Lean định nghĩa độ dài của mũi tên bằng chính công thức này, nên không còn gì để chứng minh"}
1. *Trên đáy.* Hai thành phần đầu làm thành một tam giác vuông. Cạnh dài $s$ của nó có $s^2 = a_1^2 + a_2^2$.
2. *Thẳng đứng.* Cạnh $s$ và thành phần thứ ba làm thành một tam giác vuông thứ hai, vì cạnh hộp đứng vuông góc với đáy. Cạnh dài của nó là mũi tên, và độ dài $a$ của mũi tên có $a^2 = s^2 + a_3^2$.

Đặt dòng thứ nhất vào dòng thứ hai:
$$ a = \sqrt{a_1^2 + a_2^2 + a_3^2}. $$ {#eq:vec-length}
:::

Dấu của các thành phần không quan trọng ở đây, vì bình phương không bao giờ âm. Với liên kết O-H, độ dài là
$$ \sqrt{(-\qty{0.7572}{})^2 + (-\qty{0.5865}{})^2 + 0^2} = \qty{0.958}{}, $$
tính bằng Å. Đó là nửa thứ nhất của điều mà bạn của bạn đã nói.

Các thành phần phải vuông góc với nhau. Cái hộp của Pythagoras không có cạnh nào nghiêng. Hãy nhớ điều này khi đến tinh thể.

## Một tam giác không có góc vuông {#sec:vec-cosines}

Bây giờ đến góc. Hai liên kết bắt đầu từ cùng một nguyên tử. Nối hai đầu của chúng lại, bạn có một tam giác. Bạn biết ba cạnh của nó, vì mỗi cạnh là độ dài của một mũi tên. Vậy góc lớn bao nhiêu?

::: derivation der:vec-cosines (Định lí côsin) {lean="none: lập luận là hai tam giác vuông trong một hình vẽ, và mỗi bước dùng định lí Pythagoras"}
Hai cạnh $a$ và $b$ gặp nhau ở góc $\theta$. Cạnh thứ ba là $d$. Từ đầu của $b$, hạ một đoạn thẳng vuông góc xuống cạnh $a$, như trong @fig:vec-law-of-cosines.

1. Đoạn này dài $b\sin\theta$. Nó gặp cạnh $a$ ở chỗ cách góc $\theta$ một quãng $b\cos\theta$.
2. Phần còn lại của cạnh $a$ là $a - b\cos\theta$.
3. Đoạn ấy và phần còn lại làm thành một tam giác vuông có cạnh dài $d$:
$$ d^2 = (a - b\cos\theta)^2 + (b\sin\theta)^2 = a^2 - 2ab\cos\theta + b^2\bigl(\cos^2\theta + \sin^2\theta\bigr). $$
4. Dấu ngoặc cuối bằng 1, nên
$$ d^2 = a^2 + b^2 - 2ab\cos\theta. $$ {#eq:vec-cosines}
:::

::: figure fig:vec-law-of-cosines {fig=f1-08-law-of-cosines width=0.75}
Một đoạn thẳng vuông góc cắt tam giác thành hai tam giác mà Pythagoras dùng được.
:::

Với góc 90° thì côsin bằng không, và định lí Pythagoras trở lại. Số hạng cuối nói góc làm thay đổi bao nhiêu. Góc nhọn làm cạnh thứ ba ngắn đi, góc tù làm nó dài ra. Khi góc tù, chân của đoạn vuông góc nằm ngoài cạnh $a$. Khi đó côsin âm, và bốn bước trên vẫn đúng.

Bạn có thể dừng ở đây: ba độ dài, ba căn bậc hai, rồi @eq:vec-cosines. Nhưng phần lớn việc này sẽ triệt tiêu.

## Ba tích và một tổng {#sec:vec-dot}

Hãy viết cạnh thứ ba bằng các thành phần. Nó đi từ ngọn của $\mathbf{a}$ đến ngọn của $\mathbf{b}$, nên nó là mũi tên $\mathbf{b} - \mathbf{a}$.

::: derivation der:vec-dot (Góc tính từ các thành phần) {lean="none: Lean định nghĩa góc bằng chính công thức này, nên một chứng minh sẽ đi vòng tròn"}
1. Bình phương của cạnh thứ ba là
$$ d^2 = (b_1 - a_1)^2 + (b_2 - a_2)^2 + (b_3 - a_3)^2. $$
2. Khai triển rồi gom lại:
$$ d^2 = \underbrace{a_1^2 + a_2^2 + a_3^2}_{a^2} + \underbrace{b_1^2 + b_2^2 + b_3^2}_{b^2} - 2\,(a_1 b_1 + a_2 b_2 + a_3 b_3). $$
3. Định lí côsin nói rằng cũng $d^2$ ấy bằng $a^2 + b^2 - 2ab\cos\theta$. So sánh hai dòng. Các bình phương như nhau, nên phần còn lại cũng phải như nhau:
$$ a_1 b_1 + a_2 b_2 + a_3 b_3 = ab\cos\theta. $$ {#eq:vec-dot}
:::

Vế trái có ba tích và một tổng, không có căn và không có góc. Vế phải có góc. Con số này có một cái tên.

::: definition def:vec-dot (Tích vô hướng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tích vô hướng** của hai mũi tên $\mathbf{a}$ và $\mathbf{b}$ là con số
$$ \mathbf{a}\cdot\mathbf{b} = a_1 b_1 + a_2 b_2 + a_3 b_3. $$ {#eq:vec-dot-def}
Nó bằng $ab\cos\theta$, với $\theta$ là góc giữa hai mũi tên khi cả hai bắt đầu từ cùng một điểm.
:::

Trong tiếng Anh, tích này còn có tên là *dot product*, vì dấu chấm. *Vô hướng* là chỉ có số, không có hướng. Hai mũi tên đi vào, một con số đi ra. Đơn vị của nó là tích của hai đơn vị, ở đây là $\text{Å}^2$. Tích vô hướng của một mũi tên với chính nó là bình phương độ dài của nó, vì góc bằng không và côsin của góc ấy bằng 1.

::: example ex:vec-water (Góc của nước, từ chín con số)
Hai liên kết là (−0,7572; −0,5865; 0) và (0,7572; −0,5865; 0), tính bằng Å.

1. *Nhân rồi cộng.* Ba tích là −0,5734; 0,3440 và 0. Tổng của chúng là −0,2294.
2. *Các độ dài.* Hai liên kết dài bằng nhau, và bình phương của độ dài là $0{,}5734 + 0{,}3440 = 0{,}9173$.
3. *Chia.*
$$ \cos\theta = \frac{-\qty{0.2294}{}}{\qty{0.9173}{}} = -\qty{0.2500}{}, \qquad \theta = \qty{104.48}{}°. $$

*Thử lại bằng những số khác.* Hai H cách nhau 1,5144 Å. Định lí côsin cho $1{,}5144^2 = 2 \times 0{,}9173 \times (1 - \cos\theta)$, nên lại có $\cos\theta = 1 - 2{,}2934/1{,}8347 = -0{,}2500$.
:::

Cách này dùng được cho mọi góc liên kết trong mọi danh sách. Một chương trình có thể làm đúng ba bước ấy khi bạn bấm vào ba nguyên tử của một phân tử trên màn hình.

## Con số ấy nghĩa là gì {#sec:vec-shadow}

Hãy nhìn $ab\cos\theta$ một lần nữa. Phần $b\cos\theta$ là bóng của $\mathbf{b}$ trên đường thẳng của $\mathbf{a}$, khi ánh sáng chiếu vuông góc với $\mathbf{a}$. Vậy tích vô hướng là độ dài của mũi tên này nhân với bóng của mũi tên kia, như trong @fig:vec-dot-as-shadow.

::: figure fig:vec-dot-as-shadow {fig=f1-08-dot-as-shadow width=0.75}
Bóng của $\mathbf{b}$ trên $\mathbf{a}$. Độ dài của bóng nhân với độ dài của $\mathbf{a}$ là tích vô hướng, ở đây là $5 \times 3 = 15$. Tính bằng thành phần cũng được $5 \times 3 + 0 \times 2 = 15$.
:::

Dấu là thứ cho bạn biết nhiều nhất, và bạn thấy nó trước cả khi chia. @fig:vec-sign-of-dot có ba trường hợp. Dấu cộng nghĩa là hai mũi tên đi gần như cùng một hướng, và góc nhỏ hơn 90°. Dấu trừ nghĩa là chúng đi gần như ngược nhau. Số không nghĩa là chúng vuông góc. Vậy bạn có thể thử xem một góc có vuông không chỉ bằng ba tích và một tổng.

::: figure fig:vec-sign-of-dot {fig=f1-08-sign-of-dot width=1}
Cùng một mũi tên $\mathbf{a}$ với ba mũi tên $\mathbf{b}$. Cái bóng chỉ về phía trước, biến mất, hoặc chỉ về phía sau, và tích vô hướng bằng 6, 0 hoặc −6.
:::

::: pitfall pit:vec-tails (Hai mũi tên phải bắt đầu ở cùng một nguyên tử)
Bạn lấy mũi tên từ H thứ nhất đến O, vì bạn đọc danh sách từ trên xuống, rồi lấy mũi tên từ O đến H thứ hai. Tích vô hướng ra +0,2294, và góc ra 75,52°. Phép tính đúng, nhưng đó không phải là góc liên kết. Đó là phần còn thiếu để đủ 180°.

Một góc có một đỉnh. Hãy để cả hai mũi tên bắt đầu từ đó: ngọn trừ gốc, với nguyên tử *ở giữa* làm gốc trong cả hai. @fig:vec-tail-to-tail vẽ hai góc ấy.
:::

::: figure fig:vec-tail-to-tail {fig=f1-08-tail-to-tail width=0.85}
Trái: cả hai mũi tên bắt đầu ở O, và góc giữa chúng là góc liên kết. Phải: một mũi tên đi vào và mũi tên kia đi ra. Dời mũi tên thứ hai về cùng một gốc, bạn sẽ thấy 75,52°.
:::

## Bốn cái que {#sec:vec-four-sticks}

Hãy lấy ra đáp án mà bạn đã viết trước mục đầu tiên. Bốn cái que đi ra từ một viên đất, xa nhau hết mức có thể. Bạn đã viết 90° phải không? Vậy có lẽ bạn đã nghĩ đến methane như một chữ thập có bốn nhánh, như người ta vẫn thường viết. Trên giấy thì không còn chỗ nào nữa. Trong không gian thì có.

@fig:vec-tetrahedron vẽ methane bên trong một hình lập phương. Carbon ở chính giữa, và cứ cách một đỉnh lại có một hydrogen. Đặt điểm không vào carbon, và cho hình lập phương có cạnh bằng 2, đơn vị nào cũng được. Khi đó, bạn viết ra được vị trí của các đỉnh mà không phải đo gì.

::: figure fig:vec-tetrahedron {fig=f1-08-tetrahedron-in-cube width=0.8}
Methane trong hình lập phương. Bốn H nằm ở những đỉnh mà tích của ba toạ độ là $+1$.
:::

::: derivation der:vec-methane (Góc của methane)
1. *Danh sách.* Bốn nguyên tử hydrogen ở
$$ (1, 1, 1), \quad (1, -1, -1), \quad (-1, 1, -1), \quad (-1, -1, 1). $$
Carbon ở điểm không, nên đó cũng là các mũi tên của bốn liên kết.
2. *Các độ dài.* Mỗi mũi tên có bình phương độ dài $1 + 1 + 1 = 3$.
3. *Tích vô hướng.* Với hai mũi tên đầu, nó là $1 \times 1 + 1 \times (-1) + 1 \times (-1) = -1$. Hãy thử bất kì cặp nào khác. Bao giờ bạn cũng gặp hai lần $-1$ và một lần $+1$, nên tổng là $-1$ với cả sáu cặp.
4. *Góc.*
$$ \cos\theta = \frac{-1}{\sqrt3\,\sqrt3} = -\frac13, \qquad \theta = \qty{109.47}{}°. $$ {#eq:vec-methane}
:::

Trong bốn bước ấy không có phép đo nào. P1 đã tìm ra cũng con số này bằng một tam giác trong hình lập phương (@eq:sha-tetrahedron). Ở đây, bạn còn không cần đến tam giác.

Bây giờ hãy cộng bốn mũi tên, như trong @fig:vec-four-arrows. Các thành phần thứ nhất là 1, 1, −1 và −1, và tổng của chúng bằng không. Các thành phần thứ hai và thứ ba cũng vậy. Vậy bốn liên kết kéo đều nhau, và không còn dư gì. Vì thế, $\ce{CH4}$ và $\ce{CCl4}$ không có moment lưỡng cực.

::: figure fig:vec-four-arrows {fig=f1-08-four-arrows-zero width=0.9}
Bốn mũi tên của methane, gốc nối vào ngọn. Đường đi chạy dọc theo bốn đường chéo của những hình lập phương và kết thúc ở nơi nó bắt đầu.
:::

Nhưng đây có phải là cách sắp xếp *tốt nhất* không? Biết đâu có người tìm ra bốn hướng mà góc nhỏ nhất là 112°. Ta có thể chứng tỏ rằng sẽ không ai tìm ra.

::: derivation der:vec-best-four (Không có bốn hướng nào tốt hơn)
Lấy bốn mũi tên bất kì có độ dài 1, theo những hướng bất kì. Gọi tổng của chúng là $\mathbf{r}$.

1. Bình phương độ dài của $\mathbf{r}$ là $\mathbf{r}\cdot\mathbf{r}$. Hãy khai triển tổng của bốn nhân với tổng của bốn. Bạn được 16 tích vô hướng.
2. Bốn tích trong số đó là một mũi tên nhân với chính nó, và mỗi tích bằng 1. Mười hai tích còn lại là sáu cặp, mỗi cặp được đếm hai lần, và mỗi tích là côsin của một góc.
3. Một bình phương không thể âm, nên
$$ 4 + 2\,(\cos\theta_{12} + \cos\theta_{13} + \cos\theta_{14} + \cos\theta_{23} + \cos\theta_{24} + \cos\theta_{34}) \ge 0. $$ {#eq:vec-best-four}
4. Vậy sáu côsin cộng lại được $-2$ hoặc hơn, và trung bình của chúng là $-\frac13$ hoặc hơn. Không thể nào cả sáu đều nằm dưới trung bình. Ít nhất một côsin bằng $-\frac13$ hoặc lớn hơn, và góc của nó bằng 109,47° hoặc nhỏ hơn.

Vậy trong cách sắp xếp nào cũng có ít nhất một góc bằng 109,47° hoặc nhỏ hơn. Trong hình lập phương, cả sáu góc đúng bằng 109,47°. Không cách sắp xếp nào tốt hơn.
:::

::: lean der:vec-best-four
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra cho các mũi tên có độ dài bất kì, và cả khi có nhiều hơn hoặc ít hơn bốn mũi tên. Trong $n$ mũi tên đi ra từ một điểm, với $n$ ít nhất là 2, thế nào cũng có hai mũi tên làm thành một góc có côsin bằng $-\frac{1}{n-1}$ hoặc hơn. Với ba mũi tên, góc ấy là 120° hoặc nhỏ hơn; với bốn mũi tên là 109,47° hoặc nhỏ hơn. Nếu không có góc nào nhỏ hơn thế thì mọi góc đều bằng nó. Lean cũng đã kiểm tra sáu cặp của @der:vec-methane. Còn việc các liên kết của một phân tử tránh nhau hết mức có thể là chuyện của hoá học, và không thuộc về chứng minh.
:::

Vậy đáp án cho câu hỏi về bốn cái que là 109,5°. Và ở bước 3, bạn thấy khi nào có trường hợp tốt nhất: tổng của các mũi tên phải bằng không. Với sáu góc bằng nhau, dòng ấy thành $4 + 12\cos\theta = 0$, và ta được $-\frac13$ lần thứ ba.

Còn 120° thì sao? Ba cái que có thể có góc ấy, trong một mặt phẳng. Với bốn cái que thì đòi thế là quá nhiều.

::: example ex:vec-methane (Từ hình lập phương đến phân tử thật)
Trong methane thật, liên kết C-H dài 1,087 Å theo phép đo [@nistgeometry2022]. Trong hình lập phương cạnh 2, một liên kết dài $\sqrt3 = 1{,}732$. Vậy đơn vị của hình lập phương là $1{,}087/1{,}732 = 0{,}6276$, tính bằng Å, và cạnh là $2 \times 0{,}6276 = 1{,}255$.

Hai nguyên tử hydrogen cách nhau bao xa? Mũi tên từ H thứ nhất đến H thứ hai là $(0, -2, -2)$ theo đơn vị của hình lập phương. Nó dài $\sqrt8 \times 0{,}6276 = 1{,}775$, tính bằng Å. Trong nước, hai H cách nhau 1,514 Å.
:::

Góc có được từ hình dạng, không cần phép đo nào. Độ dài thì phải đo. Trong hoá học, phần lớn các danh sách toạ độ chứa cả hai thứ ấy.

::: check chk:length-and-angle
1. Mũi tên (1; −2; 2) dài bao nhiêu?
2. Góc giữa (1; 1; 0) và (1; 0; 0) là bao nhiêu? Còn giữa (1; 1; 0) và (1; −1; 0)?
3. Trong tam giác của phân tử nước, hãy tìm góc ở H thứ nhất. Bạn lấy hai mũi tên nào? Ba góc của tam giác cộng lại phải bằng bao nhiêu?
4. Có người cắm bốn cái que vào một viên đất với các góc 90°, 90°, 90° và 90°, tất cả trong một mặt phẳng, như methane trên giấy. Có sáu góc nào? Hãy cộng các côsin của chúng và so sánh với @eq:vec-best-four.
:::

Một góc cần ba nguyên tử. Hydrogen peroxide, $\ce{H2O2}$, có bốn nguyên tử thành một chuỗi. Bạn có thể biết mọi độ dài liên kết và cả hai góc của nó mà vẫn chưa dựng được nó: hai đầu có thể xoay so với nhau. Danh sách còn thiếu một điều, và mục tiếp theo sẽ tìm ra.
