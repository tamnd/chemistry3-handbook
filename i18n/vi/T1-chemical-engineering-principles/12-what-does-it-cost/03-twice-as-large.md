---
title: Lớn gấp đôi
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/03-twice-as-large.md
source_hash: d2f79f4f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngoài chợ, bạn thấy hai lọ mật ong. Lọ nhỏ có 250 g và giá 4 euro. Lọ lớn có 500 g và giá 6,50. Chẳng ai ngạc nhiên. Nhưng *vì sao* lại thế? Mật trong lọ lớn kém hơn chăng?

Vẫn là thứ mật ấy. Nhưng lọ lớn chỉ cần một cái nắp, một cái nhãn và một chỗ trên xe. Và tính cho mỗi gam mật, nó cần ít thuỷ tinh hơn. Lí do cuối là lí do thú vị, vì đó là hình học, và nó đúng với một cái lọ cũng như với một bồn chứa cao bằng ngôi nhà.

## Vỏ, và thứ bên trong vỏ {#sec:cos-wall-and-volume}

Một bồn chứa tốn bao nhiêu là do cái vỏ: thép, hàn, sơn. Nó chứa được bao nhiêu là do thể tích. Hãy làm mọi chiều dài lớn gấp đôi. Thể tích tăng $2^3 = 8$ lần, còn vỏ tăng $2^2 = 4$ lần (@fig:cos-wall-and-volume). Chứa được gấp tám mà vỏ chỉ tốn gấp bốn. Bây giờ mỗi lít chỉ cần một nửa phần vỏ.

::: figure fig:cos-wall-and-volume {fig=t1-12-wall-and-volume width=1 interactive=cos-wall}
Hai bồn cùng hình dạng. Bồn lớn rộng gấp đôi và cao gấp đôi. Tám bồn nhỏ thì đổ đầy nó, và vỏ của tám bồn ấy cộng lại tốn tấm thép gấp đôi vỏ của nó. Hãy xoay hình rồi đếm.
:::

Bây giờ bạn chỉ muốn thể tích *gấp đôi*. Mỗi chiều dài tăng theo căn bậc ba của 2, tức là 1,26 lần, còn vỏ tăng $1{,}26^2 = 1{,}59$ lần:
$$ \frac{\text{vỏ}_2}{\text{vỏ}_1} = \left(\frac{\text{thể tích}_2}{\text{thể tích}_1}\right)^{2/3} . $$

Nếu một nhà máy chỉ gồm toàn bồn vỏ mỏng thì nhà máy gấp đôi sẽ tốn gấp 1,59 lần. Nhà máy thật còn có máy bơm, đường ống, dụng cụ đo và phòng điều khiển. Phòng điều khiển cho nhà máy gấp đôi không lớn hơn chút nào. Bình chịu áp suất mà rộng hơn thì vỏ phải dày hơn, và ở đó phần tiết kiệm biến mất. Tất cả gộp lại cho một quy tắc mà người ta đã dùng từ lâu.

::: remark rem:cos-size (Quy tắc 0,6)
Khi hai nhà máy hoặc hai cái máy cùng loại chỉ khác nhau về cỡ, chi phí đầu tư của chúng gần đúng theo
$$ \frac{C_2}{C_1} = \left(\frac{\text{cỡ}_2}{\text{cỡ}_1}\right)^{\alpha}, \qquad \alpha \approx \qty{0.6}{} . $$ {#eq:cos-size}
Đây là một quy tắc kinh nghiệm, không phải một định luật. Nó đến từ việc so các hoá đơn, không đến từ một phép cân bằng.
:::

::: example ex:cos-double-size (Gấp đôi, và gấp mười)
*Câu hỏi.* Một nhà máy 1000 t mỗi ngày giá 500 triệu đô la. Theo quy tắc, nhà máy 2000 t giá bao nhiêu? Nhà máy lớn gấp 10 lần giá bao nhiêu, và tính cho mỗi tấn một ngày thì bao nhiêu?

*Gấp đôi:* $2^{0{,}6} = 1{,}52$. Vậy là 760 triệu, không phải 1000.

*Gấp mười:* $10^{0{,}6} = 3{,}98$. Tính cho mỗi tấn một ngày thì là $3{,}98/10 = 0{,}40$, tức là 40 phần trăm.

*Nhìn lại.* Đây là câu trả lời cho câu hỏi ở trang đầu chương: ít hơn gấp đôi. Mấy chữ "theo quy tắc" là một phần của câu trả lời. Với $\alpha = 0{,}8$, nhà máy gấp đôi giá 870 triệu, còn với 0,4 thì giá 660.
:::

## Quy tắc ấy tốt đến đâu? {#sec:cos-how-good}

::: figure fig:cos-cost-against-size {fig=t1-12-cost-against-size width=1}
Quy tắc ấy trên hai loại giấy. Bên trái, các bước bằng nhau, nó là đường cong ngày càng thoải. Bên phải, thang luỹ thừa của mười, nó là đường thẳng, và độ dốc là số mũ. Dải màu đi từ 0,4 đến 0,8.
:::

Có thể sai đến mức nào? Một phòng thí nghiệm Hoa Kỳ giữ một danh sách số mũ cho các bộ phận của nhà máy điện, gồm quạt, máy bơm, đường ống, bồn chứa tro và đường đi. Chúng tôi đếm được 159 con số trong các bảng của họ [@netlscaling2025]. Chúng nằm từ 0,00 đến 0,90. Có 99 số nằm giữa 0,6 và 0,8. Mười hai số nhỏ hơn 0,1: đó là những thứ mà nhà máy lớn hơn không cần cỡ lớn hơn.

Vậy 0,6 là số đoán đầu tiên tốt cho cả một nhà máy, và là số đoán kém cho một bộ phận riêng lẻ. Phòng thí nghiệm ấy còn ghi cho mỗi số mũ một khoảng cỡ. Ra ngoài khoảng ấy thì nó không đúng nữa. Hãy nhớ điều này từ Tập F2: khi một thứ lớn lên, không phải mọi phần đều lớn lên như nhau. Nói với một kĩ sư "tăng quy mô", và người ấy nghe thành "cẩn thận".

::: figure fig:cos-one-large-or-ten-small {fig=t1-12-one-large-or-ten-small width=1}
Một nhà máy 1000 t mỗi ngày, hay mười nhà máy 100 t. Theo quy tắc thì mười cái tốn gấp 2,5 lần. Những gì quy tắc không thấy thì bên nào cũng có.
:::

Một nhà máy lớn hay mười nhà máy nhỏ? Theo quy tắc, một nhà máy nhỏ giá $500 \times 0{,}1^{0{,}6} = 126$ triệu đô la, và mười cái giá 1256 triệu. Điều đó nói giúp cho nhà máy lớn. Nhưng khi nó dừng thì mọi thứ đều dừng. Ammonia của nó phải đi một quãng đường dài mới đến ruộng. Mười nhà máy nhỏ thì đứng được ngay ở nơi có ruộng, xây được lần lượt từng cái, và khi một cái phải sửa thì chín cái kia vẫn chạy. Quy tắc cho bạn biết nhà máy tốn bao nhiêu. Nó không cho bạn biết bạn cần gì.

## Quy tắc hết hiệu lực ở đâu? {#sec:cos-rule-ends}

Một cái tháp đi đến chỗ của nó trên xe tải, chui dưới những cây cầu và vòng qua những góc phố. Đến một ngày, nó quá rộng cho con đường. Khi ấy công ty phải làm hai cái nhỏ hơn, hoặc làm thêm một dãy thứ hai cho mọi thứ, gọi là một *dây chuyền* thứ hai. Ở cỡ ấy, chi phí nhảy vọt (@fig:cos-where-the-rule-ends).

::: figure fig:cos-where-the-rule-ends {fig=t1-12-where-the-rule-ends width=1}
Chi phí của một nhà máy tính cho mỗi tấn một ngày. Chúng tôi cho dây chuyền đơn lớn nhất dừng ở 3000 t mỗi ngày, một số tròn của chúng tôi. Sau đó cần hai dây chuyền, mỗi cái một nửa cỡ, và việc tiết kiệm bắt đầu lại từ đầu.
:::

Trong hình của ta, nhà máy 3000 t có một dây chuyền thì giá 967 triệu. Với hai dây chuyền 1500 t thì giá 1275 triệu.

Giới hạn ấy không cố định mãi. Nó dời đi khi có người chế tạo được cần cẩu tốt hơn, máy nén tốt hơn hay vỏ bình tốt hơn. Tháng 9 năm 1913, nhà máy ammonia đầu tiên của thế giới, ở Oppau bên sông Rhine, làm ra 30 t mỗi ngày. Năm 1991, một nhà máy của chính công ty ấy làm ra 1800 t [@appl1997]. Một báo cáo năm 2016 nói đến 3300 t trong một dây chuyền đơn [@pattabathula2016].

::: figure fig:cos-history-first-large-plants {fig=t1-12-history-first-large-plants width=1}
Lượng ammonia mỗi ngày, vẽ thành hình vuông có diện tích đúng tỉ lệ. Bên dưới là hai nhà máy mà một tác giả đã đặt cạnh nhau: năm 1940 dùng than cốc, và năm 1991 dùng khí thiên nhiên [@appl1997].
:::

Hãy nhìn hai hàng cuối của @fig:cos-history-first-large-plants. Nhà máy năm 1940 cần 1800 người và 88 GJ cho mỗi tấn. Nhà máy năm 1991 làm ra hơn gấp đôi với 100 người và 28 GJ, và nó tốn chưa đến một phần ba, tính theo tiền của cùng một năm. Một phần là nhờ cỡ, một phần là nhờ hoá học tốt hơn. Và 1700 chỗ làm đã mất. Đó có phải là một chi phí không, và của ai, là câu hỏi cho @sec:cos-line-of-the-firm.

::: figure fig:cos-check-size {fig=t1-12-check-size width=1}
Cho câu hỏi 1 ở dưới. Chi phí của ba loại thiết bị, trên giấy có thang luỹ thừa của mười.
:::

::: check chk:cos-size
1. Đọc số mũ của các đường A, B và C trong @fig:cos-check-size. Đường nào có thể là một bồn chứa, đường nào là một dãy bộ lọc nhỏ giống nhau, và đường nào là phòng điều khiển?
2. Một xưởng sữa nhỏ mua một bồn có thể tích gấp ba bồn cũ. Tính theo vỏ thì nó phải đắt gấp mấy lần?
3. Có người dùng quy tắc để ước lượng một nhà máy 5 t mỗi ngày từ một nhà máy 5000 t. Bạn nói gì?
4. Vì sao một dãy mười cái máy giống nhau có số mũ bằng 1?
:::
