---
title: Ít đến đâu thì vẫn còn là một cái gì đó?
source: content/A1-quantitative-analysis/11-calibration/06-how-little-is-something.md
source_hash: 4bd84377
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người hỏi phòng thí nghiệm xem nước ở bếp nhà mình có chì không. Câu trả lời gửi về là "0". Nghe thật yên lòng. Đó cũng là một câu mà không phòng thí nghiệm nào trên thế giới bảo đảm được. Máy đã nói gì?

## Không có gì cũng có bề rộng {#sec:cal-blank-width}

Hãy đo mẫu trắng, tức là cốc không có chất màu, rồi đo lại. Bạn không được số 0, và bạn không được cùng một con số hai lần. Bạn được 0,0021, rồi 0,0035, rồi 0,0009. Đèn chập chờn một chút, các electron trong đầu dò đến từng hạt một, và một hạt bụi trôi ngang qua. Sau nhiều lần đo bạn có một ngọn đồi, với một chỗ giữa và một bề rộng $s$. Với cái máy của chương này, bề rộng ấy là 0,0012.

Một cốc có lượng vết chất màu cũng có một ngọn đồi. Nó rộng bằng ngọn đồi thứ nhất, và nó đứng lệch sang phải một chút. Chừng nào hai ngọn đồi còn chồng lên nhau thì một lần đo không cho bạn biết trước mặt bạn là cốc nào (@fig:cal-blank-width).

::: figure fig:cal-blank-width {fig=a1-11-blank-has-a-width width=1}
Các số chỉ của một cốc không có gì, và của những cốc có 0,024 và 0,144 mg/L chất màu. Khó mà phân biệt ngọn đồi thứ hai với ngọn thứ nhất. Ngọn thứ ba đứng riêng ra. Được tính ra.
:::

Vậy câu hỏi "có gì trong đó không?" không có câu trả lời nào lúc nào cũng đúng. Bạn chỉ có thể quyết định một độ cao và nói: trên vạch này thì tôi gọi nó là chất màu. Rồi bạn sống với những sai lầm mà vạch ấy gây ra.

## Hai cách để sai {#sec:cal-two-errors}

Có hai cách, và chúng kéo về hai phía ngược nhau.

- *Báo động giả.* Cốc không có chất màu, mà số chỉ tình cờ cao, và bạn nói "có chất màu".
- *Bỏ sót.* Có chất màu, số chỉ tình cờ thấp, và bạn nói "không tìm thấy gì".

Nếu bạn đặt vạch cao hơn thì bạn có ít báo động giả hơn và bỏ sót nhiều hơn. @fig:cal-draw-line cho bạn thử điều đó. Không có chỗ nào không có sai lầm. Chỉ có câu hỏi: sai lầm nào tệ hơn. Với một chất độc trong nước thì bỏ sót tệ hơn. Với một vận động viên có thể mất huy chương thì đó là báo động giả.

::: figure fig:cal-draw-line {fig=a1-11-where-to-draw-the-line interactive=where-to-draw-the-line width=1}
Mẫu trắng và một cốc có 0,072 mg/L. Phần của ngọn đồi bên trái nằm quá vạch là những báo động giả, và phần của ngọn đồi bên phải nằm trước vạch là những lần bỏ sót. Trên bản mạng bạn dời vạch và dời cốc.
:::

Nhiều phòng thí nghiệm đặt vạch cao hơn mẫu trắng ba lần độ phân tán. Với quy tắc này, một cốc trống gây ra báo động giả một lần trong 740 lần. Chia cho độ dốc thì vạch ấy là một nồng độ.

::: definition def:cal-detection-limit (Giới hạn phát hiện) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Giới hạn phát hiện** là nồng độ nhỏ nhất mà một phương pháp gọi là khác với không có gì, với một khả năng sai được nói rõ. Với hệ số ba thì nó là
$$ c_\mathrm{L} = \frac{3\,s_0}{B} , $$ {#eq:cal-limit}
trong đó $s_0$ là độ phân tán của mẫu trắng và $B$ là độ dốc của đường chuẩn.
:::

::: example ex:cal-limit (Chất màu vàng cho phép đến đâu)
Mẫu trắng phân tán với 0,0012, và độ dốc là 0,050 L/mg. Phương pháp tìm ra được ít chất màu đến đâu? Phải có bao nhiêu thì bạn mới được cho một con số?

*Để tìm ra nó.* $c_\mathrm{L} = 3 \times 0{,}0012/0{,}050 = 0{,}072$ mg/L.

*Để cho một con số.* Ở giới hạn, thanh bằng một phần ba giá trị, và đó là một con số tồi. Nhiều phòng thí nghiệm đòi mười lần độ phân tán, để thanh bằng một phần mười giá trị: $10 \times 0{,}0012/0{,}050 = 0{,}24$ mg/L [@harveylimit2026].

*Có hợp lí không?* Mẫu chuẩn thấp nhất trên đường thẳng của ta có 2 mg/L. Giới hạn thấp hơn 28 lần, và ở đó đường thẳng chưa được thử. Trước khi có ai tin con số 0,072 thì một cốc nữa có khoảng 0,1 mg/L phải cho thấy rằng máy nhìn thấy nó.
:::

Lúc nào cũng hãy nói bạn đã dùng hệ số nào. Bản hướng dẫn cho dược phẩm lấy 3,3 thay vì 3 [@fdaq2r22024], và với 3,3 thì cũng cái máy ấy có giới hạn 0,079 mg/L. Một cách để có một hệ số như thế là thế này. Bạn cho phép 5 phần trăm báo động giả và 5 phần trăm bỏ sót. Khi ấy vạch đứng trên mẫu trắng 1,645 lần bề rộng, và lượng nhỏ nhất còn an toàn đứng trên vạch 1,645 lần bề rộng nữa. Cộng lại là 3,29.

## Giới hạn là một lời hứa về bạn {#sec:cal-promise}

Bây giờ là một câu hỏi làm hầu như ai cũng mắc bẫy. Một cốc có *đúng* 0,072 mg/L bên trong, bằng giới hạn. Phương pháp tìm ra nó bao nhiêu lần?

Các số chỉ của cốc này có chỗ giữa nằm trên vạch. Một nửa số lần rơi xuống dưới vạch. Vậy cứ hai lần thì phương pháp tìm ra nó một lần, và như thế không hơn gì tung đồng xu (@fig:cal-draw-line).

| Chất màu trong cốc, mg/L | 0 | 0,024 | 0,048 | 0,072 | 0,096 | 0,144 |
| --- | --: | --: | --: | --: | --: | --: |
| Tìm ra, phần trăm của số lần đo | 0,1 | 2 | 16 | 50 | 84 | 99,9 |

Giới hạn che chở bạn khỏi một tiếng "có" sai. Nó không che chở bạn khỏi một tiếng "không" sai. Nếu bạn cần chắc chắn rằng không bỏ sót gì thì bạn phải lên đến khoảng gấp đôi giới hạn. Ở đó, 999 trong 1000 cốc được tìm ra.

Vậy có ba vùng, và ở mỗi vùng bạn được nói một điều khác (@fig:cal-three-zones).

::: figure fig:cal-three-zones {fig=a1-11-three-zones width=1}
Ba vùng trên thang đo của ví dụ. Dưới giới hạn, bạn nói được cái gì không có. Giữa hai vạch, bạn nói được rằng có một cái gì đó. Trên vạch thứ hai, bạn nói được có bao nhiêu.
:::

Điều gì làm một giới hạn thấp hơn? Mẫu trắng phân tán ít hơn, hoặc độ dốc lớn hơn. Bạn có thể lấy trung bình của nhiều lần đo, một cuvette dài hơn, hoặc một màu lấy đi nhiều ánh sáng hơn. Vặn cho con số trên màn hình lớn lên thì chẳng ích gì. Nếu mọi thứ được nhân với mười thì độ phân tán cũng nhân với mười.

## Mắt cũng có một giới hạn {#sec:cal-eye}

Bạn đo được giới hạn của chính mắt mình. Có người chuẩn bị ba cái cốc sau lưng bạn, hai cốc nước và một cốc có lượng vết phẩm màu thực phẩm. Bạn nhìn chúng và gọi tên cốc lạc loài. Nếu không thấy gì thì bạn đoán, và cứ ba lần thì bạn đúng một lần.

Khó là ở chỗ đó. Bạn cần bao nhiêu câu trả lời đúng thì chúng tôi mới tin bạn?

::: example ex:cal-last-drop (Bảy trong mười)
Một người làm mười vòng với cùng một lượng vết và đúng bảy lần. Khả năng để điều đó xảy ra nhờ may mắn là bao nhiêu?

*Nhờ may mắn.* Trong mỗi vòng, xác suất là $1/3$. Bảy lần đúng và ba lần sai theo một thứ tự nhất định có xác suất $(1/3)^7 (2/3)^3 = 8/59\,049$. Có 120 thứ tự, nên đúng chính xác bảy lần có xác suất $960/59\,049$. Với tám, chín và mười câu trả lời đúng, ta được $180$, $20$ và $1$ phần $59\,049$. Cộng lại là
$$ \frac{960 + 180 + 20 + 1}{\qty{59049}{}} = \frac{1161}{\qty{59049}{}} = \qty{0.020}{} . $$

*Vậy thì sao?* May mắn làm được điều đó trong 2 trên 100 trường hợp. Với sáu câu trả lời đúng thì sẽ là 8 trên 100, và phần lớn mọi người không gọi đó là bằng chứng.

*Có hợp lí không?* Tính trung bình, may mắn cho 3,3 câu trả lời đúng trong mười vòng. Bảy là gấp đôi.
:::

Bạn thấy đấy, con mắt được đối xử như cái máy. Có một mẫu trắng, có một vạch mà bạn kẻ *trước khi* bắt đầu, và có một khả năng báo động giả được nói rõ. Ở @sec:cal-drop-question bạn tự làm phép thử này.

Cái nào nhìn thấy lượng ít hơn, mắt hay máy? @fig:cal-eye-instrument so sánh ba thứ, với một phẩm màu thực phẩm màu xanh lam. Với một cái cốc rộng 6 cm, máy ảnh của điện thoại xuống được thấp gần bằng một cái máy ở trường học với cuvette 1 cm. Điện thoại có quãng đường qua chất lỏng dài hơn, còn máy thì có độ phân tán nhỏ hơn. Mắt nằm đâu đó gần chúng, và chúng tôi chỉ nói được nó nằm giữa hai cốc nào của Tập P2.

::: figure fig:cal-eye-instrument {fig=a1-11-eye-against-instrument width=1}
Lượng nhỏ nhất của một chất màu xanh lam mà người ta thấy được. Điện thoại và máy được tính với ba lần độ phân tán. Thanh của mắt đi từ cốc thứ tư của Tập P2, cốc trông như nước, đến cốc thứ ba, cốc lộ ra màu xanh khi có một tờ giấy trắng phía sau (P2, @fig:sol-opening).
:::

## Viết nó ra thế nào {#sec:cal-report}

Số chỉ của một mẫu cho 0,03 mg/L, và giới hạn là 0,08. Bạn viết gì?

Không viết "0". Bạn không biết điều đó. Trong mẫu có thể có 0,05, và bạn đã không nhìn thấy. Và cũng không viết "0,03 mg/L", vì người đọc sẽ tin con số 3. "Không tìm thấy" thì khá hơn, nhưng nó giấu đi điều quan trọng nhất. Ai có một cái máy tồi thì chẳng bao giờ tìm thấy gì. Hãy viết điều bạn biết:

> Dưới 0,08 mg/L (ba lần độ phân tán của mẫu trắng).

Câu này nói bạn đã tìm cái gì, bạn nhìn được rõ đến đâu, và bạn loại trừ được điều gì. Chúng tôi đã làm tròn 0,072 lên, vì một lời hứa thì được phép cẩn thận quá một chút và không bao giờ được liều quá một chút.

Điều này quan trọng nhất khi có người tính tiếp. Hãy lấy mười mẫu nước, tất cả "dưới 0,08". Nếu bạn gõ vào mười số 0 thì trung bình là 0, và một chất độc đã biến khỏi một con sông nhờ gõ phím. Nếu bạn gõ vào mười lần 0,08 thì bạn đã bịa ra một chất độc. Hãy nói điều bạn nói được: trung bình nằm đâu đó dưới 0,08. Trong sổ của riêng mình, hãy giữ lại con số 0,03 cùng với thanh của nó. Một số chỉ như thế không nói gì. Một trăm số chỉ như thế, tất cả đều cao hơn mẫu trắng một chút, có thể nói lên điều gì đó.

Và bây giờ bạn trả lời được cho người hỏi về cái bếp. "Trong một lít, chúng tôi tìm thấy ít hơn chừng này chì. Với phương pháp của chúng tôi, nhiều hơn thế thì chúng tôi đã thấy." Câu này dài hơn "0". Nó cũng là một câu mà bạn kí tên được.

::: check chk:cal-report-it
@fig:cal-check-report có bốn số chỉ từ một phương pháp có giới hạn phát hiện 0,08 mg/L và giới hạn cho các con số 0,24 mg/L.

1. Bạn viết gì cho mỗi mẫu từ A đến D?
2. Với mẫu nào thì bạn sẽ đo một cốc thứ hai trước khi viết bất cứ điều gì?
3. Một đồng nghiệp có một cái máy mới, độ dốc gấp đôi và độ phân tán của mẫu trắng cũng gấp đôi. Giới hạn của cô ấy có thấp hơn không?
:::

::: figure fig:cal-check-report {fig=a1-11-check-report-it width=1}
Dùng cho phần kiểm tra. Bốn số chỉ, đo bằng một phương pháp.
:::
