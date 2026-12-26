---
title: Năng lượng của một định thức
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/02-the-energy-of-a-determinant.md
source_hash: b1561de1
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết cách đi vòng. Bây giờ bạn cần biết phải tính gì trên đường đi. Mục này viết năng lượng của cả một nguyên tử thành một tổng mà bạn kiểm tra được bằng cách đếm ngón tay, và tìm xem một mức đáng giá bao nhiêu.

## Ba loại số hạng {#sec:scf-three-kinds}

Hãy đặt $n$ electron vào các orbital $a$, $b$, $c$ và cứ thế, rồi viết định thức của Chương 6. Các electron có thể đổi chỗ, và mỗi lần đổi thì dấu đổi theo. Công thức năng lượng cho một thứ như vậy trông rất dài. Kết quả thì ngắn, vì nó chỉ hỏi hai câu: có những electron nào, và chúng tạo thành những cặp nào?

- Mỗi electron, khi xét riêng, có phần chuyển động và phần lực hút của các hạt nhân. Với electron trong orbital $a$, đó là số $h_a$. Số này âm.
- Mỗi *cặp* electron có một lực đẩy. Một electron ở trong đám mây của $a$, electron kia ở trong đám mây của $b$, và lực đẩy trung bình giữa hai đám mây là $J_{ab}$. Số này dương.
- Mỗi cặp *cùng spin* có một phần hiệu chỉnh. Sự trao đổi giữa hai electron giữ chúng xa nhau, nên lực đẩy nhỏ hơn lực đẩy của hai đám mây. Phần hiệu chỉnh là $-K_{ab}$.

Chỉ có thế. Một quy tắc nói rằng cặp khác spin thì không có số hạng trao đổi. Lí do ở Chương 6: số hạng ấy sinh ra từ việc hai electron đổi chỗ, và khi spin khác nhau thì kết quả không còn là trạng thái cũ nữa.

::: figure fig:scf-terms-of-the-energy {fig=q1-13-terms-of-the-energy width=1}
Beryllium (beri) có bốn electron trong hai orbital. Mỗi đường nối hai electron đẩy nhau. Có sáu đường, vậy có sáu $J$. Hai trong số đó, vẽ bằng nét đôi, nối hai electron cùng spin, vậy có hai $K$.
:::

Hãy đếm các đường trong @fig:scf-terms-of-the-energy. Trong mỗi orbital, hai electron làm thành một cặp khác spin. Giữa hai orbital có bốn cặp, và hai trong bốn cặp ấy cùng spin. Nếu mọi electron đều ở trong các cặp đầy, cách đếm này cho một công thức.

::: law law:scf-energy (Năng lượng của các cặp đầy) {evidence=lab:scf-by-hand lean="none: một phép đếm cặp; phép lấy trung bình trên định thức được dự định cho giai đoạn Lean"}
Nếu mỗi orbital có hai electron thì năng lượng của định thức là
$$ E = 2\sum_a h_a + \sum_{ab}\left(2J_{ab} - K_{ab}\right). $$ {#eq:scf-energy}
Tổng thứ hai chạy qua mọi $a$ và mọi $b$, và $K_{aa}$ bằng đúng $J_{aa}$. Với phân tử, hãy cộng thêm lực đẩy giữa các hạt nhân.
:::

Thử với một orbital. Tổng thứ hai chỉ có một số hạng, $2J_{11} - K_{11} = J_{11}$. Vậy $E = 2h_1 + J_{11}$: hai electron, một cặp. Đó là tổng của Chương 8 và Chương 11.

$J$ và $K$ trông thế nào? Cả hai đều là lực đẩy giữa hai đám mây điện tích. Với $J_{12}$, đó là hai đám mây mà bạn đã biết. Với $K_{12}$, hãy lấy *tích* của hai orbital, một đám mây có phần dương và phần âm, rồi để nó tự đẩy chính nó. Ở đâu một trong hai orbital nhỏ thì tích cũng nhỏ. Vì vậy $K$ chỉ lớn với những orbital ở chung một căn phòng (@fig:scf-coulomb-and-exchange).

::: figure fig:scf-coulomb-and-exchange {fig=q1-13-coulomb-and-exchange width=1}
Hai loại lực đẩy cho orbital 1s và 2s của beryllium, tính từ những hàm đơn giản chỉ có một số mũ. Trên: hai đám mây nằm ở hai chỗ khác nhau và đẩy nhau với $J_{12}$. Dưới: tích của hai orbital nhỏ ở mọi nơi, và lực đẩy của nó lên chính nó, $K_{12}$, nhỏ hơn chừng hai mươi lần. Với các hàm đúng của nguyên tử, hai con số là 0,481 và 0,025 $E_\mathrm{h}$.
:::

::: example ex:scf-three-atoms (Helium, lithium, beryllium)
*Vài số hạng ít ỏi này có làm ra năng lượng của một nguyên tử không?* Các con số lấy từ một định thức với một bộ hàm lớn, tính bằng $E_\mathrm{h}$.

*Helium, hai electron.* $h_1 = -1{,}9437$ và $J_{11} = 1{,}0258$. Có một cặp.
$$ 2 \cdot (\qty{-1.9437}{}) + \qty{1.0258}{} = -\qty{2.8616}{} $$
Với nhiều hàm hơn nữa thì được −2,8617, đúng con số của Chương 8.

*Lithium (liti), ba electron, 1s↑ 1s↓ 2s↑.* Ba cặp là 1s với 1s, và 2s với từng electron 1s. Một trong hai cặp sau cùng spin. $h_1 = -4{,}4431$, $h_2 = -0{,}8274$, $J_{11} = 1{,}6499$, $J_{12} = 0{,}3227$, $K_{12} = 0{,}0143$.
$$ -\qty{8.8863}{} - \qty{0.8274}{} + \qty{1.6499}{} + \qty{0.6454}{} - \qty{0.0143}{} = -\qty{7.4327}{} $$

*Beryllium, bốn electron.* $h_1 = -7{,}9421$, $h_2 = -1{,}5890$, $J_{11} = 2{,}2730$, $J_{22} = 0{,}3432$, $J_{12} = 0{,}4809$, $K_{12} = 0{,}0254$.
$$ -\qty{15.8842}{} - \qty{3.1779}{} + \qty{2.2730}{} + \qty{0.3432}{} + \qty{1.9236}{} - \qty{0.0507}{} = -\qty{14.5730}{} $$

*Kiểm tra.* Các năng lượng đo được, từ mọi năng lượng ion hoá của mỗi nguyên tử, là −2,9034; −7,4780 và −14,6684 [@kramida2024]. Các tổng lệch 1,4 phần trăm với helium và ít hơn với hai nguyên tử kia, và chúng nằm cao hơn giá trị đo được.
:::

::: figure fig:scf-helium-lithium-beryllium {fig=q1-13-helium-lithium-beryllium-sums width=1}
Ba nguyên tử có bao nhiêu số hạng mỗi loại. Trong các tổng của @ex:scf-three-atoms, mỗi ô vuông ứng với một con số.
:::

## Ma trận Fock {#sec:scf-fock-matrix}

Ở Chương 7, bạn tìm cách trộn tốt nhất cho các hàm số cố định, và điều kiện là $\mathsf{HC} = \mathsf{SCE}$. Ở đó $\mathsf H$ là một bảng số cố định. Bây giờ năng lượng có một phần phụ thuộc vào orbital *bốn* lần, hai lần cho mỗi đám mây. Điều kiện ấy sẽ thành ra thế nào?

::: derivation der:scf-fock (Lực đẩy vào ma trận một lần) {lean="none: đạo hàm của một thương; dự định cho giai đoạn Lean"}
Lấy một cặp đầy trong orbital $\psi = \sum_\mu c_\mu\phi_\mu$. Nếu $\psi$ chưa được chuẩn hoá thì năng lượng của nó là
$$ E = \frac{2A}{D} + \frac{B}{D^2}, \qquad D = \sum_{\mu\nu}c_\mu c_\nu S_{\mu\nu}, \quad A = \sum_{\mu\nu}c_\mu c_\nu H_{\mu\nu}, $$
và $B$ là lực đẩy của đám mây $\psi^2$ lên chính nó. Bây giờ hãy thay đổi $c_\mu$ một chút và giữ nguyên các hệ số khác. $D$ thay đổi $2\sum_\nu S_{\mu\nu}c_\nu$ và $A$ thay đổi $2\sum_\nu H_{\mu\nu}c_\nu$. Trong $B$, hệ số có mặt bốn lần. Vậy $B$ thay đổi $4\sum_\nu J_{\mu\nu}c_\nu$, trong đó $J_{\mu\nu}$ là lực đẩy của đám mây $\psi^2$ lên tích $\phi_\mu\phi_\nu$. Ở chỗ tốt nhất, năng lượng không thay đổi. Hãy đặt $D = 1$ sau khi lấy đạo hàm:
$$ 4\sum_\nu H_{\mu\nu}c_\nu + 4\sum_\nu J_{\mu\nu}c_\nu - (4A + 4B)\sum_\nu S_{\mu\nu}c_\nu = 0. $$
Chia cho 4. Với $F_{\mu\nu} = H_{\mu\nu} + J_{\mu\nu}$ và $\varepsilon = A + B$, ta được $\sum_\nu F_{\mu\nu}c_\nu = \varepsilon\sum_\nu S_{\mu\nu}c_\nu$ cho mỗi $\mu$.
:::

Vậy dạng của phương trình giữ nguyên, còn bảng $\mathsf H$ nhận một cái tên mới, vì trong nó đã có lực đẩy. Đó là *ma trận Fock*, theo tên Vladimir Fock.

::: law law:scf-roothaan (Phương trình của các orbital) {evidence=lab:scf-by-hand lean="none: der:scf-fock cho một cặp; trường hợp tổng quát được dự định cho giai đoạn Lean"}
Các orbital tốt nhất trộn được từ những hàm đã cho thoả mãn
$$ \mathsf{F}\,\mathsf{C} = \mathsf{S}\,\mathsf{C}\,\mathsf{E}, $$ {#eq:scf-roothaan}
trong đó $\mathsf F$ được làm ra từ chính các orbital ấy.
:::

Nó trông giống phương trình của Chương 7. Nhưng không phải là một, vì $\mathsf F$ chứa $\mathsf C$. Đó lại là vòng tròn của @sec:scf-round-trip, bây giờ ở dạng mà cây bút chì đi được. Trong sách, phương trình này mang tên Clemens Roothaan và George Hall, hai người tìm ra nó năm 1951, mỗi người một cách độc lập [@wikipediaroothaan2026; @hall1951].

Dựng $\mathsf F$ thế nào? Bạn cần biết trong các đám mây có bao nhiêu phần của mỗi tích $\phi_\lambda\phi_\sigma$. Đó cũng là một bảng.

::: definition def:scf-density-matrix (Ma trận mật độ) {concept=density-matrix lean="none: một tổng các tích của hệ số"}
Với các cặp đầy, **ma trận mật độ** có các phần tử
$$ P_{\lambda\sigma} = 2\sum_a c_{\lambda a}c_{\sigma a}. $$ {#eq:scf-density}
Đám mây của tất cả electron là $\sum_{\lambda\sigma}P_{\lambda\sigma}\phi_\lambda\phi_\sigma$.
:::

Nếu đã đọc Chương 12, bạn đã thấy những tổng này dưới tên điện tích và bậc liên kết. Ở đó các hàm không xen phủ nhau. Ở đây thì có, vì vậy số electron là $\sum P_{\lambda\sigma}S_{\lambda\sigma}$.

::: law law:scf-fock (Ma trận Fock) {evidence=lab:scf-by-hand lean="none: một tổng trên các tích của hàm số, từ der:scf-fock"}
Với các cặp đầy,
$$ F_{\mu\nu} = H_{\mu\nu} + \sum_{\lambda\sigma}P_{\lambda\sigma}\left[(\mu\nu|\sigma\lambda) - \tfrac12(\mu\lambda|\sigma\nu)\right]. $$ {#eq:scf-fock}
Ở đây $(\mu\nu|\sigma\lambda)$ là lực đẩy giữa đám mây $\phi_\mu\phi_\nu$ của electron 1 và đám mây $\phi_\sigma\phi_\lambda$ của electron 2.
:::

Hãy đọc chậm, từ trái sang phải (@fig:scf-build-the-fock-matrix). Đầu tiên là năng lượng khi không có electron nào khác. Rồi đến lực đẩy của cả đám mây. Rồi một nửa phần trao đổi bị trừ đi, chỉ một nửa, vì chỉ một nửa số electron có cùng spin với bạn.

::: figure fig:scf-build-the-fock-matrix {fig=q1-13-build-the-fock-matrix width=1}
Ma trận Fock cho hai hàm số, viết thành tổng của các bảng. Các con số là của đám mây đầu tiên của $\ce{HeH+}$, mà bạn sẽ tính trong @sec:scf-five-rounds. Ô càng đậm thì con số càng lớn.
:::

::: remark rem:scf-own-push (Bạn có tự đẩy mình không?)
Tổng trong @eq:scf-fock chạy qua mọi electron, kể cả electron mà bạn đang xét. Không ai tự đẩy mình cả. Nhưng tổng trao đổi cũng có electron ấy với chính nó, và ở đó $K_{aa} = J_{aa}$ xoá sạch chỗ sai đến chữ số cuối cùng. Trong helium, lực đẩy của hai electron, $2J$, trừ phần trao đổi, $J$, còn lại lực đẩy của một electron. Sự triệt tiêu này là một mặt tốt của phương pháp. Trong Q4 có những phương pháp mà nó không trọn vẹn.
:::

## Một mức đáng giá bao nhiêu? {#sec:scf-price}

Lời giải của @eq:scf-roothaan cho các hệ số, và cho cả các số $\varepsilon$, là năng lượng của các orbital. Chúng có nghĩa gì?

Với helium thì bạn vừa thấy: $\varepsilon = A + B = h_1 + J_{11}$. Đó là năng lượng của *một* electron khi chỉ có mình nó, cộng với lực đẩy mà nó nhận từ electron kia. Cũng như vậy, với các cặp đầy thì $\varepsilon_a = h_a + \sum_b(2J_{ab} - K_{ab})$. Mức này chứa *toàn bộ* lực đẩy mà electron $a$ chịu.

Bây giờ hãy lấy đi một electron, và để tất cả các electron khác y nguyên. Cái gì biến mất khỏi năng lượng? Số $h_a$ của nó, và mỗi cặp có nó tham gia. Đó đúng là $\varepsilon_a$.

::: law law:scf-koopmans (Cái giá của một electron) {concept=koopmans-theorem evidence=lab:scf-the-price-of-an-electron lean="none: một phép đếm số hạng; dự định cho giai đoạn Lean"}
Nếu một electron rời orbital $a$ và mọi orbital giữ nguyên như cũ thì năng lượng tăng thêm $-\varepsilon_a$.
:::

Đó là **định lí Koopmans**, từ một bài báo năm 1934 của Tjalling Koopmans. Về sau ông chuyển sang kinh tế học và nhận giải Nobel ở ngành ấy [@wikipediakoopmans2026]. Một định lí về giá cả làm khởi đầu thì cũng không tệ.

::: example ex:scf-prices (Ba cái giá)
*Lấy electron đầu tiên thì tốn bao nhiêu?* Các mức lấy từ một định thức với một bộ hàm lớn, còn các cái giá lấy từ phổ đo được [@kramida2024].

| Nguyên tử | Orbital | $-\varepsilon$ tính bằng $E_\mathrm{h}$ | bằng eV | Đo được, tính bằng $E_\mathrm{h}$ | bằng eV |
| --- | --- | --- | --- | --- | --- |
| He | 1s | 0,918 | 25,0 | 0,904 | 24,6 |
| Be | 2s | 0,309 | 8,4 | 0,343 | 9,3 |
| Ne | 2p | 0,850 | 23,1 | 0,792 | 21,6 |

*Các chỗ lệch* là 2, 10 và 7 phần trăm, và chúng lệch về cả hai phía.
:::

Vì sao lại tốt đến thế? Định lí có hai sai số, và chúng kéo ngược chiều nhau. Thứ nhất, các electron ở lại không giữ nguyên như cũ. Mất đi một lực đẩy, đám mây của chúng co lại, và ion nằm thấp hơn điều định lí nói. Điều này làm cái giá thật *nhỏ hơn*. Với helium là 0,056 $E_\mathrm{h}$. Thứ hai, một đám mây trung bình bỏ sót việc các electron tránh nhau. Nguyên tử có nhiều cặp hơn ion một cặp, nên nó thiệt nhiều hơn vì chỗ sót này. Nguyên tử thật nằm thấp hơn nguyên tử tính ra, và điều này làm cái giá thật *lớn hơn*. Với helium là 0,042 $E_\mathrm{h}$. Gộp lại, hai sai số gần như triệt tiêu nhau. Với beryllium thì sai số thứ hai lớn hơn, còn với neon thì sai số thứ nhất lớn hơn (@fig:scf-price-of-an-electron).

::: figure fig:scf-price-of-an-electron {fig=q1-13-price-of-an-electron width=1}
Ba cách đi đến cái giá của electron đầu tiên. Màu xám: mức, với các orbital cố định. Màu xanh: ion được tính lại từ đầu, với các orbital của riêng nó. Màu đen: đo được. Bước thứ hai luôn đi xuống, và bước thứ ba luôn đi lên.
:::

Định lí nói về một electron *rời đi*. Hãy cẩn thận với những mức không có electron nào dùng. Một mức như vậy chứa lực đẩy của tất cả các electron, nên nó kể về một electron từ ngoài đến, chứ không kể về một electron leo lên.

::: remark rem:scf-measured (Máy đo thấy gì)
Bạn sẽ đọc thấy rằng một thí nghiệm đã "đo các orbital" của một phân tử. Máy đo năng lượng của những electron bay ra, hoặc đo có bao nhiêu electron bay ra theo mỗi hướng. Đó là hiệu giữa hai trạng thái của *cả* phân tử, một trạng thái có đủ electron và một trạng thái thiếu electron ấy. Thường thì một mức và một cái giá đi với nhau rất khớp, và khi đó orbital là một cái tên tốt cho đỉnh phổ. Còn bản thân orbital là một hàm số trong một mô hình. Chưa có máy nào cho thấy một orbital, và hai mô hình có thể có các orbital khác nhau mà năng lượng như nhau.
:::

## Các mức cộng lại không ra năng lượng {#sec:scf-levels-do-not-add-up}

Nếu $\varepsilon$ là năng lượng của một electron trong nguyên tử thì nguyên tử phải là tổng các mức của nó. Nghe có lí, và nó sai.

::: law law:scf-not-a-sum (Tổng ấy đếm lực đẩy hai lần) {evidence=lab:scf-by-hand lean="none: từ các phép đếm trong law:scf-energy"}
Tổng các mức, mỗi electron một mức, chứa mỗi lực đẩy hai lần. Với các cặp đầy, năng lượng là
$$ E = \sum_a\left(\varepsilon_a + h_a\right). $$ {#eq:scf-half-sum}
:::

Lí do nằm trong chữ "mỗi". Electron 1 có lực đẩy của electron 2 trong mức của nó. Electron 2 cũng có đúng lực đẩy ấy trong mức của mình. Cả cặp thì chỉ có một lần. Trong @eq:scf-half-sum, một nửa lực đẩy được trừ đi: hai electron trong $a$ có tổng $2\varepsilon_a$, còn $\varepsilon_a + h_a$ chỉ chứa lực đẩy với số lần bằng một nửa.

Với helium: $2 \cdot (-0{,}9179) = -1{,}8358$ $E_\mathrm{h}$ là tổng các mức, còn −2,8616 là năng lượng. Hai số hơn kém nhau 1,0258, và đó là $J_{11}$ (@fig:scf-levels-count-twice).

::: figure fig:scf-levels-count-twice {fig=q1-13-levels-count-twice width=1}
Tổng các mức và năng lượng của helium và beryllium. Khoảng chênh là toàn bộ lực đẩy giữa các electron, bị đếm thừa một lần.
:::

Điều này có một ích lợi mà bạn sẽ thích: biết các mức và các $h_a$ là biết ngay năng lượng. Trong bài thực hành, việc này chỉ là một dòng tính cho mỗi vòng.

::: check chk:scf-terms
1. @fig:scf-check-terms có một nguyên tử với bốn electron trong ba orbital. Trong năng lượng của nó có bao nhiêu $J$ và bao nhiêu $K$?
2. Với beryllium, hãy tính $\varepsilon_2$ từ các con số của @ex:scf-three-atoms. Hãy so với bảng trong @ex:scf-prices.
3. Trong ba số hạng $h$, $J$ và $K$, số hạng nào sẽ thay đổi nếu các electron không đẩy nhau nữa, nhưng hạt nhân vẫn hút chúng?
4. Một chương trình in ra mức −0,9179 cho helium, hai lần. Một người bạn nói rằng nguyên tử có năng lượng −1,84 $E_\mathrm{h}$. Cái giá đo được khi lấy đi *cả hai* electron là 2,90 $E_\mathrm{h}$. Bạn nói gì với người bạn ấy?
:::

::: figure fig:scf-check-terms {fig=q1-13-check-two-kinds-of-terms width=0.7}
Cho câu hỏi 1 của @chk:scf-terms. Bốn electron trong ba orbital.
:::
