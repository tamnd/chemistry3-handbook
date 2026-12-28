---
title: Vì sao nhà máy thường lớn
source: content/T4-industrial-chemistry/02-feedstocks-and-the-product-tree/02-why-plants-are-large.md
source_hash: 15917368
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lò bánh mì phục vụ một góc thành phố. Vì sao chẳng thành phố nào có một nhà máy ethene nhỏ của riêng mình? Lí do nằm ở những bức tường.

## Cái bồn và lớp vỏ của nó {#sec:fed-vessel-and-skin}

Bạn cần chứa một ít chất lỏng. Bạn có thể mua tám cái bồn nhỏ, hoặc một cái bồn rộng gấp đôi và cao gấp đôi (@fig:fed-vessel-and-skin). Hai cách chứa được như nhau.

::: figure fig:fed-vessel-and-skin {fig=t4-02-a-vessel-and-its-skin width=1}
Tám bồn nhỏ và một bồn lớn có cùng thể tích. Các thanh bên dưới cho thấy diện tích của toàn bộ thành bồn. Bồn lớn chỉ cần một nửa.
:::

Bạn trả tiền cho thép chứ không trả cho khoảng trống bên trong. Nếu mỗi chiều tăng gấp đôi thì thể tích lớn lên $2^3 = 8$ lần. Thành bồn lớn lên $2^2 = 4$ lần. Vậy bồn lớn chứa bằng tám bồn nhỏ mà chỉ cần một nửa thành bồn. Tập T1 đã xem điều này theo lời của nó (@sec:cos-wall-and-volume).

Với nhiều bộ phận của nhà máy, thành bồn còn chưa phải là cả câu chuyện. Một cái bơm lớn cần một động cơ, một công tắc và một người trông coi. Một cái bơm nhỏ cũng thế.

## Quy tắc 0,6 {#sec:fed-six-tenths}

Những người xây nhà máy đã so các hoá đơn của mình từ lâu. Tháng 12 năm 1947, Roger Williams của hãng DuPont công bố điều rút ra được: chi phí lớn lên gần đúng theo cỡ với số mũ 0,6 [@wikipediaeconomiesofscale2026]. Tập T1 ghi quy tắc ấy ở @rem:cos-size, kèm một lời cảnh báo. Đó là một quy tắc kinh nghiệm. Nó đến từ các hoá đơn chứ không từ một định luật của tự nhiên.

Cái ta cần ở đây là chi phí mà *mỗi tấn* phải gánh. Hãy chia chi phí cho cỡ, và số mũ đổi từ 0,6 thành $0{,}6 - 1 = -0{,}4$:

$$ \frac{\text{chi phí cho mỗi tấn}_2}{\text{chi phí cho mỗi tấn}_1} = \left(\frac{\text{cỡ}_2}{\text{cỡ}_1}\right)^{-\qty{0.4}{}}. $$ {#eq:fed-cost-each-tonne}

Dấu trừ nói lên tất cả: cỡ lớn hơn, một tấn tốn ít hơn.

::: figure fig:fed-cost-against-size {fig=t4-02-cost-against-size width=1 interactive=fed-cost-against-size}
Trái: chi phí của cả nhà máy theo cỡ của nó. Đường đứt là trường hợp chi phí lớn lên đúng theo cỡ. Phải: chi phí đầu tư mà một tấn phải gánh, lấy nhà máy nhỏ làm 100 phần trăm.
:::

::: example ex:fed-twice-as-large (Lớn gấp đôi, và gấp mười)
*Câu hỏi.* Một nhà máy 100 000 t mỗi năm tốn 100 triệu đô la, giá do chúng tôi tự nghĩ ra. Một nhà máy 200 000 t tốn bao nhiêu, và một nhà máy 1 000 000 t? Mỗi tấn sản lượng một năm phải gánh bao nhiêu tiền đầu tư?

*Kế hoạch.* Dùng số mũ 0,6 cho nhà máy. Rồi chia cho số tấn.

*Cỡ gấp đôi.* $2^{0{,}6} = 1{,}52$, vậy nhà máy tốn 152 triệu đô la. Cho mỗi tấn một năm là 760 đô la. Nhà máy nhỏ cần 1000 đô la.

*Cỡ gấp mười.* $10^{0{,}6} = 3{,}98$, vậy 398 triệu đô la. Cho mỗi tấn một năm là 398 đô la.

*Trả lời.* Mỗi tấn gánh 76 phần trăm khi cỡ gấp đôi, và 40 phần trăm khi cỡ gấp mười.

*Nhìn lại.* @eq:fed-cost-each-tonne cho cùng kết quả chỉ trong một bước: $2^{-0{,}4} = 0{,}76$ và $10^{-0{,}4} = 0{,}40$. Lần gấp đôi đầu tiên tiết kiệm 24 trong 100 đô la. Bước gấp mười tiết kiệm 60. Vậy mỗi lần gấp đôi tiếp theo tiết kiệm được ít đô la hơn lần trước, tuy lần nào nó cũng bớt đi đúng 24 phần trăm.
:::

Đây chỉ nói về chi phí *đầu tư*. Nguyên liệu cho một tấn thì ở nhà máy lớn hay nhỏ cũng tốn gần như nhau. Nếu nguyên liệu đầu vào chiếm phần lớn hoá đơn thì nhà máy lớn hơn chẳng giúp được mấy.

## Cái gì chặn đà lớn lên? {#sec:fed-what-stops}

Nếu lớn hơn bao giờ cũng rẻ hơn, sao không có một nhà máy duy nhất cho cả Trái Đất? Có bốn thứ cản đường (@fig:fed-what-stops).

::: figure fig:fed-what-stops {fig=t4-02-what-stops-the-growth width=1}
Bốn giới hạn: một bộ phận không lọt qua đường, một bộ phận không cần cẩu nào nhấc nổi, một đống hàng không ai mua, và một lần dừng làm mọi người dừng theo.
:::

*Con đường và cái cần cẩu.* Một cái tháp hay một thiết bị phản ứng được làm trong xưởng rồi chở đến chỗ của nó. Nó phải chui qua gầm cầu, phải rẽ qua các góc đường, và phải có cần cẩu nhấc nó lên. Từ một cỡ nào đó trở đi, bạn phải dựng hai cái cạnh nhau. Hai cái máy như nhau tốn gấp đôi một cái, và quy tắc hết hiệu lực ở đó (@sec:cos-rule-ends).

*Người mua.* Số tấn làm ra phải tìm được người nhận. Một chất khí như ethene khó gửi đi xa, nên người mua nó ngồi ở đầu kia của một đường ống. Một nhà máy chạy nửa công suất vẫn trả tiền cho cả bức tường mà chỉ bán được nửa số tấn.

*Rủi ro.* Nếu một nhà máy nuôi cả một vùng mà nó dừng, thì mọi thứ phía sau cũng dừng. Và một nhà máy lớn thì chứa nhiều thứ nó làm ra. Nếu thứ ấy cháy hoặc gây độc, cỡ lớn quay lại chống bạn. Chương 14 nói về chuyện này.

Vậy cỡ tốt nhất nằm ở chỗ mà lần gấp đôi tiếp theo tiết kiệm được ít hơn cái giá của quãng đường dài hơn và rủi ro lớn hơn. Với nhiều nhà máy, đó là một cỡ lớn. Nhưng không phải lớn vô tận.

::: check chk:why-plants-are-large
1. Một cái bồn được làm rộng gấp ba và cao gấp ba. Thể tích và thành bồn lớn lên thế nào?
2. Một nhà máy được xây với cỡ bằng *một nửa* nhà máy bên cạnh. Mỗi tấn của nó phải gánh nhiều tiền đầu tư hơn bao nhiêu? Dùng số mũ 0,6.
3. Một hãng xây hai nhà máy như nhau cạnh nhau thay cho một nhà máy lớn gấp đôi. Số mũ nào hợp với chi phí của chúng?
4. Với một sản phẩm nọ, 95 phần trăm chi phí của một tấn là nguyên liệu đầu vào. Nhà máy lớn nhất có thắng nhiều không?
:::
