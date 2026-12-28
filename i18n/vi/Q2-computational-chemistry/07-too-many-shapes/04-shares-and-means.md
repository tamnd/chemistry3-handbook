---
title: Các phần và các trung bình
source: content/Q2-computational-chemistry/07-too-many-shapes/04-shares-and-means.md
source_hash: "27903be4"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một danh sách các hình dạng cùng năng lượng của chúng. Trong bình có gì? Không phải dòng đầu của danh sách. Mọi dòng đều có mặt, mỗi dòng với phần của nó.

## Phần của một hình dạng {#sec:cnf-shares}

O1 đã làm ra các phần từ năng lượng (@sec:trn-shares). Ở đó, thung lũng nào cũng được tính như nhau. Bây giờ chúng ta lấy năng lượng Gibbs $G_i$ của từng hình dạng, vốn chứa cả dao động và chuyển động quay của nó (Chương 6). Và chúng ta đếm xem mỗi dòng của danh sách có mặt bao nhiêu lần.

::: law law:cnf-share (Phần của một hình dạng) {lean="none: các phần do cái kho quyết định, đếm gộp những hình dạng như nhau"}
Một phân tử có các hình dạng với năng lượng Gibbs $G_1, G_2, \dots$ cho một mol. Hình dạng $i$ có mặt $g_i$ lần, ví dụ $g = 2$ với một cặp ảnh gương. Ở cân bằng, phần của nó là
<!-- chb:allow U004 the energies are given for one mole -->
$$ w_i = \frac{g_i\,\mathrm e^{-G_i/RT}}{\sum_j g_j\,\mathrm e^{-G_j/RT}}. $$ {#eq:cnf-share}
:::

::: figure fig:cnf-mirror {fig=q2-07-mirror-shapes-count width=1}
Hai dạng gauche của butane và một tấm gương ở giữa. Năng lượng của chúng như nhau. Một cuộc tìm kiếm thường chỉ trả về một dạng, và khi ấy bạn phải đếm nó hai lần.
:::

Có một cái bẫy khi đếm. Một số chương trình đã đưa sẵn tính đối xứng của một hình dạng vào entropy của nó: butane anti trông vẫn thế sau nửa vòng quay quanh một trục, và gauche cũng vậy. Nếu chương trình đã làm việc đó thì đừng làm lại. Còn hai ảnh gương thì không bao giờ nằm trong entropy của một hình dạng. Bạn luôn phải tự đếm chúng.

## Sáu mươi phần trăm {#sec:cnf-sixty}

::: example ex:cnf-butane (Lời dự đoán)
*Trong pha khí, dạng gauche của butane nằm cao hơn anti $2{,}76 \pm 0{,}09$ kJ/mol [@balabin2009]. Phần của anti ở 298,15 K là bao nhiêu? Chúng ta lấy năng lượng thay cho $G$, vì các dao động của hai hình dạng rất giống nhau.*

*Thừa số.* $\mathrm e^{-2{,}76/2{,}479} = 0{,}328$ cho mỗi dạng gauche.

*Tổng.* $1 + 2 \times 0{,}328 = 1{,}657$.

*Phần.* $1/1{,}657 = 60{,}4$ phần trăm anti, và 19,8 phần trăm cho mỗi dạng gauche.

*Sai số.* Với 2,67 và 2,85 kJ/mol, bạn được 59,5 và 61,2 phần trăm. Sai số của phép đo làm phần này dời đi 1 trên 100.

*Đọc nó.* Hơn một nửa là anti, nhưng không hơn nhiều. Nếu quên dạng gauche thứ hai, bạn sẽ được 75 phần trăm.
:::

::: figure fig:cnf-shares-t {fig=q2-07-shares-of-butane width=1}
Phần của butane anti theo nhiệt độ, với 2,76 kJ/mol. Khi lạnh, nó tiến đến 1. Khi rất nóng, nó tiến đến một phần ba, vì khi ấy chỉ số hình dạng là đáng kể.
:::

Ở 100 K, anti có 93,3 phần trăm, và ở 1000 K là 41,1 phần trăm. Một tia khí trong một thí nghiệm có thể lạnh hơn 10 K, còn cái bình trên bàn thì ở 298 K. Một câu nói về các phần cần có một nhiệt độ.

## Khi 1 kJ/mol không quyết định được gì {#sec:cnf-one-kilojoule}

Bây giờ đến nửa sau của lời dự đoán. Hãy dời 2,76 lên hoặc xuống 1 kJ/mol. Phần của anti thành 69,5 hoặc 50,4 phần trăm.

::: figure fig:cnf-error-share {fig=q2-07-error-into-share width=1}
Một sai số của năng lượng làm gì với phần của butane anti ở 298 K. Các thanh ứng với những sai số 1, 2 và 4 kJ/mol về cả hai phía.
:::

Sai số 1 kJ/mol làm phần này dời đi khoảng 10 trên 100, 2 kJ/mol khoảng 20, còn 4 kJ/mol thì để ngỏ mọi thứ từ 23 đến 88 phần trăm. Với những hình dạng như thế, các phương pháp tốt có sai số khoảng 1 kJ/mol. Vậy "60 phần trăm" từ một phép tính có nghĩa là "từ 50 đến 70". Và nếu hai hình dạng chênh nhau chưa đến 1 kJ/mol, phép tính không cho biết hình dạng nào thấp hơn. Hãy viết câu này vào báo cáo. Đó không phải là chỗ yếu trong việc làm của bạn.

::: example ex:cnf-price-of-one (Hai cuốn sách, hai phần)
*Sách giáo khoa cũ cho dạng gauche của butane 3,8 kJ/mol, còn các phép đo trong pha khí cho 2,8. Theo mỗi con số, bao nhiêu phần của chất khí ở dạng gập tại 298 K?*

*Với 3,8:* $2 \times 0{,}216/(1 + 2 \times 0{,}216) = 30$ phần trăm.

*Với 2,8:* $2 \times 0{,}323/(1 + 2 \times 0{,}323) = 39$ phần trăm.

*Đọc nó.* Khoảng chênh 1 kJ/mol là một phân tử gập trong mười một phân tử.
:::

## Hỗn hợp nằm thấp hơn {#sec:cnf-mixture}

Năng lượng Gibbs của butane là bao nhiêu? Nó không phải là của hình dạng tốt nhất. Các phân tử rải ra trên ba hình dạng, và rải ra là entropy.

::: derivation der:cnf-mixture (Năng lượng Gibbs của một hỗn hợp các hình dạng) {lean="none: logarit của một tổng, được kiểm tra bằng số trong bài"}
1. Gọi tổng trong công thức của phần là $Z = \sum_j g_j\,\mathrm e^{-G_j/RT}$. Phần của *một* bản của hình dạng $i$ là $p_i = \mathrm e^{-G_i/RT}/Z$, và mọi bản cộng lại có $w_i = g_ip_i$.
2. Lấy logarit của $p_i$ rồi giải ra năng lượng: $G_i = -RT\ln p_i - RT\ln Z$.
3. Nhân với $w_i$ rồi cộng mọi hình dạng lại. Tổng các phần bằng 1, nên
$$ -RT\ln Z = \sum_i w_iG_i + RT\sum_i w_i\ln p_i. $$
4. Tổng cuối là một entropy bị đổi dấu (@der:thr-shares): $S_\mathrm{shapes} = -R\sum_i w_i\ln(w_i/g_i)$.
5. Vậy hỗn hợp có
<!-- chb:allow U004 the energies are given for one mole -->
$$ G = -RT\ln\sum_i g_i\,\mathrm e^{-G_i/RT} = \sum_i w_iG_i - TS_\mathrm{shapes}. $$ {#eq:cnf-mixture}
:::

::: definition def:cnf-entropy (Entropy cấu dạng) {concept=conformational-entropy lean="none: tên của một số hạng trong một tổng"}
**Entropy cấu dạng** là phần của entropy có được do các phân tử rải ra trên các hình dạng của chúng, $S_\mathrm{shapes} = -R\sum_i w_i\ln(w_i/g_i)$.
:::

::: example ex:cnf-entropy (Thấp hơn bao nhiêu?)
*Ở 298,15 K, butane nằm thấp hơn dạng anti của nó bao xa?*

*Entropy.* Các phần là 0,604; 0,198 và 0,198. Từ đó $S_\mathrm{shapes} = -8{,}314 \times (0{,}604\ln 0{,}604 + 2 \times 0{,}198\ln 0{,}198) = 7{,}87$ J/(mol K).

*Năng lượng trung bình.* $0{,}396 \times 2{,}76 = 1{,}09$ kJ/mol phía trên anti.

*Cộng lại.* $1{,}09 - 298{,}15 \times 0{,}00787 = -1{,}25$ kJ/mol.

*Đường ngắn.* $-2{,}479 \times \ln 1{,}657 = -1{,}25$ kJ/mol. Vẫn là số ấy.

*Đọc nó.* Hỗn hợp cao hơn hình dạng tốt nhất về năng lượng và thấp hơn về năng lượng Gibbs. Với một mạch có mười liên kết như thế, con số đã là khoảng 12 kJ/mol. Một phép tính với một hình dạng bỏ sót nó.
:::

::: figure fig:cnf-mixture-lower {fig=q2-07-mixture-lies-lower width=1}
Butane ở 298 K, mọi thứ đo từ dạng anti. Năng lượng trung bình của hỗn hợp nằm phía trên nó, và entropy của các hình dạng kéo hỗn hợp xuống phía dưới nó.
:::

Nếu hai vế của một phản ứng có cùng số liên kết quay được, phần lớn khoản này triệt tiêu. Nếu một mạch khép lại thành vòng thì không: vòng đã mất các hình dạng của nó.

## Một hình dạng kém và cả một đám đông {#sec:cnf-crowd}

Một hình dạng nằm cao hơn 5 kJ/mol có thừa số 0,133. Trông như có thể quên nó đi. Nhưng nếu có hai mươi hình dạng như thế thì sao?

::: figure fig:cnf-many-poor {fig=q2-07-many-poor-against-one-good interactive=many-poor-against-one-good width=1}
Một hình dạng thấp đứng trước nhiều hình dạng cao hơn, ở 298 K. Trên màn hình, bạn có thể thay đổi số hình dạng cao và năng lượng của chúng. Hai thanh là hai phần.
:::

Hai mươi lần 0,133 là 2,66. Bây giờ 73 phần trăm số phân tử ở các hình dạng cao, và chỉ 27 phần trăm ở hình dạng tốt nhất. Trong một phân tử dài, lúc nào cũng có nhiều hình dạng cao. Vì thế một mạch dài là một cuộn chứ không phải một cái que (@sec:trn-decane).

## Một tính chất là một trung bình {#sec:cnf-mean}

Bạn đo moment lưỡng cực của một chất khí, chỗ của một vạch hay nhiệt của một phản ứng. Con số ấy thuộc về mọi hình dạng cùng một lúc. Nếu các hình dạng đổi thành nhau nhanh hơn bạn đo, bạn thấy trung bình
$$ \langle A\rangle = \sum_i w_iA_i. $$ {#eq:cnf-mean}

::: figure fig:cnf-mean-length {fig=q2-07-mean-of-a-property width=1}
Độ dài của pentane, từ nguyên tử carbon đầu đến nguyên tử carbon cuối, ở từng hình dạng, theo năng lượng của hình dạng ấy. Diện tích của mỗi vòng tròn là phần của mọi bản cộng lại ở 298 K. Năng lượng và hình dạng do người khác tính [@gruzman2009; @goerigk2017]. Các phần do chúng tôi tự tính.
:::

::: example ex:cnf-pentane-length (Pentane dài bao nhiêu?)
*Từ đầu này đến đầu kia, hình dạng aa dài 5,07 Å, a+ dài 4,54, ++ dài 3,67 và +− dài 3,39. Chúng nằm ở 0; 2,57; 4,02 và 11,77 kJ/mol. Độ dài trung bình ở 298,15 K là bao nhiêu, nếu bỏ các dao động ra ngoài?*

*Số bản.* Đó là 1, 4, 2 và 4. Con số cuối không phải là số 2 của @sec:cnf-equal. Trong phân tử thật, một liên kết của +− có khoảng 60° và liên kết kia khoảng 95°, và liên kết nào cũng có thể là liên kết rộng.

*Các trọng số.* $1$, $4 \times 0{,}355 = 1{,}419$, $2 \times 0{,}198 = 0{,}395$ và $4 \times 0{,}0087 = 0{,}035$. Tổng của chúng là 2,848.

*Các phần.* 35,1; 49,8; 13,9 và 1,2 phần trăm.

*Trung bình.* $0{,}351 \times 5{,}07 + 0{,}498 \times 4{,}54 + 0{,}139 \times 3{,}67 + 0{,}012 \times 3{,}39 = 4{,}59$ Å.

*Đọc nó.* Không hình dạng nào có độ dài này. Và hình dạng có năng lượng thấp nhất không phải là dòng phổ biến nhất của danh sách. Một nửa số phân tử có một chỗ gập, vì có bốn cách làm ra nó.
:::

Hãy nhìn phép đo trước khi lấy trung bình. Nếu thí nghiệm nhanh, nó cho thấy mỗi hình dạng là một vạch riêng, và chẳng có trung bình nào cả. Vi sóng là như thế. Còn tín hiệu của một moment lưỡng cực thì tăng theo bình phương của nó, nên ở đó bạn cần trung bình của $\mu^2$ chứ không phải bình phương của trung bình.

::: check chk:cnf-shares
1. @fig:cnf-check-share có ba hình dạng và ba phần, xếp sai thứ tự. Phần nào thuộc về hình dạng nào?
2. Năng lượng của mọi hình dạng đều cao quá 3 kJ/mol. Chuyện gì xảy ra với các phần?
3. Một bài báo viết: "Hình dạng bền nhất có moment lưỡng cực 1,2 D, vậy chất khí có 1,2 D." Thiếu điều gì?
:::

::: figure fig:cnf-check-share {fig=q2-07-check-share width=1}
Dành cho câu 1 của @chk:cnf-shares. Các hình dạng ở 298 K, kèm số bản của từng hình dạng.
:::
