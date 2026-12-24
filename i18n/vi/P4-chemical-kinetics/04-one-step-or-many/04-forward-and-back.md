---
title: Chiều thuận và chiều nghịch
source: content/P4-chemical-kinetics/04-one-step-or-many/04-forward-and-back.md
source_hash: 676b3f2e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy xem một thước phim quay một sự kiện. Một phân tử $\ce{H2}$ và một phân tử $\ce{I2}$ đến gần nhau, rồi hai HI bay ra. Bây giờ hãy cho phim chạy ngược. Hai HI đến gần nhau, rồi $\ce{H2}$ và $\ce{I2}$ bay ra. Trong thước phim thứ hai, không có gì trông sai cả. Mỗi hình trong đó đều có thể có thật, và không định luật chuyển động nào bị vi phạm, vì các định luật chuyển động không quan tâm phim chạy theo chiều nào.

::: figure fig:ste-film {fig=p4-04-same-film-backwards width=1}
Bốn hình từ thước phim của một giai đoạn. Đọc từ trái sang thì đó là $\ce{H2 + I2 -> 2HI}$, đọc từ phải sang thì đó là chiều nghịch. Đoạn giữa của phim giống nhau cho cả hai chiều. Hình vẽ tay, không phải tính ra.
:::

Trong mục này, chúng ta coi hydrogen và iodine là một giai đoạn. @sec:what-a-law-cannot-say sẽ hỏi điều đó có đúng không. Nếu con đường đi qua các nguyên tử iodine thì tỉ số của hai hằng số vẫn ra như thế, vì khi ấy mỗi giai đoạn trong danh sách đó đều cân bằng.

Vậy giai đoạn nào cũng có một chiều nghịch, đi qua đúng những chỗ ấy theo thứ tự ngược lại. Trong một hỗn hợp mới pha, bạn không thấy nó, vì chưa có sản phẩm. Về sau thì cả hai chiều đều bận.

::: figure fig:ste-two-streams {fig=p4-04-two-streams width=1}
Hydrogen và iodine ở 700 K, lúc đầu mỗi chất có 20,0 mmol/L. Bên trái là các lượng. Bên phải là tốc độ của hai chiều. Hai dòng gặp nhau ở một tốc độ khác 0, và từ đó các lượng đứng yên. Tính với các hằng số của năm 1899 [@bodenstein1899].
:::

## Mỗi giai đoạn tự cân bằng {#sec:ste-each-alone}

Ở trạng thái cân bằng, không có gì thay đổi. Với một giai đoạn, điều đó có nghĩa là chiều thuận và chiều nghịch nhanh bằng nhau. Với một danh sách nhiều giai đoạn thì dường như có hai cách để đứng yên. Hoặc mỗi giai đoạn được chính chiều nghịch của nó bù lại. Hoặc các giai đoạn nuôi nhau theo một vòng: A cho B, B cho C, C cho A, và lượng nào cũng giữ nguyên.

Thước phim quyết định. Ở trạng thái cân bằng, trong bình không có gì cho bạn biết thời gian đi theo chiều nào. Hãy quay phim cả hỗn hợp, rồi cho phim chạy ngược: hai thước phim phải trông như nhau. Nếu các phân tử chạy vòng từ A đến B đến C thì phim sẽ cho thấy điều đó, và phim chạy ngược sẽ cho thấy điều ngược lại. Vậy chúng không chạy vòng.

::: definition def:ste-detailed-balance (Cân bằng chi tiết) {lean="none: một nguyên lí vật lí, suy ra từ các định luật chuyển động đúng theo cả hai chiều của thời gian"}
Ở trạng thái cân bằng, mỗi giai đoạn sơ cấp chạy theo chiều thuận đúng bằng số lần nó chạy theo chiều nghịch. Người ta gọi đó là **cân bằng chi tiết**. Mỗi giai đoạn được chính chiều nghịch của nó bù lại, và không giai đoạn nào được bù bằng một đường vòng.
:::

::: figure fig:ste-ring {fig=p4-04-ring-that-cannot-turn width=1}
Ba chất trên một vòng, vẽ hai lần. Bên trái, mỗi cặp tự cân bằng. Bên phải, các phân tử chạy vòng quanh, và các lượng cũng sẽ không đổi. Điều này không xảy ra ở trạng thái cân bằng.
:::

Đó là câu trả lời cho phần dự đoán của chúng ta: không. Một cái vòng tự quay trong một bình kín, ở một nhiệt độ, có thể làm quay một bánh xe mãi mãi mà không cần nhiên liệu. Nếu có gì đó từ bên ngoài trả tiền thì vòng được phép quay. Ánh sáng chiếu vào bình làm được việc này, và trong các tế bào của bạn thì thức ăn làm việc này. Khi ấy hỗn hợp không ở trạng thái cân bằng, và quy tắc không nói gì.

## Từ hằng số này đến hằng số kia {#sec:ste-one-from-the-other}

::: derivation der:ste-k-from-two-rates (Tỉ số của hai hằng số) {lean="none: hai dòng đại số"}
Lấy giai đoạn $\ce{A + B <=> 2C}$ với các hằng số $k_1$ và $k_{-1}$. Ở trạng thái cân bằng, hai chiều chạy nhanh bằng nhau:
$$ k_1\,[\mathrm{A}][\mathrm{B}] = k_{-1}\,[\mathrm{C}]^2 \qquad\text{nên}\qquad \frac{k_1}{k_{-1}} = \frac{[\mathrm{C}]^2}{[\mathrm{A}][\mathrm{B}]} = K. $$ {#eq:ste-k-from-two-rates}
Ở đây $K$ là hằng số cân bằng của giai đoạn này, viết theo nồng độ. Các nồng độ đã biến mất khỏi vế trái, nên kết quả đúng trong mọi hỗn hợp ở nhiệt độ này, cả trong một hỗn hợp còn xa trạng thái cân bằng.
:::

::: figure fig:ste-k-is-a-ratio {fig=p4-04-k-is-a-ratio width=1}
Hai mũi tên và một con số. Trong ba hằng số của một giai đoạn, bạn chỉ cần đo hai. Các con số là của hydrogen và iodine ở 700 K, theo đơn vị của bài báo năm 1899.
:::

P2 đã nhắc bạn rằng với cả một phản ứng, hai tốc độ không chứng minh được định luật của $K$ (@sec:far-note-rates). Với một tổng thì lời nhắc ấy vẫn đúng. Ở đây ta có một giai đoạn, và với một giai đoạn thì hai định luật đã biết. Với một phản ứng có nhiều giai đoạn, bạn dùng @eq:ste-k-from-two-rates một lần cho mỗi giai đoạn.

Suy ra điều này là một việc, xem nó có thật thế không lại là việc khác. Muốn xem, ta cần một phản ứng đủ chậm theo cả hai chiều, và một người kiên nhẫn. Max Bodenstein hàn kín hydrogen và iodine trong những bình cầu thuỷ tinh, và hydrogen iodide trong những bình khác. Ông giữ chúng trong những bể hơi có nhiệt độ ổn định, từ vài phút đến vài tuần, rồi đo xem trong bình có gì [@bodenstein1899].

::: figure fig:ste-bulbs {fig=p4-04-bodenstein-bulbs width=1}
Ý tưởng của năm 1899. Hai hàng bình kín treo trong một bể nóng. Một hàng bắt đầu với hydrogen và iodine, hàng kia với hydrogen iodide. Từng bình một được lấy ra, làm nguội và đo. Vẽ theo lời mô tả, không theo một bức ảnh.
:::

::: example ex:ste-iodide-forward-back (Hai con đường đến một hằng số)
Ở 700 K, Bodenstein tìm được 0,172 cho hằng số của chiều thuận và 0,00310 cho chiều nghịch. Đơn vị nồng độ của ông là nồng độ của một chất khí ở 0 °C và 1 atm, và đơn vị thời gian là phút. Khi hỗn hợp đứng yên, 21,57 phần trăm HI đã tách ra. Ba con số này có khớp nhau không?

Bắt đầu với 1 phần HI. Khi đứng yên còn $1 - 0{,}2157 = 0{,}7843$ phần HI, và mỗi đơn chất có một nửa của 0,2157, tức 0,1079. Vậy
$$ K = \frac{[\ce{HI}]^2}{[\ce{H2}][\ce{I2}]} = \frac{(\qty{0.7843}{})^2}{(\qty{0.1079}{})^2} = \qty{52.9}{}. $$
Chiều nghịch cùng với $K$ cho hằng số của chiều thuận là $0{,}00310 \times 52{,}9 = 0{,}164$. Ông đã tìm được 0,172. Hai con số khớp nhau trong phạm vi 5 phần trăm.

Trong đơn vị của chúng ta thì nó là bao nhiêu? Đơn vị nồng độ là 1/22,414 mol/L, nên $k = 0{,}172 \times 22{,}414/60 = 0{,}0643$ L/(mol s). Còn cần thêm một bước. Bodenstein đếm xem HI tăng nhanh thế nào, và một lượt của phương trình cho hai HI. Với $\ce{H2 + I2 -> 2HI}$ như đã viết, $k_1$ bằng một nửa số ấy, 0,0321 L/(mol s).
:::

Ông làm việc này ở chín nhiệt độ. @fig:ste-1899 có tất cả.

::: figure fig:ste-1899 {fig=p4-04-forward-back-1899 width=1}
Các hằng số của năm 1899, trên một trục luỹ thừa của mười, theo 1/T. Chấm đặc: hằng số của chiều thuận, đo được. Hình vuông: chiều nghịch, đo được. Dấu nhân: chiều nghịch nhân với $K$. Nếu giai đoạn cân bằng thì các dấu nhân nằm trên các chấm [@bodenstein1899].
:::

Đúng là chúng nằm trên các chấm, trong khi hằng số thay đổi 30 000 lần. Nhìn kĩ hơn thì ở đầu lạnh, các dấu nhân nằm hơi thấp quá. Đó là hoá học hay là cái lò? @sec:the-iodide-of-1899 cho bạn các con số.

## Một cái vòng lấy đi một hằng số {#sec:ste-ring-law}

Hãy đi một lần quanh vòng A, B, C. Hằng số cân bằng của ba giai đoạn là $[\mathrm{B}]/[\mathrm{A}]$, $[\mathrm{C}]/[\mathrm{B}]$ và $[\mathrm{A}]/[\mathrm{C}]$. Nhân chúng với nhau thì mọi thứ triệt tiêu. Tích bằng 1. Mỗi hằng số ấy là tỉ số của hai hằng số tốc độ, và từ đó có định luật sau.

::: law law:ste-ring (Các hằng số của một vòng) {evidence=lab:ste-the-iodide-of-1899 lean="none: suy ra trong một dòng từ cân bằng chi tiết"}
Khi các giai đoạn của một cơ chế làm thành một vòng kín, tích các hằng số tốc độ theo chiều này của vòng bằng tích theo chiều kia. Với ba chất:
$$ k_\mathrm{AB}\, k_\mathrm{BC}\, k_\mathrm{CA} = k_\mathrm{BA}\, k_\mathrm{CB}\, k_\mathrm{AC}. $$ {#eq:ste-ring}
:::

::: example ex:ste-ring (Hằng số thứ sáu)
Năm hằng số của một vòng đã được đo, tính bằng 1/s: $k_\mathrm{AB}$ = 0,80; $k_\mathrm{BA}$ = 0,20; $k_\mathrm{BC}$ = 0,30; $k_\mathrm{CB}$ = 0,60 và $k_\mathrm{CA}$ = 0,10. Các số tự đặt ra. $k_\mathrm{AC}$ là bao nhiêu, và khi đứng yên thì hỗn hợp ra sao?

Theo chiều này của vòng, tích là $0{,}80 \times 0{,}30 \times 0{,}10 = 0{,}024$. Theo chiều kia, nó là $0{,}20 \times 0{,}60 \times k_\mathrm{AC} = 0{,}12\,k_\mathrm{AC}$. Vậy $k_\mathrm{AC} = 0{,}20$ mỗi giây.

Các hằng số cân bằng là $0{,}80/0{,}20 = 4$ từ A đến B, $0{,}30/0{,}60 = 0{,}5$ từ B đến C, và $0{,}10/0{,}20 = 0{,}5$ từ C đến A. Tích của chúng bằng 1, đúng như phải thế. Khi đứng yên, A, B và C theo tỉ lệ $1 : 4 : 2$. Hãy kiểm tra một giai đoạn: từ B sang C đi $0{,}30 \times 4 = 1{,}2$, và trở về $0{,}60 \times 2 = 1{,}2$.
:::

::: figure fig:ste-ring-with-dials {fig=p4-04-ring-with-dials width=1 interactive=ring-with-dials}
Hãy đặt năm hằng số. Hằng số thứ sáu không còn là của bạn nữa: hình tính ra giá trị mà cái vòng đòi hỏi, và các lượng khi đứng yên. Các mũi tên rộng bằng các dòng.
:::

Ai khớp sáu hằng số cho một vòng mà quên điều này thì đã chế tạo ra một cỗ máy chạy mãi mãi, trên giấy.

## Lúc đầu và lúc cuối {#sec:ste-start-and-end}

Có một chỗ dùng của tất cả những điều này trở lại trong hầu hết các chương. Khi phản ứng $\ce{A <=> B}$ mới bắt đầu thì chưa có B, và độ dốc chỉ cho thấy hằng số của chiều thuận. Gần cuối, khoảng cách đến chỗ đứng yên co lại như $e^{-(k_1 + k_{-1})t}$, nên đoạn này cho thấy *tổng* của hai hằng số. Nếu bạn bắt đầu từ B nguyên chất thì độ dốc đầu tiên khác đi, nhưng đoạn cuối vẫn thế.

::: figure fig:ste-start-and-end {fig=p4-04-fast-start-slow-end width=1}
Phản ứng $\ce{A <=> B}$ với $k_1$ = 0,12 và $k_{-1}$ = 0,03 mỗi phút, từ A nguyên chất và từ B nguyên chất. Bên trái là phần B. Bên phải là khoảng cách đến giá trị cuối, trên một trục luỹ thừa của mười: cả hai đường thẳng có độ dốc 0,15 mỗi phút. Tính với các hằng số tự đặt ra.
:::

::: check chk:forward-and-back
1. Ở trạng thái cân bằng, tốc độ chiều thuận của một giai đoạn là 3 mmol/(L s). Tốc độ chiều nghịch là bao nhiêu, và tốc độ tổng cộng của hai chiều là bao nhiêu?
2. Một giai đoạn $\ce{A <=> B}$ có $K = 50$ và $k_{-1}$ = 0,040 mỗi giây. $k_1$ là bao nhiêu? Bạn cho thêm một chất xúc tác, và $k_1$ lớn gấp mười lần. $k_{-1}$ ra sao?
3. Hãy tìm hằng số còn thiếu ở @fig:ste-check-ring.
4. Trong một bình có đèn chiếu, các phân tử đúng là chạy vòng quanh, từ A đến B đến C rồi về A. Điều kiện nào của cân bằng chi tiết đã bị phá vỡ?
:::

::: figure fig:ste-check-ring {fig=p4-04-check-ring width=0.8}
Cho câu hỏi 3 của phần kiểm tra. Một vòng có năm hằng số đã biết, tính bằng 1/s. Các số tự đặt ra.
:::

Vậy một giai đoạn có một định luật, một danh sách có các phương trình, còn chiều thuận và chiều nghịch thì gắn với nhau. Bây giờ hãy quay lại. Bạn có định luật, từ một phép đo. Từ đó bạn đọc được bao nhiêu về danh sách?
