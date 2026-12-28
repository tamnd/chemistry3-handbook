---
title: Hình lập phương, và có bao nhiêu đồng phân
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/05-the-cube-and-how-many-isomers.md
source_hash: 77d01699
translator: agent:vi-2026-12
reviewed_by: ""
---

Methane, hình lập phương và hình bát diện có nhiều phép hơn những phân tử khác của chương này. Bảng của chúng trông dài, nhưng cũng do bốn dụng cụ ấy làm ra.

## Hình tứ diện {#sec:apt-tetrahedron}

::: example ex:apt-table-of-td (Bảng của methane)
*Các phép.* Methane có 24 phép trong năm lớp: $E$, $8C_3$, $3C_2$, $6S_4$ và $6\sigma_\mathrm{d}$ (@fig:mtb-classes-methane).

*Cột thứ nhất.* Năm bình phương, trong đó có một số 1, cộng lại bằng 24. Chỉ có một cách là $1 + 1 + 4 + 9 + 9$. Vậy có các hàng với 1, 1, 2, 3 và 3 hướng: hai chữ $\mathrm{A}$, một chữ $\mathrm{E}$ và hai chữ $\mathrm{T}$.

*Dụng cụ 1, số một và các dấu.* Hàng toàn số 1 là $\mathrm{A_1}$. Một phép hoặc để bàn tay phải vẫn là bàn tay phải, hoặc biến nó thành bàn tay trái. Các phép quay giữ nguyên nó, còn $S_4$ và các phép gương thì không. Điều này cho các dấu 1; 1; 1; −1; −1, tức hàng $\mathrm{A_2}$.

*Dụng cụ 2, các mũi tên $x$, $y$ và $z$.* Phép quay $C_3$ đưa $x$ đến $y$, $y$ đến $z$ và $z$ đến $x$: 0. Phép quay nửa vòng quanh $z$ cho $-1 - 1 + 1 = -1$. Phép $S_4$ quanh $z$ đổi chỗ hai đường thẳng của $x$ và $y$, và đảo ngược $z$: −1. Phép gương $\sigma_\mathrm{d}$ chứa $z$ đổi chỗ $x$ với $y$ và giữ $z$: 1. Hàng này là 3; 0; −1; −1; 1. Nó là một hàng hay một hỗn hợp? Bình phương độ dài của nó là $9 + 0 + 3 + 6 + 6 = 24$, đúng bằng $h$. Vậy không cắt nó được. Đó là $\mathrm{T_2}$.

*Dụng cụ 3, nhân với các dấu.* $\mathrm{T_2}\times\mathrm{A_2}$ là 3; 0; −1; 1; −1. Đó là một hàng khác, $\mathrm{T_1}$.

*Dụng cụ 4, cái còn thiếu.* Thiếu một hàng có hai hướng: 2; $a$; $b$; $c$; $d$. Nhân với $\mathrm{A_2}$ thì nó phải cho lại chính nó, vì không có hàng nào khác cùng cỡ. Vậy $c = d = 0$. Góc vuông với $\mathrm{T_2}$ nói $6 - 3b = 0$, vậy $b = 2$. Góc vuông với $\mathrm{A_1}$ nói $2 + 8a + 6 = 0$, vậy $a = -1$.
:::

::: figure fig:apt-tetrahedron {fig=f7-07-table-of-the-tetrahedron width=1}
Bảng của hình tứ diện lớn dần, hết dụng cụ này đến dụng cụ khác.
:::

Hai mươi lăm con số, và không phải học thuộc số nào. *Mười góc vuông đã được chương trình kiểm tra.* Bạn có thể thử một góc mà chưa bước nào dùng đến, $\mathrm{T_1}$ với $\mathrm{T_2}$: $9 + 0 + 3 - 6 - 6 = 0$.

## Hình bát diện {#sec:apt-octahedron}

Hình bát diện và hình lập phương có cùng 24 phép quay: $E$, $8C_3$, $6C_2'$, $6C_4$ và $3C_2$. Các trục $C_4$ và $C_2$ đi qua các đỉnh của hình bát diện, các trục $C_3$ đi qua tâm các mặt, và các trục $C_2'$ đi qua trung điểm các cạnh. Nhóm gồm các phép quay này có tên là $\mathrm{O}$. Bảng các phép của nó có khuôn mẫu của methane, với một $C_4$ thay cho mỗi $S_4$ và một $C_2'$ thay cho mỗi phép gương. Vậy các con số đã có sẵn.

Lần này $x$, $y$ và $z$ cho 3; 0; −1; 1; −1. Phép quay một phần tư vòng quanh $z$ để yên $z$ và đổi chỗ hai đường thẳng kia, tổng cộng là 1. Hàng này là $\mathrm{T_1}$ chứ không phải $\mathrm{T_2}$. Mọi phép của hình bát diện, kể cả các phép gương, là 24 phép quay này và mỗi phép ấy kèm thêm tâm: 48 phép, mười lớp, mười hàng.

::: figure fig:apt-octahedron {fig=f7-07-table-of-the-octahedron width=1}
Một trăm con số của hình bát diện. Khối ở phía trên bên trái là khối của 24 phép quay. Nó được chép ba lần, một lần với dấu trừ.
:::

Có bảng này, bạn làm nốt được mẩu giấy ở đầu chương. Chín tổng còn lại đang chờ ở @exr:apt-the-slip.

## Đếm các thứ {#sec:apt-counting}

Bây giờ đến những quả bóng màu. Hình bát diện có hai đỉnh đỏ và bốn đỉnh xanh dương vẽ được theo mười lăm cách: có $6 \times 5/2$ cách chọn các đỉnh đỏ. Cầm một hình trong mười lăm hình ấy và xoay nó, thì nó trở thành một hình khác trong số mười lăm. Vậy mười lăm hình vẽ chia thành từng nhóm. Hai hình vẽ thuộc cùng một nhóm nếu có một phép quay biến hình này thành hình kia. Mỗi nhóm hình vẽ là một *thứ*. Có bao nhiêu nhóm?

Với hai bóng đỏ thì bạn nhìn ra được. Hoặc chúng đứng đối diện nhau, hoặc chúng ở cạnh nhau. Dễ như thế là vì các con số còn nhỏ. Với hai bóng đỏ, hai bóng xanh dương và hai bóng xanh lá, có 90 hình vẽ, và không ai liếc qua mà thấy ngay các nhóm.

::: figure fig:apt-two-red {fig=f7-07-two-red-balls width=1 interactive=two-red-balls}
Mười lăm hình vẽ của hai bóng đỏ. Ba hình trong số đó là một thứ, nhìn từ ba phía. Mười hai hình kia là một thứ khác.
:::

Đây là điều bất ngờ: câu hỏi này là câu hỏi về hàng thứ nhất của cái bảng. Hãy cho mỗi hình vẽ một hướng riêng. Với mười lăm hình vẽ thì đó là một không gian có mười lăm hướng, và mỗi phép quay đổi chỗ chúng, giống như các phép quay của ammonia đổi chỗ ba nguyên tử của nó. Một hình mẫu đặt một con số lên mỗi hình vẽ. Những hình mẫu nào được mọi phép quay để yên?

::: derivation der:apt-count-the-forms (Số các thứ là một trung bình) {lean="none: suy ra từ trung bình của các đặc biểu"}
**Những hình mẫu đứng yên.** Nếu không phép quay nào làm thay đổi một hình mẫu, thì mọi hình vẽ của cùng một nhóm mang cùng một con số, vì các phép quay đưa mỗi hình trong nhóm đến mỗi hình khác. Với nhóm khác, con số có thể khác. Vậy mỗi nhóm có một con số được chọn tự do. Số hình mẫu độc lập đứng yên chính là *số nhóm hình vẽ*.

**Đặc biểu.** Ma trận của một phép quay có số 1 trên đường chéo cho mỗi hình vẽ được phép quay ấy để yên, và số 0 cho mỗi hình vẽ khác (@prop:mtx-stay-or-go). Vậy đặc biểu của phép quay là *số hình vẽ mà nó để yên*.

**Đặt cả hai vào @eq:apt-ones.** Số hình mẫu đứng yên bằng trung bình của các đặc biểu. Vậy
$$ \text{số thứ khác nhau} = \frac1h \sum_R (\text{số hình vẽ được } R \text{ để yên}) . $$ {#eq:apt-things}
:::

*Điều này đã được chứng minh cho mọi nhóm phép*, vì @der:apt-count-of-ones cũng đã được chứng minh như thế. Không cần bảng nào, chỉ cần các phép. Bây giờ bạn chỉ cần năm phép quay, mỗi lớp một phép. Với mỗi phép, bạn đếm xem trong các hình vẽ có bao nhiêu hình đứng yên.

::: example ex:apt-octahedron-two-red (Hai đỏ, bốn xanh dương)
Một phép quay để yên một hình vẽ nếu mỗi quả bóng đi đến một chỗ có cùng màu với nó.

- *$E$, một phép.* Nó để yên cả 15 hình.
- *$C_3$, tám phép.* Nó cho các đỉnh chạy vòng trong hai vòng, mỗi vòng ba đỉnh. Mỗi vòng phải cùng một màu. Hai bóng đỏ không lấp đầy được một vòng ba: 0.
- *$C_2'$, sáu phép.* Nó đổi chỗ các đỉnh theo ba cặp. Hai bóng đỏ phải là một trong ba cặp ấy: 3.
- *$C_4$, sáu phép.* Hai đỉnh ở yên, và bốn đỉnh chạy vòng. Bốn đỉnh ấy phải cùng một màu, nên hai đỉnh ở yên là đỏ: 1.
- *$C_2$, ba phép.* Hai đỉnh ở yên, và có hai cặp. Hai bóng đỏ là hai đỉnh ở yên, hoặc là một trong hai cặp: 3.

$$ \frac{1\cdot15 + 8\cdot0 + 6\cdot3 + 6\cdot1 + 3\cdot3}{24} = \frac{48}{24} = 2 $$
:::

::: figure fig:apt-leaves {fig=f7-07-what-a-move-leaves width=1}
Mỗi lớp một phép quay, nhìn dọc theo trục của nó, và những cặp đỏ mà nó để yên.
:::

::: figure fig:apt-mean {fig=f7-07-mean-number-of-drawings width=1}
Số hình vẽ được mỗi phép trong 24 phép quay để yên. Chiều cao trung bình là 2, và đó là số thứ khác nhau.
:::

## Thêm màu, và những bàn tay {#sec:apt-more-colors}

*Ba đỏ và ba xanh dương.* Có $6\cdot5\cdot4/6 = 20$ hình vẽ. $E$ để yên 20 hình. Một phép $C_3$ để yên 2 hình: mỗi vòng của nó có một màu. $C_2'$ và $C_4$ không để yên hình nào, vì các cặp và một vòng bốn không cho được ba bóng đỏ. Phép quay nửa vòng $C_2$ để yên 4 hình: một trong hai đỉnh ở yên là đỏ, và một trong hai cặp cũng vậy. Trung bình là $(20 + 8\cdot2 + 3\cdot4)/24 = 2$.

::: figure fig:apt-three-three {fig=f7-07-three-and-three width=1 interactive=three-and-three}
Hai cách để có ba bóng mỗi màu: ba bóng ở ba đỉnh của một mặt, hoặc ba bóng thành một dải vòng quanh giữa. Người làm hoá học gọi chúng là *fac* và *mer*.
:::

Bạn đã biết hai kết quả này từ F4. Ở đó, bạn tìm được các dạng cis và trans của $\ce{[MA4B2]}$ và các dạng fac và mer của $\ce{[MA3B3]}$ bằng cách nhìn (@ex:cpx-count-forms). Trung bình cho cùng kết quả, và nó còn đi tiếp được khi việc nhìn trở nên khó.

::: example ex:apt-hands-counted (Mỗi màu hai quả, và một cặp bàn tay)
Một phức chất $\ce{[MA2B2C2]}$ có bao nhiêu dạng?

*Các hình vẽ.* $6!/(2\cdot2\cdot2) = 90$.

*Mỗi phép quay để yên bao nhiêu.* $E$: 90. $C_3$: 0, vì không màu nào có mặt ba lần. $C_2'$ đổi chỗ ba cặp, và mỗi cặp phải cùng một màu: $3\cdot2\cdot1 = 6$. $C_4$ cần bốn bóng cùng màu: 0. $C_2$ có hai đỉnh ở yên và hai cặp. Hai đỉnh ở yên cũng phải cùng một màu, vì mỗi màu có mặt hai lần: 6.
$$ \frac{90 + 6\cdot6 + 3\cdot6}{24} = \frac{144}{24} = 6 $$

*Còn khi có gương?* Bây giờ hãy cho cả 48 phép của hình bát diện tác động, để một thứ và ảnh trong gương của nó chỉ tính là một. Phép nghịch đảo để yên 6 hình, một phép gương $\sigma_\mathrm{d}$ để yên 6, một phép gương $\sigma_\mathrm{h}$ để yên 18, còn $S_4$ và $S_6$ không để yên hình nào. Trung bình là $(144 + 6 + 6\cdot6 + 3\cdot18)/48 = 240/48 = 5$.

*Sáu và năm.* Khi chỉ dùng các phép quay, bạn được thêm một dạng. Vậy trong năm hình dạng có đúng một hình đi thành một cặp bàn tay: hai dạng là ảnh trong gương của nhau, và không quay được dạng này thành dạng kia (@sec:fbd-mirror-picture). Đó là dạng không có màu nào đứng đối diện với chính nó.
:::

::: figure fig:apt-two-two-two {fig=f7-07-two-two-two width=1 interactive=two-two-two}
Sáu dạng của $\ce{[MA2B2C2]}$. Hai dạng cuối là ảnh trong gương của nhau.
:::

## Một cái vòng, và một ít lịch sử {#sec:apt-ring}

Ở F4, bạn đã đếm các dạng của một vòng benzene mang hai nhóm và ba nhóm thế, từng trường hợp một. Vòng này có mười hai phép quay nó hoặc lật nó.

::: figure fig:apt-ring {fig=f7-07-ring-counts-of-f4 width=1}
Lại những con số đã đếm ở F4, lần này là trung bình trên mười hai phép quay của một hình lục giác.
:::

Bốn kết quả là 3; 3; 6 và 10, đúng như ở F4 (@fig:rin-counts).

Cách đếm bằng trung bình hay được gọi là *bổ đề Burnside*, theo tên William Burnside, người đã chứng minh nó trong một cuốn sách năm 1897. Ông ghi rằng người tìm ra nó là Georg Frobenius, trong một công trình năm 1887, còn Augustin-Louis Cauchy thì đã biết nó từ năm 1845. Vì thế, một bài viết năm 1979 có nhan đề "Một bổ đề không phải của Burnside" [@wikipediaburnsideslemma2026]. Frobenius chính là người đã tìm ra các đặc biểu. Chúng tôi chưa mở những cuốn sách cũ ấy.

Còn trong hoá học? Alfred Werner đã dùng cách đếm như vậy để tìm ra một hình dạng mà không ai nhìn thấy được. Với sáu phối tử quanh một kim loại, có ba hình dạng được đặt ra: hình lục giác phẳng, hình lăng trụ và hình bát diện. Trong bài diễn văn Nobel, ông nói rằng với một phức chất có bốn phối tử loại này và hai phối tử loại kia, hình phẳng và hình lăng trụ đòi hỏi ba dạng, còn hình bát diện chỉ đòi hỏi hai. Nhóm của ông đã xem xét nhiều dãy hợp chất cobalt, và không bao giờ tìm thấy quá hai dạng [@nobel1913]. Bạn có thể kiểm tra các con số của ông ở @exr:apt-werner.

::: misconception mis:apt-drawings (Có bao nhiêu hình vẽ thì có bấy nhiêu chất)
**Ý nghĩ ấy:** "Tôi đặt được hai bóng đỏ lên sáu đỉnh theo mười lăm cách, vậy có mười lăm chất."

**Sự thật:** Mười lăm hình vẽ cho thấy hai thứ, nhìn từ nhiều phía (@sec:apt-counting). Trong một cái chai, các phân tử nằm theo mọi tư thế. Hai hình vẽ chỉ biểu diễn hai chất khi không phép quay nào đưa hình này thành hình kia.

Chúng tôi không biết nghiên cứu nào về lỗi này. Trên giấy thì dễ mắc nó, vì tờ giấy không tự lật.
:::

*Phép đếm không nói gì?* Nó đếm các hình dạng, không đếm các chai. Nó không nói một dạng có làm ra được không, bền đến đâu, hay hai dạng có biến thành nhau trong vòng một giây không. Nếu có, bạn sẽ thấy một chất chứ không phải hai. Vì vậy số chất tìm được có thể nhỏ hơn số dạng. Nếu bạn tìm thấy *nhiều* chất hơn số mà hình dạng cho phép, thì hình dạng ấy sai, hoặc các chất khác nhau ở một thứ khác chứ không phải ở chỗ đứng của các phối tử.

::: figure fig:apt-count-square {fig=f7-07-check-count-the-square width=0.85}
Cho phần tự kiểm tra: một hình vuông có hai bóng đỏ và hai bóng xanh dương, và những đường thẳng mà bạn có thể quay nó quanh đó.
:::

::: check chk:apt-count
1. Một hình vuông phẳng có hai bóng đỏ và hai bóng xanh dương ở các đỉnh (@fig:apt-count-square). Có bao nhiêu hình vẽ, và có bao nhiêu thứ? Hãy dùng tám phép quay của hình vuông.
2. Ở @ex:apt-octahedron-two-red, vì sao bạn phải nhân số 1 của $C_4$ với sáu?
3. Một hình bát diện có năm bóng đỏ và một bóng xanh dương có bao nhiêu dạng? Hãy nói ra mà không cần tổng nào, rồi tìm lại nó bằng trung bình.
4. Có người tìm được $7\tfrac12$ thứ khác nhau. Bạn nói gì với người ấy?
:::
