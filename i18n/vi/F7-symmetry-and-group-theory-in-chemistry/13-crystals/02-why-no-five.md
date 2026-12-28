---
title: Vì sao không có bậc năm
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/02-why-no-five.md
source_hash: e2fcc873
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại tám hình mẫu của @fig:wlp-walls và tìm các phép quay. Bạn thấy những phép quay nửa vòng, một phần ba, một phần tư và một phần sáu vòng. Bây giờ thử vẽ một hình mẫu vô tận có phép quay một phần năm vòng. Cứ thong thả. Nhiều người đã thử, và trông có vẻ làm được: một ngôi sao, năm ngôi sao quanh nó, rồi quanh mỗi ngôi lại năm ngôi nữa. Rồi các ngôi sao bắt đầu đâm vào nhau. Chỉ là không may, hay có một lí do?

## Phép quay làm ra bước mới từ bước cũ {#sec:wlp-turned-step}

Giả sử một hình mẫu có một bước, và có cả một phép quay 72° quanh một điểm nào đó. Hãy làm ba phép liền nhau: quay ngược lại, đi một bước, quay xuôi. Mỗi phép đưa hình mẫu về trùng với chính nó, nên cả ba phép cộng lại cũng thế. Kết quả là gì? Hãy theo dõi tờ giấy. Phép đầu quay nó −72°, phép cuối quay nó trở lại 72°, và rốt cuộc nó không quay chút nào. Tờ giấy chỉ bị đẩy đi. Phép đẩy ấy chính là bước cũ, nhưng theo một hướng đã quay đi 72°.

Vậy *một bước đem quay đi thì vẫn là một bước*. Nếu mạng có một phép quay thì phép quay ấy đưa bước thành bước. (Đó là lí do của lời dặn ở cuối mục trước: phép quay của một hình mẫu lúc nào cũng là phép quay của mạng của nó, quanh bất kì điểm nào của mạng.)

Ta chỉ cần có thế. Bây giờ hãy lấy một bước ngắn nhất, và quay nó bốn lần.

::: example ex:wlp-five-is-too-short (Một bước ngắn quá)
*Ta giả sử.* Hình mẫu có một phép quay bậc 5, và bước ngắn nhất của nó dài 1.

*Hãy quay nó.* Theo câu ở trên thì có năm bước ngắn nhất, cách nhau 72°, như các cánh của một con sao biển (@fig:wlp-short-step). Hai bước không nằm cạnh nhau làm thành góc 144°.

*Cộng hai bước này lại.* Đi bước này rồi đi bước kia thì cũng là một bước. Nó dài bao nhiêu? Hai mũi tên dài 1 với góc $\varphi$ ở giữa cộng lại thành một mũi tên dài $2\cos\tfrac{\varphi}{2}$. Ở đây là $2\cos 72° = 0{,}618$.

*Nhưng như thế* thì có một bước dài 0,618, mà ta đã nói bước ngắn nhất dài 1. Hai điều không thể cùng đúng. Vậy một hình mẫu có mạng thì không có phép quay bậc 5.

*Đi tiếp một lát.* Với bước mới, bạn lại chơi được đúng trò ấy: 0,618 nhân 0,618 là 0,382, rồi 0,236, và cứ thế. Các bước ngắn dần mãi không dứt. Hình mẫu sẽ phải trùng với chính nó sau những bước nhỏ tuỳ ý, và khi ấy trong nó không gì có thể to hơn một dấu chấm.
:::

::: figure fig:wlp-short-step {fig=f7-13-shortest-step-turned width=1}
Một bước ngắn nhất, bốn bản sao đã quay của nó, và tổng của hai trong số đó. Tổng này ngắn hơn bước ngắn nhất.
:::

Còn các bậc khác thì sao? Hãy làm như thế với từng bậc, và tìm tổng ngắn nhất của hai bước đã quay (@fig:wlp-order-length). Với bậc 3 và bậc 6, tổng ngắn nhất dài 1, đúng bằng chính bước ấy. Với bậc 4, nó là 1,414. Ba bậc này yên ổn. Với bậc 5 và mọi bậc trên 6, có một tổng ngắn hơn 1. Tất cả đều bị loại.

::: figure fig:wlp-order-length {fig=f7-13-order-against-length width=1}
Độ dài của tổng ngắn nhất của hai bước đã quay, cho các bậc từ 3 đến 12. Bản thân bước ngắn nhất dài 1.
:::

Từ bậc 7 trở đi, bạn thấy ngay mà không cần con số nào. Bảy mũi tên quanh một điểm đứng sát nhau đến mức đầu của hai mũi tên cạnh nhau ở gần nhau hơn là gần điểm giữa. Khi ấy mũi tên đi từ đầu này sang đầu kia là một bước ngắn quá.

## Vẫn điều ấy, với bốn con số {#sec:wlp-whole-numbers}

Lập luận với bước ngắn nhất tốt cho con mắt. Có một lập luận thứ hai còn ngắn hơn, và nó dùng những gì bạn đã dựng ở Chương 5. Nó cũng dùng được trong không gian, không phải sửa gì.

::: derivation der:wlp-only-five-orders (Chỉ năm bậc)
Hãy lấy một phép quay đưa một mạng phẳng về trùng với chính nó. Viết nó thành ma trận, nhưng không dùng xentimét dọc theo $x$ và $y$. Hãy lấy hai bước $\mathbf a$ và $\mathbf b$ làm trục. Cột thứ nhất cho biết $\mathbf a$ đi đến đâu (@der:mtx-columns). Nó đi đến một bước của mạng, mà mỗi bước là $m\,\mathbf a + n\,\mathbf b$ với các số nguyên. Cột thứ hai cũng vậy. Thế là **cả bốn con số của ma trận đều nguyên**, và tổng đường chéo là một số nguyên.

Tính bằng xentimét thì chính phép quay góc $\theta$ ấy có tổng là $2\cos\theta$. Tổng đường chéo không phụ thuộc vào các trục (@der:mtx-trace-stays). Vậy
$$ 2\cos\theta \text{ là một số nguyên.} $$ {#eq:wlp-whole}
Cosin nằm giữa −1 và 1. Từ −2 đến 2 chỉ có năm số nguyên:

| $2\cos\theta$ | 2 | 1 | 0 | −1 | −2 |
| ------------ | ------ | ------ | ------ | ------ | ------ |
| $\theta$ | 0° | 60° | 90° | 120° | 180° |
| bậc | 1 | 6 | 4 | 3 | 2 |

: Những phép quay mà một mạng cho phép.

Đó là **giới hạn tinh thể học**. Một mạng cho phép các phép quay bậc 1, 2, 3, 4 và 6, và không bậc nào khác.
:::

::: lean der:wlp-only-five-orders
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng $2\cos\theta$ là một số nguyên từ −2 đến 2, và rằng bậc của phép quay là 1, 2, 3, 4 hoặc 6. Có một điều được đưa vào như một giả thiết: viết theo các bước của mạng thì phép quay có một ma trận gồm các số nguyên, và với các trục khác thì ma trận này là phép quay góc $\theta$.
:::

::: figure fig:wlp-whole {fig=f7-13-whole-numbers-in-the-matrix width=1}
Một phép quay 60°, viết bằng xentimét và viết theo các bước của một mạng lục giác. Các con số khác nhau. Tổng đường chéo ở cả hai bên là 1.
:::

::: example ex:wlp-whole-numbers-only (Những bậc nào cho số nguyên?)
| Bậc $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
| ---------------- | --- | --- | --- | --- | ----- | --- | ----- | ----- | ----- | ----- |
| $2\cos(360°/n)$ | 2 | −2 | −1 | 0 | 0,618 | 1 | 1,247 | 1,414 | 1,618 | 1,732 |

: Tổng đường chéo của phép quay một phần $n$ vòng.

*Đọc bảng.* Chỉ năm cột có số nguyên. Từ bậc 7 trở đi, góc nhỏ hơn 60°, nên tổng nằm giữa 1 và 2 và không bao giờ gặp lại số nguyên nào. Bạn không cần thử các bậc trên 12.

*Kiểm tra theo chiều ngược lại.* Với bậc 6, ta cần một ma trận gồm các số nguyên. Hãy lấy hai bước làm thành góc 120°. Phép quay 60° đưa $\mathbf a$ đến $\mathbf a + \mathbf b$ và đưa $\mathbf b$ đến $-\mathbf a$. Hai cột là $(1, 1)$ và $(-1, 0)$, đường chéo là 1 và 0, và tổng là 1.
:::

Trong không gian, phép quay có thêm một con số trên đường chéo, số 1 của chính trục quay. Số nguyên trừ 1 thì vẫn nguyên, nên không có gì thay đổi: một tinh thể có mạng chỉ có các phép quay bậc 1, 2, 3, 4 và 6. Các phép quay phản xạ thì mất đi một số 1 chứ không được thêm. Phần quay của chúng cũng chỉ có năm bậc ấy.

## Hình năm cạnh trên sàn {#sec:wlp-pentagons}

Bây giờ đến dự đoán của bạn. Góc của một hình năm cạnh đều là 108°. Ba góc như thế quanh một điểm lấp 324°, và còn lại một khe 36°. Viên thứ tư không lọt vào (@fig:wlp-pentagons). Bạn cũng có thể để một góc chạm vào cạnh thẳng của một viên khác. Khi ấy phải lấp 180°, một hình năm cạnh chiếm 108°, và 72° còn lại hẹp quá đối với viên thứ hai. Vậy câu trả lời là không. Sàn lát bằng hình năm cạnh đều lúc nào cũng có khe.

::: figure fig:wlp-pentagons {fig=f7-13-pentagons-leave-gaps width=1}
Ba hình năm cạnh quanh một điểm để lại một khe 36°. Bên phải là một sàn hình năm cạnh cứ lặp lại, với các khe màu xám.
:::

Đừng lẫn điều này với giới hạn tinh thể học. Đó là hai câu khác nhau. Hình bên phải cho thấy những hình năm cạnh nằm trong một trật tự hoàn hảo, có bước hẳn hoi. Cái mà nó không thể có là một phép quay 72° đưa *cả sàn* về như cũ. Mỗi viên có phép quay một phần năm vòng của nó, còn sàn thì không. Với những viên có năm cạnh nhưng không đều, bạn còn lấp được hết các khe. Hãy vẽ một hình vuông có cái mái ở trên, như ngôi nhà trong tranh trẻ con: những viên như thế lát kín được một cái sàn.

Với phân tử cũng vậy. Các vòng năm của ferrocene giữ nguyên hình dạng khi chúng vào trong tinh thể. Phép quay 72° là một phép của cái vòng, và không phải là một phép của tinh thể. **Giới hạn này nói về cả hình mẫu, không nói về các mảnh ở trong đó.**

::: figure fig:wlp-check-eight {fig=f7-13-check-order-eight width=1}
Cho phần tự kiểm tra: một cái sàn gồm hình tám cạnh và hình vuông nhỏ. Điểm A là điểm giữa của một hình tám cạnh, B là điểm giữa của một hình vuông.
:::

::: check chk:wlp-five
1. Trong @fig:wlp-check-eight, hình tám cạnh nào cũng có một phép quay 45°. Vì sao cái sàn không có? Nó có phép quay nào quanh A, và phép quay nào quanh B?
2. Một người bạn tìm được một ma trận gồm các số nguyên, có tổng 3, cho một "phép quay" của mạng. Bạn nói gì?
3. Ở dòng nào của lập luận với bước ngắn nhất, ta đã dùng điều là *có* một bước ngắn nhất?
4. Một tinh thể protein chứa những vòng gồm năm phân tử như nhau. Điều này có trái với giới hạn tinh thể học không?
:::
