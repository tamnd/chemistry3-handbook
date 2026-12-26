---
title: Toán tử và các hàm riêng của nó
source: content/Q1-quantum-chemistry/03-states-and-operators/02-operators-and-their-own-functions.md
source_hash: 6f63c593
translator: agent:vi-2026-12
reviewed_by: ""
---

Vị trí là trường hợp dễ chịu. Nhìn hình của hàm sóng là đọc được vị trí. Nhưng năng lượng thì nằm ở đâu trong hình? Từ Chương 2, bạn đã biết một câu trả lời. Ta xem hàm sin cong đến đâu, và độ cong chia cho độ cao cho năng lượng chuyển động. Bây giờ hãy nhìn riêng bước ấy.

## Cái máy làm việc với hàm số {#sec:ope-machine}

Phương trình sóng của Chương 2 làm những việc sau với một hàm $\psi$. Lấy đạo hàm cấp hai của nó. Nhân với $-\hbar^2/2m_\mathrm{e}$, tức là $-0{,}0381$ eV nm². Cộng thêm chính hàm ấy, sau khi nhân nó ở mỗi vị trí với $V(x)$. Kết quả lại là một hàm số.

Vậy đó là một cái máy. Một hàm đi vào ở bên trái, và một hàm khác đi ra ở bên phải (@fig:ope-machine-for-functions). Máy có hai bộ phận. Một bộ phận lấy độ cong, bộ phận kia nhân với $V$.

::: figure fig:ope-machine-for-functions {fig=q1-03-machine-for-functions width=0.95}
Toán tử của năng lượng như một cái máy. Một hàm đi vào, hai bộ phận làm việc với nó, và một hàm đi ra.
:::

Một quy tắc biến hàm này thành hàm khác là một **toán tử**. Ta viết nó bằng một chữ cái đội mũ. Hai bộ phận là $\hat T$, cho năng lượng chuyển động, và $\hat V$. Cả cái máy là $\hat H$:
$$ \hat H = \hat T + \hat V, \qquad \hat T = -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2}{\mathrm{d}x^2}, \qquad \hat V = V(x)\,\cdot $$ {#eq:ope-hamiltonian}

$\hat H$ có tên là *toán tử Hamilton*, tiếng Anh là *Hamiltonian*, theo tên William Rowan Hamilton. Nhờ nó, phương trình sóng (@law:box-wave-equation) thu gọn còn
$$ \hat H\psi = E\psi. $$ {#eq:ope-short}

Đừng giản ước $\psi$ ở hai vế. Bên trái là một cái máy và thứ đi vào máy. Bên phải là một con số nhân với một hàm. Phương trình này nói một điều đặc biệt, và ta sẽ thấy ngay nó đặc biệt đến đâu.

## Bốn hàm đi vào {#sec:ope-four-functions}

Lấy cái hộp phẳng 1 nm, khi ấy ở trong hộp chỉ có $\hat T$. Ta cho bốn hàm đi qua. Hai hàm đầu là mức 1 và mức 2. Hàm thứ ba là tổng của chúng. Hàm thứ tư là parabol $x(1-x)$ của @exr:box-parabola.

::: example ex:ope-four-functions (Cái gì đi ra)
*Mức 1.* Đạo hàm cấp hai của $\sin\pi x$ là $-\pi^2\sin\pi x$. Vậy đi ra $0{,}0381 \times 9{,}870 = 0{,}376$ lần hàm đã đi vào.

*Mức 2.* Đạo hàm cấp hai của $\sin 2\pi x$ là $-4\pi^2\sin2\pi x$. Đi ra 1,504 lần hàm ấy.

*Tổng của chúng.* Đi ra $0{,}376\sin\pi x + 1{,}504\sin2\pi x$. Phần thứ hai lớn lên gấp bốn phần thứ nhất. Đây không phải là một bội của hàm đã đi vào. Nó có hình dạng khác.

*Parabol.* Đạo hàm cấp hai của $x - x^2$ là $-2$. Đi ra hằng số 0,0762, ở mọi vị trí như nhau. Một ngọn đồi đi vào, và một đường phẳng đi ra.
:::

::: figure fig:ope-turn-or-stretch {fig=q1-03-turn-or-stretch width=1}
Toán tử $\hat T$ tác dụng lên bốn hàm trong một cái hộp. Hàng trên đi vào, hàng dưới đi ra. Hai hàm chỉ bị kéo cao lên hay thấp xuống. Hai hàm kia đi ra với hình dạng mới.
:::

Hai hàm đầu đi qua máy và giữ nguyên hình dạng. Chúng chỉ cao lên hay thấp xuống. Với chúng, máy không làm được gì hơn là nhân với một con số. Điều này hiếm, và nó có tên.

::: definition def:ope-eigenfunction (Hàm riêng và giá trị riêng) {lean="none: tên gọi của một hàm chỉ bị nhân lên"}
Một hàm $\psi$ không bằng không ở khắp nơi là một *hàm riêng* của toán tử $\hat A$ khi
$$ \hat A\psi = a\psi $$ {#eq:ope-eigen}
với một con số $a$, ở mọi vị trí như nhau. Con số ấy là *giá trị riêng*.
:::

Phép thử chỉ có một dòng: cho hàm đi vào, chia cái đi ra cho cái đi vào, và xem thương có như nhau ở khắp nơi không. Với parabol, thương là $0{,}0762/(x - x^2)$. Ở chính giữa nó bằng 0,305 eV, còn ở một phần mười quãng đường nó bằng 0,847 eV. Vậy parabol không qua được phép thử.

Bạn đã dùng phép thử này rồi. Ở Chương 2, nó có tên là "độ cong chia cho độ cao cho biết năng lượng" (@sec:box-bend). Ở đó ta hỏi khi nào thương ấy khớp ở mọi vị trí. Bây giờ bạn thấy các mức là gì: *các mức của một cái hộp là các giá trị riêng của toán tử Hamilton của nó.* Trong tiếng Anh, chúng có tên *eigenfunction* và *eigenvalue*, với chữ *eigen* của tiếng Đức nghĩa là "của riêng". Các hàm ấy là của riêng cái máy.

## Người bạn cũ có nhiều hàng {#sec:ope-many-rows}

Trong F1, ma trận cũng làm như thế với các mũi tên. Phần lớn mũi tên bị quay đi, còn vài mũi tên chỉ dài ra hay ngắn lại (@def:eig-value). Phải chăng toán tử là một ma trận cải trang? Ta hãy làm thử một cái mà xem.

Đặt bốn hạt cườm vào cái hộp 1 nm, ở 0,2; 0,4; 0,6 và 0,8 nm, và quên hết những gì nằm giữa chúng. Khi ấy, một hàm là một danh sách bốn độ cao. Độ cong là độ thay đổi của độ dốc, nên nó đến từ hai hạt ở hai bên. Lấy độ dốc đến hạt bên phải, trừ đi độ dốc từ hạt bên trái, rồi chia cho khoảng cách. Ta được: hạt trái cộng hạt phải trừ hai lần chính hạt ấy, chia cho bình phương của khoảng cách. Hệ số đứng trước là $0{,}0381/0{,}2^2 = 0{,}952$ eV. Vậy $\hat T$ trở thành một bảng số,
$$ \mathsf T = \qty{0.952}{eV} \times \begin{pmatrix} 2 & -1 & 0 & 0\\ -1 & 2 & -1 & 0\\ 0 & -1 & 2 & -1\\ 0 & 0 & -1 & 2\end{pmatrix}. $$ {#eq:ope-bead-matrix}

Đây là ma trận của sợi dây có các hạt cườm trong F1. Giá trị riêng thấp nhất của nó là 0,364 eV. Mức đúng là 0,376. Mới bốn hạt cườm mà chỉ còn lệch 4 %.

| Số hạt cườm | Mức 1, eV | Mức 2, eV | Mức 3, eV |
| ---: | ---: | ---: | ---: |
| 4 | 0,364 | 1,316 | 2,494 |
| 9 | 0,373 | 1,455 | 3,141 |
| 19 | 0,375 | 1,492 | 3,322 |
| 99 | 0,376 | 1,504 | 3,382 |
| vô tận | 0,376 | 1,504 | 3,384 |

Thêm hạt cườm thì thêm hàng, và các con số tiến đến các mức. Vậy bạn có thể nghĩ về toán tử như một ma trận có vô số hàng, và về hàm số như một mũi tên có vô số thành phần, mỗi vị trí một thành phần (@fig:ope-matrix-and-operator). Những gì bạn đã học về vectơ riêng vẫn còn nguyên.

::: figure fig:ope-matrix-and-operator {fig=q1-03-matrix-and-operator width=0.95}
Bên trái, một ma trận làm ra một danh sách số từ một danh sách số. Bên phải, một toán tử làm ra một đường cong từ một đường cong. Càng thêm hạt cườm, hình bên trái càng trở thành hình bên phải.
:::

Điều này không chỉ để yên lòng. Một chương trình tính phân tử không chứa nổi một hàm có vô số vị trí. Nó chứa các danh sách và các bảng. Từ Chương 7 trở đi ta cũng làm thế, với những danh sách tốt hơn các hạt cườm.

## Năng lượng trung bình của một parabol {#sec:ope-average-energy}

Parabol không có một năng lượng duy nhất. Nhưng nó là một trạng thái tốt: nó bằng không ở hai bức tường và có một ngọn đồi. Ít nhất nó phải có một năng lượng *trung bình*. Tìm nó bằng cách nào?

Ở mỗi vị trí, ta có một con số cho năng lượng chuyển động, độ cong chia cho độ cao, $\hat T\psi/\psi$. Và mỗi vị trí có xác suất của nó, $\psi^2\mathrm{d}x$. Vậy hãy làm như đã làm với các vị trí: nhân mỗi số với xác suất của nó, rồi cộng.
$$ \int \psi^2\,\frac{\hat T\psi}{\psi}\,\mathrm{d}x = \int \psi\,\hat T\psi\,\mathrm{d}x. $$

Phép chia biến mất. Thế thì tốt, vì ở nút nó sẽ là phép chia cho không.

::: example ex:ope-parabola-energy (Năng lượng trung bình của parabol)
Với đúng độ cao, parabol là $\psi = Bx(L - x)$, trong đó $B^2 = 30/L^5$ (@exr:box-parabola). Toán tử biến nó thành đường phẳng $\hat T\psi = 2B \times 0{,}0381$ eV nm². Diện tích dưới đường $x(L - x)$ là $L^3/6$. Vậy
$$ \int\psi\,\hat T\psi\,\mathrm{d}x = \qty{0.0381}{eV.nm^2} \times 2B^2 \times \frac{L^3}{6} = \frac{10 \times \qty{0.0381}{eV.nm^2}}{L^2}. $$
Với $L = 1$ nm, nó bằng 0,381 eV. Mức 1 có 0,376 eV.
:::

Parabol đắt hơn hàm thấp nhất thật sự 1,3 %. Bạn có thể đi tìm một hàm rẻ hơn mức 1. Bạn sẽ không tìm được. Chương 7 nói vì sao, và biến điều đó thành một công cụ.

Bây giờ ta viết được quy tắc cho đại lượng bất kì. Ở mục sau, ta sẽ cần những hàm có số phức. Khi ấy, một trong hai chữ $\psi$ được thêm dấu sao, $\psi^*$, nghĩa là mỗi chữ i đổi thành −i. Với các hàm thực của mục này, dấu sao không làm gì cả.

::: definition def:ope-average (Trung bình của một đại lượng trong một trạng thái) {lean="none: mỗi giá trị nhân với xác suất của nó, viết thành một diện tích"}
Trong trạng thái đã chuẩn hoá $\psi$, đại lượng có toán tử $\hat A$ có trung bình
$$ \langle A\rangle = \int \psi^*\,\hat A\psi\,\mathrm{d}x. $$ {#eq:ope-average}
:::

Hãy thử nó với những trường hợp cũ. Với vị trí, toán tử $\hat x$ nhân với $x$, và @eq:ope-average trở thành @eq:ope-mean-place. Với một hàm riêng, $\hat A\psi = a\psi$, và trung bình là $a$ nhân với một. Vậy trung bình là $a$, và độ trải bằng không, vì $\langle A^2\rangle = a^2$. Thế nên *trong một hàm riêng, đại lượng có một giá trị xác định.* Lần đo nào cũng cho $a$. Vì thế mà các hàm riêng quan trọng đến vậy.

## Vuông góc với nhau {#sec:ope-right-angles}

Nhân mức 1 với mức 2, từng vị trí một, và nhìn diện tích. Ở nửa trái, tích dương; ở nửa phải, tích âm; và hai phần bằng nhau (@fig:ope-two-functions-at-right-angles). Diện tích bằng không. Hãy thử 1 với 3, hay 2 với 3. Lần nào cũng bằng không.

::: figure fig:ope-two-functions-at-right-angles {fig=q1-03-two-functions-at-right-angles width=0.95}
Tích của mức 1 với mức 2, và tích của mức 1 với mức 3. Diện tích ở trên trục bằng diện tích ở dưới trục.
:::

Với hai mũi tên, tổng các tích của những thành phần bằng không khi chúng vuông góc với nhau. Hàm số là một mũi tên có vô số thành phần, và tổng đã trở thành diện tích. Vậy ta nói hai hàm này cũng vuông góc với nhau. Từ dùng ở đây là *trực giao*, và tính chất ấy là **tính trực giao**.

Trong F1, các vectơ riêng của một ma trận đối xứng vuông góc với nhau (@der:eig-orthogonal). Lí do ấy dùng được cả ở đây. Trong một tích, ma trận đối xứng được chuyển từ mũi tên này sang mũi tên kia. Toán tử $\hat H$ cũng được phép làm thế:
$$ \int \phi\,\hat H\psi\,\mathrm{d}x = \int \psi\,\hat H\phi\,\mathrm{d}x $$ {#eq:ope-change-sides}
với hai hàm thực bằng không ở hai bức tường. Với phần có $V$ thì ai cũng thấy, vì một tích không có thứ tự. Với phần có độ cong, hãy nhìn đạo hàm của $\phi\psi' - \psi\phi'$. Nó là $\phi\psi'' - \psi\phi''$. Vậy diện tích dưới đường $\phi\psi'' - \psi\phi''$ là giá trị của $\phi\psi' - \psi\phi'$ ở tường phải trừ giá trị ở tường trái. Cả hai đều bằng không, vì ở đó cả hai hàm bằng không.

::: derivation der:ope-orthogonal (Mức khác nhau thì vuông góc) {lean="none: một toán tử, chuyển sang trái và sang phải"}
Cho $\hat H\psi_1 = E_1\psi_1$ và $\hat H\psi_2 = E_2\psi_2$. Hãy nhìn diện tích dưới đường $\psi_1\hat H\psi_2$ theo hai cách.

*Cách thứ nhất.* $\hat H$ tác dụng lên $\psi_2$ và cho $E_2\int\psi_1\psi_2\,\mathrm{d}x$.

*Cách thứ hai.* Theo @eq:ope-change-sides, nó được phép tác dụng lên $\psi_1$ và cho $E_1\int\psi_1\psi_2\,\mathrm{d}x$.

Cả hai là cùng một con số, vậy
$$ (E_2 - E_1)\int\psi_1\psi_2\,\mathrm{d}x = 0. $$ {#eq:ope-orthogonal}
Nếu hai năng lượng khác nhau thì diện tích phải bằng không.
:::

Chứng minh này không đòi cái hộp phải phẳng. Nó đúng với mọi cái giếng, sàn ra sao cũng được. Nếu hai trạng thái có *cùng* năng lượng, chứng minh im lặng. Khi ấy bạn được chọn cặp sao cho chúng vuông góc, như sin và cosin trên cái vòng (@sec:box-ring).

::: remark
**Một từ bạn sẽ gặp.** Toán tử được phép đổi bên như thế có tên là *toán tử Hermite* (tiếng Anh *Hermitian*), theo tên Charles Hermite. Với hàm phức thì một bên có dấu sao. Toán tử như vậy chỉ có những giá trị riêng là số thực, và ta cần điều đó: kết quả đọc trên thang của một dụng cụ là một số thực. Mọi đại lượng đo được đều có toán tử thuộc loại này.
:::

::: check chk:ope-operators
1. @fig:ope-check-own-function vẽ ba hàm, và cái mà một toán tử làm ra từ mỗi hàm. Hàm nào là hàm riêng, và giá trị riêng là bao nhiêu?
2. $\mathrm{e}^{-3x}$ có phải là hàm riêng của $\mathrm{d}/\mathrm{d}x$ không? Còn $x^2$?
3. Hàm $\psi$ là một hàm riêng của $\hat H$ với 2 eV. $\hat H(5\psi)$ là gì, và trạng thái $5\psi$ có năng lượng bao nhiêu sau khi bạn chuẩn hoá nó?
4. Một trạng thái có năng lượng trung bình 0,5 eV, trong cái hộp có các mức 0,376 và 1,504 eV. Nó có phải là hàm riêng không?
:::

::: figure fig:ope-check-own-function {fig=q1-03-check-own-function width=0.95}
Cho câu hỏi thứ nhất. Đường nét liền đi vào, và đường nét đứt đi ra.
:::
