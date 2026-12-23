---
title: Bao nhiêu hạt?
source: content/A1-quantitative-analysis/01-the-question-before-the-balance/04-how-many-grains.md
source_hash: 5e0bb0fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Giả sử kế hoạch là hoàn hảo. Mỗi hạt ngô trên tàu có cơ hội như nhau. Còn lại là may rủi, mà may rủi thì tính được.

## Hạt ngô không có mặt {#sec:qst-rare}

Hãy trở lại phần dự đoán. Cứ 10 000 hạt thì một hạt hỏng, và bạn lấy 1000 hạt. Xác suất để hạt đầu tiên tốt là 0,9999. Hạt thứ hai cũng tốt với xác suất ấy, và nó không biết gì về hạt đầu. Vậy xác suất $P_0$ để cả nghìn hạt không có hạt hỏng nào là

$$ P_0 = \qty{0.9999}{}^{1000} = \qty{0.905}{}. $$ {#eq:qst-none}

Mười lần thì chín lần bạn không tìm thấy gì. Bạn đã xem từng hạt, không nhầm lần nào, và báo cáo của bạn viết "không tìm thấy hạt hỏng", điều đó là thật. Mà trên tàu có tám triệu hạt hỏng. Nếu bạn đã dự đoán "hầu như không bao giờ" thì bạn đã nghĩ đến tám triệu hạt ấy. Số hạt hỏng trên tàu không quan trọng. Điều đáng kể là bạn chờ đợi bao nhiêu hạt hỏng trong túi của mình, và con số ấy là $1000/10\,000 = 0{,}1$.

Cần bao nhiêu hạt ngô để tìm thấy ít nhất một hạt hỏng trong 95 của 100 trường hợp? Bây giờ xác suất không tìm thấy hạt nào được phép là 0,05, vậy $0{,}9999^N = 0{,}05$, và

$$ N = \frac{\ln \qty{0.05}{}}{\ln \qty{0.9999}{}} = \qty{29956}{}. $$ {#eq:qst-ninety-five}

Khoảng 30 000, tức gấp ba lần 10 000. Điều này đúng với mọi thứ hiếm: để chắc 95 phần trăm rằng bạn gặp nó, hãy lấy số hạt gấp ba lần số hạt mà trong đó bạn chờ đợi một hạt như thế. (@exr:qst-three-times cho thấy số ba từ đâu ra.) Nếu mỗi hạt ngô nặng 0,3 g [@cheng2021] thì 30 000 hạt nặng 9 kg. Túi 5 kg quá nhỏ để nói rằng "không có hạt nào".

## Độ phân tán của một phép đếm {#sec:qst-count}

Phần lớn câu hỏi không phải là "có hay không" mà là "bao nhiêu". Vậy hãy lấy một hỗn hợp trong đó cứ năm hạt đậu thì một hạt sẫm màu, bốc 20 hạt, rồi đếm số hạt sẫm. Bạn chờ đợi 4 hạt. @fig:qst-ten-scoops có mười lần bốc như vậy.

::: figure fig:qst-ten-scoops {fig=a1-01-ten-scoops width=1}
Mười lần xúc, mỗi lần 20 hạt đậu, từ một túi mà cứ năm hạt thì một hạt sẫm màu. Mô phỏng, với một điểm xuất phát cố định. Cả mười con số đều đến từ cùng một túi.
:::

Các con số nhảy lên nhảy xuống, dù cái túi không hề thay đổi. Ở @fig:qst-scoop-again bạn chọn được lần xúc lớn đến đâu, và xem hai trăm lần xúc cùng lúc.

::: figure fig:qst-scoop-again {fig=a1-01-scoop-again interactive=scoop-again width=1}
Hai trăm lần xúc cho mỗi cỡ, mô phỏng. Vạch đứt là lượng thật trong túi. Ở bản in bạn thấy ba cỡ. Ở bản web bạn tự kéo để đổi cỡ.
:::

Đám chấm ấy rộng bao nhiêu? Muốn trả lời, chỉ cần quy tắc cộng bình phương và một hạt đậu được tính là 0 hoặc 1.

::: derivation der:qst-count (Độ phân tán của một tỉ lệ) {lean="none: mệnh đề tổng quát về tổng của các may rủi riêng rẽ thuộc về Tập F3, còn đây là cách dùng nó cho một phép đếm"}
Gọi $p$ là tỉ lệ hạt sẫm màu trong một túi có nhiều nghìn hạt đậu. Cho mỗi hạt một con số: hạt sẫm tính là 1, hạt nhạt tính là 0. Trung bình của con số này trên cả túi là $p$.

Một hạt đậu cách trung bình bao xa? Hạt sẫm cách $1-p$, và tỉ lệ của chúng là $p$. Hạt nhạt cách $p$, và tỉ lệ của chúng là $1-p$. Vậy trung bình của bình phương khoảng cách là

$$ p(1-p)^2 + (1-p)p^2 = p(1-p)\,\bigl[(1-p) + p\bigr] = p(1-p). $$

Bây giờ bốc $N$ hạt. Mỗi lần bốc là riêng rẽ, nên các bình phương cộng lại (@eq:sca-squares-add), và số hạt sẫm có độ phân tán $\sqrt{Np(1-p)}$. Bạn chờ đợi $Np$ hạt sẫm. Hãy chia độ phân tán cho số ấy:

$$ R = \sqrt{\frac{1-p}{Np}}. $$ {#eq:qst-relative}
:::

Trong @eq:qst-relative không có độ lớn của túi. Cho một túi trong bếp và cho một con tàu, bạn cần số hạt như nhau, miễn là mẫu chỉ là một phần nhỏ của toàn bộ. Nhiều người thấy điều này khó tin. Người nấu ăn thì biết: một thìa cho chị biết độ mặn của nồi nhỏ và của nồi to như nhau, nếu chị đã khuấy đều.

Cái có trong phương trình là $Np$, số hạt sẫm mà bạn chờ đợi. Bốn hạt sẫm cho độ phân tán 45 phần trăm. Với một thứ hiếm, $1-p$ gần bằng 1, và $R$ gần bằng $1/\sqrt{Np}$. Khi trong mẫu có 100 hạt hỏng, bạn biết tỉ lệ đến 10 phần trăm, dù mẫu đã phải lớn đến đâu. Ở @fig:qst-against-count bạn đọc được số hạt cho mỗi độ phân tán.

::: figure fig:qst-against-count {fig=a1-01-scatter-against-count width=1}
Độ phân tán theo phần trăm, vẽ theo số hạt, cho ba tỉ lệ. Cả hai thang đều đi theo từng bước nhân mười, nên căn bậc hai trở thành đường thẳng. Các chấm cho thấy chỗ đạt được 5 phần trăm: 400 hạt, 3600 hạt, 39 600 hạt.
:::

| Tỉ lệ của loại hiếm | Số hạt cho độ phân tán 10 % | cho 5 % | cho 1 % |
| --- | --- | --- | --- |
| 1 trong 2 | 100 | 400 | 10 000 |
| 1 trong 10 | 900 | 3600 | 90 000 |
| 1 trong 100 | 9900 | 39 600 | 990 000 |

Muốn độ phân tán còn một nửa, bạn cần số hạt gấp bốn. Điều đó đắt nếu mỗi hạt là một hạt ngô, và rẻ nếu bạn có máy nghiền.

::: example ex:qst-maize-bag (Vì sao các phòng thí nghiệm ngô không khớp nhau)
Một bài tổng quan về các nghiên cứu trên từng hạt ngô cho thấy phía nào cũng nói như nhau: phần lớn hạt có ít chất độc hoặc không có, còn một số ít hạt có hàng nghìn µg/kg [@chavez2020]. Để làm mô hình, một bài báo ra sau lấy 40 000 µg/kg làm hàm lượng dễ gặp nhất của một hạt hỏng [@cheng2021]. Vậy hãy lấy một chuyến hàng nằm đúng ở giới hạn 20 µg/kg. Trong đó có bao nhiêu hạt hỏng, và một mẫu 1,13 kg sẽ ra sao?

Nếu mỗi hạt hỏng có 40 000 µg/kg và trung bình là 20 thì cứ 2000 hạt có một hạt hỏng. Một mẫu 1,13 kg có $1130/0{,}3 = 3767$ hạt, vậy bạn chờ đợi $Np = 1{,}88$ hạt hỏng. Từ @eq:qst-relative

$$ R = \sqrt{\frac{\qty{0.9995}{}}{\qty{1.88}{}}} = \qty{0.73}{}. $$

Độ phân tán do lấy mẫu là 73 phần trăm của kết quả! Còn xác suất để hơn một kilôgam ngô không có hạt hỏng nào là $0{,}9995^{3767} = 0{,}15$. Con tàu nằm ở giới hạn, mà cứ bảy lần thì một lần phòng thí nghiệm không tìm thấy gì.

Mô hình đơn giản này có dùng được không? Nhóm nghiên cứu ở @fig:qst-shares đã đo độ phân tán do lấy mẫu và tìm được bình phương 214,0 (µg/kg)² ở trung bình 20 µg/kg, tức là $\sqrt{214{,}0}/20 = 73$ phần trăm [@johansson2000]. Khớp như thế là khớp quá. Hạt hỏng ngoài đời không giống nhau hết, và điều đó làm độ phân tán lớn hơn, còn trung bình đo được của 18 lô hàng thì không có lí do gì phải theo đúng một mô hình. Nhưng cỡ lớn thì đúng, và nó chỉ đến từ việc đếm. Nhóm ấy còn ước lượng theo một cách khác, từ hình dạng của tất cả kết quả: ở 20 µg/kg, cứ 10 000 hạt thì khoảng 6 hạt hỏng [@johansson2000b]. Mô hình của chúng ta có 5.
:::

## Cái máy nghiền {#sec:qst-mill}

Bây giờ cũng cái túi ấy đi qua máy nghiền. Không thêm gì, không bớt gì, và chất độc vẫn là chừng ấy. Nhưng ở chỗ trước kia có một hạt hỏng, nay có rất nhiều mảnh vụn hỏng, và chúng đi khắp nơi (@fig:qst-two-grinds).

::: figure fig:qst-two-grinds {fig=a1-01-same-gram-two-grinds width=1}
Cùng một tỉ lệ vật liệu sẫm màu, ở dạng hạt to và hạt nhỏ. Vòng tròn là một thìa có cùng khối lượng. Thìa bên trái có một hạt sẫm hoặc không có hạt nào. Thìa bên phải có gần đúng phần của nó, đặt ở đâu cũng vậy. Vị trí các hạt là mô phỏng.
:::

Một thìa 50 g chứa 167 hạt ngô nguyên. Khi cứ 2000 hạt có một hạt hỏng, trong một trăm thìa như vậy có 92 thìa không có hạt hỏng nào, còn những thìa kia thì la to: một hạt hỏng giữa 167 hạt cho 240 µg/kg, gấp mười hai lần sự thật. Không thìa ngô nguyên hạt nào *có thể* cho câu trả lời đúng là 20. Một thìa bột thì có thể, và bột càng mịn thì càng đúng. Sau máy nghiền của @fig:qst-shares, các phần mẫu 50 g vẫn phân tán $\sqrt{56{,}3}/20 = 37{,}5$ phần trăm [@johansson2000]. Đó là độ phân tán của khoảng bảy mảnh vụn hỏng trong một phần mẫu. Một máy nghiền mịn hơn sẽ làm nó nhỏ đi.

Vậy thứ tự công việc không tuỳ ý được. Cả túi qua máy nghiền trước, cái thìa đến sau. Nếu bạn lấy 50 g trước rồi mới nghiền, bạn có một thứ bột mịn làm từ những hạt ngô sai.

## Một hằng số cho một thứ bột {#sec:qst-constant}

Với bột thì không ai đếm hạt. Bạn cân. Gọi khối lượng của một hạt là $m_1$. Phần mẫu khối lượng $m$ có $N = m/m_1$ hạt, và @eq:qst-relative trở thành

$$ R^2 = \frac{(1-p)\,m_1}{p} \cdot \frac{1}{m}. $$

Mọi thứ trong phân số đầu đều thuộc về bột: hạt của nó to bao nhiêu, và loại hạt ta quan tâm hiếm đến đâu. Cái thìa của bạn không thay đổi được điều đó. Vậy với thứ bột này, tích của khối lượng và bình phương độ phân tán luôn luôn như nhau.

::: definition def:qst-sampling-constant (Hằng số lấy mẫu) {lean="none: một định nghĩa; phương trình đứng sau nó được suy ra trong bài"}
**Hằng số lấy mẫu** $K_s$ của một thứ bột là khối lượng của phần mẫu mà với nó việc lấy mẫu phân tán 1 phần trăm. Với phần mẫu khối lượng $m$, độ phân tán $R$, tính bằng phần trăm, được suy ra từ
$$ m R^2 = K_s. $$ {#eq:qst-constant}
:::

Trong Mục 7.2 của cuốn giáo trình miễn phí của mình, David Harvey dùng phương trình này cho công việc thật với một loại ngũ cốc và với một loại thuốc trong thức ăn chăn nuôi [@harveyac21]. Để làm thế, bạn không cần biết gì về các hạt. Phòng thí nghiệm cân vài phần mẫu có khối lượng gần bằng nhau, phân tích từng phần, và độ phân tán của các kết quả cho $K_s$. (Nếu chính phương pháp cũng phân tán nhiều thì trước hết hãy trừ phần của nó ra. Mục sau cho thấy cách làm.)

::: example ex:qst-portion (Bao nhiêu bột?)
Các phần mẫu 0,50 g của một loại ngũ cốc đã nghiền phân tán 2,0 phần trăm, còn chính phương pháp thì phân tán ít hơn nhiều. (Các con số do chúng tôi đặt ra.) Để được 0,5 phần trăm, phần mẫu phải lớn bao nhiêu?

Trước hết $K_s = 0{,}50 \text{ g} \cdot 2{,}0^2 = 2{,}0 \text{ g}$. Rồi $m = K_s/R^2 = 2{,}0 \text{ g}/0{,}5^2 = 8{,}0 \text{ g}$. Độ phân tán còn một phần tư thì khối lượng gấp mười sáu lần. Tám gam có thể là quá nhiều cho bình của bạn. Khi đó, cách còn lại là máy nghiền.
:::

Máy nghiền cho được bao nhiêu? Khối lượng của một hạt đi theo luỹ thừa bậc ba của bề rộng. Bề rộng còn một nửa thì khối lượng còn một phần tám, và vì thế $K_s$ cũng giảm còn một phần tám (@fig:qst-portion).

::: figure fig:qst-portion {fig=a1-01-portion-and-scatter width=1}
Độ phân tán do lấy mẫu, vẽ theo phần mẫu, cho một thứ bột nghiền ở hai cỡ. Cứ 1000 hạt thì một hạt thuộc loại hiếm, và một centimét khối vật liệu hạt nặng 2 g. Tính bằng @eq:qst-constant.
:::

::: example ex:qst-grain (Từ một hạt đến hằng số)
Các hạt của một thứ bột là những quả cầu rộng 0,1 mm, khối lượng riêng 2 g/cm³, và cứ 1000 hạt thì một hạt thuộc loại hiếm. $K_s$ bằng bao nhiêu?

Thể tích của một quả cầu là $\pi d^3/6$. Với hạt này, nó bằng $5{,}24 \times 10^{-7}$ cm³, vậy một hạt nặng $1{,}05 \times 10^{-6}$ g, và một gam có 955 000 hạt. Trong số đó 955 hạt thuộc loại hiếm, và độ phân tán của một gam là $100/\sqrt{955} = 3{,}2$ phần trăm. Vậy $K_s = 1 \text{ g} \cdot 3{,}23^2 = 10{,}5 \text{ g}$.

Hãy nghiền đến 0,05 mm. Bây giờ một gam có 7,6 triệu hạt, độ phân tán giảm còn 1,14 phần trăm, và $K_s$ còn 1,3 g. Máy nghiền đã làm được việc của một khối lượng gấp tám lần.
:::

Những người bán mẫu chuẩn biết rõ tất cả điều này. @fig:qst-certificate có ba nhãn của họ. Nhãn nào cũng nói bạn phải lấy ít nhất bao nhiêu. Nếu bạn lấy ít hơn, giấy chứng nhận không còn nói về cái thìa của bạn nữa.

::: figure fig:qst-certificate {fig=a1-01-certificate-spoon width=1}
Phần mẫu trong ba giấy chứng nhận của NIST, trên một thang đi theo từng bước nhân mười. Số liệu: [@srm1548b], [@srm3233], [@srm84l].
:::

## Cái sai lặng lẽ {#sec:qst-too-low}

Còn một điều nữa về những hạt hiếm, và nó không vô hại. Hãy trở lại với cái thìa 50 g ngô nguyên hạt. Trung bình của mười nghìn thìa như vậy là đúng. Nhưng nó đúng chỉ vì một số ít thìa cao gấp mười hai lần. Trong một trăm thìa, 92 thìa kia cho số không, và nếu bạn lấy năm thìa thì thường gặp nhất là năm số không (trong $0{,}92^5 = 66$ của 100 trường hợp). Tất cả đều quá thấp, và chúng khớp nhau đến chữ số cuối cùng. Năm 1973, hai nhà địa chất Ingamells và Switzer viết rằng những phần mẫu bị thiếu có thể cho giá trị thấp, "đôi khi với độ chụm cao", và rằng độ chụm cao "có thể là triệu chứng của một sai số rất lớn" [@ingamells1973]. (Chúng tôi chỉ đọc phần tóm tắt.) Vàng trong đá cư xử như thế, và chất độc trong các loại hạt cũng vậy.

Vậy mười kết quả khớp nhau không chứng tỏ mẫu đã đủ lớn. Chỉ số hạt, hoặc một loạt thứ hai với phần mẫu lớn hơn, mới cho thấy điều đó.

::: check chk:qst-how-many
@fig:qst-check-how-many có ba thìa từ ba thứ bột.

1. Thìa nào trong ba thìa phân tán ít nhất, thìa nào nhiều nhất? Hãy đếm, đừng tính.
2. Cứ mười hạt đậu thì một hạt sẫm màu. Bao nhiêu hạt đậu cho độ phân tán 10 phần trăm?
3. Một thứ bột có $K_s = 0{,}8$ g. Độ phân tán của phần mẫu 0,2 g là bao nhiêu?
:::

::: figure fig:qst-check-how-many {fig=a1-01-check-how-many width=1}
Cho phần tự kiểm tra. Ba thìa có cùng khối lượng.
:::
