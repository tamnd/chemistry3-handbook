---
title: Vẫn cái thước ấy, dùng cho tốc độ
source: content/O3-physical-organic-chemistry/07-the-hammett-equation/02-the-same-ruler-for-rates.md
source_hash: 12bf60ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái thước đến từ các acid, và acid thì chạy đến một cân bằng. Bây giờ ta đặt nó cạnh một thứ khác: hydroxide cắt ester nhanh đến đâu. Không định luật nào bảo rằng cái thước của một cân bằng phải vừa với một tốc độ. Vậy hãy nói trước điều gì sẽ chứng tỏ bạn sai. Nếu khách tác dụng lên hai phản ứng theo hai cách không liên quan với nhau, các điểm sẽ nằm rải rác khắp tờ giấy.

## Chín điểm {#sec:ham-nine-points}

Các con số thuộc về một phản ứng: các ethyl benzoate với hydroxide trong ethanol 85% ở 30 °C [@roberts1977]. Hằng số tốc độ được ghi dưới dạng $10^5 k$, đơn vị L/(mol s), và $k_0$ là hằng số của ester không có khách, 81,7.

| Khách | σ từ các acid | $10^5 k$ | $k/k_0$ | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ | ------ |
| *p*-$\ce{OCH3}$ | −0,27 | 17,5 | 0,21 | −0,67 |
| *p*-$\ce{CH3}$ | −0,17 | 38,2 | 0,47 | −0,33 |
| *m*-$\ce{CH3}$ | −0,07 | 57,7 | 0,71 | −0,15 |
| không có | 0 | 81,7 | 1 | 0 |
| *p*-$\ce{F}$ | 0,06 | 251 | 3,07 | 0,49 |
| *p*-$\ce{Cl}$ | 0,22 | 353 | 4,32 | 0,64 |
| *m*-$\ce{Cl}$ | 0,37 | 605 | 7,41 | 0,87 |
| *m*-$\ce{NO2}$ | 0,71 | 5180 | 63,4 | 1,80 |
| *p*-$\ce{NO2}$ | 0,77 | 8480 | 104 | 2,02 |

Từ ester chậm nhất đến ester nhanh nhất là 485 lần. Hãy vẽ cột cuối theo cột thứ hai (@fig:ham-line).

::: figure fig:ham-line {fig=o3-07-hammett-line-of-the-esters width=1 interactive=ham-take-a-point-away}
Chín điểm đo được, và đường thẳng tốt nhất đi qua chúng. Chữ H là ester không có khách. Dải xám cho biết chính đường thẳng ấy có thể nằm ở đâu, với xác suất 95%. Trên trang web, bạn bỏ được một điểm rồi khớp lại.
:::

Chúng không nằm rải rác. Chúng nằm gần một đường thẳng. Một thay đổi trên vòng làm *acid* mạnh lên mười lần thì làm *ester* nhanh lên ba trăm lần, và điều này đúng cho khách kéo lẫn khách đẩy, ở *meta* lẫn ở *para*.

::: law law:ham-equation (Phương trình Hammett) {lean="none: một quy luật của các số đo, không phải một định lí"}
Với nhiều phản ứng của những phân tử có vòng benzene, khi khách ở *meta* hoặc *para*,
$$\lg\frac{k}{k_0} = \rho\,\sigma \qquad\text{hoặc}\qquad \lg\frac{K}{K_0} = \rho\,\sigma,$$ {#eq:ham-equation}
trong đó σ thuộc về vị khách, còn ρ thuộc về phản ứng cùng với dung môi và nhiệt độ của nó. Đó là **phương trình Hammett**.
:::

::: definition def:ham-rho (Hằng số phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số phản ứng** ρ là độ dốc của đường thẳng $\lg(k/k_0)$, hoặc $\lg(K/K_0)$, theo σ. Với các benzoic acid trong nước ở 25 °C, theo định nghĩa nó bằng 1.
:::

Với chín ester, đường thẳng tốt nhất có độ dốc $\rho = 2{,}48 \pm 0{,}11$ (sai số chuẩn, chín điểm, $R^2 = 0{,}985$). Cuốn sách cho ta các con số thì ghi 2,43 [@roberts1977]. Hai số phù hợp với nhau trong phạm vi sai số. Trong chương này, bên cạnh một độ dốc luôn có sai số và số điểm của nó.

Một vị khách là 0,77 trên cái thước, và phản ứng nhân số ấy với 2,48. Phương trình chỉ có vậy. Nó tách câu hỏi "nhanh đến đâu?" thành hai câu mà bạn trả lời được từng câu một: *vị khách này mạnh đến đâu?* và *phản ứng này để ý đến khách nhiều hay ít?*

::: example ex:ham-nitro-ester
**Điều đo được, và điều đường thẳng dự đoán.** *Hãy lấy độ dốc 2,43 của cuốn sách và $\sigma_p = 0{,}78$ của nó cho nhóm nitro. Ester nitro phải nhanh gấp mấy lần ester thường? Người ta đo được bao nhiêu?*

*Lời giải.* $\lg(k/k_0) = 2{,}43 \times 0{,}78 = 1{,}90$, nên $k/k_0 = 79$. Tỉ số đo được là $8480/81{,}7 = 104$, giữa ethyl 4-nitrobenzoate và ethyl benzoate, trong ethanol 85% ở 30 °C.

*Kiểm tra.* Hai con số khác nhau 1,3 lần, tức là 0,12 trong logarit. Các điểm của đồ thị tản mát quanh đường thẳng với độ lệch chuẩn 0,12, vậy lệch chừng ấy là bình thường. Một đường thẳng loại này dự đoán một trăm lần, đúng đến khoảng một phần ba của số ấy. Nó không dự đoán được gì hơn.
:::

::: example ex:ham-in-energy
**Vẫn số lần ấy, viết thành năng lượng.** *Ngọn đèo của ester nitro thấp hơn bao nhiêu?*

*Lời giải.* $RT\ln 104 = 2{,}52 \times 4{,}64 = 11{,}7$ kJ/mol ở 30 °C.

*Kiểm tra.* Ở nhiệt độ này, mười lần là 5,8 kJ/mol, và 104 lần là hai bậc mười lần rồi thêm một chút. Vẫn vị khách ấy đã hạ dấu trừ của acid đi 4,4 kJ/mol. Ngọn đèo của ester cảm nhận khách nhiều gấp hơn hai lần acid.
:::

## Một đường thẳng giữa hai năng lượng {#sec:ham-free-energy}

Vì sao lại là logarit, và vì sao lại là đường thẳng? Đằng sau mỗi logarit có một năng lượng Gibbs.

::: derivation der:ham-free-energy (Một đường thẳng có nghĩa gì) {lean="none: viết lại hai hệ thức đã biết; bản thân tỉ lệ thì là điều tìm thấy từ số đo"}
1. *Cân bằng.* Với các acid, $\Delta G^\circ = -RT\ln K$. Khách làm nó đổi đi $\delta\Delta G^\circ = -RT\ln(K/K_0) = -RT\ln 10 \cdot \sigma$.
2. *Tốc độ.* Với các ester, $\Delta G^\ddagger$ và $k$ gắn với nhau theo @law:pas-eyring. Các thừa số đứng trước giống nhau ở cả chín ester và triệt tiêu trong tỉ số, nên $\delta\Delta G^\ddagger = -RT\ln(k/k_0)$.
3. *Gộp lại.* Nếu đồ thị là một đường thẳng thì $\ln(k/k_0) = \rho\ln(K/K_0)$. Ở cùng một nhiệt độ, điều đó cho
$$\delta\Delta G^\ddagger = \rho\,\delta\Delta G^\circ.$$ {#eq:ham-lfer}
:::

Một đường thẳng Hammett nói rằng: khách làm gì với năng lượng của cân bằng acid thì nó làm gấp ρ lần với năng lượng của ngọn đèo. Hai bước đầu là nhiệt động lực học, và chúng chắc chắn. Bước thứ ba thì không. Không định luật nào bắt hai phản ứng khác nhau phải chia sẻ các thay đổi năng lượng theo một tỉ lệ cố định. Người ta tìm thấy điều đó, và có khi người ta không tìm thấy.

::: definition def:ham-linear-free-energy (Quan hệ tuyến tính năng lượng tự do) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Quan hệ tuyến tính năng lượng tự do** là một đường thẳng giữa các thay đổi năng lượng Gibbs của hai dãy phản ứng, khi cả hai dãy cùng chịu một thay đổi nhỏ như nhau. "Năng lượng tự do" là tên cũ của năng lượng Gibbs.
:::

Bạn sẽ gặp thêm hai thành viên của gia đình này: đường thẳng của Winstein cho các dung môi ở Chương 11, và đường thẳng của Brønsted cho acid và base giúp sức ở Chương 12.

## Độ dốc nói gì {#sec:ham-read-the-slope}

Bây giờ đến lí do vì sao người ta vẫn còn vẽ những đồ thị này. Độ dốc kể chuyện gì xảy ra với điện tích ở gần vòng trên đường lên đèo.

::: figure fig:ham-three-views {fig=o3-07-three-views-hammett width=1}
Ba cách nhìn. Điều ta thấy: có những bình xong sớm hơn. Điều các hạt làm: một dấu trừ lớn dần cạnh vòng, và một vị khách kéo electron giúp mang nó. Điều ta viết: một đường thẳng có độ dốc.
:::

Hãy nghĩ đến cuộc tấn công vào ester. Hydroxide mang đến một dấu trừ, và trên đèo, một phần của dấu ấy nằm trên nguyên tử oxygen của nhóm C=O, cách vòng một nguyên tử carbon (@fig:ham-charge-builds). Một vị khách kéo electron làm việc này dễ hơn. Vậy khách kéo thì nhanh, khách đẩy thì chậm, và độ dốc dương.

::: figure fig:ham-charge-builds {fig=o3-07-charge-builds-near-the-ring width=1}
Điểm đầu và ngọn đèo của hai ester. Trên đèo, dấu trừ ở gần vòng, và nhóm nitro hạ ngọn đèo đi 11,7 kJ/mol. Hai điểm đầu được vẽ ở cùng một độ cao, nên hình này chỉ có phần chênh lệch.
:::

- **Dấu.** ρ dương nói rằng từ điểm đầu đến ngọn đèo, chỗ gần vòng *giàu thêm* electron: một dấu trừ lớn lên, hoặc một dấu cộng mất đi. ρ âm nói rằng chỗ ấy *nghèo đi*. ρ gần bằng 0 nói rằng ở đó không có gì thay đổi, hoặc có hai thay đổi triệt tiêu nhau.
- **Độ lớn.** Hãy so nó với các acid, nơi $\rho = 1$ ứng với một dấu trừ trọn vẹn trên nhóm COO⁻ trong nước. Số lớn hơn có nghĩa là điện tích nhiều hơn, hoặc điện tích gần vòng hơn, hoặc dung môi xoa dịu điện tích kém hơn.

::: figure fig:ham-five-slopes {fig=o3-07-slope-as-a-question width=1}
Năm độ dốc, vẽ như một mô hình. Mỗi độ dốc hỏi cùng một câu về chỗ gần vòng. Con số là độ dốc ρ.
:::

Chữ "hoặc" ở điểm thứ hai có lí do của nó. Độ dốc là một con số duy nhất, và nó không tách được ba nguyên nhân. Đây là lỗi hay gặp nhất với đồ thị Hammett: có người đọc độ dốc như một lượng điện tích (@mis:ham-rho-is-charge).

@fig:ham-rho-ladder có mười độ dốc từ cùng cuốn sách ấy. Hãy nhìn từng cặp.

::: figure fig:ham-rho-ladder {fig=o3-07-rho-ladder width=1}
Độ dốc của mười phản ứng [@roberts1977]. Trên số 0, chỗ gần vòng giàu thêm electron, còn dưới số 0 thì nó nghèo đi.
:::

Phần lớn các chất này gây hại cho người, và ở đây chúng chỉ nằm trên giấy [@pubchem2026]. Aniline là một chất độc, ngấm được cả qua da. Benzoyl chloride gây bỏng da và mắt, còn diphenylmethyl chloride gây kích ứng da và mắt. Iodoethane có hại, và hít phải nó có thể gây dị ứng hoặc hen. Methanol là chất độc và dễ bắt cháy. Acetone và ethanol, hai chất lỏng trong các bảng, cũng dễ bắt cháy.

*Benzoic acid và phenylacetic acid.* Cả hai kết thúc bằng một nhóm COO⁻ mang trọn một dấu trừ. Ở phenylacetic acid, một nhóm $\ce{CH2}$ đứng giữa nhóm ấy và vòng. Độ dốc tụt từ 1,00 xuống 0,49 (@fig:ham-far-less). Điện tích thì như nhau, khoảng cách thì không. Một nhóm $\ce{CH2}$ lấy đi khoảng một nửa tin tức.

::: figure fig:ham-far-less {fig=o3-07-far-from-the-ring-less-slope width=1}
Đường thẳng của hai họ acid, vẽ từ độ dốc của chúng. Thêm một nhóm $\ce{CH2}$ giữa vòng và điện tích thì độ dốc còn một nửa.
:::

*Các phenol.* Ở một phenol, nhóm OH nằm ngay trên vòng. Phenol là một chất rắn gây bỏng da, và là một chất độc ngấm qua da [@pubchem2026]. Khi nó cho nước proton, dấu trừ nằm cạnh vòng và một phần ở trong vòng. Độ dốc là 2,11.

*Hai phản ứng trong đó nitrogen bỏ ra cặp electron của mình.* Khi một aniline tấn công một acyl chloride, nguyên tử nitrogen trên vòng cho electron đi và nhận một dấu cộng. Độ dốc là −2,78. Khi ion của một aniline, đang mang dấu cộng, cho nước một proton, dấu cộng ấy mất đi: +2,77.

*Độ dốc lớn nhất trong danh sách*, −5,09, thuộc về một chloride mất nguyên tử chlorine và để lại trọn một dấu cộng trên nguyên tử carbon nằm giữa hai vòng. Một vị khách làm tốc độ đổi đi ghê gớm. Nếu tính với σ, một nhóm methoxy ở *para* sẽ cho $10^{5{,}09 \times 0{,}27} = 24$ lần. Với một vị khách như thế, σ có còn là con số đúng không? Đó là chủ đề của mục sau.

## Vẫn các ester ấy, nhưng với acid {#sec:ham-acid}

Nước cũng cắt được ester khi có một acid giúp sức (@sec:acy-with-acid). Hãy lấy chính các ester ấy và chỉ đổi chất giúp sức. Độ dốc sẽ là bao nhiêu? Giai đoạn chậm vẫn là một cuộc tấn công vào nguyên tử carbon của C=O, nên một vị khách kéo electron phải có ích. Nhưng trước đó, oxygen của C=O phải nhận một proton, và khách kéo electron làm việc này khó hơn. Có hai tác dụng, và chúng ngược chiều nhau.

::: example ex:ham-acid-says-zero
**Một độ dốc bằng không.** *Trong acetone có nước và một acid mạnh, ở 100 °C, các hằng số tính bằng $10^{-5}$ L/(mol s) là: không có khách 9,44; p-$\ce{CH3}$ 8,31; p-$\ce{Cl}$ 8,75; p-$\ce{Br}$ 8,64; m-$\ce{NO2}$ 8,64 [@nbs1951]. ρ bằng bao nhiêu?*

*Lời giải.* Cả bốn vị khách cho hằng số bằng từ 0,88 đến 0,93 lần hằng số của ester thường. Các logarit là 0; −0,06; −0,03; −0,04 và −0,04, trong khi σ đi từ −0,17 đến 0,71. Đường thẳng tốt nhất có $\rho = 0{,}00 \pm 0{,}04$ (năm điểm).

*Kiểm tra.* Nhóm nitro ở *meta* làm phản ứng với hydroxide nhanh gấp 63 lần. Ở đây nó không làm gì mà ta thấy được. $R^2$ cũng là 0,00, và đó không phải dấu hiệu của một thí nghiệm kém. Một đường nằm ngang thì không có gì để giải thích.
:::

::: figure fig:ham-acid-zero {fig=o3-07-acid-gives-zero width=1}
Một họ ester, hai chất giúp sức. Với hydroxide, đường thẳng dốc. Với acid, nó nằm ngang. Hai bộ được đo trong những dung môi khác nhau và ở những nhiệt độ khác nhau, nên hãy so các độ dốc, đừng so các độ cao.
:::

Đây là một kết quả mạnh (@fig:ham-acid-zero). Hai cách cắt một ester cho cùng các sản phẩm từ cùng một ester. Một nhà hoá học chỉ thấy các sản phẩm sẽ gọi chúng là một phản ứng. Độ dốc nói ngay rằng cái vòng cảm nhận hai điều khác nhau. Và hãy để ý điều mà đường nằm ngang *không* nói. Nó không nói "không có điện tích". Nó hợp với một cơ chế trong đó hai tác dụng triệt tiêu nhau, và nó cũng hợp với một cơ chế trong đó cái vòng chẳng bao giờ biết có chuyện gì.

## Một vị khách từ bên ngoài {#sec:ham-amino}

Một đường thẳng đáng giá khi nó nói trước được số đo kế tiếp. Nhóm amino ở *para*, $\ce{NH2}$, không có trong chín vị khách của ta. Nó có $\sigma_p = -0{,}66$, xa về bên trái mọi điểm.

::: example ex:ham-amino
**Ester amino.** *Trong acetone có nước ở 25 °C, ester thường có $k = 2{,}87 \times 10^{-3}$, còn ethyl 4-aminobenzoate có $8{,}40 \times 10^{-5}$ L/(mol s) [@nbs1951]. Nó chậm hơn bao nhiêu lần? Đường thẳng của chín điểm dự đoán gì?*

*Lời giải.* Đo được: $2{,}87 \times 10^{-3}/8{,}40 \times 10^{-5} = 34$ lần chậm hơn. Dự đoán: $2{,}48 \times 0{,}66 = 1{,}64$, tức là chậm hơn $10^{1{,}64} = 43$ lần.

*Kiểm tra.* Hai số lệch nhau 0,10 trong logarit, không hơn độ lệch thường gặp. Nhưng dự đoán này đi ra ngoài phạm vi của các điểm, và nó dùng một độ dốc lấy từ dung môi khác. Nó đã có thể trật.
:::

::: figure fig:ham-amino {fig=o3-07-amino-against-the-line width=1}
Ester amino (vòng tròn rỗng) nằm xa về bên trái chín ester, cùng với đường thẳng được kéo dài ra. Nó đến từ một dung môi khác và một nhiệt độ khác.
:::

Trong dung môi kia, ester *para* nitro nhanh gấp 85 lần ester thường, chứ không phải 104 lần. Vậy hãy nói "104 lần trong ethanol 85% ở 30 °C", đừng bao giờ nói "104 lần".

::: figure fig:ham-check-slope {fig=o3-07-check-read-a-slope width=1}
Ba đồ thị cho @chk:ham-slopes, vẽ như một mô hình.
:::

::: check chk:ham-slopes
1. Hãy đọc độ dốc của mỗi đường thẳng trong @fig:ham-check-slope. Trong phản ứng nào chỗ gần vòng nghèo electron đi?
2. Nguyên tử oxygen của một phenoxide tấn công iodoethane. Độ dốc là −0,99. Hãy giải thích cái dấu.
3. Người ta đo các acid trong alcohol có nước, và độ dốc theo σ là 1,25. Con số ấy nói gì về dung môi?
4. Một đường nằm ngang, $\rho = 0{,}0 \pm 0{,}1$. Hãy viết bằng lời hai cơ chế đều hợp với nó.
5. Một bài báo có $\rho = 2{,}5$ mà không cho sai số. Bạn hỏi tác giả hai điều gì?
:::
