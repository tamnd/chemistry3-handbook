---
title: Cái hộp phẳng
source: content/Q1-quantum-chemistry/02-waves-in-boxes/02-the-flat-box.md
source_hash: 94510568
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta hãy thử phương trình ở nơi đã biết trước câu trả lời. Một electron chạy trên một đoạn thẳng dài $L$. Giữa hai đầu không có gì kéo nó, nên $V = 0$. Ở hai đầu là hai bức tường mà không electron nào qua được.

Một bức tường không khoan nhượng làm gì với sóng? Ở ngoài, không bao giờ gặp electron, nên ở đó $\psi$ bằng không. Hàm sóng không có chỗ nhảy, vậy *ngay tại* tường nó cũng bằng không. Đó lại là sợi dây buộc hai đầu. Nhưng lần này, điều ấy được suy ra từ một thứ khác.

## Bốn bước đến các mức {#sec:box-four-lines}

::: derivation der:box-levels (Các mức của cái hộp phẳng) {lean="none: một hàm sin, hai điều kiện ở hai bức tường"}
*Bước 1. Sàn cho phép những đường cong nào?* Với $V = 0$, phương trình nói rằng ở mọi chỗ, độ cong bằng độ cao nhân với cùng một số âm. Chỉ sóng mới làm được thế. Hãy đặt gốc của $x$ ở tường trái. Đường cong xuất phát ở đó với độ cao bằng không, nên nó là sin chứ không phải cosin:
$$ \psi = A \sin\frac{2\pi x}{\lambda}. $$

*Bước 2. Tường phải đòi hỏi gì?* Hàm sin phải bằng không tại $x = L$. Cứ sau mỗi nửa sóng thì sin bằng không. Vậy trong hộp phải có một số nguyên nửa sóng, $L = j\lambda/2$, với $j = 1, 2, 3, \ldots$

*Bước 3. Những số nào bị bỏ ra?* Với $j = 0$, hàm bằng không ở mọi nơi. Thế thì chẳng có electron nào. Số $j$ âm cho đúng hàm ấy với dấu ngược lại, và đó vẫn là cùng một trạng thái. Trong các hình của chương này, ngọn đồi đầu tiên luôn dương.

*Bước 4. Năng lượng.* Đặt $\lambda = 2L/j$ vào @eq:box-motion.
:::

::: law law:box-levels (Các hàm sóng và các mức của cái hộp phẳng) {evidence=lab:box-the-dyes-of-kuhn lean="none: kết quả của phần suy ra ở trên"}
Electron trong cái hộp phẳng có tường cứng có các hàm sóng và các mức
$$ \psi_j = A\sin\frac{j\pi x}{L}, \qquad E_j = \frac{j^2h^2}{8m_\mathrm{e}L^2}, \qquad j = 1, 2, 3, \ldots $$ {#eq:box-levels}
:::

Đó là bài toán **hạt trong hộp**. Các năng lượng chính là năng lượng của @eq:orb-box trong P1. Vậy phương trình đã qua kì thi đầu tiên: trong trường hợp ta đã đặt vào, nó trả lại đúng cái ta đặt vào. Điều mới là bây giờ ta có cả hàm sóng, và từ đây ta sẽ dùng nó suốt.

::: example ex:box-constant (Một con số cho mọi cái hộp)
Với electron, hằng số là
$$ \frac{\const[6]{h}^2}{8 \times \const[6]{m_e}} = \qty{0.376}{eV.nm^2}. $$
Vậy cái hộp dài $L$ nanômét có các mức $0{,}376\,j^2/L^2$, tính bằng eV. Hộp 0,50 nm có mức thấp nhất ở $0{,}376/0{,}25 = 1{,}50$ eV. Với mức thứ ba của hộp 2 nm, ta được $0{,}376 \times 9/4 = 0{,}846$ eV.
:::

::: figure fig:box-box-functions-1-to-4 {fig=q1-02-box-functions-1-to-4 width=0.8}
Bốn hàm sóng đầu tiên của cái hộp 1 nm. Trục của mỗi hàm được dời lên vạch của mức ứng với nó. Các chấm là các nút.
:::

## Mức không phải là một chỗ {#sec:box-level-is-not-a-place}

Hình vẽ kiểu @fig:box-box-functions-1-to-4 có trong mọi cuốn sách về đề tài này. Nó tiện, và nó dễ làm ta hiểu lầm. Nó dùng hướng *lên trên* cho hai việc cùng một lúc.

Với các vạch ngang, lên trên là năng lượng. Với các đường cong, lên trên lại là giá trị của $\psi$. Còn hướng sang phải là vị trí trong hộp. Vì thế hình trông như một electron ở mức 4 đang chạy sát trần nhà. Làm gì có trần nhà nào. Cái hộp là một đoạn thẳng, có trái và phải, không có cao thấp. @fig:box-level-is-not-a-place tháo hình ấy ra.

::: figure fig:box-level-is-not-a-place {fig=q1-02-level-is-not-a-place width=1}
Bên trái: các năng lượng, ngoài ra không có gì. Vạch dài hay ngắn không có nghĩa gì. Ở giữa: một hàm sóng dọc theo hộp, trên trục riêng của nó. Bên phải: hình vẽ thường gặp, chồng cả hai lên nhau.
:::

Muốn biết electron ở đâu, hãy nhìn hình giữa. Muốn biết nó tốn bao nhiêu, hãy nhìn hình bên trái.

## Đếm nút {#sec:box-nodes}

Chỗ nào ở trong hộp mà $\psi$ bằng không thì gọi là một nút. Qua nút, hàm sóng đổi dấu.

::: derivation der:box-nodes (Số nút của hàm thứ $j$) {lean="none: các nghiệm của hàm sin"}
Hàm $\sin(j\pi x/L)$ bằng không ở chỗ $jx/L$ là số nguyên, tức tại $x = 0, L/j, 2L/j$ và cứ thế cho đến $L$. Cả thảy có $j + 1$ chỗ. Chỗ đầu và chỗ cuối là hai bức tường. Vậy ở trong còn lại $j - 1$ nút.
:::

Mỗi nút mới nhét thêm một nửa sóng vào hộp, và nửa sóng nào cũng phải cong hơn trước. Nhiều nút hơn thì năng lượng lớn hơn. Quy tắc này không cần sàn phẳng. Trong mọi cái giếng trên một đường thẳng, trạng thái thấp nhất không có nút nào, trạng thái kế tiếp có một nút, và cứ thế. Bạn có thể thấy vì sao. Hãy nâng $E$ từ từ trong @eq:box-pencil-form, và ở mọi chỗ đường cong đều cong hơn. Các nghiệm của nó vì thế lần lượt đi vào từ bên phải, và mỗi khi một nghiệm đến đúng bức tường thì có một mức. Gặp bài toán mới, hãy đếm nút trước. Khi ấy bạn biết mình đang có mức thứ mấy.

## Độ cao của sóng {#sec:box-normalize}

Phương trình không quan tâm đến $A$. Nhân đôi $\psi$ thì độ cong cũng gấp đôi, và hai vế vẫn bằng nhau. Vậy cái gì ấn định độ cao?

Một điều nằm ngoài phương trình. Trong P1, $\psi^2$ là mật độ của các chấm (@def:orb-density). Có một electron, và nó phải ở đâu đó. Vậy mọi xác suất cộng lại phải bằng một.

::: definition def:box-normalized (Đã chuẩn hoá) {lean="none: cách chọn hệ số đứng trước"}
**Sự chuẩn hoá** một hàm số trên đường thẳng là chọn độ cao sao cho diện tích dưới bình phương của nó bằng một. Hàm như thế gọi là *đã chuẩn hoá*:
$$ \int \psi^2\,\mathrm{d}x = 1. $$ {#eq:box-normalized}
Khi đó diện tích dưới $\psi^2$ giữa hai chỗ là xác suất tìm thấy electron ở khoảng giữa chúng.
:::

Với cái hộp, việc này xong ngay. Bình phương của sin trung bình bằng một nửa, mà hộp chứa một số nguyên nửa sóng. Vậy diện tích dưới $A^2\sin^2$ là $A^2L/2$ (@fig:box-normalize-by-area). Nó bằng một khi
$$ A = \sqrt{\frac{2}{L}}. $$ {#eq:box-height}

::: figure fig:box-normalize-by-area {fig=q1-02-normalize-by-area width=0.95}
Cùng một hàm, trước và sau. Bên trái, diện tích dưới bình phương bằng một nửa chiều dài hộp. Bên phải, hàm có thêm hệ số $\sqrt{2/L}$, và diện tích bằng một.
:::

Hãy nhìn đơn vị. $\psi^2$ là xác suất cho mỗi nanômét, nên đơn vị của nó là 1/nm. Trong hộp 1 nm, ở đỉnh các ngọn đồi nó lên đến 2 cho mỗi nm. Ở đây, một số lớn hơn một không phải là lỗi. Chỉ diện tích mới là xác suất.

::: figure fig:box-box-chances-1-to-4 {fig=q1-02-box-chances-1-to-4 width=0.95}
Bình phương của bốn hàm sóng đầu tiên trong hộp 1 nm. Mỗi vùng tô có diện tích bằng một. Mọi ngọn đồi đều cao 2 cho mỗi nm, và có $j$ ngọn đồi.
:::

## Xác suất của một đoạn {#sec:box-chance}

Khả năng tìm thấy electron ở khoảng giữa $a$ và $b$ là bao nhiêu? Hãy lấy diện tích dưới $\frac{2}{L}\sin^2(j\pi x/L)$. Vì $\sin^2 u = \frac12 - \frac12\cos 2u$, tích phân gồm một đường thẳng và một hàm sin:
$$ P(a, b) = \frac{b - a}{L} - \frac{1}{2\pi j}\left(\sin\frac{2\pi j b}{L} - \sin\frac{2\pi j a}{L}\right). $$ {#eq:box-chance}

Phần thứ nhất là điều mà một quả bóng lăn qua lăn lại sẽ cho: một phần mười của hộp có một phần mười xác suất. Phần thứ hai là do sóng.

::: example ex:box-middle-third (Một phần ba ở giữa)
Xác suất ở một phần ba giữa hộp là bao nhiêu? Ở đây $a = L/3$ và $b = 2L/3$.

Với $j = 1$, đó là sin của 240° và của 120°, bằng $-0{,}866$ và $0{,}866$. Vậy
$$ P_1 = \frac{1}{3} + \frac{\qty{1.7321}{}}{2\pi} = \qty{0.609}{}. $$
Với $j = 2$, đó là sin của 480° và của 240°, bằng $0{,}866$ và $-0{,}866$:
$$ P_2 = \frac{1}{3} - \frac{\qty{1.7321}{}}{4\pi} = \qty{0.196}{}. $$
:::

Ở trạng thái thấp nhất, cứ mười lần tìm thì sáu lần gặp electron trong một phần ba ở giữa. Ở trạng thái thứ hai, chính giữa là một nút, và mười lần chỉ gặp hai. Với @fig:box-chance-in-a-window, bạn đặt cửa sổ ở đâu tuỳ ý.

::: figure fig:box-chance-in-a-window {fig=q1-02-chance-in-a-window width=0.9 interactive=chance-in-a-window}
Một cửa sổ đặt lên bình phương của hàm sóng. Diện tích trong cửa sổ là xác suất. Trên trang web, bạn dời cửa sổ và chọn mức.
:::

Bây giờ cho $j$ lớn dần. Phần thứ hai của @eq:box-chance có $j$ dưới gạch phân số, nên nó tắt dần. Ở $j = 30$, một phần ba ở giữa có 0,333, như với quả bóng (@fig:box-many-nodes-one-third). Các ngọn đồi vẫn còn đó. Nhưng cửa sổ nào bạn mở được cũng chứa nhiều ngọn đồi, và chỉ còn lại giá trị trung bình. Thế giới của sóng trở thành thế giới của những quả bóng theo cách ấy: không phải ở một đường biên nào, mà từ từ, khi số nút tăng dần.

::: figure fig:box-many-nodes-one-third {fig=q1-02-many-nodes-one-third width=0.95}
Bình phương của hàm sóng với $j = 1$ và $j = 30$. Một phần ba ở giữa chứa 0,609 diện tích trong trường hợp đầu, và 0,333 trong trường hợp sau.
:::

## Chiều dài làm được nhiều nhất {#sec:box-length}

Hãy trở lại với dự đoán của bạn. $L$ đứng dưới gạch phân số và được bình phương. Dài gấp đôi thì năng lượng còn *một phần tư*. Nếu bạn viết "một nửa", bạn đã nghĩ đến bước sóng, vốn gấp đôi thật. Nhưng độ cong thì tính theo bình phương của nó.

Còn electron ở đâu? Vẫn ở giữa nhiều nhất. Hộp dài ra thì hàm sóng giãn ra và thấp xuống, còn hình dạng vẫn thế. Mọi cái hộp trông giống nhau, chỉ khác tỉ lệ (@fig:box-length-of-the-box).

::: figure fig:box-length-of-the-box {fig=q1-02-length-of-the-box width=0.9 interactive=length-of-the-box}
Các mức của ba cái hộp. Khoảng cách từ mức này đến mức kế tiếp co lại theo bình phương của chiều dài. Trên trang web, bạn tự tay kéo bức tường.
:::

::: check chk:box-flat
1. Một hàm sóng trong hộp 3 nm có năm nút ở bên trong. Đó là mức thứ mấy, bước sóng dài bao nhiêu, và năng lượng bằng bao nhiêu?
2. Hãy xếp bốn cửa sổ của @fig:box-check-area theo thứ tự xác suất từ nhỏ đến lớn. Trước hết hãy làm bằng mắt.
3. Có người chuẩn hoá một hàm sóng theo nanômét, rồi viết chiều dài theo picômét. $\psi$ thay đổi bao nhiêu lần?
4. Một người bạn nói: "Ở mức 2, electron không thể sang từ nửa trái đến nửa phải, vì nó không bao giờ ở chính giữa." Bạn trả lời thế nào?
:::

::: figure fig:box-check-area {fig=q1-02-check-area width=0.95}
Dùng cho câu hỏi thứ hai. Bốn cửa sổ rộng bằng nhau đặt lên bình phương của hai hàm sóng đầu tiên.
:::
