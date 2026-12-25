---
title: Những gì không thể cùng xác định
source: content/Q1-quantum-chemistry/03-states-and-operators/05-what-cannot-be-sharp-together.md
source_hash: bc5db959
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mức của cái hộp có năng lượng xác định và một đám mây rộng. Một sóng chạy có động lượng xác định và không có vị trí nào cả. Có trạng thái nào mà *cả hai* cùng xác định, vị trí và động lượng, hay không? Trong P1, ta đã nói là không (@sec:orb-cannot-lie-still), mà chưa nói được vì sao. Bây giờ thì ta nói được.

## Thứ tự của hai lần quay {#sec:ope-order}

Lấy một quyển sách và đặt trước mặt bạn. Quay nó một phần tư vòng quanh cái trục chỉ về phía bạn. Rồi quay nó một phần tư vòng quanh cái trục đi từ mặt bàn lên trên. Hãy nhớ nó nằm thế nào. Làm lại từ đầu, và làm đúng hai lần quay ấy theo thứ tự ngược lại. Quyển sách nằm khác đi (@fig:ope-order-matters).

::: figure fig:ope-order-matters {fig=q1-03-order-matters width=0.95}
Một quyển sách, hai lần quay, hai thứ tự. Kết cục không giống nhau.
:::

Tất và giày cũng thế. Cộng và nhân thì không: $3\times5 = 5\times3$. Còn với toán tử thì sao? Hãy thử hai toán tử của chương này, "nhân với $x$" và "lấy đạo hàm", trên cùng một hàm. Ta dùng $f = x^2$.

*$x$ trước, đạo hàm sau.* Bước thứ nhất cho $x^3$, bước thứ hai cho $3x^2$.

*Đạo hàm trước, $x$ sau.* Bước thứ nhất cho $2x$, bước thứ hai cho $2x^2$.

Hai kết quả hơn kém nhau $x^2$. Đó là chính hàm ấy! Hãy thử $f = x^5$: ở đây bạn được $6x^5$ và $5x^5$, và hiệu là $x^5$. Không phải do tình cờ. Quy tắc tính đạo hàm của một tích nói
$$ \frac{\mathrm{d}}{\mathrm{d}x}(xf) = f + x\frac{\mathrm{d}f}{\mathrm{d}x}. $$ {#eq:ope-product-rule}
Chữ $f$ đứng riêng là cái hiệu ấy, với hàm nào cũng vậy (@fig:ope-order-of-x-and-p).

::: figure fig:ope-order-of-x-and-p {fig=q1-03-order-of-x-and-p width=0.95}
Hai thứ tự trên hàm $x^2$. Đường thứ ba là hiệu của hai kết cục, và nó là chính hàm đã đi vào.
:::

Bây giờ hãy đưa vào thừa số $-\mathrm{i}\hbar$, thừa số biến đạo hàm thành động lượng. Làm $\hat p$ trước rồi $\hat x$, trừ đi thứ tự kia, thì còn lại $\mathrm{i}\hbar$ lần hàm ấy.

::: definition def:ope-commutator (Giao hoán tử) {lean="none: tên gọi của một cái hiệu"}
Với hai toán tử, hiệu của hai thứ tự là **giao hoán tử** của chúng,
$$ [\hat A, \hat B] = \hat A\hat B - \hat B\hat A. $$ {#eq:ope-commutator}
Toán tử đứng bên phải tác dụng trước. Với vị trí và động lượng theo cùng một hướng,
$$ [\hat x, \hat p] = \mathrm{i}\hbar. $$ {#eq:ope-x-and-p}
:::

Điều này trả lời câu hỏi của ta thế nào? Giả sử có một trạng thái với vị trí xác định $a$ và động lượng xác định $b$. Nó sẽ là hàm riêng của cả hai. Khi ấy $\hat x\hat p\psi = ab\,\psi$ và $\hat p\hat x\psi = ba\,\psi$, và hiệu sẽ bằng không. Nhưng hiệu ấy là $\mathrm{i}\hbar\psi$, và nó không bằng không. Vậy không có trạng thái nào như thế. Quy tắc tính đạo hàm của một tích cấm nó.

Nếu một giao hoán tử *bằng* không thì hai đại lượng có thể cùng xác định. Động lượng theo $x$ và vị trí theo $y$ là một cặp như vậy. Năng lượng và động lượng của một electron trên sàn phẳng cũng thế.

## Muốn hẹp thì cần nhiều {#sec:ope-narrow}

Không trạng thái nào có cả hai xác định. Vậy ta đến gần được bao nhiêu?

Hãy thử làm một cái bướu hẹp từ những sóng chạy. Một sóng thì có ở khắp nơi. Thêm một sóng thứ hai có bước sóng khác, và có những chỗ chúng giúp nhau, có những chỗ chúng triệt tiêu nhau. Với nhiều sóng, bạn có thể cho chúng triệt tiêu nhau gần như ở khắp nơi, trừ một chỗ (@fig:ope-narrow-needs-many). Chỗ ấy càng hẹp thì bạn càng cần nhiều bước sóng khác nhau. Mà mỗi bước sóng là một động lượng. Vậy một đám mây hẹp *chính là* một hỗn hợp rộng của các động lượng.

::: figure fig:ope-narrow-needs-many {fig=q1-03-narrow-needs-many width=0.95}
Một cái bướu hẹp và một cái bướu rộng, và xác suất của mỗi động lượng trong chúng. Ở hàng trên bề rộng còn một nửa, thì ở hàng dưới bề rộng gấp đôi.
:::

Âm thanh cũng vậy. Một tiếng vỗ tay thì ngắn và không có cao độ. Phải có một âm kéo dài, tai mới nghe ra một nốt rõ.

::: figure fig:ope-squeeze-one-widen-other {fig=q1-03-squeeze-one-widen-other width=0.95 interactive=squeeze-one-widen-other}
Một đám mây và các động lượng của nó. Trên trang web, bạn ép đám mây lại và nhìn đường cong kia.
:::

## Tích của hai độ trải {#sec:ope-product}

Với cái hộp, ta đã có sẵn các con số. Cho vị trí thì có @eq:ope-spread-of-box. Động lượng có trung bình bằng không, nên độ trải của nó là căn bậc hai của $\langle p^2\rangle$. Mà $\langle p^2\rangle = 2m_\mathrm{e}E$, tức là $(j\pi\hbar/L)^2$. Vậy
$$ \Delta p = \frac{j\pi\hbar}{L}. $$ {#eq:ope-box-momentum-spread}

::: example ex:ope-product (Ba cái tích)
Nhân hai độ trải với nhau. Chiều dài của hộp tự mất đi. Với các mức 1, 2 và 3,
$$ \pi \times \qty{0.18076}{} = \qty{0.568}{}, \qquad 2\pi \times \qty{0.26583}{} = \qty{1.670}{}, \qquad 3\pi \times \qty{0.27876}{} = \qty{2.627}{}, $$
mỗi số nhân với $\hbar$. Hộp dài hay hộp ngắn cũng có cùng ba con số ấy. Nếu bạn ép cái hộp lại thì một độ trải nhỏ đi, còn độ trải kia lớn lên.
:::

Mức 1 có tích nhỏ nhất, và các mức cao hơn có tích lớn hơn (@fig:ope-products-of-the-box). Hãy thử parabol: $\Delta x$ là $L/\sqrt{28}$, còn $\Delta p = \sqrt{10}\,\hbar/L$. Tích bằng 0,598. Dù thử hàm nào, bạn cũng không xuống dưới một nửa được.

::: figure fig:ope-products-of-the-box {fig=q1-03-products-of-the-box width=0.9}
Tích của hai độ trải ở mười mức đầu của cái hộp, theo đơn vị $\hbar$. Đường kẻ ở 0,5 là giới hạn.
:::

::: theorem thm:ope-uncertainty (Hệ thức bất định) {lean="none: chứng minh là một bình phương không bao giờ âm, ở đây viết cho hàm thực"}
Với vị trí và động lượng của một hạt theo cùng một hướng, trong mọi trạng thái,
$$ \Delta x\,\Delta p \ge \frac{\hbar}{2}. $$ {#eq:ope-uncertainty}
:::

Đây là **nguyên lí bất định**, và nó mang tên Werner Heisenberg. Ông đưa ra ý tưởng ấy năm 1927. Earle Hesse Kennard đưa ra dạng chính xác với hai độ trải, và chứng minh nó trong cùng năm ấy [@hilgevoord2016]. Với hàm thực, bạn chứng minh được nó bằng một bình phương.

::: proof
*Bước 1.* Đặt số không của $x$ ở vị trí trung bình. Khi ấy $\langle x\rangle = 0$, và $(\Delta x)^2$ là diện tích dưới đường $x^2\psi^2$. Ta gọi nó là $A$.

*Bước 2.* Động lượng trung bình của một hàm thực bằng không. Vậy $(\Delta p)^2 = \langle\hat p^2\rangle = -\hbar^2\int\psi\psi''\,\mathrm{d}x$. Tích $\psi\psi'$ có đạo hàm $\psi'^2 + \psi\psi''$, và nó bằng không ở hai đầu. Vậy diện tích dưới đường $-\psi\psi''$ bằng diện tích dưới đường $\psi'^2$. Ta gọi nó là $B$, và $(\Delta p)^2 = \hbar^2B$.

*Bước 3.* Lấy một số $s$ bất kì. Bình phương $(x\psi + s\psi')^2$ không bao giờ âm, nên diện tích của nó cũng không âm:
$$ A + 2s\int x\psi\psi'\,\mathrm{d}x + s^2B \ge 0. $$

*Bước 4.* Đạo hàm của $x\psi^2$ là $\psi^2 + 2x\psi\psi'$. Diện tích dưới nó bằng không, vì $x\psi^2$ bằng không ở hai đầu. Diện tích dưới đường $\psi^2$ là 1. Vậy diện tích dưới đường $x\psi\psi'$ là $-\tfrac12$. Đây chính là quy tắc đạo hàm của tích, @eq:ope-product-rule, đang làm việc.

*Bước 5.* Ta có $A - s + s^2B \ge 0$ với mọi $s$. Lấy $s = 1/(2B)$, nơi vế trái nhỏ nhất. Ta được $A - 1/(4B) \ge 0$, vậy $AB \ge \tfrac14$. Nhân với $\hbar^2$ rồi khai căn.
:::

Chứng minh này lấy một hàm thực. Còn một hàm có $\mathrm{i}$ thì sao? Hãy viết nó thành một ngọn đồi thực $f(x)$ nhân với một cái kim quay theo góc $\theta(x)$. Ngọn đồi cho $\Delta x$, và chứng minh đúng với $f$. Cái kim quay chỉ có thể làm tăng thêm độ trải của động lượng:
$$ (\Delta p)^2 = \hbar^2\int f'^2\,\mathrm{d}x + \hbar^2\,(\Delta\theta')^2. $$
Số hạng cuối là bình phương độ trải của $\theta'$, tức là góc quay trên mỗi đơn vị dài. Nó không bao giờ âm, nên hệ thức đúng với mọi hàm.

Khi nào thì tích bằng đúng một nửa? Khi bình phương ấy bằng không ở khắp nơi, $x\psi = -s\psi'$. Hàm làm được điều này là đường hình chuông $\mathrm{e}^{-x^2/2s}$. Bạn sẽ gặp nó ở Chương 4, là trạng thái thấp nhất của một cái lò xo.

::: example ex:ope-locked-in (Giữ một electron thì tốn bao nhiêu)
Bạn giữ một electron sao cho $\Delta x = 0{,}050$ nm, chừng cỡ một nguyên tử hydrogen. Khi ấy
$$ \Delta p \ge \frac{\const[6]{hbar}}{2 \times \qty{0.050}{nm}} = \qty{1.05e-24}{kg.m/s}. $$
Chia cho khối lượng, ta được độ trải của tốc độ, $1{,}16\times10^6$ m/s. Năng lượng chuyển động ít nhất là $(\Delta p)^2/2m_\mathrm{e}$, tức 3,8 eV, cho riêng một hướng này. Với ba hướng, đó là 11,4 eV.
:::

Đó là cái giá thứ nhất của Chương 1, bây giờ có một con số chính xác làm nền. Nguyên tử nhỏ thì đắt, vì một đám mây hẹp là tổng của nhiều sóng, và một số sóng trong đó có động lượng lớn.

## Electron của một nguyên tử đứng yên {#sec:ope-hydrogen-momentum}

Lấy một nguyên tử hydrogen nằm yên. Electron của nó nhanh đến đâu? Đến đây bạn đã biết rằng câu hỏi này hỏi về cả một danh sách xác suất. Chương 5 sẽ tìm ra hàm sóng của nguyên tử, và từ đó tính được xác suất của mỗi động lượng. Với $p$ theo đơn vị $\hbar/a_0$, nó là
$$ w(p) = \frac{32\,p^2}{\pi\,(1 + p^2)^4}. $$ {#eq:ope-hydrogen-momentum}
Đơn vị $\hbar/a_0$ bằng $1{,}99\times10^{-24}$ kg m/s, và electron có động lượng ấy chạy $2{,}19\times10^6$ m/s.

::: figure fig:ope-momentum-of-hydrogen {fig=q1-03-momentum-of-hydrogen width=0.9}
Xác suất của mỗi động lượng trong một nguyên tử hydrogen, tính ra. Diện tích cho đến $\hbar/a_0$ là 0,71.
:::

Đường cong bắt đầu từ không, có đỉnh ở 0,58 đơn vị, rồi có một cái đuôi dài. Trong 100 phép đo, 71 lần bạn được động lượng dưới một đơn vị, 97 lần dưới hai đơn vị. Trung bình của $p^2$ bằng đúng bình phương của một đơn vị, nên năng lượng chuyển động trung bình là $\hbar^2/2m_\mathrm{e}a_0^2 = 13{,}6$ eV. Đó là năng lượng chuyển động mà Chương 1 đã tìm ra bằng một cây thước của nó.

Vòng tròn của Bohr có mãi một tốc độ, $2{,}19\times10^6$ m/s. Nguyên tử thật có cả một danh sách, và con số của Bohr là căn bậc hai của trung bình bình phương trong danh sách ấy. Bạn sẽ làm việc với danh sách này ở @lab:ope-the-speed-of-one-electron.

## Không phải lỗi của dụng cụ {#sec:ope-not-the-instrument}

Bạn hay đọc thấy thế này: muốn nhìn một electron thì phải chiếu sáng nó, ánh sáng đá vào nó, và thế là bạn làm hỏng động lượng của nó. Chính Heisenberg đã giải thích bằng một cái kính hiển vi như vậy. Cú đá là có thật. Nhưng định luật mà ta vừa chứng minh không nói đến nó. Hãy đọc lại chứng minh. Trong đó không có ánh sáng, không có thấu kính và không có bàn tay nào. Chỉ có một hàm, độ trải của nó theo $x$, và độ trải của nó theo $p$.

Bạn có thể thử @eq:ope-uncertainty mà không bao giờ phải đo cả hai trên cùng một electron. Chuẩn bị 2000 cái hộp như nhau. Ở một nghìn hộp đầu hãy đo vị trí, ở các hộp còn lại hãy đo động lượng. Không electron nào bị đụng đến hai lần, nên không phép đo nào làm hỏng được phép đo khác. Hai độ trải mà bạn tìm được vẫn tuân theo định luật. Đó là tính chất của trạng thái, như độ ngắn là tính chất của tiếng vỗ tay.

Phép đo một đại lượng buộc phải gây ra gì cho đại lượng kia là một câu hỏi khác. Các nhà vật lí vẫn còn tranh luận về cách đúng để viết nó thành công thức [@hilgevoord2016]. Đừng lẫn hai chuyện ấy.

::: check chk:ope-limits
1. @fig:ope-check-not-the-instrument vẽ ba câu trên tường của một phòng thí nghiệm. Câu nào suy ra được từ @eq:ope-uncertainty?
2. $[\hat x, \mathrm{d}/\mathrm{d}x]$ làm gì với một hàm? Hãy để ý đến thứ tự.
3. Một electron được giữ trong 0,1 nm thay cho 0,05 nm. Năng lượng chuyển động nhỏ nhất của nó thay đổi thế nào?
4. Một viên bi 1 g có vị trí được biết đến một micrômét. Độ trải của tốc độ của nó có thể nhỏ đến đâu? Vì sao khi chơi bi không ai nhận ra định luật này?
:::

::: figure fig:ope-check-not-the-instrument {fig=q1-03-check-not-the-instrument width=0.95}
Cho câu hỏi thứ nhất. Ba người giải thích giới hạn ấy.
:::
