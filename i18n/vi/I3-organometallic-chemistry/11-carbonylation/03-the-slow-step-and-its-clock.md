---
title: Giai đoạn chậm và đồng hồ của nó
source: content/I3-organometallic-chemistry/11-carbonylation/03-the-slow-step-and-its-clock.md
source_hash: 8abc1aa7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có một bánh xe. Bây giờ hãy hỏi nó câu hỏi của chương này: ai chờ ai?

## Bốn cái bậc {#sec:cbn-four-orders}

::: law law:cbn-rate (Tốc độ của bánh xe rhodium) {evidence=lab:cbn-who-is-slow lean="none: một định luật tìm ra bằng phép đo"}
Trên một khoảng rộng, tốc độ của phản ứng với rhodium là

$$\text{tốc độ} = k\,[\mathrm{Rh}]\,[\ce{CH3I}].$$ {#eq:cbn-rate}

Ở đây $[\mathrm{Rh}]$ là toàn bộ rhodium trong chất lỏng. Methanol, acetic acid và carbon monoxide không có mặt trong định luật.

*Nó dừng ở đâu.* Phải có đủ carbon monoxide để bánh xe tiếp tục quay, và đủ methanol để làm lại iodomethane.
:::

Định luật này do Denis Forster và những người khác tìm ra trong những năm 1970 [@griffinthesis1997]. Hãy nhìn xem ai có mặt trong đó. Rhodium trở lại sau mỗi vòng, và iodomethane trở lại sau mỗi vòng. *Chỉ những gì không bị dùng hết mới có mặt trong định luật.* Những gì bị dùng hết thì không.

::: figure fig:cbn-orders {fig=i3-11-four-orders width=1}
Bốn cái bậc, và điều mà mỗi bậc nói.
:::

Bây giờ hãy dùng câu của Chương 10. Bậc bằng một nghĩa là một phần tử của chất ấy phải đến với dạng đang chờ, trước khi con đèo cao nhất ở lại sau lưng. Vậy có một dạng đang chờ, và iodomethane đến với nó. Trạm ấy có thể là trạm nào? Chỉ có thể là hình vuông. Sau ba trạm kia không cần iodomethane nữa.

Vậy hình vuông đứng chờ. Ở đây, chữ *giai đoạn chậm* có nghĩa như thế: kim loại đi qua các giai đoạn khác nhanh đến mức gần như toàn bộ kim loại đang đứng trước một cánh cửa này.

::: figure fig:cbn-queue {fig=i3-11-queue-at-one-door width=1}
Một trăm nguyên tử rhodium và bốn cánh cửa. Cửa thứ nhất hiếm khi mở, còn ba cửa kia để ngỏ. Các con số được chọn cho hình vẽ.
:::

::: definition def:cbn-resting-state (Trạng thái nghỉ) {lean="none: một định nghĩa"}
**Trạng thái nghỉ** của một chất xúc tác là dạng giữ phần lớn kim loại trong lúc phản ứng chạy.
:::

Trạng thái nghỉ có thể là một trạm của bánh xe, như ở đây. Nó cũng có thể đứng bên cạnh bánh xe, như phức đỏ (@def:hyg-off-cycle-species). Từ này cho biết kim loại ở đâu. Nó không cho biết ở đó kim loại có làm việc gì không.

## Bậc không không có nghĩa là "không cần" {#sec:cbn-order-zero}

::: proposition prop:cbn-zero-order (Hai lí do cho một bậc bằng không) {lean="none: một cách đọc @eq:cbn-rate, lí do có trong bài"}
Một bạn phản ứng có bậc không khi trạng thái nghỉ đã có nó rồi, hoặc khi nó chỉ đến sau con đèo cao nhất. Trong cả hai trường hợp, bánh xe đều cần nó.
:::

Carbon monoxide có cả hai lí do cùng một lúc. Hình vuông đã giữ sẵn hai phân tử. Và phân tử thứ ba đến ở giai đoạn 3, rất lâu sau con đèo.

Bây giờ hãy lấy ba điều dự đoán của bạn ra.

1. *Carbon monoxide có thể là một bên tham gia giai đoạn chậm không?* Không. Nếu có thì lượng của nó gấp đôi sẽ có nghĩa là tốc độ gấp đôi.
2. *Trạng thái nghỉ có thể là một dạng đang chờ carbon monoxide không?* Cũng không. Thêm carbon monoxide sẽ giúp được một dạng như thế.
3. *Chuyện gì xảy ra khi toàn bộ carbon monoxide bị lấy đi?* Bánh xe quay thêm một lát rồi dừng. Mỗi nguyên tử rhodium đi được đến phức acetyl có vị trí trống, và ở lại đó. Không ai đến.

Điều thứ ba không chỉ là một ý nghĩ. Trong một bài báo năm 2022, người ta lấy ion hình vuông, gắn vào những hạt nhựa rất nhỏ, rồi cho nó gặp iodomethane mà không có carbon monoxide. Hai dải của hình vuông biến mất. Còn lại một dải của một carbon monoxide trên kim loại, và một dải rộng ở gần 1700 cm⁻¹ của nhóm acetyl. Mọi thứ cứ giữ như thế. Rồi carbon monoxide đi vào, và hình vuông trở lại [@ivko2022]. Dưới khí nitrogen thì không có gì thay đổi.

Vậy đây là một cái bình mà trong đó "bạn phản ứng có bậc không" làm nên toàn bộ sự khác nhau giữa một bánh xe và một ngõ cụt.

::: figure fig:cbn-slide {fig=i3-11-turn-up-the-iodomethane width=1 interactive=turn-up-the-iodomethane}
Bốn con trượt và một tốc độ. Mỗi lượng là một bội số của lượng lúc đầu. Tính từ @eq:cbn-rate, có thêm một chút: khi carbon monoxide trở nên khan hiếm, tốc độ đi về không.
:::

## Hai câu chuyện, một định luật {#sec:cbn-two-stories}

Bây giờ hãy cẩn thận. Chúng ta đã nói: iodomethane có bậc một, vậy giai đoạn cộng là giai đoạn chậm. Đó có phải là câu chuyện duy nhất có thể có không?

::: derivation der:cbn-two-stories (Đi tiếp nhanh, hay quay lại nhanh) {lean="none: trạng thái dừng của một dạng, các dòng được viết đầy đủ"}
Gọi hình vuông là A, và phức methyl là B. A nhận iodomethane và trở thành B với hằng số $k_1$. B có thể mất lại iodomethane với $k_{-1}$, hoặc methyl của nó có thể bước sang với $k_2$. B hiếm, vậy cái gì được tạo ra thì phải rời đi (@def:nev-steady-state):

$$k_1[\mathrm{A}][\ce{CH3I}] = (k_{-1} + k_2)[\mathrm{B}].$$

Tốc độ là $k_2[\mathrm{B}]$, vậy

$$\text{tốc độ} = k_1\,\frac{k_2}{k_{-1}+k_2}\,[\mathrm{A}][\ce{CH3I}].$$ {#eq:cbn-two-stories}

*Câu chuyện một:* $k_2$ lớn hơn $k_{-1}$ nhiều. Phân số bằng 1, và tốc độ là tốc độ của giai đoạn cộng.

*Câu chuyện hai:* $k_{-1}$ lớn hơn $k_2$ nhiều. Khi ấy giai đoạn cộng là một bước nhanh đi tới đi lui, và bước chuyển của methyl là con đèo quyết định. Phân số là con số nhỏ $k_2/k_{-1}$.

Cả hai câu chuyện đều có bậc một theo rhodium, bậc một theo iodomethane và bậc không theo carbon monoxide.
:::

Vậy bốn cái bậc không phân biệt được hai câu chuyện. Các bậc cho biết *những gì đã đến với nhau* ở con đèo cao nhất: một rhodium, một iodomethane, và không có carbon monoxide thứ ba. Chúng đến với nhau vừa mới đây hay đã từ trước, các bậc không nói.

Đó là lí do Anthony Haynes và những người khác đi tìm chính B. Trong iodomethane *tinh khiết*, nơi giai đoạn cộng nhanh đến hết mức, họ tìm thấy các dải yếu của nó. Cứ một trăm nguyên tử rhodium thì có khoảng một nguyên tử ở dạng này. Từ cách lượng của nó đi theo các dải khác, họ tách được hai lối ra khỏi nhau, và thấy rằng bước chuyển của methyl nhanh còn đường về hầu như không đáng kể [@griffinthesis1997]. Đó là câu chuyện một.

::: example ex:cbn-one-in-a-hundred (Một phần trăm nói lên điều gì)
*Câu hỏi.* Trong iodomethane tinh khiết, cứ một trăm rhodium thì có một ở dạng B, và gần như tất cả những nguyên tử còn lại là A. B rời đi nhanh hơn A bao nhiêu lần?

*Tính.* Vào bao nhiêu thì ra bấy nhiêu: $k_\text{vào}[\mathrm{A}] = k_\text{ra}[\mathrm{B}]$. Vậy $k_\text{ra}/k_\text{vào} = [\mathrm{A}]/[\mathrm{B}] \approx 100$. Một lít iodomethane nặng 2,28 kg, tức là 16 mol [@pubchemiodomethane2026]. Với 1 mol/L, đường vào chậm hơn 16 lần, và thừa số là 1600.

*Tính theo năng lượng.* Thừa số 100 là $2 \times 5{,}7 = 11{,}4$ kJ/mol ở 25 °C.

*Nhìn lại.* Bây giờ bạn thấy vì sao không ai tìm thấy B trong nhà máy. Nó có ở đó, nhưng với lượng iodomethane bình thường thì nó chiếm chưa đến một phần nghìn. Một dụng cụ nhìn vào nhà máy thấy hình vuông và không thấy gì khác. Lần này, thứ mà người ta thấy *đúng là* một trạm của bánh xe.
:::

## Đồng hồ cho một nguyên tử {#sec:cbn-clock}

::: example ex:cbn-constant-from-a-barrier (Một rhodium chờ bao lâu?)
*Câu hỏi.* Hàng rào của giai đoạn cộng là $\Delta H^\ddagger = 50$ kJ/mol và $\Delta S^\ddagger = -165$ J/(K mol). Có 1 mol/L iodomethane ở 185 °C. Trung bình một nguyên tử rhodium đứng trong hình vuông bao lâu?

*Hằng số.* Bạn đã có nó từ Chương 7: $k = 0{,}046$ L/(mol s) (@ex:oxa-how-long-one-rhodium-waits).

*Thời gian.* Với 1 mol/L, xác suất là 0,046 trong mỗi giây. Thời gian chờ trung bình là một chia cho số ấy, $1/0{,}046 = 22$ s. Chu kì bán huỷ là $22 \times \ln 2 = 15$ s. Cả hai con số mô tả cùng một cái đồng hồ. Ở con số thứ nhất, một ít nguyên tử chờ lâu đã kéo giá trị trung bình lên.

*Số vòng trong một ngày.* Một ngày có 86 400 s, vậy một nguyên tử quay được $86\,400/22 = 4{,}0 \times 10^3$ vòng.

*Nhìn lại.* Nếu mỗi giai đoạn trong ba giai đoạn kia cũng lâu như thế thì một vòng sẽ cần 88 s. Chúng hầu như không mất chút thời gian nào. Toàn bộ thời gian của một vòng là thời gian ở một cánh cửa.
:::

Nhưng đó có phải là đồng hồ của nhà máy không? Nhà hoá học kiểm tra được. Hãy hình dung người ta đo hàng rào của *một* giai đoạn trong một cái bình nhỏ. Rồi người ta đo hàng rào của *toàn bộ* phản ứng trong cái bình lớn. Nếu giai đoạn ấy là giai đoạn chậm thì hai con số phải khớp nhau.

::: example ex:cbn-step-and-whole (Một giai đoạn so với toàn bộ)
Đây là năm cặp số, gom từ các bài báo của nhiều nhóm [@griffinthesis1997]. Hai cột cuối được tính ở 185 °C, bằng @law:pas-eyring.

| Cái được đo | $\Delta H^\ddagger$ tính bằng kJ/mol | $\Delta S^\ddagger$ tính bằng J/(K mol) | $\Delta G^\ddagger$ tính bằng kJ/mol | $k$ tính bằng L/(mol s) |
| --- | ---: | ---: | ---: | ---: |
| toàn bộ phản ứng, nhóm thứ nhất | 63,6 | −116 | 116,7 | 0,47 |
| toàn bộ phản ứng, nhóm thứ hai | 56,8 | −135 | 118,7 | 0,28 |
| giai đoạn cộng, trong methanol | 60 | −120 | 115,0 | 0,74 |
| giai đoạn cộng, trong dichloromethane | 53 | −150 | 121,7 | 0,13 |
| giai đoạn cộng, trong iodomethane tinh khiết | 50 | −165 | 125,6 | 0,046 |

*Bạn thấy gì.* Các độ cao của toàn bộ phản ứng nằm giữa các độ cao của giai đoạn. Trong methanol, chất lỏng giống chất lỏng trong nhà máy nhất, giai đoạn và toàn bộ lệch nhau 2 đến 4 kJ/mol.

*Điều không được nói.* Năm giá trị của $k$ trải ra trên một thừa số 16. Vậy "22 s" thuộc về iodomethane tinh khiết. Với các con số của toàn bộ phản ứng thì là 2 đến 4 s. Cỡ lớn nhỏ thì đúng, còn các chữ số thì không.

*Nhìn lại.* Nếu giai đoạn chậm là một giai đoạn khác, có bức vách của chính nó, thì sẽ không có lí do gì để hai bên khớp nhau. Đó là thêm một điểm cho bánh xe. Chất lỏng nào có nhiều điện tích trong nó hơn thì làm giai đoạn này nhanh hơn, giống như với mọi phản ứng có một điện tích được giải phóng.
:::

::: figure fig:cbn-clock {fig=i3-11-speed-from-a-barrier width=1}
Thời gian trung bình mà một rhodium chờ với 1 mol/L iodomethane, cho giai đoạn cộng trong ba chất lỏng và cho toàn bộ phản ứng. Tính từ các hàng rào của @ex:cbn-step-and-whole. Tất cả các đường này được đo ở nhiệt độ thấp hơn đầu bên phải của đồ thị nhiều, trừ hai đường của toàn bộ phản ứng.
:::

## Hình dạng của ngọn đồi {#sec:cbn-hill}

::: figure fig:cbn-hill {fig=i3-11-hill-of-the-wheel width=1}
Con đường của một vòng ở 185 °C với 1 mol/L iodomethane. Chỉ con đèo thứ nhất có độ cao đã biết. Các con đèo khác được vẽ thành những dải xám: chúng ta biết chúng nằm thấp hơn, và không biết thấp hơn bao nhiêu.
:::

Vì sao con đèo thứ nhất cao nhất? Ở cánh cửa này, kim loại phải cho carbon một cặp electron trong lúc iodide rời đi. Việc ấy tốn nhiệt, 50 kJ/mol. Và hai hạt tự do phải trở thành một, trên một đường thẳng, với chất lỏng xếp hàng quanh điện tích mới. Việc ấy tốn sự hỗn loạn.

::: figure fig:cbn-disorder {fig=i3-11-lost-disorder width=1}
Hai phần của hàng rào ở 185 °C cho năm hàng của @ex:cbn-step-and-whole. Trong iodomethane tinh khiết, hơn một nửa là phần hỗn loạn bị mất.
:::

Trong iodomethane tinh khiết, 60 % của hàng rào ở 185 °C là phần hỗn loạn bị mất (@ex:oxa-share-of-the-entropy). Trong methanol là 48 %. Các giai đoạn khác không có cái giá như thế. Ở giai đoạn 2 không có gì đến từ bên ngoài, và nhóm methyl có bạn ghép ngay bên cạnh. Ở giai đoạn 4, một hạt trở thành hai, và sự hỗn loạn trả cho một phần đường đi.

Thế nếu bạn muốn một nhà máy nhanh hơn thì sao? Có ba thứ để vặn. Nhiều rhodium hơn: đó là một trong những kim loại đắt nhất, và một phần của nó bị mất. Nhiều iodomethane hơn: đó là một chất độc, và phải tách nó khỏi acid. Hoặc một kim loại cho cặp electron của mình đi dễ hơn. Chương 7 có một ví dụ cho cách thứ ba. Một rhodium có láng giềng đẩy electron nhanh gấp chín lần theo hằng số, và trong lò phản ứng nó nhanh gấp sáu đến chín lần (@ex:oxa-richer-metal). *Giai đoạn ấy nhanh hơn, và toàn bộ cũng nhanh hơn theo cùng một thừa số.* Đó là một nhân chứng mạnh cho giai đoạn chậm.

::: check chk:cbn-zero-order
@fig:cbn-check-zero có bốn câu về một bánh xe tưởng tượng. Ba câu có thể cùng đúng một lúc, và một câu thì không.

1. Câu nào?
2. Bậc theo B bằng không. Hãy nêu lại hai lí do có thể có, cho bánh xe này.
3. Chỉ được làm một thí nghiệm để biết rốt cuộc có cần B hay không, bạn chọn thí nghiệm nào?

::: figure fig:cbn-check-zero {fig=i3-11-check-zero-order width=1}
Bốn câu về một bánh xe.
:::
:::
