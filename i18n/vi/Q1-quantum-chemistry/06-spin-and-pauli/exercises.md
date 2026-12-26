---
title: Bài tập
source: content/Q1-quantum-chemistry/06-spin-and-pauli/exercises.md
source_hash: be314e14
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính, và viết điều bạn đoán ra giấy. Những con số không ghi nguồn là do chúng tôi đặt ra. Bạn được dùng $h^2/8m_\mathrm{e} = 0{,}376$ eV nm², và "một cái hộp" luôn có nghĩa là một cái hộp phẳng có tường cứng.

## Những bước đầu tiên

::: exercise exr:spi-allowed-numbers {level=1 kind=computation}
Có người viết bốn con số $(n, \ell, m_\ell, m_s)$ cho mỗi electron.

- *(a)* Bộ số nào trong đây có thể thuộc về một electron: $(2, 1, 0, +\frac12)$, $(1, 1, 0, -\frac12)$, $(3, 2, -2, -\frac12)$, $(2, 0, 0, 0)$?
- *(b)* Một nguyên tử lithium được cho là $(1,0,0,+\frac12)$, $(1,0,0,-\frac12)$, $(1,0,0,+\frac12)$. Hàm của ba electron trông thế nào?
- *(c)* Trong một nguyên tử, bao nhiêu electron có thể có $n = 3$ và $m_s = +\frac12$?
:::

::: exercise exr:spi-ninety-degrees {level=1 kind=computation}
Một chùm 2000 nguyên tử đang lên theo $z$.

- *(a)* Bao nhiêu nguyên tử đi lên theo một nam châm xoay đi 45°, 90° và 150°?
- *(b)* Ở góc nào thì cứ mười nguyên tử có chín nguyên tử đi lên?
- *(c)* Hãy tính trung bình của $+1$ và $-1$ cho 45°, và so nó với cosin.
:::

::: exercise exr:spi-sign-of-a-table {level=1 kind=computation}
Lấy bảng $\begin{vmatrix} 1 & 2 & 1 \\ 0 & 1 & 3 \\ 2 & 1 & 1 \end{vmatrix}$.

- *(a)* Hãy tính nó dọc theo hàng trên cùng.
- *(b)* Đổi chỗ hai hàng cuối và tính lại.
- *(c)* Hãy sửa *một hàng* của bảng để giá trị chắc chắn bằng không. Hãy làm việc này mà không nhân gì cả.
:::

::: exercise exr:spi-two-hydrogens {level=1 kind=context views=true}
Proton có spin một phần hai và dấu trừ, như electron. Một phân tử hydrogen có hai proton. Vì vậy có hai loại khí hydrogen, một loại có spin của hai proton làm thành singlet và một loại làm thành triplet. Trong khí ấm, mỗi hàm trong bốn hàm spin có mặt thường xuyên như nhau.

- *(a)* Hãy vẽ bốn hàm spin, và bên cạnh chúng là bốn phân tử. Loại triplet chiếm tỉ lệ bao nhiêu trong khí ấm?
- *(b)* Đổi chỗ hai proton là quay phân tử nửa vòng. Ở các trạng thái có số 0, 2, 4, ... của một phân tử đang quay, sau nửa vòng hàm trở lại với cùng một dấu, còn với 1, 3, 5, ... thì nó đổi dấu (Chương 4). Loại nào có những số nào?
- *(c)* Người ta làm lạnh khí ấy đến lạnh như hydrogen lỏng. Loại nào có thể ngừng quay hẳn?
:::

## Hai ý cùng một lúc

::: exercise exr:spi-three-in-a-box {level=2 kind=computation}
*Trước khi tính.* Ba electron không có điện tích ở trong một cái hộp dài 0,5 nm. Lần đầu chúng được tự chọn spin, lần sau cả ba spin đều lên. Trường hợp nào có năng lượng thấp nhất cao hơn, và cao gấp chừng mấy lần? Hãy viết điều này ra trước, kèm đơn vị bạn sẽ dùng.

- *(a)* Tính cả hai năng lượng.
- *(b)* Nếu năng lượng của cái hộp thứ hai phải thấp bằng của cái thứ nhất, nó phải dài bao nhiêu?
- *(c)* Với dấu cộng thì năng lượng sẽ là bao nhiêu?
:::

::: exercise exr:spi-second-zero {level=2 kind=computation views=true}
Hai electron cùng spin ở các trạng thái 1 và 3 của một cái hộp. Electron thứ nhất được tìm thấy ở $0{,}3L$ (@fig:spi-problem-second-zero).

- *(a)* Đường cong của electron thứ hai bằng không ở hai chỗ trong hộp. Chỗ nào phải có với hai orbital bất kì?
- *(b)* Hãy chỉ ra rằng $\sin a\,\sin 3b - \sin 3a\,\sin b = 4\sin a\,\sin b\,(\sin^2 a - \sin^2 b)$. Bạn cần $\sin 3b = 3\sin b - 4\sin^3 b$.
- *(c)* Biểu thức này bằng không ở đâu? Hãy vẽ mọi chỗ bằng không lên mặt phẳng của hai electron.
- *(d)* Nếu cái hộp thay đổi một chút, chỗ bằng không thứ hai có còn đó không?
:::

::: figure fig:spi-problem-second-zero {fig=q1-06-problem-second-zero width=0.9}
Cho @exr:spi-second-zero. Xác suất của electron thứ hai, khi electron thứ nhất được tìm thấy ở chỗ đường thẳng đứng. Tính cho trạng thái 1 và 3.
:::

::: exercise exr:spi-magnets-in-a-row {level=2 kind=computation views=true}
Các nguyên tử đang lên theo $z$. Bạn muốn chúng lên theo $x$, cách đó một phần tư vòng, và bạn được dùng bao nhiêu nam châm tuỳ ý. Mỗi nam châm chỉ cho chùm trên của nó đi qua (@fig:spi-problem-magnets-in-a-row).

- *(a)* Trong 1000 nguyên tử, bao nhiêu nguyên tử đến nơi với một nam châm ở 90°?
- *(b)* Còn với hai nam châm, ở 45° và ở 90°?
- *(c)* Còn với sáu nam châm, mỗi cái xoay thêm 15° so với cái trước?
- *(d)* Hãy vẽ mũi tên trên giấy sau mỗi nam châm trong hai nam châm của (b). Phần bị mất đi đâu?
- *(e)* Với chín mươi nam châm, bạn dự đoán gì?
:::

::: figure fig:spi-problem-magnets-in-a-row {fig=q1-06-problem-magnets-in-a-row width=1}
Cho @exr:spi-magnets-in-a-row. Một, hai và sáu nam châm giữa cùng hai hướng. Số nguyên tử đến nơi để bạn tìm.
:::

::: exercise exr:spi-normalize {level=2 kind=derivation}
Hai orbital $\psi_a$ và $\psi_b$ của hai nguyên tử khác nhau đã chuẩn hoá, nhưng không trực giao với nhau. Độ xen phủ của chúng là $S = \int\psi_a\psi_b\,\mathrm{d}\tau$.

- *(a)* Hãy chỉ ra rằng $\psi_a(1)\psi_b(2) \pm \psi_b(1)\psi_a(2)$ cần thừa số $1/\sqrt{2(1 \pm S^2)}$.
- *(b)* Thừa số ấy là bao nhiêu khi $S = 0$ và khi $S = 0{,}6$?
- *(c)* Điều gì xảy ra với hàm kiểu trừ khi $S$ tiến đến 1, và vì sao phải như thế?
:::

::: exercise exr:spi-magnesium {level=2 kind=data}
Đây là tất cả mười hai cái giá của một nguyên tử magnesium (magie), tính bằng eV [@kramida2024]: 7,65; 15,04; 80,14; 109,27; 141,33; 186,76; 225,02; 265,92; 327,99; 367,49; 1761,80; 1962,66.

- *(a)* Các bước nhảy lớn ở đâu? Hãy chia mỗi giá cho giá đứng ngay trước nó.
- *(b)* Có bao nhiêu electron ở mức thứ nhất, thứ hai và thứ ba?
- *(c)* Cái giá cuối cùng không cần đến bảng. Hãy tính nó từ $Z$.
- *(d)* Tính tổng của hai giá cuối theo @eq:spi-all-in-1s. Nó đúng đến đâu? Vì sao sai số tương đối nhỏ hơn ở helium?
:::

::: exercise exr:spi-chair {level=2 kind=estimation}
Một cái ghế gỗ cao 90 cm và nặng 5 kg. Phần lớn khối lượng của nó là carbon và oxygen. Một buổi sáng, các electron mang dấu cộng.

- *(a)* Trong một nguyên tử carbon có sáu electron ở 1s, ngọn đồi của đám mây nằm ở đâu? Trong kim cương, hai hạt nhân carbon cách nhau 154 pm.
- *(b)* Chúng tôi đã tính hai nguyên tử carbon như thế, với cả mười hai electron trong một orbital. Hai hạt nhân của chúng cách nhau 17 pm. Nếu mọi khoảng cách co lại cùng một số lần, cái ghế sẽ cao bao nhiêu?
- *(c)* Khối lượng riêng của nó sẽ là bao nhiêu? Ghế gỗ có 0,6 g/cm³.
- *(d)* Câu trả lời của bạn cho (b) là một giới hạn trên hay một giới hạn dưới?
:::

::: exercise exr:spi-helium-three {level=2 kind=data}
Helium lạnh chảy qua những lỗ nhỏ nhất mà không có ma sát. Helium thường, ⁴He, làm được như vậy ở dưới 2,17 K. Loại hiếm ³He ít hơn một neutron, và nó chỉ làm được như vậy ở dưới 0,0025 K [@wikipediaheliumthree2026] (@fig:spi-problem-helium-three).

- *(a)* Hãy đếm các hạt có spin một phần hai trong một nguyên tử của mỗi loại: electron, proton và neutron.
- *(b)* Bạn đổi chỗ hai nguyên tử nguyên vẹn. Mỗi hạt trong chúng mang đến một thừa số $-1$. Bạn được dấu nào với ⁴He, và dấu nào với ³He?
- *(c)* Những nguyên tử nào có thể cùng vào hết một trạng thái?
- *(d)* Hai nguyên tử ³He có thể làm gì để có được dấu của ⁴He? Vì sao việc này cần lạnh hơn nhiều đến thế?
:::

::: figure fig:spi-problem-helium-three {fig=q1-06-problem-helium-three width=0.9}
Cho @exr:spi-helium-three. Hai loại helium, và nhiệt độ mà ở dưới đó mỗi loại chảy không có ma sát [@wikipediaheliumthree2026]. Màu đỏ với dấu cộng: một proton. Màu trắng: một neutron. Trên thang đo, mỗi bước là mười lần.
:::

## Cho một buổi tối dài

::: exercise exr:spi-squared-distance {level=3 kind=derivation}
Khoảng cách trung bình ở @ex:spi-average-distance đến từ một chương trình. Trung bình của *bình phương* khoảng cách thì làm được bằng tay.

- *(a)* Viết $(x_1 - x_2)^2$ thành ba số hạng, và tìm trung bình của nó cho tích có tên. Bạn cần $\langle x\rangle = L/2$ và $\langle x^2\rangle_j = L^2\bigl(\tfrac13 - \tfrac{1}{2\pi^2j^2}\bigr)$.
- *(b)* Số hạng trộn của $\Psi_\pm^2$ thêm vào điều gì? Hãy chỉ ra rằng nó cho $\mp 2X^2$ với $X = \int_0^L \psi_1\,x\,\psi_2\,\mathrm{d}x$.
- *(c)* Với trạng thái 1 và 2, tích phân này là $X = -\frac{16}{9\pi^2}L$. Hãy tính ba trung bình.
- *(d)* Lấy căn bậc hai và so chúng với 0,27; 0,16 và 0,38. Vì sao chúng lớn hơn một chút?
:::

::: exercise exr:spi-touch {level=3 kind=derivation}
Hãy tưởng tượng hai hạt có spin một phần hai chỉ đẩy nhau *khi chúng chạm nhau*. Lực đẩy ấy có năng lượng bằng $g$ nhân với xác suất, trên một đơn vị độ dài, để chúng ở cùng một chỗ. Vậy với một hàm của hai vị trí, năng lượng là $g\int_0^L \Psi(x, x)^2\,\mathrm{d}x$.

- *(a)* Hãy chỉ ra rằng với lực đẩy này, $K_{ab} = J_{ab}$ cho hai orbital bất kì.
- *(b)* Năng lượng của singlet và của triplet là bao nhiêu, tính theo $J_{ab}$? Khoảng chênh là bao nhiêu?
- *(c)* Tính $J_{12}$ cho trạng thái 1 và 2 của một cái hộp, và năng lượng của hai hạt cùng ở trạng thái 1.
- *(d)* Một chất khí gồm những nguyên tử như thế, ở gần không độ tuyệt đối, có mọi spin đều lên. Các nguyên tử của nó va vào nhau có thường xuyên không?
:::

::: exercise exr:spi-triangle-on-a-ring {level=3 kind=computation}
Ba electron có spin lên ở trên một cái vòng. Điện tích của chúng đã tắt. Chúng nhận ba hàm thấp nhất của cái vòng (Chương 2): một hằng số, $\cos\varphi$ và $\sin\varphi$.

- *(a)* Hãy chỉ ra rằng, không kể một thừa số, định thức là
$$ D = \begin{vmatrix} 1 & \cos\varphi_1 & \sin\varphi_1 \\ 1 & \cos\varphi_2 & \sin\varphi_2 \\ 1 & \cos\varphi_3 & \sin\varphi_3 \end{vmatrix} . $$
- *(b)* Tính $D^2$ cho các góc 0°, 60°, 120°, rồi cho 0°, 90°, 180°, và cho 0°, 120°, 240°.
- *(c)* Mỗi lần, hãy vẽ tam giác của ba điểm và tìm diện tích của nó, với cái vòng có bán kính 1. Bạn nhận thấy gì?
- *(d)* Cách xếp nào có xác suất lớn nhất? Không gì đẩy các electron này. Vậy trật tự ấy từ đâu mà có?
:::

::: exercise exr:spi-white-dwarf {level=3 kind=estimation}
Bên cạnh ngôi sao sáng Sirius có một ngôi sao nhỏ, Sirius B. Khối lượng của nó bằng 1,02 lần khối lượng Mặt Trời, tức là 1,02 × 1,99 × 10³⁰ kg, và bán kính của nó là 5630 km, nhỏ hơn bán kính Trái Đất [@wikipediasirius2026]. Một ngôi sao loại này không còn tạo ra nhiệt bằng phản ứng nhiệt hạch nữa, và các electron chống đỡ nó trước trọng lượng của chính nó [@wikipediawhitedwarf2026] (@fig:spi-problem-white-dwarf).

- *(a)* Hãy tính khối lượng riêng. Một xentimét khối nặng bao nhiêu?
- *(b)* Ngôi sao phần lớn là carbon và oxygen, cứ hai hạt của hạt nhân thì có một electron. Nó có bao nhiêu electron? Khối lập phương nhỏ dành cho *hai* electron lớn bao nhiêu?
- *(c)* Hãy nhốt hai electron vào một khối lập phương như thế, ở trạng thái thấp nhất. Trong một khối lập phương, năng lượng của ba chiều cộng lại. Năng lượng của một electron là bao nhiêu?
- *(d)* So nó với 490 eV, là năng lượng giữ electron cuối cùng của một nguyên tử carbon. Trong ngôi sao này có còn nguyên tử không?
- *(e)* So nó với $m_\mathrm{e}c^2$ = 511 keV. Điều này nói gì về công thức của bạn?
:::

::: figure fig:spi-problem-white-dwarf {fig=q1-06-problem-white-dwarf width=0.9}
Cho @exr:spi-white-dwarf. Sirius B và Trái Đất, cùng một thang đo. Các mũi tên trong vết cắt cho thấy trọng lượng, kéo vào trong, và các electron, cần có chỗ.
:::

::: exercise exr:spi-four-hands {level=3 kind=context}
Hãy tưởng tượng một thế giới mà ở đó electron có *bốn* câu trả lời cho một nam châm thay cho hai, và vẫn mang dấu trừ. Các orbital và thứ tự của các mức giống như ở thế giới của ta.

- *(a)* Một orbital chứa được bao nhiêu electron? Ba hàng đầu của bảng tuần hoàn kết thúc ở đâu?
- *(b)* Những nguyên tố nào của ta sẽ là khí hiếm của thế giới ấy?
- *(c)* Nguyên tố nào sẽ là kim loại mềm đầu tiên có một electron ngoài?
- *(d)* Nhiều nhất bao nhiêu nguyên tử hydrogen có thể dùng chung một orbital liên kết? Bạn nói được gì về nước?
:::
