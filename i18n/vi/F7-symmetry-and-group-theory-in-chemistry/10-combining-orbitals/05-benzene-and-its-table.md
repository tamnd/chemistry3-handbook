---
title: Benzene và cái bảng của nó
source: content/F7-symmetry-and-group-theory-in-chemistry/10-combining-orbitals/05-benzene-and-its-table.md
source_hash: 232e81c5
translator: agent:vi-2026-12
reviewed_by: ""
---

Benzene có sáu nguyên tử carbon trên một vòng phẳng. Trên mỗi nguyên tử có một đám mây 2p đứng vuông góc với vòng, cộng ở trên và trừ ở dưới. Tổng trên các phép có thể xếp loại sáu đám mây này. Nhưng muốn thế bạn cần một cái bảng, bảng của $\mathrm{D_{6h}}$, và nó có mười hai hàng. Bạn sẽ dựng nó trong ba bước, và bước nào bạn cũng đã gặp rồi.

## Mười hai hàng từ ba hàng {#sec:cmb-d6h}

Hãy bắt đầu với $\mathrm{D_3}$: ba phép quay quanh trục chính (kể cả phép không làm gì) và ba phép nửa vòng quanh các trục ngang. Nó có những con số của ammonia (@sec:apt-same-numbers).

**Thêm một phép nửa vòng.** Hãy quay hình lục giác 180° quanh trục chính của nó, $C_2$. Phép này đổi chỗ được với từng phép trong sáu phép kia: phép nào làm trước cũng thế. Vậy mỗi hàng của $\mathrm{D_3}$ cho hai hàng, một hàng có $+1$ cho phép nửa vòng và một hàng có $-1$ (@sec:apt-double). Phép nửa vòng làm ra các phép mới từ các phép cũ. Phép quay 120° và phép nửa vòng gộp lại là phép quay 60°. Trục đi qua hai đỉnh trở thành trục đi vào giữa các đỉnh. Vậy 6 phép thành 12, và 3 hàng thành 6.

| $\mathrm{D_6}$ | từ | $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ |
| ---- | ------ | ---- | ---- | ---- | ---- | ---- | ---- |
| $\mathrm{A_1}$ | $\mathrm{A_1}$, + | 1 | 1 | 1 | 1 | 1 | 1 |
| $\mathrm{A_2}$ | $\mathrm{A_2}$, + | 1 | 1 | 1 | 1 | −1 | −1 |
| $\mathrm{B_1}$ | $\mathrm{A_1}$, − | 1 | −1 | 1 | −1 | 1 | −1 |
| $\mathrm{B_2}$ | $\mathrm{A_2}$, − | 1 | −1 | 1 | −1 | −1 | 1 |
| $\mathrm{E_1}$ | $\mathrm{E}$, − | 2 | 1 | −1 | −2 | 0 | 0 |
| $\mathrm{E_2}$ | $\mathrm{E}$, + | 2 | −1 | −1 | 2 | 0 | 0 |

Các tên theo quy tắc của Chương 6. Một hàng có một hướng, đổi dấu trong phép quay 60°, là một hàng $\mathrm{B}$.

*Thử hai hàng bằng tay.* Hãy lấy $\mathrm{E_1}$ và $\mathrm{E_2}$, và đếm các phép: $2\cdot2 + 2\cdot1\cdot(-1) + 2\cdot(-1)(-1) + (-2)\cdot2 = 4 - 2 + 2 - 4 = 0$. Hai hàng này vuông góc. Chương trình đã kiểm tra mọi cặp còn lại.

**Thêm cái tâm.** Phép nghịch đảo $i$ cũng đổi chỗ được với mỗi phép. Vậy 12 phép thành 24, và mỗi hàng cho một hàng có chữ $\mathrm g$ và một hàng có chữ $\mathrm u$. Ở nửa sau của bảng, hàng $\mathrm g$ lặp lại các con số của nó, còn hàng $\mathrm u$ lặp lại chúng với dấu ngược.

::: figure fig:cmb-d6h {fig=f7-10-d6h-from-smaller width=1}
Bảng của $\mathrm{D_{6h}}$ mọc ra từ ba hàng. Trước hết là một dấu cho phép nửa vòng, rồi một dấu cho cái tâm: $3 \cdot 2 \cdot 2 = 12$.
:::

Các tên mới ở nửa sau đến từ các tên cũ. Phép nghịch đảo làm sau một phép nửa vòng là phép gương vuông góc với trục của phép nửa vòng ấy. Vậy $i\,C_2$ là $\sigma_\mathrm{h}$, mặt phẳng của vòng. $C_2'$ đi qua hai nguyên tử, và $i\,C_2'$ là một cái gương đi *vào giữa* các nguyên tử, $\sigma_\mathrm{d}$. Các gương đi qua các nguyên tử là $\sigma_\mathrm{v}$, và chúng đến từ $C_2''$.

## Sáu đám mây trên sáu nguyên tử {#sec:cmb-six}

::: example ex:cmb-benzene-six (Sáu tổ hợp của benzene)
*Nguyên tử nào ở nguyên chỗ, và với dấu nào?* Trừ $E$ ra, không phép quay nào quanh trục chính giữ một nguyên tử ở nguyên chỗ. Phép nửa vòng $C_2'$ giữ hai nguyên tử nằm trên trục của nó, nhưng nó lật ngược đám mây của chúng: −2. Gương $\sigma_\mathrm{h}$ giữ cả sáu nguyên tử và lật ngược mọi đám mây: −6. Gương $\sigma_\mathrm{v}$ giữ hai nguyên tử cùng đám mây của chúng: 2. Mọi phép khác cho 0.

| $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ | $i$ | $2S_3$ | $2S_6$ | $\sigma_\mathrm h$ | $3\sigma_\mathrm d$ | $3\sigma_\mathrm v$ |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| 6 | 0 | 0 | 0 | −2 | 0 | 0 | 0 | 0 | −6 | 0 | 2 |

*Tách ra.* Chỉ bốn cột là đáng kể, với 1, 3, 1 và 3 phép. Hàng $\mathrm{A_{2u}}$ có ở đó 1; −1; −1; 1, và $6 + 6 + 6 + 6 = 24$, nên nó có mặt trong bộ một lần. Hàng nào có $+2$ cho $\sigma_\mathrm h$, như $\mathrm{E_{1u}}$ hay $\mathrm{E_{2g}}$, thì cho $12 - 12 = 0$. Cuối cùng
$$ \mathrm{a_{2u}} + \mathrm{e_{1g}} + \mathrm{e_{2u}} + \mathrm{b_{2g}}, \qquad 1 + 2 + 2 + 1 = 6 . $$

*Vẽ chúng ra.* Hãy bắt đầu từ đám mây trên nguyên tử 1. Sáu phép quay quanh trục chính đưa nó đi quanh vòng, đến mỗi nguyên tử một lần. Vậy hãy viết đặc biểu của sáu phép quay ấy lên các nguyên tử:

| Hàng | nguyên tử 1 | 2 | 3 | 4 | 5 | 6 | số lần đổi dấu |
| ------ | ---- | ---- | ---- | ---- | ---- | ---- | ------ |
| $\mathrm{a_{2u}}$ | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| $\mathrm{e_{1g}}$ | 2 | 1 | −1 | −2 | −1 | 1 | 2 |
| | 0 | 1 | 1 | 0 | −1 | −1 | 2 |
| $\mathrm{e_{2u}}$ | 2 | −1 | −1 | 2 | −1 | −1 | 4 |
| | 0 | 1 | −1 | 0 | 1 | −1 | 4 |
| $\mathrm{b_{2g}}$ | 1 | −1 | 1 | −1 | 1 | −1 | 6 |

Thành viên thứ hai của mỗi cặp là người bạn vuông góc với thành viên thứ nhất. Bạn tìm ra nó như với ammonia, từ tổng bắt đầu ở nguyên tử 2.
:::

::: figure fig:cmb-six-atoms {fig=f7-10-six-atoms-under-moves width=1 interactive=six-atoms-under-moves}
Hình lục giác trong sáu của mười hai loại phép của nó. Các nguyên tử được đánh dấu thì ở nguyên chỗ. Nếu đám mây trên một nguyên tử như thế bị lật ngược, nó được tính là −1.
:::

*Vì sao bạn được phép chỉ dùng sáu trong 24 phép?* Các phép khác lại đưa đám mây đến chính sáu nguyên tử ấy. Với bốn hàng của bộ này, chúng cho cùng hình mẫu thêm ba lần nữa. Sáu phép quay đủ để phân biệt bốn hàng này với nhau. Trong một nhóm nhỏ hơn, hai hàng có thể thành một, và khi đó đường tắt sẽ trộn chúng với nhau.

::: figure fig:cmb-six-combinations {fig=f7-10-six-combinations width=1 interactive=six-combinations}
Sáu tổ hợp của benzene, mỗi màu là một dấu của phía trên. Các nét xám là những chỗ dấu thay đổi. Bên cạnh mỗi hình là mức của nó.
:::

## Một, hai, hai, một {#sec:cmb-one-two-two-one}

Các hàng cho hình dạng, và bây giờ một quy tắc từ bên ngoài cho năng lượng. Phương pháp Hückel ở dạng đơn giản nhất chỉ tính các nguyên tử cạnh nhau trên vòng. Tập Q1 trình bày nó cùng các lí do và giới hạn (@law:huc-matrix). Một đám mây có năng lượng $\alpha$ khi nó đứng một mình, và thêm $\beta$, một số âm, cho mỗi nguyên tử bên cạnh cùng dao động với nó. Với nguyên tử $k$, quy tắc là: tổng của hai số bên cạnh bằng $x$ nhân với số của chính nguyên tử ấy, và năng lượng là $\alpha + x\beta$.

Hãy thử. Trong (1, 1, 1, 1, 1, 1), mỗi nguyên tử có hai số 1 bên cạnh, nên $x = 2$. Trong (2, 1, −1, −2, −1, 1), nguyên tử 1 có số 2, và hai số bên cạnh cộng lại là $1 + 1 = 2$, nên $x = 1$. Nguyên tử 2 có số 1, và hai số bên cạnh cho $2 - 1 = 1$, nên lại có $x = 1$. Trong (2, −1, −1, 2, −1, −1), nguyên tử 1 cho $-2 = -1\cdot2$, nên $x = -1$. Ở hàng cuối, nguyên tử nào cũng thấy bên cạnh hai số trái dấu, và $x = -2$.

::: figure fig:cmb-one-two-two-one {fig=f7-10-one-two-two-one width=1}
Các mức của benzene. Dấu đổi càng nhiều lần quanh vòng thì mức càng cao. Sáu electron lấp đầy ba orbital ở dưới.
:::

Bạn không giải một phương trình sáu ẩn nào. Đối xứng đã tìm ra lời giải từ trước, và quy tắc chỉ đọc ra năng lượng của chúng. Với một vòng sáu thì làm như thế là trọn vẹn, vì mỗi hàng chỉ có mặt trong bộ một lần. Nếu một hàng có mặt hai lần, như $\mathrm{a_1}$ trong nước, thì bạn vẫn phải trộn hai hàm, nhưng không quá hai.

Sáu electron nằm ở $\alpha + 2\beta$, hai cái, và ở $\alpha + \beta$, bốn cái. Cộng lại là $6\alpha + 8\beta$. Ba liên kết đôi riêng rẽ sẽ có $6\alpha + 6\beta$. Phần chênh $2\beta$ là cái mà vòng được lợi theo quy tắc này (@ex:huc-benzene).

## Một vòng bốn {#sec:cmb-square}

Hãy trở lại với bốn người đánh trống. Ở đầu chương, họ đứng thành vòng, và ba cách đánh hai người ngược với hai người trông như nhau. Có thật thế không? Trong hình tứ diện thì đúng, vì có phép đưa mỗi cách trong ba cách đến chỗ của mỗi cách kia. Trong hình vuông thì không. Ở đó, phép quay một phần tư vòng đổi chỗ + + − − với + − − +, còn + − + − thì bị đưa thành hình mẫu ngược lại của chính nó. Không phép nào dẫn từ hai cách đầu đến cách thứ ba.

::: figure fig:cmb-square-of-four {fig=f7-10-square-of-four width=1}
Bốn đám mây trên hình vuông: một, hai và một. Trên hình tứ diện, cũng bốn dấu ấy cho một và ba.
:::

Vậy hình vuông cho $1 + 2 + 1$, với 0, 2, 2 và 4 lần đổi dấu. Số nguyên tử vẫn như ở methane, mà các mức thì khác. *Chính nhóm chia các mức ra.*

::: figure fig:cmb-check-ring {fig=f7-10-check-ring-of-five width=0.8}
Cho phần tự kiểm tra: một hình mẫu trên hình lục giác và một hình mẫu trên một vòng năm.
:::

::: check chk:cmb-benzene
1. Hình mẫu trên hình lục giác trong @fig:cmb-check-ring thuộc về hàng nào? Số $x$ của nó là bao nhiêu?
2. Vì sao số lần đổi dấu quanh một vòng không bao giờ là số lẻ?
3. Bộ 6; 0; 0; 0; −2; 0; 0; 0; 0; −6; 0; 2 có $-6$ cho $\sigma_\mathrm h$. Sáu hàng nào trong mười hai hàng có thể gạch đi ngay?
4. Hình mẫu trên vòng năm có một chỗ mà hai dấu giống nhau gặp nhau. Nó có thể là tổ hợp của một hàng duy nhất có một hướng không?
:::
