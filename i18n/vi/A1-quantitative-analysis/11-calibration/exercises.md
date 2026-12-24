---
title: Bài tập
source: content/A1-quantitative-analysis/11-calibration/exercises.md
source_hash: a05c8626
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên, và hai sao cần hai ý. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có một gợi ý ở phần lời giải. Một cái máy tính bỏ túi là đủ cho tất cả, và với vài bài thì một bảng tính đỡ cho bạn nửa giờ. Các con số do chúng tôi đặt ra, nếu không nói gì khác.

## Những bước đầu tiên

::: exercise exr:cal-read-one {level=1 kind=computation}
Một lần hiệu chuẩn cho $A = 0{,}0020 + 0{,}0480\,c$, với $c$ tính bằng mg/L, từ các mẫu chuẩn từ 0 đến 10 mg/L. Một thức uống được pha loãng mười lần rồi cho $A = 0{,}314$.

(a) Trong thức uống có bao nhiêu chất màu?

(b) Khi chưa pha loãng, máy cho 1,9. Vì sao không ai dùng số chỉ này?

(c) Một người bạn quên con số 0,0020. Kết quả của người ấy sai bao nhiêu phần trăm? Và nếu $A$ là 0,014 thì sai bao nhiêu phần trăm?
:::

::: exercise exr:cal-ten-blanks {level=1 kind=computation}
Mười số chỉ của một mẫu trắng, tính bằng phần nghìn: 2,1; 3,5; 0,9; 2,8; 1,4; 3,1; 1,7; 4,0; 2,2; 1,3. Độ dốc của đường thẳng là 0,025 L/mg.

(a) Tìm trung bình và độ phân tán của mẫu trắng.

(b) Tìm giới hạn phát hiện với hệ số ba, và nồng độ nhỏ nhất mà phòng thí nghiệm này nên cho một con số.

(c) Trung bình của mẫu trắng không bằng 0. Điều đó có làm giới hạn xấu đi không?
:::

::: exercise exr:cal-name-the-pattern {level=1 kind=data}
Bốn lần hiệu chuẩn có cùng các mẫu chuẩn. Bảng cho phần còn lại của mỗi điểm sau khi bỏ đường tốt nhất ra, tính bằng phần nghìn.

| $c$, mg/L | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --: | --: | --: | --: | --: | --: |
| A | $-4{,}2$ | 0,6 | 3,9 | 2,8 | 1,3 | $-4{,}4$ |
| B | 0,2 | $-0{,}4$ | 0,6 | $-3{,}8$ | 6,4 | $-3{,}0$ |
| C | $-0{,}7$ | 0,9 | 0,5 | $-1{,}2$ | 0,8 | $-0{,}3$ |
| D | $-2{,}3$ | 3,4 | 1,1 | $-5{,}1$ | 4,6 | $-1{,}7$ |

Các cốc của D được đo theo thứ tự 6, 0, 10, 4, 2, 8.

(a) Bộ nào là hình cung, bộ nào là cái phễu, và bộ nào không có kiểu gì?

(b) D bị làm sao? Hãy vẽ phần còn lại theo thứ tự đo.

(c) Bạn làm gì trong mỗi trường hợp?
:::

::: exercise exr:cal-two-laboratories {level=1 kind=data}
Hai phòng thí nghiệm đo cùng một chất màu với cùng một độ dốc, 0,050 L/mg. Mẫu trắng của phòng thứ nhất phân tán với 0,0012, và mẫu trắng của phòng thứ hai với 0,0030. Một mẫu được gửi đến cả hai. Phòng thứ nhất viết "tìm thấy 0,10 mg/L, không cho con số". Phòng thứ hai viết "dưới 0,18 mg/L".

(a) Tính cả hai giới hạn phát hiện với hệ số ba.

(b) Hai bản báo cáo có mâu thuẫn nhau không?

(c) Khách hàng hỏi: "Bên nào đúng?" Hãy trả lời trong hai câu.
:::

## Hai ý cùng một lúc

::: exercise exr:cal-iron-in-wine {level=2 kind=data}
Người ta đo sắt trong một loại rượu vang trắng bằng màu đỏ mà nó cho với một thuốc thử. Bốn bình nhận cùng một thể tích rượu vang và những lượng thêm 0, 1, 2 và 3 mg/L sắt. Tất cả được làm đầy đến cùng một thể tích. @fig:cal-problem-additions cho thấy các số chỉ: 0,152; 0,213; 0,270 và 0,333.

(a) Tìm đường tốt nhất và lượng sắt trong bình.

(b) Mỗi bình có 20 mL rượu vang trong 50 mL. Trong rượu vang có bao nhiêu sắt?

(c) Tìm thanh của kết quả trong bình.

(d) Một bình không có thuốc thử cho 0,012, vì rượu vang có màu của riêng nó. Bạn làm gì với con số này?
:::

::: figure fig:cal-problem-additions {fig=a1-11-problem-additions width=1}
Dùng cho @exr:cal-iron-in-wine. Bốn bình với cùng một loại rượu vang và ngày càng nhiều sắt.
:::

::: exercise exr:cal-find-the-lie {level=2 kind=data}
@fig:cal-problem-lie là một trang của một bản báo cáo. Các mẫu chuẩn cho các số chỉ trong bảng, và bản báo cáo kẻ một đường thẳng qua số 0, "vì không có chất màu thì không có tín hiệu". Một câu trong bản báo cáo là sai.

(a) Tính đường thẳng tốt nhất được tự do chọn hằng số của nó.

(b) Hai mẫu cho 0,060 và 0,440. Theo bản báo cáo thì chúng có bao nhiêu, và theo đường tự do thì bao nhiêu?

(c) Câu nào của bản báo cáo là sai? Mẫu trắng nói gì về câu ấy?

(d) Bản báo cáo tự bênh vực bằng $r^2 = 0{,}995$. Bạn trả lời thế nào?
:::

::: figure fig:cal-problem-lie {fig=a1-11-problem-lie-eleven width=1}
Dùng cho @exr:cal-find-the-lie. Một trang của một bản báo cáo. Một trong bốn câu được cố ý viết sai.
:::

::: exercise exr:cal-friend-with-you {level=2 kind=computation}
Một bình có 5,0 mg/L một loại thuốc và 5,0 mg/L một chất thứ hai cho hai tín hiệu 0,310 và 0,620. Một mẫu máu nhận 5,0 mg/L chất thứ hai rồi đi qua một quá trình chuẩn bị dài, ba lần.

| Lượt | tín hiệu của thuốc | tín hiệu của chất thứ hai |
| --- | --: | --: |
| 1 | 0,247 | 0,589 |
| 2 | 0,209 | 0,496 |
| 3 | 0,155 | 0,372 |

(a) Tính nồng độ trong mỗi lượt chỉ từ tín hiệu của thuốc.

(b) Tính nó từ tỉ số.

(c) Trong mỗi lượt, tỉ phần nào của mẫu đã bị mất?

(d) Trong lượt thứ tư, có người quên chất thứ hai và cho nó vào sau khi chuẩn bị xong. Bây giờ tỉ số nhìn thấy những mất mát nào?
:::

::: exercise exr:cal-molecules-to-tilt {level=2 kind=context views=true}
Trong một thứ nước quả, một phần ba số phân tử chất màu bị một bạn cặp giữ, và một phân tử bị giữ thì không cho tín hiệu. Trong nước, chất màu cho tín hiệu 0,060 với mỗi mg/L.

(a) Vẽ một hộp nhỏ đựng nước có 6 phân tử chất màu, và một hộp nước quả có 6. Rồi vẽ cả hai với 12.

(b) Cho biết tín hiệu ở 0, 1, 2 và 3 mg/L trong nước và trong nước quả, và vẽ cả hai đường thẳng.

(c) Một cốc của mỗi thứ, đặt cạnh nhau, trông thế nào?

(d) Bây giờ có người thêm nhiều chất màu đến mức bạn cặp dùng hết. Vẽ các phân tử, và vẽ đường của nước quả đi tiếp thế nào. Có bao giờ nó gặp đường của nước không?
:::

::: exercise exr:cal-ends-or-spread {level=2 kind=context views=true}
Bạn được đo sáu cốc từ 0 đến 10 mg/L. Kế hoạch E lấy 0, 0, 0, 10, 10, 10. Kế hoạch S lấy 0, 2, 4, 6, 8, 10.

(a) Tính $S_{cc}$ cho cả hai, và độ không đảm bảo đo của độ dốc, $s/\sqrt{S_{cc}}$, với $s = 0{,}0012$. Kế hoạch nào tốt hơn?

(b) Thật ra, trong các cốc đậm có những cặp phân tử chất màu dính vào nhau, và một cặp lấy ít ánh sáng hơn hai phân tử đơn lẻ. Vẽ các phân tử trong những cốc có 0, 5 và 10 mg/L. Bạn thấy gì khi nhìn vào các cốc?

(c) Tín hiệu thật là $A = 0{,}0525\,c - 0{,}00025\,c^2$. Mỗi kế hoạch cho thấy gì? Ở 5 mg/L, đường thẳng của kế hoạch E cách sự thật bao xa, so với $s$?

(d) Khi nào thì dù vậy bạn vẫn chọn kế hoạch E?
:::

::: exercise exr:cal-good-enough {level=2 kind=context}
Một hồ bơi được phép có nhiều nhất 0,10 mg/L một chất nào đó. Phòng thí nghiệm có giới hạn phát hiện 0,08 mg/L với hệ số ba. Số chỉ của nước là 0,06.

(a) Bản báo cáo nói gì?

(b) Chủ hồ viết lên cửa: "Nước của chúng tôi không có chất này." Ông có được viết thế không? Hãy cho ông một câu tốt hơn.

(c) Một hồ có đúng 0,10 mg/L được thử một lần. Trong 100 trường hợp thì bao nhiêu trường hợp có số chỉ dưới 0,08? Hãy dùng độ phân tán $s_0/B$ ứng với giới hạn ấy. Với một ngọn đồi, 23 phần trăm số chỉ nằm thấp hơn chỗ giữa quá 0,75 lần bề rộng.

(d) Với câu hỏi này, giới hạn của một phương pháp nên thấp đến đâu? Hãy cho một quy tắc kèm lí do.
:::

## Cho một buổi tối dài

::: exercise exr:cal-volume-grows {level=3 kind=derivation}
Có người cho 50 mL một mẫu có $c_0 = 2{,}0$ mg/L vào một cốc rồi đo. Rồi anh thêm 1 mL một dung dịch chuẩn có 100 mg/L, khuấy và đo lại, tất cả bốn lần. Anh không bao giờ làm đầy đến cùng một thể tích. Độ dốc là $k = 0{,}040$ L/mg.

(a) Hãy chứng tỏ rằng sau khi thêm một thể tích $v$ dung dịch chuẩn thì tín hiệu là
$$ S = k\,\frac{c_0 V_0 + c_\mathrm{s} v}{V_0 + v} , $$
với $V_0$ là thể tích của mẫu và $c_\mathrm{s}$ là nồng độ của dung dịch chuẩn.

(b) Tính năm tín hiệu. Anh lấy 2, 4, 6 và 8 mg/L làm các lượng thêm và kẻ một đường thẳng. Anh tìm được bao nhiêu?

(c) Tìm một đại lượng mà bạn tính được từ $S$ và nằm chính xác trên một đường thẳng theo $v$. Đường thẳng này gặp trục ở đâu?

(d) Làm điều đó với năm con số.
:::

::: exercise exr:cal-best-place {level=3 kind=derivation}
@eq:cal-read-back cho thanh $u(c)$ của một kết quả.

(a) Hãy chứng tỏ rằng $u(c)$ nhỏ nhất tại $c = \bar{c}$.

(b) Hãy chứng tỏ rằng thanh tính bằng phần trăm của kết quả, $u(c)/c$, nhỏ nhất tại
$$ c = \bar{c} + \frac{S_{cc}}{\bar{c}}\left(\frac{1}{M} + \frac{1}{N}\right) . $$

(c) Tính chỗ này cho ví dụ của chương, với $\bar{c} = 5$, $S_{cc} = 70$ và $N = 6$, khi đo một lần, khi đo ba lần, và khi đo nhiều đến mức $1/M$ bằng 0.

(d) Hai trong ba chỗ nằm quá cốc cuối cùng. Điều đó có nghĩa gì cho công việc của bạn, và nó không có nghĩa gì?
:::

::: exercise exr:cal-molecules-at-the-limit {level=3 kind=estimation}
Một phòng thí nghiệm giỏi tìm ra 1 ng/L của một chất trong nước. Một giọt có 0,05 mL.

(a) Trong một giọt có 1 ng/L thì có bao nhiêu phân tử của một phẩm màu xanh lam có khối lượng mol 793 g/mol? Nếu là chì, với 207 g/mol, thì có bao nhiêu nguyên tử?

(b) Ở nồng độ nào thì trung bình mỗi giọt có một phân tử chất màu?

(c) "Không tìm thấy chất ấy, vậy trong cốc không có lấy một phân tử." Hãy trả lời bằng con số ở (a).
:::

::: exercise exr:cal-funnel {level=3 kind=data}
Một phương pháp có cùng một sai số tính theo phần trăm ở mỗi nồng độ. @fig:cal-problem-funnel cho thấy các mẫu chuẩn của nó:

| $c$, mg/L | 1 | 2 | 5 | 10 | 20 | 50 |
| --- | --: | --: | --: | --: | --: | --: |
| $A$ | 0,0101 | 0,0197 | 0,0506 | 0,0990 | 0,2030 | 0,4900 |

(a) Tìm đường tốt nhất khi các điểm có phiếu bằng nhau. Một mẫu cho 0,0150. Nó có bao nhiêu?

(b) Bây giờ cho mỗi điểm trọng số $w = 1/c^2$. Tính $\bar{c}_w = \sum w c / \sum w$ và $\bar{A}_w = \sum w A / \sum w$, rồi
$$ B = \frac{\sum w\,(c - \bar{c}_w)(A - \bar{A}_w)}{\sum w\,(c - \bar{c}_w)^2} , \qquad A_0 = \bar{A}_w - B\,\bar{c}_w . $$
Bây giờ mẫu có bao nhiêu?

(c) Tính $A/c$ cho mỗi mẫu chuẩn. Bạn tin kết quả nào trong hai kết quả, và vì sao?

(d) Với một mẫu có $A = 0{,}400$ thì lựa chọn này có quan trọng không?
:::

::: figure fig:cal-problem-funnel {fig=a1-11-problem-funnel width=1}
Dùng cho @exr:cal-funnel. Bên trái là sáu mẫu chuẩn. Bên phải là phần còn lại của chúng sau khi bỏ ra đường thẳng có phiếu bằng nhau. Điểm ở tận cùng bên phải đã kéo đường thẳng về phía nó.
:::

::: exercise exr:cal-plan-lead {level=3 kind=context}
Đây là một kế hoạch trên giấy. Một bảo tàng có tám chai rượu vang cũ và hỏi trong đó có chì không, và có bao nhiêu. Phòng thí nghiệm có một cái máy cho tín hiệu với chì. Mẫu trắng của nó phân tán 0,0004, và độ dốc của nó trong nước là 0,020 L/µg. Các muối và đường trong rượu vang làm độ dốc giảm, và không ai biết giảm bao nhiêu. Bảo tàng cho 20 mL từ mỗi chai và không hơn. Mỗi lần đo cần 2 mL.

(a) Trong nước, máy xuống được thấp đến đâu? Còn trong một loại rượu vang làm độ dốc còn một nửa?

(b) Lập kế hoạch công việc cho một chai. Bạn làm những cốc nào, bạn đo chúng theo thứ tự nào, và mỗi cốc để làm gì? Hãy đếm các mililít.

(c) Bạn tiết kiệm số cốc bằng cách nào nếu hoá ra cả tám loại rượu vang có cùng một độ dốc?

(d) Viết câu báo cáo cho một chai mà trong đó không tìm thấy gì.
:::
