---
title: Cái giá của việc vứt đi
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/05-the-price-of-throwing-away.md
source_hash: f0096ff7
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba thể tích chuẩn độ: 24,31; 24,12 và 24,14 mL. Hai số hợp nhau đến 0,02 mL, còn số đầu nằm cách chúng 0,18 mL. "Số đầu là làm nhầm", bạn học sinh nói, rồi báo cáo 24,13. Phần lớn chúng ta đã từng làm vậy. Số nằm xa trông có vẻ sai vì hai số kia trông có vẻ đúng. Nhưng chúng trông đúng, hay chúng chỉ trông giống nhau?

## Đếm bằng một con xúc xắc {#sec:odd-count-it}

Ta có thể tìm ra câu trả lời mà không cần phòng thí nghiệm, vì ta làm được những số đọc mà ta biết giá trị thật. Hãy gieo một con xúc xắc. Mặt một hoặc hai nghĩa là số đọc thấp hơn 1, ba hoặc bốn là đúng, năm hoặc sáu là cao hơn 1. Vậy mỗi số đọc là $-1$, 0 hoặc $+1$, với khả năng như nhau, và giá trị thật là 0.

Ba lần gieo làm thành một bộ. Có $3 \times 3 \times 3 = 27$ bộ khác nhau, khả năng đều như nhau, và @fig:odd-coins-best-two vẽ tất cả. Với mỗi bộ, ta tính hai đáp số: trung bình của cả ba, và trung bình của hai số nằm gần nhau nhất.

::: figure fig:odd-coins-best-two {fig=f3-10-coins-best-two width=1}
Cả 27 bộ gồm ba số đọc có thể là $-1$, 0 hoặc $+1$. Trên: trung bình của cả ba. Dưới: trung bình của hai số nằm gần nhau nhất. Mỗi chấm là một bộ, và giá trị thật ở 0. Trong sáu bộ có $-1$, 0 và 1, hai khoảng cách bằng nhau, và chọn cách nào cũng lệch giá trị thật nửa bước. Ở đây một nửa số bộ ấy lấy cặp dưới và một nửa lấy cặp trên.
:::

::: example ex:odd-best-two (Cả ba, hay hai số tốt nhất)
Đáp số nào nằm gần giá trị thật hơn?

**Cả ba.** Một số đọc có bình phương trung bình là $\frac{1}{3}(1 + 0 + 1) = \frac{2}{3}$. Trung bình của ba số có một phần ba chừng ấy, $\frac{2}{9} = 0{,}22$.

**Hai số tốt nhất.** Hãy đếm 27 bộ. Trong 3 bộ, cả ba số bằng nhau: đáp số là $-1$, 0 hoặc 1, và các bình phương cộng lại được 2. Trong 18 bộ, hai số bằng nhau và một số khác. Cặp bằng nhau là đáp số, và nó là $-1$ trong 6 bộ, 0 trong 6 bộ và 1 trong 6 bộ. Phần này thêm 12. Sáu bộ cuối có $-1$, 0 và 1, đáp số lệch nửa bước, và các bình phương cộng lại được $6 \times \frac{1}{4} = 1{,}5$. Tất cả là 15,5, và bình phương trung bình là $15{,}5/27 = 0{,}57$.

**So sánh các căn.** Một số đọc: $\sqrt{0{,}667} = 0{,}82$. Trung bình của cả ba: $\sqrt{0{,}222} = 0{,}47$. Hai số tốt nhất: $\sqrt{0{,}574} = 0{,}76$. Vậy "hai số tốt nhất" gần như tệ bằng một số đọc duy nhất.
:::

Chuyện gì đã sai? Hãy nhìn bộ 1, 1, $-1$. Cặp số nói 1, còn số lẻ loi nói $-1$. Cặp số hợp nhau, và cả hai cùng sai về một hướng. Số đọc thứ ba đáng lẽ kéo đáp số trở lại, mà nó đã bị đuổi đi.

## Cũng việc ấy với hình chuông {#sec:odd-best-of-bell}

Độ phân tán của một phương pháp giống hình chuông hơn là giống con xúc xắc. Vậy chúng tôi cho máy tính bốc một triệu bộ ba số từ một hình chuông có độ phân tán 1. Trung bình của cả ba phân tán 0,58, đúng như phải thế, $1/\sqrt{3}$. Trung bình của hai số gần nhau nhất phân tán 0,80. Ngay cả hai số đọc lấy mà không nhìn, ví dụ luôn lấy hai số đầu, cũng tốt hơn, với $1/\sqrt{2} = 0{,}71$. Trong @fig:odd-price, ba cách đứng cạnh nhau.

::: figure fig:odd-price {fig=f3-10-price width=0.8}
Đáp số phân tán quanh giá trị thật bao xa, nếu một số đọc phân tán 1. Hai số tốt nhất còn tệ hơn hai số bất kì.
:::

Vì sao hai số gần nhau nhất lại tệ hơn một cặp lấy mà không nhìn? Để chọn cặp, bạn nhìn số đọc thứ ba và dùng nó để chống lại chính nó. Nếu ngẫu nhiên hai số cao và một số thấp, bạn giữ hai số cao. Trong 78 trên 100 bộ, giá trị thật nằm về phía của số đọc mà bạn đã vứt đi, tính từ cặp số. @fig:odd-best-two-of-three có hai mươi bộ cho bạn xem.

::: figure fig:odd-best-two-of-three {fig=f3-10-best-two-of-three width=1 interactive=best-two-of-three}
Hai mươi bộ mô phỏng, mỗi bộ ba số đọc, giá trị thật ở giữa. Vòng tròn rỗng là số đọc sẽ bị gạch bỏ. Thanh đứng chỉ trung bình của hai số gần nhau nhất, và tam giác nhỏ chỉ trung bình của cả ba.
:::

Mất mát ấy chưa phải là phần tệ nhất. Cặp số còn trông rất đẹp. Hãy tính $s$ từ hai số bạn giữ lại, trong nhiều bộ, rồi lấy căn của trung bình của $s^2$. Bạn được 0,42, trong khi sự thật là 1 (@fig:odd-looks-better). Cũng vậy, độ không đảm bảo của trung bình tính ra là $0{,}42/\sqrt{2} = 0{,}29$, mà đáp số phân tán 0,80. Vậy bạn báo cáo một giá trị tệ hơn mức có thể đạt được, kèm một độ không đảm bảo nhỏ hơn thật rất nhiều, và không ai thấy được điều đó từ báo cáo của bạn.

::: figure fig:odd-looks-better {fig=f3-10-looks-better width=1}
Bản báo cáo nói gì và sự thật là gì, với hai số gần nhau nhất trong ba số đọc. Độ phân tán của một số đọc là 1.
:::

Julius Lieblein đã tính ra tất cả những điều này vào năm 1952 ở cục tiêu chuẩn quốc gia Hoa Kỳ. William Youden, người bạn đã biết từ thanh hợp kim magnesium, là người khiến ông chú ý đến chuyện này. Các số của ông cho hình chuông là 0,80 với hai số gần nhau nhất, 0,58 với cả ba, và 0,71 với một cặp thật sự [@lieblein1952, Table 1b]. Ông cũng nghĩ đến trường học. Nếu điểm số tuỳ vào việc hai kết quả hợp nhau đến đâu, một học sinh có thể bị cám dỗ lặng lẽ làm lần phân tích thứ ba, báo cáo hai kết quả tốt nhất và "omit to mention the remaining one" (không nhắc đến kết quả còn lại) [@lieblein1952, page 255].

## Còn nếu có một lần nhầm thật? {#sec:odd-if-it-was-wrong}

Đến đây mọi số đọc đều tốt. Trong phòng thí nghiệm thật, thỉnh thoảng một cái bình bị đổ đầy sai. Khi đó cặp số có thắng không?

Giả sử cứ 20 lần làm thì có một lần gặp chuyện, và số đọc bị dời đi năm lần độ phân tán, lên hoặc xuống. Chúng tôi cho máy tính bốc cả những bộ như thế:

| đáp số từ ba số đọc | mọi số đều tốt | 1 trên 20 lần làm bị hỏng |
| --- | --- | --- |
| trung bình của cả ba | 0,58 | 0,87 |
| trung bình của hai số gần nhau nhất | 0,80 | 0,88 |
| trung vị | 0,67 | 0,77 |

Trung bình của cả ba tệ đi nhiều, đúng như bạn chờ đợi, và bây giờ nó tệ bằng hai số gần nhau nhất. Nếu những lần hỏng còn lệch nhiều hơn thì hai số gần nhau nhất tốt hơn trung bình. Nhưng hãy nhìn dòng cuối. Trung vị không phải là tốt nhất khi mọi thứ đều ổn, và nó là tốt nhất trong ba cách khi thỉnh thoảng có chuyện hỏng. Nó không đòi bạn phải quyết định gì. Nếu bạn nghi ngờ một trong ba số đọc mà không có thời gian cho số thứ tư, hãy báo cáo số đứng giữa, và nói rõ như vậy (@fig:odd-three-answers).

::: figure fig:odd-three-answers {fig=f3-10-three-answers width=0.9}
Ba đáp số từ ba số đọc, theo mô phỏng, và chúng phân tán quanh giá trị thật bao xa. Trái: mọi số đọc đều tốt. Phải: 1 trên 20 lần làm bị lệch năm lần độ phân tán. Thấp là tốt.
:::

Tốt hơn tất cả những cách này là số đọc thứ tư và thứ năm. Hai quy tắc giữ cho chúng trung thực. Hãy quyết định đọc bao nhiêu số trước khi nhìn, và dùng tất cả.

::: pitfall pit:odd-until-two-agree (Cho đến khi hai số hợp nhau)
"Hãy chuẩn độ cho đến khi hai kết quả hợp nhau trong 0,1 mL, rồi báo cáo trung bình của chúng." Nhiều người trong chúng ta đã học như thế. Nếu một lần chuẩn độ phân tán 0,1 mL thì quy tắc này dừng sau trung bình 2,6 lần, và đáp số của nó phân tán 0,078 mL. Trung bình của mọi lần chuẩn độ bạn đã làm trên đường đi phân tán 0,064 mL. Quy tắc này tốt để nhận ra rằng bạn làm chưa khéo. Dùng làm quy tắc cho kết quả thì nó vứt đi những số đọc mà bạn đã trả giá rồi.
:::

::: check chk:the-price-of-throwing-away
1. Một bộ từ con xúc xắc là $-1$, 1, 1. Hãy cho cả hai đáp số. Số nào gần giá trị thật hơn?
2. Có bộ nào từ con xúc xắc mà hai số tốt nhất cho đáp số tốt hơn cả ba không? Hãy tìm một bộ.
3. Một học sinh luôn bỏ số cuối trong ba lần chuẩn độ, không cần nhìn nó. Làm thế tốt hơn hay tệ hơn là bỏ số lẻ loi?
4. Trong một báo cáo bạn đọc: "Hai thể tích chuẩn độ phù hợp nhau, 24,12 và 24,14 mL." Bạn hỏi gì?
:::

Bây giờ giả sử bạn đã làm đúng mọi việc. Bạn đã tìm nguyên nhân, đã thử, và biết cái giá phải trả. Quyết định thì vẫn là quyết định, và người đọc báo cáo của bạn có quyền nhìn thấy nó.
