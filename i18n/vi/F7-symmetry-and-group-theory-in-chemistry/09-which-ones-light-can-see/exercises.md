---
title: Bài tập
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/exercises.md
source_hash: 363c063b
translator: agent:vi-2026-12
reviewed_by: ""
---

Các hàng của ánh sáng hồng ngoại và của ánh sáng Raman nằm trong bảng ở @sec:see-table. Ở $\mathrm{C_{2v}}$, các hàng là $\mathrm{A_1}$ (1; 1; 1; 1), $\mathrm{A_2}$ (1; 1; −1; −1), $\mathrm{B_1}$ (1; −1; 1; −1) và $\mathrm{B_2}$ (1; −1; −1; 1), theo thứ tự $E$, $C_2$, $\sigma(xz)$, $\sigma(yz)$. Mọi bài đều làm trên giấy.

## Những bước đầu tiên

::: exercise exr:see-four-gases {level=1 kind=context}
Một máy quay dùng ánh sáng hồng ngoại đi tìm chất khí rò ra từ một đường ống. Nó chỉ nhìn thấy chất khí nào lấy ánh sáng hồng ngoại. (Hydrogen chloride và carbon monoxide là chất độc. Đó là một lí do để người ta tìm chỗ rò bằng máy quay, từ xa.)

(a) Trong ống có thể là oxygen $\ce{O2}$, hydrogen chloride $\ce{HCl}$, dinitrogen oxide $\ce{N2O}$ hoặc carbon monoxide $\ce{CO}$. Máy quay mù với chất nào?

(b) Trong $\ce{N2O}$, ba nguyên tử đứng trên một đường thẳng theo thứ tự N, N, O. Phân tử có tâm không? Bạn dự đoán có bao nhiêu dải hồng ngoại?

(c) Có người muốn một máy quay thấy được oxygen, và hỏi mua một cái nhạy hơn. Bạn nói gì?
:::

::: exercise exr:see-rows-by-moves {level=1 kind=computation}
Trong bảng ở @sec:see-table, các hàng của $x$, $y$ và $z$ ở $\mathrm{D_{3h}}$ là $\mathrm{E'}$ và $\mathrm{A_2''}$. Hãy tự tìm ra chúng. Trục bậc 3 là $z$. Lấy mỗi lớp một phép: $E$, phép quay $C_3$ quanh $z$, phép nửa vòng $C_2$ quanh $x$, gương $\sigma_\mathrm{h}$ trong mặt phẳng $xy$, $S_3$, và gương $\sigma_\mathrm{v}$ trong mặt phẳng $xz$.

(a) Mỗi phép làm gì với $z$? Viết ra sáu đặc biểu.

(b) Mỗi phép làm gì với cặp $x$, $y$? Viết ra sáu đặc biểu của cặp.

(c) Nhân hai dãy số theo từng cột. Đó là hàng của cặp $xz$, $yz$. Trong bảng, nó nằm ở cột hồng ngoại hay ở cột Raman?
:::

::: exercise exr:see-rectangle {level=1 kind=computation views=true}
Một tấm phẳng chạy từ $-a$ đến $a$ theo $x$ và từ $-b$ đến $b$ theo $y$. Trên đó có kiểu $x^2 - y^2$.

(a) Lấy tấm vuông, $a = b = 1$. Vẽ kiểu này như khi nhìn từ trên xuống, với một dấu cộng hoặc một dấu trừ trong từng vùng. Rồi vẽ nó như khi nhìn từ bên cạnh, dọc theo $y$: độ cao của kiểu trên đường $y = 0$.

(b) Phép nào của hình vuông tìm ra các bạn ghép đôi? Hình chữ nhật có $a = 2$, $b = 1$ có phép ấy không?

(c) Tính tích phân trên cả tấm với $a$ và $b$ bất kì. Khi nào nó bằng 0?

(d) Với hình chữ nhật, tích phân của $xy$ có bằng 0 không? Hãy nêu phép ấy.
:::

::: exercise exr:see-three-factors {level=1 kind=computation}
Mỗi dòng có trạng thái đầu, cú đẩy và trạng thái cuối, cho một phân tử có nhóm $\mathrm{C_{2v}}$. Trong nhóm này, $z$ là $\mathrm{A_1}$, $x$ là $\mathrm{B_1}$ và $y$ là $\mathrm{B_2}$.

| | Đầu | Đẩy | Cuối |
| --- | --- | --- | --- |
| 1 | $\mathrm{A_1}$ | $z$ | $\mathrm{A_1}$ |
| 2 | $\mathrm{A_1}$ | $x$ | $\mathrm{B_2}$ |
| 3 | $\mathrm{B_2}$ | $y$ | $\mathrm{A_1}$ |
| 4 | $\mathrm{B_1}$ | $y$ | $\mathrm{A_2}$ |
| 5 | $\mathrm{A_2}$ | $z$ | $\mathrm{B_1}$ |

: Năm bước mà ánh sáng có thể gây ra.

(a) Trong năm tích phân, những tích phân nào phải bằng 0?

(b) Một phân tử bắt đầu ở hàng $\mathrm{A_2}$. Với ánh sáng dọc theo $x$, theo $y$ và theo $z$, nó đến được hàng nào?

(c) Từ hàng đầu $\mathrm{A_2}$, có hàng nào mà không ánh sáng nào đưa đến được không?
:::

::: exercise exr:see-bf3-or-ammonia {level=1 kind=data}
Một chất khí chưa biết có phân tử dạng $\ce{XY3}$. Các dải hồng ngoại của nó nằm ở 344, 487, 860 và 892 cm⁻¹. Chất lỏng của nó cho các vạch Raman ở 486, 840 và 890 cm⁻¹ [@shimanouchi1972].

(a) Nếu phân tử phẳng như $\ce{BF3}$, với $\mathrm{A_1'} + \mathrm{A_2''} + 2\mathrm{E'}$, thì nó có nhiều nhất bao nhiêu dải hồng ngoại? Nếu nó là hình chóp như ammonia, với $2\mathrm{A_1} + 2\mathrm{E}$, thì bao nhiêu?

(b) Hình dạng nào bị bác bỏ? Quan sát nào bác bỏ nó?

(c) Trong ánh sáng Raman thiếu một vạch. Điều đó có chống lại hình chóp không?

(d) Một chất khí $\ce{XY3}$ khác cho ba dải hồng ngoại. Nó có phẳng không?
:::

## Cần nghĩ thêm

::: exercise exr:see-xef4 {level=2 kind=data}
Xenon tetrafluoride, $\ce{XeF4}$, là một hình vuông phẳng, có nhóm $\mathrm{D_{4h}}$. Chín dao động của nó là $\mathrm{A_{1g}} + \mathrm{B_{1g}} + \mathrm{B_{2g}} + \mathrm{A_{2u}} + \mathrm{B_{2u}} + 2\mathrm{E_u}$. Một cơ sở dữ liệu cho chúng các chỗ sau: 554, 524 và 218 cm⁻¹ cho các hàng có chữ g; 291, 586 và 161 cho $\mathrm{A_{2u}}$ và hai hàng $\mathrm{E_u}$; và 216 cho $\mathrm{B_{2u}}$ [@cccbdbfundamentals2022].

(a) Bạn dự đoán có bao nhiêu dải trong vùng hồng ngoại, trong ánh sáng Raman, ở cả hai, và không ở đâu? Đó là những số sóng nào?

(b) Giả sử phân tử là một hình chóp thấp có đáy vuông và nguyên tử xenon ở đỉnh. Khi đó nó có nhóm $\mathrm{C_{4v}}$ và các dao động $2\mathrm{A_1} + 2\mathrm{B_1} + \mathrm{B_2} + 2\mathrm{E}$. Hãy cho bốn con số như trên.

(c) Giả sử nó là một tứ diện như methane. Hãy cho bốn con số ấy lần nữa.

(d) Bạn có phổ hồng ngoại và phổ Raman của chất khí, và chúng khớp với câu trả lời của bạn ở (a). Trong hai hình dạng kia, phép đếm bác bỏ được hình dạng nào mà không cần một số sóng nào, và hình dạng nào chỉ trở nên khó tin?
:::

::: exercise exr:see-dichloroethene {level=2 kind=data}
Hãy trở lại với hai chất ở @fig:see-centre-check. Cả hai đều là $\ce{C2H2Cl2}$, có liên kết đôi giữa hai nguyên tử carbon và một nguyên tử chlorine trên mỗi nguyên tử carbon. *Trans* có nhóm $\mathrm{C_{2h}}$ và các dao động $5\mathrm{A_g} + \mathrm{B_g} + 2\mathrm{A_u} + 4\mathrm{B_u}$. *Cis* có $\mathrm{C_{2v}}$ và $5\mathrm{A_1} + 2\mathrm{A_2} + \mathrm{B_1} + 4\mathrm{B_2}$.

(a) Hãy kiểm tra rằng cả hai có đúng số dao động.

(b) Mỗi chất có thể cho thấy nhiều nhất bao nhiêu chỗ trong vùng hồng ngoại, trong ánh sáng Raman, và ở cả hai?

(c) Đếm các chỗ của A và của B trong hình. Phân tử nào đã cho thấy tất cả những gì nó được phép cho thấy?

(d) Có một dạng thứ ba, với cả hai nguyên tử chlorine trên *cùng một* nguyên tử carbon. Nó có nhóm $\mathrm{C_{2v}}$ và $5\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 4\mathrm{B_2}$. Bạn có phân biệt được nó với dạng cis bằng cách đếm không?
:::

::: exercise exr:see-fac-mer {level=2 kind=computation}
Trong $\ce{M(CO)3L3}$, ba phân tử carbon monoxide ngồi ở ba trong sáu góc quanh kim loại M. Ở dạng *fac*, hai phân tử nào trong ba cũng cạnh nhau, và nhóm là $\mathrm{C_{3v}}$. Ở dạng *mer*, hai phân tử đứng đối diện nhau, phân tử thứ ba đứng giữa chúng, và nhóm là $\mathrm{C_{2v}}$.

(a) Đặt một mũi tên lên mỗi liên kết của carbon monoxide. Với fac, có bao nhiêu mũi tên ở lại với $E$, $C_3$ và $\sigma_\mathrm{v}$? Hãy tách ba đặc biểu ấy ra từng phần. (Các hàng của $\mathrm{C_{3v}}$ là $\mathrm{A_1}$: 1; 1; 1; $\mathrm{A_2}$: 1; 1; −1; $\mathrm{E}$: 2; −1; 0. Các lớp có 1, 2 và 3 phép.)

(b) Làm như thế với mer. Liên kết thứ ba nằm trên trục $z$, và hai liên kết kia nằm dọc theo $y$.

(c) Bạn dự đoán mỗi dạng có bao nhiêu dải hồng ngoại?

(d) Một phổ có hai dải. Hãy viết câu mà bạn sẽ ghi vào sổ.
:::

::: exercise exr:see-ten-kilometres {level=2 kind=estimation}
Ánh sáng nhiệt đi thẳng lên từ mặt đất. Nó gặp bao nhiêu carbon dioxide?

(a) Một mét khối không khí gần mặt đất có khoảng $2{,}5 \times 10^{25}$ phân tử. Trong một triệu phân tử không khí khô có 425 phân tử carbon dioxide. Một cột cao 10 km đứng trên một mét vuông có bao nhiêu phân tử carbon dioxide, nếu ở đâu không khí cũng đặc như ở mặt đất?

(b) Hãy hình dung tất cả chỗ carbon dioxide ấy thành một lớp riêng, trong mỗi mét khối có cùng số phân tử như không khí ở mặt đất. Lớp ấy dày bao nhiêu?

(c) So với không khí thật, kết quả của bạn ở (b) quá lớn hay quá nhỏ?

(d) Làm như ở (b) cho nitơ, chất chiếm 78 % không khí. Vì sao một lớp dày như thế lại không có nghĩa gì với ánh sáng?
:::

::: exercise exr:see-overtone-of-a-pair {level=2 kind=derivation}
Ammonia có nhóm $\mathrm{C_{3v}}$, với các hàng ở @exr:see-fac-mer. Hai dao động của nó làm thành một cặp của hàng $\mathrm{E}$. Gọi lượng của hai kiểu là $q_1$ và $q_2$. Với một phép, chúng trộn với nhau như $x$ và $y$.

(a) Nhân các đặc biểu của $\mathrm{E}$ với chính chúng, rồi tách tích ấy ra từng phần. Trong đó có hàng thứ nhất không? Mấy lần?

(b) Dùng phép quay một góc $\theta$, $q_1' = q_1\cos\theta - q_2\sin\theta$ và $q_2' = q_1\sin\theta + q_2\cos\theta$, để chỉ ra rằng $q_1^2 + q_2^2$ không thay đổi. Phép gương $q_1' = q_1$, $q_2' = -q_2$ làm gì với nó?

(c) Một bước đôi của cặp này có lấy được ánh sáng hồng ngoại không?

(d) Hãy chỉ ra rằng với *bất kì* hàng nào có các đặc biểu $\chi(R)$ là số nguyên hay số thập phân, tích của hàng với chính nó có chứa hàng thứ nhất. Chỉ dùng điều này: một tổng các bình phương thì khác 0.
:::

::: exercise exr:see-ethene-two-lights {level=2 kind=data views=true}
Ethene, $\ce{C2H4}$, phẳng và có tâm. Các chỗ của những dải của nó nằm trong hình [@shimanouchi1972].

::: figure fig:see-ethene {fig=f7-09-problem-ethene-two-lights width=1}
Ethene: phía trên là các chỗ trong vùng hồng ngoại, phía dưới là các chỗ trong ánh sáng Raman, và phân tử nhìn từ hai phía.
:::

(a) Ethene có bao nhiêu dao động? Bạn thấy bao nhiêu chỗ? Bạn nói gì về dao động còn thiếu?

(b) Hai trong các chỗ Raman nằm cách một chỗ hồng ngoại chưa đến 10 cm⁻¹. Có người nói: "Vậy là ethene không có tâm." Hãy tìm hai lí do vì sao câu này không thuyết phục.

(c) Dao động còn thiếu là một kiểu xoắn: hai nguyên tử hydrogen ở một đầu quay về một phía quanh đường C-C, còn hai nguyên tử ở đầu kia quay về phía ngược lại. Hãy vẽ nó hai lần: nhìn dọc theo đường C-C, đầu gần ở phía trước; và nhìn từ trên xuống phân tử phẳng. Dùng dấu chấm cho "về phía tôi" và dấu nhân cho "ra xa tôi".

(d) Trên hình thứ hai của bạn, hãy làm phép nghịch đảo. Kiểu xoắn thuộc hàng có chữ g hay chữ u? Vì sao dù vậy nó vẫn không lấy được ánh sáng hồng ngoại? Hãy dùng phép nửa vòng quanh đường C-C, và gọi đường ấy là $z$.
:::

::: exercise exr:see-which-statement {level=2 kind=context}
Trong các câu sau, những câu nào đúng? Hãy sửa các câu sai với càng ít chữ mới càng tốt.

(a) "Dao động kéo dãn đối xứng của một phân tử không bao giờ hiện ra trong vùng hồng ngoại."

(b) "Trong một phân tử có tâm, dao động nào cũng hiện ra ở một trong hai loại ánh sáng."

(c) "Mọi dao động của nước đều được phép ở cả hai loại ánh sáng, vì trong $\mathrm{C_{2v}}$ các hàng của $x$, $y$ và $z$ đều có trong số các hàng của các bình phương và các tích, và nước không có dao động nào thuộc hàng $\mathrm{A_2}$."

(d) "Tôi không thấy dải nào ở 700 cm⁻¹, nên phân tử không có dao động nào ở đó."

(e) "Hai dải mạnh như nhau trong vùng hồng ngoại thì thuộc cùng một hàng."
:::

## Khó hơn

::: exercise exr:see-benzene-silent {level=3 kind=data}
Benzene có nhóm $\mathrm{D_{6h}}$ và các dao động
$$ 2\mathrm{A_{1g}} + \mathrm{A_{2g}} + 2\mathrm{B_{2g}} + \mathrm{E_{1g}} + 4\mathrm{E_{2g}} + \mathrm{A_{2u}} + 2\mathrm{B_{1u}} + 2\mathrm{B_{2u}} + 3\mathrm{E_{1u}} + 2\mathrm{E_{2u}} . $$
Trong nhóm này, $z$ là $\mathrm{A_{2u}}$, còn $x$, $y$ là $\mathrm{E_{1u}}$. Các bình phương và các tích là $\mathrm{A_{1g}}$, $\mathrm{E_{1g}}$ và $\mathrm{E_{2g}}$.

(a) Đó là bao nhiêu dao động, và ở bao nhiêu chỗ?

(b) Bao nhiêu chỗ có thể hiện ra trong vùng hồng ngoại, bao nhiêu trong ánh sáng Raman, bao nhiêu ở cả hai, và bao nhiêu chỗ im lặng?

(c) Hãy nghĩ ra hai cách để thấy một dao động im lặng của benzene bằng một trong hai loại ánh sáng.

(d) Có người thay một nguyên tử hydrogen của benzene bằng nguyên tử hydrogen nặng, deuterium. Các lò xo vẫn như cũ. Còn lại những phép nào? Trong nhóm mới $\mathrm{C_{2v}}$, với trục đi qua góc đã thay, 30 dao động là $11\mathrm{A_1} + 3\mathrm{A_2} + 6\mathrm{B_1} + 10\mathrm{B_2}$. Bây giờ có bao nhiêu dao động lấy được ánh sáng hồng ngoại? Bạn có dự đoán sẽ thấy 27 dải mạnh không?
:::

::: exercise exr:see-same-count {level=3 kind=computation}
Một hợp chất $\ce{MA2B2}$ có thể là tứ diện, hoặc phẳng với hai nguyên tử A cạnh nhau (cis), hoặc phẳng với hai nguyên tử A đối diện nhau (trans). Các dao động là:

| Hình dạng | Nhóm | Các dao động |
| ---------------- | ------ | ---------------- |
| tứ diện | $\mathrm{C_{2v}}$ | $4\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 2\mathrm{B_2}$ |
| phẳng, cis | $\mathrm{C_{2v}}$ | $4\mathrm{A_1} + \mathrm{A_2} + \mathrm{B_1} + 3\mathrm{B_2}$ |
| phẳng, trans | $\mathrm{D_{2h}}$ | $2\mathrm{A_g} + \mathrm{B_{1g}} + 2\mathrm{B_{1u}} + 2\mathrm{B_{2u}} + 2\mathrm{B_{3u}}$ |

: Ba hình dạng của một công thức.

(a) Mỗi hình dạng cho phép bao nhiêu dải hồng ngoại, bao nhiêu vạch Raman và bao nhiêu chỗ chung?

(b) Hai hình dạng nào mà phép đếm không bao giờ phân biệt được? Chỉ đếm các dao động kéo dãn của liên kết M-A thì có giúp được không?

(c) Hãy nghĩ ra một cách phân biệt hai hình dạng ấy mà không dính dáng gì đến ánh sáng. Có thể có bao nhiêu chất $\ce{MA2B2}$ *khác nhau* nếu hình dạng là tứ diện, và bao nhiêu nếu nó phẳng?
:::

::: exercise exr:see-atom-at-the-centre {level=3 kind=derivation}
Một nguyên tử ngồi đúng ở tâm của phân tử, như carbon trong carbon dioxide.

(a) Gọi mũi tên của nguyên tử này trong một dao động nào đó là $\mathbf{u}$. Phép nghịch đảo biến mũi tên ấy thành gì, và nguyên tử đi đâu? Hãy chỉ ra rằng $\mathbf{u} = 0$ trong mọi dao động thuộc hàng có chữ g.

(b) Vậy trong những dao động hiện ra dưới ánh sáng Raman, có dao động nào mà nguyên tử ở tâm chuyển động không?

(c) Có người thay nguyên tử carbon thường của carbon dioxide, có số khối 12, bằng nguyên tử nặng hơn, 13. Các lò xo vẫn như cũ. Trong ba chỗ của phân tử, chỗ nào phải giữ nguyên và những chỗ nào sẽ thấp xuống? Rồi so sánh với bảng [@shimanouchi1972].

| Dao động | Hàng | Với carbon-12 | Với carbon-13 |
| ---------------------- | ------ | ---- | ---- |
| cả hai liên kết dài ra | g | 1333 | 1334 |
| uốn | u | 667 | 649 |
| một dài ra, một ngắn lại | u | 2349 | 2283 |

: Carbon dioxide với hai loại carbon, tính bằng cm⁻¹.

(d) Trong sulfur hexafluoride, ba mũi tên của nguyên tử sulfur, theo $x$, $y$ và $z$, có hàng $\mathrm{T_{1u}}$. Nguyên tử sulfur chuyển động ở mấy trong sáu chỗ của phân tử? Nói "hàng có chữ u" thì đã đủ chưa?
:::
