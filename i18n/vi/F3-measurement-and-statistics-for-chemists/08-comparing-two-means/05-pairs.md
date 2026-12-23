---
title: Các cặp
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/05-pairs.md
source_hash: dde2c6d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là danh sách đã nhắc ở đầu chương. Trong một bệnh viện ở Michigan, mười bệnh nhân được dùng một thứ thuốc trong vài đêm và một thứ khác trong những đêm khác. Các con số là số giờ họ ngủ lâu hơn so với những đêm không dùng thuốc, lấy trung bình qua các đêm [@student1908, Illustration I]. Dấu trừ có nghĩa là bệnh nhân ngủ ít hơn.

| Bệnh nhân | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ---------------------- | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| Thuốc 1 | 0,7 | −1,6 | −0,2 | −1,2 | −0,1 | 3,4 | 3,7 | 0,8 | 0,0 | 2,0 |
| Thuốc 2 | 1,9 | 0,8 | 1,1 | 0,1 | −0,1 | 4,4 | 5,5 | 1,6 | 4,6 | 3,4 |
| 2 trừ 1 | 1,2 | 2,4 | 1,3 | 1,3 | 0,0 | 1,0 | 1,8 | 0,8 | 4,6 | 1,4 |

Cushny và Peebles công bố nghiên cứu này năm 1905, và Student lấy các con số từ họ. Khi chép bảng, ông ghi nhầm tên cho các cột, và những người viết khác chép lại từ ông [@senn2017]. Vì thế trong nhiều năm người ta đọc nó như phép thử hai dạng là ảnh trong gương của cùng một phân tử, và phần "Dự đoán" của chương này cũng đã viết như vậy. Thật ra thuốc 1 và thuốc 2 là hai thứ thuốc khác nhau. Các con số thì đúng, và ta dùng được chúng. Chúng do các bác sĩ tìm ra trong một bệnh viện, và chúng không nói gì về việc ai nên uống thứ gì.

## Danh sách như hai nhóm {#sec:two-list-as-groups}

::: example ex:two-not-paired (Mười bệnh nhân, bị bỏ quên)
Giả sử có người đưa cho bạn hai hàng số trên hai tờ giấy, không ghi bệnh nhân. Bạn chỉ có thể coi chúng là hai nhóm.

1. Các trung bình là 0,75 và 2,33 h, và chênh lệch là 1,58 h.
2. Các độ lệch chuẩn là 1,79 và 2,00 h. Vậy $u = \sqrt{1{,}79^2/10 + 2{,}00^2/10} = 0{,}85$ h.
3. $t = 1{,}58/0{,}85 = 1{,}86$.
4. @eq:two-welch cho $\nu = 17{,}8$, và máy tính tìm được $P = 0{,}08$.
5. Khoảng ở mức 95 phần trăm đi từ $-0{,}2$ đến 3,4 h.

Số không nằm trong khoảng. Với độ phân tán lớn như thế, 1,6 giờ có thể là may rủi.
:::

Đó là câu hỏi ở phần "Dự đoán". Nếu bạn đã trả lời "có thể là may rủi" thì bạn đúng, với hai tờ giấy ấy. Nhưng chúng không phải là tất cả những gì ta biết.

## Danh sách như mười cặp {#sec:two-list-as-pairs}

Hãy nhìn các bệnh nhân trong @fig:two-sleep-pairs. Bệnh nhân 7 ngủ lâu hơn nhiều với cả hai thứ thuốc. Bệnh nhân 4 hầu như chẳng được thêm gì với thứ nào. Các chấm nằm rải khắp nơi, nhưng gần như đường nào cũng đi lên.

::: figure fig:two-sleep-pairs {fig=f3-08-sleep-pairs width=0.95 interactive=patients-apart}
Số giờ ngủ thêm của mười bệnh nhân, thuốc 1 bên trái và thuốc 2 bên phải. (a) Các chấm của hai danh sách. (b) Vẫn các chấm ấy, mỗi bệnh nhân có một đường nối. Dữ liệu: [@student1908].
:::

Vậy đừng so sánh hai thứ thuốc trước rồi quên các bệnh nhân. Hãy lấy hiệu của từng bệnh nhân, và coi mười hiệu ấy là một danh sách.

::: definition def:two-paired (So sánh theo cặp) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
Trong một phép **so sánh theo cặp**, mỗi số đọc của nhóm này có một số đọc đi cùng ở nhóm kia. Ta lấy hiệu trong từng cặp, rồi thử xem trung bình của các hiệu có khác không hay không.
:::

Danh sách này có một trung bình và một $s$, và Chương 7 đã cho biết phải làm gì với nó (@law:rep-few-readings).

::: example ex:two-student (Mười bệnh nhân, được nhớ đến)
1. Trung bình của mười hiệu là 1,58 h. Nó vẫn như trước, vì trung bình của các hiệu chính là hiệu của các trung bình.
2. Độ lệch chuẩn của chúng là $s = 1{,}23$ h, vậy $u = 1{,}23/\sqrt{10} = 0{,}389$ h.
3. $t = 1{,}58/0{,}389 = 4{,}06$.
4. Có mười hiệu với một trung bình, nên $\nu = 9$. Trong hàng ấy, 4,06 nằm giữa 3,25 và 4,30, và $P$ nằm giữa 0,01 và 0,002. Máy tính cho 0,0028.
5. Khoảng là $1{,}58 \pm 2{,}26 \cdot 0{,}389$, tức từ 0,7 đến 2,5 h ở mức 95 phần trăm.

Thuốc 2 cho những bệnh nhân này ngủ nhiều hơn, vào khoảng từ 0,7 đến 2,5 giờ mỗi đêm. @fig:two-sleep-differences đặt hai khoảng cạnh nhau.
:::

Student chỉ dùng một phía của đường cong. Ông tìm được tỉ lệ khoảng 666 chọi một rằng thuốc 2 tốt hơn. Giá trị $P$ của chúng tôi cho 700 chọi một ở phía ấy, và phần còn lại là do bảng của ông đã làm tròn. Vậy phép thử đầu tiên thuộc loại này vẫn đứng vững sau hơn một trăm năm, chỉ có tên trên các lọ thuốc là khác.

::: figure fig:two-sleep-differences {fig=f3-08-sleep-differences width=0.95}
Cùng một chênh lệch qua hai con đường. Trên: mười hiệu và khoảng của trung bình của chúng. Dưới: khoảng mà hai danh sách cho khi không biết các bệnh nhân. Cả hai khoảng có cùng điểm giữa, và chỉ một khoảng chứa số không. Dữ liệu: [@student1908].
:::

## Một cặp lấy đi điều gì {#sec:two-what-a-pair-takes}

Chênh lệch vẫn thế, còn độ không đảm bảo của nó chưa đến một nửa. Phần kia đã đi đâu?

::: derivation der:two-pairs (Con người biến mất) {lean="none: hiệu của hai tổng và tổng các bình phương, đã được kiểm tra ở Chương 3"}
1. Bệnh nhân $j$ có một thói quen ngủ $p_j$, lớn hoặc nhỏ. Với thuốc 1, số giờ ngủ thêm là tác dụng của thuốc 1, cộng $p_j$, cộng một sai số $e_j$ của lần đo ấy. Với thuốc 2, nó là tác dụng của thuốc 2, cộng cùng $p_j$ ấy, cộng một sai số khác $e_j'$.
2. Trong hiệu của hai số giờ, $p_j$ có mặt một lần với dấu cộng và một lần với dấu trừ. Nó biến mất.
3. Còn lại là hiệu của hai thứ thuốc cộng $e_j' - e_j$. Vậy độ phân tán của các hiệu chứa hai sai số và không chứa gì của bệnh nhân:
$$ s_\mathrm{diff}^2 = s_e^2 + s_e^2 = 2 s_e^2. $$ {#eq:two-pairs}
4. Trong hai danh sách thì bệnh nhân vẫn còn đó. Bình phương độ phân tán của mỗi danh sách là $s_p^2 + s_e^2$.
:::

Nhờ vậy bạn có thể tách độ phân tán ra, như trong @fig:two-what-a-pair-removes. Mọi bình phương đều tính bằng h². Các hiệu có $s_\mathrm{diff}^2 = 1{,}5$, nên $s_e^2$ là 0,8. Hai danh sách có các bình phương 3,2 và 4,0, trung bình là 3,6. Phần do các bệnh nhân góp vào là $3{,}6 - 0{,}8 = 2{,}8$, nên $s_p = 1{,}7$ h. Người này khác người kia 1,7 h, và phép thử theo nhóm phải gánh tất cả phần đó.

::: figure fig:two-what-a-pair-removes {fig=f3-08-what-a-pair-removes width=0.9}
Bình phương của độ phân tán chia thành hai phần, tính bằng h². Phần lớn đến từ các bệnh nhân, phần nhỏ đến từ mọi thứ khác. Trong các hiệu, phần thứ nhất đã mất và phần thứ hai có mặt hai lần. Tính từ dữ liệu của [@student1908].
:::

## Một phép thử không cần đường cong {#sec:two-pairs-by-signs}

Kết quả có phụ thuộc vào hình chuông không? Bệnh nhân 9, với 4,6 h, trông không giống một hình chuông. Hãy chia bài lần nữa. Lần này chỉ được đổi nhãn trong cùng một bệnh nhân, vì các cặp phải ở lại với nhau. Nếu hai thứ thuốc như nhau thì mỗi hiệu cũng có thể đã mang dấu ngược lại.

::: example ex:two-signs (Tất cả các cách đổi dấu)
Có mười hiệu, mỗi hiệu có hai dấu, nên có $2^{10} = 1024$ cách.

Với mỗi cách, máy tính cộng mười con số lại. Tổng thật là 15,8 h. Bốn trong 1024 cách cho 15,8 trở lên, hoặc $-15{,}8$ trở xuống (@fig:two-all-signs). Đó là cách thật và cách đổi hết các dấu, mỗi cách với số không của bệnh nhân 5 viết thành $+0$ và thành $-0$. Vậy $P = 4/1024 = 0{,}004$.

Còn có một phép đếm đơn giản hơn nữa, bạn có thể làm nhẩm. Bỏ bệnh nhân 5 ra. Cả chín người kia đều ngủ lâu hơn với thuốc 2. Khả năng để chín đồng xu cùng ra một mặt là $2/2^9 = 1/256$, tức lại là 0,004.
:::

Đường cong Student đã cho 0,003, còn hai phép đếm cho 0,004. Khi ba con đường kết thúc ở cùng một chỗ, bạn không cần tranh cãi xem đường nào tốt nhất.

::: figure fig:two-all-signs {fig=f3-08-all-signs width=1}
Trung bình của mười hiệu cho tất cả 1024 cách chọn dấu. Cách thật nằm ở đầu bên phải. Dữ liệu: [@student1908].
:::

## Ghép cặp hay không? {#sec:two-pair-or-not}

Ghép cặp là tốt khi hai số đọc có chung một thứ gì đó hay phân tán: một người, một mẫu cắt đôi, một ngày, một chai dung dịch. @fig:two-pair-or-group có sáu kế hoạch. Khi không có gì chung, ghép cặp không có lợi mà lại phải trả một giá nhỏ. Mười cặp có 9 bậc tự do, còn hai nhóm mười có đến 18.

::: figure fig:two-pair-or-group {fig=f3-08-pair-or-group width=1}
Sáu kế hoạch để so sánh hai thứ. Ở hàng trên, mỗi thứ bên trái có một thứ đi cùng riêng ở bên phải. Ở hàng dưới thì không có cặp nào.
:::

Hãy chọn trước khi đo, và viết ra. Nếu đợi có các con số, bạn sẽ tìm ra một cách ghép hợp ý mình. Và khi ghép cặp, hãy để một đồng xu quyết định trong mỗi cặp thứ nào làm trước. Trong bệnh viện kia, các thứ thuốc được dùng theo một thứ tự cố định chứ không rút thăm [@senn2017]. Ta không loại trừ được rằng có gì đó khác đã thay đổi cùng nhịp với thuốc.

Các nhà hoá học ghép cặp suốt. Người ta so hai phương pháp trên cùng hai mươi mẫu, mỗi mẫu chia đôi. Thanh hợp kim ở Chương 4 là một trường hợp như thế: vòng phân tích thứ hai gặp lại đúng năm mươi chỗ của vòng thứ nhất (@ex:tru-order).

::: check chk:pairs
1. Hai cái cân cân cùng tám đồng xu. Đây là các cặp hay hai nhóm? $\nu$ bằng bao nhiêu?
2. Sáu hiệu là 0,3; 0,5; 0,1; 0,4; 0,6 và 0,5 mg. Hãy tìm trung bình, $u$ và $t$. Hàng cho 5 nói gì?
3. Cả sáu hiệu cùng dấu. Phép đếm đồng xu cho $P$ bằng bao nhiêu?
4. Trong một nghiên cứu theo cặp, hai danh sách có cùng độ phân tán với các hiệu. Điều đó cho bạn biết gì về việc ghép cặp?
:::

$P$ bằng 0,003 nghe như một lời nói mạnh. Chính xác thì điều gì đã được chứng tỏ? Những người ngày nào cũng dùng con số này vẫn hiểu sai nó, và mục sau nói về chuyện họ sai như thế nào.
