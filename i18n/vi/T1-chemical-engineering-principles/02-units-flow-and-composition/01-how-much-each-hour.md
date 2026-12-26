---
title: Bao nhiêu, và mỗi giờ bao nhiêu
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/01-how-much-each-hour.md
source_hash: 3c471fbc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu từ mẩu giấy thứ nhất. Mẩu giấy ấy đếm.

::: example ex:ucf-tanker (Bốn triệu thìa)
*Câu hỏi.* Một xe bồn chứa 20 tấn sữa. Chừng ấy là bao nhiêu thìa cà phê?

*Những gì ta dùng.* Ta coi một lít sữa nặng một kilôgam. Thật ra nó nặng hơn vài phần trăm, nhưng ở đây không ai cần đến chỗ đó. Một thìa cà phê chứa 5 mL. Cả hai đều là số tròn của chúng tôi.

*Tính.* 20 tấn là 20 000 kg, tức là 20 000 L. Một lít có 1000 mL, và
$$ \frac{\qty{1000}{mL}}{\qty{5}{mL}} = 200 $$
thìa. Vậy xe bồn chứa $20{\,}000 \times 200 = 4{\,}000{\,}000$ thìa.

*Nhìn lại.* Trong câu trả lời này không có thời gian. Xe bồn có đứng ở cổng một phút hay cả đêm thì vẫn là bốn triệu thìa.
:::

## Ca đong và vòi nước {#sec:ucf-jug-and-tap}

Bây giờ hãy đặt hai thứ cạnh nhau: một ca đong đang đứng trên bàn, và một vòi nước đang chảy. Với ca đong, bạn hỏi *trong đó có bao nhiêu*. Với vòi nước, câu hỏi này không có câu trả lời. Có bao nhiêu nước trong một cái vòi đang chảy? Còn tuỳ bạn đợi bao lâu. Bạn phải hỏi *mỗi phút bao nhiêu*.

::: figure fig:ucf-look-here-first {fig=t1-02-look-here-first width=1}
Nhìn vào đây trước. Ca đong có một lượng, và chỉ cần nhìn một lần là đọc được. Vòi nước có một lưu lượng, và bạn cần đến đồng hồ.
:::

Lưu lượng là một lượng chia cho một khoảng thời gian. Chỉ có thế thôi, và thế là đủ cho cả tập sách này.

::: definition def:ucf-mass-flow (Lưu lượng khối lượng và lưu lượng thể tích) {lean="none: một định nghĩa, không có gì để chứng minh"}
Khi khối lượng $m$ đi qua một chỗ trong thời gian $t$, **lưu lượng khối lượng** ở chỗ đó là
$$ \dot m = \frac{m}{t} , $$ {#eq:ucf-mass-flow}
tính bằng kilôgam trên giây hoặc kilôgam trên giờ. Khi thể tích $V$ đi qua trong thời gian $t$, *lưu lượng thể tích* là $\dot V = V/t$.
:::

Bạn đọc là "m chấm". Dấu chấm có nghĩa là "trong mỗi giây" hoặc "trong mỗi giờ". Lưu lượng luôn gắn với một *chỗ*: miệng vòi, cổng nhà máy, một mũi tên trên sơ đồ công nghệ. Con số bên cạnh mỗi mũi tên của sơ đồ công nghệ là một lưu lượng.

Mười hai con số được xếp loại trong @fig:ucf-amount-or-flow. Hãy nhìn đơn vị trước. Dưới vòi nước, đơn vị nào cũng có thời gian, đứng sau chữ "mỗi", chữ "một" hoặc sau dấu gạch chéo. Dưới ca đong thì không có.

::: figure fig:ucf-amount-or-flow {fig=t1-02-amount-or-flow width=1}
Mười hai con số đã được xếp loại. Bên trái là các lượng, bên phải là các lưu lượng. Có một con số giấu mất thời gian của nó.
:::

Một trong mười hai con số là cái bẫy. "Thị trấn dùng 9000 tấn nước" không có thời gian trong đơn vị. Báo chí hay bỏ thời gian đi, vì ai cũng tưởng mình biết: là một ngày, hay một năm nhỉ? Thiếu nó, câu ấy không nói được điều gì mà bạn dùng được.

Không thể cộng hay so sánh một lượng với một lưu lượng. Nhưng thời gian thì đổi được cái này thành cái kia. Lưu lượng nhân với thời gian là một lượng. Lượng chia cho lưu lượng là một khoảng thời gian. Mẩu giấy thứ hai đã làm đúng việc này.

## Đo lưu lượng bằng ca đong và đồng hồ {#sec:ucf-measure-a-flow}

::: example ex:ucf-tap (Vòi nước và xe bồn)
*Câu hỏi.* Bạn hứng ca đong dưới vòi nước nhà bếp. Sau 4,0 s, trong ca có 500 mL nước. Lưu lượng là bao nhiêu? Vòi này phải chảy bao lâu mới đầy xe bồn?

*Lưu lượng thể tích.* 500 mL trong 4,0 s là 125 mL mỗi giây. Một phút có 60 giây như thế:
$$ \dot V = \qty{0.125}{L/s} \times \qty{60}{s/min} = \qty{7.5}{L/min} . $$

*Lưu lượng khối lượng.* Một giờ có 3600 s, và một lít nước lạnh nặng 0,998 kg [@nistfluid2026]:
$$ \dot m = \qty{0.125}{L/s} \times \qty{3600}{s/h} \times \qty{0.998}{kg/L} = \qty{449}{kg/h} . $$

*Xe bồn.* Nó chứa 20 000 L, còn vòi cho 450 L mỗi giờ:
$$ t = \frac{\qty{20000}{L}}{\qty{450}{L/h}} = \qty{44.4}{h} . $$
Đó là gần hai ngày.

*Nhìn lại.* Mẩu giấy thứ hai cũng đúng. Và cái vòi không hề chậm: 450 kg mỗi giờ nghĩa là cứ một giờ lại chảy ra một lượng nước nặng bằng một con ngựa, chỉ từ một cái vòi.
:::

Trong lúc bạn đợi thì ca đong thế nào? @fig:ucf-jug-and-clock vẽ lại điều đó. Mỗi giây, nước trong ca dâng thêm một nấc như nhau, nên các điểm nằm trên một đường thẳng. Độ dốc của đường này chính là lưu lượng. Bạn mở vòi to hơn thì đường dốc hơn. Bạn khoá vòi thì đường nằm ngang: ca vẫn giữ nước của nó, và lưu lượng bằng không.

::: figure fig:ucf-jug-and-clock {fig=t1-02-jug-and-clock width=1}
Nước trong ca đong theo thời gian. Trong hình này, lượng là độ cao, còn lưu lượng là độ dốc. Hình được tính cho một vòi cho 125 mL mỗi giây, và cho một vòi chỉ mở một nửa.
:::

Con số ấy chắc đến đâu? Có hai chỗ có thể sai. Bạn đọc ca đong chính xác đến chừng 10 mL, và đó là 2 phần trăm của 500 mL. Rồi ngón tay bạn bấm đồng hồ sớm quá hoặc muộn quá, lệch chừng 0,2 s. So với 4,0 s, đó là 5 phần trăm. Vậy đồng hồ là chỗ yếu, và ta biết lưu lượng chính xác đến khoảng 5 phần trăm: đâu đó giữa 7,1 và 7,9 L mỗi phút.

Có một cách rẻ tiền để đo tốt hơn. Ngón tay cứ vụng như cũ, nhưng bạn đợi lâu hơn. Nếu bạn hứng một cái xô trong 40 s thì vẫn 0,2 s ấy chỉ còn là nửa phần trăm. Bài thực hành của chương này, @lab:ucf-tap, sẽ thử điều đó.

## Từ một vòi rỉ đến sông Amazon {#sec:ucf-ladder}

Một lưu lượng có thể nhỏ mà cuối cùng vẫn thành một lượng lớn. Một vòi rỉ mỗi giây một giọt thì mất 86 400 giọt một ngày. Nếu hai mươi giọt làm thành một mililít, đó là
$$ \frac{\qty{86400}{}}{20} \times \qty{1}{mL} = \qty{4320}{mL} , $$
khoảng 4,3 L một ngày và gần 1600 L một năm. Cơ quan môi trường Hoa Kỳ đưa ra một con số lớn hơn nhiều cho một cái vòi như thế: hơn 3000 gallon một năm [@epaleakweek2026]. Đó là hơn 11 000 L. Muốn vậy, mỗi giọt của họ phải cỡ một phần ba mililít, gấp bảy lần giọt của chúng tôi. Một giọt rỉ từ vòi không to đến thế, và trang ấy không nói họ đã tính ra sao. Vì vậy, đừng lấy con số của chúng tôi hay của họ. Hãy đo chính cái vòi rỉ nhà bạn, như trong @lab:ucf-tap.

::: figure fig:ucf-ladder-of-flows {fig=t1-02-ladder-of-flows width=1}
Năm lưu lượng thể tích trên cùng một cây thước. Mỗi nấc sang phải là lớn gấp mười. Vòi rỉ và vòi nước là số tròn của chúng tôi. Đường ống là số trung bình của năm 2015, còn các con sông là số trung bình của nhiều năm [@wikipediatransalaska2026; @wikipediariverdischarge2026].
:::

Ở đầu kia của thang trong @fig:ucf-ladder-of-flows là sông Amazon, với 209 000 m³ mỗi giây. Giữa nó và cái vòi rỉ là hơn mười hai luỹ thừa của mười. Không đơn vị nào hợp cho tất cả. Với vòi rỉ, bạn dùng lít mỗi ngày; với vòi nước, lít mỗi phút; với nhà máy, tấn mỗi giờ hoặc mỗi ngày; với dòng sông, mét khối mỗi giây. Hãy đổi đơn vị cho đến khi con số là một con số bạn đọc to lên được.

::: figure fig:ucf-check-amount-or-flow {fig=t1-02-check-amount-or-flow width=1}
Dành cho câu hỏi 1 dưới đây. Sáu câu giống như những câu có thể gặp trên báo. Chúng được viết riêng cho cuốn sách này.
:::

::: check chk:ucf-how-much-each-hour
1. Với mỗi câu trong @fig:ucf-check-amount-or-flow: đó là một lượng, một lưu lượng, hay bạn không thể biết? Hãy sửa những câu mà bạn không thể biết.
2. Một nhà máy ép 10 000 t mía mỗi ngày. Mỗi giờ là bao nhiêu?
3. Một bồn chứa được 600 L. Một vòi cho 7,5 L mỗi phút. Mất bao lâu thì đầy bồn?
4. Bạn đo một lưu lượng trong 4 s với sai số 0,2 s, rồi đo trong 20 s với cùng sai số ấy. Mỗi lưu lượng có thể sai bao nhiêu phần trăm?
:::
