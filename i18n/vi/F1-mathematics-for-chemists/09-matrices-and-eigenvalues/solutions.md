---
title: Lời giải
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/solutions.md
source_hash: 6bec8343
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eig-machine
1. Mũi tên đơn vị thứ nhất đi đến (2; 0), còn mũi tên thứ hai ở lại (0; 1). Một hình vuông trở thành một hình chữ nhật, rộng gấp đôi và cao như cũ.
2. Mũi tên (200; 100) là hai lần mũi tên (100; 50) của @fig:eig-machine. Vậy kết quả cũng gấp đôi: 171 α và 129 β. Tổng là 300, như lúc đầu.
3. Hãy cho các cột đi qua phép quay một lần nữa: (0; 1) đi đến (−1; 0), và (−1; 0) đi đến (0; −1). Kết quả có các cột (−1; 0) và (0; −1). Đó là phép quay 180°.
4. Quay trước: (1; 0) đi đến (0; 1), và tấm gương đưa nó đến (0; −1). Soi gương trước: (1; 0) giữ nguyên, và phép quay đưa nó đến (0; 1). Hai điểm cuối ngược nhau, nên thứ tự là quan trọng.
5. Cứ 100 phân tử của dạng này thì sau mười lăm phút thiếu mất 10. Chúng đã trở thành một chất thứ ba, hoặc đã ra khỏi cốc.
:::

::: answer chk:eig-stay
1. α tinh khiết, (1; 0), giữ nguyên hướng với thừa số 1, vì enzyme không động đến nó. β tinh khiết, (0; 1), giữ nguyên hướng với thừa số 0,5. Khi mọi con số ngoài đường chéo bằng không, các mũi tên đơn vị là các vectơ riêng, và các giá trị riêng nằm trên đường chéo.
2. Tổng của đường chéo là 7, và định thức là 12 − 2 = 10. Hai số có tổng ấy và tích ấy là 5 và 2. Với 5, hàng thứ nhất nói 4*x* + *y* = 5*x*, nên mũi tên là (1; 1). Với 2, nó nói *y* = −2*x*, nên mũi tên là (1; −2). Kiểm tra: (4 − 2; 2 − 6) = (2; −4), và đó là 2 (1; −2).
3. Tích cho thấy điều đó. Tổng thì đúng, 3 + 4 = 7. Nhưng tích là 12, còn định thức là 12 − 2 = 10. Người bạn đã đọc các giá trị riêng từ đường chéo và quên mất số 2 và số 1 ở bên cạnh. Các giá trị đúng là 5 và 2.
4. Hỗn hợp đứng yên có 35,5 α, nên lúc đầu phần dư là 14,5. Sau hai lần mười lăm phút, nó là 14,5 · 0,69² = 6,9, và cốc có 42,4 α và 57,6 β.
5. Hướng sang phải giữ nguyên với thừa số 1. Hướng lên trên giữ nguyên với thừa số −1: mũi tên vẫn nằm trên đường thẳng của nó và chỉ về phía ngược lại.
:::

::: answer chk:eig-modes
1. Điểm xuất phát (4; 4) tự nó là một mode, nên hai con lắc mãi mãi dao động cùng chiều, và không có gì được trao đổi. Với (4; −4), chúng mãi mãi dao động ngược chiều.
2. (0; 6) = 3 (1; 1) − 3 (1; −1). Hai phần cộng lại ở con lắc thứ hai và triệt tiêu ở con lắc thứ nhất.
3. Chỉ mode (1; −1) nhận ra điều đó, vì trong mode kia sợi dây không làm gì. Bây giờ hai tần số cách xa nhau hơn, nên hai mode lệch nhau nửa lần dao động sau một thời gian ngắn hơn. Sự trao đổi nhanh lên.
4. Chỉ ở dao động kéo dãn phản đối xứng, vì trong dao động đối xứng carbon đứng yên. Vậy với ¹³C, con số 2349 giảm xuống, còn 1333 giữ nguyên.
5. $\sqrt{1 + 2 \times 31{,}97/12{,}00} = 2{,}516$. Các nguyên tử ở ngoài càng nặng thì carbon càng phải chuyển động nhiều, và hai con số càng cách xa nhau.
:::

::: answer chk:eig-chain
1. A cho B $k_\mathrm{f}$, và B trả lại $k_\mathrm{r}$. Các cột là $(-k_\mathrm{f}; k_\mathrm{f})$ và $(k_\mathrm{r}; -k_\mathrm{r})$. Một giá trị riêng là 0, vì một bình kín có một trạng thái đứng yên. Định thức cũng nói như thế: $k_\mathrm{f}k_\mathrm{r} - k_\mathrm{f}k_\mathrm{r} = 0$.
2. 0; −0,10 và −0,15 mỗi phút. Phần có −0,10 tắt sau cùng. Ở đây bước *thứ nhất* là bước chậm, và sau một thời gian dài, A và B cùng giảm.
3. Hai mũi tên: 100 (0; 1; −1) + 100 (0; 0; 1). Không có A, nên mũi tên nhanh (3; −4; 1) không có trong đó.
4. Ma trận không thể thay đổi số phân tử. Mũi tên (3; −4; 1) ngắn dần, và khi mọi thứ đều nhỏ dần thì chỉ tổng bằng 0 mới giữ nguyên được. Mũi tên (0; 0; 1) không ngắn lại, nên tổng của nó là bao nhiêu cũng được.
5. $\mathrm{e}^{-0{,}0020\,t} = 0{,}01$ cho $t = \ln 100/0{,}0020 = 2303$ giây, khoảng 38 phút.
:::

::: answer chk:eig-levels
1. H₂⁺ có một electron ở mức thấp, và năng lượng giảm một $|\beta|$. He₂⁺ có hai electron ở dưới và một ở trên, nên 2 − 1 = 1, và năng lượng cũng giảm một $|\beta|$. Cả hai phải có một liên kết yếu hơn liên kết của H₂.
2. Điểm giữa là 2, và căn là $\sqrt{2^2 + 1{,}5^2} = 2{,}5$. Các mức mới là −0,5 và 4,5. Tổng là 4, như trước. Tích là −2,25, và định thức là $0 \cdot 4 - 1{,}5^2 = -2{,}25$.
3. Hàng thứ nhất nói $-1{,}5\,c_2 = -0{,}5\,c_1$, nên mũi tên là (3; 1). Các bình phương là 9 và 1, và các phần là 0,9 và 0,1.
4. Một nửa khoảng cách mới là cạnh huyền của tam giác, nên sự ghép nhiều nhất là 1,5. Nó lớn đúng như thế khi cạnh góc vuông kia bằng không, và khi ấy hai bên cao bằng nhau.
5. Tổng của đường chéo không thay đổi, nên trung bình ở nguyên chỗ cũ. Năng lượng giảm là nhờ các electron: chúng vào mức thấp trước, còn mức cao để trống.
:::

::: answer chk:eig-chains
1. Bảng thứ nhất và bảng thứ ba. Trong bảng thứ hai, ngoài đường chéo là 5 và −5, và chúng đối nhau chứ không bằng nhau.
2. Nó phải vuông góc với (2; 1), nên nó là (1; −2) hoặc một bội bất kì của mũi tên ấy. Tích vô hướng là 2 − 2 = 0.
3. (1; 1) · (4; 0) = 4, chia cho 2 được 2. Với (1; −1) cũng được 2. Vậy (4; 0) = 2 (1; 1) + 2 (1; −1), như trong @sec:eig-beats.
4. (1; √2; 1) có bình phương là 4 và tích vô hướng với điểm xuất phát là 1, nên phần của nó là 1/4. Với (1; −√2; 1) cũng thế. Với (1; 0; −1), phần ấy là 1/2. Các mũi tên thành phần có các bình phương 1/16 · 4 = 1/4, 1/4 · 2 = 1/2 và 1/4. Tổng của chúng là 1.
5. Các mức là 1,732; 1; 0; −1 và −1,732. Mức thứ ba bằng không, với ba nửa sóng. Các con số của nó là (1; 0; −1; 0; 1), nên electron không bao giờ ở vị trí thứ hai và thứ tư.
:::

## Những bước đầu

::: answer exr:eig-image-square
1. (a) các hàng (2; 0) và (1; 1), định thức 2; (b) các hàng (1; 1) và (0; 1), định thức 1; (c) các hàng (0; 1) và (1; 0), định thức −1. Các diện tích là 2, 1 và 1.
2. (a) kéo tờ giấy ra theo chiều ngang và làm nó nghiêng lên trên; (b) đẩy cạnh trên sang một bên; (c) là tấm gương đặt trên đường chéo.
3. (a) (1; 1) hoặc (0; 1); (b) (1; 0); (c) (1; 1) hoặc (1; −1).
:::

::: solution exr:eig-image-square
Cạnh màu lam là cột thứ nhất, và cạnh màu nâu đỏ là cột thứ hai. Vậy (a) có các cột (2; 1) và (0; 1). Định thức của nó là 2 · 1 − 0 · 1 = 2, và hình mới phủ hai ô của lưới. Trong (b), định thức là 1. Hình mới bị nghiêng, còn diện tích giữ nguyên. Trong (c), định thức là 0 · 0 − 1 · 1 = −1. Diện tích là 1, và dấu trừ nói rằng tờ giấy đã bị lật: màu lam và màu nâu đỏ đã đổi chỗ cho nhau.

Trong (a), mũi tên (1; 1) đi đến (2; 2), với thừa số 2, còn (0; 1) giữ nguyên. Trong (b), chỉ (1; 0) và các bội của nó vẫn nằm trên đường thẳng của mình, với thừa số 1. Trong (c), mũi tên (1; 1) nằm trong gương và giữ nguyên, còn (1; −1) đi đến (−1; 1), với thừa số −1.
:::

::: answer exr:eig-three-tables
1. 4 với (1; 1) và 2 với (1; −1). 2. 6 với (2; 1) và 1 với (1; −2). 3. 1 với (1; 0) và 3 với (1; 1).

Góc vuông có ở hai bảng đầu. Chúng đối xứng.
:::

::: solution exr:eig-three-tables
1. Tổng 6, tích 8, nên là 4 và 2. Bảng có dạng của @ex:eig-two.
2. Tổng 7, tích 10 − 4 = 6, nên là 6 và 1. Với 6, hàng thứ nhất nói 5*x* + 2*y* = 6*x*, nên *x* = 2*y*. Với 1, nó nói 4*x* + 2*y* = 0, nên *y* = −2*x*. Kiểm tra: các hàng (5; 2) và (2; 2) đưa (2; 1) đến (12; 6), và (1; −2) đến (1; −2).
3. Tổng 4, tích 3, nên là 1 và 3. Với 1, hàng thứ nhất nói 2*y* = 0. Với 3, nó nói −2*x* + 2*y* = 0. Kiểm tra: (1; 1) đi đến (3; 3).

Tích vô hướng của các cặp là 0, 0 và 1. Bạn có thể nói trước điều đó từ hai con số nằm ngoài đường chéo. Chúng bằng nhau ở hai bảng đầu, và @eq:eig-orthogonal cho góc vuông.
:::

::: answer exr:eig-which-arrow
(b), với khoảng 2, và (e), với khoảng 0,8.
:::

::: solution exr:eig-which-arrow
Chỉ ở (b) và (e), hai mũi tên mới nằm trên cùng một đường thẳng. Ở (b), mũi tên đậm dài gấp đôi mũi tên mảnh. Ở (e), nó ngắn hơn một chút, khoảng bốn phần năm. Ma trận có các hàng (1,2; 0,8) và (0,4; 1,6). Tổng của nó là 2,8 và định thức là 1,92 − 0,32 = 1,60, và hai số 2 và 0,8 khớp với cả hai.
:::

::: answer exr:eig-two-orders
Phản ứng trước: 50 mmol B và 5 mmol A. Lắc trước: 5 mmol B và 5 mmol A. Chị cho phản ứng trước. Nếu muốn để dành A cho hôm khác thì thứ tự kia tốt hơn.
:::

::: solution exr:eig-two-orders
Phản ứng có các hàng (0,5; 0) và (0,5; 1). Lần lắc có các hàng (0,1; 0) và (0; 1). Bước làm trước đứng bên phải.

*Phản ứng rồi lắc:* tích có các hàng (0,05; 0) và (0,5; 1), và (100; 0) trở thành (5; 50).

*Lắc rồi phản ứng:* các hàng là (0,05; 0) và (0,05; 1), và (100; 0) trở thành (5; 5).

Theo thứ tự nào thì lượng A trong bình cũng như nhau, vì cả hai bước chỉ nhân nó với một số. Lượng B thì không. Ở thứ tự thứ nhất, A có một giờ để tạo ra B trước khi phần lớn của nó bị lấy ra. Ở thứ tự thứ hai, 90 mmol A nằm trong dung môi kia mà chưa hề phản ứng. Ở thứ tự thứ nhất, con số này chỉ là 45.
:::

::: answer exr:eig-slowest
Khoảng $\ln 100/0{,}030 = 154$ phút.
:::

::: solution exr:eig-slowest
Giá trị riêng gần không nhất là −0,030 mỗi phút, nên cuối cùng mọi thứ đều phải chờ bước từ B đến C. Khi còn lại 1 phần trăm, $\mathrm{e}^{-0{,}030\,t} = 0{,}01$ và $t = 4{,}605/0{,}030 = 154$ phút. Ta đã bỏ qua bước đầu và bước cuối. Chúng cần khoảng nửa phút và hai phút. Công thức đầy đủ cho 156 phút, vì phần chậm bắt đầu với 1,08 chứ không phải với 1.
:::

::: answer exr:eig-four-pictures
(b) là dao động kéo dãn đối xứng, 1333 cm⁻¹. (c) là dao động kéo dãn phản đối xứng, 2349 cm⁻¹. (d) là cả phân tử cùng đi. (a) không giữ nguyên dạng.
:::

::: solution exr:eig-four-pictures
Trong (b), hai liên kết cùng dài ra, và carbon đứng yên. Trong (c), carbon đi về một phía còn hai oxygen đi về phía kia, nên một liên kết dài ra trong khi liên kết kia ngắn lại. Trong (d), không liên kết nào thay đổi, nên không có gì kéo trở lại, và không có dao động nào. Trong (a), chỉ một oxygen bị đẩy. Một lát sau carbon cũng chuyển động, rồi đến oxygen kia. Nó là hỗn hợp của ba chuyển động còn lại, và @exr:eig-three-places cho biết mỗi chuyển động góp bao nhiêu.
:::

## Hai ý cùng lúc

::: answer exr:eig-there-and-back
1. Các hàng $(-k_\mathrm{f}; k_\mathrm{r})$ và $(k_\mathrm{f}; -k_\mathrm{r})$; các giá trị riêng là 0 và $-(k_\mathrm{f} + k_\mathrm{r})$.
2. $(k_\mathrm{r}; k_\mathrm{f})$ là hỗn hợp đứng yên, và (1; −1) là phần dư.
4. 40 phần trăm B. Một nửa lượng ấy có mặt sau 13,9 phút.
:::

::: solution exr:eig-there-and-back
1. Tổng của đường chéo là $-(k_\mathrm{f} + k_\mathrm{r})$, và định thức là $k_\mathrm{f}k_\mathrm{r} - k_\mathrm{r}k_\mathrm{f} = 0$. Nếu tích bằng không thì một giá trị riêng bằng không, và giá trị kia chính là tổng.
2. Với 0, hàng thứ nhất nói $k_\mathrm{f}[\mathrm{A}] = k_\mathrm{r}[\mathrm{B}]$: đi bao nhiêu thì về bấy nhiêu. Đó là cân bằng, và mũi tên là $(k_\mathrm{r}; k_\mathrm{f})$. Với giá trị riêng kia, hàng thứ nhất cho [A] + [B] = 0. Vậy mũi tên là (1; −1). Nó không phải là một cái bình. Nó nói đang thừa bao nhiêu A và thiếu bao nhiêu B.
3. Mọi điểm xuất phát đều là hỗn hợp đứng yên cộng với một bội nào đó của (1; −1). Chỉ phần thứ hai này thay đổi, và nó có thừa số $\mathrm{e}^{-(k_\mathrm{f} + k_\mathrm{r})t}$. Chiều về không làm cho chiều đi nhanh lên. Nó làm cho *đích* gần lại: khi chiều về nhanh thì chỉ cần ít B hơn là hai chiều đã bằng nhau. Và cả hai mũi tên cùng lúc làm cho phần dư nhỏ đi.
4. Mũi tên đứng yên là (3; 2), nên 40 phần trăm là B. Phần dư có hằng số 0,050 mỗi phút, và $\ln 2/0{,}050 = 13{,}9$ phút. Nếu chỉ dùng $k_\mathrm{f}$, bạn sẽ được 35 phút. Glucose của @sec:eig-parts có 0,025 mỗi phút cho cả hai chiều cộng lại, và chu kì bán huỷ là 28 phút.
:::

::: answer exr:eig-three-places
1. Các hàng là $(k/m_\mathrm{O})\,(1; -1; 0)$, rồi $(k/m_\mathrm{C})\,(-1; 2; -1)$, rồi $(k/m_\mathrm{O})\,(0; -1; 1)$.
2. Giá trị riêng là 0. Cả phân tử cùng đi.
3. $k/m_\mathrm{O}$; $q = 2m_\mathrm{O}/m_\mathrm{C} = 8/3$.
4. (1; 0; 0) = 4/11 (1; 1; 1) + 1/2 (1; 0; −1) + 3/22 (1; −8/3; 1). Đó là hình (a).
:::

::: solution exr:eig-three-places
1. Oxygen bên trái có gia tốc $k(x_2 - x_1)/m_\mathrm{O}$, carbon có $k(x_1 - 2x_2 + x_3)/m_\mathrm{C}$, và oxygen bên phải có $k(x_2 - x_3)/m_\mathrm{O}$. Đưa dấu trừ ra đứng trước, và bạn có các hàng của đáp số.
2. Mỗi hàng có tổng bằng không, nên (1; 1; 1) đi đến (0; 0; 0). Mọi lò xo giữ nguyên độ dài, và không có gì kéo.
3. (1; 0; −1) cho $k/m_\mathrm{O}$ ở hàng thứ nhất, 0 ở hàng thứ hai và $-k/m_\mathrm{O}$ ở hàng thứ ba. Với $(1; -q; 1)$, hàng thứ nhất cho $k(1 + q)/m_\mathrm{O}$, và đó là giá trị riêng. Hàng thứ hai cho $-k(2 + 2q)/m_\mathrm{C}$, và nó phải bằng $-q$ lần giá trị riêng. Thừa số $1 + q$ được giản ước, và còn lại $2/m_\mathrm{C} = q/m_\mathrm{O}$. Với 16 và 12, ta có $q = 8/3$. Giá trị riêng là $k(1/m_\mathrm{O} + 2/m_\mathrm{C})$, như trong @eq:eig-co2-modes.
4. Gọi ba phần là $u$, $v$ và $w$. Vị trí thứ nhất nói $u + v + w = 1$ và vị trí thứ ba nói $u - v + w = 0$, nên $v = 1/2$ và $u + w = 1/2$. Carbon nói $u = \frac{8}{3}w$. Vậy $w = 3/22$ và $u = 8/22 = 4/11$. Bây giờ hãy nhìn lại $u$: trong 44 đơn vị khối lượng, có 16 đơn vị bị đẩy, và 16/44 là 4/11. Cả phân tử đi tiếp với chừng ấy phần của tốc độ.
:::

::: answer exr:eig-cs2
1. Khoảng 816 N/m, bằng một nửa 1675 N/m của $\ce{CO2}$.
2. $2{,}5156 \times 658 = 1655$ cm⁻¹, cao hơn 7,8 phần trăm. Với $\ce{CO2}$ là 9 phần trăm.
3. Ở cả hai phân tử, hai liên kết ảnh hưởng lẫn nhau, và theo cùng một cách.
:::

::: solution exr:eig-cs2
1. Nguyên tử có khối lượng 31,97 u, tức là $5{,}309 \times 10^{-26}$ kg, và $\omega_\mathrm{s} = 2\pi c\tilde\nu = 1{,}239 \times 10^{14}$ trên giây. Tích $m_\mathrm{S}\,\omega_\mathrm{s}^2$ là 816 N/m.
2. Tỉ số của mô hình là $\sqrt{1 + 2 \times 31{,}97/12} = 2{,}516$. Tỉ số đo được là 1535/658 = 2,333. Vậy ở đây mô hình tốt hơn một chút, nhưng không nhiều.
3. Cả hai lần, dao động kéo dãn phản đối xứng đều chậm hơn so với hai lò xo riêng rẽ. Trong chuyển động này, một liên kết dài ra khi liên kết kia ngắn lại. Vậy một liên kết trở nên mềm hơn khi liên kết bên cạnh làm điều ngược lại. Với hằng số thứ hai của @sec:eig-test, bạn tìm được 758 N/m cho mỗi liên kết của $\ce{CS2}$ và 57 N/m giữa chúng. Đó là 7,5 phần trăm của con số chính, còn với $\ce{CO2}$ là 8,3 phần trăm. Ở cả hai phân tử, các electron của hai liên kết là của chung.
:::

::: answer exr:eig-far-levels
Kết quả đúng là 0,193; 0,099 và 0,050. Công thức ngắn cho 0,200; 0,100 và 0,050. Phần ấy khoảng 1 phần trăm.
:::

::: solution exr:eig-far-levels
Đưa một nửa khoảng cách ra ngoài căn của @eq:eig-levels:
$$ \sqrt{\left(\frac{\Delta}{2}\right)^2 + \beta^2} = \frac{\Delta}{2}\sqrt{1 + \frac{4\beta^2}{\Delta^2}} \approx \frac{\Delta}{2}\left(1 + \frac{2\beta^2}{\Delta^2}\right) = \frac{\Delta}{2} + \frac{\beta^2}{\Delta}. $$
Phần thứ nhất đưa ta từ điểm giữa trở về mức thấp cũ. Phần thứ hai là bước đi xuống.

Để tìm phần của orbital ở xa, hãy dùng hàng thứ nhất của bảng: mũi tên (1; $c$) có $\beta c = -\beta^2/\Delta$. Vậy độ lớn của $c$ là $\beta/\Delta$, ở đây là 1/10, và bình phương của nó là 1/100. Phần đúng là 0,97 phần trăm. Bước đi xuống giảm như $1/\Delta$ còn phần ấy giảm như $1/\Delta^2$. Một mức ở xa vẫn có thể gây một chút dịch chuyển, ngay cả khi trong hỗn hợp hầu như không còn gì của nó.
:::

::: answer exr:eig-not-put-back
Dòng cuối. Ma trận đưa (1; −2) đến (−7; −4), và đó không phải là −1 lần (1; −2). Mũi tên đúng là (2; −1).
:::

::: solution exr:eig-not-put-back
Cho (1; −2) đi qua ma trận: 1 − 8 = −7 và 2 − 6 = −4. Mũi tên không còn nằm trên đường thẳng của nó. Phương trình 4*y* = −2*x* thì đúng. Nó đúng với *x* = 2 và *y* = −1, hoặc với *x* = 4 và *y* = −2. Người bạn đã lấy số 4 và số 2 từ phương trình rồi đưa mỗi số cho chữ đứng cạnh nó. Nhưng con số đứng cạnh *y* lại là của *x*. Kiểm tra mũi tên đúng: (2 − 4; 4 − 3) = (−2; 1), và đó là −1 lần (2; −1).

Có hai cách để tránh lỗi này. Trước hết hãy chọn một con số cho một chữ, rồi tính chữ kia. Và hãy cho mỗi mũi tên đi qua ma trận một lần nữa. Việc này chỉ cần bốn phép nhân, và lần nào nó cũng tìm ra lỗi này.
:::

::: answer exr:eig-unequal-shares
1. −13 eV với (3; 1), các phần 0,9 và 0,1; −3 eV với (1; −3), các phần 0,1 và 0,9.
2. @fig:eig-sol-unequal.
3. Cặp electron ở nguyên tử thứ nhất là chính, và năng lượng giảm 10 eV. Khi mỗi nguyên tử có hai electron thì năng lượng không giảm chút nào.
:::

:::: solution exr:eig-unequal-shares
*Bằng con số.* Điểm giữa là −8 và một nửa khoảng cách là 4. Căn của $4^2 + 3^2$ là 5, nên các mức là −13 và −3. Với −13, hàng thứ nhất nói $-12c_1 - 3c_2 = -13c_1$, nên $c_1 = 3c_2$. Các bình phương là 9 và 1. Mũi tên kia vuông góc với mũi tên thứ nhất, nên nó là (1; −3).

*Bằng hình vẽ.* Trong @fig:eig-sol-unequal, các đường đậm nối mỗi mức mới với nguyên tử có phần lớn nhất trong đó.

::: figure fig:eig-sol-unequal {fig=f1-09-sol-unequal width=0.9}
Đáp án của @exr:eig-unequal-shares. Các con số bên cạnh các đường là các phần, và những đường đậm là các phần lớn. Năng lượng tính bằng eV.
:::

*Bằng lời.* Cả hai electron vào chỗ thấp hơn trong hai chỗ mới. Cứ mười lần tìm một electron trong cặp, bạn gặp nó chín lần ở nguyên tử thứ nhất và một lần ở nguyên tử thứ hai. Trước đó, hai electron có −12 và −4 eV, tổng cộng −16. Bây giờ chúng có hai lần −13, tức là −26. Năng lượng giảm 10 eV. Phần lớn không phải là do sự ghép đẩy hai mức ra. Electron của nguyên tử thứ hai đã rơi từ chỗ cao xuống chỗ thấp, và riêng việc này đã cho 8 trong số 10. Nếu mỗi nguyên tử mang đến hai electron thì cả hai chỗ mới đều đầy: −26 − 6 = −32, giống như trước.
::::

::: answer exr:eig-beat-reading
1. Ở 20 s, và lần sau ở 60 s.
2. 0,7875 và 0,8125 lần dao động mỗi giây, với các chu kì 1,270 s và 1,231 s.
3. $\omega_0^2 = 24{,}5$ và $\kappa = 0{,}79$, cả hai trên giây bình phương.
:::

::: solution exr:eig-beat-reading
Ở lần đứng yên thứ nhất, hai mode lệch nhau nửa lần dao động. Việc này mất 20 s, nên mỗi giây chúng lệch nhau thêm 1/40 = 0,025 lần dao động. Giữa hai con số của chúng là 0,80 mà bạn nhìn thấy. Vậy chúng là 0,7875 và 0,8125. Mode chậm hơn là mode mà sợi dây không làm gì, và $\omega_0^2 = (2\pi \times 0{,}7875)^2 = 24{,}5$. Con số kia là $(2\pi \times 0{,}8125)^2 = 26{,}1$. Hiệu là $2\kappa$, nên $\kappa = 0{,}79$. Sau 40 s, chúng lệch nhau trọn một lần dao động, và con lắc thứ nhất lại dao động rộng như lúc đầu.
:::

::: answer exr:eig-heavy-carbon
1. 2282 cm⁻¹.
2. Đây là một phép thử thật sự, nhưng chỉ thử các khối lượng.
3. 2313 cm⁻¹. Trong chuyển động của con số 1333, carbon đứng yên.
:::

::: solution exr:eig-heavy-carbon
1. Trong tỉ số của hai tần số, độ cứng được giản ước:
$$ \sqrt{\frac{1/\qty{15.995}{} + 2/\qty{13.003}{}}{1/\qty{15.995}{} + 2/\qty{12.000}{}}} = \qty{0.9715}{}, $$
và $0{,}9715 \times 2349 = 2282$. Giá trị đo được là khoảng 2280.
2. Cho các liên kết một hằng số thứ hai $k'$, để lực của một liên kết là $k s_1 + k' s_2$. Trong dao động kéo dãn phản đối xứng, $s_2 = -s_1$, và lực là $(k - k')\,s_1$. Vậy $\omega_\mathrm{a}^2 = (k - k')(1/m_\mathrm{O} + 2/m_\mathrm{C})$. Dấu ngoặc có $k$ và $k'$ được giản ước trong tỉ số. Con số thứ ba khớp, và điều này nói rằng các lò xo không biết gì về đồng vị, và các khối lượng đứng đúng chỗ. Nó không nói gì về $k'$. Mô hình đơn giản chỉ có một lò xo cũng cho đúng dự đoán ấy.
3. $\sqrt{(1/17{,}999 + 2/12)/(1/15{,}995 + 2/12)} \times 2349 = 2313$ cm⁻¹. Chúng tôi chưa so con số này với một phép đo nào. Con số 1333 ứng với $k/m_\mathrm{O}$, và trong đó không có carbon. Với ¹⁸O, nó sẽ giảm xuống khoảng 1257.
:::

## Những bài dài hơn

::: answer exr:eig-ring
1. Các hàng (0; 1; 1), (1; 0; 1) và (1; 1; 0); (1; 1; 1) với giá trị riêng 2.
2. Nó trở thành −1 lần chính nó. Có hai mũi tên độc lập, chẳng hạn (1; 0; −1) và (1; −2; 1).
3. Hai electron: 4 trong vòng và 2,83 trong chuỗi. Bốn electron: 2 trong vòng và 2,83 trong chuỗi.
4. C₃H₃⁺, vì nó có hai electron loại này.
:::

::: hint exr:eig-ring
Nếu $c_1 + c_2 + c_3 = 0$ thì $c_2 + c_3$ là gì? Để tính năng lượng, hãy xếp hai electron vào mỗi mức, từ dưới lên, rồi cộng các giá trị riêng.
:::

:::: solution exr:eig-ring
1. Mỗi hàng có tổng bằng 2, nên (1; 1; 1) đi đến (2; 2; 2).
2. Nếu ba con số có tổng bằng không thì $c_2 + c_3 = -c_1$. Đó là hàng thứ nhất, và hai hàng kia cũng thế. Vậy *mọi* mũi tên loại này đều là vectơ riêng với −1. Bạn được tự do chọn hai trong ba con số, nên có hai mũi tên độc lập. (1; 0; −1) và (1; −2; 1) có tích vô hướng 1 − 1 = 0. Tổng của các giá trị riêng là 2 − 1 − 1 = 0, như trên đường chéo.
3. @fig:eig-sol-ring có các mức. Hai electron ở mức thấp nhất cho 2 · 2 = 4, so với 2 · 1,414 = 2,83. Vòng có lợi hơn. Trong vòng, hai electron nữa phải vào mức −1, nên tổng là 4 − 2 = 2. Trong chuỗi, chúng vào mức 0, và tổng vẫn là 2,83. Bây giờ chuỗi có lợi hơn.

::: figure fig:eig-sol-ring {fig=f1-09-sol-ring width=0.85}
Cho @exr:eig-ring. Các mức tính theo đơn vị là sự ghép, với hai electron. Con số lớn nhất là mức thấp nhất.
:::

4. Vòng trung hoà có ba electron như thế. Cation có hai và anion có bốn. Vậy ma trận khuyên bạn thử C₃H₃⁺. Nó bỏ qua nhiều điều, chẳng hạn các góc trong một vòng ba nguyên tử thì hẹp. Tập O1 nói thêm về những vòng loại này.
::::

::: answer exr:eig-equal-constants
1. Chỉ một, (0; 1; −1). Ở bước 3 của phần chứng minh, bạn sẽ phải chia cho $k_1 - k_2 = 0$.
2. $[\mathrm{B}] = [\mathrm{A}]_0\,k t\,\mathrm{e}^{-kt}$.
3. Ở $t = 1/k$, với $[\mathrm{A}]_0/\mathrm{e}$, tức là 37 phần trăm của lượng ban đầu.
:::

::: hint exr:eig-equal-constants
Viết $\mathrm{e}^{-kt} - \mathrm{e}^{-(k + h)t}$ thành $\mathrm{e}^{-kt}(1 - \mathrm{e}^{-ht})$. Khi $h$ nhỏ, dấu ngoặc gần bằng $ht$.
:::

::: solution exr:eig-equal-constants
1. Các hàng là $(-k; 0; 0)$, $(k; -k; 0)$ và $(0; k; 0)$. Trên đường chéo là các giá trị riêng $-k$, $-k$ và 0. Với $-k$, hàng thứ hai nói $k c_1 - k c_2 = -k c_2$, nên $c_1 = 0$. Chỉ có (0; 1; −1). Cùng với (0; 0; 1) cho giá trị riêng 0, ta có hai mũi tên, và không mũi tên nào có chứa A. Vậy không tách được một cái bình có A.
2. Đưa các hằng số vào @eq:eig-chain-b:
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k + h}{h}\,\mathrm{e}^{-kt}\left(1 - \mathrm{e}^{-ht}\right). $$
Khi $h$ nhỏ, dấu ngoặc là $ht$, và $h$ được giản ước. Phần còn lại tiến đến $[\mathrm{A}]_0\,k t\,\mathrm{e}^{-kt}$.
3. Độ dốc của biểu thức này là $[\mathrm{A}]_0\,k\,\mathrm{e}^{-kt} - [\mathrm{A}]_0\,k^2 t\,\mathrm{e}^{-kt}$. Phần thứ nhất là $k[\mathrm{A}]$ và phần thứ hai là $k[\mathrm{B}]$. Đó chính là quy tắc của B. Độ dốc bằng không khi $kt = 1$, và khi ấy $[\mathrm{B}] = [\mathrm{A}]_0/\mathrm{e} = 0{,}368\,[\mathrm{A}]_0$.

Ở chỗ này đường cong không có bước nhảy nào, và nhìn vào nó thì nhà hoá học không thể thấy rằng hai hằng số bằng nhau. Chỉ có cách làm bằng các mũi tên là hỏng, vì hai mũi tên của chuỗi đã trở thành một. Một ma trận đối xứng không thể gây ra chuyện này (@thm:eig-spectral).
:::

::: answer exr:eig-radon-chain
1. −0,224; −0,0256; −0,0352 mỗi phút, và 0.
2. P là polonium-218, Q là chì-214, R là bismuth-214, và S là chì-210.
3. (0; 1; 2,68; −3,68), nên cứ một nguyên tử chì thì có 2,68 nguyên tử bismuth.
4. Bismuth có mặt ở một giờ muộn là do chì của một giờ sớm hơn sinh ra, khi ấy còn nhiều chì hơn.
:::

::: hint exr:eig-radon-chain
Trong câu 3, mũi tên ấy thuộc về phần chậm nhất trong những phần còn tắt dần. Trong nó không có chỗ cho polonium. Hãy viết quy tắc của bismuth, và đòi hỏi bismuth cũng giảm với hằng số của chì.
:::

::: solution exr:eig-radon-chain
1. Gọi các hằng số là $k_1$, $k_2$ và $k_3$. Các hàng là $(-k_1; 0; 0; 0)$, $(k_1; -k_2; 0; 0)$, $(0; k_2; -k_3; 0)$ và $(0; 0; k_3; 0)$. Không có gì quay trở lại, nên mọi con số phía trên đường chéo đều bằng không, và các giá trị riêng nằm trên đường chéo. Với $k = \ln 2/t_{1/2}$, chúng là các con số của đáp số.
2. P có mặt ngay từ đầu, và cứ 3 phút thì giảm một nửa. S chỉ tăng, nên nó là chỗ kết thúc. Q đến trước R. Q bắt đầu với một độ dốc, vì polonium tạo ra nó. R bắt đầu nằm ngang, vì nó phải chờ Q.
3. Chậm nhất trong ba hằng số là $k_2$, của chì. Bismuth phải giảm với cùng hằng số ấy: $k_2\,c_2 - k_3\,c_3 = -k_2\,c_3$. Vậy $c_3/c_2 = k_2/(k_3 - k_2) = 0{,}0256/0{,}0096 = 2{,}7$, và 2,68 khi tính với nhiều chữ số hơn. Tổng phải bằng không, và điều đó cho con số cuối. Trong hình, tỉ số ở 180 phút là 24 trên 11. Nó còn đang trên đường đi đến 2,68.
4. Nếu lượng chì không đổi thì bismuth sẽ đứng yên ở $k_2/k_3 = 0{,}73$ nguyên tử cho mỗi nguyên tử chì. Đó là điều ta nghĩ đến khi nhìn các chu kì bán rã. Nhưng chì giảm, và hai chu kì bán rã không cách xa nhau. Bismuth lúc nào cũng đi sau, và nó còn mang dấu vết của lúc có nhiều chì hơn. Nếu chì có chu kì bán rã một tháng, nó hầu như không giảm trong lúc bismuth đi theo, và tỉ số sẽ là $k_2/k_3$ như ta nghĩ.
:::

::: answer exr:eig-unequal-pendulums
1. Hai cạnh góc vuông là $d$ và $\kappa$, và cạnh huyền là một nửa khoảng cách giữa hai giá trị riêng.
3. 0,09; 0,42 và 0,69.
4. (a) hai dây treo bằng nhau, và (b) 50 cm và 48 cm. Hãy làm cho hai dây bằng nhau đến từng milimét, hoặc ghép hai con lắc mạnh hơn.
:::

::: hint exr:eig-unequal-pendulums
Hãy đếm từ trung bình của hai con số trên đường chéo. Khi ấy bảng có các hàng $(d; -\kappa)$ và $(-\kappa; -d)$, và các giá trị riêng là $R$ và $-R$. Gọi $p$ là độ lớn của mode thứ nhất ở con lắc thứ nhất, nên $1 - p$ là độ lớn của mode thứ hai ở đó. Cái bảng biến điểm xuất phát (1; 0) thành gì?
:::

::: solution exr:eig-unequal-pendulums
1. Bảng có cùng dạng với bảng của hai mức năng lượng, với $-\kappa$ ở chỗ của sự ghép. Vậy các giá trị riêng là $R$ và $-R$ với $R = \sqrt{d^2 + \kappa^2}$, đếm từ trung bình.
2. Điểm xuất phát là (1; 0), và ở con lắc thứ nhất nó là $p + (1 - p) = 1$. Bảng đưa (1; 0) đến $(d; -\kappa)$, nên ở con lắc thứ nhất nó cho $d$. Nó cũng nhân mode thứ nhất với $R$ và mode thứ hai với $-R$. Vậy $d = pR - (1 - p)R$, và $p - (1 - p) = d/R$. Khi một mode đi trước nửa lần dao động, phần thứ hai đổi dấu, và độ lớn ở con lắc thứ nhất là $p - (1 - p)$. Đó là $d/\sqrt{d^2 + \kappa^2}$. Với hai con lắc bằng nhau, $d$ bằng không, và dao động sang hết bên kia.
3. Với $\omega^2 = g/L$, con lắc thứ nhất có $\omega_1^2 = 19{,}62$. Các con lắc kia có 19,70; 20,02 và 20,44. Vậy $d$ là 0,039; 0,200 và 0,409, không kể dấu, và các phần là 0,09; 0,42 và 0,69.
4. Trong (a), dao động tắt hẳn, nên hai dây treo bằng nhau. Trong (b), trong 6 cm còn lại khoảng 4 cm, tức là hai phần ba. Đó là trường hợp 48 cm. Lệch một milimét trên 50 cm thì $d = 0{,}02$ và còn lại 5 phần trăm, chẳng ai nhìn thấy. Lệch hai xentimét thì hỏng mất màn trình diễn, dù nhìn từ xa hai dây có vẻ bằng nhau. Điều quan trọng là $d$ so với $\kappa$. Vậy ghép mạnh hơn cũng giúp được, và khi ấy sự trao đổi nhanh hơn.

Chuyện này giống như với các mức năng lượng trong @sec:eig-unequal: hai mức ở xa nhau thì ít liên quan đến nhau.
:::
