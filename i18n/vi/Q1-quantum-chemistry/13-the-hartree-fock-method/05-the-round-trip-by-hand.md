---
title: Đi vòng bằng tay
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/05-the-round-trip-by-hand.md
source_hash: 5cd09172
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có một vòng tròn, một công thức cho năng lượng và một tấm thẻ. Bây giờ bạn bước đi. Mục này làm từng vòng cho $\ce{HeH+}$ với đủ mọi con số, rồi làm $\ce{H2}$ chỉ trong một bước. Đến @sec:scf-lab-work thì bạn tự làm.

## Các công thức cho hai hàm {#sec:scf-formulas}

Với hai hàm, tổng dài trong @eq:scf-fock chỉ còn vài số hạng. Viết nó ra một lần, và bạn không bao giờ cần đến bốn chỉ số nữa. Ma trận mật độ có ba phần tử khác nhau, và ma trận Fock cũng vậy:
$$ F_{11} = H_{11} + \tfrac12P_{11}(11|11) + P_{12}(11|12) + P_{22}\left[(11|22) - \tfrac12(12|12)\right] $$ {#eq:scf-f11}
$$ F_{22} = H_{22} + \tfrac12P_{22}(22|22) + P_{12}(22|12) + P_{11}\left[(11|22) - \tfrac12(12|12)\right] $$ {#eq:scf-f22}
$$ F_{12} = H_{12} + \tfrac12P_{11}(11|12) + \tfrac12P_{22}(22|12) + P_{12}\left[\tfrac32(12|12) - \tfrac12(11|22)\right] $$ {#eq:scf-f12}

Mọi dấu ngoặc đều là những con số cố định. Với $\ce{HeH+}$, chúng là $(11|22) - \tfrac12(12|12) = 0{,}5171$ và $\tfrac32(12|12) - \tfrac12(11|22) = -0{,}0369$. Hãy tính một lần rồi giữ lấy.

Năng lượng của các electron lấy từ @eq:scf-half-sum. Viết theo các bảng thì nó là
$$ E_\mathrm{el} = \tfrac12\left[P_{11}(H_{11} + F_{11}) + 2P_{12}(H_{12} + F_{12}) + P_{22}(H_{22} + F_{22})\right]. $$ {#eq:scf-energy-from-p}

Rồi đến bài toán 2×2 của Chương 7. Định thức của $\mathsf F - \varepsilon\mathsf S$ phải bằng không:
$$ (1 - S^2)\,\varepsilon^2 - (F_{11} + F_{22} - 2SF_{12})\,\varepsilon + F_{11}F_{22} - F_{12}^2 = 0. $$ {#eq:scf-quadratic}
Hãy lấy nghiệm *thấp hơn*. Tỉ số của hai hệ số là
$$ k = \frac{c_1}{c_2} = -\frac{F_{12} - \varepsilon S}{F_{11} - \varepsilon}, \qquad c_2 = \frac{1}{\sqrt{k^2 + 2kS + 1}}, \qquad c_1 = kc_2, $$ {#eq:scf-ratio}
và ma trận mật độ mới có $2c_1^2$, $2c_1c_2$ và $2c_2^2$.

## Năm vòng cho HeH⁺ {#sec:scf-five-rounds}

Bạn bắt đầu thế nào? Bằng phỏng đoán sai đơn giản nhất: không có lực đẩy nào cả. Mọi $P$ bằng không, và $\mathsf F = \mathsf H$.

::: example ex:scf-heh-round-by-round (Năm vòng)
*Năng lượng của $\ce{HeH+}$ ở 1,4632 bohr là bao nhiêu?* Mọi con số được tính với bốn chữ số của tấm thẻ và được viết với bốn hoặc năm chữ số.

*Vòng 1.* $\mathsf F = \mathsf H$. Các số của phương trình bậc hai là $1 - S^2 = 0{,}7968$, tổng $-2{,}6527 - 1{,}7318 + 2 \cdot 0{,}4508 \cdot 1{,}3472 = -3{,}1699$, và tích $4{,}5939 - 1{,}8149 = 2{,}7790$.
$$ \varepsilon = \frac{-\qty{3.1699}{} - \sqrt{\qty{10.0480}{} - \qty{8.8569}{}}}{\qty{1.5936}{}} = -\qty{2.6740}{} $$
Khi đó $k = 6{,}65$, $c_1 = 0{,}929$ và $c_2 = 0{,}140$. Một electron không có bạn thì nằm gần như trọn ở helium. $P$ là 1,7269; 0,2596 và 0,0390.

*Vòng 2.* Bây giờ đã có lực đẩy.
$$ F_{11} = -\qty{2.6527}{} + \qty{1.1287}{} + \qty{0.1135}{} + \qty{0.0202}{} = -\qty{1.3903}{} $$
$$ F_{22} = -\qty{1.7318}{} + \qty{0.0151}{} + \qty{0.0809}{} + \qty{0.8929}{} = -\qty{0.7428}{} $$
$$ F_{12} = -\qty{1.3472}{} + \qty{0.3776}{} + \qty{0.0061}{} - \qty{0.0096}{} = -\qty{0.9731}{} $$
Chỗ trũng ở helium đã mất một nửa độ sâu, vì cả hai electron đều ở đó. Năng lượng của đám mây này là −4,1417 $E_\mathrm{h}$. Mức mới là −1,5044, với $k = 2{,}58$. Đám mây chảy trở lại phía hydrogen: $P$ là 1,3342; 0,5166 và 0,2000.

Bạn có thể theo dõi cả vòng 2 trong @fig:scf-round-one.

*Vòng 3, 4 và 5.*

| Vòng | Electron ở He, lúc đầu vòng | $E_\mathrm{el}$ | kể cả hạt nhân | $\varepsilon$ | $k$ |
| --- | --- | --- | --- | --- | --- |
| 1 | không có lực đẩy | | | −2,6740 | 6,65 |
| 2 | 1,844 | −4,1417 | −2,7748 | −1,5045 | 2,583 |
| 3 | 1,567 | −4,2263 | −2,8595 | −1,5880 | 2,396 |
| 4 | 1,533 | −4,2274 | −2,8605 | −1,5966 | 2,382 |
| 5 | 1,530 | −4,2274 | −2,8605 | −1,5973 | 2,381 |

Bảng này lấy từ chương trình ở @sec:scf-program, và chương trình ấy giữ mọi chữ số của nó. Trên một trang giấy mà bạn làm tròn từng dòng, chữ số cuối của một con số có thể lệch một hoặc hai đơn vị, như mức của vòng 2.

*Các hạt nhân.* Lực đẩy giữa chúng là $2/1{,}4632 = 1{,}3669$ $E_\mathrm{h}$, và nó như nhau ở mọi vòng.

*Kết quả.* −2,8605 $E_\mathrm{h}$. Khi giữ mọi chữ số trong các tích phân, một chương trình ra −4,1419; −4,2265; −4,2275 và −4,2275 cho các electron, và cuối cùng là −2,8607 $E_\mathrm{h}$. Bạn mất 0,0002 vì tấm thẻ chỉ có bốn chữ số.
:::

::: figure fig:scf-round-one {fig=q1-13-round-one width=1}
Vòng 2 với đủ mọi con số. Ba phần tử của $\mathsf P$ đi vào từ bên trái. Chúng làm ra ba phần tử của $\mathsf F$, một mức và một tỉ số, và ba phần tử mới của $\mathsf P$ đi ra ở bên phải.
:::

Hãy nhìn quy luật trong @fig:scf-rounds-converge. Từ vòng 3 trở đi, mỗi vòng làm chỗ lệch của đám mây nhỏ đi chừng 13 lần. Chỗ lệch của năng lượng cũng nhỏ đi, và nhỏ đi nhiều lần hơn hẳn, chừng 170 lần. Bạn có thấy hai số ấy liên quan với nhau thế nào không? $13 \cdot 13 = 169$. Năng lượng có điểm thấp nhất ở đó, và ở gần đáy một thung lũng thì độ cao tỉ lệ với *bình phương* của khoảng cách.

::: figure fig:scf-rounds-converge {fig=q1-13-rounds-converge width=1}
Mỗi vòng còn cách chỗ kết thúc bao xa, trên một thang mà mỗi bậc đi xuống là mười lần. Màu tím đỏ: số electron ở helium. Màu đen: năng lượng. Một đường thẳng nghĩa là vòng nào cũng giảm cùng một số lần.
:::

Đám mây trông thế nào? Bảng $\mathsf P$ chứa tất cả về nó, và @fig:scf-density-as-a-map cho thấy vài con số trở thành một bức tranh ra sao.

::: figure fig:scf-density-as-a-map {fig=q1-13-density-matrix-as-a-map width=1}
Từ ba con số đến một đám mây. $P_{11}$ thuộc về đám mây ở helium, $P_{22}$ thuộc về đám mây ở hydrogen, và $P_{12}$ có mặt hai lần, cho đám mây ở giữa. Tổng của chúng là mật độ của hai electron.
:::

Hãy đếm electron. Mỗi nguyên tử được phần của riêng nó và một nửa phần chung: $P_{11} + P_{12}S = 1{,}530$ ở helium và $P_{22} + P_{12}S = 0{,}470$ ở hydrogen. Tổng là 2, và đó là một cách kiểm tra tốt cho mỗi vòng. Một nguyên tử helium trung hoà có hai electron. Vậy trong liên kết, nó cho proton chừng nửa electron (@fig:scf-cloud-of-heh). Hãy coi con số một nửa ấy là một cách đếm chứ không phải một phép đo, vì cắt phần chung ở đâu là do ta chọn.

::: figure fig:scf-cloud-of-heh {fig=q1-13-cloud-of-heh width=1}
Đám mây của $\ce{HeH+}$ sau vòng cuối, vẽ dọc theo trục và vẽ thành 2000 chấm được gieo ngẫu nhiên theo nó. Phần lớn các chấm ở quanh helium, và đám mây vươn sang phía proton.
:::

Ion này có liên kết bền không? Hãy so với các phần của nó. Một nguyên tử helium với cùng hàm ấy có −2,6439 $E_\mathrm{h}$, còn proton không có gì. Vậy liên kết dường như là 0,217 $E_\mathrm{h}$, tức 5,9 eV. Hãy cẩn thận ở đây: hàm của ta được làm cho phân tử, và nó kém đối với nguyên tử riêng lẻ. Với những bộ hàm lớn cho cả hai, một định thức cho 0,071 $E_\mathrm{h}$, tức 1,9 eV. Ion có liên kết thật, nhưng một bộ hàm nhỏ phóng đại nó lên ba lần.

## Một khởi đầu khác {#sec:scf-another-start}

Bây giờ đến câu hỏi ở đầu chương. Hãy đặt cả hai electron ở hydrogen, $P_{22} = 2$ và mọi số khác bằng không, một điều vô lí. Kết quả ra sao?

| Khởi đầu | đám mây đầu tiên | sau 1 vòng | sau 2 vòng | sau 3 vòng |
| --- | --- | --- | --- | --- |
| không có lực đẩy | | −4,1419 | −4,2265 | −4,2275 |
| cả hai ở helium | −3,9983 | −4,2231 | −4,2275 | −4,2275 |
| cả hai ở hydrogen | −2,6890 | −4,2227 | −4,2275 | −4,2275 |

Đây là năng lượng của các electron tính bằng $E_\mathrm{h}$, với mọi chữ số. Đáp án của phần "Dự đoán" là B. Kết thúc vẫn như nhau, và khởi đầu vô lí còn đến đích *nhanh hơn* khởi đầu không có lực đẩy. Có lạ lắm không? Hai electron cùng ở hydrogen tạo ra một lực đẩy ở sai chỗ. Orbital tiếp theo tránh nó và đi về phía helium, đúng nơi nó nên đến. "Không có lực đẩy" nghe thận trọng hơn, nhưng cái sai của nó kéo dài lâu hơn.

Đừng biến điều này thành một định luật. Với $\ce{HeH+}$, mọi khởi đầu mà chúng tôi đã thử đều dẫn đến cùng một chỗ kết thúc. Sự đung đưa trong @sec:scf-swing cho thấy những phân tử khác không kiên nhẫn như vậy.

## H₂ trong một bước {#sec:scf-h2-one-step}

Với $\ce{H2}$ thì bạn không cần vòng nào cả. Hai nguyên tử giống nhau, nên orbital tốt nhất có hai phần bằng nhau: $c_1 = c_2$. Bạn biết chỗ kết thúc trước khi bắt đầu, và việc còn lại là cộng (@fig:scf-h2-one-step).

::: figure fig:scf-h2-one-step {fig=q1-13-h2-in-one-step width=1}
Sự đối xứng tiết kiệm được gì. Với $\ce{HeH+}$, các hệ số ra từ các vòng. Với $\ce{H2}$, hai nguyên tử giống nhau đã định sẵn chúng, và năng lượng là một tổng.
:::

::: example ex:scf-h2-one-round (Hydrogen)
*Năng lượng của $\ce{H2}$ ở 1,4 bohr là bao nhiêu?*

*Orbital.* $c_1 = c_2 = 1/\sqrt{2(1 + S)} = 0{,}5489$.

*Một electron.* $h = \frac{H_{11} + H_{12}}{1 + S} = \frac{-1{,}1204 - 0{,}9584}{1{,}6593} = -1{,}2528$ $E_\mathrm{h}$.

*Lực đẩy.* Hãy viết $(\psi\psi|\psi\psi)$ ra theo bốn con số của tấm thẻ:
$$ J = \frac{(11|11) + (11|22) + 4(11|12) + 2(12|12)}{2(1 + S)^2} = \frac{\qty{0.7746}{} + \qty{0.5697}{} + \qty{1.7764}{} + \qty{0.5940}{}}{\qty{5.5066}{}} = \qty{0.6746}{} $$

*Tổng.* Các electron có $2h + J = -2{,}5056 + 0{,}6746 = -1{,}8310$. Hai proton thêm $1/1{,}4 = 0{,}7143$.
$$ E = -\qty{1.1167}{}\ E_\mathrm{h} $$

*Kiểm tra.* Mức là $h + J = -0{,}5782$, và $\varepsilon + h$ lại là −1,8310. Hai nguyên tử tách rời có −1 $E_\mathrm{h}$. Vậy liên kết là 0,117 $E_\mathrm{h}$, tức 3,2 eV. Năng lượng chính xác ở khoảng cách này là −1,1745, và độ sâu là 4,7 eV.
:::

Vậy phép tính nhỏ nhất đã tìm ra hai phần ba của liên kết. Phần còn lại trốn ở đâu là câu hỏi đầu tiên của mục sau.

::: check chk:scf-rounds
1. @fig:scf-check-round có một vòng của một người bạn làm với $\ce{HeH+}$, và trong đó có một chỗ sai. Phép *kiểm tra* nào tìm ra nó, trước khi bạn tính lại bất cứ thứ gì?
2. Ở vòng đầu, $F_{11}$ là −2,65, và ở vòng thứ hai là −1,39. Số hạng nào làm nên phần lớn của sự khác nhau ấy?
3. Vì sao @eq:scf-quadratic có hai nghiệm, và nghiệm cao hơn dùng để làm gì?
4. Một người bạn tìm được −4,2275 $E_\mathrm{h}$ và nói rằng đó là năng lượng của phân tử. Còn thiếu gì?
:::

::: figure fig:scf-check-round {fig=q1-13-check-round width=0.95}
Cho câu hỏi 1 của @chk:scf-rounds. Một trang vở, có một chỗ sai.
:::
