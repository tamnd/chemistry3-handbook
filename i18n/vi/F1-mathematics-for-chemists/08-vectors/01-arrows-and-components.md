---
title: Mũi tên và thành phần
source: content/F1-mathematics-for-chemists/08-vectors/01-arrows-and-components.md
source_hash: 7b395991
translator: agent:vi-2026-12
reviewed_by: ""
---

Một máy tính làm việc với phân tử nước thì không có bức hình nào của nó. Máy có một danh sách số, như danh sách sau. Danh sách này được tính từ độ dài đo được của các liên kết và góc đo được giữa chúng [@cccbdb2022].

| Nguyên tử | $x$ (Å) | $y$ (Å) | $z$ (Å) |
| --- | --- | --- | --- |
| O | 0 | 0,1173 | 0 |
| H thứ nhất | −0,7572 | −0,4692 | 0 |
| H thứ hai | 0,7572 | −0,4692 | 0 |

Mỗi hàng là một vị trí: sang phải bao nhiêu, lên trên bao nhiêu, về phía bạn bao nhiêu. @fig:vec-coordinates vẽ ba vị trí ấy trên giấy kẻ ô. Mọi số của $z$ đều bằng không, vì ba nguyên tử bao giờ cũng nằm trong một mặt phẳng, và ở đây đó là mặt phẳng của trang giấy.

::: figure fig:vec-coordinates {fig=f1-08-coordinates width=0.8}
Nước trên giấy kẻ ô. Mỗi ô rộng 0,2 Å. Điểm không của danh sách nằm ở khoảng giữa các nguyên tử, và chỗ ấy không có nguyên tử nào.
:::

Điểm không nằm ở đâu? Phải có người chọn nó. Trong danh sách này, đó là tâm điện tích dương của ba hạt nhân. Một chương trình khác đặt điểm không vào nguyên tử oxygen, và khi đó hàng nào của danh sách cũng khác đi. Phân tử thì vẫn thế. Vậy số nào trong danh sách thuộc về phân tử, và số nào chỉ thuộc về người đã lập ra danh sách?

## Từ vị trí đến mũi tên {#sec:vec-from-places}

Hãy dời cả phân tử sang phải 1,0 Å và lên trên 0,5 Å. Mọi vị trí đều đổi. Nhưng đường đi từ oxygen đến nguyên tử hydrogen thứ nhất vẫn như cũ: sang trái 0,7572 Å và xuống dưới 0,5865 Å. @fig:vec-same-arrow cho thấy điều đó.

::: figure fig:vec-same-arrow {fig=f1-08-same-arrow width=1}
Cùng một phân tử ở hai chỗ. Vị trí của các nguyên tử thì khác. Mũi tên từ O đến H thứ nhất vẫn có hai số ấy.
:::

::: definition def:vec-arrow (Mũi tên) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một [mũi tên]{.idx}, hay [vectơ]{.idx}, nói đi bao xa và theo hướng nào. Mũi tên từ điểm $P$ đến điểm $Q$ có ba số, gọi là các [thành phần]{.idx} của nó. Chúng là toạ độ của ngọn trừ đi toạ độ của gốc:
$$ \mathbf{r} = (x_Q - x_P,\; y_Q - y_P,\; z_Q - z_P). $$ {#eq:vec-difference}
Hai mũi tên bằng nhau khi ba thành phần của chúng bằng nhau. Vẽ chúng ở đâu cũng không quan trọng.
:::

Trong sách in, mũi tên là một chữ đậm, $\mathbf{r}$. Khi viết tay, bạn vẽ một mũi tên nhỏ trên đầu chữ. Các thành phần có đơn vị, ở đây là Å.

Với liên kết từ O đến H thứ nhất, ngọn trừ gốc là
$$ (-\qty{0.7572}{} - 0\text{;}\; -\qty{0.4692}{} - \qty{0.1173}{}\text{;}\; 0 - 0) = (-\qty{0.7572}{}\text{;}\; -\qty{0.5865}{}\text{;}\; 0). $$
Các dấu trừ mang hướng: sang trái, và xuống dưới. Nếu bạn đi ngược lại, từ H về O, thì cả ba dấu đều đổi.

## Gốc nối vào ngọn {#sec:vec-tip-to-tail}

Hãy đi từ O đến H thứ nhất, rồi từ đó đến H thứ hai. Bạn đang ở đâu? Ở H thứ hai, và bạn đã có thể đi thẳng tới đó. Cộng chỉ có nghĩa là thế. Đặt gốc của mũi tên thứ hai vào ngọn của mũi tên thứ nhất. Tổng đi từ điểm đầu đến điểm cuối, như trong @fig:vec-tip-to-tail.

::: figure fig:vec-tip-to-tail {fig=f1-08-tip-to-tail width=1}
Trái: từ O đến một H, rồi từ đó đến H kia, cũng như đi thẳng. Phải: các bước sang phải tự cộng với nhau, và các bước lên trên cũng vậy.
:::

::: derivation der:vec-add (Các thành phần cộng riêng từng cái) {lean="none: mỗi thành phần một phép trừ, và một chứng minh chỉ lặp lại nó"}
Mũi tên thứ nhất đi từ $P$ đến $Q$, mũi tên thứ hai từ $Q$ đến $R$. Chỉ nhìn vào thành phần thứ nhất.

1. Mũi tên thứ nhất có $x_Q - x_P$.
2. Mũi tên thứ hai có $x_R - x_Q$.
3. Tổng của hai số là $x_R - x_P$, vì $x_Q$ triệt tiêu.

Đó là thành phần thứ nhất của mũi tên đi thẳng từ $P$ đến $R$. Với $y$ và $z$ cũng vậy. Vậy với hai mũi tên $\mathbf{a}$ và $\mathbf{b}$ có các thành phần $a_1, a_2, a_3$ và $b_1, b_2, b_3$,
$$ \mathbf{a} + \mathbf{b} = (a_1 + b_1,\; a_2 + b_2,\; a_3 + b_3). $$ {#eq:vec-add}
:::

Hãy thử với nước. Từ O đến H thứ nhất là (−0,7572; −0,5865; 0), và từ đó đến H thứ hai là (1,5144; 0; 0). Tổng là (0,7572; −0,5865; 0). Đó là mũi tên từ O đến H thứ hai, như bạn có thể kiểm tra trong danh sách.

Bây giờ đến độ dài. Mỗi liên kết O-H dài 0,958 Å. Đi từ H này qua O đến H kia là 1,916 Å. Đi thẳng chỉ có 1,514 Å. Vậy các mũi tên cộng được với nhau, còn độ dài của chúng thì *không*. Độ dài của tổng có thể có bất kì giá trị nào từ hiệu đến tổng của hai độ dài. Nó phụ thuộc vào góc.

Cũng có thể nhân một mũi tên với một số. Mũi tên $2\mathbf{a}$ chỉ cùng hướng và dài gấp đôi, và mỗi thành phần của nó cũng lớn gấp đôi. Mũi tên $-\mathbf{a}$ dài như cũ và chỉ hướng ngược lại. Vậy muốn trừ một mũi tên thì cộng với mũi tên ngược của nó.

## Khi bạn biết độ dài và góc {#sec:vec-components}

Các bảng số liệu về phân tử không cho thành phần. Chúng cho độ dài và góc. Từ đó làm sao có được danh sách?

Cho một mũi tên có độ dài $r$ và làm với trục $x$ một góc $\alpha$. Chiếu ánh sáng từ trên xuống, mũi tên in bóng lên trục $x$. Ánh sáng từ bên cạnh cho một cái bóng trên trục $y$. Mũi tên và hai cái bóng làm thành một tam giác vuông, như trong @fig:vec-components. Vậy các thành phần là

$$ x = r\cos\alpha, \qquad y = r\sin\alpha. $$ {#eq:vec-components}

::: figure fig:vec-components {fig=f1-08-components width=0.8}
Liên kết từ O đến H thứ hai, vẽ từ điểm không của các trục. Bóng của nó trên trục $x$ dài 0,757 Å, còn bóng trên trục $y$ dài 0,587 Å và chỉ xuống dưới.
:::

::: example ex:vec-list (Danh sách của nước đã được lập ra thế nào)
Nước có độ dài liên kết 0,9578 Å và góc 104,48°. Cho đường chia đôi góc chỉ thẳng xuống dưới. Khi đó, mỗi liên kết lệch khỏi đường ấy $104{,}48°/2 = 52{,}24°$, tức là nằm dưới đường ngang $90° - 52{,}24° = 37{,}76°$.

Với H thứ hai, góc là $\alpha = -37{,}76°$, vì nó được đo xuống dưới:
$$ x = \qty{0.9578}{} \times \cos(-\qty{37.76}{}°) = \qty{0.757}{}, \qquad y = \qty{0.9578}{} \times \sin(-\qty{37.76}{}°) = -\qty{0.587}{}, $$
cả hai tính bằng Å. H thứ nhất có cùng $y$ và có $x$ ngược dấu. Sau đó dời tất cả lên 0,117 Å, và bạn có danh sách.
:::

## Một lưỡng cực không cần góc {#sec:vec-dipole}

Ở @sec:arrows-that-add, bạn đã cộng lưỡng cực của hai liên kết. Ở đó, bạn cần côsin của nửa góc. Có danh sách thì bạn không cần góc nào cả.

Giả sử mỗi liên kết O-H của nước có một lưỡng cực nhỏ nằm dọc theo liên kết, từ O âm đến H dương. Hai liên kết giống nhau, nên mỗi lưỡng cực là mũi tên của liên kết nhân với cùng một số. Đơn vị của số ấy là debye trên ångström.

::: example ex:vec-dipole (Lại là nước, từ danh sách)
Cộng hai liên kết, từng thành phần một:
$$ (-\qty{0.7572}{}\text{;}\; -\qty{0.5865}{}\text{;}\; 0) + (\qty{0.7572}{}\text{;}\; -\qty{0.5865}{}\text{;}\; 0) = (0\text{;}\; -\qty{1.173}{}\text{;}\; 0). $$
Phần sang trái và phần sang phải triệt tiêu nhau. Phần còn lại chỉ thẳng xuống dưới và dài 1,173 Å. Moment lưỡng cực đo được của nước là 1,85 D [@nelson1967], nên số cần tìm là $1{,}85/1{,}173 = 1{,}577$, tính bằng debye trên ångström. Một liên kết dài 0,9578 Å, và lưỡng cực của nó là $1{,}577 \times 0{,}9578 = 1{,}51$, tính bằng debye. Đó là giá trị của P1, tìm ra bằng cách khác.
:::

Còn carbon dioxide? Carbon của nó ở (0; 0; 0), hai nguyên tử oxygen ở (−1,162; 0; 0) và (1,162; 0; 0), tính bằng Å [@nistgeometry2022]. Các lưỡng cực chỉ từ mỗi O về C. Các thành phần của hai liên kết cộng lại thành $(1{,}162 - 1{,}162;\; 0;\; 0)$. Đó là số không, và không nhân với số nào cũng bằng không. @fig:vec-dipoles vẽ cả hai phân tử. Vậy bạn không cần biết liên kết C=O phân cực đến đâu. Danh sách cho bạn biết rằng chẳng còn lại gì.

::: figure fig:vec-dipoles {fig=f1-08-dipoles-co2-water width=0.95}
Lưỡng cực của từng liên kết, và tổng. Hai mũi tên của carbon dioxide dẫn về lại điểm đầu. Hai mũi tên của nước dẫn xuống dưới 1,85 D.
:::

Ví dụ tiếp theo có ba chất cùng một công thức, $\ce{C6H4Cl2}$. Mỗi chất là một vòng phẳng gồm sáu nguyên tử carbon, có gắn hai Cl. Hai Cl có thể nằm ở hai carbon cạnh nhau, hoặc cách nhau một carbon, hoặc đối diện nhau qua vòng. Khi đó, các liên kết từ vòng đến Cl làm với nhau góc 60°, 120° hoặc 180°, như trong @fig:vec-dichlorobenzenes.

Trước khi đọc tiếp, bạn hãy đoán. Trong ba chất, chất nào có moment lưỡng cực lớn nhất, và chất nào không có?

::: example ex:vec-dichlorobenzene (Ba cái vòng)
Một vòng chỉ có một Cl có moment lưỡng cực 1,69 D [@nelson1967]. Lấy số này làm độ dài của mũi tên cho mỗi Cl. Cho mũi tên thứ nhất chỉ dọc theo trục $x$, (1,69; 0). Mũi tên thứ hai có được từ @eq:vec-components.

| Góc | Mũi tên thứ hai (D) | Tổng (D) | Độ dài của tổng (D) | Đo được (D) |
| --- | --- | --- | --- | --- |
| 60° | (0,845; 1,464) | (2,535; 1,464) | 2,93 | 2,50 |
| 120° | (−0,845; 1,464) | (0,845; 1,464) | 1,69 | 1,72 |
| 180° | (−1,69; 0) | (0; 0) | 0 | 0 |

Các giá trị đo được lấy từ cùng một nguồn.
:::

::: figure fig:vec-dichlorobenzenes {fig=f1-08-dichlorobenzenes width=1}
Vẫn hai mũi tên ấy, với ba góc khác nhau. Góc càng rộng thì tổng càng ngắn.
:::

Thứ tự thì đúng, và số không cũng đúng. Giá trị thứ nhất lớn hơn thực tế 0,43 D. Ở đó, hai Cl nằm cạnh nhau, và mỗi Cl có tác dụng yếu hơn so với khi nó ở một mình trên vòng. P1 cũng đã gặp điều này khi có nhiều Cl trên một carbon. Dù vậy, người nào có ba cái lọ mất nhãn vẫn có thể đo ba moment lưỡng cực mà nói lọ nào là chất nào.

## Số thứ ba {#sec:vec-third-number}

Đến giờ ta vẫn ở trên trang giấy. Phần lớn các phân tử thì không. Thành phần thứ ba đi về phía bạn khi nó dương, và đi ra xa bạn khi nó âm. Mọi điều trong mấy trang vừa qua vẫn đúng, chỉ là mỗi hàng có thêm một số. Tờ giấy có hai chiều, còn danh sách có bao nhiêu chiều tuỳ bạn cần. Vì thế, máy tính giữ danh sách.

@fig:vec-water-three-views đặt các cách nhìn cạnh nhau: giọt nước, phân tử, và hai mũi tên của nó viết thành số.

::: figure fig:vec-water-three-views {fig=f1-08-water-three-views width=1}
Nước trong ba cách nhìn. Bạn thấy giọt nước. Phân tử có một hình dạng. Danh sách giữ hình dạng ấy trong hai hàng, mỗi hàng cho một liên kết.
:::

::: check chk:arrows
1. Hãy viết mũi tên từ H thứ hai của nước đến O. Thành phần nào bằng không, và vì sao?
2. Trong một danh sách khác của cùng phân tử này, O ở (0; 0; 0). Hai H ở đâu?
3. Một mũi tên dài 3 Å, một mũi tên khác dài 4 Å. Tổng của chúng ngắn nhất là bao nhiêu, dài nhất là bao nhiêu? Ở góc nào thì tổng dài 5 Å?
4. Một phân tử phẳng có một nguyên tử boron ở giữa và ba nguyên tử fluorine ở những khoảng cách bằng nhau, với các góc 120°. Các liên kết chỉ theo (1; 0), (−0,5; 0,866) và (−0,5; −0,866). Tổng của ba lưỡng cực liên kết là gì?
:::

Bạn đã cộng được một lưỡng cực mà không phải đo góc nào. Nhưng nhà hoá học cũng cần các góc, và chúng phải nằm sẵn trong danh sách. Làm sao lấy chúng ra?
