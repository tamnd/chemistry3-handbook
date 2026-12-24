---
title: Một vòng mà mọi đường đều tới
source: content/P4-chemical-kinetics/14-back-and-forth/04-a-loop-that-all-ways-reach.md
source_hash: 23ff1e79
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hỗn hợp cần gì để tìm lại được dao động của mình sau một cú gõ? Không phải mỗi chỗ xuất phát một vòng, mà là một vòng cho mọi chỗ xuất phát. Những con đường từ bên ngoài phải chạy vào vòng ấy, và những con đường từ bên trong phải chạy ra đến nó.

::: definition def:osc-limit-cycle (Chu trình giới hạn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chu trình giới hạn** là một vòng khép kín mà các con đường ở gần đều tiến đến theo thời gian. Khi ấy độ cao và chu kì của dao động là của hỗn hợp, không phải của chỗ xuất phát.
:::

Hoá học có thứ như thế không? Năm 1974, Richard Field và Richard Noyes công bố một mô hình có chu trình giới hạn, rút ra từ một phản ứng có thật [@field1974]. Đó chính là phản ứng trong bản ghi của chúng ta, và nó mang tên Belousov và Zhabotinsky.

## Một lượt kể bằng lời {#sec:osc-in-words}

Có ba chất ẩn quan trọng. Bạn cần nhớ vai diễn của chúng hơn là nhớ tên.

- *Chất tiếp sức* tự làm ra thêm chính nó, như B trong @sec:a-product-that-helps-itself. Trong hỗn hợp thật, đó là bromous acid, $\ce{HBrO2}$.
- *Cái phanh* lấy chất tiếp sức đi. Trong hỗn hợp thật, đó là bromide, $\ce{Br-}$.
- *Tín hiệu* là chất xúc tác ở dạng đã biến đổi, và đó là thứ bạn nhìn thấy hay đo được. Chất tiếp sức tạo ra tín hiệu, và tín hiệu chậm rãi tạo ra phanh mới.

::: figure fig:osc-in-words {fig=p4-14-three-areas-of-the-model width=1}
Một lượt trong bốn tấm thẻ. Hãy bắt đầu ở 1 và đi theo các mũi tên.
:::

Hãy tìm hai điều mà hai mục trước đã đòi hỏi. Có một thứ tự tiếp sức cho mình: thẻ 3. Có một thứ lấy nó đi, và thứ ấy đến *muộn*: phanh do tín hiệu tạo ra, còn tín hiệu do chất tiếp sức tạo ra. Lúc phanh tới nơi thì chất tiếp sức đã vọt lên cao. Nếu phanh tới ngay, chất tiếp sức sẽ không bao giờ đi được xa, và hỗn hợp sẽ lắng xuống.

## Mô hình có hai phương trình {#sec:osc-oregonator}

Field và Noyes viết năm giai đoạn cho vở diễn này, với ba chất ẩn X, Y và Z. Họ làm việc ở Đại học Oregon, và mô hình có tên là Oregonator [@field2007]. Cái phanh đáp lại hai chất kia rất nhanh, nên ta có thể đặt nó ở trạng thái dừng, như bạn đã làm với một hạt mang ở Chương 10. Còn lại hai phương trình:
$$ \varepsilon\,\frac{\mathrm{d}x}{\mathrm{d}\tau} = x\,(1-x) - f z\,\frac{x-q}{x+q}, \qquad \frac{\mathrm{d}z}{\mathrm{d}\tau} = x - z. $$ {#eq:osc-oregonator}

Ở đây $x$ là chất tiếp sức và $z$ là tín hiệu, cả hai đều là con số thuần tuý, còn $\tau$ là thời gian không có đơn vị. Hãy tháo nó ra từng phần.

- $x(1-x)$ là đường cong chữ S của @sec:a-product-that-helps-itself: tăng rồi dừng.
- $f z (x-q)/(x+q)$ là phần mà phanh lấy đi. Chính cái phanh là $y = f z/(x+q)$. Khi $y$ lớn hơn một, chất tiếp sức giảm. Khi nó xuống dưới một, chất tiếp sức tăng.
- $x - z$ nói rằng tín hiệu chạy theo sau chất tiếp sức, chậm hơn chừng một đơn vị thời gian.
- $\varepsilon$ nhỏ, nên $x$ thay đổi nhanh còn $z$ thay đổi chậm.
- $f$ cho biết tín hiệu tạo ra bao nhiêu phanh mới. Đây là con số để nghịch thử.

Ta lấy $\varepsilon = 0{,}04$ và $q = 8\times10^{-4}$, là những con số của mô hình. Khi đó chất tiếp sức chạy qua chừng ba luỹ thừa của mười.

::: figure fig:osc-model-time {fig=p4-14-model-against-time width=1}
Hai lượt của mô hình với $f = 1$, trên thang luỹ thừa của mười. Hãy theo cái phanh đi xuống dốc. Khi nó đi qua 1, chất tiếp sức bắt đầu, và trong khoảng nửa đơn vị nó tăng bốn trăm lần.
:::

::: example ex:osc-oregonator (Nghỉ, dao động, nghỉ)
Với những $f$ nào thì mô hình dao động, và chu kì là bao nhiêu?

*Khi $f$ = 1.* Một chương trình đi tới bằng những bước 0,0004. Từ lần tăng này đến lần tăng kế tiếp của tín hiệu mất 5,76 đơn vị. Trong một lượt, tín hiệu đi từ 0,004 đến 0,32 rồi trở về, còn chất tiếp sức đi từ 0,0008 đến 0,85.

*Các giá trị khác.* Chu kì là 6,08 khi $f$ = 0,6; 5,80 khi 0,8; 5,76 khi 1; 5,87 khi 1,4 và 6,30 khi 2. Với $f$ = 0,50, mô hình đi về nghỉ, và với 2,40 cũng vậy.

*Hai mép.* Điểm nghỉ là nơi $x = z$ và không có gì thay đổi. Hãy đẩy nhẹ hỗn hợp ở đó và hỏi xem độ lệch có lớn lên không. Nó lớn lên khi $f$ nằm giữa 0,523 và 2,338. Ngoài hai số này, trạng thái nghỉ giữ được.

*Kiểm tra.* Field cho khoảng ấy với một mô hình có $\varepsilon$ rất nhỏ và $q$ rất nhỏ: từ $\tfrac12$ đến $1+\sqrt2 = 2{,}414$ [@field2007]. Các số của chúng ta nằm vào phía trong khoảng ấy một chút. @exr:osc-edges-of-f suy ra chúng.
:::

Hai mép ấy có nghĩa gì? Khi $f$ nhỏ thì phanh quá ít. Chất tiếp sức ở trên cao, và tín hiệu cũng thế. Khi $f$ lớn thì phanh nhiều đến mức chất tiếp sức không bao giờ rời được mặt đất. Chỉ ở khoảng giữa, hai bên mới thay phiên nhau.

::: figure fig:osc-turn-f {fig=p4-14-turn-f width=1 interactive=turn-f}
Tín hiệu với ba giá trị của $f$. Hãy tự xoay $f$, thật chậm, và tìm hai mép. Ở đó mô hình thôi dao động, dù trong các phương trình của nó không có gì nhảy vọt.
:::

Hai mép còn giấu một điều bất ngờ. Với $f$ = 2,20, dao động vẫn lớn. Với 2,30, nó nhỏ hơn bốn trăm lần, và với 2,40 hỗn hợp nghỉ hẳn. Ở mép dưới bạn gặp một điều bất ngờ khác: với $f$ = 0,52, một hỗn hợp ở gần trạng thái nghỉ thì ở lại đó, còn một hỗn hợp xuất phát từ xa thì dao động hết độ cao. Cùng một hỗn hợp có hai câu trả lời, và quá khứ của nó quyết định. Vì vậy không ai nên nói "nó không dao động" sau một lần thử.

## Mọi con đường dẫn đến đó {#sec:osc-all-ways}

Bây giờ đến phép thử mà các phương trình của Lotka không vượt qua. Hãy cho mô hình xuất phát ở trong vòng, ở ngoài vòng, thật cao phía trên và thật thấp phía dưới.

::: figure fig:osc-all-ways {fig=p4-14-all-ways-reach width=0.8}
Bốn chỗ xuất phát, đánh dấu bằng chấm, với $f = 1$. Đường nào cũng gặp vòng ấy trong chưa đầy một lượt và ở lại trên đó. Chiếc vòng rỗng nhỏ là điểm nghỉ. Xuất phát đúng ở đó thì ở lại, còn cú đẩy nào cũng đưa nó đi xa.
:::

Vòng này có góc nhọn. Đó là vì hai chất sống với hai tốc độ. @fig:osc-jumps cho thấy điều đó: đường gạch có những điểm mà ở đó chất tiếp sức không thay đổi. Khi trạng thái ngồi trên đường này, chỉ có tín hiệu chậm chạp chuyển động, và trạng thái bò đi từng chút. Đến chỗ đường gạch quặt lại thì không còn gì giữ nó, và chất tiếp sức nhảy sang nhánh kia.

::: figure fig:osc-jumps {fig=p4-14-fast-jumps-slow-ways width=0.8}
Vòng đi chậm theo đường gạch rồi nhảy ở chỗ đường ấy quặt lại. Đoạn bò dọc nhánh dưới mất 4,8 trong 5,76 đơn vị.
:::

Nhờ đó bạn cũng biết cái gì quyết định chu kì. Đó là thời gian mà phanh cần để cạn dần, không phải tốc độ của cú nhảy. Muốn có một chiếc đồng hồ nhanh hơn thì phải làm gì đó với phần chậm.

## Một cú đẩy cho biết {#sec:osc-one-push}

Trong phòng thí nghiệm, làm sao biết một dao động có phải là chu trình giới hạn không? Bạn không nhìn thấy các phương trình của nó. Nhưng bạn có thể gõ cửa.

::: figure fig:osc-one-push {fig=p4-14-one-push-tells width=1}
Cùng một thí nghiệm với hai mô hình. Sau cú đẩy, mô hình bên trái dao động tiếp với độ cao mới, mãi mãi. Mô hình bên phải trễ một lần rồi làm như trước. Chỉ có thời điểm của các đỉnh là dời đi.
:::

::: algorithm alg:osc-push-test (Phép thử bằng một cú đẩy)
1. Ghi mười lượt mà không chạm vào. Ghi lại độ cao và chu kì.
2. Làm xáo động hỗn hợp một lần, một lượng nhỏ và trong một khoảnh khắc.
3. Ghi thêm hai mươi lượt.
4. Nếu độ cao và chu kì trở lại giá trị cũ thì dao động là một chu trình giới hạn. Nếu cả hai vẫn khác trước thì mỗi chỗ xuất phát có vòng riêng.
5. Làm lại với một cú đẩy theo hướng ngược lại và ở một thời điểm khác của lượt.
:::

Trong bình kín, phép thử này có một chỗ mắc. Nhiên liệu giảm, nên độ cao và chu kì đằng nào cũng thay đổi. Hãy so với một bình thứ hai mà không ai đẩy.

Và mô hình bỏ qua điều gì? Phần lớn hình dạng. Zhabotinsky nói thẳng rằng bản đầu tiên của mô hình không phải là mô hình định lượng và mô tả hình dạng của các dao động khá kém [@zhabotinsky2007]. Nó là mô hình cho câu hỏi *vì sao*. Nó không phải là mô hình cho câu hỏi *bao nhiêu*, và chúng tôi không so con số nào của nó với bản ghi.

::: check chk:a-loop-that-all-ways-reach
1. @fig:osc-check-cycle có hai hỗn hợp, mỗi hỗn hợp có hai chỗ xuất phát. Hỗn hợp nào có chu trình giới hạn?
2. Cái phanh đang ở 60. Trong mô hình, nó giảm e lần trong mỗi đơn vị thời gian. Bao lâu nữa thì chất tiếp sức có thể tăng?
3. Bạn làm cho giai đoạn chậm của một hỗn hợp thật nhanh gấp đôi và để nguyên các giai đoạn nhanh. Bạn chờ đợi chu kì thay đổi ra sao?
:::

::: figure fig:osc-check-cycle {fig=p4-14-check-limit-cycle width=1}
Cho câu 1. Tín hiệu theo thời gian trong hai hỗn hợp của một mô hình, mỗi hỗn hợp có hai chỗ xuất phát.
:::
