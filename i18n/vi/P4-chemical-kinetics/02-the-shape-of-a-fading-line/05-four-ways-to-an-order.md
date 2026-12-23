---
title: Bốn cách tìm bậc
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/05-four-ways-to-an-order.md
source_hash: 95bddffb
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một cái bình, một cái đồng hồ và một máy đo, cùng một phản ứng mà chưa ai nghiên cứu. Bạn làm gì trước tiên?

Có bốn cách, và đến đây bạn đã gặp cả bốn. Không cách nào là tốt nhất. Mỗi cách đặt câu hỏi của riêng nó, và mỗi cách có một góc mà nó không nhìn thấy.

::: figure fig:fad-four-ways-map {fig=p4-02-four-ways-map width=1}
Bốn cách tìm bậc, mỗi cách đòi hỏi gì ở bạn, và chỗ nào thì nó không nhìn thấy.
:::

- **Tốc độ đầu.** Trộn, lấy độ dốc đầu tiên, thay đổi một chất, trộn lại (@sec:the-first-minutes). Bạn biết mọi thứ có trong bình. Nhưng mỗi điểm tốn một lần chạy, và bạn không bao giờ thấy sau đó một sản phẩm làm gì.
- **Chu kì bán huỷ.** Đọc hai khoảng thời gian từ một lần chạy. Không phải khớp đường cong, không cần đơn vị, không cần biết $k$. Nhưng bạn phải theo dõi lần chạy đến khi còn một phần tư, và chỉ được có một chất mất dần.
- **Toàn bộ lần chạy.** Đặt từng định luật dạng tích phân lên tất cả các điểm và nhìn các phần dư. Cách này dùng hết những gì bạn đã đo. Nhưng hai định luật có thể trông giống nhau nếu lần chạy ngắn.
- **Cô lập.** Cho mọi chất tham gia trừ một chất dư nhiều, rồi sau đó gỡ ra. Nó biến một trường hợp khó thành dễ. Nhưng một lần chạy không nói gì về các chất dư.

Trong thực tế, bạn ghép chúng lại. Phương pháp cô lập làm cho lần chạy đơn giản. Toàn bộ lần chạy cho $k'$. Lần chạy thứ hai và thứ ba với những lượng khác cho phần còn lại. Và tốc độ đầu đứng cạnh làm nhân chứng: nếu nó không khớp với phần cuối của lần chạy, một sản phẩm đã nhập cuộc.

## Một độ dốc đầu cho biết được gì {#sec:fad-what-a-slope-tells}

Giả sử bạn đo được tốc độ đầu với sai số 5 phần trăm. Bạn tăng gấp đôi nồng độ, và tốc độ tăng 2,0 lần. Vậy bậc là một. Bạn chắc đến đâu?

Tỉ số của hai tốc độ đúng đến 7 phần trăm, và $0{,}07/\ln 2$ là 0,10. Vậy bậc là $1{,}0 \pm 0{,}1$. Bây giờ đừng tăng gấp đôi. Hãy tăng gấp mười. Cũng 7 phần trăm ấy nay được chia cho $\ln 10$, và bạn có bậc đúng đến 0,03. Công sức như nhau, mà câu trả lời tốt gấp ba.

::: figure fig:fad-initial-rates-on-logs {fig=p4-02-initial-rates-on-logs width=1}
Cùng một sai số 5 phần trăm trên mỗi tốc độ. Bên trái, hai nồng độ hơn kém nhau hai lần. Bên phải, hơn kém nhau mười lần. Độ dốc là bậc, và hình quạt màu xám chứa mọi độ dốc mà sai số cho phép.
:::

Đây lại là bài học về hai điểm cách xa nhau (@sec:rat-near-and-far). Với một bậc, khoảng cách có nghĩa là một *số lần*. Vậy hãy trải các nồng độ ra như 1, 3 và 10, chứ đừng như 8, 9 và 10.

## Phải đi xa đến đâu? {#sec:fad-how-far}

Phần mở đầu nói rằng nửa đầu của đường cong không làm lộ ra định luật. Ta hãy gắn cho điều đó một con số.

::: example ex:fad-how-far (Khoảng cách lớn nhất)
Một chất tuân theo bậc hai, mà ta không biết. Ta đặt lên nó đường cong bậc một tốt nhất, có cùng chỗ bắt đầu, và chọn $k$ của đường ấy sao cho khoảng cách lớn nhất trở nên nhỏ nhất có thể. Khoảng cách này lớn bao nhiêu, tính bằng phần trăm của lượng lúc đầu?

| Lần chạy kéo dài đến khi chừng này đã phản ứng | Sự thật là bậc 2 | Sự thật là bậc 3/2 | Sự thật là bậc 0 |
| --- | --- | --- | --- |
| 10 phần trăm | 0,1 | 0,05 | 0,1 |
| 30 phần trăm | 0,9 | 0,4 | 0,9 |
| 50 phần trăm | 2,9 | 1,4 | 2,6 |
| 80 phần trăm | 9,2 | 4,6 | 8,0 |

Nếu các điểm của bạn nhảy 1 phần trăm, một lần chạy đến 30 phần trăm không phân biệt được một với hai. Ở 50 phần trăm, bạn thấy được nếu nhìn kĩ. Ở 80 phần trăm thì ai cũng thấy.
:::

::: figure fig:fad-how-far-to-follow {fig=p4-02-how-far-to-follow width=1}
Khoảng cách lớn nhất giữa đường cong bậc một tốt nhất và sự thật, theo phần đã phản ứng. Đường nằm ngang là một độ phân tán 1 phần trăm. Một lần chạy dừng ở bên trái chỗ cắt thì không quyết định được.
:::

::: figure fig:fad-follow-longer {fig=p4-02-follow-longer width=1 interactive=follow-longer}
Cùng những điểm tự đặt ra ấy, với đường cong tốt nhất của bậc một và của bậc hai. Hãy dời chỗ kết thúc của lần chạy. Bên trái, cả hai đường cong đi qua mọi điểm. Các thanh cho thấy độ lệch trung bình, còn khoảng cách lớn nhất nằm trong bảng. Từ lúc nào bạn bắt đầu tin một trong hai?
:::

Vậy một câu trả lời như "bậc một, theo một lần chạy đến 40 phần trăm" không phải là câu trả lời. Nó là một điều ước. Trước khi dừng một lần chạy, hãy hỏi bạn muốn loại định luật nào khác, rồi chạy tiếp cho đến khi định luật ấy *phải* lộ ra. Hai chu kì bán huỷ, tức là 75 phần trăm, là một thói quen tốt. Chương 3 cho bạn biết cách nhìn các điểm khi không phải điểm nào cũng nằm trên đường cong.

::: pitfall pit:fad-straight-enough (Một đồ thị trông có vẻ thẳng)
Có người vẽ $\ln c$ rồi nói "gần như thẳng". Trên một đoạn ngắn thì hầu như cái gì cũng gần như thẳng. Hãy vẽ cả những cách nhìn khác, với cùng các điểm ấy, cạnh nhau. Câu hỏi không bao giờ là "đường này có thẳng không?" Câu hỏi là "nó có thẳng hơn các đường kia, nhiều hơn mức nhảy của các điểm không?"
:::

## Thuốc nhuộm mất màu {#sec:fad-dye}

Bây giờ là một câu chuyện có thật, trong đó những người cẩn thận đi đến một kết luận mà chúng tôi không thể đi theo.

Tím tinh thể (crystal violet) là một thuốc nhuộm. Ion của nó có một điện tích dương trải trên ba vòng, và điều đó làm nó có màu tím. Hydroxide có thể gắn vào carbon ở giữa. Khi đó ba vòng không còn làm việc cùng nhau, và màu mất đi. Vì vậy một quang kế thấy được phản ứng qua sự mất màu.

::: figure fig:fad-dye-that-fades {fig=p4-02-dye-that-fades width=1}
Ion màu tím, $\ce{C25H30N3+}$, nhận một hydroxide vào carbon ở giữa, và màu tím mất đi.
:::

Năm 2020, Nurudeen Salahudeen và Adamu Rasheed công bố những lần chạy như thế, kèm các con số và cho mọi người đọc tự do [@salahudeen2020]. Lúc đầu thuốc nhuộm có $\qty{2.6e-5}{mol/L}$. Hydroxide có 0,008, 0,016 hoặc 0,024 mol/L. Như vậy là nhiều gấp 300 đến 900 lần, nên đây là phương pháp cô lập ở mức tốt nhất. Sai số do lượng dư nhỏ hơn 0,2 phần trăm. Logarit của màu giảm theo những đường thẳng, và chu kì bán huỷ không đổi trong một lần chạy. Vậy bậc theo thuốc nhuộm là một. Ở 21 °C, họ tìm được các hằng số này.

| $[\ce{OH-}]_0$, mol/L | 0,008 | 0,016 | 0,024 |
| --- | --- | --- | --- |
| $k'$, 1/min | 0,146 | 0,230 | 0,313 |

Sau đó họ hỏi về bậc theo hydroxide. Từ hai lần chạy với nồng độ cao hơn, bậc ấy là
$$ m = \frac{\ln(\qty{0.313}{}/\qty{0.230}{})}{\ln(\qty{0.024}{}/\qty{0.016}{})} = \qty{0.76}{}. $$

::: figure fig:fad-dye-with-hydroxide {fig=p4-02-dye-with-hydroxide width=1}
Ba hằng số ở 21 °C theo lượng hydroxide [@salahudeen2020], với một đường thẳng và với một luỹ thừa. Cả hai đi qua các điểm. Chúng tách nhau ở nơi chưa ai đo.
:::

Và bây giờ đến bước cần nhìn kĩ. Bài báo coi *chu kì bán huỷ không đổi* là dấu hiệu cho thấy *toàn bộ* phản ứng có bậc một. Nếu tổng là một và hydroxide có 0,76 thì thuốc nhuộm nhận phần còn lại, $1 - 0{,}76 = 0{,}24$. (Phần tóm tắt của bài báo ghi hai con số này đổi chỗ cho nhau. Chúng tôi theo phép tính và phương trình tốc độ của bài.)

Bạn có thấy không? Khi có chất dư nhiều, chu kì bán huỷ không đổi chỉ nói về thuốc nhuộm. Trong một lần chạy, hydroxide đứng yên, nên nó không thể lộ ra trong chu kì bán huỷ. Các đường thẳng nói rằng *thuốc nhuộm* có bậc một. Cùng với 0,76 thì tổng vào khoảng 1,8.

Dù vậy, thuốc nhuộm có thể có bậc 0,24 không? Chính số liệu của bài báo trả lời. Với bậc ấy, chu kì bán huỷ thứ hai sẽ bằng $2^{-0{,}76} = 0{,}59$ lần chu kì thứ nhất. Họ thấy hai chu kì bằng nhau. Chính đường cong, nhìn bằng @eq:fad-order-from-halves, loại bỏ khả năng đó.

::: figure fig:fad-two-orders-for-one-dye {fig=p4-02-two-orders-for-one-dye width=1}
Thuốc nhuộm sẽ mất màu như thế nào với bậc một và với bậc 0,24, từ cùng một chỗ bắt đầu và với cùng một chu kì bán huỷ đầu tiên. Với 0,24, chu kì thứ hai ngắn hơn và màu hết hẳn ở một thời điểm. Trên trục logarit chỉ một đường là thẳng. Kết quả tính toán.
:::

Đây không phải là lí do để cười ai. Các phép đo đều tốt, và các tác giả đã in ra những gì người khác cần để xem lại. Lỡ bước ở chỗ này rất dễ, và nó có mặt trong danh sách bẫy của chương này. Bạn có thể mắc nó vào bất cứ buổi chiều nào với câu "nó có bậc một", khi bạn bỏ quên mấy chữ "theo thuốc nhuộm, trong hỗn hợp này".

Còn 0,76? Bậc theo hydroxide có phải là một số lẻ không? Hãy nhìn @fig:fad-dye-with-hydroxide lần nữa. Một đường thẳng có tung độ gốc cũng đi qua ba điểm. Bạn sẽ tự hỏi ba điểm này trong @lab:fad-three-points.

::: check chk:four-ways-to-an-order
1. Bạn có 20 phút cho một lần chạy, và chu kì bán huỷ là 15 phút. Trong bốn cách, cách nào dùng được và cách nào không?
2. Một tốc độ tăng gấp ba khi nồng độ tăng gấp ba, và mỗi tốc độ đúng đến 5 phần trăm. Bạn biết bậc chính xác đến đâu?
3. Trong bốn cách, cách nào cho bạn biết được một sản phẩm làm phản ứng chậm lại?
4. Vì sao các lần chạy với thuốc nhuộm không nói gì về hydroxide cho đến khi bạn so chúng với nhau?
:::

Giấy bút thế là đủ. Có một cái chai thủng lỗ đang đợi bạn.
