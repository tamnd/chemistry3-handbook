---
title: Năm nhóm và hai cái chai
source: content/A3-instrumental-analysis/13-validation/03-five-groups-two-bottles.md
source_hash: 2e38a775
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một biểu đồ cho mười con số {#sec:vad-one-chart}

Mỗi nhóm đo hai chai. *Một hình vẽ có cho thấy được ai không may và ai có dung dịch chuẩn sai không?*

Hãy vẽ một hình vuông. Chiều ngang là câu trả lời cho loại A, chiều đứng là câu trả lời cho loại B. Mỗi nhóm là một chấm. Rồi vẽ hai trung bình thành hai đường. Chúng chia hình vuông làm bốn ô (@fig:vad-two-bottles).

::: figure fig:vad-two-bottles {fig=a3-13-two-bottles-one-chart width=1}
Năm nhóm trong một biểu đồ hai mẫu. Hai đường cắt nhau là các trung bình, 64,6 và 64,5 mg/L. Đường chéo đi qua chỗ chúng cắt nhau, nghiêng 45°. Số liệu của [@harcher2025].
:::

Nếu chỉ có may rủi thì sao? May rủi tung một đồng xu cho mỗi chai. Cao ở A không nói gì về B. Các chấm sẽ rơi vào cả bốn ô, thành một đám mây tròn.

Nếu dung dịch chuẩn sai thì sao? Một dung dịch chuẩn quá loãng làm cả hai câu trả lời quá cao. Một dung dịch quá đậm làm cả hai quá thấp. Vậy cái chấm dời *dọc theo đường chéo*, lên về bên phải hoặc xuống về bên trái.

Chấm nào cũng chịu cả hai điều ấy. Hãy nhìn các nhóm 4 và 5 ở góc trên bên phải và nhóm 1 ở góc dưới bên trái: chúng nằm gần đường chéo, xa chỗ giữa. Nhóm 2 nằm lệch hẳn khỏi đường chéo. Nó thấp ở A và cao hơn trung bình ở B.

Biểu đồ này là của W. J. Youden, và sách giáo khoa của Harvey làm mẫu nó từng bước [@harveyac21]. Ý tưởng thật đơn giản. *Hai mẫu gần giống nhau, mỗi mẫu đo một lần, và nhiều người đo.*

::: figure fig:vad-clouds {fig=a3-13-clouds-round-and-long interactive=bias-and-scatter width=1}
Ba đám mây, mỗi đám có 40 nhóm mô hình. Bên trái: chỉ có độ phân tán trong một nhóm. Ở giữa: có cả hai. Bên phải: các nhóm khác nhau nhiều, và nhóm nào cũng làm rất đều tay.
:::

## Hai con số từ đám mây {#sec:vad-two-numbers}

Một đám mây có chiều dài dọc theo đường chéo và bề rộng ngang qua nó. Bề rộng chỉ cho thấy may rủi, không gì khác. *Ta có lấy được từ đó hai con số trung thực không?*

Hãy lấy tổng và hiệu cho mỗi nhóm: $T = A + B$ và $D = A - B$. Trong hiệu, mọi thứ mà một nhóm mang vào cả hai chai đều mất đi. Trong tổng, nó có mặt hai lần.

::: law law:vad-two-samples (Hai mẫu cho biết điều gì) {evidence=lab:vad-five-groups lean="none: quy tắc cộng các phương sai, áp dụng cho một tổng và một hiệu"}
Nhiều nhóm đo hai mẫu gần giống nhau, mỗi mẫu một lần. Độ phân tán trong một nhóm như nhau với cả hai mẫu, và một nhóm làm cả hai mẫu lệch đi cùng một lượng. Khi ấy
$$ s_\text{in} = \frac{s_D}{\sqrt 2} , \qquad s_\text{between}^2 = \frac{s_T^2 - s_D^2}{4} . $$ {#eq:vad-two-samples}
Nếu số thứ hai ra âm thì số liệu không cho thấy sự khác nhau nào giữa các nhóm. Chỉ số "in" là ở trong một nhóm, chỉ số "between" là giữa các nhóm.
:::

::: derivation der:vad-two-samples (Vì sao độ lệch chung mất đi) {lean="none: một tổng những phần độc lập, có phương sai cộng lại với nhau"}
**Bước 1.** Viết mỗi câu trả lời thành tổng của ba phần. Nhóm có một độ lệch chung $g$, và mỗi câu trả lời có phần may rủi riêng $e$. Vậy $A = \mu_A + g + e_A$ và $B = \mu_B + g + e_B$.

**Bước 2.** Hiệu là $D = \mu_A - \mu_B + e_A - e_B$. Độ lệch chung đã mất. Còn lại hai phần may rủi độc lập. Phương sai của chúng cộng lại, cả trong một hiệu cũng thế, nên $s_D^2 = 2 s_\text{in}^2$.

**Bước 3.** Tổng là $T = \mu_A + \mu_B + 2g + e_A + e_B$. Độ lệch chung có mặt ở đó hai lần, và phương sai của nó được tính bốn lần: $s_T^2 = 4 s_\text{between}^2 + 2 s_\text{in}^2$.

**Bước 4.** Lấy bước 3 trừ bước 2: $s_T^2 - s_D^2 = 4 s_\text{between}^2$.
:::

::: example ex:vad-two-bottles (Tính tay cho năm nhóm)
@fig:vad-sums có các tổng và các hiệu. Độ lệch chuẩn của chúng là $s_T = 5{,}60$ và $s_D = 3{,}13$ mg/L.

*Trong một nhóm:* $3{,}13/\sqrt 2 = 2{,}2$ mg/L.

*Giữa các nhóm:* $\sqrt{(5{,}60^2 - 3{,}13^2)/4} = \sqrt{5{,}39} = 2{,}3$ mg/L.

*Một câu trả lời của một nhóm, dưới mắt người ngoài:* $\sqrt{2{,}2^2 + 2{,}3^2} = 3{,}2$ mg/L.

Vậy hai loại phân tán lớn gần bằng nhau. Một nhóm lặp lại công việc của mình mười lần thì làm loại thứ nhất nhỏ đi. Nhóm ấy không chạm được vào loại thứ hai.
:::

::: figure fig:vad-sums {fig=a3-13-two-of-groups width=1}
Tổng và hiệu của mười câu trả lời, tính bằng mg/L. Hai hàng cuối là trung bình và độ lệch chuẩn.
:::

*Trong con số 2,3 ấy có gì?* Chúng ta đã gọi nó là "giữa các nhóm". Nhưng mỗi nhóm làm việc vào một tuần khác, với dung dịch chuẩn riêng và đường chuẩn riêng. Các tác giả còn viết rằng dung dịch chuẩn đậm phải pha lại vài lần. Vậy một cái đèn đã yếu, một căn phòng ấm và một cái bình sai đều nằm trong con số này, và biểu đồ không tách chúng ra được. Cái tên trung thực là "giữa các tuần, mỗi tuần một nhóm".

## Có độ chệch nào thật không? {#sec:vad-is-there-bias}

Năm chấm là ít. Có lẽ đám mây dài ra chỉ do ngẫu nhiên. *Con số thứ hai chắc chắn đến đâu?*

Nếu các nhóm không khác nhau thì tổng và hiệu phải phân tán như nhau. Vậy hãy so hai phương sai (@eq:two-f): $5{,}60^2/3{,}13^2 = 3{,}2$. Với năm nhóm thì có 4 và 4 khoảng cách tự do, và riêng ngẫu nhiên đã vượt 6,4 một lần trong 20 lần. *Ta có 3,2. Vậy chưa chứng tỏ được rằng các nhóm khác nhau.* Cũng chưa chứng tỏ được rằng họ khớp nhau. Năm chấm không nói được điều ấy.

Chỗ này đáng nhìn thêm lần nữa. Số ước đoán tốt nhất cho độ phân tán giữa các nhóm là 2,3 mg/L, và giá trị 0 vẫn có thể xảy ra. Cả hai câu đều đúng. Một báo cáo cần cả hai.

::: example ex:vad-same-or-not (Hai loại nước hay một?)
Trung bình của năm hiệu là 0,1 mg/L, và chúng phân tán 3,1 mg/L. Vậy độ không đảm bảo của trung bình là $3{,}13/\sqrt 5 = 1{,}4$ mg/L. Một khoảng chênh 0,1 với độ không đảm bảo 1,4 thì không ai thấy được. Bạn đã làm phép thử này trong @lab:glw-five-groups, và ở đó nhóm 2 quyết định nhiều thứ.

Hãy nhìn nhóm 2 trong biểu đồ mới. Nó nằm cách hiệu trung bình 5,4 mg/L, tức 1,72 lần độ lệch chuẩn. Trong một bộ năm chấm, không chấm nào nằm xa hơn 1,79 lần được, vì một chấm ở xa kéo giãn chính độ lệch chuẩn. Do ngẫu nhiên, chấm xa nhất ra đến 1,72 chỉ khoảng một lần trong 25 bộ. Vậy nhóm 2 *đúng là* lạ.

Bạn có được vứt nó đi không? Không. Không ai biết có sơ suất nào, và chúng ta chọn chấm này sau khi đã thấy nó, chính vì nó xa nhất. Trong năm chấm lúc nào cũng có một chấm xa nhất. Điều gì phụ thuộc vào nó thì bạn sẽ thấy trong @lab:vad-five-groups.
:::

## Các phòng thí nghiệm khác nhau bao xa? {#sec:vad-how-far}

Một câu trả lời phân tán 3,2 mg/L. *Với năm nhóm sinh viên, như thế có đáng xấu hổ không?* Ta cần một thứ để so sánh.

F3 có một quy tắc kinh nghiệm (@mod:man-horwitz). William Horwitz đã xem những cuộc thử trong đó nhiều phòng thí nghiệm nhận cùng một mẫu. Họ khác nhau bao xa thì phụ thuộc chủ yếu vào *phần khối lượng* $C$, và gần như không phụ thuộc vào chất hay phương pháp:

$$ \frac{s_R}{\text{trung bình}} = 2^{\,1 - \qty{0.5}{} \log_{10} C}\ \text{phần trăm} . $$ {#eq:vad-horwitz}

::: figure fig:vad-horn {fig=a3-13-rule-of-the-horn width=1}
Quy tắc kinh nghiệm, vẽ về cả hai phía của trung bình của mọi phòng thí nghiệm, nên trông như một cái kèn. Chấm xanh lục cho biết một nhóm phân tán bao xa với nước tonic.
:::

::: example ex:vad-rule-of-thumb (Sinh viên và các phòng thí nghiệm)
Một lít nước tonic nặng khoảng 1 kg, vậy 65 mg/L là khoảng $65 \times 10^{-6}$ tính theo phần khối lượng. Logarit của nó là $-4{,}19$. Quy tắc cho $2^{1 + 2{,}09} = 8{,}5$ phần trăm, tức là 5,5 mg/L.

Năm nhóm phân tán 3,2 mg/L, hay 5,0 phần trăm. Họ nằm trong cái kèn.

Với 1 mg/L, quy tắc cho 16 phần trăm, và với 1 µg/L, nó cho 45 phần trăm. Một kết quả có độ phân tán 45 phần trăm nghe thật tệ. Với một lượng vết thì đó là chuyện thường.
:::

So sánh như thế có công bằng không? Chưa hẳn. Năm nhóm dùng chung một căn phòng và một cái máy, còn quy tắc nói về những phòng thí nghiệm không có gì chung. Vậy các sinh viên *phải* làm tốt hơn quy tắc. Ta chỉ nói được thế này: ở đây không có gì tệ hơn chuyện thường.

## Đám mây nào cần gì? {#sec:vad-which-cloud}

Hình dạng của đám mây cho bạn biết phải làm gì. Một đám mây tròn và rộng nghĩa là mỗi nhóm tự mình đã phân tán. Khi ấy phải chăm chút các bước làm bằng tay: một cái pipette tốt hơn, tập nhiều hơn, đo lặp lại nhiều hơn. Một đám mây dài và mảnh nghĩa là nhóm nào cũng làm đều tay, và mỗi nhóm có một sự thật riêng. Khi ấy đo lặp lại thêm chỉ mất thời gian. Hãy đưa cho tất cả cùng một dung dịch chuẩn.

Một nhóm ở xa mà nằm trên đường chéo thì có một sai số riêng trong cả hai chai. Một nhóm nằm lệch xa khỏi đường chéo thì đã sơ suất với một chai.

Ở @fig:vad-clouds bạn có thể tự đặt hai loại phân tán. Hãy thử tạo ra một đám mây năm chấm trông thật dài mà giữa các nhóm không khác nhau chút nào. Bạn sẽ không mất nhiều thời gian đâu.

::: check chk:vad-read-the-chart
@fig:vad-check-chart có hai cuộc thử, mỗi cuộc có mười hai phòng thí nghiệm.

1. Cuộc thử nào cần tập thêm, cuộc thử nào cần một dung dịch chuẩn chung?
2. Chuyện gì đã xảy ra ở phòng thí nghiệm có vòng tròn đánh dấu?
3. Ở cuộc thử nào thì việc mỗi phòng thí nghiệm đo năm lần thay vì một lần sẽ có ích?
:::

::: figure fig:vad-check-chart {fig=a3-13-check-read-the-chart width=1}
Câu hỏi kiểm tra. Hai cuộc thử, mỗi cuộc có hai mẫu. Hai đường cắt nhau là các trung bình. Các mô hình.
:::
