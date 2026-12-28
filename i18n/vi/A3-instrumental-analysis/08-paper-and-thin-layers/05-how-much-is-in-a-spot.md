---
title: Có bao nhiêu trong một vết?
source: content/A3-instrumental-analysis/08-paper-and-thin-layers/05-how-much-is-in-a-spot.md
source_hash: 9a07b1e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Vị trí của một vết nói *đó có thể là ai*. Vết ấy có nói được cả *có bao nhiêu* không?

## Một hàng bậc thang cho mắt {#sec:ppr-row}

::: figure fig:ppr-row {fig=a3-08-spot-and-standards width=1}
Một bản mỏng với bốn lượng đã biết và một lượng chưa biết, một mô hình. Các giọt to bằng nhau và chỉ khác ở lượng chất bên trong.
:::

Hãy nhìn @fig:ppr-row và xếp vết chưa biết vào trong hàng. Nó đậm hơn vết 4 và nhạt hơn vết 6. Vậy bạn viết $5 \pm 1$, và thế là bạn đã đo xong một lần. Mắt bạn không nói được một vết đậm bao nhiêu, nhưng nó rất giỏi nói trong hai vết thì vết nào đậm hơn. Đó là mẹo của cả mục này: *đừng hỏi giá trị, hãy hỏi láng giềng*.

Cả năm vết đứng trên *cùng một* bản mỏng. Một hàng lấy từ bản mỏng hôm qua thì không được, vì từ Mục 8.2 bạn đã biết một dải có thể thay đổi nhiều đến đâu.

## Vì sao độ đậm bị cong {#sec:ppr-bends}

Một cái máy đo được ánh sáng quay về từ một vết. Nó chiếu sáng bản mỏng và so vết với một chỗ sạch ngay bên cạnh. Lượng gấp đôi thì trông có đậm gấp đôi không?

::: figure fig:ppr-bend {fig=a3-08-area-of-a-spot width=1}
Độ đậm của một vết theo lượng chất trong đó, tính từ phương trình Kubelka và Munk. Đường nét đứt là điều người ta dễ nghĩ sẽ xảy ra.
:::

Không, như @fig:ppr-bend cho thấy. Chút màu đầu tiên lấy đi nhiều ánh sáng. Chút tiếp theo thấy còn ít ánh sáng hơn để lấy. Lượng gấp tám lần chỉ làm vết đậm gấp 1,7 lần.

Bạn đã gặp chỗ cong như thế ở Chương 3 và ở định luật Beer và Lambert (@law:bee-beer-lambert). Nhưng một vết không phải là một cuvette. Trong chất lỏng trong suốt, ánh sáng đi thẳng qua. Trong bột trắng, nó bị hắt từ hạt này sang hạt khác, đi vào ở một chỗ và ra ở chỗ khác. Paul Kubelka và Franz Munk đã mô tả điều này năm 1931, cho sơn [@wikipediakubelkamunk2026]. Nếu $R$ là phần ánh sáng quay về thì
$$ \frac{K}{S} = \frac{(1 - R)^2}{2R} , $$ {#eq:ppr-kubelka}
và $K/S$ tăng theo đường thẳng cùng với lượng chất: $K$ chỉ việc lấy ánh sáng đi, còn $S$ chỉ việc hắt ánh sáng tứ phía.

::: example ex:ppr-straight (Từ đường cong thành đường thẳng)
*Ba vết hắt về 0,54; 0,42 và 0,30 ánh sáng. Các lượng là 1, 2 và 4. Hãy cho thấy @eq:ppr-kubelka biến chúng thành một đường thẳng.*

*Lời giải.* Vế trái là $0{,}46^2/1{,}08 = 0{,}196$ cho vết thứ nhất, $0{,}58^2/0{,}84 = 0{,}400$ cho vết thứ hai, và $0{,}70^2/0{,}60 = 0{,}817$ cho vết thứ ba. Chia cho các lượng, ta được 0,196; 0,200 và 0,204.

*Kiểm tra.* Ba thương ấy khớp nhau trong phạm vi làm tròn của $R$. Còn chính độ đậm, $1 - R$, thì cho 0,46; 0,29 và 0,175 trên mỗi đơn vị lượng, và đó chẳng phải là đường thẳng nào cả.
:::

Phương trình này đúng cho một lớp dày, mờ và đều. Một vết trên bản mỏng thì mỏng, và rìa của nó nhạt hơn chỗ giữa. Vậy đừng ai tin công thức mà chưa thử. Phép thử chính là hàng chất chuẩn.

::: example ex:ppr-amount (Một lượng kèm dấu ±)
*Bốn chất chuẩn với 2, 4, 6 và 8 đơn vị cho các tín hiệu 0,41; 0,79; 1,22 và 1,58. Mỗi tín hiệu là tổng của $K/S$ trên cả vết. Vết chưa biết cho 1,00. Trong đó có bao nhiêu?*

*Lời giải.* Đường thẳng khớp nhất với bốn điểm là $0{,}015 + 0{,}197\,m$ (@sec:cal-read-down cho thấy cách tìm nó). Vậy $m = (1{,}00 - 0{,}015)/0{,}197 = 5{,}0$. Các điểm lệch khỏi đường 0,020, và @eq:cal-read-back đổi con số ấy thành sai số 0,11 đơn vị. Ta viết $5{,}0 \pm 0{,}1$.

*Kiểm tra.* Bằng mắt, ta đã có $5 \pm 1$. Hàng chất chuẩn và cái máy khớp nhau, và cái máy chắc chắn gấp mười lần. Nhưng dấu ± này chứa độ phân tán của đường thẳng và không gì khác. Độ to nhỏ của giọt không có trong đó, mà chẳng có hai giọt nào bằng nhau.
:::

Còn máy ảnh trên điện thoại của bạn thì sao? Nó cũng muốn giúp. Nhưng một giá trị trong tấm ảnh không phải là một phần ánh sáng, như Chương 1 đã cho thấy, và điện thoại đổi đường cong của nó lúc nào tuỳ ý. Khi chưa có đường cong của điện thoại mình, bạn hãy cứ dựa vào láng giềng trong hàng.

## Những vết tối trên nền sáng xanh lục {#sec:ppr-lamp}

Phần lớn các chất không có màu. Làm sao thấy được một vết caffeine?

::: figure fig:ppr-lamp {fig=a3-08-plate-under-a-lamp width=1}
Một bản mỏng trong hộp kín của phòng thí nghiệm. Lớp bột phát sáng xanh lục dưới một ngọn đèn mà mắt không thấy được. Chỗ nào caffeine lấy ánh sáng đi thì lớp bột vẫn tối.
:::

Lớp bột của bản mỏng loại này có chứa một chất bột phát sáng dưới tia tử ngoại (@sec:tlc-seeing). Caffeine lấy ánh sáng ấy đi, nên chỗ bột bên dưới nó vẫn tối. Vết ở đây là một cái *bóng*. Một ngọn đèn như thế làm hại mắt và da, nên nó nằm trong hộp kín, và người ta nhìn qua một ô cửa chặn ánh sáng ấy lại. Đây là cảnh trong phòng thí nghiệm, không phải việc cho nhà bếp.

Và đây là câu hỏi của tập sách này: nếu không có chất ấy thì bạn sẽ thấy gì? Một chỗ sáng xanh lục. Còn nếu có chất ấy, nhưng nó không lấy đi chút nào của ánh sáng này? Cũng là một chỗ sáng xanh lục. Một bản mỏng trống không chứng minh được mẫu trống. Nó nói rằng ngọn đèn này và lớp bột này chưa tìm ra gì.

Một vết có thể nhỏ đến đâu? Điều đó tuỳ vào chất, lớp bột và cái máy, và đó lại là câu hỏi của Chương 3. Bạn cần mẫu trắng, độ phân tán của nó và một độ dốc. Con số người khác tìm được trên bản mỏng khác không phải là con số của bạn.

::: figure fig:ppr-check-sure {fig=a3-08-check-how-sure width=1}
Ba hàng chất chuẩn, mỗi hàng có một vết chưa biết, một mô hình, dùng cho @chk:ppr-sure.
:::

::: check chk:ppr-sure
1. Trong @fig:ppr-check-sure, cả ba vết chưa biết đều cho kết quả 5. Kết quả nào được viết là 5, kết quả nào là 5,0 và kết quả nào là 5,00?
2. Hai vết hắt về 0,50 và 0,25 ánh sáng. Nếu @eq:ppr-kubelka đúng thì hai lượng so với nhau thế nào?
3. Vết chưa biết đậm hơn cả bốn chất chuẩn. Một người bạn muốn kéo dài đường thẳng ra. Bạn nói gì?
4. Một bản mỏng không hiện vết nào dưới đèn. Hãy viết một câu trung thực cho bản báo cáo.
:::
