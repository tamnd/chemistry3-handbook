---
title: Bốn dòng, một câu đố
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/05-four-streams-one-puzzle.md
source_hash: 64cec8c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy có hai dòng cần làm nguội và hai dòng cần làm ấm. Nó mua nhiệt cho cặp này và mua lạnh cho cặp kia. Dòng nào nên sưởi ấm dòng nào?

## Bảng các dòng {#sec:hxr-table}

Đây là một nhà máy bịa ra. Với mỗi dòng, bạn biết nó bắt đầu ở đâu và phải kết thúc ở đâu. Cột $C$ là dòng nhiệt ứng với một độ.

| Dòng | Từ, °C | Đến, °C | $C$, kW/K | Nhiệt, kW |
| --- | ---: | ---: | ---: | ---: |
| H1, nóng | 180 | 60 | 3,0 | cho 360 |
| H2, nóng | 150 | 30 | 1,5 | cho 180 |
| C1, lạnh | 20 | 135 | 2,0 | cần 230 |
| C2, lạnh | 80 | 140 | 4,0 | cần 240 |

::: figure fig:hxr-four-streams {fig=t2-07-four-streams width=1}
Bốn dòng trên cùng một thang nhiệt độ. Mũi tên chỉ xuống là dòng có nhiệt để cho, mũi tên chỉ lên là dòng cần nhiệt. Bề rộng của mũi tên cho biết $C$.
:::

Khi không có thiết bị trao đổi nhiệt, nhà máy mua 470 kW nhiệt và 540 kW lạnh. Các dòng nóng có 540 kW để cho, các dòng lạnh cần 470. Vậy trên giấy thì có thừa, và đáng lẽ nhà máy chẳng phải mua chút nhiệt nào. Nhưng nhiệt chỉ chạy xuống dốc, và nó cần độ chênh. Ta đòi rằng độ chênh không ở đâu nhỏ hơn 20 K.

Bạn có thể bắt đầu bằng cách thử từng cặp: H1 với C2, H2 với C1, và cứ thế. Có rất nhiều cách, và bạn không bao giờ biết còn cách nào tốt hơn không. Khôn ngoan hơn là hỏi trước xem cách tốt nhất tốt đến đâu. Để biết điều đó, bạn không cần cặp nào cả.

## Cộng các dòng nóng lại {#sec:hxr-curves}

Hãy gộp mọi dòng nóng thành một. Hỏi xem ở mỗi nhiệt độ, dòng chung này cho bao nhiêu nhiệt. Từ 180 đến 150 °C chỉ có H1, và nó cho 3 kW ứng với mỗi độ. Từ 150 đến 60 °C có cả hai, và chúng cho 4,5 kW ứng với mỗi độ. Dưới 60 °C chỉ còn H2.

::: figure fig:hxr-add-the-hot-ones {fig=t2-07-add-the-hot-ones width=1}
Từ hai dòng nóng đến một đường nóng. Giữa hai nhiệt độ, các lượng nhiệt cộng lại, và độ dốc đổi ở chỗ có dòng bắt đầu hay kết thúc. Tính từ bảng trên.
:::

Vẽ nhiệt độ theo lượng nhiệt, bạn được một đường gấp khúc (@fig:hxr-add-the-hot-ones). Làm như thế với các dòng lạnh. Bây giờ bạn có một đường nóng và một đường lạnh, và cả nhà máy trông như một thiết bị trao đổi nhiệt duy nhất.

Đường lạnh trượt được. Đẩy nó sang phải hay sang trái thì không nhiệt độ nào thay đổi. Vị trí của nó chỉ nói rằng mỗi kilôoát nhiệt đi qua ở chỗ nào dọc theo vách. Hãy cho nó trượt về phía đường nóng. Đoạn mà hai đường nằm trên nhau dài ra, và ở đó nhiệt đi từ dòng sang dòng. Phần thò ra ở bên phải cần nhiệt từ bên ngoài. Phần ở bên trái phải làm lạnh từ bên ngoài.

::: figure fig:hxr-slide-to-the-pinch {fig=t2-07-hxr-slide-to-the-pinch width=1 interactive=hxr-slide-to-the-pinch}
Hai đường cong của nhà máy. Chúng không thể đến gần nhau hơn độ chênh nhỏ nhất mà bạn cho phép. Chỗ chúng chạm giới hạn ấy là điểm thắt. Trên màn hình, thanh trượt thay đổi độ chênh nhỏ nhất. Do tính ra.
:::

Bạn đẩy được cho đến khi hai đường chỉ còn cách nhau 20 K. Điều này xảy ra ở một chỗ, và chỗ ấy chặn bạn lại (@fig:hxr-slide-to-the-pinch).

::: definition def:hxr-pinch (Điểm thắt) {lean="none: một định nghĩa"}
*Điểm thắt* (tiếng Anh: pinch) của một nhóm dòng là chỗ mà đường nóng và đường lạnh gần nhau nhất, sau khi đã đẩy chúng lại với nhau đến độ chênh nhỏ nhất cho phép.
:::

Trong nhà máy của chúng ta, điểm thắt ở 100 °C phía nóng và 80 °C phía lạnh. Bên phải thò ra 35 kW. Đó là lượng nhiệt ít nhất mà nhà máy phải mua. Bên trái là 105 kW lạnh.

## Lượng nhiệt ít nhất, chỉ với một cái bảng {#sec:hxr-pinch}

Để có các con số này, bạn không cần hình vẽ. Một cái bảng là đủ.

::: example ex:hxr-four-streams (Nhà máy này phải mua gì?)
Hãy tìm lượng nhiệt ít nhất và lượng lạnh ít nhất cho bốn dòng, với độ chênh nhỏ nhất là 20 K.

*Làm cho độ chênh biến mất.* Cộng 20 K vào mọi nhiệt độ của các dòng lạnh. C1 đi từ 40 đến 155 °C, C2 từ 100 đến 160 °C. Bây giờ nhiệt được phép đi từ nóng sang lạnh ngay khi hai con số bằng nhau.

*Cắt thang nhiệt độ.* Cắt nó ở mọi chỗ có dòng bắt đầu hay kết thúc. Trong mỗi khúc, cộng $C$ của các dòng nóng lại rồi trừ đi $C$ của các dòng lạnh. Kết quả cho biết ở đó còn thừa bao nhiêu nhiệt.

| Khúc, °C | Nóng trừ lạnh, kW/K | Còn thừa, kW | Tổng tính từ trên xuống, kW |
| --- | ---: | ---: | ---: |
| 180 đến 160 | 3 | 60 | 60 |
| 160 đến 155 | 3 − 4 = −1 | −5 | 55 |
| 155 đến 150 | 3 − 6 = −3 | −15 | 40 |
| 150 đến 100 | 4,5 − 6 = −1,5 | −75 | **−35** |
| 100 đến 60 | 4,5 − 2 = 2,5 | 100 | 65 |
| 60 đến 40 | 1,5 − 2 = −0,5 | −10 | 55 |
| 40 đến 30 | 1,5 | 15 | 70 |

*Đọc bảng.* Phần thừa của khúc này rơi xuống khúc sau. Tổng −35 có nghĩa là nhiệt phải chạy ngược dốc, mà nhiệt không bao giờ làm thế. Vậy phải có 35 kW đi vào từ trên cùng. Khi ấy mọi tổng đều tăng 35. Tổng thấp nhất là 0, và ở dưới cùng có 105 kW đi ra.

*Nhìn lại.* Nhà máy phải mua 35 kW nhiệt và 105 kW lạnh, trong khi lúc đầu là 470 và 540. Số 0 nằm ở 100 °C, và đó là điểm thắt. Hiệu giữa lạnh và nhiệt là 70 kW, trước cũng thế và sau cũng thế. Đó là phần mà các dòng nóng có nhiều hơn các dòng lạnh cần.
:::

Độ chênh quyết định hoá đơn. Với 10 K thay cho 20 K, nhà máy này không phải mua chút nhiệt nào. Với 30 K, nó mua 80 kW, và với 40 K thì mua 125 kW. Độ chênh nhỏ hơn cần vách lớn hơn. Vậy đây lại là câu hỏi ở @sec:hxr-last-kelvin, lần này cho cả một nhà máy.

## Đừng vượt qua {#sec:hxr-across}

Ở điểm thắt, tổng bằng 0. Vậy không có gì đi qua nhiệt độ này từ trên xuống dưới. Nhà máy bị cắt thành hai nửa. Nửa trên chỉ cần nhiệt, nửa dưới chỉ có nhiệt để cho đi.

::: figure fig:hxr-heat-across-the-pinch {fig=t2-07-heat-across-the-pinch width=1}
Trái: nhà máy lúc tốt nhất, không có gì đi qua điểm thắt. Phải: có người để 10 kW lọt qua. Khi ấy nửa trên phải mua thêm 10 kW, và nửa dưới phải làm lạnh thêm 10 kW. Bạn trả tiền hai lần.
:::

Hãy cho 10 kW đi từ một dòng nóng ở trên điểm thắt sang một dòng lạnh ở dưới. Nửa trên thiếu mất phần ấy, nên bộ đun phải cho thêm 10 kW. Nửa dưới nhận phần ấy, mà trước đó đã thừa nhiệt rồi. Vậy bộ làm lạnh phải lấy đi thêm 10 kW (@fig:hxr-heat-across-the-pinch). *Mỗi kilôoát đi qua điểm thắt phải trả tiền hai lần.* Từ đó có ba quy tắc:

- Đừng để nhiệt đi từ dòng này sang dòng kia qua điểm thắt.
- Đừng đặt bộ đun ở dưới điểm thắt.
- Đừng đặt bộ làm lạnh ở trên nó.

Các quy tắc này biến một câu đố lớn thành hai câu đố nhỏ. Hãy bắt đầu ở điểm thắt, nơi độ chênh nhỏ nhất và bạn có ít lựa chọn nhất, rồi đi dần ra xa.

::: figure fig:hxr-network-of-three {fig=t2-07-network-of-three width=1}
Sơ đồ cho bốn dòng, với ba thiết bị trao đổi nhiệt, một bộ đun và một bộ làm lạnh. Vạch của điểm thắt cắt nó thành hai nửa. Nó mua đúng 35 kW của bảng và không hơn.
:::

Ở trên điểm thắt, H1 làm ấm toàn bộ C2, và H2 làm ấm C1 đến 117,5 °C. Bộ đun làm nốt phần còn lại của C1. Ở dưới điểm thắt, H1 làm ấm C1, còn H2 đi vào bộ làm lạnh (@fig:hxr-network-of-three). Hãy kiểm tra bằng bút chì. Mọi độ chênh đều là 20 K hoặc hơn.

Nếu bỏ đi một thiết bị, cái từ H2 sang C1, thì nhà máy mua 110 kW thay cho 35. Nhưng nó cũng bớt được một cỗ máy phải mua và phải rửa. Nhà máy tốt nhất trên giấy là một giới hạn chứ không phải một mệnh lệnh.

## Một ý từ thời dầu đắt {#sec:hxr-history}

::: figure fig:hxr-history-pinch {fig=t2-07-history-pinch width=1}
Ý này đi vào các nhà máy như thế nào, theo lời kể của trang về phép phân tích điểm thắt. Các năm lấy từ trang ấy [@wikipediapinch2026].
:::

Năm 1971, một luận án của Edward Hohmann đã cho thấy rằng lượng nhiệt ít nhất tìm được trước khi có mạng. Năm 1977, Bodo Linnhoff làm luận án tiến sĩ ở Leeds với John Flower, và nhận ra rằng một nhà máy bị cắt đôi ở một nhiệt độ. Khi ấy dầu đắt, và một công ty hoá chất lớn đã thử ý này trên các nhà máy của mình [@wikipediapinch2026]. Một bài báo năm 1983 có tên của phương pháp trong đầu đề [@linnhoffhindmarsh1983]. Chúng tôi chỉ mở được trang đầu đề của nó.

Độ chênh nhỏ cũng có cái giá của nó, và chính trang ấy nói ra. Nếu hai đường cong đi gần nhau trên một đoạn dài của vách thì nhà máy cần rất nhiều thép. Tập T8 thiết kế cả nhà máy, và ở đó bạn sẽ gặp lại các mạng.

::: check chk:four-streams-one-puzzle
1. Trong nhà máy của bảng trên xuất hiện dòng thứ năm, một dòng nóng từ 60 xuống 50 °C với 5 kW/K. Nó có làm giảm hoá đơn tiền nhiệt không, khi độ chênh nhỏ nhất là 20 K? Vì sao?
2. Có người làm nguội một dòng 160 °C bằng nước lạnh, trong một nhà máy có điểm thắt ở 100 °C. Bạn hỏi điều gì?
3. Khi không có thiết bị trao đổi nhiệt nào, nhà máy mua 470 kW nhiệt và 540 kW lạnh. Lúc tốt nhất, nó mua 35 và 105. Vì sao cả hai hiệu số đều là 435 kW?
:::
