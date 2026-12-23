---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/05-fitting/solutions.md
source_hash: 96507e6a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:line-or-curve
1. Ở B: dấu cộng và dấu trừ lộn xộn, và chỗ nào các độ lệch cũng cùng một cỡ. Ở A có một hình vòng cung, vậy hình dạng sai. Ở C không có vòng cung, nhưng các độ lệch lớn dần từ trái sang phải như một cái quạt. Đường thẳng có thể đúng, còn các điểm bên phải kém chính xác hơn. Chúng cần một trọng số nhỏ hơn.
2. Lên 0,18, xuống 0,22. Bước đi xuống dài hơn.
3. Có. Sai số 3 phần trăm của số đo là sai số 0,03 ở mỗi logarit, lúc đầu cũng như lúc cuối.
4. Chỉ những số đo có sai số âm bị vứt đi. Phần còn lại ở cuối vì thế cao hơn thật, tính trung bình, và đường thẳng ở đó đi xuống quá chậm. Đo thêm nhiều lần cũng không giúp được, vì lần nào cũng mắc đúng sai số ấy.
:::

::: answer chk:walk-downhill
1. Ở A, mặt đất dốc xuống về bên phải, nên bước đi hướng sang phải. Ở B, gần chỗ thấp nhất, bước đi nhỏ, và cuộc đi đã đến nơi. Ở C, mặt đất phẳng và cao: bước đi gần bằng không, mà cuộc đi chưa đến nơi.
2. Ở $k = 0$, đường cong bằng 1 ở cả hai điểm. Các độ lệch là −0,6 và −0,9, các độ dốc là −1 và −2. Vậy bước đi là $(0{,}6 + 1{,}8)/(1 + 4) = 0{,}48$.
3. Ở $t = 0$, đường cong bằng độ cao, dù $k$ là bao nhiêu. Ở đó độ dốc cho $k$ bằng không, còn độ dốc cho độ cao bằng 1.
4. "Bạn đã gõ 2.1 và 0.55 làm giá trị đầu à?" Với không bước nào, chương trình đã trả lại giá trị đầu. Đó có thể là chỗ thấp nhất, nếu hai số ấy đến từ một phép khớp trước. Ở đây dấu ± không vô lí, nên chuyện đó có thể xảy ra. Một giá trị đầu khác và một đồ thị sẽ cho biết.
:::

::: answer chk:where-you-start
1. Các điểm tăng đến khoảng 0,80, vậy $E = 0{,}80$. Nửa của nó, 0,40, đạt được sau khoảng 2 phút, vậy $k = 0{,}693/2 = 0{,}35$ mỗi phút.
2. Lớn hơn mười lần. Khi đó đường cong đã đến mức cuối trước cả điểm thứ hai, và không điểm nào cảm thấy $k$. Đó là cao nguyên. Với $k$ quá nhỏ thì vẫn có một độ dốc để đi theo.
3. Khoảng $1/50 = 0{,}02$ mỗi giây.
4. Cả mười đều đã lạc, hoặc mô hình không hợp chút nào. Nếu $S$ lớn ngang với một đường nằm ngang, có thể trong tín hiệu không có sóng nào thuộc loại này. Hãy nhìn các điểm đã, rồi mới thử thêm mười giá trị nữa.
:::

::: answer chk:two-models-one-curve
1. Cả hai đều dùng được, vì cả hai lệch một khoảng cỡ sai số của số đo. Hãy lấy mô hình có hai số. Mô hình thứ hai có thêm ba số tự do mà chỉ thắng một chút, và chút ấy thì thế nào nó cũng thắng.
2. Nó sẽ tìm ra một phân rã có hằng số nằm giữa 1,00 và 1,05, và phần còn lại không có gì. Nếu bạn đòi hai phân rã, bạn được hai con số với dấu ± khổng lồ. Bạn nói được rằng một phân rã là đủ cho dữ liệu này. Bạn không nói được rằng chỉ có một loại phân tử.
3. Cuộc đi chưa đến nơi. Mô hình lớn làm được mọi thứ mô hình nhỏ làm được, nên $S$ tốt nhất của nó không bao giờ lớn hơn. Hãy cho nó bắt đầu từ kết quả của mô hình nhỏ.
4. Một số đo ở mức cuối, sau khoảng thời gian bằng năm lần $1/k$ trở lên. Trong bảng của @ex:cur-how-long, bước từ mức cuối tự do sang mức cuối đã biết đáng giá mười bốn lần.
:::

::: answer chk:draw-from-your-own-runs
1. Báo cáo không nói dấu ± gồm những gì. Đã đo bao nhiêu lần? Dấu ± là từ độ phân tán của các điểm hay từ độ phân tán của các lần đo? Bạn cũng có thể hỏi họ dùng mô hình nào, và những số nào được giữ cố định.
2. Chương trình cho độ không đảm bảo tính từ độ phân tán của 1000 số đo quanh đường cong. Muốn có độ phân tán từ lần đo này sang lần đo khác thì phải đo nhiều lần, mà với một mẩu giấy trong túi, lần nào bạn cũng rút ra đúng lần đo ấy.
3. Các lần đo 202, 205, 202, 204 và 204. Trung bình là $(0{,}497 + 0{,}583 + 0{,}497 + 0{,}522 + 0{,}522)/5 = 0{,}524$.
4. Bằng không. Lần nào cậu ấy cũng có đủ các mẩu giấy trong tay, chỉ khác thứ tự.
:::

::: answer chk:a-cup-for-an-hour
1. Nhiệt kế đo được 21 °C. Còn 26,2 °C là từ một mô hình không có chữ nào cho phần mất nhiệt nhanh lúc đầu, và nó dời mức cuối đi để bù. Một con số đã đo hơn một con số mà một mô hình sai cần đến.
2. Phần mất nhiệt nhanh qua đi sau vài phút. Nếu cứ hai phút đọc một lần thì chỉ có hai hoặc ba điểm nằm trong đó, mà hai số tự do của mô hình chỉ sống ở đó.
3. Hai cách nghĩ khác nhau về sai số: sai số bằng nhau cho các logarit, hoặc bằng nhau cho các áp suất. Cả hai dấu ± cũng đều quá nhỏ, vì các áp suất lấy từ một đường cong trơn vẽ bằng tay.
4. Câu hỏi 1 được trả lời một nửa. Các câu từ 2 đến 6 không có trả lời nào: giá trị đầu, hình dạng của phần còn lại, độ lệch điển hình và sai số của một số đo, con số được giữ ở 331,3 mmHg, và dấu ± gồm những gì.
:::

## Những bước đầu tiên

::: answer exr:cur-three-points
(a) Bước đi là $0{,}197/1{,}357 = 0{,}145$. (b) $k = 0{,}645$ mỗi phút, và $S$ giảm từ 0,031 xuống 0,0032. (c) Cuộc đi gần như đã đến nơi.
:::

:::: solution exr:cur-three-points
(a) Cái bảng:

| $t$ | đường cong | độ lệch $r$ | độ dốc $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 1 | 0,607 | −0,107 | −0,607 | 0,065 | 0,368 |
| 2 | 0,368 | −0,068 | −0,736 | 0,050 | 0,541 |
| 3 | 0,223 | −0,123 | −0,669 | 0,082 | 0,448 |
| tổng | | | | 0,197 | 1,357 |

(b) Ở 0,645, đường cong có 0,525; 0,275 và 0,144. Các độ lệch là −0,025; 0,025 và −0,044, và $S = 0{,}0032$.

(c) Bước đi ngắn lại từ 0,145 xuống 0,024, còn một phần sáu. Bước sau đó là 0,0003. Giá trị tốt nhất là 0,6695 mỗi phút. @fig:cur-answer-valley cho thấy con đường ấy.

::: figure fig:cur-answer-valley {fig=f5-05-answer-valley width=1}
Thung lũng cho ba điểm, với giá trị đầu 0,5 và ba chỗ đầu tiên của cuộc đi.
:::
::::

::: answer exr:cur-start-from-a-table
(a) Mức đầu 0,05; mức cuối 0,65; độ cao 0,60. (b) Sau 2 phút, vậy $k = 0{,}35$ mỗi phút. (c) $B + E(1 - \mathrm{e}^{-kt})$.
:::

::: solution exr:cur-start-from-a-table
(a) Số đo đầu tiên là mức đầu, và mấy số cuối chỉ thay đổi 0,01, nên mức cuối là khoảng 0,65.

(b) Nửa quãng nằm ở $0{,}05 + 0{,}30 = 0{,}35$, và đó chính là số đo ở phút thứ 2. Vậy $k = 0{,}693/2 = 0{,}35$ mỗi phút. Ai đi tìm nửa của 0,65, tức là 0,33, sẽ thấy một thời gian hơi ngắn.

(c) Mô hình cần mức đầu $B$, độ cao $E$ và hằng số $k$. Phép khớp cho $B = 0{,}051$; $E = 0{,}599$ và $k = 0{,}349$ mỗi phút. Ba số đoán của bạn chỉ lệch 2 phần trăm trở xuống, nên chương trình chẳng còn bao nhiêu việc để làm.
:::

::: answer exr:cur-read-the-rest
(a) A. (b) B: hình dạng sai. C: có cái gì đó đã nhảy hoặc trôi. D: một hình sóng mà mô hình không có. (c) Ví dụ, trong bữa trưa cái đèn đã sáng hơn.
:::

::: solution exr:cur-read-the-rest
(a) Ở A, các dấu đổi mà không theo quy tắc nào. Ngẫu nhiên trông như thế.

(b) B là một hình vòng cung: cao ở hai đầu và thấp ở giữa. Mô hình sai hình dạng, ví dụ một đường thẳng dùng cho một đường cong. C đổi một lần từ trừ sang cộng. Nửa đầu nằm quá thấp và nửa sau quá cao, vậy có cái gì đó đã dịch đi giữa hai nửa. D lên xuống với chu kì bốn điểm. Điện lưới, máy khuấy hay máy bơm có thể gây ra chuyện này.

(c) Buổi sáng, đầu thu thấy ít ánh sáng hơn sau bữa trưa một chút, và ở số đo nào cũng ít hơn chừng ấy. Có thể đèn đã nóng lên và sáng hơn, hoặc có người đã xoay hay lau cái cốc. Trong hình vẽ của bạn, chùm sáng sau bữa trưa dày hơn một chút, còn trong mẫu không có gì thay đổi. Không mô hình phản ứng nào sửa được chuyện này. Sau mỗi lần nghỉ, hãy đo lại cái cốc không.
:::

::: answer exr:cur-largest-r2
(a) Đa thức, với 0,9998. Nó có 10 số tự do cho 12 điểm. (b) Không. (c) Không cần đến $B$.
:::

::: solution exr:cur-largest-r2
(a) Với mười số tự do, đường cong theo được gần như từng điểm một. Đến số đo tiếp theo, nó sẽ trượt, như trong @ex:cur-next-point.

(b) Không. Đường cong không thể biết sự thật rõ hơn các số đo. Nếu nó đến gần các điểm hơn sai số của chúng, thì nó đã chạy theo các sai số.

(c) Số thứ ba đưa $r^2$ từ 0,9989 lên 0,9990 và để độ lệch điển hình nguyên như cũ. Vậy dữ liệu không đòi hỏi nó. Dữ liệu cũng không nói rằng $B$ bằng không. Câu trung thực là câu đưa ra $B$ cùng dấu ± của nó.
:::

## Thêm một ý nữa

::: answer exr:cur-step-for-other-models
(a) $J_i = g(t_i)$, và nó không phụ thuộc vào $A$. (b) $J = -t/(1 + kt)^2$. (c) Những lần đo ngắn không phân biệt được hai định luật.
:::

::: solution exr:cur-step-for-other-models
(a) Đường cong là $A\,g(t)$, nên nó lên thêm $g(t)$ khi $A$ tăng thêm 1. Từ giá trị đầu $A_0$, các độ lệch là $y_i - A_0 g_i$, và bước đi là

$$ \Delta = \frac{\sum g_i (y_i - A_0 g_i)}{\sum g_i^2} = \frac{\sum g_i y_i}{\sum g_i^2} - A_0 . $$

Vậy $A_0 + \Delta = \sum g_i y_i/\sum g_i^2$, và $A_0$ đã biến mất. Bắt đầu từ đâu bạn cũng đến cùng một chỗ, và đó là chỗ thấp nhất, vì ở đây parabol trong phần chứng minh là chính xác.

(b) Theo quy tắc đạo hàm của một thương, $J = -t/(1+kt)^2$.

(c) Ở $k = 0$, cả hai độ dốc đều là $-t$. Vậy hai đường cong bắt đầu đi xuống như nhau, $1 - kt$, và chỉ khác nhau từ các số hạng có $(kt)^2$. Chừng nào $kt$ còn nhỏ, hai định luật trông giống nhau, và muốn phân biệt chúng, bạn cần một lần đo đi đủ xa.
:::

::: answer exr:cur-three-false-valleys
(a) Gần 0,464 và 0,536. (b) Khoảng 0,04 đến 0,05 với 20 giây, và một nửa chừng ấy với 40 giây. (c) Với 20 giây thì vừa sát mép, còn với 40 giây thì không đủ.
:::

::: solution exr:cur-three-false-valleys
(a) Với 20 giây, các thung lũng giả gần nhất nằm ở 0,428 và 0,571, tức là cách 0,072. Mọi khoảng cách đều tỉ lệ với một chia cho độ dài lần đo. Với 40 giây, chúng cách 0,036.

(b) Thêm hay bớt một vòng trong cả lần đo ứng với 0,05 mỗi giây khi đo 20 giây. Sống núi nằm gần đó. Kết quả in ra cho thấy cùng điều ấy: 0,46 về được đến nhà, còn 0,56 thì không. Với 40 giây, sống núi ở 0,025. Giá trị đầu 0,41 về đến nhà nhờ một cú nhảy may mắn, và bạn không nên trông vào chuyện đó.

(c) Mười phần trăm của 0,5 là 0,05. Với 20 giây, chỗ ấy ở ngay trên sống núi, còn với 40 giây thì đã ở bên kia. Vậy lần đo dài hơn cho tần số chính xác hơn ở cuối, nhưng đòi một giá trị đầu tốt hơn. Hãy khớp 10 giây đầu trước, rồi dùng câu trả lời làm giá trị đầu cho cả lần đo.
:::

::: answer exr:cur-how-many-points
(a) 84. (b) 189. (c) Các số đo trong cùng một lần đo không độc lập với nhau.
:::

::: solution exr:cur-how-many-points
(a) Muốn giảm độ không đảm bảo đi một nửa thì cần số các số đo gấp bốn lần, $4 \times 21 = 84$. Một chương trình cho 0,52 phần trăm với 84 số đo.

(b) Với 21 số đo, độ không đảm bảo là 3 phần trăm. Bạn muốn còn một phần ba, vậy cần gấp chín lần, tức là 189.

(c) Đèn trôi chậm, hay lượng chất lúc đầu bị sai, sẽ làm hàng nghìn số đo dịch đi cùng nhau. Chương trình đếm chúng thành 10 000 nhân chứng tự do. Hãy đo năm lần, và bạn sẽ thấy một độ phân tán lớn hơn nhiều.
:::

::: answer exr:cur-known-or-free-end
(a) Hàng thứ hai và hàng thứ ba. (b) Lúc đầu, một đường cong chậm đi xuống rất xa trông giống hệt một đường cong nhanh sớm dừng lại. (c) Dấu ± của $k$ nhỏ đi khoảng tám lần. (d) $kt$ khoảng 0,55.
:::

::: solution exr:cur-known-or-free-end
(a) Các hiệu so với 331,3 là 83; 10; 2,2 và 1,1 mmHg. Tính theo dấu ± của từng hàng, đó là 3,4; 1,7; 1,6 và 3,4 lần. Vậy hàng đầu và hàng cuối không hợp với nó trong phạm vi hai lần dấu ±. Ở hàng đầu, đó là dấu hiệu cho thấy dấu ± tính từ bốn điểm với ba số tự do chẳng đáng giá bao nhiêu. Ở hàng cuối, nó nói rằng mức cuối của bài báo và mức cuối mà đường cong muốn có không phải là một. Mức cuối của bài báo là một con số tính ra.

(b) Các số đo đầu cố định độ dốc lúc bắt đầu, và độ dốc này là $k$ nhân với mức cuối. Nếu mức cuối tăng một phần tư thì $k$ giảm đi một tỉ lệ gần như thế, và các điểm đầu hầu như không nhận ra gì.

(c) 0,0025 khi mức cuối tự do và 0,0003 khi đã biết, tốt hơn khoảng tám lần. Muốn được như vậy bằng cách đo thêm thì cần số các số đo gấp 64 lần.

(d) $0{,}0914 \times 6 = 0{,}55$. Đó là cột đầu của bảng trong @ex:cur-how-long, nơi mức cuối tự do làm cho hằng số gần như vô giá trị.
:::

::: answer exr:cur-bag-with-a-die
(a) 0,524; 0,561; 0,513; 0,555; 0,530; 0,565. (b) 0,022. (c) 0,017. (d) 3125.
:::

::: solution exr:cur-bag-with-a-die
(a) Túi thứ nhất có các lần đo 2, 5, 2, 4, 4: $(0{,}497 + 0{,}583 + 0{,}497 + 0{,}522 + 0{,}522)/5 = 0{,}524$. Các túi khác cũng làm như thế.

(b) Trung bình của sáu trung bình là 0,541, và độ lệch chuẩn của chúng là 0,022.

(c) $0{,}038/2{,}24 = 0{,}017$. Với sáu túi thì hai số ấy khớp nhau đến mức tốt nhất có thể. Với hàng nghìn túi, độ phân tán tiến đến 0,0154. Nó thấp hơn 0,017 một chút, vì trong túi có sẵn trung bình đúng của chính năm lần đo ấy, và túi nhỏ làm điều này lộ ra. Với năm lần đo, hệ số là $\sqrt{4/5}$.

(d) $5^5 = 3125$. Số các *bộ* khác nhau, không kể thứ tự, chỉ là 126. Vì thế một cái túi có ít lần đo không cho bạn biết được nhiều.
:::

::: answer exr:cur-units
(a) Các độ lệch tính bằng mmHg, $S$ bằng mmHg², các độ dốc cho $p_0$ không có đơn vị, các độ dốc cho $k$ tính bằng mmHg phút. (c) Chỉ $S$ thay đổi.
:::

::: solution exr:cur-units
(a) Độ dốc cho $p_0$ là mmHg trên mmHg, nên không có đơn vị. Độ dốc cho $k$ là mmHg chia cho (1/phút), và đó là mmHg phút.

(b) Với $p_0$: (không đơn vị × mmHg)/(không đơn vị) = mmHg. Với $k$: (mmHg phút × mmHg)/(mmHg phút)² = 1/phút. Mỗi bước tự có đơn vị của số mà nó sửa, chúng ta không phải giúp gì.

(c) Mọi áp suất nhận cùng một hệ số, 0,1333. Thời gian không đổi, nên $k$ và dấu ± của $k$ giữ nguyên. $r^2$ là một tỉ số nên giữ nguyên. $S$ nhận hệ số $0{,}1333^2 = 0{,}0178$.

(d) Vẫn dữ liệu ấy, nhưng tính bằng kPa thì chương trình sẽ dừng sớm hơn nhiều so với khi tính bằng mmHg. Quy tắc để dừng phải so $S$ với một thứ có cùng đơn vị. Chương trình của chúng ta so nó với tổng các bình phương của mọi số đo.
:::

## Xa hơn một bước

::: hint exr:cur-weights
Ở (a), bạn chỉ cần ba tích, vì số đo đầu tiên có thời gian 0. Ở (c), hãy tự hỏi một độ lệch nhỏ của đường cong thành ra cái gì khi bạn lấy logarit.
:::

::: answer exr:cur-weights
(a) 0,512 mỗi phút. (b) 0,493 mỗi phút. (c) Các tích gần bằng các độ lệch của đường cong. (d) Ở đoạn cuối. Tờ giấy logarit.
:::

::: solution exr:cur-weights
(a) Các $\ell$ là 0; 0,511; 0,916 và 1,609. Vậy $k = (0{,}511 + 1{,}833 + 4{,}828)/14 = 0{,}512$.

(b) Các trọng số là 1; 0,36; 0,16 và 0,04. Tử số: $0{,}36 \times 0{,}511 + 0{,}16 \times 1{,}833 + 0{,}04 \times 4{,}828 = 0{,}670$. Mẫu số: $0{,}36 + 0{,}64 + 0{,}36 = 1{,}36$. Vậy $k = 0{,}493$, gần với 0,497 của đường cong.

(c) Các tích là 0; −0,007; 0,033 và −0,022. Một độ lệch nhỏ $\delta$ của đường cong là độ lệch $\delta/y$ của logarit. Nhân với $y$, nó lại là $\delta$. Vậy các trọng số $y^2$ xoá đi điều mà logarit đã làm với các bình phương (@law:hon-weight-of-a-log). Hai bên không bằng nhau hoàn toàn, vì ở đây các độ lệch không nhỏ so với 0,2.

(d) Ở đoạn cuối. Trong hình vẽ của bạn, có thể một phút có ba chớp sáng và phút sau không có chớp nào, dù mẫu hầu như không thay đổi. Trên tờ giấy có logarit, mấy chớp sáng này kéo đầu mút của đường thẳng với toàn bộ sức mạnh.
:::

::: hint exr:cur-two-or-one
Ở (a), hãy nhìn các dấu từ trái sang phải trước khi nhìn độ lớn. Ở (c), hãy hỏi vào lúc nào hai mô hình nói với bạn hai điều khác nhau.
:::

::: answer exr:cur-two-or-one
(a) Một hình vòng cung: hình dạng sai. (b) Không dấu nào. (c) Có, có thể. Hãy lấy một số đo ở phút thứ 20 hoặc muộn hơn.
:::

::: solution exr:cur-two-or-one
(a) Cộng, rồi ba lần trừ, rồi hai lần cộng. Độ lệch lớn nhất gấp chín lần sai số của một số đo. Mô hình này bị loại.

(b) Dấu ± thứ nhất là 7 phần trăm, còn thay đổi là 64 phần trăm. Dấu ± chỉ có giá trị nếu mô hình đúng. Nó không bao giờ cảnh báo bạn về một mô hình sai.

(c) Nếu có mức cuối $B$, tín hiệu ở yên tại 0,18 từ khoảng phút thứ 20: đoạn đi xuống chỉ còn $0{,}72\,\mathrm{e}^{-0{,}245 \times 20} = 0{,}005$. Nếu phần chậm cũng là một phân rã thì tín hiệu tiếp tục giảm. Vậy hãy đợi cho phần nhanh qua đi, lấy một số đo ở phút thứ 20 và một số đo muộn hơn nhiều. Trong mười phút đầu, hai mô hình gần như là cùng một đường cong.
:::

::: hint exr:cur-stopped-at-once
Ở (b), một trong ba con số trên hàng của A không giống hai số kia. Hãy hỏi nó nói gì về các độ dốc ở chỗ ấy.
:::

::: answer exr:cur-stopped-at-once
(a) A ở trên cao nguyên, B bắt đầu ngay ở chỗ thấp nhất, C đã lạc. B không cần sửa gì. (b) Nhờ dấu ±. (c) Ví dụ: cảnh báo khi dấu ± lớn hơn chính con số của nó.
:::

::: solution exr:cur-stopped-at-once
(a) Ở A không điểm nào cảm thấy $k$, nên không có độ dốc và không có bước nào. Ở B, có người đã cho chương trình một giá trị đầu gần đáp án, có lẽ là kết quả của lần khớp trước. Ở C, độ cao tiến về không trong khi $k$ âm. Đường cong đi lên chứ không đi xuống, và chỉ cái đuôi của nó chạm vào các điểm. A và C cần một giá trị đầu mới.

(b) Dấu ± của B là một phần mười phần trăm, còn dấu ± của A là một số có 27 chữ số. Không bước nào, cùng với một dấu ± nhỏ, là dấu hiệu tốt.

(c) "$k$ là 300 ± 1.9 × 10²⁶: các điểm không nói gì về số này. Hãy chọn một giá trị đầu khác." Quy tắc đằng sau có thể là: nếu dấu ± lớn hơn chính con số ấy thì in ra một lời cảnh báo, đừng chỉ in con số.
:::

::: hint exr:cur-ten-readings
Ở (a), hãy vẽ hai đường cong có độ cao khác nhau qua cùng một điểm ở $kt = 1$. Ở (b), độ dốc lớn nhất ở chỗ mà độ dốc của chính nó bằng không. Ở (c), hãy hỏi kế hoạch ấy không bao giờ cho thấy được điều gì.
:::

::: answer exr:cur-ten-readings
(a) Với một thời điểm, không tách được độ cao và $k$ ra khỏi nhau. (b) $t = 1/k$. (c) Nó không cho thấy được là định luật sai.
:::

::: solution exr:cur-ten-readings
(a) Ở một thời điểm duy nhất, đường cong chỉ là một con số, $A\,\mathrm{e}^{-1}$. Độ cao lớn hơn cùng với $k$ lớn hơn cho đúng con số ấy. Hai số ràng buộc với nhau hoàn toàn, với $\rho = 1$ hoặc −1, và @eq:cur-tied chia cho số không.

(b) Độ dốc cho $k$ là $-t\,\mathrm{e}^{-kt}$. Độ lớn của nó lúc đầu tăng theo $t$, về sau lại giảm. Độ dốc của chính nó theo $t$ là $-(1 - kt)\,\mathrm{e}^{-kt}$, và số này bằng không ở $t = 1/k$. Ở đó một số đo cho biết nhiều nhất.

(c) Năm số đo lúc đầu và năm số đo ở một thời điểm sau chỉ cho hai điểm của đường cong, mà định luật nào đi xuống cũng đi qua được hai điểm. Nếu phản ứng không phải bậc một, bạn sẽ không bao giờ biết. Với mười thời điểm giữa 0 và 4, dấu ± lớn hơn một phần tư, và bạn thấy được hình vòng cung. Với một định luật mà bạn đã biết rõ thì kế hoạch thứ tư là tốt.
:::

::: hint exr:cur-tied-with-099
Ở (a), hãy thay 0,99 vào $1/\sqrt{1-\rho^2}$. Ở (c), phần còn lại là $u - \rho v$. Hãy bình phương rồi cộng lại.
:::

::: answer exr:cur-tied-with-099
(a) 7,1 lần và 3,2 lần. (b) Không. Mỗi dấu ± nhỏ đi một nửa. (d) Giữ cố định một số ở giá trị đã đo, hoặc đo ở chỗ mà hai số tác động khác nhau.
:::

::: solution exr:cur-tied-with-099
(a) $1/\sqrt{1 - 0{,}9801} = 7{,}1$ và $1/\sqrt{1 - 0{,}9025} = 3{,}2$.

(b) Khi số các số đo gấp bốn lần, ở cùng những thời điểm ấy, mỗi tổng của các tích nhận hệ số 4, mà $\rho$ là tỉ số của những tổng như thế. Vậy nó giữ nguyên. Dấu ± nhỏ đi một nửa, theo căn bậc hai của 4, và vẫn lớn hơn 7,1 lần so với khi không có ràng buộc.

(c) `Share` nói trong $u$ có bao nhiêu phần của $v$: $\sum u_i v_i/\sum v_i^2 = \rho$, vì $v$ có độ dài 1. Phần còn lại là $w_i = u_i - \rho v_i$. Bình phương độ dài của nó là $\sum u_i^2 - 2\rho \sum u_i v_i + \rho^2 \sum v_i^2 = 1 - 2\rho^2 + \rho^2 = 1 - \rho^2$.

(d) Cách thứ nhất: đo một trong hai số bằng một thí nghiệm khác rồi giữ nó cố định, như với căn phòng của cái cốc hay mức cuối của lần đo 26. Cách thứ hai: lấy số đo ở những thời điểm hay lượng chất mà chỉ một trong hai số có tác dụng. Với cách này thì bạn cần số đo mới. Nếu cả hai cách đều không được, hãy báo cáo tổ hợp của hai số mà dữ liệu thật sự cố định được.
:::

::: hint exr:cur-three-faults
Hãy so dấu ± với các chữ số đứng trước nó. Rồi nhân $k$ với 6 phút, và hỏi tín hiệu đã đi được bao nhiêu phần của quãng đường.
:::

::: answer exr:cur-three-faults
(a) Quá nhiều chữ số, dấu ± từ một lần đo, mức cuối để tự do mà chưa đến được, và dùng $r^2$ làm chứng minh. (b) $kt = 0{,}25$. (c) Ví dụ: "Lần đo của chúng tôi quá ngắn để cố định được hằng số."
:::

::: solution exr:cur-three-faults
(a) *Chữ số:* với ± 0,0002, giá trị dừng ở 0,0414. *Một lần đo:* 700 số đo là một dãy, và dấu ± không chứa độ phân tán từ lần đo này sang lần đo khác. *Mức cuối:* $B$ để tự do và không ai thấy nó, nên $k$ và $B$ ràng buộc với nhau. *Chứng minh:* $r^2 = 0{,}9993$ không phải là lí lẽ cho một bậc phản ứng. Trên một đoạn ngắn như thế, một đường thẳng có thể có giá trị gần bằng vậy.

(b) $0{,}0414 \times 6 = 0{,}25$. Bảng ấy bắt đầu ở 0,5, và ngay ở đó độ không đảm bảo của $k$ đã là 27 phần trăm, với sai số 1 phần trăm và 21 số đo. Với 700 số đo thì ngẫu nhiên yếu đi, nhưng mọi sự trôi chậm đều đi thẳng vào $k$, không bớt chút nào.

(c) "Trong 6 phút, tín hiệu giảm khoảng một phần năm độ cao của nó. Một phân rã bậc một hợp với các điểm này, và các định luật khác cũng sẽ hợp. Chúng tôi chưa thể đưa ra một giá trị dùng được cho $k$." Hãy đề nghị một lần đo dài một giờ trở lên, một mức cuối được đo, và làm lại chính lần đo ấy vào ba ngày khác.
:::
