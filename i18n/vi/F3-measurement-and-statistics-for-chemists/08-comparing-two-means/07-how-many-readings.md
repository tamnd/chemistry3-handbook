---
title: Bao nhiêu số đọc?
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/07-how-many-readings.md
source_hash: 11cc8ea4
translator: agent:vi-2026-12
reviewed_by: ""
---

Giả sử hai phương pháp thật sự khác nhau, và chênh lệch lớn bằng độ phân tán $s$ của một số đọc. Bạn làm hai số đọc với mỗi phương pháp. Bạn sẽ thấy $P$ dưới 0,05 bao nhiêu lần? Trong 10 trên 100 thí nghiệm như thế. Với mỗi bên năm số đọc thì là 29 trên 100. Phần lớn những người làm việc như vậy kết thúc với một khoảng rộng và viết "không tìm thấy khác biệt". Họ đã có thể biết điều đó trước khi bắt đầu.

## Ba con số trước số đọc đầu tiên {#sec:two-three-numbers}

Bạn cần ba con số cho một kế hoạch.

- *Chênh lệch đáng kể.* Đó không phải là chênh lệch mà bạn mong có. Đó là chênh lệch nhỏ nhất khiến bạn phải làm gì đó: đổi phương pháp, loại một mẻ, đi tìm một chất khí mới.
- *Độ phân tán $s$ của một số đọc.* Bạn lấy nó từ các số đọc cũ cùng loại, hoặc làm một ít số đọc trước đã.
- *Rủi ro.* Bạn chấp nhận bao nhiêu lần báo động nhầm, và được phép bỏ sót một chênh lệch có thật bao nhiêu lần? Nhiều người lấy 5 trên 100 cho điều thứ nhất và 20 trên 100 cho điều thứ hai.

::: derivation der:two-plan (Số lượng số đọc cho một chênh lệch) {lean="none: hai con số từ bảng của hình chuông và một bước đại số"}
1. Bạn sẽ gọi một chênh lệch là thật nếu nó lớn hơn $1{,}96\,u$. Đó là giới hạn của hình chuông cho 5 lần báo động nhầm trên 100.
2. Chênh lệch bạn tìm được phân tán quanh chênh lệch thật, với bề rộng $u$. Nếu chênh lệch thật là $1{,}96\,u$ thì một nửa số thí nghiệm bỏ sót nó. Để vượt giới hạn trong 80 trên 100 trường hợp, chênh lệch thật phải nằm xa thêm $0{,}84\,u$ nữa. Vậy
$$ \text{chênh lệch} = (\qty{1.96}{} + \qty{0.84}{})\,u = \qty{2.80}{}\,u. $$
3. Hai nhóm $N$ số đọc với cùng $s$ có $u = s\sqrt{2/N}$.
4. Thay vào, rồi giải tìm $N$:
$$ N = 2 \cdot \qty{2.80}{}^2 \left(\frac{s}{\text{chênh lệch}}\right)^2 \approx 16 \left(\frac{s}{\text{chênh lệch}}\right)^2 \text{ cho mỗi nhóm.} $$ {#eq:two-plan}
5. Khi ghép cặp, ta có một danh sách với $u = s_\mathrm{diff}/\sqrt{N}$, và số 2 ở đầu mất đi:
$$ N \approx 8 \left(\frac{s_\mathrm{diff}}{\text{chênh lệch}}\right)^2 \text{ cặp.} $$ {#eq:two-plan-pairs}
:::

Hai bước đầu nhìn thì dễ hơn đọc. Trong @fig:two-plan-two-bells, một giới hạn cắt cả hai hình chuông, và bạn phải đẩy hình dưới ra xa đến mức chỉ còn 20 trên 100 ở lại phía sai.

::: figure fig:two-plan-two-bells {fig=f3-08-plan-two-bells width=0.95}
Chênh lệch mà bạn tìm được, trong một thế giới không có chênh lệch (trên) và trong một thế giới có chênh lệch $2{,}80\,u$ (dưới). Giới hạn cắt 5 trên 100 khỏi hình chuông trên, mỗi đầu một nửa, và 20 trên 100 khỏi hình dưới.
:::

Cách dẫn ra này dùng hình chuông, còn bạn sẽ dùng $t$. Điều đó tốn thêm một hoặc hai số đọc. @fig:two-how-many-readings và bảng có các con số chính xác cho hai nhóm:

| chênh lệch chia cho $s$ | 2 | 1,5 | 1 | 0,75 | 0,5 | 0,25 |
| ------------------------------ | ------ | ------ | ------ | ------ | ------ | ------ |
| số đọc trong mỗi nhóm | 6 | 9 | 17 | 29 | 64 | 253 |

Con số nên nhớ trong đầu là 16. Một chênh lệch lớn bằng $s$ cần khoảng 16 số đọc trong mỗi nhóm, và chênh lệch nhỏ đi một nửa thì cần nhiều gấp bốn.

::: figure fig:two-how-many-readings {fig=f3-08-how-many-readings width=0.95 interactive=found-of-hundred}
Mỗi nhóm cần bao nhiêu số đọc để cho thấy một chênh lệch trong 80 trên 100 thí nghiệm, với giới hạn 5 phần trăm. Các chấm là các con số trong bảng. Cả hai trục đều giãn ra ở phía số nhỏ, để mỗi nấc là một lần gấp đôi.
:::

::: example ex:two-plan (Hai phương pháp cho sắt trong nước)
Một phương pháp mới đo sắt trong nước sông rẻ hơn phương pháp cũ. Chênh lệch 0,2 mg/L là đáng kể. Các con sông khác nhau, và kết quả từ sông này sang sông khác phân tán với $s = 0{,}4$ mg/L.

1. *Hai nhóm.* Mỗi phương pháp dùng những mẫu khác nhau: $N = 16 \cdot (0{,}4/0{,}2)^2 = 64$ cho mỗi nhóm. Đó là 128 lần phân tích.
2. *Các cặp.* Chia đôi từng mẫu và dùng cả hai phương pháp cho nó. Từ một lần thử đầu, ta biết các hiệu phân tán với $s_\mathrm{diff} = 0{,}15$ mg/L. Khi đó $N = 8 \cdot (0{,}15/0{,}2)^2 = 4{,}5$, tức năm cặp, và thêm hai cặp vì dùng $t$ thì ta lấy bảy. Đó là 14 lần phân tích.

Câu hỏi vẫn thế, và câu trả lời cũng tốt như thế. Ghép cặp tiết kiệm được 114 lần phân tích.
:::

Có ba con đường đến một kế hoạch tốt hơn, và thêm số đọc là con đường đắt nhất. Nếu bạn giảm $s$ còn một nửa nhờ một phương pháp tốt hơn, điều đó đáng giá bằng số đọc nhiều gấp bốn. Nếu bạn ghép cặp, độ phân tán giữa các mẫu biến mất. Sau đó hãy nghĩ đến một $N$ lớn hơn.

Kế hoạch chỉ tốt bằng con số $s$ của nó. Theo @eq:sca-s-of-s, một $s$ từ năm số đọc cũ có độ không đảm bảo khoảng 35 phần trăm. $N$ đi theo bình phương, nên có thể sai đến 70 phần trăm. Hãy lập kế hoạch rộng tay.

## Cho đến khi được {#sec:two-until-it-works}

"Năm số đọc đầu cho $P = 0{,}09$. Vì thế chúng tôi lấy thêm một ít nữa cho đến khi rõ ràng." Nghe như một cách làm cẩn thận, mà thật ra là một cái máy tạo báo động nhầm.

Chúng tôi cho máy tính làm như thế 20 000 lần, với hai nhóm từ một hình chuông, nơi chẳng có gì để tìm. Nó bắt đầu với năm số đọc trong mỗi nhóm. Rồi nó thêm cho mỗi nhóm một số, thử lại, và dừng ngay khi $P$ xuống dưới 0,05. Sau năm số đọc có 5 lần báo động nhầm trên 100, đúng như lời hứa. Nếu đi tiếp đến mười thì có 12. Đến năm mươi thì có 27 (@fig:two-until-it-works).

::: figure fig:two-until-it-works {fig=f3-08-until-it-works width=0.9}
Trong 100 thí nghiệm, bao nhiêu thí nghiệm đã báo động nhầm, nếu bạn thử lại sau mỗi cặp số đọc mới và dừng ở lần đầu $P$ xuống dưới 0,05. Đường nét gạch là điều mà một phép thử duy nhất hứa hẹn. Mô phỏng, 20 000 thí nghiệm.
:::

Vậy hãy định $N$ trước khi bắt đầu, và thử một lần. Nếu cuối cùng khoảng quá rộng, hãy nói ra như thế, rồi lập kế hoạch cho một thí nghiệm mới. Thí nghiệm đầu đã cho bạn biết $s$ để dùng cho nó.

## Một trang trước số đọc đầu tiên {#sec:two-one-page}

Một kế hoạch nằm gọn trong một trang sổ, như trong @fig:two-plan-before. Trang ấy có câu hỏi, chênh lệch đáng kể, và $s$ kèm nguồn của nó. Rồi đến việc ghép cặp hay chia nhóm, $N$, thứ tự rút thăm và phép thử. Nó cũng nói bạn sẽ làm gì với một số đọc trông có vẻ sai. Ngày tháng là dòng quan trọng nhất. Dòng ấy cho thấy bạn đã chọn phép thử trước khi biết phép thử nào sẽ làm mình hài lòng.

::: figure fig:two-plan-before {fig=f3-08-plan-before width=0.85}
Một trang sổ, viết trước số đọc đầu tiên. Đây là kế hoạch của @ex:two-plan.
:::

Phép thử nào hợp với câu hỏi nào? @fig:two-question-to-test chỉ đường. Chương này nói về ba trong số các đích của nó. Khi có ba nhóm trở lên, đừng thử từng cặp nhóm một. Năm nhóm thì có mười cặp, và bạn đã đọc mười phép thử gây ra chuyện gì. Chương 11 có một phép thử cho tất cả các nhóm.

::: figure fig:two-question-to-test {fig=f3-08-question-to-test width=1}
Từ câu hỏi đến phép thử. $\nu$ là số bậc tự do.
:::

Còn Rayleigh? Ông có tiết kiệm được công sức không? Chênh lệch của ông là 10,6 mg, và $s$ của nguồn kém hơn là 1,4 mg. Với chênh lệch bằng 7,7 lần $s$, bảng không có cột nào. Mỗi loại ba lần nạp là đủ để thấy nó. Chúng tôi đã thử: lấy ba lần bất kì trong tám lần và ba lần bất kì trong bảy lần của ông. Có 1960 cách làm như thế, và cách nào cũng cho $P$ dưới 0,05. Nhưng ông không cần một giá trị $P$. Ông phải tìm ra chênh lệch ấy do đâu mà có. Vì thế ông lần lượt đổi từng thứ: hợp chất dùng để điều chế nitơ, rồi cách lấy oxygen ra khỏi không khí [@rayleigh1894]. Mỗi lần đổi là một câu hỏi mới. Phần lớn mười lăm lần nạp của ông trả lời những câu ấy, chứ không trả lời câu hỏi có chênh lệch hay không.

::: check chk:how-many-readings
1. Một số đọc phân tán 0,3 mg, và chênh lệch 0,2 mg là đáng kể. Mỗi nhóm cần bao nhiêu số đọc?
2. Một cái cân mới có độ phân tán nhỏ đi một nửa. $N$ thay đổi thế nào?
3. Một người bạn có tám số đọc trong mỗi nhóm và $P = 0{,}07$. Bạn ấy thêm cho mỗi nhóm bốn số và được $P = 0{,}04$. Bạn ấy nên viết gì?
4. Đích nào trong @fig:two-question-to-test là hợp? (a) Nước của tám con sông, phía trên và phía dưới một nhà máy. (b) Mười hai viên thuốc, trên nhãn ghi 500 mg. (c) Ba phòng thí nghiệm phân tích cùng một thứ bột, mỗi nơi năm lần.
:::
