---
title: Những dòng ấm
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/02-warm-streams.md
source_hash: d27fb7e7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một lít nước ấm có bao nhiêu năng lượng? Câu hỏi nghe rất hiền lành. Hãy thử trả lời trước khi đọc tiếp. Nước phải ở trạng thái nào thì bạn mới nói được "bây giờ trong đó không còn gì nữa"? Khi là nước đá? Ở độ không tuyệt đối? Khi đã bị tách ra thành nguyên tử?

## Mốc không do bạn tự chọn {#sec:enf-own-zero}

Không có câu trả lời nào hay, và bạn cũng không cần đến. Trong @eq:enf-flow, chỉ có *hiệu* của các $h$ là có tác dụng. Vậy bạn có thể tự chọn một trạng thái và nói: ở đây nó bằng không.

::: definition def:enf-specific-enthalpy (Enthalpy riêng) {lean="none: gọi tên một đại lượng đo được và một mốc không đã chọn"}
**Enthalpy riêng** $h$ là enthalpy của một kilôgam, tính từ một trạng thái mà ai đó đã chọn làm mốc không. Trong tập này, $h$ bằng không với nước lỏng ở 0,01 °C. Đơn vị là kJ/kg.
:::

Độ cao của một ngọn núi cũng thế. Đỉnh núi cao 3143 m hay 1500 m? Điều đó tuỳ vào chỗ bạn tính từ mặt biển hay từ ngôi làng. Đoạn đường leo *lên* từ làng thì như nhau trong cả hai cách. Nếu trong cùng một phép tính, một người tính từ mặt biển còn người kia tính từ làng thì hỏng ở đâu? Cái bẫy duy nhất là đó, và nó có thật: hai cái bảng có thể có hai mốc không. Trước khi lấy số từ hai cuốn sách, hãy tìm xem mỗi cuốn đặt số không ở trạng thái nào.

::: figure fig:enf-the-zero-does-not-matter {fig=t1-08-the-zero-does-not-matter width=1 interactive=enf-the-zero-does-not-matter}
Enthalpy của nước với hai mốc không, một ở 0 °C và một ở 25 °C. Hai đường nằm cách nhau, nhưng bậc từ 40 lên 60 °C cao như nhau ở cả hai. Trong bản chuyển động, bạn đẩy mốc không lên xuống.
:::

Vì sao mốc không tự triệt tiêu? Giả sử bạn cộng thêm 1000 kJ cho mỗi kilôgam trong bảng của mình. Một cái hộp ở trạng thái dừng nhận vào bao nhiêu kilôgam thì cho ra bấy nhiêu. Vậy cả hai tổng trong @eq:enf-flow cùng tăng một lượng như nhau, và hiệu thì giữ nguyên (@fig:enf-the-zero-does-not-matter). Bạn thấy điều ấy dựa vào đâu rồi: vào cuốn sổ *thứ nhất*. Nếu số kilôgam không khớp thì chọn mốc không khác đi sẽ ra đáp số khác, và số kilôjun trở nên vô nghĩa.

Khi có nhiều chất, mỗi chất được có mốc không riêng, miễn là vào là chất gì thì ra vẫn là chất ấy. Ở Chương 9, nơi chất này biến thành chất khác, ta phải cẩn thận hơn.

## Nhiệt mà bạn cảm nhận được {#sec:enf-sensible}

::: definition def:enf-sensible-heat (Nhiệt hiện) {lean="none: gọi tên một loại nhiệt"}
Nhiệt làm nhiệt độ của một chất thay đổi, trong khi chất ấy vẫn là rắn, lỏng hoặc khí, được gọi là **nhiệt hiện**. Với một dòng có nhiệt dung $c_p$ thì
$$ \dot Q = \dot m\,c_p\,(T_2 - T_1) . $$ {#eq:enf-sensible}
:::

"Hiện" là hiện ra cho ta thấy: nhiệt kế hoặc bàn tay nhận ra được nó. Ở mục sau, bạn sẽ gặp thứ nhiệt mà không nhiệt kế nào nhận ra.

Với nước lỏng từ 0 đến 100 °C, nhiệt dung hầu như không đổi. Vậy với mốc không của ta, bạn tính nhẩm được $h$: 4,18 nhân nhiệt độ theo độ Celsius. Ở 60 °C, cách ấy cho 250,8 kJ/kg, còn bảng ghi 251,2.

::: example ex:enf-shower (Một lần tắm vòi sen tốn bao nhiêu)
*Câu hỏi.* Mỗi phút có 8 kg nước chảy qua vòi sen. Nước từ ngoài đường ống vào ở 12 °C và ra ở 38 °C. Bộ đun mạnh cỡ nào?

*Vẽ, đường bao, cơ sở tính toán.* Đường bao đi quanh bộ đun. Một dòng vào, một dòng ra. Cơ sở là một phút.

*Sổ thứ nhất.* 8 kg vào, 8 kg ra.

*Sổ thứ hai.* Không có trục nào. Nhiệt là
$$ Q = \qty{8}{kg} \times \qty{4.18}{kJ/(kg.K)} \times \qty{26}{K} = \qty{869}{kJ} , $$
và tất cả chỉ trong 60 giây: $869/60 = 14{,}5$ kW.

*Nhìn lại.* Một ấm điện mạnh có công suất 2,2 kW. Vòi sen tốn bằng sáu hoặc bảy cái ấm chạy cùng lúc. Và sau đó 14,5 kW ấy ở đâu? Trong cống (@fig:enf-shower-as-a-box).
:::

::: figure fig:enf-shower-as-a-box {fig=t1-08-shower-as-a-box width=1}
Vòi sen như một cái hộp. Nước đi ra vẫn ấm, và nó mang gần hết năng lượng xuống cống. Bên cạnh là những cái ấm có cùng tổng công suất.
:::

## Hai dòng nhập làm một {#sec:enf-mixing}

Bây giờ hai dòng chảy vào một cái hộp rồi cùng nhau đi ra. Đó là cái vòi có một tay vặn nóng và một tay vặn lạnh. Không có nhiệt đi vào, không có trục nào quay. Sổ nói gì?
$$ \dot m_1 h_1 + \dot m_2 h_2 = (\dot m_1 + \dot m_2)\,h_3 . $$ {#eq:enf-mix}

Vậy $h_3$ là trung bình của $h_1$ và $h_2$, và dòng nào nhiều kilôgam hơn thì tiếng nói nặng hơn. Nếu cả hai dòng đều là nước lỏng, bạn có thể chia cho $c_p$ và viết nhiệt độ thay vào.

::: example ex:enf-tap (Mở vòi nóng đến đâu?)
*Câu hỏi.* Nước nóng ở 60 °C, nước lạnh ở 10 °C. Bạn muốn 38 °C. Bao nhiêu phần nước phải đến từ phía nóng?

*Ẩn* là một con số, phần $x$ của dòng nóng. Sổ thứ nhất đã khớp sẵn: $x$ từ một phía và $1 - x$ từ phía kia.

*Sổ thứ hai,* đã chia cho $c_p$:
$$ 60\,x + 10\,(1 - x) = 38 , \qquad x = \frac{38 - 10}{60 - 10} = \qty{0.56}{} . $$

*Kiểm tra* bằng lượng nhiệt được trao tay. 0,56 kg nước nóng nguội đi 22 K, cho ra $0{,}56 \times 22 = 12{,}3$ đơn vị. 0,44 kg nước lạnh ấm lên 28 K, nhận vào $0{,}44 \times 28 = 12{,}3$ đơn vị. Khớp.

*Trả lời.* 56 phần trăm. Với 8 kg mỗi phút, đó là 4,5 kg nước nóng và 3,5 kg nước lạnh.
:::

::: figure fig:enf-mix-two-streams {fig=t1-08-mix-two-streams width=1}
Hai dòng là hai điểm, và mọi hỗn hợp đều nằm trên đoạn thẳng nối chúng. Với 56 phần trăm nước nóng, bạn ở gần đầu nóng hơn một chút.
:::

@fig:enf-mix-two-streams cho thấy cũng điều ấy mà không cần tính. Hãy vẽ dòng lạnh thành một điểm ở đầu trái, dòng nóng thành một điểm ở đầu phải. Mọi hỗn hợp nằm trên đoạn nối chúng, và nó lệch sang phải bao xa chính là phần của dòng nóng. Một hỗn hợp có thể nằm *cao hơn* điểm nóng không? Không. Hai dòng không bao giờ làm ra được dòng thứ ba nóng hơn cả hai, trừ khi trong hộp còn có chuyện gì khác.

::: figure fig:enf-tap-slider {fig=t1-08-tap-slider width=1 interactive=enf-tap-slider}
Hai tay vặn và dòng nước đi ra. Nếu bạn chỉ mở thêm tay nóng một chút, hai thứ thay đổi cùng lúc: nước nhiều hơn, và nước ấm hơn. Trong bản chuyển động, bạn vặn cả hai.
:::

Vì sao chỉnh một vòi sen cũ có hai tay vặn lại khó đến thế? Vì mỗi tay vặn thay đổi cả hai cuốn sổ (@fig:enf-tap-slider). Bạn vặn tay nóng để nước ấm hơn, thì nước cũng nhiều hơn. Bạn vặn bớt tay lạnh để nước ít đi, thì nước lại nóng lên. Vòi trộn hiện đại có một tay cho cuốn sổ thứ nhất và một tay khác cho cuốn thứ hai.

::: figure fig:enf-check-mixture {fig=t1-08-check-mixture width=1}
Câu hỏi tự kiểm tra. 100 kg/h nước ở 80 °C và 300 kg/h nước ở 20 °C chảy chung vào nhau. Trong ba điểm A, B và C, điểm nào là hỗn hợp?
:::

::: check chk:enf-warm-streams
1. Hãy trả lời câu hỏi của @fig:enf-check-mixture, trước hết bằng mắt rồi bằng phép tính.
2. Trong một cuốn sách, nước lỏng ở 0 °C có $h = 0$; trong cuốn khác, $h = 0$ ở 25 °C. Trong cuốn thứ hai, $h$ của nước ở 60 °C là bao nhiêu? Trong mỗi cuốn, hiệu giữa 60 và 40 °C là bao nhiêu?
3. Có người trộn 1 kg nước ở 80 °C với 1 kg *nước đá* ở 0 °C và chờ đợi 40 °C. Từ nào của mục này không được thoả mãn?
4. Bộ đun của vòi sen nhận hoá đơn cho 14,5 kW. Bạn có thể đặt cái hộp thứ hai ở đâu để một phần trong đó quay trở lại?
:::
