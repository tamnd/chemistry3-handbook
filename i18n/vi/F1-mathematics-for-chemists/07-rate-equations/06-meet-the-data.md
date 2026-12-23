---
title: Gặp số liệu
source: content/F1-mathematics-for-chemists/07-rate-equations/06-meet-the-data.md
source_hash: 3e8f89e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, có người đưa sẵn $k_1$ và $k_2$ rồi ta vẽ đường cong. Trong phòng thí nghiệm, bạn có vài điểm và muốn tìm hai hằng số. Và bạn còn muốn biết thêm một điều: hằng số nào thuộc về bước thứ nhất? Hãy đoán trước khi đọc tiếp. Các điểm có nói cho bạn biết không?

## Một thanh kim loại thức dậy {#sec:req-rod}

Bạn đã biết chất khí này từ @sec:the-gas-that-halves. Thorium toả nó ra, Rutherford gọi nó là xạ khí, và cứ một phút thì một nửa mất đi. Nhưng nó để lại một thứ gì đó. Cuốn sách năm 1905 của Rutherford kể về một thanh đồng thau đứng trong khí này mười phút [@rutherford1905, pages 304 and 305]. Rồi người ta lấy thanh ra, và một cộng sự mà ông gọi là cô Brooks theo dõi hoạt độ của nó bằng một dụng cụ đo. Khí đã đi hết. Nhưng thanh vẫn có tính phóng xạ, vì trên nó có một lớp bám không nhìn thấy được. @fig:req-rutherford-setup vẽ hai phần của thí nghiệm.

::: figure fig:req-rutherford-setup {fig=f1-07-rutherford-setup width=1}
Hai phần của thí nghiệm, vẽ theo lời kể trong sách và không theo tỉ lệ. Trái: thanh đứng trong khí mười phút, và lớp bám hình thành trên nó. Phải: thanh ấy trong một bình sạch. Bức xạ của lớp bám cho một dòng điện nhỏ chạy qua, và dòng điện ấy cho biết hoạt độ.
:::

Một lớp bám đang phân rã đáng lẽ phải yếu đi ngay từ phút đầu. Lớp này lại *mạnh lên*, trong gần bốn giờ. Mãi rồi nó mới giảm. Cuốn sách cho sáu số đo, tính bằng phần của số đo cao nhất [@rutherford1905, page 353]:

| Thời gian, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Hoạt độ | 0,23 | 0,37 | 0,63 | 0,91 | 1,00 | 0,96 |

Hình dạng này bạn đã gặp. Đó là đường cong của B. Vậy Rutherford giả thiết rằng có hai biến đổi nối tiếp nhau. Khí để lại trên thanh một chất A, và A không phát ra bức xạ nào mà dụng cụ của ông nhận ra được. A biến thành B. Khi B biến thành C thì có bức xạ. Vậy dụng cụ không thấy A. Nó chỉ thấy mỗi phút có bao nhiêu B biến đổi, và đó là $k_2[\mathrm{B}]$. Trong @fig:req-rutherford-points, đường cong này đi qua sáu điểm. Làm sao tìm được hai chu kì bán rã của nó là câu hỏi tiếp theo của ta.

::: figure fig:req-rutherford-points {fig=f1-07-rutherford-points width=0.85}
Sáu số đo trong sách và đường cong của chuỗi với hai chu kì bán rã 11 giờ và 55 phút.
:::

## Hai con số từ một đường cong {#sec:req-two-numbers}

Mỗi phần của đường cong biết rõ nhất một trong hai hằng số.

*Phần cuối.* Về muộn, chỉ còn lại hàm mũ chậm hơn (@sec:req-follows). Sáu số đo dừng quá sớm nên không dùng được cho việc này. Nhưng cuốn sách nói rằng sau năm giờ, hoạt độ cứ 11 giờ lại giảm một nửa. Đó là hằng số chậm: $\ln 2/\qty{660}{min} = 0{,}00105$ mỗi phút.

*Đỉnh.* Nó đến sau 220 phút. Trong @eq:req-tmax, bây giờ đã biết một hằng số, còn thiếu hằng số kia. Ta không giải được phương trình này để tìm nó, vì nó vừa nằm trong logarit vừa nằm ngoài. Nhưng ta có thể thử các giá trị.

::: example ex:req-second-half-life (Tìm chu kì bán rã thứ hai bằng cách thử)
Một chu kì bán rã là 660 min. *Chu kì bán rã kia phải bằng bao nhiêu để đỉnh nằm ở 220 min?*

Hãy thử 50 min. Khi ấy hằng số nhanh là $\ln 2/50 = 0{,}01386$ mỗi phút, và
$$ t_\mathrm{max} = \frac{\ln(\qty{0.01386}{}/\qty{0.00105}{})}{(\qty{0.01386}{} - \qty{0.00105}{})/\mathrm{min}} = \frac{\qty{2.580}{}}{\qty{0.01281}{}/\mathrm{min}} = \qty{201}{min}. $$
Thế là quá sớm. Thử tiếp:

| Chu kì bán rã, min | 50 | 55 | 57 | 60 |
| --- | --- | --- | --- | --- |
| Đỉnh đến sau, min | 201 | 215 | 220 | 228 |

Vậy là khoảng 57 phút (@fig:req-trial). Theo cách này, Rutherford tìm được 55.
:::

::: figure fig:req-trial {fig=f1-07-trial width=0.85}
Thời điểm của đỉnh ứng với mỗi lời đoán về chu kì bán rã nhanh. Các điểm là bốn lời đoán trong bảng. Dải màu cho thấy sai 10 phút ở đỉnh làm chu kì bán rã sai bao nhiêu.
:::

Kết quả này chắc đến đâu? Hãy nhìn các số đo ở quanh đỉnh. Ở đó đường cong bẹt đến nỗi không ai nói được nó cao nhất lúc nào với độ đúng mười phút. Mà mười phút ở đỉnh là gần bốn phút ở chu kì bán rã. Ta mới dùng một điểm trong sáu điểm, lại là một điểm kém. Các điểm kia cũng biết đôi điều.

## Khớp đến mức nào? {#sec:req-fit}

Để dùng hết các điểm, ta cần một con số nói rằng đường cong cách chúng bao xa. Với mỗi số đo, hãy lấy hiệu giữa điểm và đường cong. Hãy bình phương các hiệu, để cộng và trừ không triệt tiêu nhau. Lấy trung bình, rồi lấy căn:
$$ s = \sqrt{\frac{(y_1 - f_1)^2 + (y_2 - f_2)^2 + \dots + (y_n - f_n)^2}{n}}. $$ {#eq:req-misfit}
Ở đây $y$ là một số đo, và $f$ là giá trị của đường cong vào cùng lúc ấy. Ta gọi $s$ là *độ lệch khớp*. Đó là khoảng cách tiêu biểu giữa các điểm và đường cong.

::: example ex:req-misfit (Độ lệch khớp của 11 giờ và 55 phút)
Đường cong là @eq:req-chain chia cho giá trị của nó ở đỉnh.

| Thời gian, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Số đo | 0,23 | 0,37 | 0,63 | 0,91 | 1,00 | 0,96 |
| Đường cong | 0,214 | 0,388 | 0,642 | 0,904 | 1,000 | 0,963 |
| Hiệu | $+0{,}016$ | $-0{,}018$ | $-0{,}012$ | $+0{,}006$ | $0{,}000$ | $-0{,}003$ |

Tổng các bình phương là 0,00077. Chia cho 6 được 0,000128, và căn của số này là 0,011. *Đường cong lệch khỏi các điểm chừng 1 phần trăm độ cao của đỉnh.* Các số đo chỉ có hai chữ số sau dấu phẩy, nên bạn không thể đòi hỏi hơn nhiều.
:::

Bây giờ hãy thử các chu kì bán rã khác. Với 11 giờ cho chu kì chậm, độ lệch khớp là

| Chu kì bán rã nhanh, min | 40 | 50 | 55 | 56 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Độ lệch khớp, % của đỉnh | 7,3 | 2,6 | 1,1 | 1,1 | 1,9 | 4,8 |

Giá trị tốt nhất là 56 phút, và 54 hay 58 cũng gần tốt như thế. Toàn bộ ý tưởng của việc khớp đường cong chỉ có vậy: thay đổi các hằng số cho đến khi độ lệch khớp nhỏ hết mức. @fig:req-misfit vẽ sáu hiệu ấy cho ba lời đoán.

::: figure fig:req-misfit {fig=f1-07-misfit width=1}
Số đo trừ đường cong ở sáu thời điểm, tính bằng phần trăm của đỉnh, cho ba lời đoán về chu kì bán rã nhanh. Dải màu là độ lệch khớp, tính từ không lên và xuống. Một lời đoán kém cho các hiệu có hình dạng: lúc đầu tất cả ở một bên, về sau tất cả ở bên kia.
:::

Ta đã giữ chu kì bán rã chậm. Nếu cho cả hai chu kì thay đổi thì mỗi cặp là một điểm trên bản đồ, và độ lệch khớp là độ cao của mặt đất. @fig:req-fit-valley là tấm bản đồ ấy. Một cặp tốt nằm trong thung lũng. Và hãy xem bản đồ có gì: *hai* chỗ thấp nhất.

::: figure fig:req-fit-valley {fig=f1-07-fit-valley width=1 interactive=two-half-lives}
Trái: độ lệch khớp ứng với mỗi cặp chu kì bán rã. Ở những chỗ đậm, nó dưới 2 phần trăm của đỉnh, và trong dải nhạt, nó dưới 5 phần trăm. Ba dấu là của ba đường cong ở bên phải. Trong bản chuyển động, bạn chọn cặp rồi xem đường cong và độ lệch khớp của nó.
:::

Dải ấy còn cho thấy một điều nữa. Cả hai chỗ đậm đều kéo dài. Một chu kì bán rã chậm 400 phút hay 1000 phút, đi với bạn cặp tốt nhất của nó, chỉ lệch khỏi sáu số đo 1,5 phần trăm hoặc ít hơn, và 660 hầu như chẳng tốt hơn. Vậy nếu không có những giờ về muộn thì các điểm này không cho được hằng số chậm. Một kết quả khớp tốt cho biết các hằng số này là có thể. Hãy hỏi ngay rằng còn những hằng số nào khác cũng có thể.

## Đường cong quên thứ tự {#sec:req-swap}

Vì sao có hai chỗ thấp nhất? Bản đồ là ảnh trong gương của chính nó, và gương là đường có hai chu kì bán rã bằng nhau. Cặp 660 và 55 khớp tốt đúng bằng cặp 55 và 660. Đây không phải là chuyện ngẫu nhiên của sáu số đo.

::: derivation der:req-swap (Đổi chỗ hai hằng số)
1. *Dụng cụ thấy* $k_2[\mathrm{B}]$. Lấy $[\mathrm{B}]$ từ @eq:req-chain:
$$ k_2\,[\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1k_2}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right). $$ {#eq:req-signal}
2. *Đổi chỗ 1 và 2.* Tích $k_1k_2$ vẫn như cũ. Mẫu số đổi dấu, và dấu ngoặc cũng đổi dấu.
3. Hai lần đổi dấu triệt tiêu nhau, nên vế phải vẫn như cũ, *ở mọi thời điểm*.
:::

::: lean der:req-swap
**Một máy tính đã kiểm tra điều này.** Lean lấy hai chuỗi có cùng lượng A lúc đầu và không có B, với hai hằng số đổi chỗ cho nhau. Lean đã kiểm tra rằng hoạt độ $k_2[\mathrm{B}]$ của chuỗi này bằng hoạt độ của chuỗi kia ở mọi thời điểm về sau. Ở đây $k_2$ là hằng số của bước thứ hai, nên trong mỗi chuỗi nó là một số khác. Chứng minh bao gồm cả trường hợp hai hằng số bằng nhau. Việc mỗi bước là bậc một được đưa vào như giả thiết.
:::

Vậy trong cả hai thứ tự, hoạt độ là cùng một đường cong, giống nhau cả về hình dạng lẫn độ cao. *Lượng* B thì không. Nếu bước chậm đi trước thì chẳng lúc nào có nhiều B hơn 6,6 phần trăm lượng ban đầu. Nếu bước nhanh đi trước thì là 80 phần trăm, nhiều gấp mười hai lần. Nhưng khi có gấp mười hai lần một chất B phân rã chậm hơn mười hai lần thì mỗi phút dụng cụ vẫn đếm được chừng ấy biến đổi (@fig:req-swap).

::: figure fig:req-swap {fig=f1-07-swap width=1}
Hai thứ tự của hai chu kì bán rã 660 và 55 phút. Trái: hoạt độ, một đường cong cho cả hai. Phải: lượng B, tính bằng phần trăm của lượng ban đầu.
:::

Rutherford đã thấy điều này và viết nó ra. Ông nói rằng chỉ dựa vào việc đường cong khớp thì không thể định được hằng số nào thuộc về biến đổi thứ nhất [@rutherford1905, page 352]. Đo thêm nhiều điểm không giúp được gì, và đo tốt hơn cũng không. Hai thứ tự không phải khác nhau ít. Chúng chẳng khác nhau chút nào.

Trong hoá học, bạn cũng sẽ gặp đúng chuyện ấy. Giả sử B có màu, còn A và C thì không. Bạn đo màu theo thời gian, và nó đậm lên rồi nhạt đi. Nếu bạn biết một lượng B đã cho có màu đậm đến đâu thì độ cao phân định được hai thứ tự. Nếu bạn không biết điều đó thì bạn chỉ có hình dạng, và khi ấy hai thứ tự khớp tốt như nhau.

## Cái gì phân định {#sec:req-decide}

Nếu một thí nghiệm không trả lời được một câu hỏi thì hãy tìm thí nghiệm khác. Ở đây câu hỏi là: có phải B có chu kì bán rã ngắn không? Vậy hãy lấy riêng B ra mà theo dõi.

Cuốn sách kể người ta đã làm việc ấy ra sao [@rutherford1905, page 354]. Một sợi dây platinum có lớp bám được nung bằng dòng điện trong vài phút. Ở khoảng 1000 °C, gần như toàn bộ A đã rời khỏi dây, còn B vẫn ở đó. Từ lúc ấy, cứ khoảng một giờ thì hoạt độ của dây giảm một nửa. Vậy hằng số nhanh thuộc về B. *Bước chậm đi trước*, 11 giờ, rồi đến bước nhanh, 55 phút.

Ngày nay hai chất ấy đã có tên. A là chì-212 với chu kì bán rã 10,63 giờ, và B là bismuth-212 với 60,5 phút [@lnhb]. Đưa chúng vào công thức thì độ lệch khớp đối với sáu số đo là 1,8 phần trăm. Các số đo cũ nghiêng về 56 phút, ngắn hơn bốn hay năm phút. Chúng tôi không biết vì sao. Có một điều đáng ngờ là lúc đầu: lớp bám không đến trong một khoảnh khắc mà trong suốt mười phút, và công thức của ta không biết chuyện đó.

Bạn đã học được gì về việc khớp đường cong? Một đường cong trượt khỏi các điểm cho thấy trong mô hình có gì đó sai. Một đường cong đi qua các điểm cho thấy ít hơn bạn mong. Nó cho thấy mô hình là *có thể*. Còn đó có phải mô hình duy nhất không thì bạn phải hỏi toán học, và có khi toán học trả lời bằng một mô hình thứ hai mà không ai phân biệt được với mô hình thứ nhất.

::: check chk:meet-the-data
1. Phần về muộn của một đường cong hoạt độ cứ 8 giờ lại giảm một nửa. Đó là hằng số nào, $k_1$ hay $k_2$?
2. Khớp một chuỗi, người ta được $k_1 = 0{,}4$ và $k_2 = 0{,}05$ mỗi phút. Hãy nêu một cặp khác cũng khớp với hoạt độ tốt như thế.
3. Vì sao @eq:req-misfit bình phương các hiệu? Trung bình của chính các hiệu sẽ cho bạn biết điều gì?
4. Hai sinh viên cùng khớp sáu số đo ấy. Một người tìm được 600 và 58 phút, người kia tìm được 800 và 53 phút, cả hai đều có độ lệch khớp khoảng 1 phần trăm. Ai đúng?
5. Người ta đo đường cong của B bằng mol/L, và đã biết lượng ban đầu $[\mathrm{A}]_0$. Bây giờ có tìm được thứ tự của hai bước không? Bằng cách nào?
:::

Chương này bắt đầu với một cái cột trong bệnh viện, qua đêm lại đầy. Bây giờ bạn tính được khi nào nó đầy, và bạn biết một đường cong nói được gì về những bước nằm sau nó. Trong mục tiếp theo có một chuỗi mà bạn tự tay chơi được.
