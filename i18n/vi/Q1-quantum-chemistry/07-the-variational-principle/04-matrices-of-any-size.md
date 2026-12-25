---
title: Ma trận cỡ nào cũng được
source: content/Q1-quantum-chemistry/07-the-variational-principle/04-matrices-of-any-size.md
source_hash: c5176b82
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai hàm tốt hơn một hàm. Vậy sao lại dừng ở hai? Mục này làm đúng việc ấy với ba hàm, với mười hai hàm, và cuối cùng với những hàm xen phủ nhau. Đây là mục dài nhất của chương, và là xưởng thợ cho phần còn lại của tập. Hãy đi qua nó với một cây bút chì, mỗi ngày một phần nếu bạn thích.

## Một hàm trở thành một danh sách {#sec:gue-list}

Một đường cong có vô số điểm. Một tờ giấy không chứa nổi chừng ấy. Nhưng nếu bạn thống nhất trước về vài viên gạch $\phi_1, \phi_2, \ldots, \phi_n$ thì một đường cong chỉ còn là một danh sách các con số: chừng này viên thứ nhất, chừng này viên thứ hai,
$$ \phi = c_1\phi_1 + c_2\phi_2 + \cdots + c_n\phi_n. $$
Hai người dùng cùng những viên gạch có thể gửi cho nhau một hàm bằng một dòng thư. Hàm trộn tốt nhất ở mục trước là (0,967; 0,255), và không cần nói gì thêm.

Còn toán tử thì thành gì? Nó nhận một hàm và trả lại một hàm. Trong ngôn ngữ của các danh sách, nó nhận một danh sách và trả lại một danh sách. Thứ làm được việc này, theo đúng tỉ lệ với từng con số, là một ma trận. F1 gọi ma trận là một cái máy cho các mũi tên. @fig:gue-grid cho thấy cách điền nó. Chỗ ở hàng $a$ và cột $b$ giữ một diện tích,
$$ H_{ab} = \int\phi_a\,\hat H\phi_b\,\mathrm{d}\tau, $$ {#eq:gue-element}
và nó hỏi: khi năng lượng nhìn vào hai viên gạch $a$ và $b$, chúng liên quan với nhau đến đâu?

::: figure fig:gue-grid {fig=q1-07-matrix-as-a-grid width=1}
Ma trận năng lượng là một bảng các diện tích. Hàng $a$ và cột $b$ gặp nhau ở một ô, và trong ô ấy là một diện tích làm từ hai viên gạch $a$ và $b$. Soi gương cái bảng qua đường chéo thì nó vẫn như cũ, vì diện tích $ab$ và diện tích $ba$ bằng nhau.
:::

Trên đường chéo là năng lượng của từng viên gạch khi đứng một mình. Bên ngoài đường chéo là các độ ghép. Nhiều độ ghép bằng 0, và nhìn ra điều này *trước* khi tính thì đỡ được hàng giờ.

::: example ex:gue-zero-elements (Ô nào để trống?)
Hãy lấy cái hộp có bậc, với các trạng thái 1, 2, 3 và 4 làm viên gạch. Độ ghép của $a$ và $b$ là 2 nhân với diện tích dưới $\psi_a\psi_b$ ở nửa phải.

*Viên 1 và viên 3.* Cả hai đối xứng qua điểm giữa, nên tích của chúng cũng thế. Diện tích của tích trên cả cái hộp bằng 0, và hai nửa bằng nhau. Vậy mỗi nửa bằng 0, và $H_{13} = 0$.

*Viên 1 và viên 2.* Viên thứ nhất đối xứng, còn viên thứ hai đổi dấu ở điểm giữa. Tích cũng đổi dấu. Hai nửa ngược dấu nhau, và một nửa đứng riêng thì không nhất thiết phải bằng 0.

*Quy tắc cho cái bậc này:* hai trạng thái ghép với nhau nếu một trạng thái có số lẻ và trạng thái kia có số chẵn. Vậy
$$ \frac{\mathsf{H}}{E_1} = \begin{pmatrix} 2 & -\qty{0.8488}{} & 0 & \qty{0.3395}{} \\ -\qty{0.8488}{} & 5 & -\qty{0.5093}{} & 0 \\ 0 & -\qty{0.5093}{} & 10 & -\qty{0.7276}{} \\ \qty{0.3395}{} & 0 & -\qty{0.7276}{} & 17 \end{pmatrix}. $$ {#eq:gue-step-matrix}
Trên đường chéo là $j^2 + 1$.
:::

::: check chk:gue-elements
1. @fig:gue-which-is-zero có ba cặp hàm trên một cái sàn phẳng có một cái bướu nhỏ ở giữa. Với cặp nào thì độ ghép qua cái bướu bằng 0? Hãy nêu lí do mà không dùng con số.
2. Một ma trận đối xứng có 12 hàng thì có bao nhiêu con số khác nhau?
3. Trong @eq:gue-step-matrix, các số trên đường chéo tăng nhanh, còn các số khác thì không. Với phần góp của các trạng thái cao, điều đó có nghĩa gì?
:::

::: figure fig:gue-which-is-zero {fig=q1-07-check-element width=1}
Cho câu 1 của phần tự kiểm tra. Ba cặp hàm, và một cái bướu trên sàn ở giữa cái hộp, vẽ thành một dải màu xám.
:::

## Xoay cho đến khi không còn gì {#sec:gue-turn}

Khi có nhiều viên gạch hơn, phép dẫn ra ở mục trước vẫn đúng từng chữ. Dời mỗi $c_a$ một chút, và đòi hỏi năng lượng không thay đổi. Bạn được một phương trình cho mỗi viên gạch, và tất cả gộp lại thành một dòng, $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$. Giá trị riêng thấp nhất là năng lượng của hàm trộn tốt nhất. Với hai hàng, một công thức cho ra nó. Với ba hàng, bạn sẽ phải giải một phương trình bậc ba, còn với mười hai hàng thì chẳng ai muốn thử.

Có một cách làm nhìn thấy được bằng hình. Với hai hàng, hàm trộn tốt nhất là một *lần xoay* 14,8° (@fig:gue-circle). Xoay xong, hai viên gạch mới không còn ghép với nhau nữa, và năng lượng của chúng nằm trên đường chéo. Vậy hãy làm như thế với một ma trận lớn: chọn hai hàng có ghép với nhau, và xoay hai viên gạch ấy cho đến khi độ ghép của chúng bằng 0. Rồi lấy cặp tiếp theo. Mỗi lần xoay làm hỏng một chút những gì bạn đã làm trước đó, nhưng phần còn sót lại cứ nhỏ dần đi.

::: example ex:gue-three-turns (Ba hàng, bằng cách xoay)
Hãy lấy ba viên gạch đầu của @eq:gue-step-matrix, như trong @fig:gue-turns.

*Xoay 1 và 2* một góc 14,75°. Đường chéo thành 1,7765; 5,2235 và 10. Các độ ghép với viên 3 bây giờ là −0,130 và −0,493.

*Xoay 2 và 3* một góc 5,8°. Đường chéo thành 1,7765; 5,1733 và 10,0503. Còn sót lại −0,013 và −0,129.

*Xoay 1 và 3* một góc 0,9°. Đường chéo là 1,7745; 5,1733 và 10,0523. Chỉ còn sót lại −0,013.

*Xoay 1 và 2* một lần nữa, một góc 0,2°. Các năng lượng là 1,7744; 5,1733 và 10,0523, và ngoài đường chéo không còn số nào lớn hơn 0,001. Sau mỗi lần xoay, tổng của đường chéo vẫn là 17 như lúc đầu.
:::

::: figure fig:gue-turns {fig=q1-07-solve-three-by-three width=1}
Ba hàng, xoay bốn lần. Màu của một ô cho biết con số trong ô lớn đến đâu. Mỗi lần xoay làm trống cặp ô được đánh dấu, và đường chéo nhận lấy những gì đã ở đó.
:::

Đây là một cách cũ và chắc chắn, và máy tính cũng làm theo kiểu ấy. @fig:gue-coloured vẽ một bảng có 12 hàng, trước và sau. Từ đây ta coi như đã có kết quả này. Khi tập này nói "giải ma trận", bạn luôn làm được bằng bút chì với hai hàng, bằng lòng kiên nhẫn với ba hàng, và bằng máy với nhiều hàng hơn.

::: figure fig:gue-coloured {fig=q1-07-coloured-matrix width=1}
Ma trận của cái hộp có một bậc với 12 viên gạch. Bên trái: lúc trước, với hoạ tiết của các ô trống. Bên phải: sau những lần xoay, theo các viên gạch mới. Mọi thứ đã nằm trên đường chéo, và ô đầu tiên giữ 1,7659.
:::

## Thêm một hàm nữa thì làm được gì {#sec:gue-more-functions}

Cái hộp có một bậc tốt lên được đến đâu? Năng lượng đúng là 1,765821 $E_1$.

| Số viên gạch | Năng lượng thấp nhất, $E_1$ | Còn cao hơn, $E_1$ |
| --- | --- | --- |
| 1 | 2,0000 | 0,2342 |
| 2 | 1,7765 | 0,0107 |
| 3 | 1,7744 | 0,0086 |
| 4 | 1,7678 | 0,0020 |
| 6 | 1,7665 | 0,0007 |
| 10 | 1,7660 | 0,0002 |

Cứ thêm một viên gạch thì năng lượng đi xuống, có lúc xuống nhiều, có lúc gần như không xuống. Nó không bao giờ đi lên. Chuyện này không cần may mắn.

::: theorem thm:gue-more-functions (Thêm một hàm) {lean="none: giá trị thấp nhất trên một tập lớn hơn; dự định làm trong giai đoạn Lean của tập"}
Nếu bạn thêm một hàm vào các viên gạch thì năng lượng thấp nhất của hàm trộn tốt nhất thấp đi hoặc giữ nguyên.
:::

::: proof thm:gue-more-functions
Mọi hàm trộn của các viên gạch cũ cũng là một hàm trộn của các viên gạch mới, với hệ số 0 cho viên thêm vào. Vậy hàm trộn cũ tốt nhất vẫn còn trong cuộc đua. Người thắng mới ít ra cũng tốt bằng nó.
:::

Một viên gạch không hợp thì chẳng thay đổi gì. Nếu độ ghép của nó với hàm trộn tốt nhất bằng 0 thì năng lượng giữ nguyên (@exr:gue-no-use). Còn một viên gạch lặp lại những gì bạn đã có thì cũng chẳng thay đổi gì, nhưng nó gây rắc rối. Điều này đưa ta đến dụng cụ cuối cùng.

## Những hàm xen phủ nhau {#sec:gue-overlap}

Cho đến giờ, các viên gạch đã làm sẵn cho ta một việc: tích của hai viên khác nhau có diện tích bằng 0. Các trạng thái của một cái hộp là như thế. Các hàm của nguyên tử thì không. Hãy đặt một hàm lên một hạt nhân và một hàm lên hạt nhân bên cạnh, và sẽ có một vùng ở đó cả hai đều lớn. Ngay trên một nguyên tử, hai hình chuông có bề rộng khác nhau cũng nằm chồng lên nhau.

Diện tích dưới tích ấy có tên riêng,
$$ S_{ab} = \int\phi_a\phi_b\,\mathrm{d}\tau, $$ {#eq:gue-overlap}
là **tích phân xen phủ**, gọi tắt là độ xen phủ. Với các hàm đã chuẩn hoá, nó nằm giữa −1 và 1. Bằng 1 nghĩa là hai hàm là một. Bằng 0 nghĩa là chúng không có gì chung. @fig:gue-overlap vẽ hai hàm rời xa nhau.

::: figure fig:gue-overlap {fig=q1-07-overlap-as-an-area width=1}
Hai hình chuông bằng nhau ở ba khoảng cách. Phần diện tích tô màu là tích của hai hàm, và độ lớn của nó là độ xen phủ. Khi hai hình rời xa nhau, độ xen phủ giảm về 0, nhưng không bao giờ mất hẳn.
:::

Sự xen phủ làm thay đổi điều gì? Chỉ mẫu số của phân số. Diện tích dưới $\phi^2$ không còn là $c_1^2 + c_2^2$. Các số hạng chéo ở lại:
$$ \int\phi^2\,\mathrm{d}\tau = c_1^2 + 2c_1c_2S_{12} + c_2^2. $$
Hãy đi lại @der:gue-two-equations với mẫu số mới này. Bây giờ khi dời $c_1$, vế trái cho $2c_1E + 2c_2S_{12}E$. Vậy hai phương trình là
$$ \begin{pmatrix} H_{11} & H_{12} \\ H_{12} & H_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E\begin{pmatrix} 1 & S_{12} \\ S_{12} & 1 \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix}. $$ {#eq:gue-two-with-overlap}

Mỗi nghiệm có một dòng như thế. Hãy đặt tất cả các danh sách hệ số cạnh nhau thành các cột của một ma trận $\mathsf{C}$, và tất cả các năng lượng lên đường chéo của một ma trận $\mathsf{E}$. Khi ấy một dòng ngắn nói hết mọi điều.

::: law law:gue-secular (Phép biến phân tuyến tính) {evidence=lab:gue-bells-for-hydrogen lean="none: độ dốc của một phân số, như trong der:gue-two-equations; dự định làm trong giai đoạn Lean của tập"}
Các hàm trộn tốt nhất của những hàm cho trước, và năng lượng của chúng, là nghiệm của
$$ \mathsf{H}\mathsf{C} = \mathsf{S}\mathsf{C}\mathsf{E}. $$ {#eq:gue-secular}
Ở đây $\mathsf{H}$ là ma trận của các tích phân năng lượng, $\mathsf{S}$ là ma trận của các độ xen phủ, mỗi cột của $\mathsf{C}$ là một hàm trộn, và $\mathsf{E}$ có các năng lượng trên đường chéo. Năng lượng thấp nhất bằng hoặc cao hơn mức thấp nhất của hệ.
:::

Đây là phương pháp **biến phân tuyến tính**. Gọi như vậy vì các hệ số đi vào hàm theo đường thẳng, mỗi hệ số chỉ một lần. Nó là động cơ bên dưới các Chương 10 đến 14. Với hai hàm, các năng lượng suy ra từ định thức. Một danh sách khác 0 chỉ là nghiệm của @eq:gue-two-with-overlap nếu
<!-- chb:allow U003 the overlap is a pure number times an energy -->
$$ (H_{11} - E)(H_{22} - E) - (H_{12} - ES_{12})^2 = 0. $$ {#eq:gue-determinant}

## Hai hình chuông, tính bằng tay {#sec:gue-two-bells}

Bây giờ ta làm được hydrogen với hai hình chuông mà không vặn núm nào. Ta chọn các bề rộng một lần rồi thôi: một hình chuông rộng với $g$ = 0,2 và một hình chuông hẹp với $g$ = 1,3. Ma trận tìm ra các độ cao. Các tích phân đến từ đúng những diện tích trong @der:gue-one-gaussian. Với hai hình chuông đã chuẩn hoá có số mũ $a$ và $b$, chúng là
$$ S_{ab} = \left(\frac{2\sqrt{ab}}{a + b}\right)^{3/2}, \qquad \frac{H_{ab}}{E_\mathrm{h}} = S_{ab}\left(\frac{3ab}{a + b} - 2\sqrt{\frac{a + b}{\pi}}\right). $$ {#eq:gue-bell-integrals}
Hãy thử chúng với $a = b = g$. Độ xen phủ là 1, và năng lượng là @eq:gue-bell-energy.

::: example ex:gue-two-bells (Hydrogen từ hai hình chuông)
*Độ xen phủ.* $2\sqrt{0{,}2 \times 1{,}3}/1{,}5 = 0{,}6799$, và luỹ thừa 3/2 của nó là $S$ = 0,5606.

*Các phần tử*, tính bằng hartree. $H_{11} = 0{,}3 - 0{,}7136 = -0{,}4136$. Đây là hình chuông rộng khi đứng một mình. $H_{22} = 1{,}95 - 1{,}8195 = +0{,}1305$. Hình chuông hẹp đứng một mình thì electron còn không bị giữ lại. Phần tử chung là $H_{12} = 0{,}5606\,(0{,}52 - 1{,}3820) = -0{,}4832$.

*Phương trình.* Thay chúng vào @eq:gue-determinant và xếp theo luỹ thừa của năng lượng. Với $E$ tính bằng hartree,
$$ \qty{0.6857}{}\,E^2 - \qty{0.2586}{}\,E - \qty{0.2875}{} = 0. $$

*Nghiệm thấp hơn* là $E = -0{,}4858$, và nghiệm kia là $+0{,}863$.

*Hàm trộn.* Hàng thứ nhất nói $(H_{11} - E)\,c_1 = -(H_{12} - ES)\,c_2$, tức là $0{,}0722\,c_1 = 0{,}2109\,c_2$. Vậy hình chuông rộng góp nhiều gấp 2,92 lần hình chuông hẹp.
:::

Hình chuông hẹp có năng lượng lớn hơn 0. Làm phỏng đoán cho nguyên tử thì nó còn tệ hơn là không có nguyên tử nào. Vậy mà nó đưa hàm trộn từ −0,4136 xuống −0,4858 $E_\mathrm{h}$, gần 2 eV. Nó không ở đó để làm một hàm tốt. Nó ở đó để sửa cái đỉnh, và hình chuông rộng mang nó đi. Hãy so với bảng ở @sec:gue-more-bells: hai hình chuông tốt nhất trong mọi cặp cho −0,48581. Các bề rộng của ta là những con số tròn, và ta chỉ mất 0,00001 $E_\mathrm{h}$. Lại là thung lũng có đáy phẳng.

## Làm cho vuông góc {#sec:gue-make-square}

Có con đường thứ hai đến đúng con số ấy, và nó cho thấy sự xen phủ *là* gì. Trong bức tranh các mũi tên, hai viên gạch không xen phủ là hai trục vuông góc. Hai viên gạch xen phủ là hai trục nghiêng về phía nhau (@fig:gue-lean). Độ xen phủ là cosin của góc giữa chúng, theo tích vô hướng của F1 (@sec:length-and-angle). Hai hình chuông của ta, với $S$ = 0,5606, làm thành một góc 56°.

::: figure fig:gue-lean {fig=q1-07-axes-that-lean width=1}
Các hàm vẽ thành những mũi tên có độ dài bằng một. Độ xen phủ là cái bóng của mũi tên này trên mũi tên kia. Với hai hình chuông có số mũ 0,2 và 1,3, cái bóng dài 0,561, và phần dựng đứng trên mũi tên thứ nhất dài 0,828.
:::

Vậy hãy trừ khỏi mũi tên thứ hai cái bóng mà nó đổ xuống mũi tên thứ nhất. Phần còn lại đứng vuông góc. Kéo dài nó cho đến khi độ dài lại bằng một:
$$ \phi_2' = \frac{\phi_2 - S\,\phi_1}{\sqrt{1 - S^2}}. $$ {#eq:gue-make-square}
Bây giờ bạn có hai viên gạch không xen phủ, và chúng làm ra được đúng những hàm trộn như trước. @fig:gue-square-steps đi qua từng bước.

::: figure fig:gue-square-steps {fig=q1-07-make-them-square width=1 interactive=make-them-square}
Hai trục nghiêng thành một cặp vuông góc. Bước 1: hai mũi tên. Bước 2: cái bóng của mũi tên thứ hai trên mũi tên thứ nhất. Bước 3: trừ cái bóng đi. Bước 4: kéo phần còn lại cho dài bằng một. Bên dưới, hai hình chuông đi qua đúng các bước ấy.
:::

::: example ex:gue-two-bells-again (Hai hình chuông, theo cách thứ hai)
*Các phần tử mới.* Thay @eq:gue-make-square vào các diện tích:
$$ H_{12}' = \frac{H_{12} - S H_{11}}{\sqrt{1 - S^2}}, \qquad H_{22}' = \frac{H_{22} - 2S H_{12} + S^2H_{11}}{1 - S^2}. $$
Với $S$ = 0,5606, căn là 0,8281. Tính bằng hartree, $H_{12}' = (-0{,}4832 + 0{,}2319)/0{,}8281 = -0{,}3035$ và $H_{22}' = (0{,}1305 + 0{,}5418 - 0{,}1300)/0{,}6857 = 0{,}791$.

*Các năng lượng.* Bây giờ không còn sự xen phủ, và @eq:eig-levels dùng được. Điểm giữa là 0,1886, và một nửa khoảng chênh là 0,6022. Vậy mức thấp hơn là
$$ \qty{0.1886}{} - \sqrt{\qty{0.6022}{}^2 + \qty{0.3035}{}^2} = \qty{0.1886}{} - \qty{0.6744}{} = -\qty{0.4858}{}. $$
Đây chính là năng lượng của @ex:gue-two-bells.
:::

::: pitfall pit:gue-near-copies (Hai viên gạch gần như giống hệt nhau)
Hãy lấy hai hình chuông có số mũ 0,20 và 0,21. Độ xen phủ của chúng là 0,99955. Phần dựng đứng là $\sqrt{1 - S^2} = 0{,}030$. Bạn tìm nó từ hiệu của hai số giống nhau ở ba chữ số đầu, rồi bạn lại chia cho nó. Một máy tính bỏ túi có ít chữ số sẽ cho kết quả vô nghĩa, và "năng lượng tốt nhất" thậm chí có thể rơi xuống thấp hơn năng lượng đúng. Nguyên lí không hỏng. Các diện tích của bạn mới hỏng. Vì lí do này, các chương trình canh chừng những độ xen phủ và loại bỏ những viên gạch lặp lại viên khác.
:::

::: check chk:gue-overlap
1. Hai hàm đã chuẩn hoá có $S$ = 1. Bạn nói được gì về phương trình ma trận?
2. Trong @ex:gue-two-bells, các hệ số có tỉ số 2,92 so với 1. Vì sao không được nói rằng electron ở trong hình chuông rộng trong $2{,}92^2/(2{,}92^2 + 1)$ của tất cả các lần đo?
3. Hai hàm bằng nhau trên hai nguyên tử bằng nhau có $H_{11} = H_{22}$. Hãy đoán $c_1$ và $c_2$, rồi chỉ ra rằng các năng lượng là $(H_{11} + H_{12})/(1 + S)$ và $(H_{11} - H_{12})/(1 - S)$.
4. Đơn vị của $S_{12}$ là gì, và đơn vị của $H_{12}$ là gì?
:::

Kết quả của câu 3 đáng một dòng trong sổ của bạn. Nhờ nó, phân tử H₂⁺ chỉ chiếm một trang (Chương 10).
