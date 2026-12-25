---
title: Hai hàm thì tốt hơn
source: content/Q1-quantum-chemistry/07-the-variational-principle/03-two-functions-are-better.md
source_hash: 9fc64409
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ là một bài toán không có sẵn đáp án. Sàn của cái hộp có một bậc. Ở nửa trái, sàn phẳng và ở mức 0; ở nửa phải, sàn cao hơn một khoảng bằng hai lần mức thấp nhất của cái hộp đơn giản (@fig:gue-step). Hãy nghĩ đến một phân tử có một đầu hút electron mạnh hơn đầu kia.

::: figure fig:gue-step {fig=q1-07-step-in-the-box width=1}
Một cái hộp có một bậc trên sàn. Nửa phải cao hơn $2E_1$, với $E_1$ là mức thấp nhất của cái hộp không có bậc. Đường nét đứt là hàm thấp nhất của cái hộp đơn giản. Bây giờ electron không còn lí do gì để giữ đối xứng.
:::

Bạn dự đoán thế nào? Ở bên trái electron trả ít hơn. Vậy đám mây phải nghiêng sang trái. Nhưng dồn hết nó vào nửa trái thì cũng đắt, vì nửa cái hộp có mức thấp nhất là $4E_1$. Đường cong tốt nhất phải là một sự dàn xếp giữa hai điều đó.

## Một hàm trộn có hai con số {#sec:gue-mixture}

Ta biết hai đường cong tốt cho một cái hộp, là trạng thái $\psi_1$ và $\psi_2$ của cái hộp đơn giản. Đường thứ nhất là một ngọn đồi ở giữa. Đường thứ hai có một ngọn đồi bên trái và một thung lũng bên phải. Hãy thêm một ít hàm thứ hai vào hàm thứ nhất. Ở bên trái, chúng cộng thêm vào nhau; ở bên phải, chúng triệt tiêu nhau một phần. Hàm trộn nghiêng sang trái, đúng như ta muốn (@fig:gue-mix-two):
$$ \phi = c_1\psi_1 + c_2\psi_2. $$ {#eq:gue-mixture}

Một ít là bao nhiêu? Ta có thể coi tỉ số $c_2/c_1$ là một cái núm. Nhưng cái núm này đặc biệt, và ta làm được tốt hơn. Hãy thay tổng ấy vào năng lượng trung bình rồi nhân ra. Có bốn diện tích xuất hiện. Hai diện tích chỉ thuộc về một hàm, và hai diện tích là của cả hai hàm:
$$ H_{11} = \int\psi_1\hat H\psi_1\,\mathrm{d}x, \qquad H_{22} = \int\psi_2\hat H\psi_2\,\mathrm{d}x, \qquad H_{12} = \int\psi_1\hat H\psi_2\,\mathrm{d}x. $$ {#eq:gue-elements}
Cái thứ tư là $H_{21}$, và nó bằng $H_{12}$. Hai hàm đã chuẩn hoá, và tích của chúng có diện tích bằng 0. Vậy năng lượng của hàm trộn là
$$ E = \frac{c_1^2H_{11} + 2c_1c_2H_{12} + c_2^2H_{22}}{c_1^2 + c_2^2}. $$ {#eq:gue-mixture-energy}

::: example ex:gue-step-elements (Ba con số cho cái bậc)
Ta tính theo đơn vị $E_1$ và lấy chiều dài của cái hộp làm đơn vị độ dài.

*$H_{11}$.* Chuyển động cho 1. Cái bậc cho 2 nhân với xác suất ở bên phải. Trạng thái thứ nhất đối xứng, nên xác suất này là một nửa. Tất cả là $1 + 1 = 2$.

*$H_{22}$.* Chuyển động cho $2^2 = 4$. Trạng thái thứ hai cũng có một nửa ở mỗi bên. Tất cả là $4 + 1 = 5$.

*$H_{12}$.* Chuyển động không cho gì, vì hai trạng thái thuộc về hai mức khác nhau. Cái bậc cho 2 nhân với diện tích dưới $\psi_1\psi_2$ ở nửa phải. Theo quy tắc cho tích của hai hàm sin, tích này là $\cos\pi x - \cos3\pi x$ (@fig:gue-element-area), và
$$ \int_{1/2}^{1}(\cos\pi x - \cos3\pi x)\,\mathrm{d}x = -\frac1\pi - \frac1{3\pi} = -\frac{4}{3\pi} = -\qty{0.4244}{}. $$
Vậy $H_{12} = 2 \times (-0{,}4244) = -0{,}8488$.
:::

(Bạn đã gặp $4/(3\pi)$ ở mục trước, trong năng lượng của hình chuông. Ở đây nó đến từ một hàm cosin, còn ở đó thì từ một hình chuông. Hai chuyện ấy không liên quan gì đến nhau.)

::: figure fig:gue-element-area {fig=q1-07-element-is-an-area width=1}
Một phần tử chung cho hai hàm sinh ra thế nào. Bên trái: hai hàm. Bên phải: tích của chúng. Trên cả cái hộp, hai phần diện tích của tích triệt tiêu nhau. Cái bậc chỉ tính nửa phải, và ở đó diện tích là −0,424.
:::

::: figure fig:gue-mix-two {fig=q1-07-mix-two width=1 interactive=mix-two}
Bạn trộn trạng thái thứ hai vào trạng thái thứ nhất. Bên trái: hàm trộn và hai phần của nó. Bên phải: năng lượng theo tỉ số $c_2/c_1$. Đường cong có một chỗ thấp nhất, và chỗ ấy không ở 0.
:::

## Chỗ thấp nhất mà không cần tìm {#sec:gue-secular-two}

Chỗ thấp nhất trong @fig:gue-mix-two ở đâu? Tại chỗ ấy, năng lượng không được thay đổi khi bạn dời $c_1$ một chút, và cũng không được thay đổi khi bạn dời $c_2$ một chút.

::: derivation der:gue-two-equations (Từ hai độ dốc đến một ma trận)
*Bước 1. Bỏ phân số.* Viết @eq:gue-mixture-energy thành
$$ E\,(c_1^2 + c_2^2) = c_1^2H_{11} + 2c_1c_2H_{12} + c_2^2H_{22}. $$

*Bước 2. Dời $c_1$ và giữ $c_2$.* Lấy độ dốc của cả hai vế. Ở vế trái, quy tắc tích cho hai số hạng: độ dốc của $E$ nhân với dấu ngoặc, và $E$ nhân với $2c_1$. Ở chỗ thấp nhất, độ dốc của $E$ bằng 0. Còn lại
$$ 2c_1E = 2c_1H_{11} + 2c_2H_{12}. $$

*Bước 3. Làm như thế với $c_2$:*
$$ 2c_2E = 2c_1H_{12} + 2c_2H_{22}. $$

*Bước 4. Chia cho 2 và viết cả hai thành một dòng:*
$$ \begin{pmatrix} H_{11} & H_{12} \\ H_{12} & H_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E\begin{pmatrix} c_1 \\ c_2 \end{pmatrix}. $$ {#eq:gue-two-by-two}
:::

Bạn đã biết dòng này. Đó là câu hỏi của Chương 9 trong F1: *mũi tên nào giữ nguyên hướng?* Hàm trộn tốt nhất là một [[eigenvector|vectơ riêng]] của bảng các diện tích, và năng lượng của nó là [[eigenvalue|giá trị riêng]]. F1 đã nhận cái bảng cho hai orbital như một món quà của tập này (@eq:eig-level-matrix). Đây là món quà ấy, kèm theo lí do: cái bảng sinh ra từ việc đi tìm chỗ thấp nhất.

Có hai giá trị riêng, vì độ dốc bằng 0 ở hai chỗ. Một hàm trộn là tốt nhất và một hàm trộn là tệ nhất. @fig:gue-circle vẽ cả hai. Một hàm trộn có $c_1^2 + c_2^2 = 1$ là một điểm trên một vòng tròn, và trong nửa vòng, năng lượng đi lên rồi đi xuống một lần.

::: figure fig:gue-circle {fig=q1-07-mixture-on-a-circle width=1}
Mỗi hàm trộn là một hướng. Bên trái: mũi tên $(c_1; c_2)$ trên một vòng tròn. Bên phải: năng lượng của hàm trộn theo góc của mũi tên. Chỗ thấp nhất ở 14,8°, và chỗ cao nhất ở xa thêm một góc vuông.
:::

::: example ex:gue-step-in-a-box (Cái hộp có một bậc, tính bằng tay)
*Cái bảng*, theo đơn vị $E_1$, có các hàng (2; −0,8488) và (−0,8488; 5).

*Các năng lượng.* Theo @eq:eig-levels, với điểm giữa ở 3,5 và một nửa khoảng chênh là 1,5,
$$ \frac{E}{E_1} = \qty{3.5}{} \pm \sqrt{\qty{1.5}{}^2 + \qty{0.8488}{}^2} = \qty{3.5}{} \pm \qty{1.7235}{}. $$
Hai năng lượng là 1,7765 và 5,2235. Kiểm tra: tổng của chúng là 7, đúng như trên đường chéo.

*Hàm trộn.* Hàng thứ nhất nói $2c_1 - 0{,}8488c_2 = 1{,}7765c_1$. Vậy $c_2 = 0{,}2633\,c_1$. Khi đã chuẩn hoá, mũi tên là (0,967; 0,255).

*Đám mây.* Xác suất để nó ở bên trái là $\tfrac12 + 2c_1c_2 \times 0{,}4244 = 0{,}709$.
:::

Thế có tốt không? Cái hộp có một bậc là một trong số ít trường hợp mà ta giải được chính phương trình, bằng hai mảnh phải khớp vào nhau ở chỗ cái bậc (Chương 2). Năng lượng đúng là $1{,}7658\,E_1$, và nó thấp hơn phần sàn cao ở $2E_1$. Vì vậy mảnh bên trái là một hàm sin, còn mảnh bên phải là một đường cong tắt dần. Xác suất đúng ở bên trái là 0,720. Trong 28 phần trăm số lần đo, electron ở bên phải, nơi mà một quả bóng có năng lượng ấy không thể có mặt. Nếu chỉ có trạng thái thứ nhất thì ta được 2, cao hơn 0,234. Với hai hàm, sai số là 0,011. Chỉ một con số $c_2$ đã xoá đi 95 phần trăm sai số.

Vậy là cả hai mức đã dời chỗ. Mức dưới đi từ 2 xuống 1,78, và mức trên đi từ 5 lên 5,22 (@fig:gue-push-apart). F1 gọi đó là quy tắc của sự ghép: sự ghép đẩy hai mức ra xa nhau. Bây giờ bạn thấy nó cũng là một kết quả của nguyên lí biến phân. Hàm trộn thấp nhất ít ra cũng tốt bằng hàm tốt hơn trong hai hàm khi đứng một mình. Nó không thể tệ hơn, vì "lấy hết hàm thứ nhất và không lấy gì của hàm thứ hai" cũng là một hàm trộn.

::: figure fig:gue-push-apart {fig=q1-07-two-levels-push-apart width=0.9}
Hai mức trước và sau khi trộn, theo đơn vị $E_1$. Bên trái là năng lượng của $\psi_1$ và $\psi_2$ trong cái hộp có bậc, ở giữa là hai hàm trộn. Bên phải là hai mức đúng thấp nhất, 1,766 và 5,170. Cả hai hàm trộn đều nằm cao hơn mức mà chúng thay mặt.
:::

::: check chk:gue-mixture
1. Bây giờ cái bậc nằm ở nửa *trái*. Trong bảng có gì thay đổi, và trong kết quả có gì thay đổi?
2. Hai hàm có $H_{11}$ = 2, $H_{22}$ = 5 và $H_{12}$ = 0. Hàm trộn tốt nhất là gì?
3. @fig:gue-which-side có hai cái hộp sàn không phẳng và ba đám mây. Đám mây nào thuộc về cái hộp nào, và đám mây nào không thuộc về hộp nào cả?
4. Có người chọn nhầm $c_2 = -0{,}2633\,c_1$. Năng lượng thấp hơn hay cao hơn 2? Hãy nói trước khi tính.
:::

::: figure fig:gue-which-side {fig=q1-07-check-mixture width=1}
Cho câu 3 của phần tự kiểm tra. Hai cái hộp có sàn không phẳng, và ba đám mây. Có một đám mây không thuộc về hộp nào trong hai hộp.
:::
