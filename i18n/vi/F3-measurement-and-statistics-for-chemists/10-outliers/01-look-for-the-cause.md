---
title: Tìm nguyên nhân
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/01-look-for-the-cause.md
source_hash: 9ea63a97
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi tính toán, có một từ cần được nói rõ nghĩa.

::: definition def:odd-outlier (Giá trị bất thường) {lean="none: một từ chỉ chỗ đứng trong một bộ số, không có ranh giới cố định"}
**Giá trị bất thường** là một số đọc nằm xa phần lớn các số đọc khác trong cùng bộ của nó.
:::

Các nhà thống kê dùng từ này như thế [@anscombe1966, page 141], và nó chỉ cho biết số đọc nằm ở đâu. Nó không nói rằng số đọc ấy sai, và cũng không nói xa bao nhiêu thì gọi là xa. Vậy "giá trị bất thường" không phải là một lời phán. Nó là một câu hỏi: ở đây đã xảy ra chuyện gì? @fig:odd-three-views cho thấy loại bột mì với một câu trả lời có thể có.

::: figure fig:odd-three-views {fig=f3-10-three-views-outlier width=1}
Một giá trị bất thường nhìn theo ba cách. (a) Điều có thể đã xảy ra: bình cuối cùng trong các bình này đựng một mẫu khác với mẫu ghi trên nhãn. Các bình là hình vẽ minh hoạ, và không ai biết loại bột kia có gặp tai nạn như thế không. (b) Đám đông 24 kết quả, trên một thang mà mỗi bậc là 2 lần. (c) Một giá trị duy nhất làm gì với trung bình. Dữ liệu: [@possolo2015, example E22].
:::

## Nguyên nhân để lại dấu vết {#sec:odd-causes}

Máy tính bỏ túi không trả lời được câu hỏi này. Sổ ghi thí nghiệm thì thường trả lời được. @fig:odd-causes cho thấy năm nguyên nhân, và mỗi nguyên nhân để lại dấu vết riêng.

::: figure fig:odd-causes {fig=f3-10-causes-of-a-far-value width=1}
Năm nguyên nhân của một giá trị nằm xa và dấu vết chúng để lại, cùng trường hợp thứ sáu không có dấu vết. Mọi con số đều do chúng tôi đặt ra.
:::

*Viết nhầm.* Hai chữ số đổi chỗ, hoặc dấu phẩy dời chỗ. Màn hình của máy đã hiện số đúng, nên máy nào có bộ nhớ hay máy in thì vẫn còn số ấy. Hãy tìm ở đó trước.

*Trục trặc trong lúc đo.* Một bọt khí thoát khỏi đầu buret, một giọt chảy xuống mặt ngoài của bình, một tờ giấy lọc bị rách. Nhà hoá học thấy ngay lúc ấy, và một giờ sau thì không ai nhớ. Dấu vết chỉ còn nếu nó được ghi lại ngay.

*Nhầm mẫu.* Hai bình đã đổi chỗ cho nhau. Khi đó có hai giá trị lạ chứ không phải một, và giá trị này nằm ở chỗ của giá trị kia. Nếu thấy một giá trị nằm xa trong một bộ, hãy tìm bạn của nó trong bộ kế tiếp.

*Máy đo.* Máy còn lạnh, hoặc đã trôi. Khi đó mẫu chuẩn đã biết, đọc trước và sau, cũng bị lệch.

*Chính vật được đo.* Đây là nguyên nhân người ta hay quên. Một thìa quặng có thể chứa một hạt vàng, còn thìa bên cạnh không có hạt nào. Khi đó giá trị nằm xa là thật, và gạch bỏ nó là vứt vàng đi. Dấu vết: phân tích lại cùng mẩu ấy thì lại ra giá trị nằm xa.

Và còn có ngẫu nhiên. Hình chuông không có điểm cuối ở phía nào, nên thỉnh thoảng công việc tốt cũng cho một số đọc nằm xa. Ngẫu nhiên không để lại dấu vết.

## Chuyện dấu phẩy dời chỗ {#sec:odd-moved-point}

28,95 có phải do viết nhầm không? Ý này rất hấp dẫn. Trong @fig:odd-shifted-point, một nhà hoá học đọc 2,895 và viết 28,95.

::: figure fig:odd-shifted-point {fig=f3-10-shifted-point width=0.8}
Chuyện có thể đã xảy ra như thế nào. Chúng tôi nghĩ ra cái máy này và trang sổ này. Chỉ có số 28,95 là nằm trong bảng của uỷ ban.
:::

::: example ex:odd-point (Dấu phẩy đáng giá bao nhiêu)
Sửa giá trị ấy hay gạch bỏ nó thì khác nhau bao nhiêu?

24 kết quả cộng lại được \qty{102.73}{\micro g/g}, nên trung bình là $102{,}73/24 = 4{,}28$. Bỏ 28,95 thì 23 kết quả kia cộng lại được 73,78, và trung bình là $73{,}78/23 = 3{,}208$. Thay nó bằng 2,895 thì tổng là 76,675, và trung bình là $76{,}675/24 = 3{,}195$.

Vậy hai cách khác nhau khoảng 0,01 µg/g. 23 kết quả phân tán với $s = 0{,}69$, nên trung bình của chúng có độ không đảm bảo $0{,}69/\sqrt{23} = 0{,}14$, gấp hơn mười lần chừng ấy. Sửa số chẳng được lợi gì. Nhưng nó có cái giá của nó: một số 2,895 nằm trong bảng trông như một phép đo, mà nó là một lời đoán.
:::

Hãy kiểm tra câu chuyện bằng chính bảng số. Viết nhầm thì để lại dấu vết, và ở đây có hai dấu vết, chỉ về hai hướng ngược nhau.

*Dấu vết chống lại.* Không có kết quả nào khác có ba chữ số sau dấu phẩy. Chỉ riêng 2,895 là như thế.

*Dấu vết ủng hộ một kiểu nhầm nào đó.* Mười tám kết quả có một chữ số sau dấu phẩy, và sáu kết quả có hai. Trong @fig:odd-two-decimals, bạn thấy sáu kết quả này đứng liền nhau, ở các vị trí từ 13 đến 18. Cả 5,28 lẫn 28,95 đều nằm trong số đó. Nếu hai giá trị nằm xa không liên quan gì đến nhóm này thì bao lâu chuyện ấy mới xảy ra một lần? Hãy bốc thăm hai trong 24 kết quả. Có $24 \times 23/2 = 276$ cặp, và $6 \times 5/2 = 15$ cặp nằm trọn trong nhóm sáu. Như thế là 18 lần mới có một.

::: figure fig:odd-two-decimals {fig=f3-10-two-decimals width=1}
Các kết quả theo thứ tự của bảng. Màu nâu đỏ: sáu kết quả có hai chữ số sau dấu phẩy. Mỗi bậc trên trục đứng là 2 lần. Dữ liệu: [@possolo2015, example E22].
:::

Vậy có lẽ sáu kết quả ấy đến từ một ngày khác hay một người khác, dù danh sách được nói là đo trong cùng điều kiện. 18 lần có một thì chưa phải là bằng chứng. Hơn nữa, chúng tôi tìm ra manh mối này sau khi đã đi tìm nó, mà ai tìm đủ lâu thì cũng thấy một cái gì đó (@pit:fit-looking-for-shapes). Nhưng nó cho bạn biết phải hỏi gì trước, nếu bạn còn gọi điện được cho phòng thí nghiệm: ai đã viết sáu số này?

## Một nguyên nhân suýt bắt được {#sec:odd-second-look}

Thanh hợp kim magnesium của Chương 3 cũng có một giá trị lẻ loi, và ở đó ta biết nhiều hơn.

::: example ex:odd-magnesium (Kết quả lẻ loi 0,082)
100 kết quả của thanh hợp kim có trung bình 0,0678 phần trăm và $s = 0{,}0030$ phần trăm. Một kết quả là 0,082. Nó cao hơn trung bình $(0{,}0820 - 0{,}0678)/0{,}00304 = 4{,}7$ độ lệch chuẩn. Chỗ kim loại ấy giàu magnesium, hay nhà hoá học đã đọc nhầm máy?

Mỗi chỗ được phân tích hai lần, mỗi vòng một lần. Vậy hãy hỏi lại kim loại. Vòng thứ nhất cho 0,072 ở chỗ này, tức cao hơn trung bình 1,4 độ lệch chuẩn, không có gì đặc biệt. Nếu chỗ ấy giàu magnesium thì nó phải giàu trong cả hai vòng.

Bây giờ, với cả 50 chỗ, hãy lấy hiệu của hai kết quả, vòng thứ nhất trừ vòng thứ hai, như trong @fig:odd-magnesium-pairs. Vòng thứ hai cho kết quả thấp hơn, trung bình 0,0022 phần trăm. Ở chỗ của ta thì nó cho kết quả cao hơn 0,010. Trong 50 hiệu, không hiệu nào khác nằm xa các hiệu còn lại đến thế.
:::

::: figure fig:odd-magnesium-pairs {fig=f3-10-magnesium-pairs width=0.9}
Vòng thứ nhất trừ vòng thứ hai ở từng chỗ trong 50 chỗ, tính bằng phần nghìn của một phần trăm. Mũi tên chỉ trung bình. Chỗ có số 0,082 là chấm lẻ loi ở đầu bên trái. Dữ liệu: [@youden1984, Table 6].
:::

William Youden, người kể câu chuyện này, cho rằng nhà hoá học đã đọc nhầm máy. Ông gạch bỏ giá trị ấy, và chỗ này chỉ còn lại số 0,072 [@youden1984, pages 43 to 45]. Ông không có bằng chứng, nhưng ông có một lí do không dính dáng gì đến mong muốn có $s$ nhỏ. Nhìn lại lần thứ hai đúng chỗ ấy là công cụ tốt nhất của nhà hoá học trong việc này. Vì vậy hãy giữ phần còn lại của mẫu cho đến khi hiểu được các con số.

## Viết quy tắc trước {#sec:odd-rule-first}

Giả sử bạn đang chuẩn độ, và một bọt khí thoát khỏi đầu buret. Thể tích ra lớn hơn 0,4 mL, nên bạn gạch bỏ nó, lí do là bọt khí. Hai lần sau lại có bọt khí. Lần này thể tích hợp với các lần khác. Bạn có gạch bỏ nó không?

Nếu bạn giữ nó lại thì bọt khí không phải là lí do của bạn. Lí do là con số. Bạn đã gạch bỏ thứ mình không ưa và đem bọt khí ra làm cớ. Trong @fig:odd-rule-before, bạn thấy cùng một công việc trong hai quyển sổ.

::: figure fig:odd-rule-before {fig=f3-10-rule-before width=1}
Hai quyển sổ với cùng sáu lần chuẩn độ, mọi con số đều do chúng tôi đặt ra. Trái: quy tắc đứng phía trên các số liệu, và nó loại cả hai lần có bọt khí. Phải: không có quy tắc, và chỉ lần trông có vẻ sai bị loại.
:::

Ở bên trái, một lần đo bị bỏ vì nguyên nhân của nó, và không ai nhìn vào con số. Ở bên phải, con số quyết định. Quyển sổ ghi theo kiểu bên phải cho thấy độ phân tán nhỏ hơn độ phân tán thật của công việc. Vậy có một phép thử cho lí do của bạn. **Nếu số đọc ấy nằm ngay giữa, bạn có gạch bỏ nó không?** Nếu câu trả lời là không thì bạn chưa có lí do nào cả.

Một quy tắc về nguyên nhân, viết trước khi đo, tự nó qua được phép thử này. Ví dụ:

- Lần đo có bọt khí thì không tính.
- Số đọc đầu tiên sau khi bật máy thì không tính.
- Nếu hai số đọc khác nhau hơn 0,2 mL thì đo lần thứ ba, và cả ba đều tính.

Những quy tắc như thế là một phần của phương pháp, giống như cỡ của bình.

Còn nếu bạn không tìm thấy nguyên nhân? Khi đó bạn phải sống chung với giá trị nằm xa, và mỗi người nghĩ một cách. Một cuốn sổ tay của cục tiêu chuẩn Hoa Kỳ, viết cho các phòng thí nghiệm, nói rằng giá trị nào có lời giải thích đáng tin thì nên bỏ, còn giá trị nào không có thì nên để lại trong trung bình. Sách nói thêm rằng một số người nhiều kinh nghiệm không bao giờ gạch bỏ giá trị nào, còn những người khác thì có, vì một giá trị hỏng có thể gây hại nhiều hơn là mất một giá trị tốt [@natrella1963, page 17-1]. Mọi người đồng ý với nhau ở một điểm. Trường hợp nào cũng phải ghi giá trị ấy lại. Hãy gạch một nét mảnh qua nó để vẫn còn đọc được, và viết lí do bên cạnh.

::: pitfall pit:odd-silent-repair (Sửa trong im lặng)
Đừng bao giờ đổi một con số trong bảng vì bạn tin chắc là người ta định viết gì. Hãy ghi một lời chú: "28,95 như bản in, có lẽ là 2,895". Khi đó người đọc tự xét được. Một con số đã sửa mà không có lời chú thì không ai tìm lại được nữa, kể cả bạn.
:::

::: check chk:look-for-the-cause
1. Trong một bộ kết quả đo đồng, một kết quả quá cao. Trong bộ kế tiếp của cùng ngày, một kết quả quá thấp. Bạn tìm nguyên nhân nào trước?
2. Một học sinh viết: "24,60 mL, giá trị bất thường, không dùng." Còn thiếu gì?
3. Có người tìm thấy 0,3 g vàng trong một túi cát sông và không thấy gì trong chín túi khác. Có nên bỏ túi ấy ra khỏi trung bình không?
4. Một quy tắc nói: "Số đọc nào nằm xa trung bình hơn 0,2 mL thì bỏ." Nó được viết trước khi làm. Nó có tốt bằng quy tắc về bọt khí không?
:::

Với 28,95 thì không có sổ ghi, không có lần nhìn thứ hai và không có quy tắc nào. Còn lại chỉ có danh sách các con số. Vậy việc đầu tiên là nhìn cho ra đám số khi không có những giá trị nằm xa, và để làm thế ta cần một điểm giữa khác với trung bình.
