---
title: Hai con đường gặp nhau
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/04-both-roads-meet.md
source_hash: 09fc78f0
translator: agent:vi-2026-12
reviewed_by: ""
---

Sai lầm của bức tranh thứ nhất có tên: quá nhiều số hạng ion. Bức tranh thứ hai có sai lầm ngược lại: không có số hạng ion nào. Cách sửa ở ngay trong tầm tay. Chương 7 nói phải làm thế nào, vì chương ấy trộn một hàm thứ hai vào hàm thứ nhất.

## Hàm thứ hai cho bức tranh thứ nhất {#sec:pic-second-function}

Ta trộn thêm gì vào được? Còn một orbital nữa, là hiệu $\psi_-$. Hãy đặt *cả hai* electron vào đó rồi nhân ra:
$$ \psi_-(1)\,\psi_-(2) = \frac{[\mathrm{A}(1) - \mathrm{B}(1)]\,[\mathrm{A}(2) - \mathrm{B}(2)]}{2 - 2S} = \frac{I - C}{2 - 2S} . $$ {#eq:pic-second-function}
Các số hạng ion giữ dấu cộng, còn các số hạng cộng hoá trị mang dấu trừ (@fig:pic-second-function).

::: figure fig:pic-second-function {fig=q1-11-second-function width=1}
Bên trái, cả hai electron ở trong tổng: bốn ngọn đồi cùng dấu. Ở giữa, cả hai ở trong hiệu: các góc cộng hoá trị mang dấu kia. Bên phải, hàm thứ nhất trừ đi một ít hàm thứ hai: các góc ion nhỏ đi và các góc cộng hoá trị lớn lên.
:::

Đứng một mình thì hàm thứ hai này vô vọng. Ở 1,4 bohr, năng lượng của nó là +0,153 hartree. Hai electron ở đó sẽ nằm cao hơn hai nguyên tử tự do 31 eV. Nhưng một hàm trộn thì dùng được nó. Hãy *lấy* một ít hàm thứ hai *ra khỏi* hàm thứ nhất. Ở các góc ion, bạn lấy bớt một thứ khỏi một thứ. Ở các góc cộng hoá trị, bạn lấy đi một thứ âm, tức là cộng thêm. Đó là điều ta muốn.

Việc trộn cả những cách xếp electron như thế có một cái tên: **tương tác cấu hình**. Một cấu hình là một danh sách cho biết những orbital nào có electron.

## Mỗi con đường một lần trộn {#sec:pic-one-mixing}

Còn bức tranh thứ hai? Nó thiếu số hạng ion, vậy ta thêm vào một ít: $C + \lambda I$. Con số $\lambda$ còn để ngỏ, và năng lượng sẽ chọn nó.

::: figure fig:pic-both-roads {fig=q1-11-both-roads-meet width=1}
Hai con đường. Từ trên xuống: một orbital cho cả hai, rồi lấy bớt đi một phần của cấu hình thứ hai. Từ dưới lên: mỗi nguyên tử một electron, rồi thêm vào một phần của các số hạng ion. Hàm ở cuối đường là một. Con số 0,11 thuộc về các hàm có độ dài 1. Trong cấu hình thứ hai, các mảnh của một hàm như thế lớn gấp chừng năm lần, nên 0,11 của nó làm các hình tròn thay đổi nhiều hơn hẳn một phần mười.
:::

::: derivation der:pic-one-mixing (Hai con đường, một hàm)
*Bước 1. Con đường thứ nhất.* Trộn thêm cấu hình thứ hai với hệ số $c$, rồi gom theo $C$ và $I$:
$$ \frac{C + I}{2 + 2S} + c\,\frac{I - C}{2 - 2S} = \frac{1}{2 + 2S}\,\bigl[(1 + t)\,C + (1 - t)\,I\bigr], \qquad t = -c\,\frac{1 + S}{1 - S} . $$

*Bước 2. Con đường thứ hai.* $C + \lambda I$.

*Bước 3. So sánh.* Hai biểu thức là cùng một hàm, chỉ khác một hệ số đứng trước toàn bộ, khi
$$ \lambda = \frac{1 - t}{1 + t} . $$ {#eq:pic-lambda}

*Bước 4. Năng lượng quyết định.* Mỗi $t$ có một $\lambda$, và ngược lại. Vậy cả hai con đường đi qua cùng một tập hợp hàm. Nguyên lí biến phân tìm năng lượng thấp nhất trong tập hợp ấy. Đi từ phía nào nó cũng tìm thấy cùng một hàm, và cùng một năng lượng.
:::

Hãy nhìn hai đầu của @eq:pic-lambda. Với $t = 0$, tức là không trộn, $\lambda$ bằng 1: bức tranh thứ nhất. Với $t = 1$, $\lambda$ bằng 0: bức tranh thứ hai. Hai cuốn sách là hai điểm trên một đường thẳng, và hàm tốt nhất nằm giữa chúng.

Vì sao một lần trộn là đủ? Với hai electron, chỉ có bốn tích của A và B. Tổ hợp $\mathrm{A}(1)\mathrm{B}(2) - \mathrm{B}(1)\mathrm{A}(2)$ đổi dấu khi bạn đổi chỗ hai electron, vậy nó thuộc về triplet. Tổ hợp $\mathrm{A}(1)\mathrm{A}(2) - \mathrm{B}(1)\mathrm{B}(2)$ đổi dấu khi bạn đổi chỗ hai *nguyên tử*, vậy nó không giúp được gì cho một trạng thái như nhau ở hai bên. Còn lại hai, $C$ và $I$. Hai cuốn sách là hai cặp trục trên cùng một tờ giấy.

::: example ex:pic-small-table (Cả hai con đường bằng bút chì)
*Câu hỏi.* Hai con đường có cho cùng một con số không? Hãy lấy các nguyên tử giữ nguyên ở 1,4 bohr.

*Từ trên xuống.* Hai cấu hình có −1,0909 và +0,1532, không xen phủ, và $H_{12} = 0{,}1403$. Trung bình là −0,4689 và một nửa khoảng chênh là 0,6221. Vậy
$$ E = -\qty{0.4689}{} - \sqrt{\qty{0.6221}{}^2 + \qty{0.1403}{}^2} = -\qty{1.1066}{} . $$

*Từ dưới lên.* Hàm cộng hoá trị và hàm ion đã chuẩn hoá có −1,1055 và −1,0279, $H_{12} = -1{,}0727$, và một độ xen phủ lớn, $S_{12} = 0{,}9611$. Bây giờ @eq:pic-heitler-london không còn đủ nữa, và ta cần phương trình của Chương 7 cho các hàm xen phủ nhau:
$$ (\qty{-1.10547}{} - E)(\qty{-1.02795}{} - E) = (\qty{-1.07268}{} - \qty{0.96105}{}\,E)^2 . $$
Nghiệm thấp của nó là −1,1066.

*Có hợp lí không?* Có, đến chữ số cuối cùng. Trên con đường thứ nhất, năng lượng giảm 0,0156, còn trên con đường thứ hai là 0,0011. Hai bên khởi hành ở hai độ cao khác nhau và gặp nhau.
:::

@fig:pic-mix-by-hand cho bạn trộn bằng một con trượt. Hãy đi chậm từ đầu này sang đầu kia, và nhìn các góc cùng năng lượng.

::: figure fig:pic-mix-by-hand {fig=q1-11-mix-by-hand width=1 interactive=mix-by-hand}
Hãy kéo độ trộn từ bức tranh thứ nhất sang bức tranh thứ hai. Bên trái là các góc, bên phải là năng lượng ở ba khoảng cách. Điểm thấp nhất nằm giữa hai đầu, và ở xa thì nó dời về đầu của bức tranh thứ hai.
:::

## Nó ion đến mức nào? {#sec:pic-how-ionic}

::: example ex:pic-how-ionic (Trọng số ở chỗ tốt nhất)
*Câu hỏi.* Hàm trộn tốt nhất có bao nhiêu phần số hạng ion?

*Các con số.* Hãy để kích thước nguyên tử, khoảng cách và độ trộn đều đi đến giá trị tốt nhất của chúng. Chương trình tìm được $\zeta = 1{,}194$; 75,7 pm và độ sâu 4,03 eV. Cấu hình thứ hai có hệ số $c = -0{,}116$, và độ xen phủ của hai nguyên tử là $S = 0{,}667$.

*Phép tính.*
$$ t = \qty{0.116}{} \times \frac{\qty{1.667}{}}{\qty{0.333}{}} = \qty{0.58}{}, \qquad \lambda = \frac{1 - \qty{0.58}{}}{1 + \qty{0.58}{}} = \qty{0.26}{} . $$

*Đọc kết quả.* Các số hạng ion có trọng số bằng chừng một phần tư trọng số của các số hạng cộng hoá trị. Các bình phương có tỉ số $0{,}26^2 = 0{,}07$. Cấu hình thứ hai chỉ có $0{,}116^2 = 0{,}013$ bình phương của cấu hình thứ nhất.
:::

Vậy hydrogen "ion 7 phần trăm", hay nó là "99 phần trăm một orbital"? Cả hai con số đến từ *một* hàm. Chúng dùng hai hệ trục khác nhau. Và còn một lời cảnh báo nữa. Ở khoảng cách này, hai hàm $C$ và $I$ đã chuẩn hoá có độ xen phủ 0,92. Chúng gần như là cùng một hàm. Hỏi trong phân tử có bao nhiêu phần của hàm này và bao nhiêu phần của hàm kia thì cũng như hỏi một hoạ sĩ xem trong màu xám có bao nhiêu phần là xám nhạt.

Phép đếm theo hai nửa không cần trục nào, và bạn thấy nó trong @fig:pic-weights. Ở 1,4 bohr, cả hai electron ở cùng một nửa trong 50 phần trăm số lần nhìn với bức tranh thứ nhất, 36 phần trăm với bức tranh thứ hai, và 41 phần trăm với hàm trộn, tất cả đều với kích thước tốt nhất của mình. Hàm tốt nhất của chúng tôi, có nhiều số hạng, cho 42 phần trăm. *Sự thật nằm giữa hai cuốn sách*, ở đây thì gần như chính giữa. Ở xa thì tỉ lệ này về 0, và ở đó sự thật đứng về phía cuốn sách thứ hai.

::: figure fig:pic-weights {fig=q1-11-mixing-weights width=1}
Bên trái, hệ số của các số hạng ion, khi hệ số của các số hạng cộng hoá trị được lấy là 1. Bên phải, tỉ lệ số lần cả hai electron ở cùng một nửa. Kích thước tốt nhất ở từng khoảng cách.
:::

::: figure fig:pic-table-of-weights {fig=q1-11-small-table-of-weights width=1}
Bốn hàm trong một bảng, ở 1,4 bohr, mỗi hàm với kích thước tốt nhất của mình. Các con số ở các góc là trọng số, với số lớn nhất được lấy là 1.
:::

::: figure fig:pic-check-equal {fig=q1-11-check-equal-functions width=0.95}
Cho câu 1 của phần tự kiểm tra. Bốn bộ trọng số ở bốn góc.
:::

::: check chk:both-roads-meet
1. Hai trong bốn tờ giấy ở @fig:pic-check-equal là cùng một trạng thái. Hai tờ nào, và vì sao?
2. Với một hàm trộn, $t$ là 0,5. $\lambda$ lớn bao nhiêu, và tỉ số của các bình phương là bao nhiêu?
3. Ở thật xa, $c$ tiến đến −1 và $S$ tiến đến 0. Khi ấy $t$ và $\lambda$ là bao nhiêu, và điều này có nghĩa gì với hai nguyên tử tự do?
4. Một trang mạng viết: "Phép tính của chúng tôi cho thấy liên kết trong $\ce{H2}$ là ion 7 phần trăm." Bạn hỏi tác giả điều gì?
:::

Cả hai con đường kết thúc ở 4,03 eV. Đường cong đã biết nói 4,75. Ai giữ phần còn lại?
