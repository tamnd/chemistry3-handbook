---
title: Lời giải
source: content/F1-mathematics-for-chemists/08-vectors/solutions.md
source_hash: 687f69ed
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arrows
1. (−0,7572; 0,5865; 0), tính bằng Å. Thành phần thứ ba bằng không vì cả ba nguyên tử nằm trong mặt phẳng của hai trục đầu.
2. Ở (0,7572; −0,5865; 0) và (−0,7572; −0,5865; 0). Bạn lấy toạ độ của mỗi H trừ đi toạ độ của O. Mũi tên của các liên kết vẫn như cũ.
3. Ngắn nhất là 1 Å, khi chúng chỉ ngược hướng nhau. Dài nhất là 7 Å, khi chúng chỉ cùng hướng. Ở góc 90°, tổng dài 5 Å, vì $9 + 16 = 25$.
4. Bằng không. Các thành phần thứ nhất là 1; −0,5 và −0,5; các thành phần thứ hai là 0; 0,866 và −0,866.
:::

::: answer chk:length-and-angle
1. $\sqrt{1 + 4 + 4} = 3$.
2. Côsin là $1/\sqrt2$, nên góc là 45°. Với cặp thứ hai, tích vô hướng là $1 - 1 = 0$, nên góc là 90°.
3. Hai mũi tên bắt đầu ở H thứ nhất: một đến O và một đến H kia. Góc là 37,76°. Hai lần góc này cộng với 104,48° là 180°.
4. Bốn góc 90° và hai góc 180°. Các côsin cộng lại được $4 \times 0 + 2 \times (-1) = -2$. Đó là tổng nhỏ nhất mà @eq:vec-best-four cho phép. Nhưng các góc không bằng nhau, và góc nhỏ nhất chỉ có 90°.
:::

::: answer chk:planes-and-twists
1. (0; 0; −5). Hình bình hành của hai mũi tên có diện tích 5.
2. Bằng không. Trong công thức, mỗi thành phần là một tích trừ đi chính tích ấy. Hình bình hành không có bề rộng.
3. $1{,}397^2 \times \sin 60° = 1{,}690$, tính bằng $\text{Å}^2$. Tam giác là một nửa số này, và cả vòng là sáu tam giác, $\qty{5.07}{Å^2}$.
4. +90°. Các mũi tên là $\mathbf{a} = (0, -1, 0)$, $\mathbf{b} = (1, 0, 0)$ và $\mathbf{c} = (0, 0, 1)$. Vậy $\mathbf{m} = (0, 0, 1)$ và $\mathbf{n} = (0, -1, 0)$. Tích vô hướng của chúng bằng không, và $\mathbf{a}\cdot\mathbf{n} = +1$.
:::

::: answer chk:axes-that-lean
1. 2,50 Å với góc vuông, vì $1{,}5^2 + 2{,}0^2 = 2{,}5^2$. Với 120° thì $5{,}00\sqrt{0{,}09 + 0{,}16 - 0{,}12} = 1{,}80$ Å.
2. Khi $xy\cos\gamma$ dương. Với góc lớn hơn 90°, hai bước phải trái dấu. Với góc nhỏ hơn 90°, chúng phải cùng dấu.
3. $4{,}506\sqrt3 = 7{,}80$ Å, và 4,506 Å.
4. Bằng 1, và thể tích cũng vậy. Số 5 và số 7 đẩy mặt trên sang bên cạnh. Đáy và chiều cao vẫn như cũ.
:::

::: answer chk:turn-and-mirror
1. Các cột là (−1; 0) và (0; −1). Vị trí (2; 1) đi đến (−2; −1).
2. Hai mũi tên đơn vị đổi chỗ cho nhau. Đó là một phép soi gương, với gương nằm dọc theo đường 45° ở giữa chúng. Thêm cột thứ ba (0; 0; 1) thì tích hỗn tạp là −1.
3. Một phép quay, 180° quanh trục thứ nhất. Mỗi tấm gương đổi dấu của tích hỗn tạp, và hai lần đổi thì triệt tiêu nhau.
4. Hai dấu sai là một phép quay 180°, và phân tử vẫn đúng. Ba dấu sai cho ảnh trong gương.
:::

## Bài tập

::: answer exr:vec-formaldehyde
C=O 1,205 Å, C-H 1,111 Å, H-C-H 116,1°. Bạn cũng có luôn O-C-H, 121,9°.
:::

::: solution exr:vec-formaldehyde
Carbon ở điểm không, nên các vị trí cũng là các mũi tên. Liên kết C=O nằm trên một trục và dài 1,205 Å. Với một liên kết C-H, $0{,}588^2 + 0{,}943^2 = 1{,}235$, và căn bậc hai là 1,111 Å. Tích vô hướng của hai mũi tên C-H là $0{,}588^2 - 0{,}943^2 = -0{,}5435$. Vậy $\cos\theta = -0{,}5435/1{,}235 = -0{,}440$ và $\theta = 116{,}1°$. Phân tử phẳng và hai nửa giống nhau. Vậy hai góc còn lại chia đều phần còn lại: $(360° - 116{,}1°)/2 = 121{,}9°$.
:::

::: answer exr:vec-three-bottles
1,34 D: cả hai Cl trên một carbon. 1,90 D: cả hai Cl ở cùng một phía của liên kết đôi. Bằng không: hai Cl ở hai phía đối nhau. Các tổng là 1,45 D, 2,51 D và 0.
:::

::: solution exr:vec-three-bottles
Khi cả hai Cl ở trên một carbon, hai mũi tên làm với nhau góc 120°. Tổng của bạn dài bằng một mũi tên, 3 cm. Khi hai Cl ở cùng một phía của liên kết đôi thì góc là 60°, và tổng là $3\sqrt3 = 5{,}2$ cm. Khi hai Cl ở hai phía đối nhau, hai mũi tên chỉ ngược hướng nhau, và không còn lại gì.

Tính bằng debye, các tổng là 1,45; $1{,}45\sqrt3 = 2{,}51$ và 0. Các số đo xếp theo cùng thứ tự ấy, nên lọ nào cũng có tên. Số ở giữa lớn hơn thực tế 0,6 D. Hai Cl ở gần nhau thì làm yếu nhau, như trong @sec:vec-dipole. Số không thì chính xác, vì nó do hình dạng mà có, không phải do độ dài của các mũi tên.
:::

::: answer exr:vec-nets
(a) và (c). Ở (b), hai hình vuông rơi vào cùng một mặt, và một mặt còn trống.
:::

::: solution exr:vec-nets
Chọn một hình vuông làm đáy, rồi gấp các hình còn lại lên trong đầu. Ở (a) và (c), cả sáu hình rơi vào sáu mặt khác nhau. Có 11 mẫu gấp được, nếu bạn không đếm các mẫu do quay hay soi gương mà có. Nếu muốn tìm đủ, hãy bắt đầu với những mẫu có bốn hình vuông thành một hàng.
:::

::: answer exr:vec-right-angle
Trong mặt phẳng: (−1; 3) và mọi bội của nó. Trong không gian: (1; −1; 1), hoặc một bội của nó.
:::

::: solution exr:vec-right-angle
1. Tích vô hướng là $ab\cos\theta$. Với mũi tên thì có thừa số thứ ba, là côsin, và ở 90° nó bằng không.
2. $3x + y = 0$, nên $y = -3x$. Mọi mũi tên $(x, -3x)$ đều được, và tất cả nằm trên một đường thẳng. Nói chung, $(-b, a)$ vuông góc với $(a, b)$, vì $-ab + ab = 0$.
3. Không cần phương trình: lấy tích có hướng. $(1, 1, 0)\times(0, 1, 1) = (1, -1, 1)$. Dùng phương trình: $x + y = 0$ và $y + z = 0$, nên $x = z = -y$. Thử lại: $1 - 1 + 0 = 0$ và $0 - 1 + 1 = 0$.
:::

::: answer exr:vec-salt-shells
5,640 Å, sáu ion mang điện tích cùng dấu. 6,306 Å, 24 ion mang điện tích trái dấu.
:::

::: solution exr:vec-salt-shells
Hãy đếm theo các bước dài $\frac a2$. Sau $1 + 1 + 1$, tổng các bình phương tiếp theo là 4, và chỉ có $(2, 0, 0)$ cho số ấy. Có ba trục và hai chiều, nên có sáu ion, ở cách $2 \times 2{,}820 = 5{,}640$ Å. Tổng kế tiếp là $5 = 4 + 1 + 0$, ở cách $2{,}820\sqrt5 = 6{,}306$ Å. Các số 2, 1 và 0 xếp được theo sáu thứ tự, và hai số khác không có bốn cặp dấu. Như vậy là 24.

Mỗi bước $\frac a2$ làm điện tích đổi dấu. Hai bước đưa đến điện tích cùng dấu, còn ba bước, $2 + 1$, đưa đến điện tích trái dấu.
:::

::: answer exr:vec-rutile
1,982 Å và 1,947 Å, và góc là 90°.
:::

::: solution exr:vec-rutile
Các trục vuông góc với nhau, nên bạn nhân mỗi phần với cạnh của nó. O thứ nhất ở (1,401; 1,401; 0) và O thứ hai ở (−0,895; 0,895; 1,480), tính bằng Å. Các độ dài là $1{,}4013\sqrt2 = 1{,}982$ và $\sqrt{0{,}801 + 0{,}801 + 2{,}189} = 1{,}947$. Tích vô hướng là $-1{,}254 + 1{,}254 + 0 = 0$.

Góc đúng bằng 90°, dù phần 0,3051 là số nào. O thứ nhất có hai thành phần bằng nhau, còn O thứ hai có hai thành phần bằng nhau nhưng trái dấu.
:::

::: answer exr:vec-two-diagonals
Câu có căn bậc hai. Từ A đến C là 4,506 Å, và từ D đến B là 7,80 Å.
:::

::: solution exr:vec-two-diagonals
Bạn ấy đã dùng định lí Pythagoras trên một mặt đáy có góc 120°. Còn thiếu số hạng của cạnh nghiêng. Với @eq:vec-ice và $z = 0$, bước (1; 1) cho $1 + 1 - 1 = 1$, nên $d = a$. Bước (1; −1) cho $1 + 1 + 1 = 3$, nên $d = a\sqrt3 = 7{,}80$ Å. Bình phương thì không có dấu, nhưng tích $xy$ thì có.

Bạn thấy đường chéo ngắn ngay trong hình. Ở B, góc là 60°, và hai cạnh ở đó bằng nhau. Vậy tam giác A, B, C có ba cạnh bằng nhau.
:::

::: answer exr:vec-cube-angles
35,26°, 54,74° và 60°. Hai góc đầu cộng lại được 90°.
:::

::: solution exr:vec-cube-angles
1. $(1, 1, 0)\cdot(1, 1, 1) = 2$, và các độ dài là $\sqrt2$ và $\sqrt3$. $\cos\theta = 2/\sqrt6 = 0{,}8165$, nên góc là 35,26°.
2. $(0, 0, 1)\cdot(1, 1, 1) = 1$ và $\cos\theta = 1/\sqrt3$, nên góc là 54,74°. Cạnh đứng, đường chéo của đáy và đường chéo dài nằm trong cùng một mặt phẳng. Cạnh đứng làm với đáy góc 90°, và đường chéo dài chia góc này ra làm hai.
3. $(1, 1, 0)\cdot(1, 0, 1) = 1$ và $\cos\theta = \frac12$, nên góc là 60°. Đường nối hai đầu của hai đường chéo là đường chéo của một mặt thứ ba. Tam giác ấy có ba cạnh bằng nhau.

Hai lần 54,74° là 109,47°. Cạnh của hình lập phương nằm chính giữa hai liên kết của methane trong hình lập phương ấy.
:::

::: answer exr:vec-three-chains
Các độ xoắn là +60°, −45° và +135°. Danh sách là của hình (c). Với hình (b), có thể lấy D ở (1; −1; 1).
:::

::: solution exr:vec-three-chains
1. Ở (a), bạn quay cùng chiều kim đồng hồ khi đi từ A đến D, và ở (c) cũng vậy. Ở (b), bạn quay ngược chiều.
2. Các mũi tên là $\mathbf{a} = (-1, 0, 0)$, $\mathbf{b} = (0, 0, 1)$ và $\mathbf{c} = (-1, 1, 0)$. Vậy $\mathbf{m} = (0, 1, 0)$ và $\mathbf{n} = (-1, -1, 0)$. Côsin là $-1/\sqrt2$, và góc là 135°. $\mathbf{a}\cdot\mathbf{n} = +1$, nên dấu là dấu cộng.
3. Mũi tên từ C đến D phải có hai phần dài bằng nhau dọc theo trục thứ nhất và trục thứ hai. Hãy thử (1; −1; 0), tức là D ở (1; −1; 1). Khi đó $\mathbf{n} = (1, 1, 0)$, côsin là $+1/\sqrt2$, và $\mathbf{a}\cdot\mathbf{n} = -1$. Đó là −45°. Bạn có thể kéo dài mũi tên, hoặc thêm một phần bất kì dọc theo trục thứ ba. Độ xoắn vẫn thế.
:::

::: answer exr:vec-graphite
1,423 Å trong lớp, và 3,356 Å từ lớp này đến lớp kia.
:::

::: solution exr:vec-graphite
1. Với @eq:vec-ice và $z = 0$: $\frac19 + \frac49 - \frac29 = \frac13$. Vậy $d = 2{,}464/\sqrt3 = 1{,}423$ Å. Nếu thiếu số hạng của cạnh nghiêng, bạn sẽ được 1,84 Å, quá dài so với một liên kết giữa hai nguyên tử carbon.
2. Các nguyên tử thuộc loại thứ nhất ở (0; 0), ở (1; 1) và ở (0; 1). Các mũi tên đến chúng là $(-\frac13, -\frac23)$, $(\frac23, \frac13)$ và $(-\frac13, \frac13)$. Các phần thứ nhất cộng lại bằng không, và các phần thứ hai cũng vậy. Ba độ dài bằng nhau, và ba mũi tên bằng nhau có tổng bằng không thì làm với nhau các góc 120°.
3. $6{,}711/2 = 3{,}356$ Å gấp 2,4 lần một liên kết. Không có liên kết nào đi từ lớp này sang lớp kia, và những mảnh mỏng có thể bong ra. Cây bút chì để chúng lại trên giấy. Khoảng cách không phải là bằng chứng, nhưng nó phù hợp.
:::

::: answer exr:vec-best-three
$3 + 2\,(\cos\theta_{12} + \cos\theta_{13} + \cos\theta_{23}) \ge 0$. Trung bình của ba côsin là $-\frac12$ hoặc hơn.
:::

::: solution exr:vec-best-three
1. Bình phương của tổng có chín tích. Ba tích bằng 1, và sáu tích còn lại là ba cặp, mỗi cặp được đếm hai lần. Bình phương không âm, và từ đó có dòng ở phần đáp án.
2. Góc rộng hơn 120° có côsin nhỏ hơn $-\frac12$. Ba góc như thế sẽ có các côsin cộng lại nhỏ hơn $-\frac32$.
3. Tổng bằng $-\frac32$ khi bình phương bằng không, tức là khi $\mathbf{a} + \mathbf{b} + \mathbf{c} = 0$. Khi đó $\mathbf{c} = -\mathbf{a} - \mathbf{b}$, và mũi tên này nằm trong mặt phẳng của hai mũi tên kia. Độ dài của nó phải bằng 1: $1 + 1 + 2\cos\theta_{12} = 1$, nên $\theta_{12} = 120°$. Với các cặp khác cũng vậy.
:::

::: answer exr:vec-quartz
2,65 g/cm³. Nếu quên các trục nghiêng thì 2,29 g/cm³. Viên sỏi có 2,65 g/cm³.
:::

::: solution exr:vec-quartz
1. Đáy là $4{,}9135^2 \times \sin 120° = 20{,}91$, tính bằng $\text{Å}^2$, và thể tích là $20{,}91 \times 5{,}4050 = 113{,}0$, tính bằng $\text{Å}^3$. Đó là $113{,}0 \times 10^{-24}$ cm³. Khối lượng là $3 \times 60{,}08/N_\mathrm{A} = 2{,}993 \times 10^{-22}$ g, với $N_\mathrm{A} = \const[4]{N_A}$. Khối lượng riêng là 2,65 g/cm³, và đó cũng là giá trị đo được [@handbookquartz].
2. Thể tích sẽ là $\qty{130.5}{Å^3}$ và khối lượng riêng là 2,29 g/cm³.
3. $34{,}2/12{,}9 = 2{,}65$ g/cm³. Một mảnh kính cửa sổ có khối lượng ấy sẽ làm tràn ra 13,7 mL. Bạn nhìn thấy được chênh lệch 0,8 mL, nên nó không phải là kính cửa sổ. Nhưng còn có những loại đá trong suốt khác và những loại thuỷ tinh khác. Khối lượng riêng không mâu thuẫn với thạch anh. Muốn chứng minh thì cần một tính chất thứ hai.
:::

::: answer exr:vec-ammonia-dipole
1,30 D cho mỗi mũi tên. Bằng không nếu phân tử phẳng.
:::

::: solution exr:vec-ammonia-dipole
1. Các phần hướng sang bên triệt tiêu nhau, còn ba cái bóng trên trục đứng cộng lại với nhau. Bóng của một liên kết là 0,3816 Å, và liên kết dài 1,0124 Å. Vậy mỗi mũi tên góp $0{,}3816/1{,}0124 = 0{,}377$ độ dài của nó, và $1{,}47/(3 \times 0{,}377) = 1{,}30$ D.
2. Trong một phân tử phẳng có ba góc bằng nhau, ba mũi tên cộng lại bằng không.
3. Cặp electron riêng ở phía trên nitơ, xa các nguyên tử hydrogen, và nó mang điện âm. Mũi tên đi từ âm đến dương. Vậy nó chỉ xuống dưới, cùng hướng với tổng của các liên kết. Khi đó các liên kết góp ít hơn 1,47 D, và 1,30 D là quá lớn đối với một liên kết N-H. Đó là phần của một liên kết khi bạn tính gộp cặp electron riêng vào các liên kết.
:::

::: answer exr:vec-methyl
2,26 Å khi thẳng hàng, và 2,48 Å sau khi quay 60°.
:::

::: solution exr:vec-methyl
Đặt liên kết C-C thẳng đứng. Côsin của 109,47° là $-\frac13$, nên mỗi H nằm xa hơn carbon của nó $1{,}09/3 = 0{,}3633$ Å. Hai mặt phẳng của các nguyên tử hydrogen cách nhau $1{,}53 + 2 \times 0{,}3633 = 2{,}257$ Å. Khi các H thẳng hàng, đó đã là khoảng cách cần tìm.

Mỗi H cách trục $1{,}09 \times \sqrt8/3 = 1{,}028$ Å. Sau khi quay 60°, nhìn dọc theo trục, hai vị trí và trục làm thành một tam giác có ba cạnh bằng nhau. Vậy bước sang bên cũng là 1,028 Å, và $d = \sqrt{2{,}257^2 + 1{,}028^2} = 2{,}48$ Å.

Khi thẳng hàng, các nguyên tử hydrogen gần nhau hơn 2,4 Å; khi đã quay thì chúng xa nhau hơn. Điều này phù hợp với hình dạng mà ethane ưa thích (@def:dep-newman). Nó không nói phép quay cần bao nhiêu năng lượng.
:::

::: answer exr:vec-n-arrows
180°, 120°, 109,47°. Với $n = 5$, công thức cho 104,48°, và không có năm mũi tên nào trong không gian đạt được góc ấy.
:::

::: hint exr:vec-n-arrows
Hãy tính bình phương của tổng mọi mũi tên. Với câu 3, hãy để một mũi tên đứng thẳng và nhìn các mũi tên khác từ trên xuống.
:::

::: solution exr:vec-n-arrows
1. Bình phương có $n$ tích bằng 1 và $n(n - 1)$ tích bằng $\cos\theta$. Từ $n + n(n - 1)\cos\theta \ge 0$, bạn có dòng của đề bài.
2. $-1$, $-\frac12$ và $-\frac13$. Carbon dioxide, boron trifluoride và methane.
3. $-\frac14$ và 104,48°. Cho một trong năm mũi tên đứng thẳng. Bốn mũi tên còn lại làm với nó cùng một góc, nên chúng xoè quanh nó trên một hình nón. Nhìn từ trên xuống, bạn thấy bốn mũi tên dài bằng nhau, và hai mũi tên bất kì lại phải làm với nhau cùng một góc. Trong một mặt phẳng, ba mũi tên làm được điều đó, còn bốn mũi tên thì không. Chứng minh bằng bình phương chỉ nói điều gì *không thể* xảy ra. Nó không hề hỏi các mũi tên có thể đi theo bao nhiêu chiều, nên nó không hứa rằng giá trị tốt nhất đạt được.
4. Không. Nước có hai liên kết chứ không phải năm, và góc của nó là do các electron của nó. Hai con số trùng nhau chưa phải là lời giải thích, khi chưa ai nói được số này liên quan gì đến số kia.
:::

::: answer exr:vec-turn-corner
Các cột là (0; 1; 0), (0; 0; 1) và (1; 0; 0). $(x, y, z)$ đi đến $(z, x, y)$.
:::

::: hint exr:vec-turn-corner
Mỗi cột nói một mũi tên đơn vị đi đến đâu. Bạn không cần côsin nào.
:::

::: solution exr:vec-turn-corner
1. Mũi tên thứ nhất đến chỗ của mũi tên thứ hai, nên cột thứ nhất là (0; 1; 0), và cứ thế:
$$ \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}. $$
2. Các hàng cho $(z, x, y)$. Mũi tên (1; 1; 1) đứng yên, vì nó là trục quay.
3. Ba phép quay 120° là một vòng trọn. $(x, y, z) \to (z, x, y) \to (y, z, x) \to (x, y, z)$.
4. H ở (1; 1; 1) đứng yên. H ở (1; −1; −1) đi đến (−1; 1; −1), H ở đó đi đến (−1; −1; 1), và H cuối cùng về lại chỗ đầu tiên. Vậy sau phép quay này, methane trông vẫn như cũ.
5. Tích hỗn tạp của các cột là $+1$, nên đó là phép quay. Đổi chỗ hai cột thì nó thành −1. Khi đổi chỗ cột thứ nhất và cột thứ ba, $(x, y, z)$ đi đến $(x, z, y)$. Đó là một tấm gương đứng giữa trục thứ hai và trục thứ ba.
:::

::: answer exr:vec-own-mirror
Tệp 1 và tệp 3 là cùng một phân tử ($T = +4$). Tệp 2 là ảnh trong gương ($T = -4$).
:::

::: hint exr:vec-own-mirror
Trước hết, hãy tính tích có hướng của các mũi tên đến Cl và Br. Khi đó chỉ còn lại một tích vô hướng.
:::

::: solution exr:vec-own-mirror
1. Tệp 1: $(1, -1, -1)\times(-1, 1, -1) = (2, 2, 0)$, và với F thì được $+4$. Tệp 2: $(1, 1, 1)\times(-1, -1, 1) = (2, -2, 0)$, và với F thì được $-4$. Tệp 3: $(1, 1, 1)\times(-1, 1, -1) = (-2, 0, 2)$, và với F thì được $+4$. Danh sách của tệp 1 và tệp 3 có những con số khác nhau cho F, Cl và H, vậy mà phân tử này chỉ là phân tử kia quay đi.
2. Khi H ở phía xa bạn, dấu cộng là ngược chiều kim đồng hồ (@ex:vec-alanine). Vậy F, Cl, Br đi ngược chiều kim đồng hồ ở tệp 1, và cùng chiều ở tệp 2. Nếu hình vẽ của bạn không khớp với điều này, hãy xem lại H nằm ở đâu.
3. Gọi hai H trong tệp 1 là $\ce{H_a}$, ở chỗ cũ của Br, và $\ce{H_b}$. Thứ tự F, Cl, $\ce{H_a}$ cho $+4$, và thứ tự F, Cl, $\ce{H_b}$ cho $-4$. Không ai nói được H nào đứng trước, nên cùng một phân tử có cả hai dấu. Con số không còn phân biệt được phân tử với ảnh của nó trong gương. Có một mặt phẳng đi qua F, C và Cl, và tấm gương đặt trong mặt phẳng này chỉ đổi chỗ hai H.
:::

::: answer exr:vec-ice-error
0,0073 Å. Khoảng cách thẳng đứng thay đổi 0,015 Å, các khoảng cách xiên 0,005 Å, góc 0,3°. Bốn khoảng cách bằng nhau khi $z = 0{,}0623$, và ở đó các góc không đúng bằng 109,47°.
:::

::: hint exr:vec-ice-error
Khi $z$ thay đổi thì cả hai nguyên tử của một cặp đều di chuyển, vì tệp chỉ có một $z$ cho tất cả. Chúng di chuyển ngược chiều nhau.
:::

::: solution exr:vec-ice-error
1. $0{,}001 \times 7{,}346 = 0{,}0073$ Å.
2. Khoảng cách thẳng đứng là $(\frac12 - 2z)\,c$. Khi $z$ tăng 0,001, nó ngắn đi hai lần 0,0073, tức là 0,0147 Å. Với một cặp xiên, hiệu độ cao là $2zc = 0{,}908$ Å, và hiệu này tăng 0,0147 Å. Nhưng phần lớn đường đi là sang bên cạnh, 2,602 Å. Chỉ một phần $0{,}908/2{,}755 = 0{,}33$ của thay đổi ấy vào đến khoảng cách, và đó là 0,005 Å. Vậy một khoảng cách ngắn đi và ba khoảng cách dài ra.
3. Côsin là $-0{,}908/2{,}755$, và góc là 109,24°. Với $z$ mới, góc là 109,53°. Thay đổi là 0,29°.
4. Cho hai bình phương bằng nhau: $(\frac12 - 2z)^2c^2 = \frac{a^2}3 + 4z^2c^2$. Các bình phương của $z$ triệt tiêu, và $z = \frac18 - \frac{a^2}{6c^2} = 0{,}0623$. Khi đó cả bốn khoảng cách là 2,758 Å. Các góc là 109,38° và 109,56°. Muốn có 109,47° thì chính cái hộp phải có hình dạng khác, với $c/a = \sqrt{8/3} = 1{,}6330$. Trong nước đá, tỉ số ấy là 1,6303.
:::
