---
title: Hai nguyên tử, hai hàm
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/02-two-atoms-two-functions.md
source_hash: e2d037c2
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi hai proton ở xa nhau, ta biết đáp án. Electron ở proton A và có hàm của nguyên tử hydrogen, hoặc nó ở proton B và cũng có hàm ấy ở đó. Theo bohr và hartree, hai hàm là
$$ \phi_\mathrm{A} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_\mathrm{A}}, \qquad \phi_\mathrm{B} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_\mathrm{B}}, $$
trong đó $r_\mathrm{A}$ và $r_\mathrm{B}$ là khoảng cách từ electron đến hai proton. Khi ở gần nhau, không hàm nào trong hai hàm có thể đúng, vì không có gì chọn riêng một trong hai proton giống hệt nhau. Vậy ta làm điều mà Chương 7 đã làm với hai hàm: ta trộn chúng.

## Cộng và trừ {#sec:ion-add-and-subtract}

Hai proton giống nhau, nên đám mây phải giống nhau ở hai bên. Chỉ có hai cách trộn làm được điều đó, tổng và hiệu:
$$ \psi_+ = \frac{\phi_\mathrm{A} + \phi_\mathrm{B}}{\sqrt{2 + 2S}}, \qquad \psi_- = \frac{\phi_\mathrm{A} - \phi_\mathrm{B}}{\sqrt{2 - 2S}}. $$ {#eq:ion-two-functions}
Một hàm của phân tử được dựng thành tổng các hàm của những nguyên tử trong đó gọi là một *tổ hợp tuyến tính các orbital nguyên tử*. Các chữ LCAO trên nhiều trang sách là viết tắt của cụm từ này trong tiếng Anh. Các căn ở mẫu số làm cho diện tích dưới bình phương bằng một, như mọi khi. Số $S$ ở trong đó là độ xen phủ, và lát nữa ta sẽ gặp nó.

::: figure fig:ion-two-functions {fig=q1-10-two-atoms-two-functions width=1}
Dọc theo đường thẳng qua hai proton, ở 2,5 bohr: hai hàm của hai nguyên tử, tổng và hiệu của chúng. Xanh lam là cộng và cam là trừ, đó là dấu của hàm chứ không phải điện tích. Hiệu bằng 0 ở chính giữa.
:::

@fig:ion-two-functions có bức tranh mà bạn đã biết từ Tập P1 (@sec:waves-add-or-cancel). Ở đó chỉ cần nhìn là đủ. Bây giờ ta muốn có năng lượng, và để có nó cần ba diện tích.

## Ba diện tích {#sec:ion-three-areas}

Diện tích thứ nhất là độ xen phủ $S = \int\phi_\mathrm{A}\phi_\mathrm{B}\,\mathrm{d}\tau$. Sau đây là một con đường đến nó mà không cần toạ độ mới, chỉ cần một điều đã biết từ lâu về elip.

::: derivation der:ion-overlap (Độ xen phủ của hai nguyên tử)
*Bước 1. Nhìn vào tích.* Tích là $\phi_\mathrm{A}\phi_\mathrm{B} = \frac1\pi\,\mathrm{e}^{-(r_\mathrm{A} + r_\mathrm{B})}$. Vậy nó chỉ phụ thuộc vào một thứ, tổng của hai khoảng cách.

*Bước 2. Tổng này như nhau ở những chỗ nào?* Trên một elip có hai proton là hai tiêu điểm. Người làm vườn nào từng vẽ elip bằng hai cái cọc và một sợi dây đều biết điều đó. Trong không gian, đó là một elipxoit. Gọi tổng ấy là $\lambda R$. Số $\lambda$ bằng 1 trên đoạn thẳng giữa hai proton và lớn dần ra ngoài.

*Bước 3. Thể tích bên trong.* Elipxoit có nửa trục dài $\lambda R/2$ và hai nửa trục ngắn $\frac R2\sqrt{\lambda^2 - 1}$. Thể tích của nó bằng $\frac{4\pi}{3}$ nhân cả ba:
$$ V(\lambda) = \frac{\pi R^3}{6}\,(\lambda^3 - \lambda). $$
Một lớp vỏ mỏng giữa $\lambda$ và $\lambda + \mathrm{d}\lambda$ có thể tích $\mathrm{d}V = \frac{\pi R^3}{6}\,(3\lambda^2 - 1)\,\mathrm{d}\lambda$.

*Bước 4. Cộng các lớp vỏ lại.*
$$ S = \int_1^\infty \frac1\pi\,\mathrm{e}^{-\lambda R}\,\frac{\pi R^3}{6}\,(3\lambda^2 - 1)\,\mathrm{d}\lambda = \frac{R^3}{6}\int_1^\infty (3\lambda^2 - 1)\,\mathrm{e}^{-\lambda R}\,\mathrm{d}\lambda. $$

*Bước 5. Hai diện tích dưới một đường cong đi xuống.* Tính từ 1 trở ra, $\mathrm{e}^{-\lambda R}$ có diện tích $\mathrm{e}^{-R}/R$, còn $\lambda^2\mathrm{e}^{-\lambda R}$ có $\mathrm{e}^{-R}\,(1/R + 2/R^2 + 2/R^3)$. Thay chúng vào:
$$ S = \mathrm{e}^{-R}\left(1 + R + \frac{R^2}{3}\right). $$ {#eq:ion-overlap}
:::

::: example ex:ion-overlap-at-two-bohr (Hai nguyên tử có chung bao nhiêu)
*Ở 2 bohr.* $\mathrm{e}^{-2} = 0{,}1353$, và ngoặc là $1 + 2 + 1{,}333 = 4{,}333$. Vậy $S = 0{,}586$. Ở khoảng cách này, hai nguyên tử hydrogen đã quá nửa là cùng một hàm.

*Công thức có hợp lí không?* Ở $R = 0$, nó cho 1, vì khi ấy cả hai là một hàm. Ở 6 bohr, nó cho 0,047. Độ xen phủ tắt dần nhanh như cái đuôi của một nguyên tử, nhân với một cái ngoặc lớn dần.
:::

Hai diện tích còn lại có năng lượng ở trong. Gọi $\hat H$ là năng lượng của electron với cả hai proton, và cho năng lượng đẩy $1/R$ là một phần của nó. Khi ấy
$$ \alpha = \int\phi_\mathrm{A}\,\hat H\,\phi_\mathrm{A}\,\mathrm{d}\tau, \qquad \beta = \int\phi_\mathrm{A}\,\hat H\,\phi_\mathrm{B}\,\mathrm{d}\tau. $$ {#eq:ion-alpha-beta}
Trông chúng như hai anh em sinh đôi, nhưng chúng kể hai câu chuyện khác nhau.

*Diện tích thứ nhất, $\alpha$,* là năng lượng của một electron ở lại A như thể không có gì xảy ra, trong khi một proton trần đứng ở khoảng cách $R$. Với $\mathrm{e}^{-r}$, nó là
$$ \alpha = -\frac12 + \left(1 + \frac1R\right)\mathrm{e}^{-2R}. $$ {#eq:ion-alpha}
Hãy nhìn dấu. Số hạng thứ hai mang dấu *dương*. Proton A đẩy proton B bằng toàn bộ điện tích của mình. Đám mây của A kéo B lại chỉ bằng phần nằm gần A hơn B, và phần ấy không bao giờ là cả đám mây. Vậy một nguyên tử có đám mây giữ nguyên thì đẩy proton ở mọi khoảng cách. Nếu chỉ có quy luật của dấu cộng và dấu trừ, không có gì khác, thì phân tử này đã không tồn tại.

*Diện tích thứ hai, $\beta$,* không có hình ảnh nào trong vật lí cũ. Nó là năng lượng thuộc về tích của hai hàm, thuộc về vùng mà electron "vừa ở A vừa ở B":
$$ \beta = S\left(\frac1R - \frac12\right) - (1 + R)\,\mathrm{e}^{-R}. $$ {#eq:ion-beta}
Ở 2 bohr, số hạng thứ nhất bằng 0 và $\beta = -0{,}406$ $E_\mathrm{h}$. @fig:ion-three-areas có cả ba diện tích trên đường thẳng qua hai proton.

::: figure fig:ion-three-areas {fig=q1-10-three-areas width=1}
Ba diện tích, vẽ dọc theo đường thẳng qua hai proton ở 2 bohr. Trên cùng: bình phương của một hàm, cộng lại trong toàn không gian thì được 1. Ở giữa: tích, 0,586. Dưới cùng: tích nhân với lực hút của cả hai proton. Trong không gian, mỗi mẩu được tính cùng với cái vành mà nó thay mặt, nên hình cho thấy hình dạng chứ không cho độ lớn.
:::

## Hai năng lượng {#sec:ion-two-energies}

::: law law:ion-lcao (Hai mức từ hai nguyên tử) {evidence=lab:ion-the-true-curve lean="none: phép đại số với ba con số, có trong bài"}
Hai hàm như nhau ở hai hạt nhân như nhau cho hai năng lượng:
$$ E_+ = \frac{\alpha + \beta}{1 + S}, \qquad E_- = \frac{\alpha - \beta}{1 - S}. $$ {#eq:ion-lcao}
Tổng có $E_+$ và hiệu có $E_-$.
:::

Chứng minh chỉ dài một dòng. Thay $\psi_+$ vào năng lượng trung bình. Tích $(\phi_\mathrm{A} + \phi_\mathrm{B})\hat H(\phi_\mathrm{A} + \phi_\mathrm{B})$ có bốn số hạng, hai $\alpha$ và hai $\beta$, rồi bạn chia cho $2 + 2S$. Với hiệu, cả hai $\beta$ mang dấu trừ.

Tập P1 cũng có hai mức ấy, với một độ ghép và không có độ xen phủ (@der:mag-two-levels). Độ xen phủ đi đâu? Hãy trừ $\alpha$ ở cả hai vế:
$$ E_+ - \alpha = \frac{\beta - \alpha S}{1 + S}, \qquad E_- - \alpha = -\frac{\beta - \alpha S}{1 - S}. $$ {#eq:ion-shift}
Vậy độ ghép đáng kể là $\beta - \alpha S$, chứ không phải $\beta$. Đây không phải chuyện nhỏ. Ở 2 bohr, $\beta$ là −0,406, và trong đó $\alpha S$ chiếm −0,277. Chỉ còn −0,129 để làm nên liên kết. Tích của hai hàm lúc nào cũng có một ít năng lượng, cả khi không có gì được dùng chung: độ xen phủ 0,586 mang theo 0,586 phần của $\alpha$ (@fig:ion-why-lower).

::: figure fig:ion-why-lower {fig=q1-10-why-the-sum-is-lower width=1}
Từ ba con số đến hai mức, ở 2 bohr. Bên trái, năng lượng của một nguyên tử giữ nguyên đám mây khi proton ở gần. Bên phải, hai mức. Tổng hạ xuống 0,081 và hiệu nâng lên 0,312 hartree.
:::

::: remark rem:ion-antibonding (Lên nhiều hơn xuống)
Khi có xen phủ, hiệu nâng lên nhiều hơn tổng hạ xuống. Tỉ số là $(1 + S)/(1 - S)$.
:::

Đó là lí do hai nguyên tử helium (heli) không làm thành một phân tử. Hai electron trong tổng được lợi một ít, còn hai electron kia trong hiệu mất nhiều hơn.

::: example ex:ion-curve-by-hand (Đường cong tính bằng tay)
*Chỗ tốt nhất ở đâu, và độ sâu ở đó là bao nhiêu?* Lấy năm khoảng cách rồi làm việc với @eq:ion-overlap, @eq:ion-alpha, @eq:ion-beta và @eq:ion-lcao.

| $R$, bohr | $S$ | $\alpha$, $E_\mathrm{h}$ | $\beta$, $E_\mathrm{h}$ | $E_+$, $E_\mathrm{h}$ |
| --: | --: | --: | --: | --: |
| 1,0 | 0,8584 | −0,2293 | −0,3066 | −0,2884 |
| 2,0 | 0,5865 | −0,4725 | −0,4060 | −0,5538 |
| 2,5 | 0,4583 | −0,4906 | −0,3331 | −0,5648 |
| 3,0 | 0,3485 | −0,4967 | −0,2572 | −0,5591 |
| 4,0 | 0,1893 | −0,4996 | −0,1389 | −0,5369 |

*Đọc bảng.* Tốt nhất trong năm khoảng cách là 2,5 bohr. Bước nhỏ hơn chỉ dời nó đến 2,493 bohr, tức 131,9 pm. Năng lượng ở đó là −0,56483. Hai phần tách rời có −0,5, nên độ sâu là 0,0648 hartree, tức 1,76 eV.

*Đánh giá.* Đường cong đúng có 105,7 pm và 2,79 eV. Phỏng đoán của chúng ta có được một liên kết, nhưng chưa được hai phần ba độ sâu. Theo quy tắc của Chương 7, nó chỉ có thể sai về phía trên, và nó sai đúng như thế.
:::

Không có con số nào được làm cho khớp, và không có gì được đo. Hai proton, một electron và một tổng của hai hàm: chỉ cần thế là lấy được một phân tử ra từ phương trình sóng. @fig:ion-move-the-atoms cho bạn thay đổi khoảng cách.

::: figure fig:ion-move-the-atoms {fig=q1-10-move-the-atoms width=1 interactive=move-the-atoms}
Hãy dời proton B. Hai hàm trượt vào nhau, phần tích được tô lớn lên, và hai điểm ở bên phải đi theo đường cong của tổng và của hiệu.
:::

::: figure fig:ion-check-overlap {fig=q1-10-check-overlap width=0.95}
Cho câu 1 của phần tự kiểm tra. Bốn cặp hàm, tất cả đều đã chuẩn hoá.
:::

::: check chk:two-atoms-two-functions
1. Hãy xếp bốn cặp của @fig:ion-check-overlap theo độ xen phủ, từ lớn đến nhỏ. Một cặp có độ xen phủ bằng 0. Cặp nào, và vì sao?
2. Ở 4 bohr, $S$ là 0,1893, $\alpha$ là −0,4996 và $\beta$ là −0,1389 hartree. Hãy tính $E_+$ và $E_-$.
3. Có người quên độ xen phủ ở mẫu số. Khi ấy, ở 2 bohr, năng lượng của tổng quá thấp hay quá cao? Vì sao điều này không phá vỡ quy tắc rằng phỏng đoán luôn nằm trên năng lượng đúng?
4. $E_+$ và $E_-$ sẽ là bao nhiêu nếu $\beta$ đúng bằng $\alpha S$?
:::

Chúng ta đã có năng lượng, nhưng năng lượng không nói gì về lí do. Để tìm lí do, trước hết ta xem electron ở đâu.
