---
title: Những tấm thẻ bị xáo
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/01-shuffled-cards.md
source_hash: 72d26c51
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với giấy. Trên một tấm thẻ không có mức nào, cũng không có nhiệt độ. Chỉ có việc đếm.

## Hai tấm thẻ, rồi hai trăm tấm {#sec:keq-cards}

Lấy một thẻ HH và một thẻ DD, rồi cắt đôi chúng. Bạn có bốn nửa: hai nửa mang chữ H và hai nửa mang chữ D. Hãy tạm đặt tên cho chúng: H1, H2, D1, D2. Bây giờ dán lại. Có bao nhiêu cách?

H1 đi được với H2, với D1 hoặc với D2. Khi đó hai nửa kia không còn gì để chọn. Vậy có ba cách. Một cách cho lại HH và DD. *Hai* cách cho hai thẻ HD.

::: figure fig:keq-why-four {fig=p6-07-why-four width=1}
Trái: ba cách dán bốn nửa. Phải: một tấm thẻ có nửa trái và nửa phải. Trong bốn góc bằng nhau, hai góc là HD, một góc là HH và một góc là DD.
:::

Phía bên phải của @fig:keq-why-four nói đúng điều đó cho một chồng lớn. Rút một nửa bên trái, rồi một nửa bên phải. Trong một chồng lớn, hai chữ cái đến thường xuyên như nhau. Vậy HH, HD, DH và DD có cùng khả năng, mỗi loại một phần tư. HD chiếm hai trong bốn góc, còn HH và DD mỗi loại một góc. Các tấm thẻ theo tỉ lệ 1 : 2 : 1.

::: example ex:keq-cards (Hai trăm tấm thẻ)
Có 200 nửa mang chữ H và 200 nửa mang chữ D. Chọn một nửa mang chữ H. Nó có 399 người bạn có thể ghép, và 200 trong số đó mang chữ D. Vậy khả năng gặp D là $200/399 = 0{,}5013$. Điều này đúng cho từng nửa trong 200 nửa mang chữ H, và mỗi lần trúng là một thẻ HD. Trung bình có
$$ 200\times\frac{200}{399} = \qty{100.25}{} \text{ thẻ HD}, \qquad \frac{200 - \qty{100.25}{}}{2} = \qty{49.87}{} \text{ thẻ HH}, $$
và cũng ngần ấy thẻ DD. Bây giờ hãy lập con số mà một nhà hoá học sẽ lập cho $\ce{H2 + D2 <=> 2 HD}$:
$$ \frac{\qty{100.25}{}^2}{\qty{49.87}{}\times\qty{49.87}{}} = \qty{4.04}{}. $$

*Nhìn lại.* Với nhiều thẻ hơn thì 4,04 tiến đến 4, vì 200 trên 399 tiến đến một nửa. Một lần xáo không cho đúng 100. Độ phân tán là bảy tấm thẻ, lên hoặc xuống, như với mọi phép đếm cỡ này (@law:thr-width).
:::

Vậy hằng số của các tấm thẻ là
$$ K_\mathrm{cards} = \frac{n_\mathrm{HD}^2}{n_\mathrm{HH}\,n_\mathrm{DD}} = \frac{2^2}{1\times1} = 4. $$ {#eq:keq-cards}
Ở đây $n$ là số thẻ của mỗi loại trong một chồng lớn.

Số 4 từ đâu ra? Mỗi HD mang theo một số 2, và có hai HD. Số 2 ấy nói: HD và DH là hai góc khác nhau, nhưng là cùng một tấm thẻ. Thẻ HH thì chỉ có một góc. Bạn đã biết số 2 này. Đó là số đối xứng của @law:stp-symmetry, mặc một bộ áo khác. Tấm thẻ có hai đầu giống nhau thì quay nửa vòng vẫn trông như cũ, còn tấm thẻ có hai đầu khác nhau thì không.

::: figure fig:keq-shuffle {fig=p6-07-shuffle-in-frames width=1 interactive=shuffle-in-frames}
Hai trăm tấm thẻ, lúc đầu một nửa là HH và một nửa là DD. Ở mỗi bước, hai tấm thẻ được rút hú hoạ và đổi nửa cho nhau. Các khung hình cho thấy chồng thẻ sau 0, 50, 200 và 1000 bước. Trong hình động, bạn tự chọn bước.
:::

@fig:keq-shuffle làm việc ấy từ từ. Ở mỗi bước, hai tấm thẻ được rút và đổi cho nhau một nửa. Lúc đầu, gần như lần đổi nào cũng tạo ra HD. Về sau, số lần đổi làm mất HD cũng nhiều như thế. Sau vài trăm bước, số thẻ HD ở lại gần 100 và chỉ còn rung rinh. Chồng thẻ không đứng yên. Nó đã đến phân bố có nhiều cách nhất, và đó chính là bức tranh về cân bằng trong Chương 1.

## Chất khí đã nói gì {#sec:keq-old-points}

Bây giờ đến chất khí. Năm 1934, hai nhóm đo phần của ba loại phân tử trong những chất khí đã cân bằng. Một bài tổng quan năm 1948 gom các hằng số của họ lại một chỗ [@woolley1948]. @fig:keq-old-points vẽ các điểm ấy.

::: figure fig:keq-old-points {fig=p6-07-k-from-the-old-points width=1}
Hằng số của $\ce{H2 + D2 <=> 2 HD}$, do hai nhóm đo giữa 83 và 741 K. Chúng tôi đọc các điểm từ Hình 5 của [@woolley1948]. Đường gạch là con số của các tấm thẻ.
:::

Bạn thấy gì?

- *Chất khí không phải là chồng thẻ.* Khi lạnh, hằng số chỉ hơn 2 một chút.
- *Nó leo lên.* Ở 298 K nó gần 3,3, và khi nóng nó đến gần 4.
- *Nó phân tán.* Ở 670 K, một điểm nằm ở 4,20 và một điểm khác ở 3,35. Với một phép đo thời ấy, không thể tin quá mức chừng 10 %.

Vậy các tấm thẻ đúng với khí nóng. Khi lạnh, có điều gì đó chống lại $\ce{HD}$. Các nguyên tử của nó vẫn có những hạt nhân như trước, và liên kết vẫn là liên kết ấy. Nhưng có một cái giá mà giấy không biết. Bạn đoán được phải tìm ở đâu: tấm thẻ không có mức nào.

::: check chk:keq-three-letters
Bây giờ có 100 thẻ AA, 100 thẻ BB và 100 thẻ CC được cắt đôi và xáo lên (@fig:keq-three-letters). *(a)* Trong 300 tấm thẻ mới, bao nhiêu tấm có hai chữ giống nhau? *(b)* Bao nhiêu tấm mang chữ AB? *(c)* Lúc này hằng số của $\text{AA} + \text{BB} \rightleftharpoons 2\,\text{AB}$ là bao nhiêu?
:::

::: figure fig:keq-three-letters {fig=p6-07-check-three-letters width=1}
Ba loại thẻ, và chín góc của một nửa trái với một nửa phải. Hãy điền các chữ cái rồi đếm.
:::
