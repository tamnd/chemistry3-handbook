---
title: Trạng thái hay đường đi?
source: content/F1-mathematics-for-chemists/06-many-variables/03-state-or-path.md
source_hash: 53fb3545
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã viết gì ra trước khi đọc mục đầu tiên? Một mol khí tăng từ 10 L lên 20 L, và ở cả hai đầu nó đều ở 25 °C. Trên đường A, một bể nước giữ nó ở 25 °C. Trên đường B, trước hết nó được đun nóng ở áp suất không đổi, rồi nguội đi với pit-tông bị khoá. @fig:var-two-paths có cả hai đường trên bản đồ, và thêm đường thứ ba, C, trên đó khí được làm lạnh trước.

::: figure fig:var-two-paths {fig=f1-06-two-paths width=0.85}
Ba đường từ một trạng thái đến một trạng thái khác. Các đường mảnh là những đường có áp suất như nhau, như trong @fig:var-contour-map. Xanh lá: nhiệt độ được giữ nguyên. Tím: áp suất được giữ nguyên. Nâu đỏ: thể tích được giữ nguyên.
:::

Trên đường B, khí nóng đến 596 K, còn trên đường C, nó lạnh đến 149 K. Lúc cuối không còn lại gì của những điều ấy. Trên đường nào thì thể tích cũng tăng 10 L, áp suất cũng giảm 1,24 bar, và nhiệt kế cũng trở về 25 °C. Hãy bước vào phòng đúng lúc này và nhìn cái xi lanh bao lâu tuỳ thích. Bạn không thể tìm ra chất khí đã đi đường nào.

Bây giờ hãy hỏi nó đã thực hiện bao nhiêu công.

::: example ex:var-paths (Ba đường, ba công)
Lúc đầu khí có \qty{2.479}{bar} và lúc cuối có \qty{1.239}{bar}. Một lít nhân một bar là \qty{100}{J}.

*Đường A.* Công là diện tích dưới đường cong ở 25 °C, và @ex:are-work đã tìm được \qty{1718}{J}.

*Đường B.* Pit-tông chỉ di chuyển khi khí được đun nóng, và lúc ấy áp suất luôn là \qty{2.479}{bar}. Ta có $\qty{2.479}{bar} \times \qty{10}{L} = \qty{2479}{J}$. Pit-tông bị khoá thì không sinh công, nên lúc nguội không thêm gì cả.

*Đường C.* Pit-tông chỉ di chuyển ở đoạn cuối, dưới áp suất \qty{1.239}{bar}. Ta có \qty{1239}{J}.
:::

Đường B cho công gấp đôi đường C. Trong @fig:var-work-areas, bạn thấy điều ấy từ các diện tích, chưa cần đọc con số nào.

::: figure fig:var-work-areas {fig=f1-06-work-areas width=1 interactive=ways-and-work}
Vẫn ba đường ấy, với áp suất vẽ theo thể tích. Công là phần diện tích màu xanh lá. Hai đầu thì giống nhau ở cả ba hình, còn diện tích thì không.
:::

Còn nhiệt thì sao? Các hạt của khí lí tưởng không hút nhau. Toàn bộ năng lượng của chúng là chuyển động, nên năng lượng ấy phụ thuộc vào nhiệt độ chứ không vào gì khác. Nhiệt độ ở hai đầu như nhau, vậy khí có đúng bằng năng lượng lúc trước. Phần nó đã cho đi dưới dạng công hẳn đã vào dưới dạng nhiệt: 1718 J trên đường A, 2479 J trên đường B và 1239 J trên đường C. Nói theo cách của @eq:hea-first-law, $q$ và $w$ khác nhau trên từng đường, còn tổng $\Delta U$ của chúng thì bằng không trên cả ba.

## Đi một vòng {#sec:var-loop}

Tập P2 có một tên cho những đại lượng như thể tích, áp suất và năng lượng của khí: chúng là các hàm trạng thái (@sec:hea-constant-pressure). Mỗi trạng thái có một giá trị của chúng, cũng như mỗi điểm trên quả đồi có một độ cao. Công thì không như vậy. Không có công nào *ở trong* chất khí. Công là thứ đã đi qua ranh giới trong lúc đi đường. Vì vậy ta viết $\Delta V$ cho độ biến thiên của thể tích, nhưng không có thứ gì mà $w$ có thể là độ biến thiên.

Bạn thấy rõ nhất trên một đường quay về chỗ xuất phát. Hãy đi ra theo đường B rồi về theo đường A, như trong @fig:var-loop. Thể tích lại là 10 L, áp suất lại là 2,479 bar. Mọi hàm trạng thái đều có giá trị cũ. Nhưng lúc đi khí đã cho 2479 J, còn lúc về nó chỉ nhận 1718 J. Phần 761 J kia đã ra ngoài dưới dạng công, và 761 J nhiệt đã vào để bù lại. Hãy đi thêm một vòng, và bạn lại được 761 J.

::: figure fig:var-loop {fig=f1-06-loop width=0.65}
Lúc đi thì ở áp suất cao, lúc về thì trong bể nước 25 °C. Trạng thái trở lại như cũ, còn công thì cộng lại không bằng không. Nó là diện tích nằm trong vòng.
:::

Động cơ nhiệt biến nhiệt thành công chính bằng cách này. Nếu công là một hàm trạng thái thì mỗi vòng sẽ cho số không, và sẽ chẳng có máy hơi nước nào, cũng chẳng có nhà máy điện nào chạy bằng khí đốt.

## Hai thứ tự {#sec:var-two-orders}

Với chất khí, ta biết hết mọi thứ và vẽ được các diện tích. Nhưng giả sử có người chỉ đưa cho bạn công thức của một bước nhỏ. Từ đó bạn có nói được tổng có phụ thuộc vào đường đi hay không?

Câu trả lời nằm trong bảng chín áp suất. Hãy lấy bốn góc của nó, như trong @fig:var-mixed-order. Ở hàng trên, tại 18 L, áp suất tăng 92 mbar khi thêm 20 K. Ở hàng dưới, tại 22 L, nó chỉ tăng 76 mbar. Vậy chính phần tăng ấy đã thay đổi −16 mbar. Bây giờ hãy đi dọc các cột trước. Ở cột trái áp suất mất 244 mbar, và ở cột phải mất 260 mbar. Hai độ biến thiên này cũng chênh nhau −16 mbar.

::: figure fig:var-mixed-order {fig=f1-06-mixed-order width=0.78}
Bốn góc của bảng, tính bằng bar, và các độ biến thiên giữa chúng, tính bằng mbar. Hãy so sánh hai hàng, hoặc so sánh hai cột.
:::

Có phải ngẫu nhiên không? Không. Cả hai lần bạn đều đã tính cùng một tổng từ cùng bốn con số, $1{,}172 - 1{,}096 - 1{,}432 + 1{,}340$. Bạn chỉ đặt dấu ngoặc ở chỗ khác. Hãy chia cho hai bước, 20 K và 4 L, và bạn có độ dốc của một độ dốc, −0,20 mbar cho mỗi kelvin và mỗi lít.

::: theorem thm:var-schwarz (Thứ tự không quan trọng) {lean="none: một quy tắc của phép tính vi phân mà thư viện Mathlib đã có, và các chứng minh của tập này dùng nó"}
Cho $f$ phụ thuộc vào $x$ và $y$, và cho độ dốc của các độ dốc của nó không có bước nhảy nào. Khi đó
$$ \left(\frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right)_y\right)_x = \left(\frac{\partial}{\partial x}\left(\frac{\partial f}{\partial y}\right)_x\right)_y. $$ {#eq:var-schwarz}
:::

::: proof
Lấy một hình chữ nhật nhỏ có các cạnh $\Delta x$ và $\Delta y$. Cộng các giá trị của $f$ ở bốn góc, hai giá trị với dấu cộng và hai với dấu trừ, như trong bảng. Hãy đặt dấu ngoặc theo hàng rồi chia cho $\Delta x$ và $\Delta y$. Khi các bước nhỏ dần, bạn được vế trái của @eq:var-schwarz. Hãy đặt dấu ngoặc theo cột, và bạn được vế phải. Tổng ấy là một con số, nên hai vế bằng nhau. Muốn được phép cho các bước nhỏ dần theo thứ tự nào cũng được thì cần điều kiện về các bước nhảy, và math3:N2 trình bày đầy đủ phần này.
:::

Hãy thử với thể tích của khí, $V = nRT/p$. Độ dốc của nó theo $T$ là $nR/p$, và độ dốc của độ dốc này theo $p$ là $-nR/p^2$. Theo thứ tự kia, độ dốc theo $p$ là $-nRT/p^2$, và độ dốc của độ dốc này theo $T$ lại là $-nR/p^2$.

## Một phép thử cho một bước nhỏ {#sec:var-exact}

Bây giờ hãy lấy $T$ và $p$ làm hai tay điều khiển, rồi viết hai bước nhỏ cạnh nhau: thể tích tăng bao nhiêu, và khí thực hiện bao nhiêu công. Bước thứ nhất là một biến thiên toàn phần như @eq:var-total. Bước thứ hai là $p$ nhân với bước thứ nhất.
$$ \mathrm{d}V = \frac{nR}{p}\,\mathrm{d}T - \frac{nRT}{p^2}\,\mathrm{d}p, \qquad p\,\mathrm{d}V = nR\,\mathrm{d}T - \frac{nRT}{p}\,\mathrm{d}p. $$ {#eq:var-two-steps}
Trông chúng giống nhau. Mỗi bước là một con số nhân $\mathrm{d}T$ cộng với một con số nhân $\mathrm{d}p$. Nhưng chỉ một trong hai là đến từ một mặt.

::: definition def:var-exact (Vi phân chính xác) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho $a$ và $b$ phụ thuộc vào $x$ và $y$. Bước nhỏ $a\,\mathrm{d}x + b\,\mathrm{d}y$ là một **vi phân chính xác** nếu có một đại lượng $f$ mà bước nhỏ ấy là biến thiên toàn phần của nó. Khi đó $a$ là độ dốc của $f$ theo $x$, và $b$ là độ dốc của $f$ theo $y$.
:::

Nếu có một $f$ như thế thì độ dốc của $a$ theo $y$ và độ dốc của $b$ theo $x$ là hai vế của @eq:var-schwarz. Vậy chúng bằng nhau:
$$ \left(\frac{\partial a}{\partial y}\right)_x = \left(\frac{\partial b}{\partial x}\right)_y. $$ {#eq:var-exact-test}
Nếu chúng không bằng nhau thì không có $f$ nào cả. Bạn khỏi phải đi tìm.

::: derivation der:var-work (Không hàm nào cho được công)
1. Lấy công của một bước nhỏ từ @eq:var-two-steps. Ở đây $a = nR$ và $b = -nRT/p$.
2. Trong $a$ không có $p$, nên độ dốc của nó theo $p$ bằng 0.
3. Độ dốc của $b$ theo $T$ là $-nR/p$. Với mọi chất khí, nó khác 0.
4. Vậy phép thử không đạt ở mọi trạng thái. Không có đại lượng nào của $T$ và $p$ mà độ biến thiên của nó là công.
:::

::: lean der:var-work
**Một máy tính đã kiểm tra điều này.** Lean lấy một hình chữ nhật các nhiệt độ và áp suất, nhỏ bao nhiêu tuỳ ý, rồi kiểm tra rằng trên đó không có đại lượng nào có hai độ dốc $nR$ và $-nRT/p$. Cách làm của nó hơi khác trong bài. Giả sử có một đại lượng như thế, và hãy làm khí ấm lên từ một nhiệt độ đến một nhiệt độ khác. Khi đó đại lượng ấy thay đổi một lượng bằng $nR$ nhân với bước, ở mọi áp suất. Vậy độ biến thiên này không phụ thuộc vào áp suất. Nhưng ở hai nhiệt độ thì hai độ dốc theo áp suất lại khác nhau, và hai điều ấy không khớp với nhau. Khí lí tưởng được đưa vào nguyên như thế, và giả thiết rằng áp suất bên ngoài luôn bằng áp suất của khí cũng vậy.
:::

@fig:var-exact-test có hai bước trong một bảng. Thể tích thì đạt, và phải như thế.

::: figure fig:var-exact-test {fig=f1-06-exact-test width=1}
Phép thử của @eq:var-exact-test cho thể tích và cho công, với $T$ và $p$ là hai tay điều khiển.
:::

Trong chỗ chênh lệch ấy có bao nhiêu công? Hãy đi vòng quanh một viên gạch 10 K và 0,01 bar, với một mol ở 300 K và 1 bar. Độ biến thiên của thể tích cộng lại bằng không. Công thì cộng lại bằng chỗ chênh lệch trong phép thử nhân với hai cạnh:
$$ \frac{nR}{p} \times \qty{10}{K} \times \qty{0.01}{bar} = \qty{0.83}{J}. $$

@fig:var-tiles cho thấy vì sao con số nhỏ này quyết định tất cả. Giữa hai đường nối cùng hai trạng thái có cả một bãi gạch lát. Hãy đi vòng quanh từng viên rồi cộng mọi vòng lại. Mỗi cạnh bên trong được đi hai lần, mỗi chiều một lần, nên triệt tiêu. Chỉ còn lại viền ngoài, và nó là đường này lúc đi và đường kia lúc về. Vậy nếu mỗi viên gạch đều cho số không thì hai đường bất kì cho cùng một tổng. Đó là chiều ngược lại của phép thử: một bước đạt phép thử ở mọi nơi, trên một bản đồ không có lỗ, thì thuộc về một hàm trạng thái.

::: figure fig:var-tiles {fig=f1-06-tiles width=0.48}
Hai đường, và các viên gạch ở giữa. Dọc theo một cạnh bên trong, hai viên kề nhau đi ngược chiều nhau.
:::

::: remark rem:var-stroke (Chữ d có gạch ngang)
Nhiều cuốn sách viết đ$w$ hoặc $\delta w$ cho một lượng công nhỏ, để nhắc rằng nó không phải là biến thiên nhỏ của cái gì cả. Chúng ta viết $-p\,\mathrm{d}V$ và nói rõ trên đường đi người ta làm gì.
:::

::: check chk:state-or-path
1. Một chất khí đi ra theo đường B và trở về theo đường C. Tính tổng cộng, nó đã thực hiện bao nhiêu công, và nhận bao nhiêu nhiệt?
2. Trong những thứ sau, thứ nào là hàm trạng thái của nước trong một cái nồi: khối lượng riêng của nó, nhiệt mà bếp đã cho, nhiệt độ của nó, thời gian nằm trên bếp?
3. Hãy thử hai bước $y\,\mathrm{d}x + x\,\mathrm{d}y$ và $y\,\mathrm{d}x - x\,\mathrm{d}y$. Với bước đạt phép thử, hãy tìm hàm.
4. "Một chất khí nóng chứa nhiều công." Hãy nói lại cho đúng hơn.
5. Hai học sinh đo thể tích trong một bảng, và một người đã đi đến trạng thái ấy theo đường khác. Hai con số có thể khác nhau vì lí do này không?
:::

Với các nhà hoá học, đây là một tin vui. Nếu biết một đại lượng là hàm trạng thái thì bạn được tính nó theo đường nào tiện nhất cho mình, kể cả một đường mà chưa chất khí nào từng đi. Nhưng nhiệt thì không dễ tính như thế. Trên ba đường, nó có ba giá trị khác nhau. Vậy nói một chất khí cần bao nhiêu nhiệt cho mỗi kelvin thì nghĩa là gì?
