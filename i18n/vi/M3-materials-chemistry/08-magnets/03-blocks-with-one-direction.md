---
title: Những khối có một hướng
source: content/M3-materials-chemistry/08-magnets/03-blocks-with-one-direction.md
source_hash: e9d367c1
translator: agent:vi-2026-12
reviewed_by: ""
---
Bây giờ có một câu đố. Ở nhiệt độ phòng, các nguyên tử sắt gần như hoàn toàn đồng lòng. Vậy chiếc đinh nào trong hộp cũng phải là một nam châm mạnh. Không phải thế. Một chiếc đinh mới không nhấc được chiếc đinh nào khác và chẳng để ý phương bắc ở đâu. Sự đồng lòng đã biến đi đâu?

## Cái giá của từ trường ở bên ngoài {#sec:dom-price-of-a-field}

Câu trả lời đến từ Pierre Weiss vào các năm 1906 và 1907, rất lâu trước khi có ai nhìn thấy điều đó [@wikipediamagneticdomain2026]. Sự đồng lòng vẫn có, nhưng chỉ ở trong từng khối. Mỗi khối có một hướng, và khối bên cạnh có một hướng khác. Trên cả chiếc đinh, các hướng triệt tiêu nhau.

::: definition def:dom-domain (Đômen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đômen** là một vùng của tinh thể mà trong đó mọi moment chỉ cùng một hướng. Lớp mỏng nơi hướng ấy đổi dần từ đômen này sang đômen kia gọi là vách đômen.
:::

Vì sao một tinh thể lại tự chia mình thành khối? Nếu chỉ có sự trao đổi thì cả tinh thể có một hướng. Nhưng một mẩu sắt chỉ có một hướng thì có từ trường ở xung quanh, và từ trường trong không gian là năng lượng được cất giữ. Phải có ai đó trả giá cho nó.

::: figure fig:dom-one-block-or-four {fig=m3-08-one-block-or-four width=1}
Cùng một tinh thể có một khối, hai khối và bốn khối. Càng nhiều khối, từ trường ở bên ngoài càng nhỏ, vì nó tìm được đường về ngắn. Số vách thì tăng lên.
:::

Hãy nhìn tinh thể thứ nhất trong @fig:dom-one-block-or-four. Từ trường của nó đi ra ở phía trên, trở về ở phía dưới và chiếm nhiều không gian trên đường đi. Cắt tinh thể thành hai khối có hướng ngược nhau. Từ trường rời khối này vào được ngay khối bên cạnh. Nó không đi xa, và chỉ chiếm ít không gian. Với bốn khối thì còn ít hơn nữa.

Vậy năng lượng ở bên ngoài đòi có nhiều khối. Mỗi vách cũng có giá của nó, vì các moment trong vách không chỉ cùng hướng với hàng xóm. Giá của các vách đòi có ít khối. Tinh thể dừng ở chỗ mà thêm một vách thì tốn bằng đúng phần nó tiết kiệm được.

::: example ex:dom-how-many-blocks (Một khối sắt tự chia mình)
*Câu hỏi.* Một khối lập phương bằng sắt có cạnh 1 cm. Nó nên tự chia thành bao nhiêu phiến, và mỗi phiến dày bao nhiêu?

*Một khối.* Khi chỉ có một hướng, từ trường của một khối lập phương tốn $\mu_0M_\mathrm{s}^2/6$ cho mỗi mét khối. Với sắt có 2,15 T, đó là $\qty{6.1e5}{J/m^3}$, tức là 0,61 J cho cả khối.

*Nhiều phiến.* Khi có $n$ phiến, từ trường chỉ vươn ra xa bằng bề dày của một phiến, nên năng lượng của nó giảm gần như $1/n$. Vách trong sắt tốn $\qty{2.6e-3}{J/m^2}$ [@skomski2001], nên một vách cắt ngang cả khối tốn $\qty{2.6e-7}{J}$. Cộng lại, tính bằng jun:
$$ E(n) = \frac{\qty{0.61}{}}{n} + \qty{2.6e-7}{}\,n. $$

*Con số tốt nhất.* Ở điểm thấp nhất, hai số hạng bằng nhau, nên $n = \sqrt{0{,}61/2{,}6\times10^{-7}} \approx 1500$. Mỗi phiến dày khoảng 7 µm, và năng lượng đã giảm từ 0,61 J xuống chưa đến một phần nghìn jun.

*Nhìn lại.* Quy tắc $1/n$ chỉ là gần đúng, và sắt thật có những cách sắp khéo hơn để che các đầu của mình. Nhưng độ lớn thì đúng: phần lớn các đômen rộng từ 1 đến 100 µm [@wikipediamagneticdomain2026].
:::

Ở đây hai cánh tay của mục trước gặp nhau. Sự trao đổi có cánh tay ngắn, nên nó cai quản bên trong các khối. Từ trường có cánh tay dài, nên nó cai quản cách các khối sắp xếp. Vì thế cả hai đều đúng, mỗi bên ở thang kích thước của mình.

## Bên trong một vách {#sec:dom-inside-a-wall}

Ranh giới giữa hai khối trông thế nào? Có thể bạn sẽ vẽ một hàng nguyên tử chỉ lên và hàng kế tiếp chỉ xuống. Khi đó mỗi nguyên tử ở ranh giới đứng ngược với một hàng xóm và phải trả trọn cái giá của sự trao đổi.

Có một cách rẻ hơn. Hãy để hướng ấy đổi qua nhiều bước nhỏ, như một hàng người mà mỗi người nhìn chếch sang phải hơn người trước một chút. Nếu góc quay 180° được chia cho $N$ bước, giá của một bước giảm theo $1/N^2$. Có $N$ bước, nên tổng giảm theo $1/N$. Số bước gấp mười thì giá còn một phần mười.

::: figure fig:dom-wall-between-blocks {fig=m3-08-wall-between-blocks width=1}
Một vách giữa hai đômen. Từ trái sang phải, mỗi moment quay đi một góc nhỏ. Hình vẽ có 13 nguyên tử, còn một vách trong sắt có hơn một trăm.
:::

Vậy vì sao vách không rộng ra mãi? Vì tinh thể. Trong mỗi tinh thể, có những hướng rẻ đối với moment và những hướng đắt. Một nguyên tử ở giữa vách chỉ theo một hướng đắt, và vách rộng thì có nhiều nguyên tử như thế. Lại một năng lượng đứng trước một năng lượng khác. Trong sắt, giá của các hướng chỉ khác nhau chút ít, và vách rộng khoảng 40 nm, chừng 150 nguyên tử. Trong Nd₂Fe₁₄B có một hướng rẻ hơn hẳn mọi hướng khác, và vách chỉ rộng 4 nm [@skomski2001]. Hãy nhớ chỗ khác nhau này. Nó sẽ quyết định ai được nhận việc.

## Một lần vuốt làm được gì {#sec:dom-what-a-stroke-does}

Bây giờ đưa một nam châm lại gần chiếc đinh. Trong từ trường của nó, các khối chỉ đúng hướng thì rẻ hơn các khối khác. Vì thế các vách dịch chuyển. Khối thuận rộng ra và khối nghịch hẹp lại. Không nguyên tử nào đổi chỗ. Ở một vách đang dịch, các nguyên tử lần lượt quay đi, và chỉ có thế.

::: figure fig:dom-field-moves-walls {fig=m3-08-field-moves-walls width=1 interactive=field-moves-walls}
Một mẩu sắt trong từ trường mạnh dần từ trái sang phải. Các khối cùng hướng với từ trường rộng ra và lấn chỗ của các khối khác.
:::

Chẳng mấy chốc phần lớn chiếc đinh chỉ một hướng. Nó có đầu bắc và đầu nam của riêng mình, và nó nhấc được chiếc đinh kế tiếp. Đó là chiếc đinh thứ hai ở đầu chương. Khi nam châm đi khỏi, cái giá của từ trường ở bên ngoài trở lại. Bây giờ các vách dịch ngược về, và chiếc đinh lại tự chia thành khối.

Nhưng nó không trở về hoàn toàn như cũ. Một tinh thể thật có khuyết tật, biên giới và những hạt lạ, và vách hay dừng ở đó. Khi vách nằm trên một hạt lạ, chỗ ấy nó nhỏ đi một chút, mà vách nhỏ hơn thì tốn ít hơn. Vì vậy có những vách ở lại nơi từ trường đã đưa chúng đến. Một chiếc đinh được vuốt bằng nam châm, luôn theo một chiều, sau đó là một nam châm yếu. Nó nhớ được một chút.

::: figure fig:dom-nail-before-and-after {fig=m3-08-nail-before-and-after width=1}
Một chiếc đinh ở ba trạng thái: còn mới, đang dính vào nam châm, và sau khi được lấy ra. Ở trạng thái cuối, các vách đã dừng lại trên các hạt lạ, và một hướng nhiều hơn hướng kia chút ít.
:::

Vậy là hiện tượng này có hai nửa, và tên của hai loại vật liệu đi theo hai nửa ấy. Trong một nam châm *mềm*, các vách chạy về dễ dàng, và nó quên. Trong một nam châm *cứng*, chúng bị giữ lại, và nó nhớ. Ở đây, cứng và mềm không phải là điều mà một vết xước cho biết. Hai từ này đã có từ lâu: thép tôi quả thật giữ được nhiều hơn sắt mềm.

::: figure fig:dom-check-why-nothing {fig=m3-08-check-why-nothing width=1}
Dùng cho câu hỏi thứ nhất dưới đây. Hai mẩu sắt với các đômen của chúng. Bạn đo được các bề rộng ngay trên hình.
:::

::: check chk:blocks-with-one-direction
1. Trong @fig:dom-check-why-nothing, mẩu nào không hút gì, và mẩu nào là nam châm? Nó có được bao nhiêu phần của độ mạnh trọn vẹn?
2. Một mẩu sắt có một hướng được cắt thành những vụn mỗi lúc một nhỏ. Năng lượng của từ trường giảm theo thể tích, năng lượng của vách giảm theo diện tích. Cuối cùng bên nào thắng, và điều đó có nghĩa gì đối với mẩu vụn?
3. Có người nói: "Trong chiếc đinh mới, các nguyên tử chỉ lung tung, và nam châm xếp chúng thẳng hàng từng cái một." Nửa nào của câu này sai?
:::
