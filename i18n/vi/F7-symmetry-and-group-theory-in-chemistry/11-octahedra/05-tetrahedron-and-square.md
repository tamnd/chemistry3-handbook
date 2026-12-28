---
title: Bốn đỉnh
source: content/F7-symmetry-and-group-theory-in-chemistry/11-octahedra/05-tetrahedron-and-square.md
source_hash: d506e0f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Không phải phức chất nào cũng có sáu phối tử. Bốn phối tử có thể đứng ở các đỉnh của một hình tứ diện, hoặc ở các đỉnh của một hình vuông phẳng. Dụng cụ vẫn thế, nhưng kết quả thì khác.

## Hình tứ diện trong hình lập phương {#sec:oct-tetra}

Hãy đặt bốn phối tử lên bốn đỉnh của hình lập phương, như các nguyên tử hydrogen của methane: (1, 1, 1), (1, −1, −1), (−1, 1, −1) và (−1, −1, 1). Kim loại ở giữa, và các trục $x$, $y$, $z$ đi qua các mặt như trước.

::: figure fig:oct-four-in-cube {fig=f7-11-four-in-a-cube width=1 interactive=four-in-a-cube}
Bốn phối tử trong hình lập phương, với các orbital $xy$ và $z^2$. Một thuỳ của $xy$ nhìn vào điểm giữa của một cạnh. Một thuỳ của $z^2$ nhìn vào điểm giữa của một mặt. Không thuỳ nào nhìn thẳng vào một phối tử.
:::

*Các hàng.* Năm orbital d lại có dãy số 5; −1; 1; −1; 1, theo thứ tự $E$, $C_3$, $C_2$, $S_4$, $\sigma_\mathrm d$, và đó là $\mathrm e + \mathrm{t_2}$. Bốn phối tử là $\mathrm{a_1} + \mathrm{t_2}$, như trong methane (@sec:cmb-one-and-three). Ở đây không có chữ g nhỏ, vì hình tứ diện không có tâm.

*Ai gặp ai?* Lần này bộ ba tìm được bạn, còn cặp thì không. Hai bên đã đổi vai.

::: example ex:oct-tetrahedron-strength (Các độ mạnh trong hình tứ diện)
Phối tử thứ nhất đứng ở hướng $(1, 1, 1)/\sqrt3$.

*Orbital $xy$* có giá trị $\sqrt3\cdot\tfrac{1}{\sqrt3}\cdot\tfrac{1}{\sqrt3} = \tfrac{1}{\sqrt3}$ ở đó, và bình phương là ⅓. Ba phối tử còn lại có $\pm\tfrac{1}{\sqrt3}$. Vậy $s = 4\cdot\tfrac13 = \tfrac43$, và $xz$ cùng $yz$ cũng thế.

*Orbital $z^2$* có $\tfrac12(2 - 1 - 1)/3 = 0$. Cả bốn phối tử đứng trên mặt nón nơi nó bằng 0. Với $x^2 - y^2$ bạn cũng được $1 - 1 = 0$.

*Kiểm tra* bằng @der:oct-one-each: bốn phối tử cho đi 4, và ba orbital bằng nhau nhận lấy, mỗi orbital $4/3$.

*Khoảng tách.* Ba orbital bị đẩy lên $\tfrac43 e_\sigma$ và hai orbital không bị đẩy chút nào. Trong hình bát diện, khoảng tách là $3e_\sigma$. Tỉ số là $\tfrac43 : 3 = \tfrac49$.
:::

::: proposition prop:oct-four-ninths (Bốn phần chín) {lean="none: thương của hai tổng bình phương, làm ngay trên trang này"}
Hãy lấy cùng kim loại và cùng phối tử ở cùng khoảng cách, và chỉ tính các đám mây σ. Khi đó khoảng tách trong hình tứ diện bằng $\tfrac49$ khoảng tách trong hình bát diện, và thứ tự của hai mức thì ngược lại.
:::

::: figure fig:oct-four-ninths {fig=f7-11-four-ninths width=1}
Các độ mạnh với bốn và với sáu phối tử trên cùng một thước. Các con số đếm số orbital.
:::

Tập I2 tìm ra $\tfrac49$ bằng cách khác, với điện tích điểm và không có độ xen phủ nào (@der:cfs-four-ninths). Hai mô hình có lí do khác nhau mà cho cùng một con số. Vậy con số ấy không thể đến từ các lí do. Nó đến từ điều mà hai mô hình có chung: mỗi phối tử tác động riêng, các cú đẩy cộng lại, và các hướng là hướng của hình lập phương. Các đám mây ngang cũng không làm thay đổi tỉ số này (@exr:oct-side-clouds-four).

*Khi nào thì sai?* Trong một phức chất thật, khoảng cách không như nhau: bốn phối tử thường ngồi gần kim loại hơn sáu phối tử. Hơn nữa, hình tứ diện không có tâm, nên các orbital p của kim loại cũng là $\mathrm{t_2}$ và có thể trộn với ba orbital d. Hãy coi $\tfrac49$ là một ước đoán đầu tiên tốt. Tập I2 so nó với các khoảng cách đo được (@ex:cfs-cobalt-four-against-six).

## Hình vuông {#sec:oct-square}

Hãy trở lại hình bát diện và lấy đi hai phối tử trên trục $z$. Còn lại bốn phối tử, ở các đỉnh của một hình vuông phẳng. Nhóm này là $\mathrm{D_{4h}}$, có 16 phép (@sec:apt-square).

::: figure fig:oct-square-from {fig=f7-11-square-from-octahedron width=1 interactive=square-from-octahedron}
Hai phối tử trên trục $z$ mất dần sức giữ, từ 1 là đầy đủ đến 0 là không còn gì. Cặp tách ra ngay lập tức. Ba orbital kia vẫn ở 0, miễn là chỉ tính các đám mây σ.
:::

::: example ex:oct-square-strength (Bốn mức hay ba mức?)
*Các hàng.* Dãy số của năm orbital d tách thành bốn hàng: $\mathrm{a_{1g}}$ cho $z^2$, $\mathrm{b_{1g}}$ cho $x^2-y^2$, $\mathrm{b_{2g}}$ cho $xy$, và $\mathrm{e_g}$ cho $xz$ cùng $yz$. Bốn phối tử là $\mathrm{a_{1g}} + \mathrm{b_{1g}} + \mathrm{e_u}$.

*Các độ mạnh.* Với $x^2 - y^2$ không có gì thay đổi, vì nó chưa bao giờ gặp hai phối tử đã bỏ đi: 3. Với $z^2$ chỉ còn cái vòng: $4\cdot\tfrac14 = 1$. Ba orbital còn lại có 0. *Kiểm tra:* $3 + 1 = 4$, mỗi phối tử cho một.

*Có bao nhiêu năng lượng?* Đối xứng cho phép bốn. Nếu chỉ có đám mây σ, $\mathrm{b_{2g}}$ và $\mathrm{e_g}$ đều ở 0, nên bạn thấy ba. Không phép nào đòi hỏi điều này. Đó là kết quả của mô hình. Các đám mây ngang tách chúng ra: khi ấy $xy$ có độ mạnh 4, còn $xz$ và $yz$ mỗi orbital có 2.
:::

::: figure fig:oct-square-levels {fig=f7-11-levels-of-the-square width=1}
Bốn hàng của hình vuông, các orbital và độ mạnh của chúng, với đám mây nhìn thẳng vào kim loại và với đám mây ngang.
:::

Đây là chỗ tốt để thấy hai loại "bằng nhau". Hai orbital $xz$ và $yz$ có cùng năng lượng trong *mọi* hình vuông, vì phép quay một phần tư vòng đưa orbital này thành orbital kia. Hai orbital $xy$ và $xz$ có cùng năng lượng ở đây *vì ta đã bỏ qua một điều*. Bảng cho bạn biết đó là loại nào.

::: pitfall
Tên $\mathrm{e_g}$ chỉ $z^2$ cùng $x^2-y^2$ trong hình bát diện, và chỉ $xz$ cùng $yz$ trong hình vuông. Tên nào thuộc về bảng nấy. Hãy luôn nói tên của nhóm kèm theo tên của hàng.
:::

Còn thứ tự của các mức bên dưới? Con số 1 của $z^2$ chưa phải là lời cuối cùng. Orbital s của kim loại cũng là $\mathrm{a_{1g}}$, và trong hình vuông không gì cấm nó trộn với $z^2$ và đẩy $z^2$ xuống. Tập I2 nhắc rằng thứ tự của các mức bên dưới không chắc chắn (@mis:cfs-same-order-everywhere). Chỉ có một điều chắc: $x^2-y^2$ gặp thẳng cả bốn phối tử và nằm trên cùng.

Chuyện gì đã xảy ra khi hai phối tử bỏ đi? Bốn mươi tám phép còn lại mười sáu. Các hàng của bộ ba và của cặp tách thành những hàng nhỏ hơn. Đó là một câu chuyện chung, và bạn có thể đọc nó ra từ các bảng trước khi tính một năng lượng nào. Chương 12 kể câu chuyện ấy.

::: check chk:oct-four
1. Vì sao trong hình tứ diện không orbital d nào có chữ g nhỏ?
2. Bốn phối tử rời khỏi một hình bát diện, còn hai phối tử trên $z$ ở lại. Năm orbital d có những độ mạnh nào? Bạn thấy bao nhiêu mức?
3. Trong hình tứ diện, một orbital p của kim loại có gặp được chính tổ hợp phối tử mà $xy$ gặp không?
4. Một phức chất có sáu phối tử có khoảng cách $\qty{9000}{cm^-1}$. Bạn dự đoán gì cho bốn phối tử cùng loại trong hình tứ diện, và vì sao đó chỉ là một ước đoán đầu tiên?
:::
