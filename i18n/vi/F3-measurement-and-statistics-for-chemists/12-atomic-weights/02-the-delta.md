---
title: Delta
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/02-the-delta.md
source_hash: 7460ad97
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao phân biệt 158 nguyên tử nặng với 153 trong một triệu? Máy đo phổ khối lượng có thể tách các nguyên tử theo khối lượng. Quyển P1, Chương 4, cho thấy nó làm thế nào. Hydrogen của nước đi vào dưới dạng khí, và hai dòng điện đi ra, một cho các nguyên tử nhẹ và một cho các nguyên tử nặng. Tỉ số của hai dòng điện đáng lẽ là tỉ số của số nguyên tử.

Nhưng không phải vậy. Một máy như thế cho khối lượng này đi qua dễ hơn khối lượng kia một chút, dễ hơn bao nhiêu thì không ai biết rõ, và ngày mai lại là một số khác. Hãy nhìn ba số đọc này, lấy lần lượt. Các con số do chúng tôi đặt ra, nhưng rắc rối là có thật.

| Thứ tự | Trong máy | Số nguyên tử nặng cho một triệu nguyên tử nhẹ, theo máy |
| --- | ------------ | ---------- |
| 1 | nước chuẩn | 169,3 |
| 2 | nước cam | 172,2 |
| 3 | nước chuẩn | 169,6 |

Ta biết nước chuẩn: nó phải cho 155,76. Máy lệch gần 9 phần trăm, và từ số đọc thứ nhất đến số đọc thứ ba nó còn trôi đi. Nước cam chỉ khác nước máy có 3 phần trăm. Cái máy này có ích gì không?

Có, nếu bạn không hỏi nó chính tỉ số ấy. Trước và sau nước cam là cùng một mẫu chuẩn, giống như quả cầu A đứng trước và sau quả cầu B trong @sec:tru-drift. Vào lúc ở giữa, khi nước cam đang trong máy, máy hẳn sẽ hiện 169,45 cho mẫu chuẩn. Bây giờ hãy chia: $172{,}2/169{,}45 = 1{,}0162$. Máy nhân một tỉ số với thừa số nào thì nó nhân cả hai với thừa số ấy, và trong thương thì thừa số biến mất (@fig:awt-ratio-against-a-standard). Đó là cách chữa độ chệch tốt nhất mà ta biết (@sec:tru-cancel): đừng hiệu chính nó, hãy để nó tự triệt tiêu.

::: figure fig:awt-ratio-against-a-standard {fig=f3-12-ratio-against-a-standard width=1}
Hai loại nước, một cái máy, một thừa số chưa biết. Cả hai số đọc đều sai, và thương của chúng thì đúng. Các số đọc do chúng tôi đặt ra, còn các tỉ số thật lấy từ [@possolo2015, example E33].
:::

Thương này lúc nào cũng gần 1. Vì vậy người ta bỏ số 1 đi và nói phần còn lại bằng phần nghìn.

::: definition def:awt-delta (Delta đồng vị) {lean="none: một định nghĩa, không có gì để chứng minh"}
Gọi $R$ là số nguyên tử nặng ứng với mỗi nguyên tử nhẹ trong một mẫu, và $R_\mathrm{std}$ là tỉ số ấy trong một mẫu chuẩn đã thoả thuận. **Delta đồng vị** của mẫu là
$$ \delta = \frac{R}{R_\mathrm{std}} - 1. $$ {#eq:awt-delta}
Người ta ghi nó bằng phần nghìn: 1 ‰ là một phần trong một nghìn. Với hydrogen, mẫu chuẩn là một loại nước tên là VSMOW và $R_\mathrm{std} = 155{,}76\times 10^{-6}$ [@possolo2015, example E33].
:::

Nước cam có $\delta = +16{,}2$ ‰. Nói bằng lời: với cùng số nguyên tử nhẹ, nó có nhiều nguyên tử nặng hơn nước chuẩn 1,62 phần trăm. Nước máy có $-16{,}8$ ‰.

Dấu trừ trước một lượng thì trông lạ. Nhưng delta không phải là một lượng. Nó là một vị trí trên cây thước, và nước chuẩn ngồi ở số 0 vì ta đặt nó ở đó. Cây thước này có đầu mút không? Bên trái thì có. Hydrogen không có một nguyên tử nặng nào thì có $R = 0$, nên $\delta = -1000$ ‰, và không thể ít hơn thế. Bên phải không có bức tường như vậy. @fig:awt-delta-ruler vẽ cây thước ba lần.

::: figure fig:awt-delta-ruler {fig=f3-12-delta-ruler width=1 interactive=delta-ruler}
Các delta của hydrogen. Mỗi cây thước ở dưới là một đoạn của cây thước ngay trên nó. Thanh tím thuộc về mục sau. Dữ liệu: các con sông từ [@usgsrivers2000], hai cốc nước từ [@possolo2015, example E33].
:::

## Từ delta đến nguyên tử khối {#sec:awt-delta-to-weight}

Máy cho ta delta, còn bảng thì ghi nguyên tử khối. Bốn bước ngắn dẫn từ cái này đến cái kia.

::: derivation der:awt-from-delta (Nguyên tử khối từ delta) {lean="none: tính toán với các số đo được"}
1. Giải @eq:awt-delta để tìm tỉ số: $R = R_\mathrm{std}\,(1 + \delta)$.
2. Đi từ tỉ số đến phần. Với mỗi nguyên tử nhẹ có $R$ nguyên tử nặng, và gộp lại là $1 + R$ nguyên tử. Vậy phần của các nguyên tử nặng là
$$ x = \frac{R}{1 + R}. $$ {#eq:awt-ratio-to-share}
3. Đặt phần này lên bập bênh của @eq:awt-weight:
$$ A_\mathrm{r} = \qty{1.0078250}{}\,(1 - x) + \qty{2.0141018}{}\,x = \qty{1.0078250}{} + \qty{1.0062768}{}\,x. $$ {#eq:awt-hydrogen-weight}
4. Mỗi 1 ‰ làm được bao nhiêu? Vì $R$ nhỏ như thế, $1 + R$ gần bằng 1 và $x$ gần bằng $R$. Khi $\delta$ tăng 0,001 thì $x$ tăng $0{,}001\times 155{,}76\times 10^{-6}$ và $A_\mathrm{r}$ tăng
$$ \qty{1.0062768}{}\times \qty{0.001}{}\times \qty{155.76e-6}{} = \qty{1.57e-7}{}. $$ {#eq:awt-step}
:::

Nước chuẩn có $A_\mathrm{r} = 1{,}0079817$, và mỗi phần nghìn thêm vào 0,000000157. Đó là một đường thẳng (@fig:awt-delta-to-weight), và bạn có thể đi trên nó theo cả hai chiều. Nó cũng chuyển được độ không đảm bảo. Delta của nước cam có độ không đảm bảo đo chuẩn 1,7 ‰, nên nguyên tử khối của nó có $1{,}7\times 1{,}57\times 10^{-7} = 2{,}7\times 10^{-7}$.

::: figure fig:awt-delta-to-weight {fig=f3-12-delta-to-weight width=0.85}
Từ delta đến nguyên tử khối của hydrogen. Dải nâu đi lên từ delta của nước cam cùng với độ không đảm bảo của nó, rẽ ở đường thẳng, và tới nguyên tử khối.
:::

::: example ex:awt-juice (Hai cốc nước, bảy chữ số thập phân)
Nước cam có $\delta = +16{,}2$ ‰ và nước máy có $-16{,}8$ ‰, mỗi số có độ không đảm bảo đo chuẩn 1,7 ‰ [@possolo2015, example E33]. Hai nguyên tử khối của hydrogen là bao nhiêu, và chênh lệch có thật không?

*Giải.*

| Bước | Nước cam | Nước máy |
| ------------- | ------- | ------- |
| $R$, trong một triệu | $155{,}76\times 1{,}0162 = 158{,}28$ | $155{,}76\times 0{,}9832 = 153{,}14$ |
| $x$, trong một triệu | 158,26 | 153,12 |
| $A_\mathrm{r}$ | 1,0079843 | 1,0079791 |

Chênh lệch là $5{,}2\times 10^{-6}$. Mỗi giá trị có độ không đảm bảo $2{,}7\times 10^{-7}$, và các độ không đảm bảo riêng rẽ cộng theo bình phương (@sec:sca-squares-add), nên chênh lệch có $\sqrt{2}\times 2{,}7\times 10^{-7} = 3{,}8\times 10^{-7}$. Chênh lệch gấp 14 lần độ không đảm bảo của nó. Nó là thật.

*Còn các con số khác thì sao?* Khối lượng của hai đồng vị và tỉ số của mẫu chuẩn cũng có độ không đảm bảo. Nhưng cả hai cốc dùng chung ba con số ấy. Nếu nước chuẩn có nhiều hydrogen nặng hơn ta tưởng một chút, cả hai kết quả sẽ cùng nhích lên, và chênh lệch hầu như không đổi.

*Nhìn lại.* Hãy đi đường tắt dọc theo đường thẳng: 33,0 ‰ nhân với $1{,}57\times 10^{-7}$ lại là $5{,}2\times 10^{-6}$.
:::

Các con số đứng sau ví dụ này lấy từ một bản hướng dẫn của viện đo lường Hoa Kỳ. Bản ấy in 1,0079837 và 1,0079813 cho hai cốc nước, với cùng kết luận. Hai số này không suy ra được từ các delta mà chính nó đưa ra, và phần ghi chú của chương nói vì sao chúng tôi in những số khác.

## Vì sao quả cam nặng hơn? {#sec:awt-orange}

Cả hai cốc đều từ Florida. Cây cam uống đúng thứ nước mưa chảy vào các vòi nước. Nó lấy thêm hydrogen nặng ở đâu?

Nó không lấy thêm. Nó mất loại nhẹ. Nước rời những chiếc lá ấm dưới dạng hơi, và một phân tử có nguyên tử nặng thì khó bay đi hơn một chút. Phần nước ở lại trong cây giàu ²H hơn (@fig:awt-orange-tree). Bản báo cáo của một cuộc khảo sát các đồng vị trong tự nhiên nói rằng nước trong nước cam có thể cao hơn nước mưa và nước ngầm tại chỗ tới 40 ‰ [@usgsranges2002, p. 6]. Nước cam của chúng ta cao hơn nước máy 33 ‰.

Điều này có ích. Có loại nước cam được cô đặc thành xi rô, chở đi xa, rồi pha lại bằng nước máy ở nơi khác. Vị của nó vẫn thế, nhưng nước trong đó chưa bao giờ đi qua một cái cây, và delta của nó nói ra điều này. Ngay từ năm 1973 người ta đã phân biệt nước cam tự nhiên với nước cam pha lại bằng cách ấy [@usgsranges2002, p. 6].

::: figure fig:awt-orange-tree {fig=f3-12-orange-tree width=1}
Cây mất nhiều nước nhẹ hơn nước nặng. Chúng tôi chọn số chấm sao cho dễ thấy. Trong tự nhiên cứ khoảng 6400 nguyên tử hydrogen mới có một nguyên tử nặng, và thay đổi chỉ là vài phần trăm của số đó. Bên phải là một cốc nước cam vừa vắt, và một cốc đã cô đặc rồi pha lại. Hầu hết nước trong cốc thứ hai là nước máy, nên chúng tôi gán cho nó delta của nước máy. Các delta: [@possolo2015, example E33].
:::

Vậy nguyên tử khối của hydrogen phụ thuộc vào cái cây, ấm nước và thời tiết. Thế thì một cái bảng in được con số nào?

::: check chk:the-delta
1. Một loại nước có 140,2 nguyên tử ²H cho một triệu nguyên tử ¹H. Delta của nó là bao nhiêu?
2. Một phòng thí nghiệm báo cáo $\delta = -40$ ‰ cho một loại nước. Chai nước chuẩn của họ đã mở nắp suốt một năm, và một phần nước đã bay hơi. Delta thật của mẫu cao hơn hay thấp hơn $-40$ ‰?
3. Có người bán "nước không có deuterium" với $\delta = -900$ ‰. Tên ấy có đúng không? Trong một triệu nguyên tử còn lại bao nhiêu nguyên tử nặng?
4. Trong bảng có ba số đọc, bạn sẽ được bao nhiêu cho nước cam nếu chỉ dùng số đọc thứ nhất của mẫu chuẩn? Khác biệt có lớn hơn 1,7 ‰ không?
:::
