---
title: Khi súp làm tín hiệu yếu đi
source: content/A1-quantitative-analysis/11-calibration/04-when-the-soup-dims-the-light.md
source_hash: a2aae299
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ chất màu nằm trong nước, trong các cốc cũng như trong mẫu. Mẫu thật là những món súp. Trong súp có chất béo, muối, protein, và những mẩu gì đó không ai gọi tên được. Bạn có một cái thước làm trong nước. Trong súp nó có còn vừa không?

Ở đầu chương bạn đã đoán. Một món súp có 2,0 mg/L chất màu vàng, và một thứ gì đó trong súp làm tín hiệu của nó yếu đi một phần năm. Hãy lấy mẩu giấy của bạn ra.

## Cùng chất màu, độ dốc khác {#sec:cal-matrix}

Trong nước, mỗi miligam chất màu trong một lít cho tín hiệu 0,050. Trong món súp này nó cho ít hơn một phần năm, 0,040. Vậy 2,0 mg/L cho $2{,}0 \times 0{,}040 = 0{,}080$. Bạn đem độ cao này đến đường thẳng của nước, và ở đó nó ứng với $0{,}080/0{,}050 = 1{,}60$ mg/L. (Để các con số được dễ, chúng tôi đã trừ sẵn số chỉ của mẫu trắng.)

Bạn tìm được 1,60, còn trong súp có 2,0. Thiếu một phần năm, và không có gì báo cho bạn. Đường thẳng của nước thì hoàn hảo, và phần dư của nó không có hình cung. Thanh của kết quả ngắn, 0,03 mg/L. Lần đo sau lại cho 1,60, và lần sau nữa cũng thế (@fig:cal-soup-dims).

::: figure fig:cal-soup-dims {fig=a1-11-soup-dims-the-light width=1}
Một lượng chất màu, hai độ dốc. Tín hiệu của súp được đem đến đường thẳng làm trong nước, và nó đi xuống ở sai chỗ.
:::

::: definition def:cal-matrix-effect (Ảnh hưởng của nền mẫu) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
*Nền mẫu* là mọi thứ có trong mẫu, trừ chất mà bạn đo. **Ảnh hưởng của nền mẫu** là một thay đổi trong tín hiệu của chất ấy do nền mẫu gây ra.
:::

Trong tiếng Anh, nền mẫu được gọi là *matrix*, cùng một từ với các ma trận, tức là những bảng số, của Tập F3. Hai thứ ấy không dính dáng gì đến nhau. Matrix ở đây là một từ cổ chỉ cái nền mà một vật nằm trong đó. Súp là cái nền của chất màu.

## Súp làm gì với các phân tử {#sec:cal-why-slope}

Làm sao một món súp có thể làm một chất màu yếu đi? Có nhiều cách, và mỗi phương pháp có cách của riêng nó. @fig:cal-why-slope cho thấy cách mà chúng tôi nghĩ đến ở đây.

::: figure fig:cal-why-slope {fig=a1-11-why-the-slope-changes width=1}
Hai cái hộp nhỏ, mỗi hộp có 20 phân tử chất màu. Trong nước, tất cả đều tự do. Trong súp, một bạn cặp giữ bốn phân tử, và một phân tử chất màu bị giữ thì ở đây không cho tín hiệu. Phía dưới là cùng món súp ấy với lượng chất màu gấp đôi.
:::

Trong súp có một bạn cặp, có lẽ là một protein, liên kết với chất màu. Một phân tử bị giữ thì không lấy đi ánh sáng ở màu mà bạn đo. Chất màu đi qua đi lại giữa trạng thái tự do và trạng thái bị giữ, và đó là một cân bằng như những cân bằng ở Chương 4. Nếu bạn cặp P có dư thì nồng độ tự do $[\mathrm{P}]$ của nó hầu như không thay đổi. Khi ấy tỉ phần tự do là
$$ \frac{[\text{tự do}]}{[\text{tự do}] + [\text{bị giữ}]} = \frac{1}{1 + K\,[\mathrm{P}]} , $$ {#eq:cal-free-share}
với $K$ là hằng số của sự liên kết. Để tỉ phần là 0,80 thì bạn cần $K[\mathrm{P}] = 0{,}25$.

Hãy nhìn xem phương trình này *không* có gì. Nó không có lượng chất màu. Nhiều chất màu gấp đôi thì có số phân tử tự do gấp đôi, và cứ năm phân tử vẫn có bốn phân tử tự do. Vậy súp không làm lần hiệu chuẩn rối tung lên. Nó làm ra một đường thẳng khác, với độ dốc khác. Điều này không hay cho đường thẳng của nước, và ở mục sau nó sẽ cứu bạn.

Cũng hãy ghi nhớ điều kiện. Khi chất màu không còn hiếm so với bạn cặp của nó thì bạn cặp cạn dần. Khi ấy tỉ phần tự do tăng lên, và đường của súp cong đi.

Những phương pháp khác có những lí do khác. Trong ngọn lửa, một muối có thể giữ một kim loại trong những hạt không chịu rã ra. Trong một ống tiêm, một mẫu đặc chảy chậm hơn. Ảnh hưởng cũng có thể đi theo chiều ngược lại, và khi ấy bạn tìm được nhiều hơn lượng có thật. Bạn không cần biết lí do mới nhận ra ảnh hưởng. Bạn cần một phép thử.

## Dời hay nghiêng? {#sec:cal-tilt}

Trước hết hãy tách riêng hai điều mà người ta hay lẫn với nhau. @fig:cal-shift-tilt đặt chúng cạnh nhau.

**Dời.** Món súp có màu của riêng nó. Nó cộng thêm cùng một độ cao, chẳng hạn 0,030, dù có nhiều hay ít chất màu. Đường thẳng dời lên trên và giữ nguyên độ dốc. Một *mẫu trắng bằng súp*, tức là súp không có chất màu, cho thấy con số 0,030 ấy, và bạn trừ nó đi. Thế là mọi chuyện ổn.

**Nghiêng.** Món súp nhân mỗi tín hiệu với một số, ở đây là 0,80. Đường thẳng quay quanh đầu dưới của nó. Một mẫu trắng bằng súp *không cho thấy gì cả*, vì một phần năm của không vẫn là không. Ở đây không có gì để trừ đi.

::: figure fig:cal-shift-tilt {fig=a1-11-shift-or-tilt width=1}
Hai cách mà một món súp làm thay đổi đường thẳng của nước (màu xám). Bên trái, nó cộng thêm một độ cao. Bên phải, nó làm đường thẳng quay đi. Một mẫu trắng bằng súp tìm ra cách thứ nhất và không tìm ra cách thứ hai.
:::

Đó là câu trả lời cho điều bạn đoán ở đầu chương: 1,60 mg/L, ít hơn một phần năm. Nếu bạn viết "ít hơn" thì bạn đúng. Nếu bạn viết "một mẫu trắng sẽ cho thấy điều đó" thì có rất nhiều người cũng nghĩ như bạn, và bây giờ bạn biết vì sao nó không cho thấy.

Nhiều mẫu làm cả hai. Cũng không sao, miễn là bạn làm hai phép thử: một mẫu trắng cho phần dời, và một lần thêm đã biết cho phần nghiêng.

## Một lần thêm đã biết {#sec:cal-one-addition}

Làm sao tìm ra phần nghiêng khi bạn không biết trong súp có gì? Hãy hỏi món súp một câu mà bạn đã biết câu trả lời.

::: example ex:cal-one-addition (Hai miligam có đến nơi không?)
Một cốc súp cho tín hiệu 0,080. Vào một cốc thứ hai của cùng món súp ấy, bạn thêm 2,0 mg/L chất màu do chính bạn cân. Cốc thứ hai cho 0,160. Có được dùng đường thẳng của nước không?

*Điều phải xảy ra.* Nếu súp không làm gì thì thêm 2,0 mg/L sẽ cho thêm $2{,}0 \times 0{,}050 = 0{,}100$.

*Điều đã xảy ra.* Bước tăng là $0{,}160 - 0{,}080 = 0{,}080$. Bạn cho vào 2,0 mg/L, và đường thẳng của nước tìm lại được $0{,}080/0{,}050 = 1{,}60$ trong số đó. Đó là 80 phần trăm.

*Có hợp lí không?* Có thể là do phân tán không? Một bước tăng là hiệu của hai số chỉ, mỗi số có 0,0012, nên nó không chắc chắn đến $\sqrt{2} \times 0{,}0012 = 0{,}0017$. Đó là 2 phần trăm của bước tăng. Phần thiếu 20 phần trăm lớn gấp mười lần thế. Vậy nó là thật, và không được dùng đường thẳng của nước.
:::

Phần mà bạn tìm lại được của một lượng thêm đã biết gọi là *độ thu hồi*. Ở đây nó là 80 phần trăm. Bạn đã gặp từ này ở Chương 2, nơi một phần của chất bị mất trên đường đi đến dung dịch trong suốt. Ở đó các phân tử đã mất. Ở đây tất cả vẫn nằm trong cốc, và một số trong chúng không lên tiếng. @fig:cal-one-addition cho thấy hai bước tăng. Một con số không phân biệt được hai trường hợp ấy, và với phép thử đầu tiên thì nó không cần làm thế. Một độ thu hồi không gần 100 phần trăm nghĩa là dừng lại.

::: figure fig:cal-one-addition {fig=a1-11-one-known-addition width=1}
Phép thử với một lần thêm. Chất màu thì như nhau, và bước tăng trong súp ngắn hơn bước tăng trong nước.
:::

Nên thêm bao nhiêu? Khoảng bằng lượng đã có sẵn, hoặc gấp đôi lượng ấy. Nếu bạn chỉ thêm một phần mười của nó thì bước tăng chìm mất trong độ phân tán. Nếu bạn thêm nhiều gấp năm mươi lần thì bạn thử món súp với một lượng mà không ai sẽ đo bao giờ.

Và hãy làm việc ấy với món súp *thật*, với mỗi loại mẫu mới. Một món súp cà chua không nói gì về một món súp đậu.

Nếu phép thử không đạt thì có lối ra không? Có ba lối.

- *Làm cho nền mẫu yếu đi.* Pha loãng súp mười lần, nếu tín hiệu chịu được. Khi ấy bạn cặp cũng hiếm đi mười lần. Trong trường hợp của ta, $K[\mathrm{P}]$ giảm từ 0,25 xuống 0,025, và 98 phần trăm chất màu là tự do.
- *Làm các mẫu chuẩn trong cùng một cái nền.* Nếu bạn có súp không có chất màu, hãy làm mọi mẫu chuẩn trong đó. Cách này tốt, và thường thì không có món súp như thế. Bạn mua ở đâu ra nước sông không có chì, của đúng con sông ấy?
- *Dùng chính mẫu làm cái nền của nó.* Cách này thành công ngay cả khi bạn không biết gì về món súp. Đó là mục sau.

::: check chk:cal-shift-or-tilt
@fig:cal-check-shift-tilt cho thấy bốn mẫu. Trong mỗi hình, đường xám được làm trong nước, và đường đỏ được làm trong nền mẫu.

1. Gọi tên cho mỗi cặp: không có gì, dời, nghiêng, hay cả hai.
2. Trong trường hợp nào của bốn trường hợp thì một mẫu trắng bằng nền mẫu sửa được tất cả?
3. Trong trường hợp nào của bốn trường hợp thì một lần thêm đã biết cho 100 phần trăm, dù mẫu vẫn bị đọc sai?
4. Ở D đường đỏ nằm trên đường xám. Kết quả từ đường thẳng của nước quá lớn hay quá nhỏ?
:::

::: figure fig:cal-check-shift-tilt {fig=a1-11-check-shift-or-tilt width=1}
Dùng cho phần kiểm tra. Bốn mẫu với đường thẳng làm trong nước (màu xám) và trong nền mẫu (màu đỏ).
:::
