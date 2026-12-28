---
title: Bài tập
source: content/Q1-quantum-chemistry/14-what-is-missing/exercises.md
source_hash: 4edecbec
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra giấy. Một hartree là 27,2114 eV. "Một định thức" luôn là định thức tốt nhất.

## Những bước đầu tiên

::: exercise exr:mis-rest-of-lithium {level=1 kind=computation}
Ba electron của một nguyên tử lithium lần lượt có giá 5,392; 75,640 và 122,454 eV [@kramida2024]. Một định thức với một bộ hàm lớn cho $-7{,}4327\ E_\mathrm{h}$.

- *(a)* Năng lượng đo được của cả nguyên tử là bao nhiêu, tính bằng $E_\mathrm{h}$?
- *(b)* Phần còn thiếu lớn bao nhiêu, tính bằng eV? Nó là bao nhiêu phần trăm của năng lượng toàn phần?
- *(c)* Helium thiếu 1,14 eV. Vì sao electron thứ ba thêm vào ít như thế?
- *(d)* Bạn đã dùng một năng lượng đo được, còn @def:mis-correlation-energy đòi năng lượng chính xác không có thuyết tương đối. Với lithium, năng lượng ấy là $-7{,}47806\ E_\mathrm{h}$ [@puchalski2006]. Chỗ khác nhau lớn bao nhiêu, tính bằng eV? Ở đây nó có quan trọng không?
:::

::: exercise exr:mis-dodge-or-decide {level=1 kind=context}
Né nhau hay phải quyết định? Với mỗi trường hợp, hãy nói kiểu thiếu nào là kiểu quan trọng, và nêu lí do trong một câu.

- *(a)* Một nguyên tử neon.
- *(b)* Một phân tử $\ce{N2}$ có hai hạt nhân cách nhau 400 pm.
- *(c)* Một phân tử methane đứng yên.
- *(d)* Một nguyên tử có hai electron ở một mức, và một mức trống chỉ cao hơn một chút.
- *(e)* Ethene bị xoay 90° quanh liên kết đôi của nó, đến mức hai orbital p không xen phủ nữa.
:::

::: exercise exr:mis-small-counts {level=1 kind=computation}
Một nửa số electron lên và một nửa xuống.

- *(a)* Có bao nhiêu định thức cho 2 electron trong 4 orbital, 4 trong 8, 6 trong 12, và 8 trong 16?
- *(b)* Từ mỗi trường hợp sang trường hợp tiếp theo, con số lớn lên bao nhiêu lần?
- *(c)* Hai trường hợp ở @fig:mis-ways-to-place chỉ có số orbital bằng số electron. Từ trường hợp này sang trường hợp kia, con số lớn lên bao nhiêu lần? Thừa số ấy lớn hơn hay nhỏ hơn các thừa số của bạn, và vì sao?
- *(d)* Bản thân thừa số có giữ nguyên không?
:::

::: exercise exr:mis-order-the-errors {level=1 kind=context views=true}
Bốn sự thay đổi:

- *A*: $\ce{HF -> H + F}$
- *B*: $\ce{C3H8 + CH4 -> 2 C2H6}$
- *C*: $\ce{H2 + F2 -> 2 HF}$
- *D*: một đầu của phân tử ethane xoay 60° so với đầu kia.

*(a)* Ở hai phía của mỗi sự thay đổi, hãy vẽ một vạch cho mỗi cặp electron ngoài. Đếm các vạch. *(b)* Xếp bốn sự thay đổi theo sai số mà một định thức mắc phải ở năng lượng của chúng, từ nhỏ nhất đến lớn nhất. *(c)* Với hai trường hợp nào thì bạn tin kết quả mà không cần nghĩ lại? Bây giờ hãy nhìn cách xếp của bạn từ phía bên kia: điều gì phải đúng thì A mới *không có* sai số?
:::

## Hai ý cùng một lúc

::: exercise exr:mis-h2-at-four {level=2 kind=computation}
*Trước khi tính:* ở 1,4 bohr, cấu hình thứ hai đã mang lại 0,56 eV. Bây giờ hai hạt nhân của $\ce{H2}$ cách nhau 4 bohr. Nó sẽ mang lại ít hơn, chừng ấy, hay nhiều hơn?

Trong bộ hàm nhỏ nhất, các con số ở khoảng cách này là $E_1 = -0{,}7611$; $E_2 = -0{,}5590$ và $K_{12} = 0{,}2651\ E_\mathrm{h}$.

- *(a)* Tính năng lượng của hàm trộn bằng @eq:mis-two-by-two.
- *(b)* Cấu hình thứ hai mang lại bao nhiêu, tính bằng eV?
- *(c)* Hai nguyên tử trong bộ này có $-0{,}9332\ E_\mathrm{h}$. Ở 4 bohr, phân tử có giữ được nhau không, theo một định thức và theo hai định thức?
- *(d)* $K_{12}$ chỉ lớn gấp rưỡi so với ở 1,4 bohr. Vì sao phần lợi lại lớn gấp gần chín lần?
:::

::: exercise exr:mis-three-shares {level=2 kind=computation}
Trong trạng thái thấp hơn của một bảng hai nhân hai, phần đóng góp của cấu hình thứ hai là
$$ w_2 = \frac12\Bigl(1 - \frac{d}{\sqrt{d^2 + K_{12}^2}}\Bigr), \qquad d = \frac{E_2 - E_1}{2} . $$

- *(a)* Hãy tính nó cho $\ce{H2}$ trong bộ hàm nhỏ nhất:

| $R$, bohr | $E_1$, $E_\mathrm{h}$ | $E_2$, $E_\mathrm{h}$ | $K_{12}$, $E_\mathrm{h}$ |
| --- | --- | --- | --- |
| 1,4 | −1,1167 | 0,4606 | 0,1813 |
| 4 | −0,7611 | −0,5590 | 0,2651 |
| 10 | −0,5960 | −0,5958 | 0,3373 |

- *(b)* Bạn được gì khi $d$ nhỏ hơn $K_{12}$ rất nhiều? Còn khi nó lớn hơn rất nhiều?
- *(c)* Ở 1,4 bohr, phần đóng góp là một phần trong 80. Vì sao nó vẫn hạ năng lượng xuống 0,56 eV?
:::

::: exercise exr:mis-row-of-ions {level=2 kind=data}
Các nguyên tử và ion có hai electron, tính với một bộ hàm lớn đã chỉnh cho từng hạt nhân:

| Ion | $Z$ | Một định thức, $E_\mathrm{h}$ | Tất cả các cấu hình, $E_\mathrm{h}$ |
| --- | --- | --- | --- |
| $\ce{H-}$ | 1 | −0,4879 | −0,5276 |
| $\ce{He}$ | 2 | −2,8616 | −2,9032 |
| $\ce{Li+}$ | 3 | −7,2363 | −7,2792 |
| $\ce{Be^2+}$ | 4 | −13,6110 | −13,6546 |
| $\ce{B^3+}$ | 5 | −21,9858 | −22,0298 |
| $\ce{C^4+}$ | 6 | −32,3606 | −32,4049 |

- *(a)* Tính phần còn thiếu của mỗi ion bằng eV. Nó thay đổi dọc theo dãy ra sao?
- *(b)* Năng lượng toàn phần thay đổi dọc theo dãy ra sao?
- *(c)* Hãy tìm một lí do. Trong một đám mây nhỏ đi $Z$ lần, các electron ở gần nhau hơn, nên lực đẩy lớn hơn. Còn cái gì khác cũng lớn hơn?
- *(d)* Năng lượng của $\ce{H}$ là $-0{,}5\ E_\mathrm{h}$. Một định thức nói gì về electron thứ hai của $\ce{H-}$, và sự thật là gì?
- *(e)* *Con số này không nói điều gì?* Phần còn thiếu gần như bằng nhau ở cả sáu. Bạn có kết luận được rằng một định thức tốt như nhau cho cả sáu không?
:::

::: exercise exr:mis-pair-of-beryllium {level=2 kind=data views=true}
Hai nguyên tử beryllium: mỗi nguyên tử có orbital 2s đã đầy, nên sẽ chẳng ai vẽ một liên kết giữa chúng. Trong mấy chục năm, các phép tính không thống nhất với nhau về phân tử này. Hơn một trăm phép tính đã được công bố trước khi phổ của nó được đo năm 2009, và với phép đo ấy thì câu chuyện ngã ngũ [@merritt2009]. Phân tử ấy có tồn tại.

::: figure fig:mis-problem-bond-of-a-metal-pair {fig=q1-14-problem-bond-of-a-metal-pair width=0.95}
Dành cho @exr:mis-pair-of-beryllium. Năng lượng của hai nguyên tử beryllium theo khoảng cách của chúng, với một định thức và với tất cả các cấu hình của bốn electron ngoài, bộ cc-pVTZ. Các chấm được tính ra, các đường nối chúng lại. Mức không là hai nguyên tử tách rời.
:::

- *(a)* Một định thức nói gì về liên kết?
- *(b)* Hãy đọc vị trí và độ sâu của điểm thấp nhất trên đường cong kia. So độ sâu ấy với liên kết của $\ce{H2}$, 4,75 eV.
- *(c)* Đường cong đầy đủ có một dạng lạ ở phía bên phải. Lạ ở chỗ nào?
- *(d)* Đếm các cặp ở hai phía. Theo quy tắc ở @sec:mis-does-not-cancel thì sai số phải nhỏ. Vì sao ở đây quy tắc không giúp được gì?
- *(e)* Hãy nhìn đồ thị một lần nữa. Giả sử có người chỉ đo được phần ngoài 400 pm. Người ấy có thể đoán ra giá trị sai nào cho độ sâu?
:::

::: exercise exr:mis-any-angle {level=2 kind=derivation}
Hai orbital $s$ và $p$ xoay đi một góc $\theta$:
$$ a = \cos\theta\ s + \sin\theta\ p, \qquad b = -\sin\theta\ s + \cos\theta\ p . $$

- *(a)* Chứng minh rằng $a$ và $b$ vuông góc với nhau và chuẩn hoá, khi $s$ và $p$ cũng thế.
- *(b)* Chứng minh rằng $a^2 + b^2 = s^2 + p^2$ ở mỗi điểm.
- *(c)* Chứng minh rằng với mọi góc, định thức của $a$ và $b$ bằng định thức của $s$ và $p$.
- *(d)* Bây giờ chỉ $s$ có một electron, còn $p$ trống. Trong các khẳng định trên, khẳng định nào vẫn đúng?
:::

::: exercise exr:mis-why-too-short {level=2 kind=context}
Trong bộ hàm nhỏ nhất, cấu hình thứ hai hạ năng lượng của $\ce{H2}$ xuống 0,0206 $E_\mathrm{h}$ ở 1,4 bohr và 0,0393 $E_\mathrm{h}$ ở 2 bohr.

- *(a)* Hãy phác một thung lũng, và bên dưới nó là một đường cong thứ hai đã hạ xuống theo cách ấy. Điểm thấp nhất mới nằm về phía nào của điểm cũ?
- *(b)* Độ cứng của liên kết thay đổi ra sao? Bạn nghĩ các dao động tính bằng một định thức sẽ sai về phía nào?
- *(c)* Hãy giải thích cho một người bạn, không dùng công thức, vì sao phần lợi lớn lên theo khoảng cách.
- *(d)* Một bộ hàm lớn hơn làm phần lớn các liên kết ngắn đi một chút. Một định thức làm chúng quá ngắn. Điều gì có thể xảy ra khi hai sai số gặp nhau, và vì sao điều đó nguy hiểm?
:::

## Ba sao

::: exercise exr:mis-one-half {level=3 kind=derivation}
Hai nguyên tử hydrogen ở xa nhau, nên A và B không xen phủ. Khi ấy $\psi_1 = (\mathrm{A} + \mathrm{B})/\sqrt2$ và $\psi_2 = (\mathrm{A} - \mathrm{B})/\sqrt2$.

- *(a)* Nhân ra $\psi_1(1)\psi_1(2)$ và $\psi_2(1)\psi_2(2)$. Những số hạng nào có cả hai electron ở cùng một hạt nhân?
- *(b)* Tìm cách ghép hai hàm ấy để các số hạng này biến mất. Hai phần đóng góp là bao nhiêu?
- *(c)* Tìm cách ghép còn lại. Nó mô tả cái gì, và năng lượng của nó cao hơn bao nhiêu? Một nguyên tử có hai electron thì có thêm lực đẩy $(11|11)$.
- *(d)* Dùng @eq:mis-k12, hãy chứng minh rằng ở đây $K_{12} = \tfrac12(11|11)$, và @eq:mis-two-by-two cho đúng các đáp số của bạn ở (b) và (c).
:::

::: exercise exr:mis-next-water {level=3 kind=estimation}
Từ một phân tử nước lên hai phân tử, trong bộ cc-pVDZ, số định thức tăng từ $1{,}8 \times 10^{9}$ lên $4{,}3 \times 10^{19}$.

- *(a)* Giả sử cứ hai năm thì máy tính tốt lên gấp đôi. Bạn phải đợi bao lâu để có phân tử thứ hai? Còn phân tử thứ ba?
- *(b)* Với $10^{15}$ định thức, bạn tính được bao nhiêu electron trong chừng ấy orbital? Hãy thử 20, 24 và 28.
- *(c)* Một máy tính lượng tử có thể giữ hàm sóng của nhiều electron theo cách khác: nó cần chừng một bit lượng tử cho mỗi orbital và mỗi chiều spin, và con số ấy tăng theo đường thẳng cùng với bộ hàm [@aspuruguzik2005]. Nó cần bao nhiêu cho một đến sáu phân tử nước? (@fig:mis-problem-quantum-computer)
- *(d)* Đường thẳng trong hình *không* nói điều gì? Hãy nêu hai điều bạn sẽ hỏi trước khi đặt mua một cái máy như thế.
:::

::: figure fig:mis-problem-quantum-computer {fig=q1-14-problem-quantum-computer width=0.95}
Dành cho @exr:mis-next-water. Một đến sáu phân tử nước trong bộ cc-pVDZ: số con số mà một máy tính thường phải lưu (thang bên trái, theo luỹ thừa của mười), và số bit lượng tử cho cùng hàm sóng ấy (thang bên phải, mỗi nấc 50).
:::

::: exercise exr:mis-two-far-molecules {level=3 kind=derivation}
Hai phân tử $\ce{H2}$ ở xa nhau, mỗi phân tử ở 1,4 bohr, trong bộ hàm nhỏ nhất. Hãy viết 1 cho "phân tử này có cặp của mình trong $\psi_1$" và 2 cho "trong $\psi_2$". Có bốn cấu hình: 11, 21, 12 và 22. Gọi $2d = E_2 - E_1 = 1{,}5773\ E_\mathrm{h}$ và $K_{12} = 0{,}1813\ E_\mathrm{h}$, và tính năng lượng từ mức của 11.

- *(a)* Phần lợi của một phân tử là bao nhiêu, và với hai phân tử thì nó phải là bao nhiêu?
- *(b)* Có người chỉ lấy 11, 21 và 12, vì "hai cặp cùng một lúc thì hiếm". Chứng minh rằng phần lợi là $\sqrt{d^2 + 2K_{12}^2} - d$, và tính nó. Mất đi bao nhiêu?
- *(c)* Làm như thế cho 100 phân tử, với $100\,K_{12}^2$. Còn lại bao nhiêu của phần lợi đúng?
- *(d)* Chứng minh rằng có thêm 22 thì kết quả đúng. Phần đóng góp của 22 là bao nhiêu, viết theo các phần đóng góp của một phân tử?
- *(e)* Bạn rút ra điều gì về một phương pháp thêm "mọi thay đổi của một cặp" vào một định thức, khi các phân tử lớn dần?
:::

::: exercise exr:mis-fit-the-rest {level=3 kind=data}
Phần còn thiếu của những nguyên tử đầu tiên, tính bằng chùm tương tác với một bộ hàm lớn:

| Nguyên tử | He | Li | Be | B | C | N | O | F | Ne |
| ---- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số electron | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Còn thiếu, eV | 1,15 | 1,23 | 2,58 | 3,30 | 4,14 | 5,06 | 6,79 | 8,69 | 10,68 |

- *(a)* Vẽ phần còn thiếu theo một nửa số electron.
- *(b)* Kẻ một đường thẳng từ gốc qua helium, và một đường qua neon. Những phần còn thiếu nào nằm ngoài hai đường ấy?
- *(c)* Từ boron đến nitrogen, các electron mới có cùng spin. Từ oxygen đến neon, mỗi electron mới tìm được bạn cặp. So các bước với nhau. Bạn thấy gì?
- *(d)* Hãy đặt ra một quy tắc của riêng bạn với *hai* con số: một cho mỗi cặp khác spin, và một cho điều gì đó khác. Thử nó với nước (10,2 eV) và với $\ce{N2}$ (15 eV).
- *(e)* Sai số của quy tắc của bạn lớn bao nhiêu khi đặt bên cạnh một liên kết? Một quy tắc như thế dùng được vào việc gì, và không dùng được vào việc gì?
:::

::: exercise exr:mis-card-for-a-museum {level=3 kind=context}
Một bảo tàng trưng bày một bức ảnh lớn của một orbital. Người ta nhờ bạn viết tấm biển đặt bên cạnh: nhiều nhất 80 từ, cho khách từ mười hai tuổi trở lên.

- *(a)* Hãy viết tấm biển. Nó phải đúng, và không được dùng các từ *hàm số*, *định thức* và *lượng tử*.
- *(b)* Đưa nó cho một người chưa đọc cuốn sách này. Hỏi người ấy orbital là gì. Viết câu trả lời ra.
- *(c)* Sửa tấm biển một lần. Từ nào đã gây rắc rối?
- *(d)* So tấm biển của bạn với tấm của chúng tôi trong phần lời giải. Hãy tìm một điểm yếu ở tấm của chúng tôi.
:::
