---
title: Bước nào đi trước?
source: content/F1-mathematics-for-chemists/07-rate-equations/08-which-step-is-first.md
source_hash: fc1d2713
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần hai bảng số trong mục này, một máy tính bỏ túi và giấy kẻ ô, hoặc một bảng tính trên máy tính. Chúng tôi gõ các con số từ những trang in đã quét, rồi so chúng với ảnh của các trang ấy.

## Câu hỏi

@sec:meet-the-data đã kể cách lấy hai chu kì bán rã ra từ đường cong của một thanh đồng thau. Bây giờ bạn tự làm, và làm cẩn thận hơn. Bạn lấy chu kì bán rã chậm từ một lần đo khác, và chu kì nhanh từ cả sáu số đo cùng một lúc. Rồi bạn hỏi kết quả chắc đến đâu. Nó có hợp với 60,5 phút trong các bảng số ngày nay không? Và bạn có nói được bước nào trong hai bước đi trước không?

::: lab lab:req-active-deposit (Hai chu kì bán rã năm 1905) {kind=data data=rutherford-1905}

Đây là việc chỉ làm với các con số. Thorium, khí của nó và lớp bám đều phóng xạ, và không phần nào của thí nghiệm này được làm ở nhà.

**Một thanh đã đứng lâu trong khí** [@rutherford1905, page 302]. Cường độ dòng điện lúc đầu được gọi là 100.

| Thời gian, h | 0 | 7,9 | 11,8 | 23,4 | 29,2 | 32,6 | 49,2 | 62,1 | 71,4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cường độ dòng điện | 100 | 64 | 47,4 | 19,6 | 13,8 | 10,3 | 3,7 | 1,86 | 0,86 |

**Một thanh đã đứng mười phút trong khí** [@rutherford1905, page 353]. Hoạt độ cao nhất được gọi là 1.

| Thời gian, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Hoạt độ | 0,23 | 0,37 | 0,63 | 0,91 | 1,00 | 0,96 |

**Việc của bạn.**

1. **Chu kì bán rã chậm.** Tính $\ln$ của mỗi cường độ dòng điện trong bảng thứ nhất và vẽ theo thời gian. Các điểm có nằm trên một đường thẳng không? Lấy chu kì bán rã ra từ độ dốc. Viết nó bằng phút.
2. **Mỗi lời đoán một đường cong.** Giữ chu kì bán rã chậm. Đoán 50 min cho chu kì nhanh. Tính thời điểm của đỉnh theo @eq:req-tmax, rồi tính sáu giá trị của đường cong bằng phần của đỉnh theo @eq:req-lab-share.
3. **Ba lời đoán.** Lấy các số đo trừ đi các giá trị ấy, bình phương sáu hiệu rồi cộng lại. Gọi tổng là $Q$. Làm như thế với 57 min và với 64 min. Nếu làm theo nhóm thì mỗi người nhận một lời đoán.
4. **Điểm thấp nhất.** Ở gần điểm thấp nhất, $Q$ gần như là một parabol. Tìm điểm ấy theo @eq:req-lab-lowest. Đó là chu kì bán rã nhanh của bạn.
5. **Đổi chỗ.** Lấy 57 min cho bước thứ nhất và chu kì bán rã chậm cho bước thứ hai. Tính đường cong ở 60 min và ở đỉnh. Điều gì đã thay đổi? Tính cả $[\mathrm{B}]/[\mathrm{A}]_0$ ở đỉnh cho hai thứ tự.
6. **Đồng hồ.** Lớp bám hình thành trong mười phút. Bảng số không nói đồng hồ bắt đầu chạy lúc nào. Vậy hãy thử cả hai đầu. Giả sử nó bắt đầu chạy khi thanh được lấy ra. Khi ấy lớp bám trung bình đã được 5 phút tuổi, nên hãy viết $t + 5$ min vào chỗ của $t$ trong đường cong, rồi làm lại các bước 2 đến 4. Sau đó giả sử nó bắt đầu chạy khi thanh được đưa vào, và lấy $t - 5$ min.
7. **Kết luận của bạn.** Chu kì bán rã nhanh là bao nhiêu, và bạn chắc đến mức nào? Bước nào đi trước?

:::

## Những công thức bạn cần

Với một số đo ở thời điểm $t$, giá trị tính bằng phần của đỉnh là
$$ f(t) = \frac{\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}}{\mathrm{e}^{-k_1t_\mathrm{max}} - \mathrm{e}^{-k_2t_\mathrm{max}}}. $$ {#eq:req-lab-share}
Các thừa số đứng trước dấu ngoặc ở trên và ở dưới giống nhau, nên chúng đã giản ước.

Cho $Q_-$, $Q_0$ và $Q_+$ là các tổng ứng với những lời đoán $g - h$, $g$ và $g + h$. Ở đây $g$ là 57 min và $h$ là 7 min. Parabol đi qua ba điểm như thế có điểm thấp nhất tại
$$ g_\mathrm{best} = g - \frac{h}{2}\cdot\frac{Q_+ - Q_-}{Q_- + Q_+ - 2Q_0}. $$ {#eq:req-lab-lowest}

## So sánh

Hãy tự làm trước. Chúng tôi tìm được những con số sau.

- **Chu kì bán rã chậm.** Các logarit là 4,61; 4,16; 3,86; 2,98; 2,62; 2,33; 1,31; 0,62 và $-0{,}15$. Chúng đi xuống dọc theo một đường thẳng, và phần dư lớn nhất là 0,13. Độ dốc là $-0{,}0662$ mỗi giờ, nên chu kì bán rã là 10,5 h hay 630 min, với độ không đảm bảo 0,2 h. Cuốn sách nói khoảng 11 giờ. Bảng số ngày nay ghi 10,63 h [@lnhb].
- **Ba lời đoán:**

| Chu kì bán rã nhanh, min | 15 | 30 | 60 | 120 | 220 | 305 | $Q$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 50 | 0,232 | 0,416 | 0,677 | 0,928 | 0,997 | 0,946 | 0,0048 |
| 57 | 0,210 | 0,381 | 0,634 | 0,899 | 1,000 | 0,964 | 0,0007 |
| 64 | 0,193 | 0,353 | 0,597 | 0,870 | 0,999 | 0,978 | 0,0047 |

- **Điểm thấp nhất** ở 57,0 min (@fig:req-lab-parabola, đường cong ở giữa). Ở đó độ lệch khớp là 1,1 phần trăm của đỉnh.
- **Đổi chỗ.** Ở 60 min, đường cong là 0,634 trong cả hai thứ tự, và đỉnh ở 217 min trong cả hai. Chẳng có gì thay đổi. Nhưng ở đỉnh, B bằng 7,1 phần trăm lượng ban đầu khi bước chậm đi trước, và 79 phần trăm khi bước chậm đi sau.
- **Đồng hồ** (@fig:req-clock). Với $t + 5$ min, parabol có điểm thấp nhất ở gần 64 min, và với $t - 5$ min thì ở gần 47 min. Các điểm này nằm ở mép của ba lời đoán hoặc ở ngoài, nơi parabol chỉ còn là một phác hoạ. Với các lời đoán sát nhau hơn, bạn được 65 và 49 min.

::: figure fig:req-lab-parabola {fig=f1-07-lab-parabola width=1}
Trái: các logarit của bảng thứ nhất và đường thẳng tốt nhất. Phải: tổng $Q$ ứng với mỗi lời đoán về chu kì bán rã nhanh. Ba đường cong ứng với ba lúc bắt đầu của đồng hồ. Vạch đứng là chu kì bán rã ngày nay.
:::

**Kết quả chắc đến đâu?** Độ phân tán của sáu số đo để lại một khoảng nhất định. Với mọi giá trị từ 54 đến 59 min, độ lệch khớp ở dưới 1,5 phần trăm. Nhưng đồng hồ còn làm nhiều hơn thế. Năm phút trong thời gian làm chu kì bán rã xê dịch khoảng tám phút.

::: figure fig:req-clock {fig=f1-07-clock width=1}
Ba lúc bắt đầu của đồng hồ, và số đo đầu tiên 15 phút sau mỗi lúc ấy. Tuổi trung bình của lớp bám được tính từ vạch đứt, tức là từ giữa khoảng mười phút trong khí. Vậy tuổi ấy là $t + 5$, $t$ hoặc $t - 5$ phút, và mỗi đồng hồ có một chu kì bán rã tốt nhất của riêng nó.
:::

Việc khớp đường cong có nhận ra điều này không? Có một chút. Với chu kì bán rã tốt nhất, độ lệch khớp là 1,1 phần trăm khi giữ nguyên đồng hồ, 1,9 phần trăm với $t + 5$ min và 2,9 phần trăm với $t - 5$ min. Trong @fig:req-lab-parabola, đáy của ba đường cong nằm ở ba độ cao. Vậy đồng hồ giữ nguyên khớp tốt nhất, và đồng hồ bắt đầu sớm khớp kém nhất. Nhưng xê dịch một hay hai phút thì không hiện ra trong sáu số đo chỉ có hai chữ số sau dấu phẩy.

Vậy thanh đồng thau năm 1905 có hợp với 60,5 min không? Với đồng hồ như trong công thức, giá trị tốt nhất thấp hơn ba đến bốn phút. Bây giờ hãy cộng 2 phút vào mỗi thời điểm. Khi ấy đường cong của 60,5 min lệch khỏi các số đo 1,2 phần trăm, ít như đường cong tốt nhất. Vậy một xê dịch nhỏ *có thể* giải thích sự khác nhau, và người ta dễ muốn dừng ở đây.

Nhưng cuốn sách lại gợi ý chiều ngược lại. Trong hình của nó, trục thời gian bắt đầu từ lúc thanh ở trong khí. Lời văn nói rằng sau khi lấy thanh ra, hoạt độ tăng lên gấp năm lần giá trị ban đầu [@rutherford1905, pages 304 and 305], và một phần năm thì không xa số đo đầu tiên, 0,23. Vậy có lẽ số đo này được lấy chỉ năm phút sau khi thanh ra ngoài. Đó là đồng hồ với $t - 5$ min. Nó kéo chu kì bán rã ra xa 60,5 min hơn nữa, và nó khớp kém nhất. Hai gợi ý không hợp nhau, và chúng tôi không biết vì sao có sự khác nhau ấy. Sáu số đo cho bạn điều này: khoảng một giờ, và đồng hồ để lại độ không đảm bảo gần mười phút.

**Bước nào đi trước?** Hai bảng số không nói được, dù bạn khớp bao lâu đi nữa. Sợi dây nung nóng ở @sec:req-decide thì nói được. Phần còn lại trên dây cứ khoảng một giờ lại giảm một nửa, nên chu kì bán rã nhanh thuộc về B, và bước chậm đi trước.

## Thay đổi một điều

- Bỏ số đo ở 15 phút rồi tìm lại điểm thấp nhất. Số đo này có quan trọng không?
- Lấy 660 min cho chu kì bán rã chậm chứ không phải 630. Chu kì nhanh xê dịch bao nhiêu?
- Khớp lại bảng thứ nhất khi bỏ số đo cuối cùng. Rồi khớp lại khi bỏ số đo đầu tiên. Trong hai số đo ấy, số nào ảnh hưởng nhiều hơn?
