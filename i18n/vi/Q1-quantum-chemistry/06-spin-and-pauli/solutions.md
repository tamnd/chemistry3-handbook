---
title: Lời giải
source: content/Q1-quantum-chemistry/06-spin-and-pauli/solutions.md
source_hash: ba80645b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spi-magnets
1. $\cos^2 60° = 1/4$, vậy chừng 250.
2. Nam châm thứ hai lệch 60° so với nam châm đầu và giữ lại 3/4. Nam châm thứ ba lệch 60° so với nam châm thứ hai và lại giữ 3/4. $1600 \times 9/16 = 900$.
3. Bây giờ nam châm cuối lệch 120° so với nam châm đầu, và còn lại $1600 \times 1/4 = 400$. Ta bỏ đi một vật cản, và *ít* nguyên tử đến nơi hơn. Nam châm ở giữa không chỉ chặn. Nó tạo ra một trạng thái mới.
4. Dãy ba nam châm. Sau nam châm đầu, mọi nguyên tử đều lên theo $z$. Nếu chỉ là phân loại thì chúng sẽ cứ như thế. Nhưng sau câu hỏi theo $x$, một nửa số nguyên tử đi xuống.
:::

::: answer chk:spi-exchange
1. $x_1 - x_2$ thành $x_2 - x_1$, vậy nó thuộc kiểu trừ. $x_1x_2$ thuộc kiểu cộng. $x_1$ thành $x_2$, không giống như cũ mà cũng không phải là số đối. Nó không thuộc kiểu nào, vì nó gọi tên các electron.
2. Mặt phẳng thứ hai và thứ tư. Chỉ hai mặt phẳng ấy bằng không trên cả đường chéo, với dấu ngược nhau ở hai phía.
3. Hai electron ở mức 1 và hai electron ở mức 2. Một electron thứ ba ở mức 1 sẽ có chung cả orbital và spin với một electron đã ở đó.
4. Lực hút giữa hai nam châm yếu đến mức không đáng kể, và hai electron đẩy nhau. Chúng ở chung orbital vì orbital ấy rẻ. Spin của chúng ngược nhau vì nếu không thì hàm bằng không.
:::

::: answer chk:spi-hole
1. Đường cong bằng không ở chỗ đường thẳng đứng. Đường cong cao nhất ở đó thuộc về kiểu cộng, và đường cong không để ý đến đường thẳng ấy thuộc về tích có tên.
2. Không. Trong triplet, hàm của vị trí thuộc kiểu trừ, và khi hai orbital là một thì nó bằng không.
3. $2K$ = 1,0 eV, và triplet thấp hơn.
4. $K$ tiến đến không, vì tích $\psi_a\psi_b$ nhỏ ở mọi chỗ. Khi đó singlet và triplet có cùng năng lượng.
:::

::: answer chk:spi-determinant
1. A và C. Trong A có hai hàng giống nhau, và trong C có hai cột giống nhau. B và D không có gì như thế. (Giá trị của chúng là $-1$ và $6$.)
2. $1s(1){\uparrow}$, $1s(1){\downarrow}$, $2s(1){\uparrow}$, $2s(1){\downarrow}$.
3. Nó đổi hai lần, nên lại như lúc đầu.
4. Hai cột cuối giống nhau, nên hàm bằng không. Không có ion như thế. Nếu thay 2s↑ thứ hai bằng 2s↓ thì đó là ion có bốn electron, ở trạng thái thấp nhất.
:::

::: answer chk:spi-stone
1. Ba. Bước nhảy đến sau giá thứ ba, vậy ba electron ở ngoài và hai electron ở trong 1s. Có năm electron thì đó là boron.
2. Các electron ở rìa bàn tay và ở rìa mặt bàn sẽ phải ở chung chỗ, mà mọi trạng thái rẻ ở đó đều đã đầy. Ấn thêm nghĩa là nâng các electron lên những trạng thái cao hơn, và cánh tay bạn không trả nổi giá ấy.
3. $6 \times 7 \times 8/12 = 28E_1$, còn không có quy tắc thì là $6E_1$.
4. Một nguyên tử riêng lẻ thì không. Nó có hai electron, mỗi spin một electron, và với dấu nào chúng cũng ở trong 1s. Nhưng nhiều nguyên tử ở cùng nhau thì không còn là một chất khí nữa. Chúng sẽ lún vào nhau.
:::

## Những bước đầu tiên

::: solution exr:spi-allowed-numbers
*(a)* Bộ thứ nhất và bộ thứ ba. Ở bộ thứ hai, $\ell$ phải nhỏ hơn $n$. Ở bộ cuối, $m_s$ bằng 0, và không nam châm nào trả lời như vậy.

*(b)* Bộ thứ nhất và bộ thứ ba giống nhau. Định thức có hai cột giống nhau, và hàm bằng không. Đây chính là lithium không thể có được.

*(c)* Có $3^2 = 9$ orbital với $n = 3$, và mỗi orbital có một chỗ với $m_s = +\frac12$. Vậy là 9.
:::

::: solution exr:spi-ninety-degrees
*(a)* $\cos^2 22{,}5° = 0{,}854$, vậy 1707. Ở 90° là 1000. Ở 150°, $\cos^2 75° = 0{,}067$, vậy 134.

*(b)* $\cos\frac\theta2 = \sqrt{0{,}9} = 0{,}949$. Vậy $\theta/2 = 18{,}4°$ và $\theta = 36{,}9°$.

*(c)* $0{,}854 - 0{,}146 = 0{,}707$, và $\cos 45° = 0{,}707$.
:::

::: solution exr:spi-sign-of-a-table
*(a)* $1\,(1 - 3) - 2\,(0 - 6) + 1\,(0 - 2) = -2 + 12 - 2 = 8$.

*(b)* Bảng mới có các hàng $(1,2,1)$, $(2,1,1)$, $(0,1,3)$. Giá trị của nó là $1\,(3 - 1) - 2\,(6 - 0) + 1\,(2 - 0) = 2 - 12 + 2 = -8$.

*(c)* Chẳng hạn, hãy viết $(1, 2, 1)$ vào hàng thứ hai. Khi đó có hai hàng giống nhau. Một hàng gồm ba số không cũng được.
:::

::: solution exr:spi-two-hydrogens
*(a)* Ba trong bốn hàm thuộc về triplet. Vậy ba phần tư khí ấm thuộc loại triplet, gọi là hydrogen ortho, và một phần tư là hydrogen para [@wikipediaspinisomers2026].

*(b)* Khi đổi chỗ hai proton, cả hàm phải đổi dấu. Triplet không đổi, nên chuyển động quay phải mang dấu trừ đến: 1, 3, 5, ... Singlet tự nó đã mang dấu trừ, nên chuyển động quay của nó có 0, 2, 4, ...

*(c)* Chỉ loại singlet, hydrogen para, vì chỉ nó có trạng thái 0. Loại kia luôn giữ lại ít nhất là trạng thái 1. Loại ấy cao hơn 1,455 kJ/mol, và ở 20 K, sau khi chờ lâu, chừng 99,8 % khí là hydrogen para [@wikipediaspinisomers2026].

Nếu không có chất giúp, sự biến đổi này chậm, vì spin của các proton phải lật lại.
:::

## Hai ý cùng một lúc

::: solution exr:spi-three-in-a-box
Trường hợp thứ hai cao hơn, chừng hai lần. Đơn vị là eV.

*(a)* $E_1 = 0{,}376/0{,}25 = 1{,}50$ eV. Khi được tự chọn, hai electron ở mức 1 và một electron ở mức 2: $(1 + 1 + 4)E_1 = 9{,}0$ eV. Khi spin giống nhau, chúng cần ba mức: $(1 + 4 + 9)E_1 = 21{,}1$ eV. Tỉ số là $14/6 = 2{,}3$.

*(b)* Năng lượng giảm theo $1/L^2$. Vậy $L = 0{,}5 \times \sqrt{14/6} = 0{,}76$ nm.

*(c)* Cả ba ở mức 1: $3E_1 = 4{,}5$ eV, với mọi spin.
:::

::: solution exr:spi-second-zero
*(a)* Chỗ bằng không ở $0{,}3L$. Đó là lỗ trống, và nó chỉ do cái dấu mà ra. Chỗ kia, ở $0{,}7L$, là của riêng hai orbital này.

*(b)* Thay $\sin 3b$ bằng $3\sin b - 4\sin^3 b$, và làm như thế với $a$:
$$ \sin a\,(3\sin b - 4\sin^3 b) - (3\sin a - 4\sin^3 a)\sin b = 4\sin^3 a\,\sin b - 4\sin a\,\sin^3 b . $$
Đặt $4\sin a\,\sin b$ làm thừa số chung.

*(c)* Ở trong hộp, các sin đều dương. Vậy biểu thức bằng không ở nơi $\sin a = \sin b$, với $a = \pi x_1/L$ và $b = \pi x_2/L$. Điều này xảy ra khi $x_2 = x_1$ và khi $x_2 = L - x_1$. Trên mặt phẳng, đó là hai đường chéo của hình vuông.

*(d)* Không. Nó đến từ sự đối xứng của cái hộp, vì cả hai hàm có độ lớn như nhau ở bên trái và bên phải. Nâng sàn lên một chút ở một phía, đường thứ hai sẽ cong đi và rời khỏi chỗ $0{,}7L$. Đường thứ nhất ở nguyên đúng chỗ của nó.
:::

::: solution exr:spi-magnets-in-a-row
*(a)* $\cos^2 45° = 1/2$: 500.

*(b)* $(\cos^2 22{,}5°)^2 = 0{,}8536^2 = 0{,}729$: 729.

*(c)* $(\cos^2 7{,}5°)^6 = 0{,}902$: 902.

*(d)* Mũi tên trên giấy bắt đầu ở $(1, 0)$. Sau nam châm đầu nó ở 22,5°, sau nam châm thứ hai nó ở 45°. Phần của mũi tên cũ vuông góc với mũi tên mới thuộc về chùm dưới, và chùm ấy bị chặn lại.

*(e)* Với chín mươi nam châm, mỗi bước là một độ, và 993 nguyên tử đến nơi. Với nhiều câu hỏi nhỏ, bạn dẫn được một spin đến bất cứ đâu bạn muốn, và gần như không mất gì.
:::

::: solution exr:spi-normalize
*(a)* Bình phương là $\psi_a(1)^2\psi_b(2)^2 + \psi_b(1)^2\psi_a(2)^2 \pm 2\,\psi_a(1)\psi_b(1)\,\psi_a(2)\psi_b(2)$. Mỗi số hạng trong hai số hạng đầu cho 1. Số hạng cuối là tích của hai tích phân, và mỗi tích phân bằng $S$. Tất cả là $2 \pm 2S^2$, và thừa số là một chia cho căn bậc hai của nó.

*(b)* Khi $S = 0$, nó là $1/\sqrt2 = 0{,}707$ với cả hai dấu. Khi $S = 0{,}6$, nó là 0,606 với dấu cộng và 0,884 với dấu trừ.

*(c)* Bản thân hàm tiến đến không, và thừa số tăng mãi không có giới hạn. Khi $S = 1$, hai orbital là một, và hai electron kiểu trừ không thể ở trong đó.
:::

::: solution exr:spi-magnesium
*(a)* Các tỉ số là 1,97; 5,33; 1,36; 1,29; 1,32; 1,20; 1,18; 1,23; 1,12; 4,79 và 1,11. Các bước lớn đến sau giá thứ hai và sau giá thứ mười.

*(b)* Hai electron dễ lấy, rồi đến tám, rồi đến hai electron cuối. Vậy có 2 electron ở mức thứ nhất, 8 ở mức thứ hai và 2 ở mức thứ ba.

*(c)* Một electron với $Z = 12$: $144 \times 13{,}606 = 1959$ eV. Giá trị đo được cao hơn 0,2 %. Các electron trong của magnesium đủ nhanh để cảm thấy thuyết tương đối một chút, và công thức không biết điều đó.

*(d)* $\zeta = 12 - 0{,}3125 = 11{,}69$ và $E = 2 \times 11{,}69^2 \times 13{,}606 = 3717$ eV. Hai giá ấy cộng lại là 3724 eV, vậy nó lệch 0,2 %. Với helium là 2 %. Lực đẩy giữa hai electron tăng theo $Z$, nhưng lực hút của hạt nhân tăng theo $Z^2$. Trong magnesium, lực đẩy chỉ là một phần nhỏ, và mọi sai số của nó cũng vậy.
:::

::: solution exr:spi-chair
*(a)* $\zeta = 6 - \frac{5}{16} \times 5 = 4{,}44$, và ngọn đồi ở $52{,}9/4{,}44 = 12$ pm. Các hạt nhân trong kim cương cách nhau xa gấp 13 lần như thế.

*(b)* Tỉ số là $17/154 = 0{,}11$. Cái ghế sẽ cao chừng 10 cm.

*(c)* Thể tích co lại $(154/17)^3 \approx 740$ lần, còn khối lượng giữ nguyên. Vậy khối lượng riêng chừng 450 g/cm³, gấp hai mươi lần vàng (gold).

*(d)* Một giới hạn trên. Khi có hai nguyên tử, mỗi hạt nhân có một hàng xóm. Khi có nhiều nguyên tử hơn, mỗi electron có nhiều hạt nhân ở gần hơn, và tất cả lún vào nhau sâu hơn nữa. Không có khoảng cách nhỏ nhất nào chặn được điều này, và đó chính là điều mà các chứng minh ở @sec:spi-more-room nói đến.
:::

::: solution exr:spi-helium-three
*(a)* ⁴He có 2 electron, 2 proton và 2 neutron, tất cả là 6. ³He có 5.

*(b)* $(-1)^6 = +1$ với ⁴He và $(-1)^5 = -1$ với ³He.

*(c)* Các nguyên tử ⁴He. Chúng mang dấu cộng, nên bao nhiêu nguyên tử cũng ở được trong một trạng thái. Điều đó xảy ra ở dưới 2,17 K.

*(d)* Chúng có thể tạo thành cặp. Một cặp có 10 hạt, nên khi đổi chỗ hai cặp thì dấu là cộng. Lực hút giữ hai nguyên tử như thế thành một cặp thì yếu, và chỉ hơi ấm lên là cặp ấy vỡ.
:::

## Cho một buổi tối dài

::: hint exr:spi-squared-distance
Với tích có tên, trung bình của $x_1x_2$ là tích của hai trung bình. Với số hạng trộn, nó là tích của hai tích phân $X$.
:::

::: answer exr:spi-squared-distance
*(a)* $\langle x_1^2\rangle + \langle x_2^2\rangle - 2\langle x_1\rangle\langle x_2\rangle = 0{,}28267 + 0{,}32067 - 0{,}5 = 0{,}1033$, tính theo $L^2$.

*(b)* Số hạng trộn là $\pm\,\psi_1(x_1)\psi_2(x_1)\,\psi_1(x_2)\psi_2(x_2)$. Nhân với $x_1^2$ thì nó cho số không, vì tích phân theo $x_2$ là tích phân của hai hàm trực giao. Với $x_2^2$ cũng vậy. Còn lại $-2x_1x_2$, và nó cho $\mp 2X^2$.

*(c)* $X^2 = 0{,}03245$, vậy $2X^2 = 0{,}0649$. Các trung bình là 0,1033 khi có tên, 0,0384 với kiểu cộng và 0,1682 với kiểu trừ, tính theo $L^2$.

*(d)* Các căn bậc hai là 0,321; 0,196 và 0,410. Trong một bình phương, các khoảng cách lớn có trọng số lớn hơn, nên căn của trung bình các bình phương không bao giờ nhỏ hơn trung bình.
:::

::: hint exr:spi-touch
Với các hạt chỉ đẩy khi chạm nhau, bạn chỉ cần hàm ở trên đường chéo. Hãy đặt $x_1 = x_2 = x$ vào mọi chỗ.
:::

::: answer exr:spi-touch
*(a)* Trên đường chéo, trong $J_{ab}$ có $\psi_a(x)^2\psi_b(x)^2$. Trong $K_{ab}$ có $\psi_a(x)\psi_b(x)\,\psi_a(x)\psi_b(x)$, và hai biểu thức ấy là một.

*(b)* Singlet có $J + K = 2J_{ab}$ và triplet có $J - K = 0$. Khoảng chênh là $2J_{ab}$. Triplet không cảm thấy lực đẩy chút nào, vì hàm của nó bằng không ở mọi nơi hai hạt chạm nhau.

*(c)* $J_{12} = g\,\frac{4}{L^2}\int_0^L \sin^2\frac{\pi x}{L}\,\sin^2\frac{2\pi x}{L}\,\mathrm{d}x = g\,\frac{4}{L^2}\cdot\frac L4 = \frac gL$. Với hai hạt ở trạng thái 1, nó là $g\,\frac{4}{L^2}\int_0^L\sin^4\frac{\pi x}{L}\,\mathrm{d}x = g\,\frac{4}{L^2}\cdot\frac{3L}{8} = \frac{3g}{2L}$.

*(d)* Gần như không bao giờ. Các nguyên tử trung hoà chỉ đẩy nhau khi ở sát nhau, và các hạt cùng spin thì không bao giờ ở sát nhau.
:::

::: hint exr:spi-triangle-on-a-ring
Diện tích của một tam giác có các đỉnh $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ bằng một nửa của một định thức có một cột toàn số một.
:::

::: answer exr:spi-triangle-on-a-ring
*(a)* Các trạng thái là các cột: một hằng số, $\cos\varphi$, $\sin\varphi$. Các electron là các hàng. Mọi spin đều lên, nên mũi tên ở đâu cũng giống nhau. Các thừa số không đổi của ba hàm đưa được ra ngoài các cột.

*(b)* Với 0°, 60°, 120° thì $D^2 = 0{,}75$. Với 0°, 90°, 180° là 4. Với 0°, 120°, 240° là 6,75.

*(c)* Các diện tích là 0,433; 1 và 1,299. Lần nào $D$ cũng bằng hai lần diện tích. Vậy hàm của ba electron là diện tích của tam giác mà chúng tạo thành.

*(d)* Tam giác đều, với 120° giữa hai electron bất kì. Xác suất của nó gấp chín lần của ba electron cách nhau 60°. Không lực nào đưa chúng đến đó. Cái dấu tạo một lỗ trống quanh mỗi electron, và ba lỗ trống trên một cái vòng giữ khoảng cách tốt nhất khi chúng được chia đều.
:::

::: hint exr:spi-white-dwarf
Trước hết tìm thể tích cho hai electron, rồi tìm cạnh của một khối lập phương có thể tích ấy. Trong một khối lập phương, năng lượng thấp nhất gấp ba lần của một cái hộp phẳng.
:::

::: answer exr:spi-white-dwarf
*(a)* Thể tích là $\frac43\pi(5{,}63 \times 10^6)^3 = 7{,}5 \times 10^{20}$ m³, và khối lượng riêng là $2{,}7 \times 10^9$ kg/m³. Một xentimét khối nặng bằng 2,7 tấn.

*(b)* Khối lượng ứng với một electron là khối lượng của hai hạt trong hạt nhân, $3{,}32 \times 10^{-27}$ kg. Vậy có $6{,}1 \times 10^{56}$ electron. Thể tích cho hai electron là $2{,}4 \times 10^{-36}$ m³, một khối lập phương có cạnh 1,35 pm.

*(c)* $3 \times 0{,}376/(0{,}00135)^2 = 6{,}2 \times 10^5$ eV, tức là 620 keV.

*(d)* Nó gấp hơn một nghìn lần 490 eV. Không hạt nhân nào giữ được một electron có năng lượng này. Không có nguyên tử, chỉ có các hạt nhân trong một biển electron chung.

*(e)* Năng lượng chuyển động lớn hơn $m_\mathrm{e}c^2$. Vậy các electron nhanh gần bằng ánh sáng, và công thức của ta không còn đúng. Với công thức đúng, năng lượng chỉ tăng theo $1/L$, và năng lượng của trọng lượng cũng tăng như thế. Khi đó một ngôi sao quá nặng không tìm được kích thước nào để đứng vững. Giới hạn nằm gần 1,44 lần khối lượng Mặt Trời [@wikipediawhitedwarf2026].
:::

::: hint exr:spi-four-hands
Hãy đếm các chỗ: số orbital nhân với số câu trả lời.
:::

::: answer exr:spi-four-hands
*(a)* Bốn electron trong mỗi orbital. Hàng đầu có 4 nguyên tố. Hàng thứ hai có 4 orbital và 16 nguyên tố, đến số 20. Hàng thứ ba, với 3s và 3p, lại có 16 và kết thúc ở số 36.

*(b)* Các nguyên tố số 4, 20 và 36: beryllium, calcium (canxi) và krypton (kripton). Trong thế giới của ta, chỉ krypton cũng là khí hiếm.

*(c)* Số 5, boron. Nó có bốn electron trong 1s và một electron ở ngoài.

*(d)* Một orbital liên kết chứa được bốn electron, nên nhiều nhất bốn nguyên tử hydrogen có thể dùng chung một orbital: hãy nghĩ đến H₄ chứ không phải H₂. Oxygen có bốn electron trong 1s và bốn electron ở ngoài, với mười hai chỗ trống ở hàng thứ hai. Nếu chỉ có số đếm là quan trọng, nó sẽ nhận mười hai nguyên tử hydrogen. Quanh nó có đủ chỗ cho chúng hay không thì phép đếm không cho biết.
:::
