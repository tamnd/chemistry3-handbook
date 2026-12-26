---
title: Hai phương trình của Lotka
source: content/P4-chemical-kinetics/14-back-and-forth/03-two-equations-of-lotka.md
source_hash: bd0282a8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chất tự tiếp sức cho mình cho một đoạn tăng dốc rồi hết. Muốn có dao động, phải có gì đó lấy chất tiếp sức đi, và phải đến muộn. Một mô hình đầu tiên cho điều này có hai chất. Alfred Lotka viết về các phản ứng tuần hoàn năm 1910, và năm 1920 ông công bố bài "Undamped oscillations derived from the law of mass action", nghĩa là các dao động không tắt suy ra từ định luật tác dụng khối lượng [@lotka1910; @lotka1920].

## Con này ăn con kia {#sec:osc-one-feeds}

Hãy coi A là một đồng cỏ vô tận. X là đàn thỏ ăn cỏ ở đó. Y là đàn cáo săn thỏ. Cáo thì chết theo nhịp riêng của chúng. Viết bằng công thức:
<!-- chb:allow Q002 a scheme with letters: the last step turns one substance into another -->
$$ \ce{A + X -> 2X}, \qquad \ce{X + Y -> 2Y}, \qquad \ce{Y -> P}. $$ {#eq:osc-lotka-steps}

::: figure fig:osc-two-equations {fig=p4-14-two-equations width=1}
Ba giai đoạn xếp thành hàng. Hai giai đoạn đầu có một chất tiếp sức tự làm ra thêm chính nó, và giai đoạn thứ ba lấy chất tiếp sức thứ hai đi.
:::

Điều gì sẽ xảy ra? Khi ít cáo, thỏ tăng. Nhiều thỏ làm ra nhiều cáo. Nhiều cáo thì còn ít thỏ. Cáo chết đói, và khi ít cáo, thỏ lại tăng. Lời kể đã đi thành một vòng tròn. Các con số có đi như thế không?

Tốc độ của mỗi giai đoạn suy ra từ các lượng, như trong P2. Ta viết $[\ce{A}] = a$ và giữ nó không đổi. X được thêm nhờ giai đoạn thứ nhất và mất đi ở giai đoạn thứ hai. Y được thêm ở giai đoạn thứ hai và mất đi ở giai đoạn thứ ba.

::: law law:osc-lotka (Hai phương trình của Lotka) {lean="none: một mô hình, cộng tốc độ của ba giai đoạn lại"}
$$ \frac{\mathrm{d}[\ce{X}]}{\mathrm{d}t} = k_1 a\,[\ce{X}] - k_2\,[\ce{X}][\ce{Y}], \qquad \frac{\mathrm{d}[\ce{Y}]}{\mathrm{d}t} = k_2\,[\ce{X}][\ce{Y}] - k_3\,[\ce{Y}]. $$ {#eq:osc-lotka}
Không có gì thay đổi khi $[\ce{X}] = k_3/k_2$ và $[\ce{Y}] = k_1a/k_2$. Đó là điểm nghỉ.
:::

Để đỡ tốn mực, ta tính cả hai chất theo lượng của chúng ở điểm nghỉ: $x = k_2[\ce{X}]/k_3$ và $y = k_2[\ce{Y}]/(k_1 a)$. Ta cũng chọn trường hợp $k_1 a = k_3$ và lấy $1/k_3$ làm đơn vị thời gian. Khi ấy không còn hằng số nào:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = x\,(1-y), \qquad \frac{\mathrm{d}y}{\mathrm{d}t} = y\,(x-1). $$ {#eq:osc-lotka-short}

Hãy đọc thành lời. X tăng khi $y$ nhỏ hơn một. Y tăng khi $x$ lớn hơn một. Điểm nghỉ ở $x = y = 1$.

## Một lượt bằng bút chì {#sec:osc-by-hand}

Muốn thấy hai phương trình này làm gì, bạn không cần máy tính. Hãy đi từng bước nửa đơn vị thời gian. Trong mỗi bước, tính $x$ mới từ các số cũ, rồi tính $y$ mới với $x$ mới:
$$ x_\mathrm{new} = x + \tfrac12\,x\,(1-y), \qquad y_\mathrm{new} = y + \tfrac12\,y\,(x_\mathrm{new}-1). $$ {#eq:osc-by-hand}

Bắt đầu với số thỏ gấp đôi, $x = 2$ và $y = 1$. Ở bước 1, $x$ vẫn là 2,00, vì $1-y$ bằng không. Rồi $y = 1 + 0{,}5 \times 1 \times 1 = 1{,}50$. Ở bước 2, $x = 2{,}00 - 0{,}5 \times 2{,}00 \times 0{,}50 = 1{,}50$, và $y = 1{,}50 + 0{,}5\times1{,}50\times0{,}50 = 1{,}88$. Hãy tự đi tiếp vài dòng trước khi nhìn vào bảng.

::: figure fig:osc-by-hand {fig=p4-14-by-hand-ten-steps width=1}
Mười ba bước nửa đơn vị, bắt đầu từ (2; 1). Bảng có tám bước đầu. Vòng màu xám là điều máy tính tìm ra với những bước nhỏ hơn 250 lần.
:::

Sau 13 bước, bạn đứng ở (2,01; 1,03), gần đúng chỗ xuất phát. Một lượt mất khoảng 6,5 đơn vị thời gian. Máy tính tìm được 6,61. Với một cây bút chì thì như thế là giỏi.

::: pitfall pit:osc-old-x (Lấy x cũ thì ra đường xoắn ốc)
Nếu dùng $x$ *cũ* để tính $y$ mới, các điểm chạy dần ra ngoài: sau bốn bước bạn ở $x$ = 0,05 và $y$ = 2,20 thay vì 0,54 và 1,33. Đường xoắn ốc ấy là của các bước bạn đi, không phải của hai phương trình. Trước khi tin một hình vẽ dao động, hãy chia đôi bước rồi vẽ lại. F1, Chương 13, nói thêm về những bước nói dối.
:::

## Mỗi chỗ xuất phát có vòng riêng {#sec:osc-own-loop}

Bây giờ hãy xuất phát ở 1,05 lần, 2 lần, 3 lần và 4 lần điểm nghỉ.

::: figure fig:osc-loops {fig=p4-14-loops-of-lotka width=0.8}
Bốn chỗ xuất phát và bốn vòng. Điểm ở giữa là điểm nghỉ. Mỗi con số là thời gian của một lượt. Vòng càng lớn thì lượt càng chậm.
:::

::: example ex:osc-lotka (Ba chỗ xuất phát, ba chu kì)
Một lượt mất bao lâu khi xuất phát ở $x$ = 1,05, ở 2 hay ở 4, với $y$ = 1?

*Bằng máy tính.* Với các bước 0,002, các chu kì là 6,28; 6,61 và 8,06.

*Kiểm tra cho vòng nhỏ.* Gần điểm nghỉ, viết $x = 1+u$ và $y = 1+v$, rồi bỏ tích $uv$. Khi đó $\mathrm{d}u/\mathrm{d}t = -v$ và $\mathrm{d}v/\mathrm{d}t = u$. Một hàm cosin và một hàm sin làm được điều này: $u = u_0\cos t$, $v = u_0\sin t$. Chu kì là $2\pi = 6{,}28$.

*Đọc kết quả.* Với dao động nhỏ, chu kì không tuỳ vào độ lớn. Với dao động lớn thì có. Khi xuất phát ở 4, thỏ giảm còn 0,08 lần điểm nghỉ, và chúng cần nhiều thời gian để hồi lại.
:::

Vì sao mỗi vòng khép lại khít đến thế? Có một con số giữ nguyên dọc đường đi, như năng lượng của một con lắc không ma sát.

::: derivation der:osc-loop-of-lotka (Con số giữ nguyên) {lean="none: một phép chia, hai tích phân"}
Chia một phương trình của @eq:osc-lotka-short cho phương trình kia. Thời gian biến mất:
$$ \frac{\mathrm{d}y}{\mathrm{d}x} = \frac{y\,(x-1)}{x\,(1-y)}. $$
Chuyển $y$ sang trái và $x$ sang phải:
$$ \left(\frac1y - 1\right)\mathrm{d}y = \left(1 - \frac1x\right)\mathrm{d}x. $$
Hai tích phân là $\ln y - y$ và $x - \ln x$, sai khác một hằng số. Vậy
$$ V = x - \ln x + y - \ln y $$ {#eq:osc-loop-number}
có cùng một giá trị tại mọi điểm trên đường đi. Nó nhỏ nhất ở điểm nghỉ, nơi $V = 2$, và từ đó tăng theo mọi hướng. Con đường mà trên đó $V$ giữ nguyên là một vòng khép kín quanh điểm nghỉ.
:::

Hãy thử bằng bút chì. Ở (2; 1), con số là $2 - 0{,}693 + 1 = 2{,}307$. Ở bước 7, với hai giá trị 0,53 và 0,53, nó là $2\times(0{,}53+0{,}635) = 2{,}33$. Các bước thì thô, vậy mà nó vẫn đúng đến một phần trăm.

Vậy một vòng không bao giờ quên chỗ xuất phát. Thế thì một cú đẩy làm gì? Bạn có thể thử trong @fig:osc-push.

::: figure fig:osc-push {fig=p4-14-push-the-loop width=1 interactive=push-the-loop}
Hãy để nó chạy trên vòng của nó, chọn một thời điểm rồi đẩy $x$ lên hoặc xuống. Nó đi tiếp trên một vòng khác, mãi mãi, với một chu kì khác. Cùng một cú đẩy +1 làm vòng lớn hơn ở thời điểm 1 và nhỏ hơn ở thời điểm 2. Nhìn bản đồ, bạn có thấy vì sao không?
:::

## Nó sai ở đâu nếu coi là hoá học {#sec:osc-why-not}

Đây là một câu chuyện hay, và nếu coi là hoá học thì nó có ba lỗi.

::: figure fig:osc-why-not {fig=p4-14-why-not-chemistry width=1}
Ba lỗi của các phương trình Lotka, khi bạn đọc chúng như một hỗn hợp.
:::

*Không có đường lui.* Giai đoạn có thật nào cũng có chiều nghịch. Thiếu các chiều nghịch thì không có trạng thái nghỉ ở đáy thung lũng, và @law:osc-no-crossing không có gì để nói.

*Thức ăn vô tận.* Ta đã giữ A không đổi. Trong bình kín, A sẽ hết. Trong @fig:osc-down-the-hill ta đã sửa cả hai lỗi này, và dao động vẫn sống nhưng già đi.

*Nó không quên gì cả.* Đây mới là lỗi nặng. Các hỗn hợp dao động có thật không có mỗi chỗ xuất phát một vòng. Hãy hình dung hai bình đo chứa cùng một hỗn hợp, được nạp hơi khác nhau: một lúc sau, cả hai dao động như nhau. Một bọt khí, một cú gõ hay một hạt bụi lúc nào cũng đẩy trạng thái đi một chút. Trên các vòng của Lotka, mỗi cú gõ sẽ đổi độ cao của dao động mãi mãi, và sau một trăm cú gõ thì bản ghi là một mớ hỗn độn. Bản ghi trong @fig:osc-opening không hề hỗn độn.

Vậy một dao động có thật phải có điều mà các phương trình của Lotka thiếu: một vòng mà nó tìm lại được. Đó là mục tiếp theo.

::: check chk:two-equations-of-lotka
1. @fig:osc-check-loop có một vòng với bốn dấu. Chất nào lên đến đỉnh trước, X hay Y? X đang làm gì khi Y ở đỉnh?
2. Ở hai dấu P và R, giá trị của $y$ như nhau. Nó phải bằng bao nhiêu, và vì sao?
3. Bạn xuất phát đúng ở (1; 1). Điều gì xảy ra? Và sau một cú đẩy nhỏ?
:::

::: figure fig:osc-check-loop {fig=p4-14-check-loop width=1}
Cho câu 1 và câu 2. Một vòng của Lotka, xuất phát ở 3. Các mũi tên chỉ chiều đi, và chiếc vòng rỗng là điểm nghỉ.
:::
