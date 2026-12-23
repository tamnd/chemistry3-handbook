---
title: Hai orbital
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/05-two-orbitals.md
source_hash: 72beb04e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử hydrogen gặp nhau thì thành một phân tử. Hai nguyên tử helium thì không, và vì thế helium là một chất khí gồm những nguyên tử đơn lẻ. Hai trường hợp chỉ khác nhau một electron ở mỗi nguyên tử. Vì sao điều đó lại quyết định tất cả? Câu trả lời nằm trong một ma trận có bốn con số, và ma trận này bạn đã giải hai lần rồi.

## Hai mức và một sự ghép {#sec:eig-levels}

Một *orbital* là một trạng thái của một electron, và nó có một năng lượng. Các nhà hoá học vẽ nó thành một vạch ngắn, vạch càng cao thì năng lượng càng cao. Hãy lấy hai nguyên tử ở xa nhau. Mỗi nguyên tử có một orbital, với năng lượng $E_1$ và $E_2$. Bây giờ cho chúng lại gần. Electron của nguyên tử thứ nhất chịu thêm lực của hạt nhân thứ hai, và orbital của nó ghép với orbital bên cạnh. Lại là sợi dây giữa hai con lắc. Tập Q1 cho thấy sự ghép mạnh đến mức nào. Tập ấy cũng cho thấy năng lượng của phân tử là các giá trị riêng của bảng này:
$$ \begin{pmatrix} E_1 & \beta \\ \beta & E_2 \end{pmatrix}. $$ {#eq:eig-level-matrix}
Ta nhận điều đó từ Tập Q1, còn ở đây ta làm phép tính.

Trên đường chéo là từng mức khi đứng một mình. Bên cạnh là sự ghép $\beta$, cũng là một năng lượng. (Trong hoá học người ta quen dùng chữ này, và nó không liên quan gì đến đường.) Nó âm nếu hai orbital có cùng dấu ở chỗ chúng gặp nhau. Một mũi tên $(c_1; c_2)$ là một hỗn hợp: chừng này orbital thứ nhất và chừng này orbital thứ hai.

::: derivation der:eig-levels (Hai mức đi đến đâu)
*Bước 1. Định thức.* Theo @eq:eig-determinant,
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ (E_1 - E)(E_2 - E) - \beta^2 = 0. $$

<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
*Bước 2. Đo từ điểm giữa.* Cho $\bar{E}$ là trung bình của hai mức và $d$ là một nửa khoảng cách giữa chúng, nên $E_1 = \bar{E} - d$ và $E_2 = \bar{E} + d$. Viết $x = E - \bar{E}$ cho khoảng cách từ mức mới đến điểm giữa. Khi đó
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ (-d - x)(d - x) - \beta^2 = x^2 - d^2 - \beta^2 = 0. $$

<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
*Bước 3. Lấy căn.* Vậy $x = \pm\sqrt{d^2 + \beta^2}$, và
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ E = \frac{E_1 + E_2}{2} \pm \sqrt{\left(\frac{E_1 - E_2}{2}\right)^2 + \beta^2}. $$ {#eq:eig-levels}
:::

Căn của một tổng hai bình phương thì bạn đã biết từ tam giác vuông. Trong @fig:eig-level-triangle, một nửa khoảng cách cũ và sự ghép là hai cạnh góc vuông. Cạnh huyền là một nửa khoảng cách mới. Từ hình này, bạn đọc được hai điều mà không cần con số nào. Cạnh huyền dài hơn mỗi cạnh kia, nên *sự ghép đẩy hai mức ra xa nhau*. Nó không bao giờ đưa chúng lại gần. Và cả hai rời điểm giữa một quãng như nhau, một mức lên và một mức xuống, nên trung bình giữ nguyên. (Ma trận đã biết điều đó: tổng của đường chéo là tổng của các giá trị riêng.)

::: lean der:eig-levels
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng hai năng lượng trong @eq:eig-levels là nghiệm của phương trình của định thức, và không có nghiệm thứ ba. Với mọi sự ghép khác không, nó cũng đã kiểm tra rằng mức mới thấp hơn nằm dưới cả hai mức cũ, còn mức mới cao hơn nằm trên cả hai. Việc hai orbital cho cái bảng trong @eq:eig-level-matrix được đưa vào như giả thiết. Phần ấy là vật lí, và Tập Q1 nói lí do.
:::

::: figure fig:eig-level-triangle {fig=f1-09-level-triangle width=0.9}
Pythagoras cho hai mức năng lượng. Một nửa khoảng cách cũ và sự ghép là hai cạnh góc vuông, còn một nửa khoảng cách mới là cạnh huyền. Hai mức bên phải có cùng điểm giữa với hai mức bên trái.
:::

::: pitfall pit:eig-mixing (Trộn không phải là san bằng)
Nước nóng và nước lạnh đổ chung vào nhau thì thành nước ấm. Nên bạn có thể nghĩ rằng hai mức trộn với nhau thì tiến lại gần nhau. Thực ra thì ngược lại. Mức thấp đi xuống, và mức cao đi lên. Từ *hỗn hợp* nói về các orbital, còn các năng lượng thì bị đẩy ra xa nhau.
:::

## Hai bên bằng nhau {#sec:eig-equal}

Hai nguyên tử hydrogen có hai orbital bằng nhau, nên $E_1 = E_2 = E_0$ và khoảng cách bằng không. Khi ấy các mức mới là $E_0 + \beta$ và $E_0 - \beta$. Ma trận lại có dạng của @ex:eig-two, và các hỗn hợp là (1; 1) và (1; −1). Vì $\beta$ âm nên *tổng* là mức thấp hơn. Ở đây ta bỏ qua việc hai orbital chồng lên nhau. Tập Q1 sẽ đưa điều đó vào.

Bây giờ hãy xếp các electron vào. Mỗi mức có chỗ cho hai electron. Trong @fig:eig-two-levels, hai electron của hydrogen đều vào mức thấp, và năng lượng của cả cặp giảm $2|\beta|$. Helium mang đến bốn electron. Hai electron đi xuống $|\beta|$, còn hai electron kia phải đi lên $|\beta|$. Tổng vẫn như trước, năng lượng không giảm chút nào, và không có gì giữ hai nguyên tử lại với nhau. Vậy điều khác nhau không phải là helium ghép yếu hơn. Nó hạ được bao nhiêu ở mức dưới thì lại tăng bấy nhiêu ở mức trên.

::: figure fig:eig-two-levels {fig=f1-09-two-levels width=1}
Cùng một sự tách mức, với hai electron và với bốn electron. Hai vạch ở ngoài là orbital của từng nguyên tử đơn lẻ, còn các vạch ở giữa là các mức của cặp.
:::

Hai hỗn hợp ấy trông ra sao? Với tổng, sóng của hai orbital có cùng dấu ở giữa hai nguyên tử và cộng lại. Ta hay gặp electron ở đó, gần cả hai hạt nhân. Với hiệu, chúng triệt tiêu, và giữa hai nguyên tử có một mặt phẳng mà electron không bao giờ có mặt. @fig:eig-orbitals-drawn vẽ cả hai cho ethene, nơi hai orbital đứng cạnh nhau.

::: figure fig:eig-orbitals-drawn {fig=f1-09-orbitals-drawn width=1}
Hai hỗn hợp trong ethene, vẽ bằng các dấu ở phía trên và phía dưới hai nguyên tử carbon. Quả cầu màu lục là dấu cộng, quả cầu trắng là dấu trừ. Các quả cầu chỉ là dấu, không phải hình dạng thật của orbital.
:::

Cùng chiều hay ngược chiều, tổng hay hiệu: @fig:eig-twins đặt hai con lắc và hai orbital cạnh cùng một ma trận. Ma trận không phân biệt được chúng. Bạn học được điều gì về bên này thì cũng biết điều ấy về bên kia, miễn là bạn nói rõ giá trị riêng nghĩa là gì.

::: figure fig:eig-twins {fig=f1-09-twins width=1}
Một ma trận cho hai chuyện. Với hai con lắc, giá trị riêng là bình phương của một tần số, còn với hai orbital, nó là một năng lượng.
:::

## Hai bên không bằng nhau {#sec:eig-unequal}

Giữa carbon và oxygen thì mọi chuyện khác. Oxygen giữ electron của mình chặt hơn, nên orbital của nó thấp hơn. Trong một cặp như thế, ai được phần nào?

::: example ex:eig-unequal (Khoảng cách gấp ba lần sự ghép)
Hãy đếm năng lượng theo đơn vị là sự ghép, và bắt đầu từ mức thấp. Khi ấy các hàng là (0; −1) và (−1; 3).

*Các mức.* Điểm giữa là 1,5 và một nửa khoảng cách là 1,5. Căn là $\sqrt{1{,}5^2 + 1^2} = 1{,}803$, nên các mức mới là −0,303 và 3,303. Kiểm tra: tổng là 3, như trên đường chéo, và tích là −1,00, bằng định thức 0 − 1.

*Hỗn hợp ở mức thấp.* Hàng thứ nhất nói $-c_2 = -0{,}303\,c_1$. Vậy mũi tên là (1; 0,303).

*Các phần.* Khả năng gặp electron ở một nguyên tử tỉ lệ với *bình phương* con số của nguyên tử ấy (Tập Q1). Các bình phương là 1 và 0,0917, và tổng của chúng là 1,0917. Vậy phần của orbital thấp là 0,916 và phần của orbital cao là 0,084.

*Hỗn hợp ở mức cao* là (−0,303; 1), và nó có cùng những phần ấy nhưng đổi chỗ cho nhau.
:::

Mức thấp chỉ đi xuống 0,303, trong khi với hai bên bằng nhau nó đi xuống trọn 1. Và hỗn hợp ở mức thấp gồm phần lớn là orbital thấp. @fig:eig-mixture-shares cho các phần ứng với bốn khoảng cách. Hai mức càng xa nhau thì càng ít liên quan đến nhau. Khi nhìn một phân tử lớn, nhà hoá học luôn dùng điều này, và chỉ nối các mức có độ cao gần bằng nhau.

::: figure fig:eig-mixture-shares {fig=f1-09-mixture-shares width=1}
Phần của hai orbital trong hỗn hợp ở mức thấp, với bốn khoảng cách giữa hai mức. Khoảng cách tính theo đơn vị là sự ghép. Với hỗn hợp ở mức cao, hai màu đổi chỗ cho nhau.
:::

Hãy đọc điều này cho carbon và oxygen. Hai electron của liên kết ở trong hỗn hợp thấp, và phần lớn hỗn hợp ấy thuộc về oxygen. Vậy oxygen mang dấu trừ và carbon mang dấu cộng. Đó là lưỡng cực nhỏ mà ta đã cần đến ở @sec:eig-infrared. Hỗn hợp cao thì còn trống, và nó thuộc phần lớn về carbon. Khi có một chất đến gần và mang theo electron của mình, nó tìm thấy chỗ trống ở đó. Nhiều phần hoá học của Tập O1 bắt đầu từ nguyên tử carbon này.

@fig:eig-unequal-levels cho khoảng cách thay đổi. Hai mức tiến lại gần nhau, và ở chỗ bạn tưởng chúng sẽ gặp nhau thì chúng rẽ ra. Trên đường đi, chúng đổi tính chất: ở bên trái là orbital thứ nhất thì sang bên phải là orbital thứ hai.

::: figure fig:eig-unequal-levels {fig=f1-09-unequal-levels width=1 interactive=two-levels}
Hai mức theo khoảng cách giữa chúng. Các đường nét đứt là hai mức khi không có sự ghép, và chúng cắt nhau. Khi có sự ghép thì chúng không cắt nhau. Gần giữa hình, mỗi hỗn hợp có hai nửa bằng nhau, còn ở xa hai bên thì mỗi mức thuộc về một orbital.
:::

## Hai vạch chung một chuyển động {#sec:eig-fermi}

Còn một lời hứa chưa thực hiện. Carbon dioxide không có vạch nào ở 1333 cm⁻¹, và ánh sáng tán xạ bởi nó cho hai vạch, ở 1285 và 1388. Bảng số liệu nói rằng dao động kéo dãn đối xứng ghép với một bậc đôi của dao động uốn [@nistco2vib2026]. Số sóng là một năng lượng chia cho $hc$. Vậy đây là một cặp mức, và lần này ta biết *kết quả*: hai vạch ở giữa @fig:eig-fermi-pair. Ta có thể đi ngược lại để tìm cái bảng không?

::: example ex:eig-fermi (Từ các vạch trở lại sự ghép)
Các mức đo được là 1285,40 và 1388,15 cm⁻¹, và với riêng dao động kéo dãn, nguồn cho 1333 cm⁻¹.

*Mức kia.* Tổng giữ nguyên. Vậy bậc đôi của dao động uốn, khi đứng riêng, ở 1285,40 + 1388,15 − 1333 = 1341 cm⁻¹, đã làm tròn. Hai lần số sóng của dao động uốn, 667 cm⁻¹, là 1334 cm⁻¹. Thế là đủ gần để tin câu chuyện này.

*Sự ghép.* Một nửa khoảng cách mới là 51,375 cm⁻¹, và một nửa khoảng cách cũ là 3,775 cm⁻¹. Trong tam giác của @fig:eig-level-triangle, ta tìm cạnh góc vuông thứ hai:
<!-- chb:allow U003 the coupling is an energy here, and x and d are energies too, not lengths -->
$$ |\beta| = \sqrt{\qty{51.375}{}^2 - \qty{3.775}{}^2}\ \mathrm{cm^{-1}} = \qty{51.2}{cm^{-1}}. $$

*Các phần.* Một nửa khoảng cách là 3,8 so với 51,4 thì cho hai phần 0,54 và 0,46.

*Chắc đến mức nào?* Nguồn cho con số 1333 với độ không đảm bảo từ 3 đến 6 cm⁻¹. Vậy hai mức cũng có thể cao bằng nhau, hoặc đổi thứ tự. Sự ghép gần như không nhận ra điều đó, vì một nửa khoảng cách cũ là cạnh ngắn của tam giác. Nó vẫn nằm giữa 50 và 52 cm⁻¹. Các phần nằm trong khoảng từ 0,4 đến 0,6.
:::

Vậy sự ghép không lớn, khoảng 4 phần trăm của các mức. Nhưng hai mức tình cờ gần bằng nhau, và khi ấy một sự ghép yếu cũng đủ để trộn chúng nửa này nửa kia. Trong hai vạch, vạch nào là dao động kéo dãn? Không vạch nào, hoặc cả hai. Cũng như khi hỏi trong hai con lắc, con nào là con nhanh. (Một cặp như thế gọi là [cộng hưởng Fermi]{.idx}.)

::: figure fig:eig-fermi-pair {fig=f1-09-fermi-pair width=0.9}
Cặp mức trong carbon dioxide. Ở ngoài là hai chuyển động khi không có sự ghép, cách nhau khoảng 8 cm⁻¹. Ở giữa là hai vạch đo được, cách nhau 102,75 cm⁻¹.
:::

::: check chk:eig-levels
1. Phân tử H₂⁺ có một electron, và He₂⁺ có ba. Năng lượng của mỗi phân tử giảm bao nhiêu, tính theo đơn vị $|\beta|$? Bạn đoán có liên kết không?
2. Hai mức ở 0 và 4, và sự ghép là −1,5. Hãy tìm các mức mới, rồi thử chúng bằng tổng và tích.
3. Tìm các phần trong hỗn hợp ở mức thấp của câu 2.
4. Có người đo được hai mức cách nhau 3,0. Sự ghép của chúng lớn nhất có thể là bao nhiêu? Trong trường hợp ấy, bạn biết gì về hai orbital ban đầu?
5. Một người bạn nói: "Tạo liên kết thì năng lượng giảm, vậy trung bình của hai mức đi xuống." Ma trận nói gì? Phần năng lượng giảm đi từ đâu mà có?
:::

Hãy nhìn lại các ma trận của chương này. Hai con lắc, hai liên kết của $\ce{CO2}$ và hai orbital đều có cùng một con số ở hai chỗ bên cạnh đường chéo. Thứ nhất làm gì với thứ hai thì thứ hai làm đúng như thế với thứ nhất. Chuỗi phản ứng không có điều này. Điều này có đáng giá gì không?
