---
title: Thêm một mol nữa
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/01-one-more-mole.md
source_hash: 334aa18c
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến nay, các hệ của tập này đều chứa một lượng vật chất cố định. Nhiệt đi qua ranh giới, công cũng vậy, nhưng không phân tử nào đi qua. Đời thật không gọn gàng như thế. Vũng nước khô đi, đường tan ra, chiếc lá hút nước. Mỗi lần như vậy, vật chất rời một nơi và vào một nơi khác, và ta cần một cuốn sổ cho việc đó.

Hãy nhìn một cốc nước đường lớn trên bàn, ở nhiệt độ cố định và áp suất cố định. Hệ là những gì ở trong cốc. Bây giờ một hạt đường đi qua ranh giới và tan ra. Nhiệt độ và áp suất vẫn như cũ, vậy mà năng lượng Gibbs của hệ đã thay đổi, vì hệ đã có nhiều chất hơn. Chương 6 viết $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$. Với hạt đường, công thức này cho số không, vậy là còn thiếu một số hạng.

## Mỗi chất một số hạng {#sec:pot-open-account}

::: derivation der:pot-open-account (Năng lượng Gibbs của một hệ có ranh giới mở) {lean="none: vi phân toàn phần của F1, Chương 6, với một cái tên cho mỗi độ dốc"}
Trạng thái của một hỗn hợp A và B được xác định bởi nhiệt độ, áp suất và hai lượng chất. Vậy $G$ là hàm của bốn biến, $G(T, p, n_\mathrm{A}, n_\mathrm{B})$. Khi cả bốn cùng thay đổi một chút, độ biến thiên là tổng của bốn độ dốc, mỗi độ dốc nhân với bước nhỏ của riêng nó (@der:var-total ở tập F1):
$$ \mathrm{d}G = \left(\frac{\partial G}{\partial T}\right)_{p,n}\mathrm{d}T + \left(\frac{\partial G}{\partial p}\right)_{T,n}\mathrm{d}p + \left(\frac{\partial G}{\partial n_\mathrm{A}}\right)_{T,p,n_\mathrm{B}}\mathrm{d}n_\mathrm{A} + \left(\frac{\partial G}{\partial n_\mathrm{B}}\right)_{T,p,n_\mathrm{A}}\mathrm{d}n_\mathrm{B}. $$
Hai độ dốc đầu được lấy khi giữ nguyên cả hai lượng chất. Đó là một hệ kín, và Chương 6 đã tìm ra chúng rồi: đó là $-S$ và $V$. Hai độ dốc cuối thì mới. Mỗi độ dốc hỏi $G$ tăng bao nhiêu khi thêm một chút của một chất và giữ nguyên mọi thứ khác. Ta đặt tên cho chúng là $\mu_\mathrm{A}$ và $\mu_\mathrm{B}$. Khi ấy
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \mu_\mathrm{A}\,\mathrm{d}n_\mathrm{A} + \mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$
Nếu có nhiều hơn hai chất thì mỗi chất có một số hạng như vậy, và ta viết chúng thành một tổng:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \sum_\mathrm{B} \mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$ {#eq:pot-dg}
:::

Trong một tổng như thế, chỉ số B chạy qua tất cả các chất. Đó cũng là chỉ số mà tập P2 viết là J trong Chương 3. Khi chỉ có hai chất, ta gọi chúng là A và B, và A là chất có nhiều hơn, chẳng hạn như nước.

::: definition def:pot-chemical-potential (Thế hoá học) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thế hoá học** của chất B trong một hỗn hợp là độ dốc của năng lượng Gibbs theo lượng chất B, khi nhiệt độ, áp suất và mọi lượng chất khác giữ nguyên:
$$ \mu_\mathrm{B} = \left(\frac{\partial G}{\partial n_\mathrm{B}}\right)_{T,\,p,\,\text{các chất khác: } n}. $$ {#eq:pot-mu}
Đơn vị của nó là jun trên mol, J/mol.
:::

Hãy đọc nó như một cái giá. Nếu bạn muốn có thêm một mol B trong hỗn hợp này, thì $\mu_\mathrm{B}$ là số năng lượng Gibbs phải trả. Nhưng hãy cẩn thận với mấy chữ "thêm một mol". Một mol đường là 342 g, và trong một cốc nhỏ nó sẽ làm cả hỗn hợp lẫn cái giá thay đổi. Có hai cách làm cho đúng. Bạn thêm một phần nghìn mol rồi nhân cái giá phải trả với một nghìn. Hoặc bạn nghĩ đến một cái hồ, nơi thêm hay bớt một mol chẳng ai nhận ra. Cả hai cách đều cho độ dốc trong @fig:pot-price-of-one-more.

::: figure fig:pot-price-of-one-more {fig=p3-07-price-of-one-more width=1}
Năng lượng Gibbs của một hỗn hợp theo lượng B ở trong nó, tính từ một mô hình với 1 mol A. Độ dốc tại một điểm là thế hoá học của B ở đó. Trong hỗn hợp càng có nhiều B thì đường cong càng dốc: mol kế tiếp đắt hơn.
:::

Đường cong trong hình lúc đầu đi xuống một chút, thấp nhất ở gần 0,05 mol, rồi đi lên, càng lúc càng dốc. Chút B đầu tiên thậm chí còn làm $G$ giảm, và một hỗn hợp có ít B nhận thêm B với giá thấp. Khi trong đó đã nhiều B thì giá cao. Bạn sẽ thấy ở @sec:pot-solute rằng hình dạng này đến từ một logarit.

::: example ex:pot-read-a-slope (Hai độ dốc từ một đường cong)
Hệ là hỗn hợp ở @fig:pot-price-of-one-more, gồm 1 mol A và một ít B, và B đi qua ranh giới. Đường cong cho 4,56 kJ tại 1,0 mol B và 5,20 kJ tại 1,1 mol. Giữa hai điểm ấy, $\mu_\mathrm{B}$ lớn bao nhiêu? Hãy so với đoạn đầu, nơi đường cong đi từ −0,03 kJ tại 0,10 mol đến 0,26 kJ tại 0,20 mol.

Cặp thứ nhất: $(5{,}20 - 4{,}56)/0{,}10 = \qty{6.4}{kJ/mol}$. Cặp thứ hai: $(0{,}26 + 0{,}03)/0{,}10 = \qty{2.9}{kJ/mol}$. Vậy cũng là một mol, nhưng ở nơi có nhiều B thì đắt gấp đôi. Một chi tiết nhỏ: cả hai con số đều không thuộc về một điểm. Mỗi con số là giá trị trung bình trên cả bước, và bước càng nhỏ thì càng gần với độ dốc.
:::

## Vẫn cái giá ấy trong cuốn sổ kia {#sec:pot-same-price-in-u}

Chương 6 còn một cuốn sổ thứ hai, dành cho nội năng. Ở đó một mol có giá bao nhiêu? Bắt đầu từ $G = U - TS + pV$, tức là $U = G + TS - pV$, rồi lấy độ biến thiên nhỏ của từng số hạng:
$$ \mathrm{d}U = \mathrm{d}G + T\,\mathrm{d}S + S\,\mathrm{d}T - p\,\mathrm{d}V - V\,\mathrm{d}p. $$
Thay $\mathrm{d}G$ bằng @eq:pot-dg. Các số hạng có $\mathrm{d}T$ triệt tiêu nhau, các số hạng có $\mathrm{d}p$ cũng vậy. Còn lại là
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V + \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$ {#eq:pot-du}

Vẫn là $\mu_\mathrm{B}$ ấy ở cả hai chỗ. Josiah Willard Gibbs đã tìm ra nó theo cách này. Ông định nghĩa "thế" của mình từ năng lượng, và nói thêm ngay rằng các đại lượng khác cũng dùng được, miễn là giữ cố định đúng những thứ cần giữ [@gibbs1906, page 93]. Trong @eq:pot-du, đó là entropy và thể tích. Không ai giữ được entropy của một cốc nước cố định trong khi đường rơi vào. Vì vậy ta dùng $G$, vì ở đó một máy điều nhiệt và khí trời làm thay việc ấy.

Nhưng @eq:pot-du cho thấy một điều mà @eq:pot-dg che đi. Hãy nhìn ba số hạng của nó đặt cạnh nhau, như trong @fig:pot-three-pushes.

::: figure fig:pot-three-pushes {fig=p3-07-three-pushes width=1}
Ba số hạng của một phương trình. Trong mỗi số hạng, một đại lượng đẩy đứng trước một đại lượng di chuyển.
:::

Đứng trước là một đại lượng không phụ thuộc vào kích thước của hệ: $T$, $p$ và $\mu$. Đứng sau là độ biến thiên của một đại lượng có phụ thuộc: $S$, $V$ và $n$. Hai vật có nhiệt độ khác nhau thì trao đổi entropy, và ta gọi đó là nhiệt. Hai chất khí có áp suất khác nhau thì trao đổi thể tích, khi có một pit-tông cho phép. Phần thể tích ấy về tay chất khí có áp suất *cao hơn*, và đó là điều mà dấu trừ trước $p\,\mathrm{d}V$ nói. Vậy cặp thứ ba cũng phải có một quy tắc cùng loại. @sec:pot-downhill sẽ dẫn ra quy tắc này.

## Một tổng không cần hiệu chỉnh {#sec:pot-plain-sum}

Nếu bạn biết hai cái giá, thì cả năng lượng Gibbs của hỗn hợp là bao nhiêu? Bạn có thể sợ một tích phân khó, vì các cái giá thay đổi trong lúc bạn trộn. Có một lối đi vòng, và lối ấy không cần phép tính nào khó hơn một độ dốc không đổi. Ý tưởng nằm ở @fig:pot-add-in-one-ratio.

::: derivation der:pot-plain-sum (Năng lượng Gibbs là một tổng đơn giản)
Ta tạo ra hỗn hợp trong tưởng tượng, và luôn theo một tỉ lệ. Một chiếc cốc rỗng có nhiệt độ $T$ và áp suất $p$. Từng giọt một được cho vào cốc, và mỗi giọt đều có thành phần của hỗn hợp cuối cùng, với các phần mol $x_\mathrm{A}$ và $x_\mathrm{B}$. Nếu tổng lượng chất tăng thêm $\mathrm{d}n$ thì $\mathrm{d}n_\mathrm{A} = x_\mathrm{A}\,\mathrm{d}n$ và $\mathrm{d}n_\mathrm{B} = x_\mathrm{B}\,\mathrm{d}n$.

Trên đường đi này, các cái giá ra sao? $\mu_\mathrm{B}$ không phụ thuộc vào việc có bao nhiêu hỗn hợp. Để thấy điều đó, hãy nghĩ đến hai cốc giống nhau được đổ chung thành một. $G$ lớn gấp đôi, và mọi lượng chất cũng vậy. Độ dốc là một độ biến thiên của $G$ chia cho một độ biến thiên của $n$, nên thừa số 2 triệt tiêu. Vậy $\mu_\mathrm{B}$ phụ thuộc vào nhiệt độ, áp suất và tỉ lệ giữa các chất, ngoài ra không phụ thuộc vào gì nữa. Cả ba đều không đổi trong lúc ta rót. Theo @eq:pot-dg, với $\mathrm{d}T = 0$ và $\mathrm{d}p = 0$,
$$ \mathrm{d}G = \mu_\mathrm{A}x_\mathrm{A}\,\mathrm{d}n + \mu_\mathrm{B}x_\mathrm{B}\,\mathrm{d}n = (x_\mathrm{A}\mu_\mathrm{A} + x_\mathrm{B}\mu_\mathrm{B})\,\mathrm{d}n. $$
Biểu thức trong ngoặc không đổi. Cốc rỗng có $G = 0$. Vậy tổng của tất cả các bước, từ 0 đến $n$, là biểu thức trong ngoặc nhân với $n$. Mà $n x_\mathrm{A}$ chính là $n_\mathrm{A}$, nên
$$ G = n_\mathrm{A}\mu_\mathrm{A} + n_\mathrm{B}\mu_\mathrm{B}. $$ {#eq:pot-sum}
$G$ là một hàm trạng thái. Nó không nhớ chiếc cốc đã được đổ đầy bằng cách nào. Vậy kết quả đúng với mọi cách tạo ra hỗn hợp, kể cả khi tất cả nước được rót vào trước.
:::

::: lean der:pot-plain-sum
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:pot-sum cho số chất bất kì, không chỉ cho hai chất. Nó cũng kiểm tra rằng với cùng một hỗn hợp, các cái giá trong cốc lớn và trong cốc nhỏ như nhau. Có hai điều được đưa vào. Khi mọi lượng chất cùng đi một bước nhỏ, @eq:pot-dg cho độ biến thiên của $G$. Và hỗn hợp nhiều gấp đôi thì năng lượng Gibbs gấp đôi, với các thừa số khác cũng thế. Với một giọt sương mù thì điều này hỏng, vì bề mặt của nó cũng được tính vào.
:::

::: figure fig:pot-add-in-one-ratio {fig=p3-07-add-in-one-ratio width=1}
Chiếc cốc được đổ đầy bằng những giọt đều có thành phần của lúc cuối. Trên đường đi này các cái giá không bao giờ thay đổi, nên tổng chỉ có hai số hạng và không có tích phân nào.
:::

Điều này thật bất ngờ, và đáng để nhìn lại lần nữa. Hai cái giá ấy không phải là giá của các chất tinh khiết. Đó là giá *trong hỗn hợp này*. Dùng chúng thì tổng đúng hoàn toàn, và không phải thêm phần hiệu chỉnh nào cho việc trộn. Phần hiệu chỉnh nằm sẵn trong các cái giá.

Với một chất tinh khiết chỉ có một số hạng. Khi ấy $G = n\mu$, và $\mu$ là năng lượng Gibbs của một mol, $\mu = G_\mathrm{m}$. Nhờ vậy ta có những con số để bắt đầu. Với nước đá và nước lỏng ở −10 °C, tập P2 đã tính rằng một mol nước đá nằm thấp hơn một mol nước 0,22 kJ (P2, Chương 4). Vậy ở −10 °C, $\mu$ của nước đá thấp hơn $\mu$ của nước 0,22 kJ/mol.

Còn một câu hỏi để ngỏ, và có lẽ bạn đã nghĩ đến. Bản thân $\mu$ bằng bao nhiêu, chứ không phải hiệu của hai giá trị? Câu hỏi này không có câu trả lời, cũng như với enthalpy. Các bảng chọn một số không cho các nguyên tố và đếm từ đó. Trong chương này chỉ có các hiệu xuất hiện, nên lần nào số không ấy cũng mất đi.

::: check chk:one-more-mole
1. @fig:pot-check-price cho thấy năng lượng Gibbs của hai hỗn hợp theo lượng chất B. Tại điểm được đánh dấu, hỗn hợp nào có $\mu_\mathrm{B}$ lớn hơn? Hỗn hợp nào có $G$ lớn hơn?
2. Một chai chứa 2 mol A và 3 mol B. Các cái giá trong hỗn hợp này là $\mu_\mathrm{A} = \qty{-1.0}{kJ/mol}$ và $\mu_\mathrm{B} = \qty{-2.0}{kJ/mol}$. $G$ bằng bao nhiêu? Bạn đổ bớt nửa chai. $G$ thay đổi thế nào, và $\mu_\mathrm{B}$ thay đổi thế nào?
3. Một người bạn nói: "Năng lượng Gibbs của một hỗn hợp là tổng các năng lượng Gibbs của các chất tinh khiết." Bạn sẽ sửa đúng một chỗ nào trong câu ấy?
:::

::: figure fig:pot-check-price {fig=p3-07-check-price width=0.8}
Cho câu 1. Hai hỗn hợp, 1 và 2, mỗi đường cong có một chấm.
:::
