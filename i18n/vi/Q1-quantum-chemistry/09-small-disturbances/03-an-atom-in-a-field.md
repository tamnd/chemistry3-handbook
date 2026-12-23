---
title: Một nguyên tử trong trường
source: content/Q1-quantum-chemistry/09-small-disturbances/03-an-atom-in-a-field.md
source_hash: db4a2b80
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử hydrogen đứng trong một điện trường $\mathcal{E}$. Trường hướng theo $z$, và nó như nhau ở mọi chỗ trong nguyên tử. Nó đẩy proton về một phía và electron về phía kia. Ta để proton nằm yên ở gốc toạ độ. Với electron, trường là một cái sàn nghiêng trong không gian ba chiều,
$$ \hat H' = e\mathcal{E}z, $$ {#eq:nud-field}
trong đó $e$ là điện tích nguyên tố. Năng lượng thấp ở phía $z$ âm.

## Vì sao không có độ dời ở bậc một? {#sec:nud-no-first}

Hãy lấy trung bình của $z$ trong trạng thái thấp nhất. Đám mây của 1s hình cầu. Cứ mỗi chỗ có $+z$ lại có một chỗ có $-z$ mà electron cũng hay ở như thế. Vậy trung bình bằng 0, và bậc một biến mất.

Đó là một câu nói về hình dạng chứ không phải về kích thước. Một đám mây tròn không có đầu nào để bạn nắm mà kéo. Muốn nắm được nguyên tử, trường phải *tạo ra* hai đầu trước đã, rồi mới kéo chúng. Vậy trường đi vào hai lần. Vì thế độ dời tỉ lệ với bình phương, và vì thế quả bóng bay dương hay âm cũng không quan trọng.

::: figure fig:nud-cloud {fig=q1-09-cloud-in-a-field width=1}
Đám mây của một nguyên tử hydrogen khi không có trường (trái) và khi ở trong trường (phải), mỗi bên 1500 chấm. Trường ở bên phải bằng một phần hai mươi trường mà proton tạo ra ở cách nó một bohr. Đó là một trường khổng lồ, và chúng tôi chọn nó để bạn nhìn thấy được điều gì đó. Trong trường của @ex:nud-how-small, đám mây dời ít hơn 2600 lần.
:::

::: definition def:nud-polarizability (Độ phân cực hoá) {lean="none: một cái tên cho một hệ số"}
Trong một trường yếu, năng lượng của một nguyên tử không có lưỡng cực của riêng mình giảm theo bình phương,
$$ E - E_0 = -\tfrac12\,\alpha_\mathrm{p}\,\mathcal{E}^2, $$ {#eq:nud-polarizability}
và nó nhận một moment lưỡng cực dọc theo trường, $\mu = \alpha_\mathrm{p}\mathcal{E}$. Hệ số $\alpha_\mathrm{p}$ là **độ phân cực hoá** của nguyên tử.
:::

Hai phần của định nghĩa có *cùng* một con số ở trong, và một nửa ở đây chính là một nửa của @sec:nud-half. Một lưỡng cực $\mu$ trong trường có năng lượng $-\mu\mathcal{E} = -\alpha_\mathrm{p}\mathcal{E}^2$. Một nửa của nó đã được trả cho việc dời đám mây.

Độ phân cực hoá cho biết một nguyên tử mềm đến đâu. Đơn vị SI của nó, $\mathrm{C^2\,m^2/J}$, chẳng nói lên nhiều điều với ai. Vì thế người ta chia cho $4\pi\varepsilon_0$, và cái còn lại là một *thể tích*. Trong chương này ta luôn cho thể tích ấy, tính bằng $a_0^3$ hoặc bằng ångström khối. Một Å là 100 pm, và $a_0^3$ là 0,1482 Å³.

::: figure fig:nud-parabola {fig=q1-09-shift-is-a-square width=0.95}
Mức thấp nhất của hydrogen theo trường. Trường gấp đôi, độ dời gấp bốn. Dấu của trường không quan trọng.
:::

## Hydrogen mềm đến đâu? {#sec:nud-how-soft}

Bây giờ ta cần các tử số và các khoảng chênh. Với trường dọc theo $z$, hàm 1s chỉ được ghép với các hàm p hướng theo $z$, chứ không với s hay d. (Một hàm s cũng tròn như 1s, còn một hàm d có cùng một giá trị ở hai điểm đối nhau của nguyên tử. Giữa hai điểm ấy, $z$ nhân 1s đổi dấu, nên các phần triệt tiêu nhau.) Hãy bắt đầu với láng giềng gần nhất, 2p. Diện tích là $\int\psi_{1\mathrm{s}}\,z\,\psi_{2\mathrm{p}}\,\mathrm{d}\tau = 0{,}7449\,a_0$, và khoảng chênh là $\tfrac12 - \tfrac18 = \tfrac38$ hartree. Với @eq:nud-second-order và @eq:nud-polarizability, láng giềng này cho
$$ \frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = 2\times\frac{\qty{0.7449}{}^2}{3/8}\,a_0^3 = \qty{2.96}{}\,a_0^3. $$

Bây giờ đến các láng giềng khác. Trạng thái 3p thêm 0,40 và 4p thêm 0,13. Tất cả các trạng thái p mà electron còn được giữ lại cho 3,66. Đã hết chưa? Chưa. Một electron trong nguyên tử hydrogen cũng có thể có năng lượng cao hơn 0, và khi ấy nó tự do. Các trạng thái này cũng thuộc về bộ hàm đầy đủ. Chúng thêm 0,84 nữa. Tất cả là 4,50.

Một phần năm độ mềm của hydrogen đến từ những trạng thái mà electron không bị giữ lại. Điều đó nghe lạ, và nó là một phép thử tốt cho cách bạn nghĩ về tổng này. Không ai kéo electron ra ngoài cả. Đám mây mới hẹp hơn một chút ở một bên và rộng hơn một chút ở bên kia, đến mức không cách trộn nào của các trạng thái bị giữ làm được, và các trạng thái tự do giúp vẽ ra nó.

Có thể bạn không thích tổng này. Nó không có điểm cuối, và phần cuối của nó là một tích phân qua các trạng thái tự do. Có một con đường vòng tránh nó.

::: derivation der:nud-exact-cloud (Đám mây mới, không cần tổng) {lean="none: hai đạo hàm và một tích phân; dự định làm trong giai đoạn Lean của tập"}
Ta tính chiều dài bằng bohr và năng lượng bằng hartree. Khi ấy trường chỉ là một con số $F$, và $\hat H' = Fz$. Hàm 1s là $\psi_0 = \mathrm{e}^{-r}/\sqrt\pi$.

*Bước 1. Một phương trình cho toàn bộ thay đổi.* Gọi thay đổi của hàm là $\chi = c_1\psi_1 + c_2\psi_2 + \cdots$, với các phần góp của @eq:nud-shares. Cho $\hat H_0 - E_0$ tác dụng lên nó. Mỗi $\psi_j$ nhận thừa số $E_j - E_0$, và thừa số này triệt tiêu khoảng chênh ở mẫu số. Còn lại $-\sum_j H'_{j0}\,\psi_j$. Đó là hàm $-\hat H'\psi_0$, viết thành một tổng. Vậy
$$ (\hat H_0 - E_0)\,\chi = -Fz\,\psi_0. $$ {#eq:nud-one-equation}
Ta cần một hàm $\chi$ làm được điều này, và không cần tổng nào cả.

*Bước 2. Thử hàm đơn giản nhất biết nghiêng.* Với $\chi = f\psi_0$, lực hút của proton biến mất, và một phép tính ngắn cho
$$ (\hat H_0 - E_0)\,(f\psi_0) = \left(-\tfrac12\nabla^2f + \frac{\partial f}{\partial r}\right)\psi_0. $$ {#eq:nud-factor}
Với $f = z$, số hạng thứ nhất bằng 0 và số hạng thứ hai là $z/r$. Vậy ta được $\frac{z}{r}\psi_0$. Ta muốn $z\psi_0$. Chưa được.

*Bước 3. Thử lần nữa, với $f = rz$.* Bây giờ số hạng thứ nhất là $-2z/r$ và số hạng thứ hai là $2z$. Vậy ta được $\left(2 - \frac{2}{r}\right)z\,\psi_0$. Một nửa của cái này cộng với kết quả của bước 2 là $z\psi_0$, vì hai số hạng có $1/r$ triệt tiêu nhau. Vậy đáp án là
$$ \chi = -F\,z\left(1 + \frac{r}{2}\right)\psi_0. $$ {#eq:nud-new-cloud}

*Bước 4. Năng lượng.* Bậc hai là diện tích $\int\psi_0\,Fz\,\chi\,\mathrm{d}\tau$. Trong một đám mây tròn, trung bình của $z^2$ bằng một phần ba trung bình của $r^2$. Với 1s, trung bình của $r^2$ và $r^3$ là 3 và 7,5. Vậy
$$ E^{(2)} = -F^2\left(\frac{3}{3} + \frac12\cdot\frac{\qty{7.5}{}}{3}\right) = -\frac94F^2. $$ {#eq:nud-nine-quarters}
:::

Hãy so với $-\tfrac12\alpha_\mathrm{p}\mathcal{E}^2$, và bạn có kết quả
$$ \frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = \frac92\,a_0^3. $$ {#eq:nud-hydrogen}
Không nguyên tử trung hoà nào khác cho bạn một con số giản dị như thế. Nó chính xác với phương trình của Chương 5, trong đó proton là một điểm và đứng yên.

::: example ex:nud-hydrogen-in-a-field (Hai con đường và hai bức tường)
*Nếu bạn không tin cái mẹo vừa rồi thì 4,5 $a_0^3$ có hợp lí không?*

*Tổng.* 2,96 từ 2p, 0,70 từ mọi trạng thái bị giữ khác và 0,84 từ các trạng thái tự do cộng lại là 4,50. Đó là con đường thứ hai đến cùng một con số.

*Một bức tường ở dưới.* Mỗi phần của tổng đều dương. Vậy độ phân cực hoá lớn hơn phần của 2p, 2,96 $a_0^3$.

*Một bức tường ở trên.* Không khoảng chênh nào nhỏ hơn khoảng chênh đầu tiên, $\tfrac38$. Hãy đặt khoảng chênh ấy vào *mọi* phần. Khi ấy tổng các bình phương là trung bình của $z^2$, và nó bằng 1. (Các phần góp của một hàm cộng lại thành toàn bộ hàm, Chương 3.) Vậy độ phân cực hoá nhỏ hơn $2/\tfrac38 = 5{,}33\,a_0^3$.

*Theo đơn vị khác.* $4{,}5 \times 0{,}1482 = 0{,}667$ Å³.
:::

Hai bức tường này đáng giá hơn vẻ ngoài của chúng. Chúng chỉ cần khoảng chênh đầu tiên và một trung bình, không cần gì khác. Với một nguyên tử mà bạn không giải được, nhiều khi đó là tất cả những gì bạn có. Hãy đọc chúng theo chiều ngược lại nữa: khoảng chênh *trung bình* của hydrogen, đối với một trường, là $2/4{,}5 = 0{,}444$ hartree, tức là 12,1 eV. Nó lớn hơn khoảng chênh đầu tiên một chút, và nhỏ hơn năng lượng ion hoá một chút. Trong bài thực hành với số liệu, ý nghĩ đơn giản này sẽ xếp thứ tự mười nguyên tử.

::: figure fig:nud-pull {fig=q1-09-pull-the-cloud interactive=pull-the-cloud width=1}
Hydrogen trong một trường 0,03. Trái: hàm dọc theo $z$, khi có và khi không có trường. Giữa: moment lưỡng cực, một đường thẳng. Phải: năng lượng, một parabol.
:::

## Nhỏ đến mức nào? {#sec:nud-how-small}

::: example ex:nud-how-small (Mười triệu vôn trên mét)
*Một trường $10^7$ V/m tác dụng lên một nguyên tử hydrogen. Mức của nó xuống bao nhiêu, và đám mây dời bao xa?*

*Đơn vị của trường.* Ở khoảng cách một bohr, proton tạo ra một trường $5{,}142\times10^{11}$ V/m. Đó là đơn vị của ta. Trường bên ngoài là $F = 10^7/(5{,}142\times10^{11}) = 1{,}94\times10^{-5}$ của đơn vị ấy.

*Năng lượng.* $-\tfrac94F^2 = -8{,}5\times10^{-10}$ hartree. Nhân với 27,2114 eV thì được $-2{,}3\times10^{-8}$ eV.

*Moment lưỡng cực.* $4{,}5\,F = 8{,}8\times10^{-5}\,ea_0$. Vậy điểm giữa của đám mây đã dời $8{,}8\times10^{-5}$ bohr, hay 0,0046 pm. Đó là 4,6 fm, chừng năm lần bán kính của proton.
:::

Nguyên tử có kích thước chừng 100 pm, và đám mây của nó dời chưa đến một phần mười nghìn của kích thước ấy. Năng lượng thì bằng một phần triệu cái mà nhiệt cho một nguyên tử ở trong phòng. Vậy cái gì làm giấy nhảy?

Hai điều mà ta đã bỏ qua cho đến giờ. Thứ nhất là số nguyên tử. Một mẩu giấy có chừng $10^{19}$ nguyên tử, và tất cả cùng nghiêng về một phía. (Giấy còn có những phân tử vốn đã có hai đầu, và chúng xoay. Giấy cũng hơi ẩm, và điện tích có thể di chuyển trong hơi ẩm. Cả hai đều giúp sức, và chúng là những hiệu ứng khác.) Thứ hai, trường của quả bóng bay không như nhau ở mọi chỗ. Nó mạnh hơn ở gần quả bóng. Theo @eq:nud-polarizability, một nguyên tử có ít năng lượng hơn ở chỗ trường mạnh hơn. Vậy có một lực kéo nó về phía trường mạnh, và dấu của trường đã mất đi trong bình phương. *Vì thế* quả bóng dương hay âm đều kéo được giấy, và vì thế nó không bao giờ đẩy một mẩu không có điện tích.

## Nguyên tử mềm và nguyên tử cứng {#sec:nud-soft-hard}

Cái gì làm một nguyên tử mềm? Hãy nhìn vào tổng. Các tử số lớn lên khi đám mây rộng, vì ở đó $z$ lớn. Các mẫu số nhỏ khi mức trống đầu tiên ở gần. Những nguyên tử lớn có một electron được giữ lỏng lẻo thì có cả hai.

::: figure fig:nud-softness {fig=q1-09-size-and-softness width=1}
Mười nguyên tử với độ phân cực hoá của chúng. Cạnh của mỗi khối lập phương là căn bậc ba của thể tích. Helium là nguyên tử cứng nhất trong số đó, và potassium (kali) mềm hơn 200 lần. Các giá trị lấy từ cơ sở dữ liệu của bài thực hành với số liệu.
:::

@fig:nud-softness cho thấy điều này đi xa đến đâu. Helium có 0,21 Å³, và potassium có 43 Å³. Hãy nhìn hai hàng xóm argon (agon) và potassium. Thêm một electron và thêm một proton, và độ mềm tăng 26 lần. Electron mới ở xa bên ngoài và được giữ yếu, và nó làm gần hết việc nghiêng.

::: figure fig:nud-neighbours {fig=q1-09-why-the-neighbours-attract width=1}
Hai nguyên tử không có điện tích. Vào một khoảnh khắc, đám mây bên trái nghiêng, và trường của nó làm đám mây kia nghiêng theo. Hai đám mây hay nghiêng về cùng một phía hơn mức ngẫu nhiên.
:::

Một nguyên tử cũng nghiêng trong trường của một *nguyên tử bên cạnh*. Hai nguyên tử khí hiếm không có trường nào nếu tính trung bình, nhưng các electron của nguyên tử này cảm thấy các electron của nguyên tử kia đang ở đâu. Tích của hai trạng thái, mỗi nguyên tử một trạng thái, trộn vào trạng thái thấp nhất của cặp. Đó là một bậc hai có hai khoảng chênh ở mẫu số, và theo @sec:nud-always-down nó hạ năng lượng xuống. Vậy mọi nguyên tử có đám mây tròn đều hút nhau khi ở xa nhau. Tập P1 đã kể câu chuyện này với những đám mây biết nghiêng (@sec:clouds-that-lean). Tập Q7 sẽ tính nó. Chính cái bậc hai bé tí ấy giữ argon lỏng lại với nhau.

::: check chk:nud-field
1. Một trường hạ năng lượng của một nguyên tử xuống $10^{-9}$ eV. Một trường mạnh gấp mười thì làm gì?
2. Trong @fig:nud-check-softer có hai nguyên tử mô hình, mỗi nguyên tử có một electron và hai mức. Nguyên tử nào mềm hơn, và mềm hơn bao nhiêu lần?
3. Có người nói: "Bậc một bằng 0, vậy nguyên tử không cảm thấy trường." Chữ nào sai?
4. Trường hướng sang phải. Đám mây của electron nghiêng về phía nào, và lưỡng cực hướng về phía nào? (Một lưỡng cực hướng từ âm sang dương.)
:::

::: figure fig:nud-check-softer {fig=q1-09-check-softer width=0.95}
Cho câu 2 của phần tự kiểm tra. Nguyên tử A có khoảng chênh 10 eV và diện tích ghép 50 pm. Nguyên tử B có khoảng chênh 5 eV và diện tích ghép 100 pm.
:::

Tất cả những điều này dựa vào một khoảng chênh. Electron của hydrogen có mức đầu tiên cho riêng mình, và trong vòng 10 eV không có gì khác. Bây giờ hãy lên một mức, và xem ai sống ở đó.
