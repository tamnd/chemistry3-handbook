---
title: Lời giải
source: content/Q1-quantum-chemistry/09-small-disturbances/solutions.md
source_hash: b419d218
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nud-first
1. Bậc một cho 0,03 eV, vì trung bình của một hằng số là chính hằng số ấy. Đó cũng là đáp án chính xác. Một cái sàn cao thêm ở mọi chỗ không làm hàm nào thay đổi.
2. Mức 2 dời nhiều nhất. Đám mây của nó có một ngọn đồi ở $0{,}25L$, đúng ngay trên bướu. Độ dời là $0{,}2 \times 0{,}194 = 39$ meV, so với 20 meV của các mức 1 và 3.
3. Hai con số không thể cùng đúng. Bậc một nằm đúng ở mức thấp nhất hoặc ở trên nó. Nếu 0,5012 là một bậc một tính đúng thì mức đúng không thể là 0,5033. Nhìn các con số, bạn không biết được ai đã làm sai. Vậy hãy kiểm tra phép lấy trung bình trước, vì nó ít việc hơn.
4. Bằng 0. Mỗi nửa giữ một nửa đám mây, và $+0{,}05 - 0{,}05 = 0$. Nhưng năng lượng vẫn giảm, ở bậc hai, vì đám mây có thể nghiêng sang phải.
:::

::: answer chk:nud-second
1. Mỗi mức dời $0{,}02^2/0{,}5 = 0{,}0008$ eV, mức dưới đi xuống và mức trên đi lên. Với nhiễu loạn gấp ba thì nó lớn gấp chín, 0,0072 eV.
2. Nó đi lên. Láng giềng ở dưới cho $+0{,}1^2/1 = +10$ meV, và láng giềng ở trên cho $-0{,}1^2/2 = -5$ meV. Cộng lại là $+5$ meV.
3. Bậc một giữ nguyên, 0,100 eV, và bậc hai cũng thế, vì độ ghép đi vào dưới dạng bình phương. Chỉ đám mây thay đổi: nó nghiêng sang phải.
4. Không. Nó có một mức ở dưới, đẩy nó lên, và nhiều mức ở trên, đẩy nó xuống. Các khoảng chênh và các độ ghép quyết định bên nào thắng. Với hộp có sàn nghiêng, nó đi lên.
:::

::: answer chk:nud-field
1. Nó hạ năng lượng xuống $10^{-7}$ eV, gấp một trăm lần.
2. Nguyên tử B mềm hơn, gấp 8 lần. Diện tích ghép của nó lớn gấp đôi, cho thừa số 4, và khoảng chênh của nó bằng một nửa, cho thừa số 2.
3. Chữ "vậy". Bậc một bằng 0 chỉ nói rằng đám mây tròn không có đầu nào để kéo. Nguyên tử vẫn nhường, và đó là bậc hai.
4. Electron nghiêng sang trái, ngược chiều trường, vì điện tích của nó âm. Đầu âm ở bên trái, nên lưỡng cực hướng sang phải, dọc theo trường.
:::

::: answer chk:nud-equal
1. Nó làm mức ấy dời một bình phương nhỏ và không tách. Mức thứ hai của một cái hộp chỉ có một hàm, và không mức nào khác có cùng năng lượng.
2. Các mức của A rời nhau theo đường thẳng ngay từ đầu, nên chúng bằng nhau khi không có trường. Các mức của B bắt đầu nằm ngang rồi sớm thành đường thẳng, nên chúng gần bằng nhau. Các mức của C nằm ngang trên cả hình. Chúng ở xa nhau.
3. Các mức mới ở $-0{,}01$ và $+0{,}01$ eV. Trong mỗi mức mới, hệ ở mỗi trạng thái cũ với xác suất một nửa.
4. Trường chỉ ghép những hàm quay quanh trục $z$ theo cùng một cách. Vậy chín hàm rơi vào những nhóm nhỏ, và vài nhóm cho cùng một độ dời. Độ dời 0 đến ba lần, hai độ dời đến hai lần, và hai độ dời đến một lần.
:::

::: answer chk:nud-wrong
1. Trường hợp A có phần góp 0,05 và trường hợp C có phần góp 0,1. Ở đó bậc hai là tốt. Trường hợp B có hai mức bằng nhau, nên bạn cần ma trận. Ở trường hợp D, độ ghép lớn bằng khoảng chênh, và ở đây cũng chỉ có ma trận giúp được.
2. Dừng ở số hạng nhỏ nhất, 0,006. Sai số lớn chừng bằng số hạng này.
3. Lực đẩy giữa các electron tăng theo $Z$ và lực hút của hạt nhân tăng theo $Z^2$. Vậy với carbon, nhiễu loạn là một phần nhỏ hơn của toàn bộ, chừng một phần ba so với ở helium.
4. Rằng trong bài toán này nhiễu loạn không nhỏ. Hoặc có một mức ở gần, hoặc chuỗi đã bắt đầu tăng. Con số mới không tốt hơn con số cũ. Anh ấy nên đưa các trạng thái ở gần nhau vào chung một ma trận.
:::

## Những bước đầu tiên

::: solution exr:nud-quarter-bump
*(a)* Trạng thái 1 có ngọn đồi ở chính giữa, nên nó cảm thấy bướu nhiều nhất. Với cái bướu *hẹp*, trạng thái 2 cảm thấy ít nhất. Một cái bướu rộng chạm đến cả hai ngọn đồi của trạng thái 2, và bây giờ trạng thái 3 đứng cuối: chỉ ngọn đồi giữa của nó nằm trên bướu.

*(b)* Các tỉ lệ là 0,818; 0,500 và 0,394. Các độ dời là 81,8; 50,0 và 39,4 meV.

*(c)* Bước nhảy trước đây là $3 \times 0{,}3760 = 1{,}128$ eV. Nó thành $1{,}128 + 0{,}050 - 0{,}0818 = 1{,}096$ eV. Vạch dời về phía đỏ.

*(d)* Một nửa của 0,1 eV, tức là 50 meV. Một trạng thái có số lớn có nhiều ngọn đồi đến mức đám mây của nó trải đều, và cái bướu chiếm một nửa cái hộp.
:::

::: solution exr:nud-sign-of-a-shift
*(a)* Một cái bướu. Ánh sáng đỏ có ít năng lượng hơn, nên hai mức đã lại gần nhau. Trạng thái 2 có nút ở chính giữa và đứng yên. Vậy mức 1 đã đi *lên*.

*(b)* Sàn có một ngọn đồi ở giữa. Đám mây của trạng thái 1 đứng trên đó đúng bằng chỗ cao nhất của mình, còn đám mây của trạng thái 2 ở đó thì trống. Mức dưới đi lên, mức trên đứng yên, và mũi tên giữa chúng ngắn lại.

*(c)* Về phía xanh. Mức 2 lại đứng yên, nhưng bây giờ nó là mức dưới. Trạng thái 3 có một ngọn đồi ở giữa, nên mức 3 đi lên, và bước nhảy dài ra.
:::

::: solution exr:nud-argon-in-a-field
*(a)* $1{,}1127\times10^{-10} \times 1{,}664\times10^{-30} = 1{,}852\times10^{-40}\ \mathrm{C^2\,m^2/J}$.

*(b)* $\mu = 1{,}852\times10^{-40} \times 5\times10^7 = 9{,}26\times10^{-33}$ C m, hay 0,0028 D. Một phân tử nước không cần trường nào cũng có gấp gần 700 lần.

*(c)* Điện tích của đám mây là $18 \times 1{,}602\times10^{-19}$ C. Vậy đám mây đã dời $3{,}2\times10^{-15}$ m, ít hơn bán kính của hạt nhân.

*(d)* $\frac12 \times 1{,}852\times10^{-40} \times (5\times10^7)^2 = 2{,}3\times10^{-25}$ J, hay $1{,}4\times10^{-6}$ eV. Như thế nhỏ hơn 0,026 eV chừng 18 000 lần.
:::

::: solution exr:nud-dye
*(a)* Mức thứ nhất là $0{,}3760/1{,}2^2 = 0{,}2611$ eV. Bước nhảy là $(36 - 25) \times 0{,}2611 = 2{,}872$ eV, hay 432 nm.

*(b)* Trạng thái 5 có một ngọn đồi ở giữa hộp, còn trạng thái 6 có một nút ở đó.

*(c)* Mức 5 dời $-0{,}3 \times 0{,}145 = -0{,}043$ eV, và mức 6 dời $-0{,}3 \times 0{,}030 = -0{,}009$ eV. Bước nhảy thành $2{,}872 + 0{,}043 - 0{,}009 = 2{,}907$ eV, hay 427 nm. Vạch dời về phía xanh.

*(d)* Rằng màu là một *hiệu*. Cả hai mức đều đi xuống, nhưng mức dưới xuống nhiều hơn. Vậy ánh sáng cần nhiều năng lượng hơn.
:::

## Hai ý cùng một lúc

::: solution exr:nud-one-neighbour
*(a)* 0,010 eV. Một nửa đám mây đứng trên bên cao.

*(b)* $-0{,}4244 \times 0{,}02 = -0{,}00849$ eV.

*(c)* Khoảng chênh là 1,128 eV. Phần góp là $0{,}00849/1{,}128 = +0{,}0075$, và độ dời là $-0{,}00849^2/1{,}128 = -6{,}39\times10^{-5}$ eV. Khi phần góp dương, đám mây nghiêng sang trái, về bên thấp.

*(d)* Một láng giềng cho 96 phần trăm. Sàn có một bậc ở giữa, và một bậc đột ngột cần những sóng nhanh hơn so với một độ nghiêng thoai thoải. Vậy ở đây các trạng thái 4, 6 và tiếp theo làm nhiều hơn một chút so với ở sàn nghiêng, nơi một láng giềng đã cho 99,9 phần trăm.
:::

::: solution exr:nud-ring
*(a)* Đám mây như nhau ở mọi chỗ trên vòng. Cung chiếm phần $w/2\pi$ của vòng, nên độ dời là $hw/2\pi$. Trên đường chéo, mọi $M$ đều như thế.

*(b)* Trong độ ghép có hàm thứ nhất, đổi thành liên hợp phức của nó, nhân với hàm thứ hai. Tích ấy cho $\mathrm{e}^{-2\mathrm{i}\varphi}/2\pi$. Tích phân trên cung từ $-w/2$ đến $w/2$ chỉ để lại phần cosin:
$$ \frac{h}{2\pi}\int_{-w/2}^{w/2}\cos2\varphi\,\mathrm{d}\varphi = \frac{h}{2\pi}\sin w. $$

*(c)* Hai trạng thái có năng lượng bằng nhau, nên chúng trộn nửa này nửa kia. Tổng là $\cos\varphi/\sqrt\pi$ và hiệu là $\sin\varphi/\sqrt\pi$. Độ dời của chúng là $\frac{h}{2\pi}(w \pm \sin w)$. Với các con số, đó là 0,0634 eV cho cosin và 0,0002 eV cho sin.

*(d)* Hàm sin có một nút ở giữa chỗ bị thay đổi. Ở đó gần như không có đám mây, và bậc một không hỏi điều gì khác. Nhiễu loạn đã đặt lên mình một trong hai ngọn đồi của cosin và cái nút của sin.
:::

::: solution exr:nud-nucleus
*(a)* $R = 1{,}086\times10^{-15}/5{,}292\times10^{-11} = 2{,}05\times10^{-5}\,a_0$. Thể tích của quả cầu là $\tfrac43\pi R^3$, và nhân với $1/\pi$ thì được $\tfrac43R^3 = 1{,}15\times10^{-14}$. Trong chừng $10^{14}$ phép đo có một lần electron ở trong proton.

*(b)* Xác suất nhân với độ cao trung bình cho $\tfrac43R^3 \times \frac{0{,}3}{R} = 0{,}4\,R^2$. Đó là $1{,}68\times10^{-10}$ hartree, hay $4{,}6\times10^{-9}$ eV. Mức đi *lên*, vì ở trong quả cầu electron bị hút yếu hơn.

*(c)* Theo các đơn vị của nguyên tử có muon, bán kính lớn hơn 185,84 lần, nên $R^2$ tăng theo bình phương, và đơn vị năng lượng tăng thêm một lần nữa. Thừa số là $185{,}84^3 = 6{,}4\times10^6$. Độ dời là 0,029 eV, còn bản thân mức nằm ở −2528 eV.

*(d)* Hãy so độ dời với mức. Độ dời bằng $3\times10^{-10}$ lần mức ở hydrogen, và bằng $1{,}2\times10^{-5}$ lần mức ở nguyên tử có muon. Muon ở gần proton hơn nhiều và cảm thấy kích thước của nó mạnh hơn nhiều. Vì thế có thể đọc kích thước ấy từ phổ của nó chính xác hơn.
:::

::: solution exr:nud-charge-near-argon
*(a)* Hãy thay trường vào $-\frac12\alpha_\mathrm{p}\mathcal{E}^2$ với $\alpha_\mathrm{p} = 4\pi\varepsilon_0\alpha'$. Một trong hai thừa số $4\pi\varepsilon_0$ ở mẫu số bị triệt tiêu. Bình phương của $1/R^2$ là $1/R^4$.

*(b)* $\frac12 \times 0{,}001664 \times 1{,}440/0{,}4^4 = 0{,}0468$ eV, hay 4,5 kJ/mol. Năng lượng mang dấu âm. Ta dùng nanômét: 1,664 Å³ là 0,001664 nm³.

*(c)* Nó nhỏ hơn $2^4 = 16$ lần, 0,28 kJ/mol.

*(d)* Trong công thức này, dấu không quan trọng, vì trường được bình phương. Ở 300 pm nó cho 14,3 kJ/mol. Nhưng ở khoảng cách này, trường không còn như nhau trong cả nguyên tử nữa, và đám mây của ion và của nguyên tử bắt đầu chạm nhau. Khi ấy những lực khác xuất hiện, và lúc này ion nào thì có khác nhau.
:::

::: solution exr:nud-three-equal
*(a)* $M = 0$: 3s, 3p, 3d. $M = 1$: 3p, 3d. $M = -1$: 3p, 3d. $M = 2$: 3d. $M = -2$: 3d.

*(b)* Hai mức bằng nhau có độ ghép $\tfrac92F$ cho $\pm\tfrac92F$, với $M = 1$ và một lần nữa với $M = -1$. Các hàm có $M = \pm2$ không có bạn cặp, nên độ dời của chúng bằng 0.

*(c)* Các hàng của ma trận là $(0, a, 0)$, $(a, 0, b)$ và $(0, b, 0)$, với $a = 3\sqrt6F$ và $b = 3\sqrt3F$. Với giá trị riêng $\lambda$, hàng đầu và hàng cuối cho $\lambda c_1 = ac_2$ và $\lambda c_3 = bc_2$. Nếu $\lambda$ khác 0, hãy thay chúng vào hàng giữa: $\lambda^2 = a^2 + b^2 = 54F^2 + 27F^2 = 81F^2$. Vậy $\lambda = \pm9F$. Nghiệm thứ ba là $\lambda = 0$ với $c_2 = 0$ và $ac_1 + bc_3 = 0$.

*(d)* Năm vị trí: $-9F$ (một hàm), $-\tfrac92F$ (hai), 0 (ba), $+\tfrac92F$ (hai), $+9F$ (một). Tổng là chín.
:::

::: solution exr:nud-two-series
*(a)* Hydrogen: −0,500000; −0,505625; −0,505972; −0,506049. Helium: 54,42; 20,41; 24,70; 24,58 eV.

*(b)* Hydrogen: 0,011; 0,062; 0,22. Tỉ số tăng ngay từ đầu. Helium: 0,62; 0,13; 0,03, không kể dấu. Ở đây nó giảm.

*(c)* Helium. Với hydrogen, tỉ số sớm vượt quá một, và khi ấy các số hạng tăng. Điều đó không làm các số hạng đầu trở nên vô ích. Nó nói rằng bạn phải dừng, với trường này là ở số hạng thứ sáu.

*(d)* Nó không nói rằng nguyên tử không bền. Trong một trường, electron có thể thoát ra, và $F = 0{,}05$ không yếu hơn bao nhiêu so với trường phá được mức thứ nhất (@exr:nud-tear-off). Một tổng các luỹ thừa cho thấy một mức và im lặng về thời gian mà mức ấy tồn tại. Nó cũng im lặng về sai số của chính mình.
:::

## Cho một buổi tối dài

::: hint exr:nud-best-guess
Hai hàm $\psi_0$ và $z\psi_0$ không xen phủ nhau, và trung bình của $z^2$ là 1. Với câu (b), hãy dùng @eq:nud-factor với $f = z$, hoặc tính diện tích dưới bình phương độ dốc của $f$.
:::

::: solution exr:nud-best-guess
*(a)* $\int(1 + cz)^2\psi_0^2\,\mathrm{d}\tau = 1 + 2c \times 0 + c^2 \times 1$.

*(b)* Theo @eq:nud-factor, $(\hat H_0 - E_0)(1 + cz)\psi_0 = c\,\frac{z}{r}\psi_0$. Nhân với $(1 + cz)\psi_0$ rồi lấy tích phân. Phần có một $z$ bằng 0. Phần kia là $c^2$ nhân với trung bình của $z^2/r$, tức là một phần ba trung bình của $r$, và bằng $\frac13 \times \frac32 = \frac12$. Trường cho $F$ nhân với trung bình của $z(1 + cz)^2$, và đó là $2cF$. Rồi chia cho độ xen phủ.

*(c)* Với một trường nhỏ, $c$ nhỏ, và mẫu số gần bằng 1. Parabol $\tfrac12c^2 + 2cF$ thấp nhất ở $c = -2F$, với giá trị $-2F^2$. Hãy so với $-\tfrac12\alpha F^2$. Vậy độ phân cực hoá là $4\,a_0^3$, hay 89 phần trăm của 4,5.

*(d)* Không. Phỏng đoán có chứa hàm chính xác khi không có trường, ở $c = 0$, nên cả hai năng lượng bắt đầu từ cùng một giá trị. Trong trường, năng lượng của phỏng đoán nằm trên năng lượng đúng, nên mức xuống quá ít và độ phân cực hoá ra quá nhỏ. Hãy thêm $rz$ với một cái núm thứ hai. Theo @eq:nud-new-cloud, cách trộn tốt nhất của $z$ và $rz$ chính là cách trộn chính xác, và bạn được 4,5.
:::

::: hint exr:nud-fit
Bạn muốn viết $E = -\tfrac12 - AF^2 - BF^4$ thành một đường thẳng. Phép tính nào lấy $-\tfrac12$ đi, và phép tính nào để $A$ đứng lại mà không có luỹ thừa nào của $F$?
:::

::: solution exr:nud-fit
*(a)* Chuyển $\tfrac12$ sang vế kia rồi chia cho $F^2$: $(E + \tfrac12)/F^2 = -A - BF^2$. Vậy hãy vẽ vế trái theo $F^2$. Đường thẳng cắt trục đứng ở $-A$, và độ dốc là $-B$.

*(b)* −2,2500; −2,2506; −2,2519; −2,2536; −2,2556 và −2,2731.

*(c)* Từ điểm thứ hai đến điểm thứ năm, độ dốc là $(-2{,}2556 + 2{,}2506)/(0{,}000100 - 0{,}000016) = -59$. Chỉ cần chữ số cuối của năng lượng thứ hai thay đổi một đơn vị, con số này đã đổi 7. Nếu bạn bắt đầu đường thẳng ở −2,2500 thì điểm thứ năm cho $-0{,}0056/0{,}0001 = -56$. Chuỗi nói −2,25 và $-3555/64 = -55{,}5$. Vậy độ phân cực hoá là $2 \times 2{,}25 = 4{,}5\,a_0^3$.

*(d)* Đường thẳng có độ dốc −55,5 cho −2,2722 ở $F = 0{,}02$, còn điểm nằm ở −2,2731. Nó thấp hơn, vì số hạng tiếp theo của chuỗi không còn nhỏ nữa. Trong thương số, đó là $-4908F^4$, hay −0,0008.

*(e)* Năng lượng có tám chữ số. Ở $F = 0{,}002$, cả độ dời là $9{,}00\times10^{-6}$, nên một đơn vị ở chữ số cuối làm thương số đổi 0,0025. Phần mà bạn tìm là $55{,}5 \times 4\times10^{-6} = 0{,}0002$. Nó mất hút trong việc làm tròn.
:::

::: hint exr:nud-spring
Một bình phương $(x - x_0)^2$ cho $x^2$ và một số hạng có $x$. Phần còn lại không chứa $x$. Với câu (d), hãy nhớ rằng một đơn vị nguyên tử của hằng số lực là một hartree trên bohr bình phương.
:::

::: solution exr:nud-spring
*(a)* $\frac12k_\mathrm{f}x^2 - fx = \frac12k_\mathrm{f}(x - f/k_\mathrm{f})^2 - \frac{f^2}{2k_\mathrm{f}}$. Đó vẫn là cái lò xo ấy với một điểm giữa mới. Vậy mọi mức đi xuống $f^2/2k_\mathrm{f}$, và mọi khoảng cách giữa các mức giữ nguyên.

*(b)* Khoảng chênh là $\hbar\omega$. Vậy $E^{(2)} = -\frac{f^2\hbar/2m\omega}{\hbar\omega} = -\frac{f^2}{2m\omega^2}$. Với $\omega^2 = k_\mathrm{f}/m$, đó là $-\frac{f^2}{2k_\mathrm{f}}$. Bậc hai là chính xác.

*(c)* Lực là $e\mathcal{E}$, và độ dời là $-\frac{e^2\mathcal{E}^2}{2k_\mathrm{f}}$. Vậy $\alpha_\mathrm{p} = e^2/k_\mathrm{f}$. Lò xo càng cứng thì độ phân cực hoá càng nhỏ.

*(d)* Theo đơn vị nguyên tử, $k_\mathrm{f} = 1/4{,}5 = 0{,}222$ hartree trên bohr bình phương. Một đơn vị như thế là $4{,}3597\times10^{-18}/(5{,}2918\times10^{-11})^2 = 1557$ N/m. Vậy đó là 346 N/m.

*(e)* Lò xo kéo trở lại với một lực tăng theo khoảng cách, dù bạn đi xa đến đâu. Vì thế một lực không đổi chỉ dời điểm giữa. Proton thì kéo *yếu đi* khi electron ở xa hơn. Mỗi chút nghiêng làm chút nghiêng tiếp theo dễ hơn, và vì thế có thêm nhiều số hạng. Ở rất xa bên ngoài, lực kéo ấy yếu hơn trường.
:::

::: hint exr:nud-why-second-fails
Hai mức bằng nhau có độ ghép $b$ cho $\pm b$. Độ ghép của một hàm trộn chính là các độ ghép được trộn theo cùng cách ấy.
:::

::: solution exr:nud-why-second-fails
*(a)* Láng giềng có cùng năng lượng cho $-0{,}1^2/0$. Láng giềng kia thì vô hại: $-0{,}1^2/1 = -0{,}01$ eV.

*(b)* Trong hình, hai mức đứng ở cùng một độ cao, và một mũi tên dài 0,1 nối chúng. Mũi tên dài hơn khoảng cách. Bằng lời: công thức hỏi khoảng chênh cho bao nhiêu phần của láng giềng đi vào, mà ở đây không có khoảng chênh nào để giữ lại điều gì.

*(c)* Tổng của hai trạng thái, chia cho $\sqrt2$, nằm ở +0,1 eV, và hiệu nằm ở −0,1 eV. Độ ghép của tổng với mức thứ ba là $(0{,}1 + 0{,}1)/\sqrt2 = 0{,}1414$ eV. Với hiệu, nó bằng 0.

*(d)* Hiệu đứng yên ở −0,1000 eV. Tổng đi đến $0{,}1 - 0{,}02/0{,}9 = 0{,}0778$ eV, và mức thứ ba đi đến $1 + 0{,}02/0{,}9 = 1{,}0222$ eV. Sai số là 0,0005 eV.

*(e)* Trước hết là hai vạch ở 0 và một vạch ở 1. Rồi các vạch ở −0,1; +0,1 và 1. Ở bước cuối, vạch ở −0,1 đứng yên, và hai vạch kia rời nhau, mỗi vạch 0,022.
:::

::: hint exr:nud-tear-off
Độ dốc của $-1/r$ là $1/r^2$. Ở điểm cao nhất, hai độ dốc triệt tiêu nhau.
:::

::: solution exr:nud-tear-off
*(a)* Độ dốc $1/r^2 - F$ bằng 0 ở $r = 1/\sqrt F$. Độ cao ở đó là $-2\sqrt F$.

*(b)* $2\sqrt F = \tfrac12$ cho $F = \tfrac1{16}$. Đó là $3{,}2\times10^{10}$ V/m, và vị trí ở cách proton 4 bohr.

*(c)* $2\sqrt F = \tfrac18$ cho $F = \tfrac1{256}$, hay $2{,}0\times10^9$ V/m. Nói chung $2\sqrt F = \frac{1}{2n^2}$, nên $F = \frac{1}{16n^4}$. Các trạng thái cao bị phá rất dễ.

*(d)* Thứ nhất, bản thân mức cũng đi xuống trong trường. Vậy bạn cần một trường *mạnh hơn* để hạ ngọn đồi xuống đến nó. Thứ hai, electron có thể đi xuyên qua một ngọn đồi cao hơn năng lượng của nó (Chương 2). Vậy trong một trường *yếu hơn* nó cũng ra được, nếu bạn chờ. Còn điều thứ ba: điểm cao nhất là một cái đèo giữa hai sườn dốc lên. Đi qua một cái đèo hẹp tốn thêm năng lượng, và điều này lại đòi một trường mạnh hơn.
:::
