---
title: Chênh lệch và độ không đảm bảo của nó
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/01-a-gap-and-its-uncertainty.md
source_hash: ca6e226d
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước hết, hãy bỏ phiếu bằng mắt. @fig:two-gap-in-two-lights có hai cặp nhóm. Trong cả hai hình, các trung bình cách nhau 10 mg, đúng đến từng miligam. Bên trái, các số đọc của một nhóm nằm trong phạm vi khoảng 3 mg. Bên phải, chúng trải ra khoảng 30 mg. Không ai cần công thức để nói trong hình nào hai nhóm khác nhau.

::: figure fig:two-gap-in-two-lights {fig=f3-08-gap-in-two-lights width=1 interactive=gap-and-scatter}
Cùng chênh lệch 10 mg, một lần với độ phân tán nhỏ và một lần với độ phân tán lớn. Mỗi chấm là một số đọc, các vạch ngắn là các trung bình. Các con số do chúng tôi đặt ra. Độ phân tán bên phải gấp mười lần bên trái.
:::

Mắt so chênh lệch với độ phân tán. Muốn làm điều đó bằng con số, ta cần độ không đảm bảo của chênh lệch.

## Bạn biết một chênh lệch rõ đến đâu? {#sec:two-uncertainty-of-a-gap}

Một chênh lệch là hiệu của hai trung bình. Mỗi trung bình có một độ không đảm bảo đo chuẩn, và @sec:the-mean-of-many đã cho bạn biết nó lớn bao nhiêu.

::: derivation der:two-gap-uncertainty (Độ không đảm bảo của chênh lệch giữa hai trung bình) {lean="none: ghép độ phân tán của một trung bình với tổng các bình phương, cả hai đã được kiểm tra ở Chương 3"}
Nhóm thứ nhất có $N_1$ số đọc với trung bình $\bar{x}_1$ và độ lệch chuẩn $s_1$. Nhóm thứ hai có $N_2$ số đọc, $\bar{x}_2$ và $s_2$.

1. Theo @eq:sca-mean-of-many, hai trung bình có độ không đảm bảo
$$ u(\bar{x}_1)^2 = \frac{s_1^2}{N_1}, \qquad u(\bar{x}_2)^2 = \frac{s_2^2}{N_2}. $$
2. Không số đọc nào của nhóm này biết gì về số đọc của nhóm kia, nên sai số của hai trung bình là riêng rẽ. Theo @der:sca-sum, các bình phương của chúng cộng lại. Trong một hiệu, sai số thứ hai mang dấu trừ, và bình phương không nhìn thấy dấu ấy.
3. Vậy chênh lệch $\bar{x}_2 - \bar{x}_1$ có độ không đảm bảo
$$ u = \sqrt{\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}}. $$ {#eq:two-gap-uncertainty}
:::

@fig:two-squares-of-two-means vẽ tổng các bình phương thành một tam giác vuông, với các con số của quả cầu. Một cạnh dài gấp chín lần cạnh kia. Vì thế cạnh dài và cạnh xiên gần bằng nhau. Mọi điều ta chưa biết về chênh lệch đều đến từ những lần nạp có độ phân tán lớn. Nếu Rayleigh muốn biết chênh lệch rõ hơn, lấy thêm nitơ từ không khí sẽ chẳng giúp gì cho ông.

::: figure fig:two-squares-of-two-means {fig=f3-08-squares-of-two-means width=0.9}
Độ không đảm bảo của hai trung bình đặt vuông góc với nhau, cho quả cầu. Cạnh xiên là độ không đảm bảo của chênh lệch. Bản thân chênh lệch được vẽ ở dưới, theo cùng tỉ lệ. Dữ liệu: [@rayleigh1894].
:::

## Đếm bằng độ không đảm bảo {#sec:two-count-in-u}

Bây giờ hãy chia chênh lệch cho độ không đảm bảo của nó. Kết quả không có đơn vị, và nó cho biết chênh lệch rộng bằng mấy lần độ không đảm bảo:
$$ t = \frac{\bar{x}_2 - \bar{x}_1}{u}. $$ {#eq:two-t}
Người ta quen dùng chữ $t$, và trong chương này nó không bao giờ là thời gian.

::: example ex:two-rayleigh (Chênh lệch của quả cầu)
Chênh lệch giữa hai thứ nitơ rộng bằng mấy lần độ không đảm bảo của nó?

Từ bảng ở đầu chương, một bảng tính cho:

| Nitơ | $N$ | Trung bình | $s$ | $s/\sqrt{N}$ |
| --- | --- | --- | --- | --- |
| từ hợp chất | 8 | 2,29947 g | 0,00138 g | 0,00049 g |
| từ không khí | 7 | 2,31011 g | 0,00014 g | 0,00005 g |

Chênh lệch là $2{,}31011 - 2{,}29947 = 0{,}01064$ g. Độ không đảm bảo của nó là
$$ u = \sqrt{(\qty{0.00049}{g})^2 + (\qty{0.00005}{g})^2} = \qty{0.00049}{g}, $$
vậy
$$ t = \frac{\qty{0.01064}{g}}{\qty{0.00049}{g}} = 22. $$
Chênh lệch là $0{,}0106 \pm 0{,}0005$ g. Nó rộng gấp 22 lần độ không đảm bảo của chính nó.
:::

Số 22 có lớn không? Khi chẳng có gì để tìm thì $t$ trông thế nào? Thanh hợp kim có thể trả lời, vì ta có thể hỏi nó một câu mà ta đã biết đáp án.

::: experiment xp:two-empty-gaps (Mười chênh lệch ở chỗ không nên có)
Trong bảng của thanh hợp kim magnesium, hãy chọn một thanh và một vòng. Ở đó có mười kết quả, từ chỗ 1 đến chỗ 10 [@youden1984, Table 6]. Gọi năm chỗ đầu là một nhóm và năm chỗ cuối là nhóm kia. Kim loại ở chỗ 6 không khác kim loại ở chỗ 5, nên không có lí do gì để có chênh lệch. Dù vậy, hãy cứ tính $t$. Có năm thanh và hai vòng, nên có mười chênh lệch như thế.

Không chênh lệch nào trong mười chênh lệch ấy bằng không. Bỏ dấu đi, $t$ lần lượt là 0,2; 0,4; 0,5; 0,6; 0,6; 1,0; 1,7; 1,7; 2,0 và 2,4.
:::

@fig:two-ten-empty-gaps đặt chúng lên cùng một trục với quả cầu. Hai nhóm của cùng một thứ gần như lúc nào cũng có chênh lệch, vì độ phân tán tạo ra nó. Phần lớn các chênh lệch này nhỏ hơn hai lần độ không đảm bảo của chúng. Thỉnh thoảng có một chênh lệch lớn hơn hai lần một chút. Không cái nào đến gần 22.

::: figure fig:two-ten-empty-gaps {fig=f3-08-ten-empty-gaps width=1}
Các chênh lệch, đo bằng độ không đảm bảo của chính chúng. Mười chấm bên trái là chênh lệch giữa những nhóm năm kết quả từ cùng một thanh hợp kim, nơi ta không chờ đợi khác biệt nào. Chấm bên phải là chênh lệch giữa hai thứ nitơ. Dữ liệu: [@youden1984, Table 6] và [@rayleigh1894].
:::

::: law law:two-gap (Đánh giá chênh lệch theo độ không đảm bảo của nó) {evidence=xp:two-empty-gaps lean="none: một quy tắc để đánh giá các số đọc thật; bước dẫn đến độ không đảm bảo là der:two-gap-uncertainty"}
Ta đánh giá chênh lệch giữa hai trung bình theo độ không đảm bảo $u$ của nó chứ không theo độ lớn của nó. Một chênh lệch dưới $2u$ có thể do độ phân tán mà ra. Điều đó không chứng tỏ hai trung bình bằng nhau.
:::

Số hai là một giới hạn thô. Với ít số đọc, giới hạn phải rộng hơn, và mục thứ ba sẽ nói rộng hơn bao nhiêu. Với quả cầu thì chẳng khác gì, vì 22 vượt xa mọi giới hạn mà người ta từng đề nghị.

Hãy đọc lại câu cuối của định luật. Nếu tìm thấy một chênh lệch $1{,}3\,u$, bạn biết rằng độ phân tán có thể đã tạo ra nó. Một khác biệt thật cùng độ lớn cũng có thể đã tạo ra nó. Các số đọc của bạn không phân biệt được hai trường hợp, và bạn chỉ được phép nói đến thế.

## Độ không đảm bảo bỏ sót điều gì {#sec:two-what-u-leaves-out}

Giá trị $u$ của một chênh lệch đến từ độ phân tán bên trong hai nhóm. Một sai số có mặt trong cả hai nhóm thì biến mất trong hiệu. Nếu ngày nào cân của Rayleigh cũng hiện thừa 1 mg thì cả hai trung bình đều cao thêm 1 mg, còn chênh lệch vẫn đúng. Dùng một quả cầu cho mọi lần đo có lợi ở chỗ ấy.

Nhưng một sai số chỉ có trong một nhóm thì đi thẳng vào chênh lệch, và $u$ không chứa nó. Số 22 nói rằng hai thứ khí không nặng như nhau. Nó không nói vì sao. Oxygen còn sót trong khí lấy từ không khí cũng sẽ làm khí ấy nặng hơn. Phải có 3 phần trăm oxygen mới tạo ra chênh lệch này, và Rayleigh đã phải loại trừ khả năng ấy bằng những phép thử khác (@sec:tru-second-method). Một chênh lệch chắc chắn là chỗ bắt đầu của hoá học chứ không phải chỗ kết thúc.

Trong các con số còn một câu đố thứ hai. Các lần nạp từ hợp chất phân tán gấp mười lần các lần nạp từ không khí. Vẫn quả cầu ấy, cái cân ấy, mùa đông ấy. Vậy phần phân tán thêm phải đến từ khí hoặc từ cách điều chế khí.

Trang giấy của Rayleigh kể nhiều hơn thế, vì nó ghi tên hợp chất của mỗi lần nạp. Bốn lần đầu trong hàng là nitơ từ nitrogen monoxide, và chúng phân tán 1,8 mg. Bốn lần kia từ hai hợp chất khác, và chúng phân tán 0,4 mg (@fig:two-scatter-of-two-sources). Mỗi bên chỉ có bốn lần nạp, nên đây là một gợi ý chứ chưa phải bằng chứng. Nhưng nó chỉ cho ta nên tìm ở đâu trước. Đó cũng là một lí do tốt để ghi lại mỗi mẫu từ đâu ra, kể cả khi bạn nghĩ điều đó không quan trọng.

::: figure fig:two-scatter-of-two-sources {fig=f3-08-scatter-of-two-sources width=0.8}
Độ lệch chuẩn của các lần nạp, tính bằng miligam, theo nguồn của nitơ. Dữ liệu: [@rayleigh1894].
:::

## Từ chênh lệch đến chất khí {#sec:two-from-gap-to-gas}

Ngày nay ta biết chênh lệch ấy do đâu mà có. Trong không khí có argon, và đồng hay sắt đều không lấy nó đi được. Một nguyên tử argon nặng hơn một phân tử nitơ. Vậy chênh lệch phải cho ta biết có bao nhiêu argon, và ta có thể kiểm tra điều đó bằng không khí ngày nay. @fig:two-three-views-gap trình bày ý ấy.

::: figure fig:two-three-views-gap {fig=f3-08-three-views-gap width=1}
Một chênh lệch qua ba góc nhìn. (a) Quả cầu và hai khối lượng của nó. (b) Một đám đông hạt trong "nitơ từ không khí": giữa khoảng một trăm phân tử nitơ có một nguyên tử argon. Khoảng trống giữa các hạt được vẽ nhỏ hơn thật rất nhiều. (c) Hai trung bình, chênh lệch, độ không đảm bảo của nó và tỉ số $t$.
:::

::: example ex:two-argon (Bao nhiêu argon thì tạo ra chênh lệch như thế?)
Ở cùng áp suất và nhiệt độ, những thể tích khí bằng nhau chứa số hạt gần như bằng nhau. Vì thế khối lượng khí trong quả cầu tỉ lệ với khối lượng trung bình của các hạt. Gọi phần argon trong tất cả các hạt của "nitơ từ không khí" là $x$.

Phân tử nitơ có khối lượng tương đối 28,01, còn nguyên tử argon có 39,95. Với hạt trung bình của hỗn hợp thì khối lượng ấy là
$$ \qty{28.01}{} + x\,(\qty{39.95}{} - \qty{28.01}{}). $$
So với nitơ tinh khiết, nó nặng hơn một phần bằng $x \cdot 11{,}94/28{,}01 = 0{,}426\,x$. Quả cầu nói rằng phần ấy là $0{,}01064/2{,}29947 = 0{,}00463$. Vậy
$$ x = \frac{\qty{0.00463}{}}{\qty{0.426}{}} = \qty{0.0109}{}. $$
Độ không đảm bảo của chênh lệch bằng 4,6 phần trăm chênh lệch, và nó truyền sang $x$: phần argon là $1{,}09 \pm 0{,}05$ phần trăm.

Không khí khô có 78,08 phần trăm nitơ và 0,93 phần trăm argon [@noaa1976, Table 3]. Bỏ oxygen đi thì phần argon là $0{,}93/(78{,}08 + 0{,}93)$, tức 1,18 phần trăm.
:::

Hai giá trị cách nhau 0,09 phần trăm, tức $1{,}9\,u$ (@fig:two-argon-from-the-gap). Định luật nói gì? Độ phân tán có thể đã tạo ra chênh lệch này. Vậy các lần cân phù hợp với lượng argon trong không khí của ta, trong phạm vi chúng cho biết được. Chúng không chứng minh rằng không có thứ gì khác góp vào.

::: figure fig:two-argon-from-the-gap {fig=f3-08-argon-from-the-gap width=0.9}
Phần argon trong "nitơ từ không khí". Trên: tính từ các lần cân, với một độ không đảm bảo đo chuẩn về mỗi phía. Dưới: tính từ thành phần của không khí khô. Dữ liệu: [@rayleigh1894] và [@noaa1976].
:::

Một cái cân đã đếm được các nguyên tử của một chất khí chưa ai từng thấy, cứ một trăm hạt thì có một. Làm được thế là nhờ có người đã coi trọng một chênh lệch nửa phần trăm.

::: check chk:a-gap-and-its-uncertainty
1. Hai nhãn hiệu muối mất 0,52 g và 0,61 g nước trên 100 g khi sấy khô. Độ không đảm bảo của hai trung bình là 0,03 g và 0,04 g. Chênh lệch rộng bằng mấy lần độ không đảm bảo của nó?
2. Hai nhóm có cùng $N$ và cùng $s$. Độ không đảm bảo của chênh lệch lớn gấp mấy lần độ không đảm bảo của một trung bình?
3. Có người viết: "Chênh lệch chỉ có 0,2 phần trăm, nên nó không có thật." Bạn cần biết gì trước khi có thể đồng ý?
4. Bạn thêm hai mươi lần nạp từ không khí vào bảy lần của Rayleigh, với cùng độ phân tán. Giá trị $u$ của chênh lệch thay đổi ra sao?
:::

Với mười chênh lệch của thanh hợp kim, ta thấy được may rủi làm gì. Nhưng muốn thế ta phải có một thanh hợp kim, và một người đã phân tích nó một trăm lần. Rayleigh không có thứ gì như vậy. Mười lăm con số của ông có thể tự mình cho bạn biết may rủi sẽ làm gì với chúng không?
