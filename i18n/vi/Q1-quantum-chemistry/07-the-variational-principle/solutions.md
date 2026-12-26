---
title: Lời giải
source: content/Q1-quantum-chemistry/07-the-variational-principle/solutions.md
source_hash: c5f7a70e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gue-below
1. 0,36 eV là sai, vì nó nằm thấp hơn mức thấp nhất. Giá trị 3,4 eV trông vô lí nhưng có thể có. Một đường cong tồi có thể có bất cứ năng lượng nào ở phía trên vạch.
2. Nó là $0{,}90 \times 1 + 0{,}10 \times 16 = 2{,}5$.
3. Thanh có số 0,93. Nó kết thúc ở dưới vạch, và không đường cong nào có năng lượng như thế. Các thanh 1,01 và 1,22 thuộc về parabol và cái lều. Đường cong có nhiều gợn sóng sẽ cần một thanh dài hơn nhiều.
4. Đường cong ấy phạm một quy tắc. Chỗ nhảy là một độ dốc lớn vô hạn, nên năng lượng không có giới hạn. (Như thế cũng là nằm phía trên vạch, nhưng nó chẳng cho bạn biết gì.)
:::

::: answer chk:gue-square
1. $0{,}03^2 \times (4 - 1) = 0{,}0027$, tức là 0,27 phần trăm.
2. Nó giảm còn một phần chín.
3. Toàn bộ sai số 0,02 sẽ phải đến từ trạng thái 2, và trạng thái này tốn 3 cho mỗi đơn vị xác suất. Vậy xác suất nhiều nhất là $0{,}02/3 = 0{,}0067$.
:::

::: answer chk:gue-knob
1. Chuyển động tốn 1,5 và lực hút cho $-2\sqrt{2/\pi} = -1{,}596$. Tổng là −0,096 $E_\mathrm{h}$. Phần chuyển động quá lớn, nên hình chuông quá hẹp.
2. A quá hẹp. Nó có lực hút lớn nhất, nhưng chuyển động ăn mất gần hết. B quá rộng. Chuyển động của nó rẻ, còn lực hút thì yếu. C là tốt nhất, vì phần lực hút của nó đúng bằng hai lần phần chuyển động.
3. $\tfrac12 \times 1{,}21 - 1{,}1 = -0{,}495$. Số này cao hơn 1 phần trăm, trong khi cái núm sai 10 phần trăm.
4. Đó là hàm đúng. Trong @law:gue-variational, dấu bằng chỉ xảy ra với một trạng thái có năng lượng thấp nhất.
:::

::: answer chk:gue-mixture
1. Độ ghép thành $+0{,}8488$, và trong bảng không còn gì khác thay đổi. Các năng lượng giữ nguyên. Hàm trộn tốt nhất có $c_2 = -0{,}2633\,c_1$, và đám mây nghiêng sang phải.
2. Chính hàm thứ nhất, với năng lượng 2. Không có độ ghép thì trộn cũng không được lợi gì.
3. Đám mây B nghiêng sang trái. Nó thuộc về cái hộp có nửa phải nâng cao. Đám mây C có hai ngọn đồi và thuộc về cái hộp có cái bướu cao ở giữa. Đám mây A nghiêng sang phải và không thuộc về hộp nào.
4. Cao hơn. Với dấu sai, hàm trộn nghiêng về phía đắt. Năng lượng của nó là 2,613.
:::

::: answer chk:gue-elements
1. Cặp B, tức là trạng thái 1 và trạng thái 2. Cái bướu đối xứng qua điểm giữa. Khi soi gương, một trong hai hàm giữ nguyên dấu còn hàm kia đổi dấu, nên hai nửa của tích triệt tiêu nhau.
2. Có $12 \times 13/2 = 78$ số.
3. Các trạng thái cao chỉ nhận những phần góp nhỏ. Cùng một độ ghép phải chống lại một khoảng chênh ngày càng lớn.
:::

::: answer chk:gue-overlap
1. Hai hàm là một. Hai hàng của phương trình nói cùng một điều, và bạn có một hàm chứ không phải hai. Hãy bỏ một hàm đi.
2. Vì diện tích dưới $\phi^2$ còn một phần thứ ba, $2c_1c_2S$, thuộc về cả hai hình chuông. Xác suất không chia được thành hai phần.
3. Hãy thử $c_1 = c_2 = 1$. Khi ấy cả hai hàng của @eq:gue-two-with-overlap đều nói $H_{11} + H_{12} = E(1 + S)$. Hãy thử $c_1 = 1$ và $c_2 = -1$. Cả hai hàng đều nói $H_{11} - H_{12} = E(1 - S)$.
4. $S_{12}$ không có đơn vị. $H_{12}$ là một năng lượng.
:::

::: answer chk:gue-hidden
1. Chính khoảng cách ấy, tính với một bộ hàm lớn dần. Nó phải đứng yên. Năng lượng nói rất ít về nó.
2. Năng lượng là $1 + 0{,}0025 \times 3/1{,}0025 = 1{,}0075$. Electron ở bên trái trong $\tfrac12 + 2 \times 0{,}05 \times 0{,}4244/1{,}0025 = 0{,}542$ của tất cả các lần đo.
3. Không số nào. Mỗi số giữ nguyên hoặc giảm đi, và có thêm số thứ tư.
:::

## Những bước đầu tiên

::: solution exr:gue-impossible
*(a)* 0,33 eV là sai. Hàm đúng có chính mức thấp nhất, 0,376 eV.

*(b)* Mọi thanh đều đứng trên vạch ở 0,376 eV, chỉ có thanh sai kết thúc ở dưới vạch. Đường cong cho 0,38 là một ngọn đồi trơn. Với 1,50 eV, gấp bốn lần mức thấp nhất, một lựa chọn hay là một ngọn đồi và một thung lũng, tức là trạng thái thứ hai. Đường cong cho 12 eV có nhiều gợn sóng hoặc có một chỗ dốc. Các đám mây là các bình phương: một ngọn đồi, hai ngọn đồi, và nhiều ngọn đồi.

*(c)* Trung bình là 2,3 eV. Nó tệ hơn năm trong bảy con số. Mọi sai số đều hướng lên trên, nên khi lấy trung bình chúng không triệt tiêu nhau. Giá trị tốt nhất là số *thấp nhất* có thể có, ở đây là 0,376 eV.
:::

::: solution exr:gue-flat-table
*(a)* Lấy độ cao bằng một. Các dốc có độ dốc $1/a$ trên tổng bề rộng $2a$, nên $\int\phi'^2\,\mathrm{d}x = 2/a$. Mỗi dốc góp $a/3$ vào diện tích dưới $\phi^2$, và phần nằm ngang góp $1 - 2a$. Gộp lại là $1 - \tfrac43a$. Phần còn lại là @eq:gue-steepness.

*(b)* Năng lượng thấp nhất ở chỗ $a\left(1 - \tfrac43a\right) = a - \tfrac43a^2$ lớn nhất. Độ dốc của nó, $1 - \tfrac83a$, bằng 0 tại $a = \tfrac38$. Năng lượng là $\frac{2}{\pi^2 \times 0{,}375 \times 0{,}5} = 1{,}081$. Vậy dốc thoải thắng, và trong ba phỏng đoán thì 0,4 là tốt nhất.

*(c)* Nó cho $12/\pi^2 = 1{,}216$. Phần nằm ngang đã mất, và cái bàn trở thành cái lều.
:::

::: solution exr:gue-two-rooms
*(a)* Nó là $8/(3\pi\sqrt2) = 0{,}600$. Bạn sẽ tìm thấy electron ở đó trong $0{,}600^2 = 36$ phần trăm số lần đo.

*(b)* Trạng thái thứ hai của cái hộp dài có trọn một ngọn đồi ở nửa trái, và ngọn đồi này có đúng hình dạng của hàm cũ. Trạng thái thấp nhất của cái hộp dài thì lớn nhất ở chỗ hàm cũ đã bằng 0. Trạng thái thứ hai nhận $\tfrac12$ xác suất.

*(c)* Cao hơn. Với cái hộp dài, hàm cũ là một hàm thử chứ không phải trạng thái thấp nhất. (Năng lượng của nó gấp bốn lần mức thấp nhất của cái hộp dài. Bức tường lùi đi quá nhanh, không kịp mang theo chút năng lượng nào.)
:::

::: solution exr:gue-mixture-from-graph
*(a)* Ở 0° chỉ có hàm thứ nhất, nên $H_{11} = 1{,}0$. Ở 90° chỉ có hàm thứ hai, nên $H_{22} = 3{,}0$.

*(b)* Chỗ thấp nhất ở gần −18°, với 0,75. Chỗ cao nhất ở 72°, với 3,25. Tổng là $H_{11} + H_{22} = 4$, đúng như phải thế.

*(c)* Nó mang dấu cộng, vì hàm trộn tốt nhất có hai hệ số ngược dấu nhau. Ở 45°, năng lượng là $\tfrac12(H_{11} + H_{22}) + H_{12} = 2{,}75$. Vậy $H_{12} = 0{,}75$.
:::

::: solution exr:gue-below-hydrogen
*(a)* Nó nằm thấp hơn −0,5 $E_\mathrm{h}$. Không hàm thử nào của hydrogen làm được điều này.

*(b)* Bạn ấy quên sự xen phủ. Bạn ấy đã giải $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$, nhưng hai hình chuông có $S$ = 0,561. Vậy diện tích dưới $\phi^2$ không phải là $c_1^2 + c_2^2$, và bạn ấy đã chia cho một số quá nhỏ.

*(c)* Nó đáng giá 2 eV. Năng lượng của một hàm khi đứng một mình nói rất ít về việc nó giúp được gì trong một hàm trộn. Độ ghép và độ xen phủ mới quyết định.
:::

## Hai ý cùng một lúc

::: solution exr:gue-fin
*(a)* Độ dốc là $2x - 3x^2$. Nó bằng 0 tại $x = \tfrac23$.

*(b)* Bình phương của độ dốc là $4x^2 - 12x^3 + 9x^4$, có diện tích $\tfrac43 - 3 + \tfrac95 = \tfrac{2}{15}$. Bình phương của độ cao là $x^4 - 2x^5 + x^6$, có diện tích $\tfrac15 - \tfrac13 + \tfrac17 = \tfrac{1}{105}$. Tỉ số là 14, và năng lượng là $14/\pi^2 = 1{,}418$. Như thế là cao hơn 42 phần trăm.

*(c)* Chúng cho $0{,}874 + 4 \times 0{,}123 = 1{,}366$. Phần xác suất còn lại chỉ là 0,003, nhưng nó nằm ở những trạng thái cao và đem lại 0,05 còn thiếu.

*(d)* Hình của chính nó trong gương, $x(1 - x)^2$. Tổng của hai hàm là $x(1 - x)$, tức là parabol, với sai số 1,3 phần trăm.
:::

::: solution exr:gue-bell-for-a-spring
*(a)* Năng lượng là $\frac g2 + \frac1{8g}$. Độ dốc $\frac12 - \frac1{8g^2}$ bằng 0 tại $g = \tfrac12$, và năng lượng là $\tfrac14 + \tfrac14 = \tfrac12$. Đó là giá trị đúng. Vậy hình chuông với $g = \tfrac12$ *chính là* hàm thấp nhất của cái lò xo.

*(b)* Năng lượng là $\frac g2 + \frac{3}{16g^2}$. Độ dốc $\frac12 - \frac{3}{8g^3}$ bằng 0 tại $g^3 = \tfrac34$, nên $g = 0{,}909$. Năng lượng là $0{,}4543 + 0{,}2271 = 0{,}6814$.

*(c)* Nó cao hơn $0{,}0134/0{,}6680 = 2{,}0$ phần trăm. Ở gần điểm giữa, bức tường $x^4$ thấp hơn cái lò xo, còn ở phía ngoài thì dốc hơn nhiều. Vậy hàm đúng phẳng hơn ở đỉnh và xuống nhanh hơn ở hai bên.
:::

::: solution exr:gue-helium-ion
*(a)* Chỉ lực hút nhận thừa số ấy: $E/E_\mathrm{h} = \tfrac32g - 2Z\sqrt{2g/\pi}$.

*(b)* Độ dốc bằng 0 tại $\sqrt g = \tfrac{2Z}{3}\sqrt{2/\pi}$, tức là $g = \frac{8Z^2}{9\pi}$. Năng lượng là $-\frac{4Z^2}{3\pi}$. Với $Z = 2$, ta được $g$ = 1,132 và −1,698 $E_\mathrm{h}$.

*(c)* Cả hai đều là $\frac{4}{3\pi}\big/\frac12 = 0{,}849$. Hai nguyên tử có cùng một hình dạng ở hai cỡ khác nhau. Nếu bạn đo độ dài bằng $a_0/Z$ thì không còn gì biết đến $Z$ nữa.
:::

::: solution exr:gue-two-wells
*(a)* Theo câu 3 của @chk:gue-overlap, chúng là $(-1{,}0 - 0{,}8)/1{,}5 = -1{,}2$ eV và $(-1{,}0 + 0{,}8)/0{,}5 = -0{,}4$ eV.

*(b)* Chúng là −1,8 eV và −0,2 eV. Sự xen phủ làm phần được lợi của mức dưới nhỏ đi nhiều, từ 0,8 xuống 0,2 eV. Mức trên thì hạ xuống một ít.

*(c)* Mức trên. Nó đi lên 0,6 eV, còn mức dưới đi xuống 0,2 eV. Đây là một quy tắc cho mọi cặp có xen phủ, và trong Chương 10 nó nói vì sao hai nguyên tử helium không liên kết với nhau.
:::

::: solution exr:gue-bump
*(a)* Phỏng đoán của bạn đã nằm trên giấy. Đừng sửa nó.

*(b)* $H_{11} = 1 + 4 \times 0{,}6090 = 3{,}436$, $H_{33} = 9 + 4 \times 0{,}3333 = 10{,}333$ và $H_{13} = -1{,}654$. Điểm giữa là 6,885 và một nửa khoảng chênh là 3,449. Vậy
$$ \frac{E}{E_1} = \qty{6.885}{} - \sqrt{\qty{3.449}{}^2 + \qty{1.654}{}^2} = \qty{3.060}{}. $$
Trạng thái 2 là hàm lẻ qua điểm giữa, còn cái bướu thì chẵn. Độ ghép của trạng thái này với cả hai trạng thái kia bằng 0.

*(c)* Hàng thứ nhất cho $c_3 = \frac{3{,}436 - 3{,}060}{1{,}654}\,c_1 = 0{,}227\,c_1$, và khi đã chuẩn hoá là (0,975; 0,222). Ở chính giữa, hàm bằng $\sqrt2\,(0{,}975 - 0{,}222) = 1{,}065$. Ở 0,29, nó bằng $\sqrt2\,(0{,}975 \times 0{,}790 + 0{,}222 \times 0{,}397) = 1{,}214$. Đám mây ở đó là 1,47, còn ở giữa là 1,14. Vậy B đúng: hai ngọn đồi với một chỗ trũng nông.

*(d)* Năng lượng 3,06 nằm thấp hơn đỉnh của cái bướu ở 4. Một quả bóng sẽ phải ở một bên. Electron thì vẫn thường ở giữa, như ở trong những bức tường của Chương 2. Với nhiều hàm, năng lượng xuống đến 3,048.
:::

::: solution exr:gue-energy-against-density
*(a)* Các điểm nằm gần như trên một đường thẳng.

*(b)* Từ điểm đầu đến điểm cuối, độ dốc là $\log(76{,}0/6{,}2)/\log(75{,}6/0{,}054) = 0{,}35$. Năng lượng tốt hơn 1000 lần thì mật độ tốt hơn $1000^{0{,}35} = 11$ lần.

*(c)* Từ 6,2 xuống 1 phần trăm là 6,2 lần. Năng lượng cần $6{,}2^{1/0{,}35} = 180$ lần. Vậy bạn sẽ cần một sai số vào khoảng $3 \times 10^{-7}E_\mathrm{h}$.

*(d)* Chẳng hạn: "Theo đường này, một sai số $10^{-5}E_\mathrm{h}$ của năng lượng vẫn còn để lại 3 đến 4 phần trăm ở mật độ tại hạt nhân, vậy đừng lấy mật độ ấy từ hàm của chúng tôi."
:::

## Cho một buổi tối dài

::: hint exr:gue-how-much-is-right
Hãy bắt đầu từ @eq:gue-excess. Mọi mức từ mức thứ hai trở lên nằm ở $E_2$ hoặc cao hơn. Tổng thay đổi thế nào nếu bạn đặt $E_2$ vào chỗ của từng mức?
:::

::: solution exr:gue-how-much-is-right
*(a)* Trong @eq:gue-excess, mỗi dấu ngoặc ít nhất bằng $E_2 - E_1$. Vậy $E[\phi] - E_1 \ge (c_2^2 + c_3^2 + \cdots)(E_2 - E_1)$, và tổng trong dấu ngoặc là $1 - c_1^2$. Hãy chia cho $E_2 - E_1$.

*(b)* Xác suất của mọi trạng thái sai nhiều nhất là $0{,}0132/3 = 0{,}0044$, nên $c_1^2$ ít nhất là 0,9956. Giá trị tính được là $960/\pi^6 = 0{,}99856$. Lời hứa được giữ, và sự thật còn tốt hơn.

*(c)* Một đường cong đối xứng không có phần góp của trạng thái 2. Trạng thái đầu tiên có thể trộn vào là trạng thái thứ ba, với $E_3 - E_1 = 8$. Vậy xác suất của chúng nhiều nhất là $0{,}0132/8 = 0{,}0017$, và $c_1^2$ ít nhất là 0,9983.

*(d)* Sai số là 0,0756 và khoảng chênh là 0,375. Vậy xác suất của chúng nhiều nhất là 0,202, và $c_1^2$ ít nhất là 0,798. Giá trị tính được 0,957 lớn hơn thế nhiều.
:::

::: hint exr:gue-odd-state
Diện tích dưới tích của một hàm lẻ và một hàm chẵn bằng bao nhiêu? Những trạng thái nào của cái hộp là hàm chẵn?
:::

::: solution exr:gue-odd-state
*(a)* Các trạng thái có số thứ tự lẻ là hàm chẵn qua điểm giữa. Một phỏng đoán lẻ không có phần góp nào của chúng. Năng lượng của nó chỉ là trung bình của $E_2, E_4, \ldots$, và không mức nào trong đó thấp hơn $E_2$.

*(b)* $\phi = x - 3x^2 + 2x^3$ có độ dốc $1 - 6x + 6x^2$. Diện tích dưới bình phương của độ dốc là $\tfrac15$, và dưới bình phương của độ cao là $\tfrac1{210}$. Vậy $E/E_1 = 42/\pi^2 = 4{,}255$. Giá trị đúng là 4, và sai số là 6 phần trăm.

*(c)* Cái bậc phá vỡ tính đối xứng gương. Khi ấy các trạng thái không chẵn cũng không lẻ, nên một phỏng đoán lẻ có thể có phần góp của trạng thái thấp nhất. Lời hứa không còn. Bạn phải lấy giá trị riêng thứ hai của một ma trận (@sec:gue-higher-levels).
:::

::: hint exr:gue-your-own-bells
Hãy đi qua @ex:gue-two-bells từng dòng một và giữ năm chữ số. Để thử công thức xen phủ của bạn, trước hết hãy thay 0,2 và 1,3 vào.
:::

::: solution exr:gue-your-own-bells
Chúng tôi lấy 0,2 và 1,5.

*(a)* $S = 0{,}5173$, $H_{11} = -0{,}4136$, $H_{22} = 2{,}25 - 1{,}9544 = 0{,}2956$ và $H_{12} = 0{,}5173\,(0{,}5294 - 1{,}4712) = -0{,}4872$, tính bằng hartree.

*(b)* Phương trình là $0{,}7324E^2 - 0{,}3859E - 0{,}3596 = 0$. Nghiệm thấp hơn là −0,4851.

*(c)* Tỉ số là 3,30 so với 1, hình chuông rộng góp nhiều hơn.

*(d)* Nó kém 0,0007 $E_\mathrm{h}$, tức là 0,019 eV. Vài lựa chọn khác: 0,15 và 1 cho −0,4824; 0,25 và 2 cho −0,4827; còn 0,15 với 2 cho −0,4594. Ở gần chỗ tốt nhất, thung lũng phẳng, nên các số tròn cho kết quả tốt. Ra xa chỗ ấy, năng lượng tăng ngày càng nhanh.
:::

::: hint exr:gue-no-use
Hai viên gạch không xen phủ làm thành một ma trận có hai hàng. Hãy viết năng lượng thấp hơn của nó bằng @eq:eig-levels, và dùng $\sqrt{1 + x} \approx 1 + \tfrac x2$ khi $x$ nhỏ.
:::

::: solution exr:gue-no-use
*(a)* Khi độ ghép $H_{\phi\chi}$ bằng 0. Khi ấy cái bảng đã nằm trên đường chéo, và $E$ vẫn là năng lượng thấp nhất chừng nào $H_{\chi\chi}$ còn cao hơn nó.

*(b)* Với khoảng chênh $D = H_{\chi\chi} - E$, năng lượng thấp hơn là $E + \tfrac D2 - \sqrt{\tfrac{D^2}4 + H_{\phi\chi}^2}$. Căn này là $\tfrac D2\sqrt{1 + 4H_{\phi\chi}^2/D^2} \approx \tfrac D2 + H_{\phi\chi}^2/D$. Còn lại $E - H_{\phi\chi}^2/D$.

*(c)* Phần được lợi là $0{,}130^2/8{,}22 = 0{,}0021$, và $1{,}7765 - 0{,}0021 = 1{,}7744$. Hai kết quả khớp nhau.

*(d)* Một hàm có tính đối xứng không hợp: trạng thái 2 cho cái hộp có bướu ở giữa. Một hàm lặp lại cái đã có: hình chuông 0,21 bên cạnh hình chuông 0,20. Một hàm có năng lượng cao và độ ghép yếu: một hàm sin có nhiều gợn sóng trong cái hộp có bậc.
:::

::: hint exr:gue-learning-machine
Lần nào cũng vậy, hãy nhìn hàng thứ ba của danh sách trước khi nói gì về hàng thứ hai.
:::

::: solution exr:gue-learning-machine
*(a)* Quy tắc "thấp hơn là tốt hơn" là đủ, vì không có gì nằm thấp hơn năng lượng đúng. Cái mạng cần toán tử $\hat H$, và không cần ví dụ nào.

*(b)* Không. Con số in ra là trung bình trên một mẫu. Nó có sai số thống kê 0,0006, và nó nằm thấp hơn vạch 0,0007. Khoảng cách như thế là chuyện thường. Năng lượng trung bình *đúng* của hàm nằm phía trên vạch. Nếu một con số cứ nằm dưới vạch đến mười lần sai số của nó thì đó mới là dấu hiệu chương trình có lỗi.

*(c)* Năng lượng tốt. Theo @exr:gue-how-much-is-right, các trạng thái khác chỉ còn một xác suất nhỏ. Bạn không biết mật độ ở hạt nhân hay ở xa bên ngoài. Hãy đòi xem một trong những đại lượng này, ở vài giai đoạn của việc học.

*(d)* Mạng thứ nhất. Nếu cả hai chương trình có cùng $\hat H$ và không có lỗi thì trung bình thấp hơn thuộc về phỏng đoán tốt hơn, và 0,014 vào khoảng mười lần sai số của hiệu. Với một phương pháp không có nguyên lí này, con số thấp hơn cũng có thể là con số tệ hơn. (Thấp hơn là tốt hơn về năng lượng. Với những câu hỏi khác, hãy xem @mis:gue-right-everywhere.)
:::
