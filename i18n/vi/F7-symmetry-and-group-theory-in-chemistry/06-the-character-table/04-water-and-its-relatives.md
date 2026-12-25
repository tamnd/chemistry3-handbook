---
title: Nước và họ hàng của nó
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/04-water-and-its-relatives.md
source_hash: d6d5d5bf
translator: agent:vi-2026-12
reviewed_by: ""
---

Với ammonia, bạn cần một cặp mũi tên, vì phép quay 120° trộn $x$ với $y$. Nước chỉ có một phép quay nửa vòng và hai cái gương. Không phép nào trộn thứ gì cả. Mỗi mũi tên $x$, $y$, $z$ hoặc đứng yên, hoặc quay ngược lại. Vậy cả cái bảng của nó chỉ gồm cộng và trừ, và bạn viết xong nó trong lúc chờ ấm nước pha trà nóng lên.

## Bốn dấu {#sec:chr-four-signs}

::: figure fig:chr-water-plane {fig=f7-06-moves-on-the-water-plane width=1 interactive=moves-on-the-water-plane}
Phân tử nước nằm trong mặt phẳng của $y$ và $z$. Một gương chứa cả phân tử, còn gương kia cắt ngang nó và đổi chỗ hai nguyên tử hydrogen.
:::

Nước có bốn phép, và mỗi phép là một lớp riêng: $E$, $C_2$, $\sigma(xz)$ và $\sigma(yz)$. Vậy có bốn hàng, và bình phương của các số đứng đầu cộng lại bằng bốn. Hàng nào cũng là một hàng dấu.

Những dấu nào? Một hàng phải nhân với nhau như các phép. Làm $\sigma(xz)$ rồi $C_2$ thì được $\sigma(yz)$. Vậy hễ bạn đã chọn một dấu cho $C_2$ và một dấu cho $\sigma(xz)$, thì dấu cuối cùng là tích của chúng. Hai lần chọn tự do, mỗi lần hai dấu, cho bốn hàng. Bạn đã có đủ cả.

::: figure fig:chr-four-signs {fig=f7-06-four-signs-of-water width=0.85}
Bảng của nước. Hai cột chọn tự do, còn cột cuối là tích của hai cột đứng trước nó.
:::

Bây giờ hãy hỏi ai sống trong các hàng này. Mũi tên $z$ đứng yên trong cả bốn phép: nó ở $\mathrm{A_1}$. Mũi tên $x$ vuông góc với phân tử. Phép quay nửa vòng đảo ngược nó, gương $xz$ chứa nó, và gương $yz$ đảo ngược nó: 1; −1; 1; −1. Đó là $\mathrm{B_1}$. Mũi tên $y$ nằm trong mặt phẳng của phân tử, đi từ nguyên tử hydrogen này sang nguyên tử hydrogen kia: 1; −1; −1; 1. Đó là $\mathrm{B_2}$. Hàng $\mathrm{A_2}$ không có mũi tên nào. Chuyển động quay $R_z$ sống ở đó.

Mỗi đôi hàng chỉ cần thử một dòng: $\mathrm{B_1}$ với $\mathrm{B_2}$ cho $1 + 1 - 1 - 1 = 0$. Có sáu đôi, và đôi nào cũng có hai tích dấu cộng và hai tích dấu trừ. *Điều này đã kiểm tra, cho cái bảng này.*

## Thêm một dấu, số phép gấp đôi {#sec:chr-one-more-sign}

Nhiều phân tử có một nhóm nhỏ và thêm một phép nữa hoà hợp với mọi phép kia: phép nghịch đảo $i$. "Hoà hợp" nghĩa là thứ tự không bao giờ quan trọng: làm $i$ trước rồi quay thì cũng như quay trước rồi làm $i$. Khi đó cái bảng lớn được làm từ cái bảng nhỏ mà chẳng tốn công gì.

::: example ex:chr-c2h-from-c2 (Bảng của $\mathrm{C_{2h}}$ lấy từ bảng của $\mathrm{C_2}$)
*Phân tử.* trans-1,2-Dichloroethene phẳng, và hai nguyên tử chlorine của nó nằm ở hai góc đối nhau. Trục $C_2$ vuông góc với mặt phẳng. Ở giữa liên kết đôi có một tâm $i$. Phép thứ tư là $i$ nhân $C_2$, và đó là phép gương $\sigma_\mathrm{h}$ trong mặt phẳng của phân tử.

*Bảng nhỏ.* $\mathrm{C_2}$ có hai phép và hai hàng: 1; 1 có tên là $\mathrm A$, còn 1; −1 có tên là $\mathrm B$.

*Thêm một dấu.* Phép nghịch đảo có thể cho + hoặc −. Hãy viết g cho + và u cho −. Với g, nửa sau của hàng lặp lại nửa đầu. Với u, nửa sau là nửa đầu nhân với −1.

| | $E$ | $C_2$ | $i$ | $\sigma_\mathrm{h}$ |
| ---- | ---- | ---- | ---- | ---- |
| $\mathrm{A_g}$ | 1 | 1 | 1 | 1 |
| $\mathrm{B_g}$ | 1 | −1 | 1 | −1 |
| $\mathrm{A_u}$ | 1 | 1 | −1 | −1 |
| $\mathrm{B_u}$ | 1 | −1 | −1 | 1 |

*Thử lại.* Có bốn phép, bốn lớp và bốn hàng, và $1 + 1 + 1 + 1 = 4$. Lấy $\mathrm{B_g}$ với $\mathrm{A_u}$: $1 - 1 - 1 + 1 = 0$.
:::

::: figure fig:chr-c2h {fig=f7-06-c2h-from-two-signs width=1}
trans-1,2-Dichloroethene với trục, tâm và gương của nó, và bốn hàng lấy từ hai dấu.
:::

Hãy so cái bảng này với bảng của nước. Tên các cột khác nhau, và các hàng xếp theo thứ tự khác. Các con số thì vẫn là bốn hàng dấu ấy. Hai ô chứa những phân tử khác nhau có thể có cùng một bảng số. Bạn đã gặp điều này ở Chương 4: bảng các phép của chúng có cùng một khuôn. Các con số đi theo cái khuôn ấy, còn chỉ những cái tên mới cho bạn biết các phép làm gì trong không gian.

::: remark
g và u là viết tắt của hai từ tiếng Đức *gerade* và *ungerade*, nghĩa là "chẵn" và "lẻ". Chúng chỉ nói về tâm, ngoài ra không nói gì khác. Ammonia và nước không có tâm, nên các hàng của chúng không có g và không có u.
:::

::: figure fig:chr-which-row {fig=f7-06-check-which-row width=1}
Cho phần tự kiểm tra: bốn hình mẫu trên phân tử nước. Dấu cộng và dấu trừ là các số trên nguyên tử, còn mũi tên là những bước dịch nhỏ.
:::

::: check chk:chr-water
1. Mỗi hình mẫu trong @fig:chr-which-row thuộc hàng nào của nước?
2. Ba mũi tên của trans-1,2-dichloroethene là $z$ (vuông góc với mặt phẳng), $x$ và $y$. Chúng ở các hàng g hay các hàng u? Bạn trả lời được cho cả ba cùng một lúc.
3. Hydrogen peroxide, ở hình dạng gập thường gặp của nó, chỉ có các phép $E$ và $C_2$. Hãy viết bảng của nó.
4. Có người viết một hàng 1; 1; 1; −1 cho nước. Dòng nào của bảng các phép không cho phép điều đó?
:::
