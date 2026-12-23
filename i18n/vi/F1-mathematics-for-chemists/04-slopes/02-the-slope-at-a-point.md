---
title: Độ dốc tại một điểm
source: content/F1-mathematics-for-chemists/04-slopes/02-the-slope-at-a-point.md
source_hash: 0dc9c7df
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở phút 60, Wilhelmy đọc được 35,75°. Đó là một con số tại một thời điểm. Chưa có gì thay đổi, và chưa có thời gian nào trôi qua, nên phần lên chia cho phần ngang là không chia cho không. Phép chia không cho đáp án nào. Dù vậy, tại phút 60 phản ứng có tốc độ không?

Hẳn là có. Các phân tử đâu có đợi ta đọc số lần thứ hai. Vậy hãy lại gần hơn. Lấy một số đo trước và một số đo sau phút 60, rồi cho hai bên xích lại gần nhau.

| Khoảng, min | Độ dài, min | Độ biến thiên của góc | Độ dốc, độ mỗi phút |
| --- | --- | --- | --- |
| 0 đến 120 | 120 | −20,75° | −0,173 |
| 15 đến 105 | 90 | −15,50° | −0,172 |
| 30 đến 90 | 60 | −10,25° | −0,171 |
| 45 đến 75 | 30 | −5,00° | −0,167 |

Các độ dốc hầu như đứng yên. Tất cả đều nói khoảng $-0{,}17$. Rồi bảng hết, vì mỗi giờ Wilhelmy chỉ đọc góc bốn lần, và chỉ đọc đến một phần tư độ. Một số đo xê dịch một phần tư độ thì độ dốc cuối cùng đổi 0,008. Với số liệu đo được, tạm thời đường đi dừng ở đây, và @sec:slopes-from-data sẽ đi tiếp.

Công thức thì không dừng như thế. Nó cho giá trị tại mọi điểm, và bạn có thể bước lại gần bao nhiêu tuỳ ý. Khi đó chuyện gì xảy ra?

## Một hình vuông lớn lên {#sec:slo-square}

Một tấm kim loại mỏng hình vuông được làm nóng, và mỗi cạnh dài thêm một chút. Cạnh dài thêm một chút thì diện tích tăng bao nhiêu?

Gọi cạnh là $x$. Cho nó dài thêm $\Delta x$ ("đen-ta x", độ biến thiên của $x$). @fig:slo-square-strips cho thấy phần mới: hai dải dọc theo hai cạnh, và một góc nhỏ ở chỗ hai dải gặp nhau.

::: figure fig:slo-square-strips {fig=f1-04-square-strips width=0.8}
Phần diện tích mới của một hình vuông lớn thêm ở hai cạnh. Khi $\Delta x$ nhỏ, cái góc nhỏ hơn hai dải rất nhiều. Với một tấm kim loại thật, phần lớn thêm quá nhỏ để vẽ ra được.
:::

::: derivation der:slo-square (Độ dốc của $x^2$) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Diện tích lúc trước là $x^2$, và diện tích lúc sau là $(x + \Delta x)^2$. Khai triển ra:
$$ (x + \Delta x)^2 = x^2 + 2x\,\Delta x + (\Delta x)^2. $$
Bỏ phần diện tích cũ đi. Còn lại hai dải và cái góc:
$$ (x + \Delta x)^2 - x^2 = 2x\,\Delta x + (\Delta x)^2. $$
Chia cho bước $\Delta x$. Ta được phép làm thế, vì bước tuy nhỏ nhưng khác không. Trong mỗi số hạng, nó giản ước một lần:
$$ \frac{(x + \Delta x)^2 - x^2}{\Delta x} = 2x + \Delta x. $$ {#eq:slo-square-chord}
Đây là độ dốc trung bình, đúng hoàn toàn, cho một bước dài bao nhiêu cũng được. Bây giờ cho bước nhỏ dần, nhỏ mãi. Số hạng $2x$ đứng yên, còn phần kia mất dần cùng với bước. Độ dốc tại điểm $x$ là $2x$.
:::

Hãy thay số vào. Một cạnh 3 cm dài thêm 1 cm, rồi 0,1 cm, rồi 0,01 cm. @fig:slo-chord-table ghi các độ dốc: 7; 6,1; 6,01; 6,001. Bạn thấy chúng đi về đâu. Chúng đi về 6, tức là hai lần 3.

::: figure fig:slo-chord-table {fig=f1-04-chord-table width=0.75}
Độ dốc trung bình của diện tích cho bốn bước, bắt đầu từ cạnh 3 cm. Đơn vị là $\mathrm{cm^2}$ chia cho cm, tức là cm.
:::

Không số nào trong đó *bằng* 6. Độ dốc tại điểm ấy là con số mà chúng tiến lại gần bao nhiêu tuỳ ý bạn, miễn là bước đủ nhỏ. Bạn muốn gần hơn 0,000 001 ư? Hãy lấy một bước nhỏ hơn 0,000 001. Đó là toàn bộ ý tưởng của chương, và nó cần một cái tên.

::: definition def:slo-derivative (Độ dốc tại một điểm) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho $f$ là một đại lượng phụ thuộc vào $x$. **Đạo hàm** của $f$ tại điểm $x$ là con số mà độ dốc trung bình
$$ \frac{\Delta f}{\Delta x} = \frac{f(x + \Delta x) - f(x)}{\Delta x} $$ {#eq:slo-chord}
tiến lại gần bao nhiêu tuỳ ý, khi bước $\Delta x$, tiến hay lùi, đủ nhỏ. Người ta viết nó là
$$ \frac{\mathrm{d}f}{\mathrm{d}x}. $$ {#eq:slo-derivative}
:::

Đọc là "đê f trên đê x", hay nói bằng lời là "độ dốc của $f$ theo $x$". Chữ d đứng thẳng nhắc bạn nhớ đến $\Delta$: vẫn là một độ biến thiên, nhưng đã nhỏ đến mức nào tuỳ ý bạn. Với nồng độ $c$ và thời gian $t$, bạn viết $\mathrm{d}c/\mathrm{d}t$ và nói "nồng độ thay đổi nhanh bao nhiêu tại khoảnh khắc này". Đơn vị là đơn vị của $c$ chia cho đơn vị của $t$, như với mọi độ dốc.

::: remark rem:slo-new (Nếu điều này còn mới với bạn)
Nhiều người vấp ở mấy chữ "gần bao nhiêu tuỳ ý". Hãy tự tay làm một lần. Bấm $3{,}0001^2$ trên máy tính bỏ túi, trừ đi 9, rồi chia cho 0,0001. Máy hiện 6,0001. Bây giờ làm lại với 3,00001 và 0,00001, máy hiện 6,00001. Bạn không bao giờ phải chia cho không, và cũng không cần biết "nhỏ vô cùng" nghĩa là gì. Bạn chỉ nhìn xem các con số đi về đâu.
:::

Các nhà toán học có một dấu hiệu ngắn cho "con số mà nó đi về": họ viết $\lim$, đọc là *giới hạn*. Tập math3:N1, Chương 7, nói thật cẩn thận khi nào thì có một con số như thế.

## Một chất khí bị nén {#sec:slo-gas}

Bây giờ là một công thức của hoá học. Một mol khí ở 25 °C chiếm thể tích $V = nRT/p$. Nén mạnh hơn thì nó co lại. Áp suất tăng một chút thì nó co lại bao nhiêu? Áp suất nằm ở mẫu số, nên trước hết ta cần độ dốc của $1/x$.

::: derivation der:slo-inverse (Độ dốc của $1/x$) {lean="none: một quy tắc của giải tích đã có trong thư viện Mathlib, và các chứng minh của tập này dùng nó"}
Độ biến thiên của $1/x$ là một phân số trừ một phân số. Hãy quy đồng mẫu số:
$$ \frac{1}{x + \Delta x} - \frac{1}{x} = \frac{x - (x + \Delta x)}{x\,(x + \Delta x)} = \frac{-\Delta x}{x\,(x + \Delta x)}. $$
Chia cho bước $\Delta x$. Nó giản ước:
$$ \frac{1}{\Delta x}\left(\frac{1}{x + \Delta x} - \frac{1}{x}\right) = -\frac{1}{x\,(x + \Delta x)}. $$
Khi bước nhỏ dần, $x + \Delta x$ tiến về $x$, và vế phải tiến về $-1/x^2$. Vậy độ dốc của $1/x$ tại điểm $x$ là $-1/x^2$.
:::

Dấu trừ nói rằng $1/x$ giảm khi $x$ tăng. Bình phương nói rằng nó giảm rất dốc ở chỗ $x$ nhỏ, và gần như không giảm ở chỗ $x$ lớn. Bạn thấy cả hai điều trong @fig:slo-gas-tangents, nơi một chất khí đóng vai $1/x$.

Trong $V = nRT/p$, thừa số $nRT$ là một con số cố định, chừng nào chưa có ai làm nóng khí. Nó đứng trước mỗi bước của phần suy ra, và đứng trước cả kết quả:

$$ \frac{\mathrm{d}V}{\mathrm{d}p} = -\frac{nRT}{p^2}. $$ {#eq:slo-gas}

::: figure fig:slo-gas-tangents {fig=f1-04-gas-tangents width=0.85}
Một mol khí lí tưởng ở 25 °C, cùng độ dốc tại ba áp suất. Áp suất gấp đôi thì thể tích còn một nửa, nhưng độ dốc nhỏ đi bốn lần.
:::

::: example ex:slo-gas (Thêm một bar)
Một mol khí, $n = \qty{1}{mol}$, ở $T = \qty{298.15}{K}$ và $p = \qty{1}{bar}$. Thể tích của nó là
$$ V = \frac{n\,\const[4]{R}\,T}{p} = \qty{24.79}{L}. $$
Độ dốc là thể tích này chia cho áp suất thêm một lần nữa, kèm dấu trừ:
$$ -\frac{n\,\const[4]{R}\,T}{p^2} = \qty{-24.79}{L/bar}. $$
Hãy thử với những bước thật. Thêm 0,01 bar thì thể tích là 24,544 L. Như thế là bớt 0,245 L cho 0,01 bar, nên độ dốc trung bình là $-24{,}5$ L/bar, gần với đạo hàm. Ở 2 bar, thể tích là 12,39 L. Như thế là bớt 12,39 L cho một bar, chỉ bằng một nửa điều mà độ dốc nói.
:::

Độ dốc đã nói dối chăng? Nó cho bạn biết khí co lại nhanh bao nhiêu *tại* 1 bar. Trên đường tới 2 bar, khí ngày càng khó nén, và độ dốc thay đổi liên tục. Độ dốc tại một điểm dùng tốt cho những bước nhỏ. Với bước lớn, nó chỉ là lần đoán đầu tiên, và @fig:slo-chord-to-tangent cho bạn thấy lần đoán ấy lệch về phía nào.

::: figure fig:slo-chord-to-tangent {fig=f1-04-chord-to-tangent width=1 interactive=gas-chord}
Một mol khí lí tưởng ở 25 °C. Đường thẳng liền nét đi qua điểm ở 1 bar và một điểm thứ hai. Khi điểm thứ hai lại gần, đường liền nét xoay dần thành đường nét đứt, tức là tiếp tuyến. Độ dốc của tiếp tuyến là $-24{,}8$ L/bar.
:::

Đường nét đứt có tên riêng. [Tiếp tuyến]{.idx} tại một điểm đi qua điểm ấy của đường cong và có đúng độ dốc của đường cong ở đó. Muốn vẽ bằng tay, hãy đặt thước lên đường cong sao cho ở gần điểm ấy, đường cong rời khỏi thước giống nhau về cả hai phía. Còn đường thẳng đi qua hai điểm của đường cong gọi là *cát tuyến*.

## Nhìn gần hơn thì nó thẳng {#sec:slo-zoom}

Vì sao một đường thẳng lại đủ tốt cho một đường cong? @fig:slo-zoom nhìn chất khí ấy qua kính lúp. Trong ô thứ nhất, bạn thấy nó cong. Phóng to mười lần, chỗ cong gần như biến mất. Phóng to một trăm lần, không ai phân biệt nổi đường cong với tiếp tuyến của nó.

::: figure fig:slo-zoom {fig=f1-04-zoom width=1}
Chất khí của @ex:slo-gas ở quanh 1 bar, cùng tiếp tuyến của nó (nét mảnh). Hình vuông nhỏ trong mỗi ô là ô tiếp theo. Trục đứng là thể tích, được phóng to theo cùng một tỉ lệ.
:::

Đạo hàm có ích chính là vì thế. Ở gần một điểm, đường cong đơn giản như một đường thẳng, và đạo hàm là độ dốc của đường thẳng ấy. Chương 12 của tập này biến điều đó thành một phương pháp.

## Chỗ nó không dùng được {#sec:slo-corner}

Một cốc có 100 g nước đá trong 100 g nước đứng trên một cái bếp ấm, mỗi giây nhận 100 jun. Có người khuấy đều. Nhiệt làm nước đá tan, và nhiệt độ đứng ở 0 °C. Một mol nước đá cần 6007 J [@feistel2006, table 19], nên nước đá còn được 5,6 phút. Rồi mẩu cuối cùng tan hết, và 200 g nước ấm lên, mỗi phút 7,2 K. @fig:slo-corner vẽ cả quá trình.

::: figure fig:slo-corner {fig=f1-04-corner width=0.8}
Một đường nhiệt độ có góc gãy. Tính cho trường hợp khuấy hoàn hảo, với 4,18 J cho một gam nước và một kelvin, và không mất nhiệt ra phòng.
:::

Tại góc gãy, độ dốc là bao nhiêu? Lùi lại một bước thì mọi độ dốc trung bình đều là 0. Tiến lên một bước thì đều là 7,2 K/min. Hai phía không đi về cùng một con số, nên tại điểm này không có đạo hàm. Bạn soi kính lúp bao lâu cũng thế: góc gãy vẫn là góc gãy.

Trong một cốc thật, góc ấy hơi tròn, vì ở chỗ này còn một mẩu nước đá đang tan mà nước ở bên cạnh đã ấm rồi. Góc nhọn chỉ có trong mô hình. Nhưng hễ một đường cong đo được đổi hướng trong chốc lát thì trong cốc có một điều gì đó vừa kết thúc hoặc vừa bắt đầu. Các nhà hoá học cố ý đi tìm những chỗ như vậy.

## Hai đường cong cắt nhau {#sec:slo-crossing}

Hãy trở lại với câu hỏi ở đầu chương. Nồng độ của A và của B bằng nhau sau năm phút. @fig:slo-height-or-slope vẽ một cặp như thế.

::: figure fig:slo-height-or-slope {fig=f1-04-height-or-slope width=0.85}
Hai đường cong tính ra. Ở phút 5, cả hai chất đều có 2,9 mmol/L. Các đường nét đứt là tiếp tuyến ở đó: A mất 0,72 mmol/L trong một phút, còn B mất 0,23.
:::

Tại chỗ cắt, hai *nồng độ* bằng nhau. Tốc độ là độ dốc, mà hai độ dốc thì không bằng nhau. Bạn còn nói được độ dốc nào lớn hơn mà không cần con số nào. Trước chỗ cắt, A nằm trên B, và sau chỗ cắt, A nằm dưới B. Vậy ở chỗ này A giảm nhanh hơn.

Nếu bạn đã viết "nhanh như nhau", bạn đã đọc độ cao chứ không đọc độ dốc. Chuyện đó rất dễ xảy ra, vì mắt thấy độ cao trước tiên. Có một câu hỏi giúp được bạn. Người ta hỏi mình có bao nhiêu, hay hỏi nó thay đổi nhanh thế nào?

::: check chk:the-slope-at-a-point
1. Cạnh của một hình vuông là 5 cm. Tại điểm này, độ dốc của diện tích là bao nhiêu, kèm đơn vị? Với bước 0,2 cm, @eq:slo-square-chord cho kết quả nào?
2. Khi áp suất tăng một chút, chất khí co lại nhanh hơn ở 1 bar hay ở 10 bar? Nhanh hơn bao nhiêu lần? Hãy dùng @eq:slo-gas.
3. Có người nói: "Ở phút 60, góc là 35,75°, vậy tốc độ là 35,75 chia cho 60, khoảng 0,6 độ mỗi phút." Sai ở đâu? Con số 0,6 có cho biết điều gì không?
4. Một đồ thị nhiệt độ nằm ngang rồi gãy góc và đi xuống. Điều gì có thể đã xảy ra trong cốc?
:::

Để tìm hai độ dốc, ta đã khai triển, chia, rồi cho bước nhỏ dần. Có phải làm như thế với từng công thức của hoá học không? Không. Bốn quy tắc lo được gần hết.
