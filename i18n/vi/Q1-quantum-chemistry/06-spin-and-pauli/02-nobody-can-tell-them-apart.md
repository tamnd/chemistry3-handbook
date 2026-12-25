---
title: Không ai phân biệt được chúng
source: content/Q1-quantum-chemistry/06-spin-and-pauli/02-nobody-can-tell-them-apart.md
source_hash: a1ab3ff5
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bỏ hai viên bi vào hai cái bát. Có bao nhiêu cách? Bốn cách: cả hai ở bên trái, cả hai ở bên phải, và hai cách để mỗi bát có một viên. Hai cách sau trông giống nhau, nhưng vẫn là hai. Bạn đã có thể sơn màu lên các viên bi, hoặc dõi mắt theo chúng.

Bạn không sơn được một electron. Electron nào cũng có cùng khối lượng, cùng điện tích và cùng spin một phần hai, chính xác đến mức mọi phép đo từng làm được. Bạn cũng không dõi mắt theo nó được, vì nó không có đường đi. Hai đám mây xen phủ nhau cho bạn một tiếng tách ở đây, một tiếng tách ở kia, và không tiếng nào có ghi tên (@fig:spi-two-marbles-two-electrons).

::: figure fig:spi-two-marbles-two-electrons {fig=q1-06-two-marbles-two-electrons width=1}
Hai viên bi và hai cái bát cho bốn cách. Hai vật không có tên cho ba cách, hoặc chỉ một cách, nếu chúng không bao giờ ở chung một bát.
:::

Vậy lí thuyết không được chứa những cái tên mà tự nhiên không biết. Nghe như một quy tắc lịch sự. Thật ra nó quyết định cả bảng tuần hoàn các nguyên tố.

## Hai vị trí là một điểm {#sec:spi-plane}

Trước hết, ta viết một hàm cho hai electron thế nào? Hãy tạm để spin sang một bên, và lấy cái hộp của Chương 2 với độ dài $L$. Một electron có một hàm của một vị trí, $\psi(x)$. Hai electron có một hàm của hai vị trí, $\Psi(x_1, x_2)$. Bình phương của nó cho biết xác suất tìm thấy electron 1 ở gần $x_1$ *và* electron 2 ở gần $x_2$.

Đây không phải là hai sóng trong một cái hộp. Đây là một hàm trên một hình vuông (@fig:spi-plane-of-two-electrons). Mỗi điểm của hình vuông chỉ vị trí của *cả hai* electron cùng một lúc. Đi sang phải thì electron 1 dời chỗ; đi lên thì electron 2 dời chỗ. Trên đường chéo, cả hai ở cùng một chỗ.

::: figure fig:spi-plane-of-two-electrons {fig=q1-06-plane-of-two-electrons width=0.95}
Cách đọc mặt phẳng này. Điểm P nghĩa là electron 1 ở $0{,}2L$ và electron 2 ở $0{,}7L$. Ở điểm Q, hai electron đổi chỗ cho nhau. Đường chéo là tấm gương giữa P và Q, và trên đó cả hai electron ở cùng một chỗ.
:::

Bây giờ hãy cho một electron vào trạng thái 1 của cái hộp và electron kia vào trạng thái 2. Ý đầu tiên là một tích:
$$ \Psi = \psi_1(x_1)\,\psi_2(x_2) . $$ {#eq:spi-named}
Hai electron không biết gì về nhau, và các xác suất nhân với nhau, như với hai con xúc xắc. Nhưng hãy đọc xem nó nói gì: electron *số 1* ở trạng thái 1, và electron *số 2* ở trạng thái 2. Công thức đã sơn màu lên các viên bi. Đổi chỗ hai electron, bạn được $\psi_2(x_1)\,\psi_1(x_2)$, một hàm khác với một bình phương khác. Về nguyên tắc, khi đó bạn có thể tìm ra electron nào là electron nào.

## Đổi chỗ thì được làm gì {#sec:spi-exchange}

Ta chỉ đòi một điều nhỏ, và nó sẽ đủ. *Đổi chỗ hai electron, và không điều gì đo được có thể thay đổi.* Điều đo được là bình phương. Vậy
$$ \Psi(x_2, x_1)^2 = \Psi(x_1, x_2)^2, \qquad\text{và do đó}\qquad \Psi(x_2, x_1) = \pm\,\Psi(x_1, x_2) . $$ {#eq:spi-plus-minus}

Chỉ có hai dấu ấy. Bạn cũng có thể thấy điều này bằng cách khác. Dù một lần đổi chỗ nhân hàm với thừa số nào, đổi chỗ hai lần thì mỗi electron trở về chỗ cũ. Vậy thừa số ấy nhân với chính nó bằng 1. Nó có thể là $+1$ hoặc $-1$.

Từ tích ấy, ta dễ dàng dựng được hàm của cả hai kiểu. Hãy cộng thêm tích đã đổi chỗ, hoặc trừ nó đi:
$$ \Psi_\pm = \frac{1}{\sqrt2}\bigl[\psi_1(x_1)\,\psi_2(x_2) \pm \psi_2(x_1)\,\psi_1(x_2)\bigr] . $$ {#eq:spi-two-kinds}
Thừa số $1/\sqrt2$ giữ cho toàn bộ xác suất bằng một, vì hai tích ấy trực giao với nhau. Hãy thử đổi chỗ trên giấy: viết $x_2$ thay cho $x_1$ và $x_1$ thay cho $x_2$. Hai tích đổi chỗ cho nhau. Với dấu cộng thì không có gì xảy ra, còn với dấu trừ thì cả hàm đổi dấu.

@fig:spi-plus-and-minus-on-the-plane cho thấy cả hai kiểu. Hãy nhìn đường chéo trước.

::: figure fig:spi-plus-and-minus-on-the-plane {fig=q1-06-plus-and-minus-on-the-plane width=1}
Tích có tên, kiểu cộng và kiểu trừ, trên mặt phẳng của hai electron. Màu xanh lam với nét liền là một dấu của hàm, màu cam với nét đứt là dấu kia. Đó là dấu của hàm, không phải điện tích. Tính cho trạng thái 1 và 2 của một cái hộp phẳng.
:::

Hàm kiểu cộng lớn ở trên đường chéo, cách mỗi đầu chừng ba phần mười cái hộp. Hàm kiểu trừ bằng không trên cả đường chéo. Nó phải như thế. Trên đường chéo $x_1 = x_2$, nên đổi chỗ không làm thay đổi gì, vậy mà hàm vẫn phải đổi dấu. Con số duy nhất bằng số đối của chính nó là số không.

Trong @fig:spi-exchange-is-a-mirror, bạn có thể đổi chỗ từng bước một.

::: figure fig:spi-exchange-is-a-mirror {fig=q1-06-exchange-is-a-mirror width=1 interactive=exchange-is-a-mirror}
Đổi chỗ là một tấm gương đặt ở đường chéo. Trước hết là hàm, rồi ảnh của nó trong gương, rồi so hai hình. Kiểu cộng nằm khít lên chính nó. Kiểu trừ trở lại với hai màu đổi cho nhau. Trang in cho thấy mọi bước.
:::

## Tự nhiên dùng cả hai {#sec:spi-which-sign}

Electron có dấu nào? Lập luận đến đây cho phép cả hai. Ta phải hỏi một thí nghiệm, và lithium đã trả lời rồi. Hãy cho cả hai electron ở *cùng một* trạng thái, $\psi_1$. Kiểu cộng không gặp khó khăn gì. Kiểu trừ cho
$$ \psi_1(x_1)\,\psi_1(x_2) - \psi_1(x_1)\,\psi_1(x_2) = 0 . $$
Không còn lại gì (@fig:spi-equal-states-give-zero). Một hàm bằng không ở mọi chỗ thì không có xác suất ở chỗ nào, nên không có trạng thái như thế. Với dấu cộng, lithium có thể cho tất cả electron của mình vào 1s. Với dấu trừ thì không.

::: figure fig:spi-equal-states-give-zero {fig=q1-06-equal-states-give-zero width=1}
Hai electron ở cùng một trạng thái của cái hộp. Tích ấy trừ đi ảnh của nó trong gương thì bằng không ở mọi điểm. Hai tích được vẽ ra, và hiệu là một hình vuông trống.
:::

Nhưng helium có hai electron trong 1s, và lithium cũng vậy. Ở đây spin trở lại. Trạng thái của một electron là orbital *và* spin của nó. Đổi chỗ hai electron thì phải đổi cả hai thứ. Ta viết 1 cho "vị trí và spin của electron 1".

::: law law:spi-antisymmetry (Dấu của electron) {evidence=lab:spi-who-is-inside lean="none: một định luật của tự nhiên, kiểm tra qua những gì suy ra từ nó"}
Hãy đổi vị trí và spin của hai electron bất kì cho nhau. Hàm của tất cả các electron đổi dấu:
$$ \Psi(\ldots 2 \ldots 1 \ldots) = -\,\Psi(\ldots 1 \ldots 2 \ldots) . $$ {#eq:spi-antisymmetry}
:::

Tính chất này của hàm gọi là **tính phản đối xứng**. Từ đó, quy tắc cũ suy ra được trong một dòng.

::: theorem thm:spi-pauli (Không có hai electron trong cùng một trạng thái) {lean="none: một dòng suy ra từ định luật ở trên"}
Hai electron không bao giờ ở cùng một trạng thái, tính cả spin. Trong một nguyên tử, chúng không bao giờ có chung cả bốn con số $n$, $\ell$, $m_\ell$, $m_s$. Vì nếu có chung, đổi chỗ sẽ không làm thay đổi gì mà vẫn phải làm hàm đổi dấu.
:::

Trong hoá học, cả hai điều ấy mang chung một tên, **nguyên lí Pauli**. Trong P1, đó là một định luật cho các ô có mũi tên. Bây giờ bạn nói được nhiều hơn. Hai electron có spin ngược nhau được ở chung một orbital, vì trạng thái của chúng khác nhau ở mũi tên. Hai electron cùng spin thì không được. Và dấu ấy không chỉ có tác dụng khi hai electron muốn cùng một orbital. Nó luôn có đó, với hai electron bất kì, vào bất cứ lúc nào, và mục sau cho thấy nó làm gì với chúng.

Proton và neutron có spin một phần hai và dấu trừ, như electron. Các hạt ánh sáng có dấu cộng, và bao nhiêu hạt cũng ở được trong một trạng thái; laser hoạt động được là nhờ vậy. Mỗi loại hạt đã được kiểm tra đều mang mãi mãi một trong hai dấu. Vì sao spin một phần hai và dấu trừ luôn đi với nhau là một câu hỏi sâu. Chứng minh cần đến thuyết tương đối, và chúng tôi không biết một chứng minh ngắn nào.

::: remark
**Mọi electron trên đời?** Nếu dấu ấy đúng với hai electron bất kì, thì electron trong ngón tay bạn có để ý đến một electron trên Mặt Trăng không? Trong công thức thì có. Trong phép đo thì không. Khi đó hai số hạng của @eq:spi-two-kinds không bao giờ cùng lớn ở một điểm của mặt phẳng, vì hai orbital không xen phủ nhau. Vậy bình phương của tổng bằng tổng của các bình phương, và dấu ấy rời khỏi mọi xác suất. Với những electron không bao giờ gặp nhau, đặt tên cũng không hại gì.
:::

::: check chk:spi-exchange
1. $\Psi = x_1 - x_2$ thuộc kiểu cộng hay kiểu trừ? Còn $\Psi = x_1x_2$? Còn $\Psi = x_1$?
2. @fig:spi-check-plane cho thấy bốn mặt phẳng. Những mặt phẳng nào có thể thuộc về hai electron cùng spin?
3. Bốn electron ở các mức thấp nhất của một cái hộp phẳng. Chúng lấp những mức nào, và vì sao không phải tất cả ở mức 1?
4. "Hai electron trong một orbital phải có spin ngược nhau, vì hai nam châm nhỏ thích nằm đầu này kề đuôi kia." Lí do này sai ở đâu?
:::

::: figure fig:spi-check-plane {fig=q1-06-check-plane width=1}
Cho câu 2. Bốn hàm trên mặt phẳng của hai electron. Màu xanh lam với nét liền và màu cam với nét đứt là hai dấu của hàm.
:::
