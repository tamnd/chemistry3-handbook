---
title: Một con số không đổi
source: content/B3-molecular-biology-for-chemists/03-packing-two-metres/02-a-number-that-stays.md
source_hash: 8f0eb892
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai mắt của một sợi xích móc vào nhau. Bạn có thể kéo, uốn và lắc chúng, và chúng vẫn móc vào nhau. Muốn tách chúng ra, bạn phải cắt một mắt. Điều này hiển nhiên đến nỗi chẳng ai nghĩ nó là một định luật. Nhưng với một vòng DNA khép kín, nó có một hệ quả sắc bén: cái vòng mang một *con số* mà không hơi ấm nào và không lượng muối nào thay đổi được.

## Đếm các chỗ bắt chéo {#sec:pkg-count}

::: figure fig:pkg-number-stays {fig=b3-03-a-number-that-stays width=1}
Hai đường khép kín, vẽ trên mặt phẳng. Ở mỗi chỗ mà đường này vắt qua đường kia có ghi +1 hoặc −1. Một nửa của tổng là số liên kết vòng. Hình thứ hai có thêm hai chỗ bắt chéo so với hình thứ nhất, và tổng vẫn như cũ.
:::

Hãy vẽ hai mạch của một cái vòng thành hai đường khép kín trên giấy, và cho cả hai cùng một chiều. Đi đến từng chỗ mà mạch 1 bắt chéo mạch 2. Đặt một ngón tay chỉ dọc theo đường ở trên, rồi xoay nó theo lối ngắn hơn cho đến khi trùng với đường ở dưới. Nếu bạn xoay ngược chiều kim đồng hồ thì viết +1. Nếu bạn xoay theo chiều kim đồng hồ thì viết −1. Cộng lại rồi lấy một nửa.

::: definition def:pkg-linking-number (Số liên kết vòng) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Số liên kết vòng* $\mathrm{Lk}$ của hai đường khép kín là một nửa tổng các dấu ở những chỗ mà trong một hình vẽ, đường này bắt chéo đường kia. Với hai mạch của một vòng DNA, khi ta đi dọc cả hai theo cùng một chiều, nó cho biết mạch này đi quanh mạch kia bao nhiêu lần. Một chuỗi xoắn phải được đếm là dương.
:::

Vì sao lấy một nửa? Mỗi vòng trọn vẹn tạo ra hai chỗ bắt chéo. Còn vì sao cần các dấu? Nếu bạn đẩy một khúc của đường này lên trên đường kia, bạn tạo ra hai chỗ bắt chéo mới, một +1 và một −1. Hình vẽ thay đổi, còn tổng thì không. Bạn thấy điều đó ở bên phải của @fig:pkg-number-stays. Vậy **số liên kết vòng** là một tính chất của hai cái vòng, chứ không phải của hình vẽ của bạn.

::: law law:pkg-lk-stays (Con số không đổi) {lean="none: một định lí về các đường cong khép kín, ở đây được cho thấy bằng một dải giấy"}
Chừng nào cả hai mạch của một vòng DNA còn nguyên vẹn, số liên kết vòng $\mathrm{Lk}$ của nó không đổi. Nó luôn là một số nguyên.
:::

*Nguyên*, vì mạch nào cũng gặp lại chính nó sau một lượt đi quanh. Lời chứng minh có trong mọi cuốn sách về nút, và Math 3.0 có nó. Ở đây bạn có thể cầm nó trong tay: trong @lab:pkg-a-strip-with-a-turn, bạn cắt một vòng giấy dọc theo đường giữa của nó, và hai nửa vẫn móc vào nhau đúng bằng số lần bạn đã xoay dải giấy.

## Phần xoắn và phần siêu xoắn {#sec:pkg-twist-writhe}

Nhưng trên bàn đã có thứ gì đó thay đổi. Dải giấy bị xoay đã thành hình số 8, và các vòng xoay của nó biến mất. Hai con số chia nhau việc này:

$$ \mathrm{Lk} = \mathrm{Tw} + \mathrm{Wr} . $$ {#eq:pkg-lk-tw-wr}

*Tw*, *số vòng xoắn* (twist), cho biết hai mạch xoắn quanh trục của chuỗi xoắn bao nhiêu lần. *Wr*, *số vòng siêu xoắn* (writhe), cho biết trục vắt qua chính nó bao nhiêu lần: với một cuộn thon, nó gần bằng số chỗ bắt chéo, kèm theo dấu của @def:pkg-linking-number. Mỗi số có thể là 4,7 hay −2,3. Tổng của chúng thì nguyên và không đổi. Fuller và Crick đã dạy các nhà hoá học đếm như thế [@fuller1971; @crick1976].

::: figure fig:pkg-twist-to-writhe {fig=b3-03-twist-becomes-writhe interactive=twist-becomes-writhe width=1}
Một cái vòng 5250 cặp thiếu ba vòng xoắn. Khi nghỉ, nó sẽ có 500. Ba vòng xoắn còn thiếu có thể nằm trong phần xoắn hoặc trong phần cuộn, và trong hình nào tổng cũng là 497.
:::

Hãy đi qua từng bước của @fig:pkg-twist-to-writhe. Trong hình đầu, cái vòng nằm mở, và chuỗi xoắn chỉ có 497 vòng xoắn nên bị căng. Trong hình cuối, nó có đủ 500 vòng xoắn, và nó vắt qua chính nó ba lần, mỗi lần −1. *Các vòng xoắn còn thiếu dời chỗ được, nhưng không rời đi được.*

Đáng ra phải có bao nhiêu vòng xoắn? Hãy lấy số cặp chia cho 10,5. Ta gọi số này là $\mathrm{Lk}_0$, con số lúc nghỉ. Phần còn thiếu thường được cho dưới dạng một tỉ lệ, $(\mathrm{Lk} - \mathrm{Lk}_0)/\mathrm{Lk}_0$, vì một tỉ lệ thì không phụ thuộc vào kích thước của cái vòng.

::: example ex:pkg-missing-turns (Thiếu bao nhiêu?)
**Một cái vòng 5000 cặp lấy từ một vi khuẩn ra, và số vòng xoắn của nó thiếu 6 phần trăm. Nó vắt qua chính nó bao nhiêu lần, nếu mọi vòng xoắn còn thiếu đều đi vào phần cuộn?** *Trước hết là số vòng xoắn lúc nghỉ, rồi đến tỉ lệ.*

*Lúc nghỉ:* $\mathrm{Lk}_0 = 5000/10{,}5 = 476$.

*Còn thiếu:* $0{,}06 \times 476 = 29$ vòng xoắn. Vậy $\mathrm{Lk} = 447$.

*Phần cuộn:* $\mathrm{Wr} = -29$. Hai nửa của cái vòng quấn quanh nhau và tạo ra 29 chỗ bắt chéo. Giữa hai chỗ bắt chéo, mỗi nửa có $5000/(2\times29) = 86$ cặp, tức 29 nm.

*Uốn như thế có dễ không?* 29 nm ngắn hơn độ dài giữ hướng 50 nm. Vậy mỗi mẩu ngắn chỉ cong một ít, và chỉ hai đầu của cuộn phải quay ngoắt lại. Một cuộn thon thì rẻ.
:::

Sáu phần trăm là một giá trị đo được: những cái vòng lấy từ tế bào có tỉ lệ gần $-0{,}06$ [@courey1983]. Với cả một nhiễm sắc thể thì các con số trở nên lớn.

::: example ex:pkg-a-bacterium (Cả một vi khuẩn)
**DNA của *E. coli* là một cái vòng 4,64 triệu cặp [@wikipediaecoli2026]. Lúc nghỉ nó có bao nhiêu vòng xoắn, và thiếu bao nhiêu nếu thiếu 6 phần trăm?**

*Lúc nghỉ:* $4{,}64\times10^6/10{,}5 = 442\,000$ vòng xoắn.

*Còn thiếu:* $0{,}06 \times 442\,000 = 26\,500$.

*Điều đó nghĩa là gì?* Trước khi tế bào phân chia, hai mạch phải rời nhau. Khi ấy $\mathrm{Lk}$ phải giảm từ 415 000 xuống *không*. Không được sót lại vòng xoắn nào, và lắc cũng chẳng ích gì. Một tế bào chép cái vòng của nó thì cần có kẻ cắt.
:::

## Cắt, cho qua, khép lại {#sec:pkg-cut-pass-close}

::: figure fig:pkg-cut-pass-close {fig=b3-03-cut-pass-close width=1}
Bốn khung hình của một mạch nằm trên một enzyme. Enzyme cắt nó và giữ lấy đầu cắt. Mạch kia đi qua khe. Khe được khép lại. Cả hai mạch lại nguyên vẹn như trước, và số liên kết vòng đã thay đổi một đơn vị.
:::

::: definition def:pkg-topoisomerase (Topoisomerase) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Topoisomerase* là một enzyme thay đổi số liên kết vòng của DNA. Nó cắt một mạch hoặc cả hai, giữ lấy đầu cắt, cho DNA đi qua hoặc xoay, rồi khép chỗ cắt lại.
:::

Năm 1971, James Wang tìm ra **topoisomerase** đầu tiên trong *E. coli* [@wang1971; @wikipediatopoisomerase2026]. Nó làm mất đi các vòng xoắn còn thiếu, mỗi lần một vòng. Cái tên nói đúng việc nó làm. Hai cái vòng có cùng các chữ nhưng khác $\mathrm{Lk}$ thì có cùng các nguyên tử và cùng các liên kết. Chúng vẫn là đồng phân của nhau, vì bạn không thể biến cái này thành cái kia mà không làm đứt một liên kết. *Topo-* là từ dùng cho loại khác biệt này.

Có hai họ. Các enzyme *loại I* cắt một mạch và thay đổi $\mathrm{Lk}$ một đơn vị, hoặc để mạch bị cắt xoay vài vòng. Các enzyme *loại II* cắt cả hai mạch, cho cả một chuỗi xoắn kép đi qua rồi khép lại. Hãy nhìn một cuộn, ở chỗ phần này nằm trên phần kia. Cho phần trên đi qua phần dưới, và chỗ bắt chéo đổi từ +1 thành −1. Số vòng siêu xoắn giảm hai đơn vị. Vậy loại II thay đổi $\mathrm{Lk}$ theo từng nấc *hai* đơn vị.

Một enzyme loại II, tên là *gyrase*, làm việc ngược dốc. Nó lấy bớt vòng xoắn ra khỏi một cái vòng đang nghỉ và lên dây cho lò xo, mỗi lượt hai vòng xoắn, và trả bằng ATP [@wikipediagyrase2026]. Các vòng xoắn còn thiếu của một vi khuẩn từ đó mà ra. Những enzyme khác thì để lò xo chùng xuống.

## Vì sao vết cắt không cần nhiên liệu {#sec:pkg-no-fuel}

Cắt một chuỗi phosphate thì tốn ít: nước làm việc ấy mà còn được lợi. Khép nó lại thì tốn nhiên liệu. Vậy bạn sẽ nghĩ rằng vết cắt nào cũng phải được trả tiền khi hàn lại. Enzyme của Wang chẳng cần ATP nào. Sao lại có thể như thế?

::: figure fig:pkg-tyrosine {fig=b3-03-oh-of-tyrosine width=1}
Các mũi tên của lúc cắt và lúc khép. Oxygen của một tyrosine chiếm chỗ của một oxygen thuộc phân tử đường ở phosphorus. Trên đường về, oxygen của đường lấy lại chỗ ấy. Không có nước nào tham gia.
:::

Hãy đi theo các mũi tên của @fig:pkg-tyrosine. Một tyrosine của enzyme có một nhóm $\ce{-OH}$ trên vòng của nó. Oxygen của nhóm này tấn công phosphorus, và oxygen của phân tử đường rời đi cùng với các electron của liên kết. *Một liên kết giữa phosphorus và oxygen đứt, và một liên kết cùng loại hình thành.* Mạch đã bị cắt, nhưng đầu của nó treo trên enzyme. Khi DNA đã đi qua, oxygen của đường tấn công và tyrosine rời đi. Một cuộc đổi chỗ như thế gọi là *phản ứng chuyển ester*. Theo cả hai chiều, nó hầu như không tốn gì, vì sổ sách cân bằng ở từng bước. Bạn sẽ gặp lại đúng mẹo này ở chỗ cắt nối RNA (@sec:rnp-first-step).

Nước thì sẽ làm cho vết cắt không quay lại được. Enzyme giữ cho nước ở xa và không bao giờ buông đầu cắt ra. Ở loại I của vi khuẩn và ở loại II, enzyme giữ đầu 5′, còn ở những enzyme loại I khác thì nó giữ đầu 3′ [@wikipediatopoisomerase2026].

::: check chk:pkg-count-lk
::: figure fig:pkg-check-lk {fig=b3-03-check-count-lk width=1}
Ba cặp đường khép kín. Các mũi tên cho thấy chiều của mỗi đường.
:::

1. Số liên kết vòng của mỗi cặp trong @fig:pkg-check-lk là bao nhiêu? Trước hết hãy ghi dấu cho các chỗ bắt chéo.
2. Một cái vòng có $\mathrm{Lk} = 300$ và $\mathrm{Tw} = 304$. Số vòng siêu xoắn của nó là bao nhiêu?
3. Cái vòng ở câu 2 ấm lên, và số vòng xoắn của nó giảm xuống 303. Điều gì xảy ra với $\mathrm{Lk}$ và với $\mathrm{Wr}$?
4. Một enzyme đổi $\mathrm{Lk}$ của một cái vòng từ 300 thành 302. Nó có thể thuộc loại nào?
:::
