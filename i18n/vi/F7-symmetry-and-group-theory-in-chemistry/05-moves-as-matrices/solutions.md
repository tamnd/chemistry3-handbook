---
title: Lời giải
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/solutions.md
source_hash: 05565ce2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtx-columns
1. A là phép quay một phần tư vòng quanh $z$, thuận chiều kim đồng hồ: $x$ đi đến $-y$, và $y$ đi đến $x$. Nói cách khác, đó là $C_4^3$. B là phép nghịch đảo. C là phép gương có gương chứa $z$ và đường thẳng ở 45° giữa $x$ và $y$: hai mũi tên này đổi chỗ cho nhau. D là $S_3$: quay 120°, và $z$ quay ngược lại.
2. Mũi tên $y$ đi đến $-y$, và $z$ đi đến $-z$. Vậy đường chéo là 1; −1; −1, và mọi số khác là số không.
3. Phép gương, vì hai số trên đường chéo đối nhau. Mũi tên $x$ đi đến (0,6; 0,8), tức là ở 53°. Đường gương đứng ở một nửa góc này, khoảng 27°.
4. Mũi tên $y$ đi đến (1; 1). Trước nó dài một bước, bây giờ nó dài 1,41 bước. Muốn thế thì phân tử phải giãn ra. Đó không phải là một phép.
:::

::: answer chk:mtx-multiply
1. Hình thứ hai. Trong $\sigma_xC_4$, phép quay làm trước. Nó đưa $x$ đến $y$, rồi phép gương đảo ngược $y$ biến thành $-y$. Vậy cột thứ nhất là (0; −1), nhưng trong hình là (0; 1). Có người đã nhân theo thứ tự kia.
2. $C_3^2$. Các hàng là $(-\tfrac12; \tfrac{\sqrt3}{2})$ và $(-\tfrac{\sqrt3}{2}; -\tfrac12)$, tức là phép quay 240°.
3. Có. $1 \times 1 = 1$ đúng ở mọi ô. Đó là bộ nhỏ nhất có thể có, và nó sẽ đứng ở dòng đầu trong mỗi bảng của Chương 6.
4. Mọi ô có hai phép gương. $2 \times 2$ là 4, nhưng hai phép gương làm thành một phép quay hoặc $E$, mà những phép này có số 1.
:::

::: answer chk:mtx-other-things
1. Các cột là (1; 0; 0; 0), (0; 0; 1; 0), (0; 1; 0; 0) và (0; 0; 0; 1). Ma trận có 12 số không. Tổng đường chéo là 2: hai nguyên tử ở lại.
2. Một nguyên tử sẽ đến hai chỗ cùng một lúc. Không phép nào làm được thế.
3. Ba ô vuông nhỏ trên đường chéo, vì mọi nguyên tử đều ở lại. Trong mỗi ô là ma trận của $\sigma(yz)$: −1; 1; 1 trên đường chéo.
4. Năm nguyên tử với ba mũi tên làm thành 15 hàng và 225 số.
:::

::: answer chk:mtx-trace
1. $C_3$: chỉ boron ở lại, và $1 \times 0 = 0$. $C_2$: boron và một nguyên tử fluorine ở lại, và $2 \times (-1) = -2$. $\sigma_\mathrm{h}$: cả bốn ở lại, và $4 \times 1 = 4$. $\sigma_\mathrm{v}$: boron và một nguyên tử fluorine ở lại, và $2 \times 1 = 2$.
2. 2; −1 và 0. Trong mọi phép của ammonia, mũi tên $z$ đứng yên và cho 1. Hãy bớt nó khỏi 3; 0 và 1.
3. Tổng là 0 và dấu là dấu cộng. Đó là phép quay với $2\cos\theta + 1 = 0$, tức là $C_3$ hoặc đường về của nó, quanh một trục nằm nghiêng nào đó.
4. Không. Mọi phép của một lớp có cùng một tổng. Vậy hai phép gương ấy thuộc hai lớp.
:::

::: answer chk:mtx-blocks
1. A có ba khối, mỗi khối một số. B có một khối ba hàng. C có hai khối: một khối một hàng và một khối hai hàng. D có hai khối hai hàng: hàng 1 và hàng 3 thuộc về nhau, hàng 2 và hàng 4 cũng thế. Hãy xếp các hàng và các cột theo thứ tự 1, 3, 2, 4, và bạn sẽ thấy.
2. Không. Trong B, các hướng là ba nguyên tử, và theo những hướng này thì không có khối nào. Theo các hướng của ba hình mẫu thì có hai khối. Một bộ *có thể* cắt được hay không là câu hỏi cho mọi hướng.
3. (1; 1) và (1; −1). Phép quay nửa vòng đổi chỗ hai nguyên tử. Hình mẫu thứ nhất đứng yên, còn hình mẫu thứ hai quay ngược lại và có số −1.
4. 6. Tổng của một bộ là tổng của các khối cộng lại.
:::

## Những bước đầu tiên

::: answer exr:mtx-ask-the-arrows
(a) Các hàng là (0; −1; 0), (1; 0; 0), (0; 0; 1). (b) Các hàng là (1; 0; 0), (0; 0; −1), (0; 1; 0). (c) Như $C_3$, với −1 ở phía dưới bên phải. (d) (−2; 1; 3) và (1; −3; 2). Số dọc theo trục giữ nguyên.
:::

::: solution exr:mtx-ask-the-arrows
(a) $x$ đi đến $y$: cột là (0; 1; 0). $y$ đi đến $-x$: cột là (−1; 0; 0). $z$ đứng yên.

(b) $x$ đứng yên. $y$ đi đến $z$: cột là (0; 0; 1). $z$ đi đến $-y$: cột là (0; −1; 0).

(c) $S_3$ là quay 120° rồi soi gương ngang $z$. Các mũi tên $x$ và $y$ nằm trong gương, nên với chúng chỉ có phép quay là đáng kể. Mũi tên $z$ quay ngược lại.
$$ \mathsf{D}(S_3) = \begin{pmatrix} -\tfrac12 & -\tfrac{\sqrt3}{2} & 0 \\ \tfrac{\sqrt3}{2} & -\tfrac12 & 0 \\ 0 & 0 & -1 \end{pmatrix} $$

(d) Với (a), hàng nhân cột cho $-2$, $1$, $3$, và với (b) cho $1$, $-3$, $2$. Phép quay quanh $z$ không làm thay đổi độ cao so với mặt phẳng của $x$ và $y$, nên số thứ ba giữ nguyên. Ở (b), đó là số thứ nhất.
:::

::: answer exr:mtx-ten-sums
(a) 1,618; −0,618; 2,414; −0,382; 0,414; 0,732. (b) $C_3$; phép gương; $S_4$; $C_8$. (c) Đó sẽ là phép quay 41,4°.
:::

::: solution exr:mtx-ten-sums
(a) Dùng @prop:mtx-trace-of-moves: $2\cos 72° + 1 = 1{,}618$; $2\cos 144° + 1 = -0{,}618$; $2\cos 45° + 1 = 2{,}414$; $2\cos 72° - 1 = -0{,}382$; $2\cos 45° - 1 = 0{,}414$; $2\cos 30° - 1 = 0{,}732$.

(b) Dấu cộng nghĩa là phép quay, với $\cos\theta = (\chi - 1)/2$. Dấu trừ nghĩa là phép quay phản xạ, với $\cos\theta = (\chi + 1)/2$. Tổng 0 và dấu cộng: $\cos\theta = -\tfrac12$, vậy là 120°. Tổng 1 và dấu trừ: $\cos\theta = 1$, vậy là 0° và phép gương. Tổng −1 và dấu trừ: $\cos\theta = 0$, vậy là 90°, tức là $S_4$. Tổng 2,414 và dấu cộng: 45°.

(c) $\cos\theta = 0{,}75$, vậy $\theta = 41{,}4°$. Góc này nằm giữa $C_9$ có 40° và $C_8$ có 45°. Nếu bạn làm đi làm lại, 41,4° không khép kín một vòng sau 8 hay 9 bước. Các số của chương trình không chính xác, hoặc thứ ấy không phải là một phép của phân tử.
:::

::: answer exr:mtx-ethene-stays
(b) $E$ 6; $C_2(z)$ 2; $C_2(y)$ 0; $C_2(x)$ 0; $i$ 0; $\sigma(xy)$ 0; $\sigma(xz)$ 2; $\sigma(yz)$ 6. (c) Theo cùng thứ tự: 18; −2; 0; 0; 0; 0; 2; 6.
:::

::: solution exr:mtx-ethene-stays
(a) Từ đầu mũi tên $x$, bạn thấy trọn phân tử phẳng, với $z$ thẳng đứng và $y$ sang phải: một nguyên tử carbon ở trên và một ở dưới, mỗi nguyên tử có hai nguyên tử hydrogen. Từ đầu mũi tên $z$, bạn nhìn dọc theo liên kết đôi. Nguyên tử carbon phía trên che khuất nguyên tử phía dưới, và hai nguyên tử hydrogen phía trên che khuất hai nguyên tử phía dưới. Bạn thấy một đường thẳng H, C, H.

(b) Trục $z$ đi qua cả hai nguyên tử carbon và không qua nguyên tử hydrogen nào, nên $C_2(z)$ giữ lại hai nguyên tử. Các trục $x$ và $y$ đi qua điểm giữa của liên kết đôi, nơi không có nguyên tử nào. Ở tâm cũng không có nguyên tử nào cho $i$. Gương $\sigma(xy)$ đứng cắt ngang liên kết và không chứa gì. Gương $\sigma(xz)$ chứa liên kết và hai nguyên tử carbon. Gương $\sigma(yz)$ là mặt phẳng phân tử.

(c) Mỗi nguyên tử cho 3 với $E$, cho −1 với phép quay nửa vòng, và cho 1 với phép gương: $6 \times 3$; $2 \times (-1)$; 0; 0; 0; 0; $2 \times 1$ và $6 \times 1$.
:::

::: answer exr:mtx-three-fingers
(a) Ngón cái chỉ vào mặt bạn, ngón trỏ sang trái, ngón giữa xuống dưới. (b) Ngón cái chỉ lên trên, ngón trỏ vào mặt bạn, ngón giữa sang phải. (e) Phép quay 120° quanh đường thẳng đi xa như nhau sang phải, lên trên và về phía bạn.
:::

::: solution exr:mtx-three-fingers
(a) Sau $R$, ngón cái chỉ lên trên, ngón trỏ sang trái, còn ngón giữa vẫn chỉ vào mặt bạn. Sau đó $Q$ đưa "lên trên" đến "về phía mặt bạn", để yên "sang trái", và đưa "về phía mặt bạn" đến "xuống dưới".

(b) Sau $Q$, ngón cái vẫn chỉ sang phải, ngón trỏ chỉ vào mặt bạn và ngón giữa xuống dưới. Sau đó $R$ đưa "sang phải" đến "lên trên", để yên "về phía mặt bạn", và đưa "xuống dưới" đến "sang phải".

(c) Hãy viết ngón cái, ngón trỏ và ngón giữa chỉ đi đâu:
$$ \mathsf{D}(QR) = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix}, \qquad \mathsf{D}(RQ) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$

(d) Bạn thấy ngón cái như một điểm, vì nó chỉ thẳng vào bạn. Ngón trỏ chỉ sang trái và ngón giữa chỉ xuống dưới. Người bạn đứng bên phải nhìn bàn tay bạn từ bên cạnh và thấy mặt bạn ở *bên trái* bàn tay. Vậy với người ấy, ngón cái chỉ sang trái và ngón giữa chỉ xuống dưới. Ngón trỏ chỉ ra xa người ấy, và bạn vẽ cho nó một vòng rỗng.

(e) Tổng đường chéo là 0, và không có gương nào được dùng. Vậy đó là phép quay 120°. Các mũi tên được đưa đi theo một vòng, $x$ đến $y$ đến $z$ đến $x$. Đường thẳng cách đều cả ba mũi tên, đi qua (1; 1; 1), đứng yên. Tích thứ nhất cũng là phép quay 120°, quanh đường thẳng đi qua (1; −1; 1).
:::

## Cần nghĩ thêm

::: answer exr:mtx-two-mirrors
(b) Phép quay góc $2(\beta - \alpha)$, từ gương thứ nhất về phía gương thứ hai. (c) Nó quay theo chiều kia. (d) $C_3$.
:::

::: solution exr:mtx-two-mirrors
(a) Phép gương ở $\alpha$ đứng bên phải:
$$ \begin{pmatrix} \cos 2\beta & \sin 2\beta \\ \sin 2\beta & -\cos 2\beta \end{pmatrix}\begin{pmatrix} \cos 2\alpha & \sin 2\alpha \\ \sin 2\alpha & -\cos 2\alpha \end{pmatrix} . $$
Số ở phía trên bên trái là $\cos 2\beta\cos 2\alpha + \sin 2\beta\sin 2\alpha = \cos(2\beta - 2\alpha)$. Số ở phía dưới bên trái là $\sin 2\beta\cos 2\alpha - \cos 2\beta\sin 2\alpha = \sin(2\beta - 2\alpha)$. Cột thứ hai cho $-\sin(2\beta - 2\alpha)$ và $\cos(2\beta - 2\alpha)$.

(b) Đây là @eq:mtx-turn với $\theta = 2(\beta - \alpha)$. Đó lại là @prop:kal-two-mirrors, lần này chỉ dùng toàn cosin và sin.

(c) $\alpha$ và $\beta$ đổi chỗ cho nhau, và góc có thêm dấu trừ.

(d) Trước $\sigma_2$ ở 120°, sau $\sigma_1$ ở 0°. Góc là $2(0° - 120°) = -240°$, và góc này cũng là 120°. Vậy $\sigma_1\sigma_2 = C_3$, đúng như cái bảng của Chương 4 nói.
:::

::: answer exr:mtx-methane-atoms
(a) $C_3$: 1 ở lại, 2 đến 3, 3 đến 4, 4 đến 2. $C_2$: 1 và 4 đổi chỗ, 2 và 3 đổi chỗ. $S_4$: 1 đến 3, 3 đến 4, 4 đến 2, 2 đến 1. $\sigma_\mathrm{d}$: 1 và 4 ở lại, 2 và 3 đổi chỗ. (c) $E$ 4; $C_3$ 1; $C_2$ 0; $S_4$ 0; $\sigma_\mathrm{d}$ 2. (d) 3; 0; −1; −1; 1: lần nào cũng ít hơn một.
:::

::: solution exr:mtx-methane-atoms
(a) Hãy đặt các số của mỗi đỉnh vào quy tắc. Với $C_3$, đỉnh 2, tức là (1; −1; −1), đi đến (−1; 1; −1), và đó là đỉnh 3. Các đỉnh kia cũng làm như vậy.

(b) Mỗi cột có số 1 ở nơi nguyên tử đến.
$$ C_3\!: \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \quad C_2\!: \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} \quad S_4\!: \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \quad \sigma_\mathrm{d}\!: \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} $$

(c) và (d) Các tổng đếm những nguyên tử ở lại. Với các mũi tên, hãy dùng bảng ở dưới @prop:mtx-trace-of-moves. Ở lớp nào thì các nguyên tử cũng nhiều hơn các mũi tên một đơn vị. Đơn vị ấy là hình mẫu (1; 1; 1; 1), không phép nào làm nó thay đổi. Vậy bộ của bốn nguyên tử trông như số 1 và bộ của $x$, $y$, $z$ ghép lại, giống như ở ammonia. Các tổng chưa chứng minh điều này, vì ta chưa biết các tổng bằng nhau có nghĩa là các bộ bằng nhau hay không. Chương 6 và Chương 7 sẽ trở lại với câu hỏi này.
:::

::: answer exr:mtx-sf6-arrows
(a) 21. (b) Theo thứ tự trong đề bài: 21; 0; −1; 3; −3; −3; 0; 3; −1; 5. (c) Tổng cộng là 48, và kết quả là 1.
:::

::: solution exr:mtx-sf6-arrows
(b) Hãy đếm những nguyên tử ở lại, rồi nhân.

| Lớp | Số nguyên tử ở lại | Tổng cho ba mũi tên | Tổng cho 21 mũi tên |
| ------ | --- | --- | --- |
| $E$ | 7 | 3 | 21 |
| $8C_3$ | 1 | 0 | 0 |
| $6C_2'$ | 1 | −1 | −1 |
| $6C_4$ | 3 | 1 | 3 |
| $3C_2$ | 3 | −1 | −3 |
| $i$ | 1 | −3 | −3 |
| $8S_6$ | 1 | 0 | 0 |
| $6\sigma_\mathrm{d}$ | 3 | 1 | 3 |
| $6S_4$ | 1 | −1 | −1 |
| $3\sigma_\mathrm{h}$ | 5 | 1 | 5 |

Một gương $\sigma_\mathrm{h}$ chứa hai trục, nghĩa là bốn nguyên tử fluorine và nguyên tử lưu huỳnh. Một gương $\sigma_\mathrm{d}$ chứa một trục có hai nguyên tử fluorine, và nguyên tử lưu huỳnh. Với $S_4$, hai nguyên tử fluorine trên trục đổi chỗ cho nhau.

(c) $21 + 0 - 6 + 18 - 9 - 3 + 0 + 18 - 6 + 15 = 48$, và $48/48 = 1$. Con số này cho biết có bao nhiêu hình mẫu của 21 mũi tên mà không phép nào làm thay đổi. Có một: cả sáu nguyên tử fluorine đi ra ngoài một đoạn dài bằng nhau.
:::

::: answer exr:mtx-benzene-numbers
(a) 1296 và 31 104. (b) Khoảng 8,6 giờ không nghỉ. (c) 2592. (d) Mười hai.
:::

::: solution exr:mtx-benzene-numbers
(a) Mười hai nguyên tử với ba mũi tên cho 36 hàng. $36^2 = 1296$, và $24 \times 1296$ là 31 104.

(b) $31104/3600 = 8{,}64$. Đó là một ngày làm việc dài cho một phân tử.

(c) Mỗi nguyên tử đi đến một chỗ, nên mỗi ma trận có mười hai ô vuông nhỏ có số, mỗi ô chín số. $24 \times 12 \times 9 = 2592$, tức là một phần mười hai của tất cả.

(d) Mỗi lớp trong mười hai lớp một tổng. $31104/12 = 2592$, vậy ứng với mỗi con số bạn cần là 2592 số trong cả bộ. Và mỗi số trong mười hai số ấy, bạn tìm được bằng cách nhìn vào mô hình.
:::

::: answer exr:mtx-phone
(a) 0,9903; 0,1392; −0,1392; 0,9903. (b) Đến (2189; 1207): nhô ra 189 điểm ở bên phải, và thấp hơn mép trên cũ 293 điểm. (c) Mũi tên ngắn đi 0,015%, và góc ảnh lệch khoảng 2 điểm. (d) Còn lại 72% số điểm.
:::

::: solution exr:mtx-phone
(a) Bạn cần phép quay −8°. $\cos 8° = 0{,}9903$ và $\sin 8° = 0{,}1392$. Trong @eq:mtx-turn, dấu trừ xuống phía dưới bên trái.

(b) $0{,}9903 \times 2000 + 0{,}1392 \times 1500 = 2189$ và $-0{,}1392 \times 2000 + 0{,}9903 \times 1500 = 1207$. Góc cũ ở 2000 và 1500.

(c) Với 0,99 và 0,14, độ dài của cột thứ nhất là $\sqrt{0{,}99^2 + 0{,}14^2} = 0{,}99985$. Góc ảnh đi đến (2190; 1205), cách chỗ đúng 2,2 điểm. Làm một lần thì bạn khó mà thấy. Nhưng nếu một chương trình quay bức ảnh nhiều lần, mỗi lần một góc nhỏ, và lần nào cũng làm tròn, thì các sai số cộng dồn lại.

(d) Sau phép quay, bốn góc hẹp của khung cũ bị trống, và điện thoại phải cắt chúng đi. Phần còn lại được phóng to bằng màn hình, nên mọi thứ trông lớn hơn. Để tìm kích thước, hãy nghĩ ngược lại. Khung mới có kích thước bằng $s$ lần khung cũ, và nó phải nằm trong bức ảnh đã quay. Góc của nó vươn đến $s(2000\sin 8° + 1500\cos 8°)$ về phía cạnh dài, và số này nhiều nhất chỉ được là 1500. Vậy $s = 0{,}850$. Cặp cạnh kia cho phép 0,914, nên không cần để ý. Phần số điểm còn lại là $s^2 = 0{,}72$.
:::

::: answer exr:mtx-pixels
(a) Đến (0; 0) và (3; 3). Điểm (2; 2) đứng yên. (b) Các hàng là (0; 1) và (−1; 0), rồi cộng thêm 0 và 4. Các hàng điểm được đếm từ trên xuống. (c) $(4 - c;\ 4 - r)$. (d) $(r;\ N - 1 - c)$, và trở lại bằng $(N - 1 - r;\ c)$.
:::

::: solution exr:mtx-pixels
(a) Điểm (4; 0) ở phía trên bên phải. Nó đi đến phía trên bên trái, và điều đó đúng với phép quay một phần tư vòng ngược chiều kim đồng hồ. Một điểm đứng yên nếu $c = r$ và $r = 4 - c$, vậy $c = r = 2$, tức là điểm giữa.

(b) $c$ mới là $0 \cdot c + 1 \cdot r + 0$, và $r$ mới là $-1 \cdot c + 0 \cdot r + 4$. Với những trục có $y$ hướng lên trên, các hàng này là phép quay thuận chiều kim đồng hồ. Nhưng mũi tên của các hàng điểm chỉ *xuống dưới*. Nếu bạn nhìn tờ giấy từ mặt sau, hoặc nếu bạn soi gương một trục, thì mọi phép quay đều đổi chiều. Hai số được cộng thêm là cần thiết, vì gốc toạ độ của chương trình nằm ở góc chứ không nằm ở giữa.

(c) $(c; r)$ đi đến $(r; 4 - c)$, rồi đến $(4 - c; 4 - r)$. Mỗi số được đếm từ phía bên kia.

(d) Với $N$ điểm, cột cuối cùng mang số $N - 1$. Để đi trở lại, hãy giải quy tắc: nếu $c' = r$ và $r' = N - 1 - c$ thì $c = N - 1 - r'$ và $r = c'$.
:::

::: answer exr:mtx-whole-numbers
(b) −1 ở cả hai. (c) Các hàng là (1; −1) và (1; 0), và bình phương của nó là $C_3$. (d) Chỉ có các phép quay 180°, 120°, 90° và 60°, và $E$.
:::

::: solution exr:mtx-whole-numbers
(a) Các mũi tên $a$, $b$ và $-a-b$ dài bằng nhau và đứng ở 0°, 120° và 240°, như ba nguyên tử hydrogen của ammonia. Phép quay 120° đưa $a$ đến $b$: cột là (0; 1). Nó đưa $b$ đến $-a-b$: cột là (−1; −1). Các hàng là (0; −1) và (1; −1).

(b) $0 + (-1) = -1$. Trong @fig:mtx-ammonia-six, đó là $-\tfrac12 - \tfrac12 = -1$. Theo @eq:mtx-trace, tổng không đổi khi các trục đổi. Trong phần chứng minh, không ai nói rằng các trục mới phải vuông góc.

(c) Phép quay 60° đưa $a$ đến $a + b$, và đưa $b$ đến $-a$. Vậy các cột là (1; 1) và (−1; 0). Tích của nó với chính nó có các hàng (0; −1) và (1; −1). Đó là $C_3$.

(d) Tổng đường chéo là số nguyên, và nó bằng $2\cos\theta$. Vậy $2\cos\theta$ là −2; −1; 0; 1 hoặc 2, và $\theta$ là 180°, 120°, 90°, 60° hoặc 0°. Với $C_5$ thì đó sẽ là $2\cos 72° = 0{,}618$, không phải số nguyên. Vì thế bạn thấy những viên gạch phẳng ba, bốn hoặc sáu cạnh lát kín được sàn nhà bằng những bước đơn giản, mà không thấy viên gạch đều năm cạnh nào. Một phân tử riêng lẻ không có những bước như thế, và nó có thể có $C_5$.
:::

## Khó hơn

::: hint exr:mtx-trace-product
Hãy viết tổng kép và đổi tên hai chữ dùng để đếm cho nhau. Với (c), hãy xem $\mathsf{B}\mathsf{C}$ là một ma trận.
:::

::: answer exr:mtx-trace-product
(b) Cả hai đều là tổng của $a_{ij}b_{ji}$ theo mọi $i$ và $j$. (c) Với $x$ và $y$, $\sigma_1\sigma_2C_3 = C_3^2$ có tổng −1, còn $\sigma_2\sigma_1C_3 = E$ có tổng 2. (d) Hai tổng bằng nhau.
:::

::: solution exr:mtx-trace-product
(a) Hàng $i$ nhân cột $i$: $(\mathsf{A}\mathsf{B})_{ii} = \sum_j a_{ij}b_{ji}$. Vậy $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \sum_i\sum_j a_{ij}b_{ji}$.

(b) Cũng như thế, $\operatorname{tr}(\mathsf{B}\mathsf{A}) = \sum_i\sum_j b_{ij}a_{ji}$. Các chữ $i$ và $j$ chỉ dùng để đếm. Hãy gọi chữ thứ nhất là $j$ và chữ thứ hai là $i$, và bạn có $\sum_j\sum_i a_{ij}b_{ji}$. Đó vẫn là $n^2$ tích ấy, xếp theo thứ tự khác.

(c) Hãy xem $\mathsf{B}\mathsf{C}$ là một ma trận. Theo (b), nó được đổi chỗ với $\mathsf{A}$. Vậy ba thừa số được đi theo một vòng tròn. Với phần thứ hai, hãy lấy $\sigma_1$, $\sigma_2$ và $C_3$ của ammonia. Theo cái bảng, $\sigma_1\sigma_2 = C_3$, nên $\sigma_1\sigma_2C_3 = C_3^2$ có tổng −1. Nhưng $\sigma_2\sigma_1 = C_3^2$, nên $\sigma_2\sigma_1C_3 = E$ có tổng 2.

(d) Nếu bạn đổi hàng và cột cho nhau, đường chéo vẫn ở chỗ cũ. Vậy một phép và đường về của nó có cùng một tổng, trong mọi bộ gồm các phép quay và phép gương, kể cả khi chúng không thuộc cùng một lớp.
:::

::: hint exr:mtx-square-set
Với (d), hãy tìm một đường thẳng mà phép nào cũng đưa về chính nó. Những phép nào phá hỏng các đường ở 0° và 90°? Phần còn lại phải là một nhóm, nên bậc của nó là ước của 8.
:::

::: answer exr:mtx-square-set
(b) $C_4$ và $m_4$. (c) 2 cho $E$, −2 cho $C_2$, và 0 cho sáu phép còn lại. (d) Không. Hãy bỏ đi hai phép quay một phần tư vòng và hai phép gương.
:::

::: solution exr:mtx-square-set
(a) Viết theo các hàng. $E$: (1; 0), (0; 1). $C_4$: (0; −1), (1; 0). $C_2$: (−1; 0), (0; −1). $C_4^3$: (0; 1), (−1; 0). $m_1$: (1; 0), (0; −1). $m_2$: (0; 1), (1; 0). $m_3$: (−1; 0), (0; 1). $m_4$: (0; −1), (−1; 0).

(b)
$$ m_2m_1\!: \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = C_4, \qquad m_1C_4\!: \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix} = m_4 $$

(c) Các lớp là $E$; hai phép quay một phần tư vòng; $C_2$; $m_1$ và $m_3$; $m_2$ và $m_4$ (@exr:mtb-square-card). Ba lớp trong số đó có tổng 0, nên bộ này không giúp bạn phân biệt được ba lớp ấy.

(d) Phép gương $m_1$ chỉ để lại các đường ở 0° và 90°, mà phép quay một phần tư vòng lại đổi chỗ hai đường này. Vậy không có đường nào đứng yên với cả tám phép. Một nhóm nhỏ hơn có nhiều nhất bốn phép, vì bậc của nó là ước của 8. Riêng bốn phép quay thì không giúp được gì, vì phép quay một phần tư vòng dời mọi đường thẳng. Nhưng $E$, $C_2$, $m_1$ và $m_3$ giữ nguyên các đường ở 0° và 90°. Cả bốn ma trận chỉ có số trên đường chéo. Đó là nhóm của nước. Nếu thay $m_1$ và $m_3$ bằng $m_2$ và $m_4$, bạn được điều tương tự với các đường ở 45° và 135°.
:::

::: hint exr:mtx-one-by-one
Hãy dùng kết quả của một phép với $E$, và với đường về của nó. Với (b), những con số riêng lẻ làm được điều gì mà ma trận không làm được: có được đổi chỗ chúng cho nhau không?
:::

::: answer exr:mtx-one-by-one
(b) Hai: mọi phép là 1, hoặc 1 cho phép quay và −1 cho phép gương. (c) Bốn. (d) Đó lại là một bộ, với các tổng 2; −1; 0. Không có gì mới.
:::

::: solution exr:mtx-one-by-one
(a) Định nghĩa đòi hỏi $n(E) = 1$. Với đường về, $n(R)\,n(R^{-1}) = n(E) = 1$, nên $n(R)$ không bằng không. Một phép gương làm hai lần là $E$, nên $n(\sigma)^2 = 1$ và $n(\sigma) = \pm 1$.

(b) $\sigma_2 = C_3\sigma_1C_3^{-1}$ là phép gương $\sigma_1$ được phép quay đưa sang chỗ khác, và $\sigma_3$ cũng có theo cách ấy: các phép gương thuộc cùng một lớp. Những con số riêng lẻ thì đổi chỗ được cho nhau, nên $n(QRQ^{-1}) = n(Q)\,n(R)\,n(Q)^{-1} = n(R)$, và mọi phép của một lớp có cùng một số. Mỗi phép quay là tích của hai phép gương, nên số của nó là $(\pm 1)^2 = 1$. Chỉ còn dấu của các phép gương là được chọn tự do, và cả hai cách chọn đều khớp với cả cái bảng. Như thế có hai bộ.

(c) Ở nước, $\sigma(xz)$ và $\sigma(yz)$ thuộc hai lớp, nên mỗi dấu đều được chọn tự do. $C_2$ là tích của chúng và nhận tích của hai dấu. Như thế có $2 \times 2 = 4$ bộ. Một chương trình thử mọi cách chọn dấu cho ammonia và cho nước cũng tìm được hai và bốn.

(d) Gọi $s(R)$ là dấu. Khi đó $s(Q)\mathsf{D}(Q)\,s(R)\mathsf{D}(R) = s(QR)\,\mathsf{D}(QR)$, vì các con số được phép đi xuyên qua một ma trận. Vậy các tích vẫn khớp. Các phép quay giữ tổng của mình là 2 và −1, còn phép gương có $-0 = 0$. Các tổng vẫn là các tổng cũ. Thật ra đó chính là bộ cũ, viết với các trục đã xoay đi 90°. Vậy một bộ nghèo nàn gồm các dấu biến một bộ thành một bộ. Ở đây nó cho một bộ cũ, nhưng ở Chương 6 đó là một cách nhanh để tìm một dòng còn thiếu của bảng.
:::
