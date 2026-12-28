---
title: Hai đường và một dòng nguyên liệu
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/02-two-lines-and-a-feed.md
source_hash: 02fa7781
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 8, một đường là đủ, vì ta chỉ nhìn phần đỉnh. Bây giờ có nguyên liệu. Nó rót chất lỏng vào giữa tháp, nên ở dưới chỗ ấy có nhiều chất lỏng chảy xuống hơn ở trên. Một đường có dùng được cho cả hai nửa không?

## Nửa trên thì bạn đã biết {#sec:dst-upper-line}

Hãy vẽ một cái hộp quanh đỉnh, xuống đến một nhát cắt ở trên chỗ vào của nguyên liệu (@fig:dst-box-round-the-top). Phép cân bằng là phép ở @sec:eqs-line, và nó cho cùng một đường:
$$ y = \frac{R}{R + 1}\,x + \frac{x_\mathrm{D}}{R + 1} . $$

::: figure fig:dst-box-round-the-top {fig=t2-09-box-round-the-top width=1}
Một cái hộp quanh phần trên. Một dòng vào và hai dòng ra. Nguyên liệu không ở trong hộp, nên nó không có mặt trong phương trình của đường này.
:::

Với cái tháp của chúng ta, hãy lấy $R = 1{,}65$. Đường ấy là $y = 0{,}623\,x + 0{,}358$. Nó bắt đầu trên đường chéo ở 0,95.

Nguyên liệu ở ngoài cái hộp này. Vì thế đường này không thể biết gì về nguyên liệu, và ở phía dưới chỗ vào thì nó sai.

## Nửa dưới có đường của riêng nó {#sec:dst-lower-line}

Hãy làm như thế từ đầu kia. Vẽ một cái hộp quanh đáy, lên đến một nhát cắt ở dưới chỗ vào của nguyên liệu (@fig:dst-box-round-the-bottom). Bây giờ chất lỏng $\dot n_\mathrm{L}'$ từ trên đi vào. Hơi $\dot n_\mathrm{V}'$ và sản phẩm đáy đi ra. Dấu phẩy nhỏ ở trên có nghĩa là "ở phần dưới".

::: figure fig:dst-box-round-the-bottom {fig=t2-09-box-round-the-bottom width=1}
Một cái hộp quanh phần dưới. Chất lỏng từ trên vào, hơi đi lên, và sản phẩm đáy đi ra.
:::

Cân bằng của A là $\dot n_\mathrm{L}'\,x = \dot n_\mathrm{V}'\,y + \dot n_\mathrm{B}\,x_\mathrm{B}$. Hãy giải theo $y$:
$$ y = \frac{\dot n_\mathrm{L}'}{\dot n_\mathrm{V}'}\,x - \frac{\dot n_\mathrm{B}}{\dot n_\mathrm{V}'}\,x_\mathrm{B} . $$ {#eq:dst-lower-line}

Lại là một đường thẳng. Đặt $x = x_\mathrm{B}$ và dùng $\dot n_\mathrm{L}' - \dot n_\mathrm{B} = \dot n_\mathrm{V}'$. Bạn được $y = x_\mathrm{B}$. Vậy nó cũng bắt đầu trên đường chéo, ở sản phẩm kia.

*Đường nào trong hai đường dốc hơn?* Ở phần trên, lượng chất lỏng chảy xuống ít hơn lượng hơi đi lên, vì một phần hơi ra đi làm sản phẩm. Vậy độ dốc nhỏ hơn 1. Ở phần dưới, lượng chất lỏng chảy xuống nhiều hơn lượng hơi đi lên, vì một phần chất lỏng ra đi ở đáy. Vậy độ dốc lớn hơn 1.

Bây giờ bạn có hai đường, đường nào cũng bắt đầu ở sản phẩm của nó. Chúng gặp nhau ở đâu? Điều đó tuỳ vào việc nguyên liệu làm gì khi nó đi vào.

## Nguyên liệu làm gì trên mâm của nó? {#sec:dst-feed-state}

Nguyên liệu có thể đến ở dạng lỏng còn nguội, dạng lỏng vừa sôi, dạng hỗn hợp lỏng và hơi, dạng hơi, hoặc dạng hơi nóng (@fig:dst-feed-tray-five-ways).

- Chất lỏng đang sôi thì đi *xuống*, toàn bộ. Hơi không hay biết gì về nó.
- Hơi vừa đúng lúc sắp ngưng tụ thì đi *lên*, toàn bộ. Chất lỏng không hay biết gì về nó.
- Hỗn hợp thì chia đôi. Phần lỏng đi xuống và phần hơi đi lên.
- Chất lỏng nguội trước hết phải ấm lên. Một ít hơi đang đi lên cho nó nhiệt và thành chất lỏng. Vì thế chất lỏng đi xuống *nhiều hơn* lượng đã vào.
- Hơi nóng thì cho nhiệt đi. Một ít chất lỏng đang chảy xuống sôi lên, và hơi đi lên nhiều hơn lượng đã vào.

::: figure fig:dst-feed-tray-five-ways {fig=t2-09-feed-tray-five-ways width=1}
Một mol nguyên liệu ở năm trạng thái. Mũi tên xuống là chất lỏng, mũi tên lên là hơi. Con số $q$ nói phần dưới nhận bao nhiêu mol chất lỏng cho mỗi mol nguyên liệu.
:::

Vậy một con số là đủ. Gọi $q$ là lượng chất lỏng tăng thêm ở phía dưới chỗ vào, cho mỗi mol nguyên liệu. Phần còn lại, $1 - q$, là lượng hơi tăng thêm ở phía trên:
$$ \dot n_\mathrm{L}' = \dot n_\mathrm{L} + q\,\dot n_\mathrm{F}, \qquad \dot n_\mathrm{V} = \dot n_\mathrm{V}' + (1 - q)\,\dot n_\mathrm{F} . $$ {#eq:dst-feed-flows}

Chất lỏng đang sôi có $q = 1$, hơi có $q = 0$, và nguyên liệu có một nửa là hơi thì $q = 0{,}5$. Chất lỏng nguội có $q > 1$, hơi nóng có $q < 0$.

::: theorem thm:dst-feed-line (Đường nguyên liệu) {lean="none: cân bằng trên mô hình của một cái tháp, không phải một mệnh đề chỉ của toán học"}
Trong một cái tháp mà ở mỗi phần, mọi tầng có dòng như nhau, hai đường làm việc gặp nhau trên đường thẳng
$$ y = \frac{q}{q - 1}\,x - \frac{x_\mathrm{F}}{q - 1} . $$ {#eq:dst-feed-line}
*Đường nguyên liệu* này bắt đầu ở $(x_\mathrm{F}, x_\mathrm{F})$ trên đường chéo. Hướng của nó chỉ tuỳ vào $q$. Với $q = 1$ nó thẳng đứng.
:::

::: derivation der:dst-feed-line (Lấy đường này trừ đường kia) {for=thm:dst-feed-line lean="none: các bước là những cân bằng của một mô hình"}
1. Đường trên: $\dot n_\mathrm{V}\,y = \dot n_\mathrm{L}\,x + \dot n_\mathrm{D}\,x_\mathrm{D}$. Đường dưới: $\dot n_\mathrm{V}'\,y = \dot n_\mathrm{L}'\,x - \dot n_\mathrm{B}\,x_\mathrm{B}$.
2. Ở chỗ chúng gặp nhau, cả hai đúng với cùng một $x$ và một $y$. Lấy phương trình thứ nhất trừ phương trình thứ hai:
$$ (\dot n_\mathrm{V} - \dot n_\mathrm{V}')\,y = (\dot n_\mathrm{L} - \dot n_\mathrm{L}')\,x + \dot n_\mathrm{D}\,x_\mathrm{D} + \dot n_\mathrm{B}\,x_\mathrm{B} . $$
3. Hai số hạng cuối cộng lại là $\dot n_\mathrm{F}\,x_\mathrm{F}$ (@eq:dst-whole). Hai dấu ngoặc là $(1 - q)\,\dot n_\mathrm{F}$ và $-q\,\dot n_\mathrm{F}$ (@eq:dst-feed-flows).
4. Chia cho $\dot n_\mathrm{F}$: $(1 - q)\,y = -q\,x + x_\mathrm{F}$. Với $q = 1$, điều này nói $x = x_\mathrm{F}$. Nếu không thì chia cho $1 - q$, và bạn có đường thẳng.
5. Đặt $y = x$. Khi ấy $x\,(1 - q + q) = x_\mathrm{F}$. Vậy nó cắt đường chéo ở điểm của nguyên liệu.
:::

::: figure fig:dst-feed-line-fan {fig=t2-09-feed-line-fan width=1}
Năm đường nguyên liệu cho cùng một nguyên liệu, mỗi trạng thái một đường. Chất lỏng nguội thì ngả sang phải, chất lỏng đang sôi thì đứng thẳng, hơi thì nằm ngang. Tất cả đi qua điểm của nguyên liệu trên đường chéo.
:::

Hãy nhìn cái quạt ấy (@fig:dst-feed-line-fan). Như một cái kim đồng hồ, đường này quay về phía trái khi nguyên liệu nóng dần. Khi $x_\mathrm{F} = 0{,}5$, nguyên liệu có một nửa là hơi nằm trên đường $y = 1 - x$.

Đằng sau chuyện này có một hình ảnh. Nguyên liệu có một phần là hơi thì chính nó là một bậc nhỏ. Chất lỏng và hơi của nó đồng ý với nhau, và điểm $(x, y)$ của hai thứ nằm trên đường cong *và* trên đường nguyên liệu. Vậy chỗ mà đường nguyên liệu gặp đường cong chính là thứ mà nguyên liệu mang đến.

## Cái khung đã sẵn sàng {#sec:dst-frame}

Bạn không bao giờ cần đến độ dốc của đường dưới. Hãy vẽ theo thứ tự này:

1. Đường cong và đường chéo.
2. Ba điểm trên đường chéo: $x_\mathrm{D}$, $x_\mathrm{F}$, $x_\mathrm{B}$.
3. Đường trên, bắt đầu từ $x_\mathrm{D}$. Điểm thứ hai là $x_\mathrm{D}/(R + 1)$ trên cạnh trái.
4. Đường nguyên liệu, bắt đầu từ $x_\mathrm{F}$, cho đến khi gặp đường trên.
5. Đường dưới, từ $x_\mathrm{B}$ đến chỗ gặp nhau ấy.

::: figure fig:dst-two-lines-meet {fig=t2-09-two-lines-meet width=1}
Cái khung của tháp chúng ta: $R = 1{,}65$ và nguyên liệu là chất lỏng đang sôi. Hai đường làm việc gặp nhau ở phía trên điểm của nguyên liệu, tại $x = 0{,}500$ và $y = 0{,}670$.
:::

::: example ex:dst-frame (Hai cái khung cho một nguyên liệu)
Cái tháp của chúng ta có $x_\mathrm{D} = 0{,}95$, $x_\mathrm{F} = 0{,}50$, $x_\mathrm{B} = 0{,}05$ và $R = 1{,}65$. Hai đường gặp nhau ở đâu khi nguyên liệu là chất lỏng đang sôi, và ở đâu khi một nửa nguyên liệu là hơi?

*Chất lỏng đang sôi.* Đường nguyên liệu là $x = 0{,}50$. Ở đó đường trên có $y = 0{,}623\times0{,}50 + 0{,}358 = 0{,}670$. Đường dưới đi từ (0,05; 0,05) đến (0,500; 0,670), nên độ dốc của nó là $0{,}620/0{,}450 = 1{,}38$.

*Một nửa là hơi.* Đường nguyên liệu là $y = 1 - x$. Kết hợp với đường trên, $1 - x = 0{,}623\,x + 0{,}358$. Từ đó $x = 0{,}395$ và $y = 0{,}605$. Độ dốc của đường dưới là $0{,}555/0{,}345 = 1{,}61$.

*Nhìn lại.* Hãy kiểm tra độ dốc thứ nhất bằng các dòng. Cho mỗi mol nguyên liệu, nửa mol ra ở đỉnh. Hồi lưu là $1{,}65\times0{,}5 = 0{,}825$ mol, và hơi là 1,325 mol. Ở dưới chỗ vào, chất lỏng là 1,825 mol, còn hơi vẫn là 1,325 mol. Tỉ số cũng là $1{,}825/1{,}325 = 1{,}38$.
:::

Khi nguyên liệu mang hơi đến, chỗ gặp nhau nằm thấp hơn trên đường trên, và vì thế gần đường cong hơn. Ở đó các bước giữa đường thẳng và đường cong nhỏ lại. Hơi trong nguyên liệu tiết kiệm nhiệt cho nồi đun, nhưng nó lấy mất chỗ ở giữa các đường. Ta sẽ trở lại cuộc đổi chác này ở @sec:dst-least-reflux.

::: check chk:two-lines-and-a-feed
1. Những dòng nào đi qua cái hộp quanh đáy? Dòng nào của tháp không có mặt trong cả hai hộp?
2. Một nguyên liệu có $x_\mathrm{F} = 0{,}40$, và một phần tư của nó là hơi. Hãy viết đường nguyên liệu của nó.
3. Đường dưới có độ dốc 1,5 và $x_\mathrm{B} = 0{,}02$. Cho mỗi mol sản phẩm đáy có bao nhiêu mol chất lỏng chảy xuống?
4. Có người vẽ đường dưới thoải hơn đường chéo. Điều này nói gì về sản phẩm đáy?
:::
