---
title: Một con số cho một vết
source: content/F2-laboratory-practice-and-safety/09-following-a-reaction/02-a-number-for-a-spot.md
source_hash: 7337b41a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người bạn cho cùng một màu xanh lá chạy trên hai dải giấy. Một người viết: "Màu xanh dương lên được 36 mm." Người kia viết: "Màu xanh dương lên được 61 mm." Họ có hai màu xanh dương khác nhau không? @fig:tlc-two-notebooks cho thấy hai dải giấy của họ.

::: figure fig:tlc-two-notebooks {fig=f2-09-two-notebooks width=0.78}
Hai dải giấy có cùng các màu, lấy ra vào những lúc khác nhau.
:::

Chỉ từ hai dòng ghi ấy thì không nói được. Có thể dải thứ hai đã ở trong cốc lâu hơn, nên mọi thứ trên đó đi xa hơn. Cả hai cuốn sổ đều thiếu một điều: nước đã đi được bao xa.

## Quãng đường chia cho quãng đường {#sec:tlc-way-over-way}

Trên một dải giấy có ba vạch đáng kể, và từ chúng ra hai độ dài. Cả hai đều bắt đầu ở vạch xuất phát, không phải ở đầu tờ giấy. @fig:tlc-three-lengths cho thấy đặt thước vào đâu.

::: figure fig:tlc-three-lengths {fig=f2-09-three-lengths width=0.78}
Một dải giấy và một cái thước. Vạch 0 của thước nằm ở vạch xuất phát, và mỗi độ dài kéo đến giữa vết hoặc đến mép trước.
:::

::: definition def:tlc-retention-factor (Hệ số lưu giữ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số lưu giữ** của một vết là quãng đường của vết chia cho quãng đường của mép trước, cả hai đều đo từ vạch xuất phát:
$$ R_\mathrm{f} = \frac{\text{quãng đường của vết}}{\text{quãng đường của mép trước}}. $$ {#eq:tlc-retention-factor}
Đó là một số không có đơn vị, nằm giữa 0 và 1.
:::

Một chất không bao giờ rời tờ giấy có $R_\mathrm{f} = 0$. Một chất không bao giờ bị giữ có $R_\mathrm{f} = 1$ và chạy cùng mép trước. Cái tên có một cái bẫy: hệ số lưu giữ lớn nghĩa là chất ấy bị lưu giữ ít.

Hai người bạn đo lại. Mép trước thứ nhất đứng ở 52 mm, mép trước thứ hai ở 88 mm. Vậy màu xanh dương có $36/52 = 0{,}69$ trên dải này và $61/88 = 0{,}69$ trên dải kia. Rất có thể đó là cùng một màu xanh dương.

::: example ex:tlc-two-spots (Hai vết và các chữ số của chúng)
Trên một dải giấy, mép trước ở 52 mm phía trên vạch xuất phát, một vết vàng ở 13 mm và một vết xanh dương ở 36 mm. Hai con số là bao nhiêu, và chúng xứng đáng có mấy chữ số?

Phép chia cho
$$ \frac{\qty{13}{mm}}{\qty{52}{mm}} = \qty{0.250}{}, \qquad \frac{\qty{36}{mm}}{\qty{52}{mm}} = \qty{0.692}{}. $$
Bây giờ đến cái thước. Hãy lấy 0,5 mm làm độ không đảm bảo đo của mỗi độ dài. Trong một thương thì độ không đảm bảo đo tương đối mới đáng kể, và với những sai số không biết gì về nhau thì bình phương của chúng cộng lại (@sec:the-mean-of-many). Với vết xanh dương
$$ \frac{\qty{0.5}{mm}}{\qty{36}{mm}} = \qty{0.0139}{}, \qquad \frac{\qty{0.5}{mm}}{\qty{52}{mm}} = \qty{0.0096}{}, \qquad \sqrt{\qty{0.0139}{}^2 + \qty{0.0096}{}^2} = \qty{0.0169}{}. $$
Đó là 1,7 phần trăm của 0,692, nên kết quả là $0{,}692 \pm 0{,}012$. Với vết vàng, các bước y như vậy cho $0{,}250 \pm 0{,}010$.

Chữ số thứ ba không đáng gì. Hãy viết 0,25 và 0,69. Một cái thước chỉ cho được hai chữ số, và các bảng số cũng in hai.
:::

## Giữa vết là chỗ nào? {#sec:tlc-where-is-the-middle}

Cái thước hứa 0,012. Nó cho rằng bạn biết vết nằm ở đâu. Vết thật là một đốm không có mép rõ, và thường có đuôi. Trong @fig:tlc-where-is-the-middle, ba người đo cùng một vết.

::: figure fig:tlc-where-is-the-middle {fig=f2-09-where-is-the-middle width=0.78}
Một vết có đuôi và ba ý kiến. Mép trước ở 52 mm.
:::

An lấy chỗ đậm nhất, ở 36 mm. Bình lấy điểm giữa của đầu trên và đầu dưới của toàn bộ phần có màu, ở 32 mm. Chi nhìn xem cái đuôi bắt đầu nhạt đi ở đâu, và lấy 34 mm. Các con số của họ là 0,69; 0,62 và 0,65. An và Bình lệch nhau khoảng sáu lần con số 0,012 của thước.

Không ai trong họ đọc sai thước. Họ đã đo ba thứ khác nhau. Cách chữa là thoả thuận với nhau trước khi đo, và ghi thoả thuận ấy ra: cuốn sách này lấy giữa phần đậm nhất. Cách chữa tốt hơn là một vết nhỏ, có ít chất. Cái đuôi thường là dấu hiệu cho thấy trên giấy có quá nhiều chất.

## Mép trước không chờ ai {#sec:tlc-front-does-not-wait}

Độ dài kia còn dễ mất hơn. Mép trước chỉ là ranh giới giữa ướt và khô, và nó vẫn đi tiếp sau khi dải giấy đã ra khỏi cốc. Vài phút sau, giấy khô và ranh giới ấy không còn (@fig:tlc-front-forgotten).

::: figure fig:tlc-front-forgotten {fig=f2-09-front-forgotten width=0.78}
Mép trước được đánh dấu ngay (a), hoặc phải đoán khi giấy đã khô (b).
:::

::: example ex:tlc-front-forgotten (Một lần đoán làm mất một chữ số)
Có người treo dải giấy lên cho khô rồi vẽ mép trước theo trí nhớ, ở 48 mm phía trên vạch xuất phát. Thật ra nó ở 52 mm. Khi ấy vết vàng ở 13 mm nhận được
$$ \frac{\qty{13}{mm}}{\qty{48}{mm}} = \qty{0.27}{} $$
thay cho 0,25. Với vết xanh dương thì đó là $36/48 = 0{,}75$ thay cho 0,69. Mọi con số của dải giấy này đều lớn quá, với cùng một hệ số $52/48 = 1{,}083$, tức là 8 phần trăm.

Đây là một độ chệch, và đọc lại dải giấy bao nhiêu lần cũng không thấy nó. Các vết trông đẹp, cái thước tốt, còn các con số thì sai.
:::

Vì vậy bút chì nằm sẵn đó trước khi dải giấy vào cốc. Mép trước được đánh dấu ngay trong giây mà dải giấy ra khỏi cốc.

## Một con số có quê quán {#sec:tlc-number-with-a-home}

Giả sử mọi việc ấy đều làm tốt. Khi đó $R_\mathrm{f}$ có phải là một dấu hiệu của chất, như điểm nóng chảy của nó không? Bạn có thể tra 0,69 trong một bảng và đọc ra cái tên không?

Các tác giả năm 1944 đã làm phép thử này giúp bạn mà không định trước. Họ cho các amino acid chạy năm lần trong cùng một chất lỏng, phenol, trên cùng một loại giấy. Chỉ một điều khác đi: mỗi lần, bình hoặc chất lỏng được thêm một thứ khác với lượng nhỏ, chẳng hạn hơi của một dung dịch ammonia [@consden1944]. @fig:tlc-five-baths cho thấy bốn trong số 23 chất.

::: figure fig:tlc-five-baths {fig=f2-09-five-baths width=0.85}
Bốn amino acid, mỗi chất chạy năm lần trong phenol trên cùng một loại giấy, với năm thứ thêm vào khác nhau, lượng nhỏ. Đo năm 1944.
:::

Valine ở nguyên giữa 0,76 và 0,78. Alanine đi từ 0,54 đến 0,59, và như thế đã nhiều hơn mức mà cái thước giải thích được. Còn lysine nhảy từ 0,46 lên 0,82. Giá trị cao hơn đo khi trong bình có ammonia. Chừng ấy là đủ để cùng một chất cho ra một con số khác.

Có thể gọi tên một số nguyên nhân: giấy, chất lỏng, không khí trong cốc, nhiệt độ, lượng chất trong vết. Những nguyên nhân khác thì chưa ai ghi lại. Năm 2022, một nhóm cho robot đo giá trị của 387 chất trên bản mỏng, tất cả là 4944 giá trị, vì các giá trị trong tài liệu không khớp với nhau [@xu2022plates].

Điều cứu phương pháp này là một mẹo. Hai vết chạy cạnh nhau trên một tờ giấy thì có cùng giấy, cùng chất lỏng, cùng không khí và cùng một ngày. Cái gì đẩy vết này lên thì cũng đẩy vết kia.

::: law law:tlc-same-day (So sánh trên cùng một bản) {evidence=lab:tlc-colours-walk lean="none: một quy tắc làm việc dựa trên kinh nghiệm"}
Có thể so sánh hai hệ số lưu giữ khi hai vết đã chạy trên cùng một bản, cạnh nhau, cùng một lúc. Một giá trị lấy từ sách hoặc từ một ngày khác cho bạn biết nên nhìn vào đâu, nhưng không chứng minh vết ấy là chất gì.
:::

Nếu bạn muốn biết màu xanh dương của mình có phải là màu xanh dương E 133 không, thì đừng tìm một con số trong sách. Hãy đặt một vết E 133 bên cạnh vết của bạn.

## Trở lại với dự đoán {#sec:tlc-prediction}

Mép trước lên từ 52 mm đến 104 mm. Trong mô hình đơn giản nhất, các phân tử xanh dương ở trong nước 0,69 thời gian, và phần này không phụ thuộc vào việc dải giấy treo bao lâu. Vậy vết ở
$$ \frac{36}{52} \times \qty{104}{mm} = \qty{72}{mm}, $$
và 72/104 cũng là con số 36/52. Nếu bạn đã nói "nó vẫn như cũ vì cả hai đều leo", thì hãy xem lại lí do. Trong nửa sau, mép trước lên thêm 52 mm mà vết chỉ lên thêm 36 mm. Khoảng cách giữa chúng tăng gấp đôi. Cái giữ nguyên là thương số, và chỉ vì giấy, nước và không khí giống nhau suốt quãng đường lên.

::: check chk:a-number-for-a-spot
1. Vạch xuất phát cách đầu dưới tờ giấy 20 mm. Mép trước cách đầu ấy 85 mm, và một vết cách đầu ấy 46 mm. $R_\mathrm{f}$ là bao nhiêu?
2. Một vết ở 0,69 trên dải giấy có mép trước ở 52 mm. Trên một dải có mép trước ở 75 mm thì bạn tìm nó ở đâu?
3. Với một vết có $R_\mathrm{f} = 0{,}25$ và mép trước ở 52 mm, lỗi nào nặng hơn: đo vết cao quá 1 mm, hay đo mép trước cao quá 1 mm?
4. Một cuốn sách cho 0,62 với một phẩm màu trên giấy, chạy bằng nước. Bạn tìm được 0,69. Hãy nêu hai lí do không liên quan gì đến việc nhầm phẩm màu. Bạn sẽ làm gì để phân xử?
:::

Khi có màu thì bạn thấy từng vết, và toàn bộ công việc nằm ở việc đo. Các chất trong cái bình lúc mười giờ không có màu, và phần lớn chúng không chạy tốt trên giấy với nước. Với chúng, vẫn trò chơi ấy cần một bàn cờ khác.
