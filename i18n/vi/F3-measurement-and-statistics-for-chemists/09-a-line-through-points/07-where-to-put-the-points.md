---
title: Đặt các điểm ở đâu
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/07-where-to-put-the-points.md
source_hash: 1dfe4c87
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ống tiêm nhựa có vạch từ 1 đến 10 mL. Bạn hút nước đến một vạch, bơm nước vào chiếc cốc đặt trên cân, rồi đọc khối lượng. Khối lượng theo vạch là một đường thẳng, và độ dốc của nó cho biết các vạch đúng đến đâu. Từ những số đọc đầu tiên, bạn biết rằng một khối lượng có độ phân tán 0,058 g. Bạn có thời gian cho mười lần bơm. Bạn chọn những vạch nào?

Đây là câu hỏi bạn đã trả lời ở phần *Dự đoán*. Hãy xem lại điều bạn đã viết.

## Mười số đọc, bốn kế hoạch {#sec:fit-four-plans}

Muốn biết, bạn không cần đo. Công thức $u_B = u/\sqrt{S_{xx}}$ chỉ có độ phân tán và các chỗ đặt điểm. Vậy bạn tính được nó trước khi giọt đầu tiên rơi (@fig:fit-where-to-put-ten).

::: figure fig:fit-where-to-put-ten {fig=f3-09-where-to-put-ten width=1}
Bốn kế hoạch cho mười lần bơm, mỗi lần tốt đến 0,058 g. Các thanh cho thấy độ không đảm bảo của độ dốc mà mỗi kế hoạch sẽ cho. Tính bằng @eq:fit-slope-error.
:::

::: example ex:fit-where (Rải đều hay dồn về hai đầu?)
**Rải đều.** Mỗi vạch từ 1 đến 10 một lần bơm. Trung bình là 5,5, và các bình phương khoảng cách là $2(0{,}5^2 + 1{,}5^2 + 2{,}5^2 + 3{,}5^2 + 4{,}5^2) = 82{,}5$ mL². Vậy $u_B = 0{,}058/\sqrt{82{,}5} = 0{,}0064$ g/mL.

**Mỗi đầu một nửa.** Năm lần bơm ở 1 mL và năm lần ở 10 mL. Lần nào cũng cách trung bình 4,5, nên $S_{xx} = 10 \times 4{,}5^2 = 202{,}5$ mL² và $u_B = 0{,}058/\sqrt{202{,}5} = 0{,}0041$ g/mL.

Hai đầu thắng với hệ số $\sqrt{202{,}5/82{,}5} = 1{,}57$. Muốn có được điều này từ kế hoạch thứ nhất, bạn phải bơm khoảng 25 lần thay cho 10, vì $u_B$ chỉ giảm theo căn của số lần.
:::

Và kế hoạch tồi nhất lại là kế hoạch dễ chịu nhất, với mọi điểm ở giữa khoảng. Cùng một công sức, nó cho một độ dốc kém hơn kế hoạch thứ nhất hơn hai lần.

Vậy hai đầu là chỗ tốt nhất cho độ dốc. Câu hỏi đã xong chưa?

## Hai đầu giấu đi điều gì {#sec:fit-ends-hide}

Câu hỏi ở phần *Dự đoán* có một điều kiện: *bạn chắc rằng đó là một đường thẳng*. Làm sao bạn biết? Với năm điểm ở 1 mL và năm điểm ở 10 mL, đường thẳng tốt nhất đi qua hai trung bình, dù ở giữa có gì đi nữa. Các phần dư cho thấy độ phân tán ở hai đầu và không cho thấy gì khác. @fig:fit-ends-hide-a-curve có một đường cong mà không ai nhìn ra được.

::: figure fig:fit-ends-hide-a-curve {fig=f3-09-ends-hide-a-curve width=1}
Năm số đọc ở $x = 10$ và năm số đọc ở $x = 20$, do chúng tôi đặt ra. Chúng đến từ đường cong $y = x^2$, đường nét gạch ở bên phải. Ở giữa, đường thẳng sai 25.
:::

Kế hoạch thứ ba ở @fig:fit-where-to-put-ten là một lối thoát. Hãy đặt bốn điểm ở mỗi đầu và hai điểm ở giữa. Độ dốc mất ít thôi: 0,0046 thay cho 0,0041. Với giá ấy, bạn có một phép thử. Nếu là đường thẳng thật thì trung bình của hai điểm ở giữa phải nằm trên nó.

Phép thử này tốt đến đâu? Trung bình của hai số đọc được biết đến $0{,}058/\sqrt{2} = 0{,}041$ g, và đường thẳng từ tám điểm kia được biết ở giữa đến $0{,}058/\sqrt{8} = 0{,}021$ g. Gộp lại là 0,046 g. Một chỗ cong 0,1 g sẽ lộ ra, còn một chỗ cong 0,03 g thì không (@fig:fit-two-in-the-middle).

::: figure fig:fit-two-in-the-middle {fig=f3-09-two-in-the-middle width=1}
Khối lượng trừ đi đường thẳng qua hai đầu, cho hai chỗ cong do chúng tôi đặt ra, vẽ không có độ phân tán. Dải vươn 0,046 g về mỗi phía, đó là độ không đảm bảo của phép thử ở giữa. Một trung bình nằm trong dải không chống lại đường thẳng.
:::

Kế hoạch nào đúng là tuỳ điều bạn đã biết.

- Bạn không biết gì về dạng đường: hãy rải đều các điểm, và xem các phần dư.
- Bạn chờ đợi một đường thẳng nhưng chưa thử: phần lớn các điểm ở hai đầu, vài điểm ở giữa.
- Nhiều người khác đã thử đường thẳng trong khoảng của bạn: hãy dồn về hai đầu.

Trong mọi trường hợp, hãy đo các điểm theo thứ tự xáo trộn, không từ nhỏ đến lớn. Khi ấy một sự trôi chậm trở thành phân tán và không giả làm độ dốc được (@sec:the-order-of-the-work).

Còn chính cái khoảng thì sao? Hãy lấy rộng hết mức có thể, nhưng ở lại nơi đường thẳng còn đúng và nơi mẫu chưa biết của bạn sẽ nằm. Một phép hiệu chuẩn từ 0 đến 100 thì không tốt cho một mẫu chưa biết ở 2.

## Những lá phiếu không bằng nhau {#sec:fit-unequal-votes}

Còn một chuyện chưa xong từ chiếc đồng hồ. Các thời gian dài của nó phân tán nhiều hơn các thời gian ngắn. Hai lần làm với lượng nhỏ nhất cách nhau 5 s, và với lượng lớn nhất là 33 s. Nhưng bình phương tối thiểu cho mỗi điểm tiếng nói như nhau, và điểm cuối đứng xa ngoài đầu đòn bẩy. Điểm kém chắc nhất lại có lá phiếu lớn nhất.

Cách chữa là đo mỗi phần dư bằng độ không đảm bảo $u_i$ của chính nó. Một phần dư 10 s là nhiều đối với một điểm tốt đến 5 s, và là ít đối với một điểm tốt đến 30 s. Vậy ta chia mỗi phần dư cho $u_i$ của điểm ấy, rồi mới bình phương và cộng lại:
$$ \sum \left(\frac{d_i}{u_i}\right)^2 = \sum w_i\,d_i^2, \qquad w_i = \frac{1}{u_i^2}. $$ {#eq:fit-weights}
Con số $w_i$ là [trọng số]{.idx} của điểm. Đường thẳng có tổng nhỏ nhất là đường thẳng tốt nhất có trọng số. Một điểm có độ không đảm bảo lớn gấp ba thì có trọng số bằng một phần chín. @fig:fit-unequal-votes cho thấy điều này làm gì.

::: figure fig:fit-unequal-votes {fig=f3-09-unequal-votes width=1 interactive=unequal-votes}
Năm điểm của đồng hồ. Trái: mọi điểm có cùng thanh sai số, 10 s về mỗi phía. Phải: thanh cuối dài gấp ba, nên điểm ấy có một phần chín trọng số, và đường thẳng đi theo bốn điểm kia. Nét gạch: đường thẳng của đồ thị trái. Độ dài các thanh được chọn cho hình này.
:::

Không phải dẫn ra điều gì mới. Trong mỗi tổng của @der:fit-line, điểm nào cũng mang theo $w_i$ của mình: trung bình của các $x$ trở thành $\sum w_i x_i/\sum w_i$, và cũng thế với $\bar{y}$, $S_{xx}$ và $S_{xy}$. Nếu mọi trọng số bằng nhau thì chúng triệt tiêu, và bạn có lại đường thẳng cũ.

Trọng số nào đúng cho đồng hồ? Các cặp lần làm gợi ý rằng một thời gian phân tán theo một phần cố định của chính nó: chênh lệch của hai lần làm nằm giữa 5 và 14 phần trăm trung bình của chúng. Nếu mỗi trung bình tốt đến 5 phần trăm thì điểm cuối có 11 s và điểm đầu 2,3 s. Khi ấy đường thẳng tốt nhất là
$$ B = \qty{1.57}{} \pm \qty{0.07}{}\ \mathrm{s/mg}, \qquad A = -18 \pm 4\ \mathrm{s}. $$
Với những lá phiếu bằng nhau, ta đã có $1{,}44 \pm 0{,}09$ và $-7 \pm 9$.

Độ dốc đã dời đi hơn một độ không đảm bảo của nó. Và hãy nhìn hằng số. Với những lá phiếu bằng nhau, nó phù hợp với số 0. Bây giờ, nếu 5 phần trăm là đúng, nó cách số 0 bốn độ không đảm bảo. Các thời gian ngắn đủ chắc để nói rằng một đường thẳng qua chúng không bắt đầu từ số 0. Vậy hoặc đồng hồ có một hình cung, hoặc số 0 của lượng không nằm ở chỗ ta nghĩ. Đây là hình cung mà ta đã không quyết định được ở @sec:fit-clock-residuals, và các trọng số làm câu hỏi sắc hơn. Chúng không trả lời câu hỏi. Muốn trả lời, phải có người chạy đồng hồ với ít hơn 40 mg.

Trọng số là một công cụ mạnh, và người ta có thể dùng sai nó. Hãy lấy trọng số từ các số đọc lặp lại, hoặc từ điều bạn biết về máy đo, và chốt chúng trước khi nhìn đường thẳng. Ai cho mỗi điểm nằm lệch một trọng số nhỏ thì có thể có bất cứ đường thẳng nào mình muốn.

::: check chk:where-to-put-the-points
1. Bạn có sáu số đọc giữa 0 và 10, mỗi số có độ phân tán $u$. Hãy tìm $u_B$ khi rải đều (0, 2, 4, 6, 8, 10) và khi đặt ba điểm ở mỗi đầu.
2. Một đồng nghiệp hiệu chuẩn với các mẫu chuẩn ở 1, 2, 3, 4, 5 và 100 mg/L. Các lá phiếu ở đâu? Điều gì xảy ra nếu mẫu chuẩn ở 100 sai 3 phần trăm?
3. Hai điểm tốt đến 1 s và một điểm tốt đến 2 s. Trọng số của chúng là bao nhiêu, nếu hai điểm đầu có trọng số 1?
4. Kế hoạch nào ở @fig:fit-where-to-put-ten có thể cho bạn thấy cân bị trôi, và để thấy được, bạn còn phải làm gì?
:::

Bây giờ bạn biết tìm một đường thẳng, nghi ngờ nó, dùng nó và lập kế hoạch cho nó. Mục sau gom lại những lỗi mà gần như ai cũng mắc trên đường đi.
