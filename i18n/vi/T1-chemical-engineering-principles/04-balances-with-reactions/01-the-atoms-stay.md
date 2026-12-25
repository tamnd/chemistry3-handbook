---
title: Nguyên tử thì còn
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/01-the-atoms-stay.md
source_hash: 29663707
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi giây một cái hộp nhận 100 mol nitơ và 240 mol hydrogen. Một phần trở thành ammonia. Bạn đếm những gì đi ra, và thấy 300 mol. Vậy là thiếu 40 mol. Có chỗ nào bị rò chăng?

## Phân tử hay nguyên tử? {#sec:rxb-molecules-or-atoms}

Hãy nhìn phương trình, và đếm phân tử ở hai bên:
$$ \ce{N2 + 3H2 -> 2NH3} . $$
Bốn phân tử vào, hai phân tử ra. Không có gì rò cả. Hai phân tử đã mất, và không ai tìm ra chúng, vì chúng không còn ở đâu nữa. Phản ứng không giữ nguyên các phân tử. Phân tử này bị tháo ra, và phân tử khác được ráp lại.

::: figure fig:rxb-look-here-first {fig=t1-04-look-here-first width=1}
Hãy nhìn chỗ này trước. Phân tử đi vào, những phân tử *khác* đi ra. Nguyên tử thì vẫn là những nguyên tử ấy.
:::

Thứ không bị tháo ra là nguyên tử. Phản ứng chuyển chúng từ phân tử này sang phân tử kia, chứ không làm ra hay làm mất được nguyên tử nào (@fig:rxb-look-here-first). Ở Tập P2 bạn đã dùng điều này khi cân bằng phương trình (@sec:eqp-same-atoms). Trong nhà máy, nó trở thành một dụng cụ cho các dòng, và @fig:rxb-atoms-stay cho thấy điều đó với cái hộp của ta.

::: figure fig:rxb-atoms-stay {fig=t1-04-atoms-stay width=1}
Cùng một cái hộp, đếm hai lần. Ở trên là phân tử: bốn vào, hai ra. Ở dưới là nguyên tử: hai của nitơ và sáu của hydrogen, ở cả hai bên.
:::

Hãy nói gọn trong một câu ngắn, và giữ nó cho cả chương: **nguyên tử thì còn, phân tử thì không.**

::: definition def:rxb-atom-balance (Cân bằng nguyên tử) {lean="none: một định nghĩa, không có gì để chứng minh"}
Gọi $a_\mathrm{EJ}$ là số nguyên tử của nguyên tố E trong một phân tử của chất J. Phép **cân bằng nguyên tử** nói rằng một cái hộp ở trạng thái dừng nhận vào bao nhiêu nguyên tử E thì đưa ra bấy nhiêu:
$$ \sum_\mathrm{J} a_\mathrm{EJ}\, \dot n_\mathrm{J,in} = \sum_\mathrm{J} a_\mathrm{EJ}\, \dot n_\mathrm{J,out} . $$ {#eq:rxb-atoms}
Ở đây "in" là vào, "out" là ra. Mỗi nguyên tố có một phương trình như thế.
:::

Cái tổng này trông khó hơn thực tế. Hãy đi qua bảng các dòng, từ chất này sang chất khác, nhân mỗi lưu lượng với số nguyên tử trong phân tử, rồi cộng lại. Với hydrogen của cái hộp, đó là $2 \times 240 = 480$ mol nguyên tử đi vào.

*Trạng thái dừng* vẫn là từ của Chương 3 (@def:mbl-steady-state): không có gì tích lại trong hộp. Nếu carbon bám lại trên thành dưới dạng muội than, thì carbon đi vào nhiều hơn carbon đi ra. Chỗ chênh nằm trên thành hộp.

## Hàng nào trong bảng phải khớp? {#sec:rxb-rows-that-close}

Đây là cả cái hộp, trong một giây. Các con số do chúng tôi tự nghĩ ra.

| | Vào | Ra | Có phải khớp không? |
| ---------------------- | ---: | ---: | ------------------ |
| nitơ $\ce{N2}$, mol | 100 | 80 | không |
| hydrogen $\ce{H2}$, mol | 240 | 180 | không |
| ammonia $\ce{NH3}$, mol | 0 | 40 | không |
| **tất cả phân tử, mol** | 340 | 300 | không |
| **nguyên tử N, mol** | 200 | 200 | có |
| **nguyên tử H, mol** | 480 | 480 | có |
| **khối lượng, kg** | 3,285 | 3,285 | có |

::: figure fig:rxb-rows-that-must-close {fig=t1-04-rows-that-must-close width=1}
Bảng của cái hộp, có dấu tích ở mỗi hàng phải khớp. Các hàng nguyên tử và hàng khối lượng có dấu. Các hàng phân tử thì không.
:::

Các hàng phân tử không khớp, và cũng không cần khớp (@fig:rxb-rows-that-must-close). Các hàng nguyên tử khớp, vì nguyên tử đi xuyên qua hộp. Và khối lượng cũng khớp, vì nó là khối lượng của các nguyên tử. Khi mọi nguyên tử đều khớp thì khối lượng phải khớp theo. Chiều ngược lại thì không chắc: tổng khối lượng vẫn có thể khớp trong khi hai chỗ sai che cho nhau. Chuyện này đã xảy ra với Antoine Lavoisier, khi ông viết bản kết toán cho đường biến thành rượu vang. Tổng của ông khớp hoàn toàn, nhưng thiếu một ít oxygen và thừa hydrogen (@sec:rxb-first-line).

Còn một loại hàng nữa phải khớp: chất đi xuyên qua mà *không phản ứng*. Bạn sẽ dùng nó ở @sec:rxb-chimney, nơi nitơ trong không khí giúp bạn một việc lớn.

Thế hàng của tất cả phân tử không bao giờ bằng nhau sao? Đôi khi có, do tình cờ. Trong $\ce{CH4 + 2O2 -> CO2 + 2H2O}$, ba phân tử vào và ba phân tử ra. Vì thế mà ý nghĩ sai ấy bám rất chắc: nó đúng với ngọn lửa bếp ga, rồi đến ammonia thì hỏng.

## Hai mũi tên bên trong hộp {#sec:rxb-made-and-used}

Bạn vẫn có thể tính theo chất, nếu muốn. Khi ấy bạn phải thêm hai số hạng, chính là hai số hạng của Chương 3 (@thm:mbl-general):
$$ \text{vào} + \text{tạo ra} = \text{ra} + \text{tiêu hao} . $$ {#eq:rxb-made}

::: figure fig:rxb-made-and-used {fig=t1-04-made-and-used width=1}
Cái hộp với hai mũi tên không nằm trong ống nào. Bên trong đường nét chấm, hydrogen bị tiêu hao và ammonia được tạo ra. Với nguyên tử thì không có hai mũi tên này.
:::

Với ammonia, câu ấy là $0 + 40 = 40 + 0$. Với hydrogen là $240 + 0 = 180 + 60$. Hai số hạng mới không cắt đường bao nào. Không có đồng hồ nào đo chúng, vì chúng không ở trong ống (@fig:rxb-made-and-used). Bạn chỉ biết chúng nhờ những số hạng kia.

Vậy với bài toán nào bạn cũng được chọn. Hoặc cân bằng *nguyên tử*, và hai mũi tên bên trong biến mất. Hoặc cân bằng *các chất*, rồi tìm xem cái gì được tạo ra và cái gì bị tiêu hao. @sec:rxb-one-number cho thấy hai mũi tên ấy không tự do: một con số điều khiển tất cả. Ở @sec:rxb-how-many-new bạn quyết định cách nào ngắn hơn.

## Vì sao khói nặng hơn {#sec:rxb-heavier-smoke}

::: example ex:rxb-heavier-smoke (Một kilôgam khí, và khói của nó)
*Câu hỏi.* 1,000 kg methane cháy với đúng lượng oxygen nó cần. Đó là bao nhiêu oxygen, và có bao nhiêu carbon dioxide và nước đi ra? Ta coi khí thiên nhiên là methane tinh khiết, tức là đơn giản đi một chút.

*Đường bao* đi quanh ngọn lửa. *Cơ sở tính toán* là 1,000 kg methane:
$$ n = \frac{\qty{1.000}{kg}}{\qty{0.016043}{kg/mol}} = \qty{62.33}{mol} . $$

*Từng loại nguyên tử một.* Carbon đi ra trong $\ce{CO2}$, nên có 62,33 mol chất ấy. Hydrogen đi ra trong nước. Có $4 \times 62{,}33$ mol nguyên tử H, mỗi phân tử nước có hai, nên có 124,7 mol nước. Hai chất ấy cần $2 \times 62{,}33 + 124{,}7 = 249{,}3$ mol nguyên tử O, tức là 124,7 mol $\ce{O2}$.

*Các khối lượng.*

| | Lượng | Khối lượng |
| ------------------------- | ------: | ------: |
| *vào:* methane | 62,33 mol | 1,000 kg |
| oxygen | 124,7 mol | 3,989 kg |
| *ra:* carbon dioxide | 62,33 mol | 2,743 kg |
| nước | 124,7 mol | 2,246 kg |

*Kiểm tra* bằng khối lượng, thứ ta chưa dùng đến: $1{,}000 + 3{,}989 = 4{,}989$ kg, và $2{,}743 + 2{,}246 = 4{,}989$ kg.
:::

::: figure fig:rxb-heavier-smoke-bars {fig=t1-04-heavier-smoke-bars width=1}
Các khối lượng cho một kilôgam methane. Hai thanh dài bằng nhau. Phần sẫm là phần do oxygen đem đến.
:::

Khối còn thiếu đây rồi. Nhiên liệu đem đến 1 kg, còn không khí đem đến 4 kg oxygen. Trong 2,74 kg carbon dioxide chỉ có 0,75 kg là carbon của khí đốt (@fig:rxb-heavier-smoke-bars). Còn 2,00 kg kia đi vào qua cửa lấy không khí, chẳng ai trả tiền cho nó, cũng chẳng ai để ý. Một tấn khí cho 2,74 tấn carbon dioxide, và bây giờ bạn nói được điều này mà không cần bảng nào: phân tử methane có khối lượng 16, phân tử carbon dioxide có khối lượng 44, và cứ một phân tử này thành một phân tử kia.

Trong ống khói còn nhiều hơn thế. Không khí phần lớn là nitơ, và nitơ cũng bay lên cùng với phần còn lại. @sec:rxb-enough-air sẽ đếm nó.

::: figure fig:rxb-check-what-closes {fig=t1-04-check-what-closes width=1}
Câu hỏi tự kiểm tra. Bảng các dòng của một ngọn lửa đốt hydrogen trong không khí. Những hàng nào phải khớp?
:::

::: check chk:rxb-atoms-stay
1. Trả lời câu hỏi của @fig:rxb-check-what-closes.
2. Phản ứng $\ce{2H2O -> 2H2 + O2}$ xảy ra trong một cái hộp. 10 mol nước đi vào, và phản ứng hết. Có bao nhiêu mol đi ra? Đó có phải là rò không?
3. Một khúc củi nặng 5 kg, còn tro buổi sáng nặng 50 g. Một em bé bảo phần còn lại đã biến mất, không còn gì. Nó ở đâu? Khói nhẹ hơn hay nặng hơn 4,95 kg?
4. Mỗi giờ một nồi hơi nhận 75 kg carbon, và 74 kg đi ra trong carbon dioxide. Hãy kể hai chỗ mà kilôgam cuối cùng có thể đang ở.
:::
