---
title: Một sợi tự xoắn lại
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/06-a-thread-that-winds.md
source_hash: b6326a76
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hàng không có bước chuyển nào ở một nhiệt độ. Nhưng một hàng có thể thay đổi đủ nhanh để có ích. Trong cơ thể bạn có rất nhiều hàng như thế.

## Xoắn hay lỏng {#sec:nei-wound}

Một chuỗi amino acid trong nước có thể lỏng, hoặc có thể xoắn lại thành một hình xoắn ốc (@sec:pep-helix). Một vòng xoắn có 3,6 mắt xích, và một liên kết hydrogen đi từ mỗi mắt xích đến mắt xích thứ tư sau nó. Hãy lấy một sợi có $n$ mắt xích, và cho mỗi mắt xích là *xoắn* hoặc *lỏng*. Đây lại là hai màu của bạn.

::: figure fig:nei-helix {fig=p6-13-helix-and-thread width=1 interactive=p6-13-helix-and-thread}
Một sợi mười mắt xích, lúc lỏng và lúc xoắn. Mỗi quả cầu là một mắt xích. Trong hình động, bạn xoay được cả hai.
:::

Xoắn tiếp thì tốn bao nhiêu? Mắt xích tiếp theo bỏ đi nhiều cách nằm lỏng của mình và được một liên kết hydrogen. Hai thứ gần như bù nhau. Chúng ta viết thừa số $s$ cho mỗi mắt xích xoắn thêm, gọi là *bước*. Khi $s$ lớn hơn 1, xoắn tiếp thì có lợi. Với phần lớn các xoắn ốc trong nước, $s$ nhỏ đi khi ấm lên, vì thế xoắn ốc tan ra.

Còn lúc bắt đầu? Liên kết hydrogen đầu tiên chỉ đóng lại khi ba mắt xích nằm giữa hai đầu của nó đã vào đúng chỗ. Chúng bỏ đi những cách nằm lỏng của mình mà không được gì. Vì vậy mỗi lần bắt đầu tốn thêm một thừa số $a$, nhỏ hơn 1 rất nhiều.

::: figure fig:nei-start-dear {fig=p6-13-start-is-dear width=1}
Trọng số của một sợi có một đoạn xoắn ở một chỗ, với $s = 1{,}4$. Lúc bắt đầu tốn một thừa số 1000. Mỗi mắt xích tiếp theo trả lại một ít, và sau 21 mắt xích thì phần mất đã được bù.
:::

## Đếm một đoạn xoắn {#sec:nei-zipper}

::: law law:nei-zipper (Sợi có một đoạn xoắn) {lean="none: một tổng hữu hạn, được tính trong ví dụ dưới đây"}
Giả sử một sợi $n$ mắt xích có nhiều nhất *một* đoạn xoắn. Một đoạn $j$ mắt xích có trọng số $a\,s^{\,j}$, và có $n - j + 1$ chỗ để nằm. Vậy
$$ q = 1 + a\sum_{j=1}^{n}(n-j+1)\,s^{\,j}. $$ {#eq:nei-zipper}
Số mắt xích xoắn trung bình là
$$ \frac{a}{q}\sum_{j=1}^{n} j\,(n-j+1)\,s^{\,j}. $$ {#eq:nei-wound}
:::

Số 1 là sợi lỏng hoàn toàn. Đếm các chỗ thì dễ: trong một sợi mười mắt xích, một đoạn bốn có thể bắt đầu ở mắt xích 1, 2, và cứ thế đến 7.

::: example ex:nei-helix (Một sợi hai mươi mắt xích)
Lấy $a = 1/1000$ và $s = 1$, tức là xoắn tiếp thì không tốn gì và cũng không lợi gì.

*Đếm.* Tổng trên mọi đoạn là $20 + 19 + \dots + 1 = 210$, và $q = 1 + 0{,}210$. Vậy $0{,}210/1{,}210 = 17$ % số sợi có một đoạn xoắn. Độ dài trung bình của đoạn ấy là 7,3 mắt xích, một phần ba sợi. Tính chung, $0{,}174\times7{,}3/20 = 6{,}4$ % số mắt xích đang xoắn.

*Cho bước tốt hơn.* Một chương trình làm các tổng còn lại:

| Bước $s$ | 1,0 | 1,1 | 1,2 | 1,4 |
| ---------------- | ---: | ---: | ---: | ---: |
| 20 mắt xích | 6 % | 16 % | 33 % | 69 % |
| 100 mắt xích | 28 % | 80 % | 90 % | 95 % |

*Nhìn lại.* Một thay đổi nhỏ của bước, từ 1,0 lên 1,1, đưa sợi dài từ chỗ phần lớn là lỏng sang chỗ phần lớn là xoắn. Sợi ngắn hầu như không nhận ra điều đó.
:::

::: figure fig:nei-long-threads {fig=p6-13-long-threads-melt-sharply width=1}
Tỉ lệ các mắt xích xoắn theo bước $s$, với những sợi 10, 20, 40 và 100 mắt xích, khi thừa số bắt đầu là 1/1000. Đi từ phải sang trái là xoắn ốc tan ra.
:::

Vì sao sợi dài lại dứt khoát hơn? Cái giá của lúc bắt đầu chỉ trả một lần. Trong một sợi dài, nó có nhiều chỗ để xảy ra, và nhiều mắt xích chia nhau cái giá ấy. Trong một sợi mười mắt xích, có quá ít mắt xích để kiếm lại phần đã mất. Vì vậy những đoạn ngắn cắt ra từ một protein thường lỏng trong nước, còn những đoạn dài thì giữ được dạng xoắn.

*Quy tắc hỏng ở đâu.* Một sợi 100 mắt xích có đủ chỗ cho hai hoặc ba đoạn xoắn, mà @law:nei-zipper thì cấm điều đó. Khi cho phép mọi số đoạn, bốn con số của sợi dài là 35, 76, 88 và 94 %. Với sợi ngắn thì hầu như không có gì thay đổi.

*Một lần bắt đầu đo được.* Thừa số 1/1000 của chúng tôi là một số tròn. Với những sợi dài 14 đến 50 mắt xích, phần lớn là alanine, các phép đo được khớp với 0,003 [@yeritsyan2022].

## Một hàng hiếm khi đứt {#sec:nei-same-grid}

Hãy so điều này với cái hàng ở mục đầu tiên. Xoắn và lỏng là sẫm và nhạt. Thừa số bắt đầu $a$ là cái giá cho *hai* đầu của một đoạn. Ở đó, hai chỗ đứt tốn thừa số $\mathrm{e}^{-4K}$, nên $a = 1/1000$ nghĩa là $K = 1{,}7$: một hàng lạnh, trong đó chỗ đứt rất hiếm. Bước $s$ nói màu nào được ưa hơn. Trong một hàng, ngay cả một sợi vô tận cũng tan dần từng chút một. Với $a$ của chúng tôi, tỉ lệ các mắt xích xoắn của nó đi từ 15 % ở $s = 0{,}94$ đến 84 % ở 1,06. Đó là một khoảng hẹp, nhưng không có góc nhọn nào.

Vậy các láng giềng có thể làm cho một thay đổi trở nên dứt khoát, ngay cả ở nơi không thể có góc nhọn. Chỉ cần lúc bắt đầu thì đắt và mỗi bước sau thì rẻ. Đó là tính hợp tác trong một hàng.

::: figure fig:nei-four-stories {fig=p6-13-same-grid-four-stories width=1}
Một phép đếm và bốn câu chuyện: sẫm và nhạt nghĩa là gì, cái giá là gì, và người ta thấy gì.
:::

::: check chk:nei-thread
1. Trong một sợi 10 mắt xích, một đoạn xoắn 4 mắt xích có thể nằm ở bao nhiêu chỗ? Còn một đoạn 10 mắt xích?
2. Hai sợi 15 và 60 mắt xích cùng ở trong một cốc nước ấm có $s = 1{,}05$. Sợi nào có tỉ lệ mắt xích xoắn lớn hơn?
3. Giả sử lúc bắt đầu không tốn gì, $a = 1$. Khi ấy sợi dài có còn tan dứt khoát hơn sợi ngắn không? Hãy nghĩ đến cái vòng có $b = 1$.
:::
