---
title: Trong một phòng và giữa các phòng
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/02-inside-and-between.md
source_hash: 8a65fc08
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong @fig:man-inside-and-between có hai mũi tên. Mũi tên ngắn nói các kết quả trong một phòng thí nghiệm lệch nhau bao xa. Mũi tên dài nói trung bình của các phòng lệch nhau bao xa. Chúng ta muốn có một con số cho mỗi mũi tên.

::: figure fig:man-inside-and-between {fig=f3-11-inside-and-between width=1}
Chín phòng thí nghiệm đã báo cáo ba kết quả cho iodine. Mũi tên ngắn: độ phân tán thường gặp trong một phòng, $s_\mathrm{r}$. Mũi tên dài: độ phân tán thường gặp giữa các phòng, $s_\mathrm{L}$. Mỗi mũi tên dài một độ lệch chuẩn. Dữ liệu: [@phillips2016, Table 2].
:::

Mũi tên ngắn thì dễ. Mỗi phòng có $s$ riêng từ ba kết quả của mình. Một $s$ từ ba kết quả là một phỏng đoán kém (@sec:sca-scatter-of-s), nhưng chín cái gộp lại là một phỏng đoán tốt. Chúng ta lấy trung bình của các *bình phương*, vì thứ cộng được với nhau là bình phương.

Mũi tên dài thì có một cái bẫy. Hãy lấy chín trung bình và tính độ lệch chuẩn của chúng. Đó có phải là độ phân tán giữa các phòng không? Gần đúng. Nhưng trung bình của ba kết quả cũng phân tán do may rủi, dù mọi phòng có giống hệt nhau. Một phần của điều bạn thấy giữa các phòng đến từ bên trong.

::: derivation der:man-two-parts (Hai phần của một thí nghiệm liên phòng)
Phòng nào cũng làm $N$ kết quả.

1. Viết một kết quả thành
$$ \text{kết quả} = \text{giá trị thật} + \text{sai số của phòng} + \text{sai số của riêng lần này}. $$
Sai số của phòng giống nhau trong cả $N$ kết quả của phòng ấy. Giữa các phòng, nó phân tán với độ lệch chuẩn $s_\mathrm{L}$. Sai số của từng lần thì lần nào cũng mới, và nó phân tán với $s_\mathrm{r}$.
2. Lấy trung bình của $N$ kết quả ở một phòng. Sai số của phòng ở lại nguyên vẹn. Sai số của các lần bù trừ nhau một phần, và trung bình của chúng phân tán $s_\mathrm{r}/\sqrt{N}$. Hai sai số không biết gì về nhau, nên bình phương của chúng cộng lại, như ở @eq:sca-shared-part:
$$ s_\mathrm{means}^2 = s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}. $$
3. Thí nghiệm cho chúng ta $s_\mathrm{means}$ và $s_\mathrm{r}$. Vậy có thể trừ phần nhỏ đi:
$$ s_\mathrm{L}^2 = s_\mathrm{means}^2 - \frac{s_\mathrm{r}^2}{N}. $$ {#eq:man-between}
4. Bây giờ hãy hỏi về một kết quả duy nhất từ một phòng mà bạn không biết gì. Nó có mỗi loại một sai số:
$$ s_\mathrm{R}^2 = s_\mathrm{L}^2 + s_\mathrm{r}^2. $$ {#eq:man-both}
:::

::: lean der:man-two-parts
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra bước 2 và bước 4 cho số lần lặp lại bất kì. Bước 1 được đưa vào nguyên như thế: mỗi kết quả là một tổng như vậy, và không có hai sai số nào phụ thuộc vào nhau. Hai phần trong chứng minh là hai phần thật. Một thí nghiệm chỉ cho những phỏng đoán về chúng, và với phỏng đoán thì vế phải của bước 3 có thể ra dưới 0.
:::

Bước 1 là một mô hình, và nó đứng vững chừng nào mọi phòng lặp lại tốt gần như nhau. Trong @fig:man-iodine-by-laboratory, điều đó chỉ đúng một cách đại khái. L118 có $s = 1{,}0$ còn L160 có 11,8. Vậy $s_\mathrm{r}$ tính ra tả một phòng điển hình chứ không tả riêng phòng nào.

::: example ex:man-iodine (Tách kết quả iodine bằng tay)
Trong thí nghiệm với các viên thuốc, hai phần lớn bao nhiêu?

Chúng ta lấy chín phòng có ba kết quả. L152 chỉ báo cáo một kết quả và L103 hai.

| Phòng | L107 | L115 | L118 | L123 | L137 | L139 | L160 | L179 | L182 |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| trung bình | 136,0 | 124,0 | 141,0 | 131,3 | 204,3 | 103,3 | 148,0 | 131,0 | 123,7 |
| $s^2$ | 37 | 3 | 1 | 114,3 | 6,3 | 60,3 | 139 | 7 | 5,3 |

*Bên trong.* Chín bình phương cộng lại được 373,3. Trung bình của chúng là $373{,}3/9 = 41{,}5$, nên $s_\mathrm{r} = \sqrt{41{,}5} = 6{,}4$ mg/kg.

*Các trung bình.* Độ lệch chuẩn của chúng là $s_\mathrm{means} = 27{,}9$ mg/kg, và bình phương là 776.

*Giữa các phòng.* Với @eq:man-between
$$ s_\mathrm{L} = \sqrt{776 - \frac{\qty{41.5}{}}{3}} = \sqrt{762} = \qty{27.6}{mg/kg}. $$

*Cả hai.* Với @eq:man-both
$$ s_\mathrm{R} = \sqrt{762 + \qty{41.5}{}} = \qty{28.4}{mg/kg}. $$

Có hợp lí không? Mũi tên dài gấp bốn lần mũi tên ngắn, như trong hình. Bây giờ hãy nhìn các bình phương. Trong 803 của $s_\mathrm{R}^2$, 762 đến từ các phòng thí nghiệm. Đó là 95 phần trăm.
:::

Nếu mỗi phòng làm 100 lần chứ không phải ba thì sao? Khi ấy số 14 mà chúng ta đã trừ đi co lại còn 0,4, và các trung bình vẫn phân tán 27,6. Với giá trị chung của thí nghiệm, làm thêm nhiều lần ở vẫn những phòng ấy gần như vô ích. Thêm phòng thì có ích (@fig:man-more-repeats-or-more-houses).

::: figure fig:man-more-repeats-or-more-houses {fig=f3-11-more-repeats-or-more-houses width=1}
Độ không đảm bảo của giá trị chung, tính từ hai phần trong @ex:man-iodine. Vòng tròn rỗng: chín phòng, mỗi phòng một, hai, ba kết quả hoặc nhiều hơn. Chấm đặc: mỗi phòng một kết quả, với 9, 18, 27 phòng hoặc nhiều hơn.
:::

@fig:man-two-sliders cho bạn tự đặt hai phần.

::: figure fig:man-two-sliders {fig=f3-11-two-sliders width=1 interactive=two-sliders}
Sáu phòng thí nghiệm mô phỏng, mỗi phòng ba kết quả. Trái: các phòng lệch nhau ít, nhưng không phòng nào lặp lại chính mình cho tốt. Giữa: hai phần bằng nhau. Phải: phòng nào cũng lặp lại tốt, và các phòng không hợp nhau. Các vạch là trung bình.
:::

Hãy bắt đầu với độ phân tán giữa các phòng bằng 0, và chỉ nhìn các trung bình. Chúng vẫn khác nhau. Người đọc thấy sáu trung bình đứng cạnh nhau sẽ tìm ra một phòng tốt nhất và một phòng kém nhất, mà thật ra không có phòng nào như thế.

Rồi hãy đặt bên trong là 8 và giữa các phòng là 1. Hình này làm như bạn, với @eq:man-between và 18 kết quả. Dưới dấu căn nó gặp một số nhỏ hơn 0, và nó viết 0. Đó không phải là lỗi. Một chỗ khác nhau nhỏ như thế giữa các phòng chìm mất trong các lần lặp lại, và thí nghiệm này không thấy được nó.

## Các bình phương, và bớt một phòng {#sec:man-one-less}

Hai số có bình phương cộng lại với nhau là hai cạnh ngắn của một tam giác vuông, và $s_\mathrm{R}$ là cạnh dài. Trong @fig:man-squares-of-a-trial bạn thấy vì sao phần nhỏ hầu như không đáng kể. Cạnh dài chỉ dài hơn cạnh lớn trong hai cạnh ngắn một chút.

::: figure fig:man-squares-of-a-trial {fig=f3-11-squares-of-a-trial width=1}
Hai phần vẽ thành các cạnh của một tam giác, tính bằng mg/kg. Trái: cả chín phòng. Phải: cùng thí nghiệm ấy khi không có L137. Tính từ [@phillips2016, Table 2].
:::

Tam giác bên phải là cùng thí nghiệm ấy khi không có L137. Độ phân tán giữa các phòng giảm từ 27,6 xuống 12,9. Bỏ phòng nào cũng vậy sao? @fig:man-without-one-laboratory lần lượt bỏ từng phòng trong chín phòng.

::: figure fig:man-without-one-laboratory {fig=f3-11-without-one-laboratory width=0.95}
Độ phân tán giữa các phòng, tính chín lần, mỗi lần bỏ một phòng. Đường kẻ là $s_\mathrm{L}$ với cả chín phòng. Tính từ [@phillips2016, Table 2].
:::

Tám phòng ra đi mà gần như không có gì thay đổi. Một phòng làm nên hơn nửa cả độ phân tán. Độ lệch chuẩn bình phương các khoảng cách, nên phòng ở 204 hét to hơn mọi phòng khác gộp lại. Bạn đã biết điều này từ Chương 10, và lời khuyên ở đó cũng đúng ở đây. Trước hết hãy tìm nguyên nhân, rồi quyết định, và viết ra cả hai kết quả. Với L137 thì chúng ta không có nguyên nhân. Vậy ta nói: *với cả chín phòng, $s_\mathrm{L} = 27{,}6$ mg/kg, và khi không có L137 thì là 12,9 mg/kg.*

::: pitfall pit:man-mean-as-proof (Phòng có độ phân tán nhỏ nhất)
L118 có $s$ nhỏ nhất trong tất cả, 1,0 mg/kg, và trung bình của nó nằm cao hơn giá trị chứng nhận 10 mg/kg. L123 có $s = 10{,}7$ và trúng giá trị ấy trong vòng 0,4. Đó là may mắn, vì với $s$ này thì trung bình của ba kết quả phân tán 6. Nhưng bài học thì chung cho mọi trường hợp. Một $s$ nhỏ trong một phòng nói rằng người ta lặp lại các bước ấy rất đều. Nó không nói gì về chính các bước ấy.
:::

::: check chk:inside-and-between
1. Năm phòng thí nghiệm, mỗi phòng làm hai kết quả. Các trung bình phân tán $s_\mathrm{means} = 5{,}0$ và $s_\mathrm{r}$ là 4,0, đều tính bằng mg/kg. Hãy tìm $s_\mathrm{L}$ và $s_\mathrm{R}$.
2. Trong một thí nghiệm khác, mỗi phòng làm một kết quả. Bạn có tìm được $s_\mathrm{r}$ không? Có tìm được $s_\mathrm{R}$ không?
3. Mọi phòng của một thí nghiệm dùng chung một chai dung dịch chuẩn, và nó loãng hơn 5 phần trăm. Bạn thấy điều đó ở phần nào trong hai phần?
4. Bạn có tiền cho 12 lần phân tích các viên thuốc. Nên đặt 12 lần ở một phòng, hay mỗi phòng một lần ở 12 phòng?
:::
