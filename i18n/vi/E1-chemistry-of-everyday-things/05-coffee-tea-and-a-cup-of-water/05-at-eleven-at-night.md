---
title: Lúc mười một giờ đêm
source: content/E1-chemistry-of-everyday-things/05-coffee-tea-and-a-cup-of-water/05-at-eleven-at-night.md
source_hash: b4c599ee
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người bạn uống cùng một thứ lúc bốn giờ chiều. Bây giờ là mười một giờ. Một người ngủ, còn người kia nằm thức và đếm. Ta hãy đếm cùng chị. Chị đã uống một tách cà phê lọc 200 mL, có khoảng 90 mg caffeine. Trong người chị còn bao nhiêu?

## Đi một nửa, rồi một nửa của nửa ấy {#sec:tea-half}

Gan lấy caffeine ra khỏi máu và biến đổi nó. Bạn có thể nghĩ rằng giờ nào gan cũng dọn đi cùng một số miligam, như cái bơm hút nước khỏi tầng hầm. Không phải thế. Giờ nào gan cũng lấy đi cùng một *phần*. Có nhiều thì đi nhiều, có ít thì đi ít.

::: law law:tea-halves (Mỗi lần giảm một nửa mất cùng một thời gian) {evidence=xp:tea-dose lean="none: một quy luật rút từ thực nghiệm về cơ thể; các con số là những chu kì bán huỷ đo được"}
Với những lượng caffeine của một ngày bình thường, thời gian để một nửa đi mất là như nhau, dù lúc đầu có bao nhiêu. Sau $k$ chu kì bán huỷ, còn lại $\left(\tfrac{1}{2}\right)^k$ của lượng ban đầu.
:::

::: experiment xp:tea-dose (Liều lớn hơn có lâu hơn không?)
Các nhà nghiên cứu gom số liệu của 141 bài báo, rồi so sánh những người đã dùng liều caffeine nhỏ với những người đã dùng liều lớn. Họ không thấy liều có tác dụng rõ rệt nào lên chu kì bán huỷ [@grzegorzewski2022]. Nếu gan làm việc như một cái bơm, mỗi giờ một số miligam cố định, thì liều gấp đôi phải lâu gấp đôi, và người ta sẽ thấy ngay.
:::

Một bài tổng quan cho biết chu kì bán huỷ ở người lớn khoẻ mạnh là khoảng 4 đến 5 giờ, và chúng ta tính với 5 giờ [@struniewicz2025]. @fig:tea-half vẽ tách của chị.

::: figure fig:tea-half {fig=e1-05-half-and-half-again width=1}
Một tách có 90 mg và một chu kì bán huỷ 5 h. Cứ mỗi bước 5 h thì còn lại một nửa của lượng trước đó. Đường cong bỏ qua giờ đầu tiên, lúc caffeine đi từ dạ dày vào máu.
:::

::: example ex:tea-night (Một tách, ba tách)
**Sau bảy giờ, một tách còn lại bao nhiêu?** Bảy giờ là $7/5 = 1{,}4$ chu kì bán huỷ:
$$ \qty{90}{mg} \times \left(\tfrac{1}{2}\right)^{\qty{1.4}{}} = \qty{90}{mg} \times \qty{0.379}{} = \qty{34}{mg}. $$

**Còn nếu là ba tách,** lúc tám giờ, mười hai giờ và bốn giờ chiều? Mỗi tách đi con đường riêng của nó, và lúc mười một giờ đêm bạn cộng những gì còn lại:
$$ \qty{11.3}{mg} + \qty{19.6}{mg} + \qty{34.1}{mg} = \qty{65}{mg}. $$

**Điều này cho bạn biết gì?** Tách buổi sáng gần như đã đi hết. Tách cuối cùng làm nên hơn một nửa lượng còn lại.
:::

Máy tính của bạn không có phím cho phép tính này? Sau 5 giờ còn 45 mg, và sau 10 giờ còn 22,5 mg. Bảy giờ nằm ở giữa, gần con số thứ nhất hơn. Với gian bếp thì thế là đủ.

@fig:tea-three-cups cho thấy ba tách và tổng của chúng. Hãy nhìn tổng ấy lúc tám giờ sáng hôm sau. Nó không bằng không, và tách đầu tiên của ngày mới chồng lên trên nó.

::: figure fig:tea-three-cups {fig=e1-05-three-cups-add width=1}
Ba tách 90 mg lúc tám giờ, mười hai giờ và bốn giờ chiều, với chu kì bán huỷ 5 h. Đường đậm là tổng.
:::

Trên trang web, bạn có thể đặt các tách vào một ngày, và thay đổi chu kì bán huỷ (@fig:tea-day-of-cups).

::: figure fig:tea-day-of-cups {fig=e1-05-day-of-cups width=1 interactive=day-of-cups}
Một ngày với những tách cà phê lọc lúc tám giờ sáng, mười hai giờ, bốn giờ chiều và tám giờ tối. Bạn chọn mỗi giờ có bao nhiêu tách. Con số lúc mười một giờ đêm là phần còn lại của tất cả các tách.
:::

## Tách cuối cùng lúc mấy giờ? {#sec:tea-last-cup}

@fig:tea-sleep vẽ cùng một tách vào bốn giờ khác nhau. Uống càng muộn thì lúc mười một giờ đêm còn càng nhiều.

::: figure fig:tea-sleep {fig=e1-05-sleep-line width=1}
Lúc mười một giờ đêm còn lại bao nhiêu của một tách 90 mg, với chu kì bán huỷ 5 h.
:::

Với giấc ngủ, điều đó có quan trọng không? Trong một nghiên cứu, người ta dùng 400 mg caffeine, tức là bốn hay năm tách cùng một lúc. Họ dùng nó ngay lúc đi ngủ, trước đó ba giờ, hoặc trước đó sáu giờ. Ngay cả khi cách sáu giờ, họ vẫn ngủ kém hơn so với khi dùng một liều không có caffeine [@drake2013]. Lượng ấy nhiều hơn một tách rất nhiều, nên nghiên cứu không quyết định được cho tách của bạn. Về 100 mg sát giờ đi ngủ, EFSA nói rằng nó có thể làm rối giấc ngủ của một số người lớn [@efsacaffeine2015]. Một số người, không phải tất cả. Không bảng nào biết bạn thuộc nhóm nào. @lab:tea-caffeine-day có một trang để ghi chép trong một tuần, và với nó bạn có thể bắt đầu tìm hiểu.

## Một nửa của bạn không phải của tôi {#sec:tea-your-half}

Bây giờ đến người bạn kia, người đang ngủ. @fig:tea-your-half có các chu kì bán huỷ đo được ở những nhóm người.

::: figure fig:tea-your-half {fig=e1-05-your-half-is-not-mine width=1}
Chu kì bán huỷ của caffeine ở các nhóm người, theo phần tóm tắt của ba bài báo. Vạch ngang cho thấy khoảng từ người thấp nhất đến người cao nhất, khi bài báo có ghi [@parsons1978; @knutti1981; @knutti1982].
:::

Ở 25 người lớn khoẻ mạnh, chu kì bán huỷ trung bình là 3,4 giờ, và đi từ 2 đến 5 giờ. Ở phụ nữ mang thai là 8,3 giờ, từ 3 đến 16 giờ [@knutti1981]. Trong bốn tuần cuối của thai kì, trung bình là 10,5 giờ [@knutti1982]. Đây là một lí do để các cơ quan y tế đặt một mức khác cho phụ nữ mang thai. Khói thuốc lá thì ngược lại. Ở người hút thuốc, chu kì bán huỷ là 3,5 giờ, còn ở những người khác là 6,0 giờ [@parsons1978]. Các tác giả cho rằng khói thuốc khiến gan làm ra nhiều hơn loại enzyme tháo rời caffeine. Đó không phải là lí do để hút thuốc. Thuốc tránh thai làm thời gian ấy dài ra [@grzegorzewski2022]. Ở hai bệnh nhân bị bệnh gan do rượu, con số là 60 và 168 giờ [@statland1980], mà một tuần có 168 giờ. Ở trẻ sinh non là 103 giờ, vì gan của các em chưa sẵn sàng cho việc này [@aranda1979].

::: example ex:tea-two-people (Cùng một tách trong hai người)
Cả hai người uống 90 mg lúc bốn giờ chiều. Một người có chu kì bán huỷ 3 h, người kia 8 h. **Lúc mười một giờ đêm còn bao nhiêu?**

Với người thứ nhất, bảy giờ là 2,33 chu kì bán huỷ, và còn lại $\qty{90}{mg} \times 0{,}198 = \qty{18}{mg}$. Với người thứ hai là 0,875 chu kì bán huỷ, và còn lại $\qty{90}{mg} \times 0{,}545 = \qty{49}{mg}$. Người thứ hai còn gần gấp ba lần, từ cùng một tách.
:::

Vậy câu hỏi ở đầu chương có một câu trả lời hay. Tách thì như nhau, còn hai lá gan thì không. Cũng có thể có những lí do khác, vì với cùng một lượng, người này cảm thấy mạnh còn người kia thì không.

::: pitfall pit:tea-gone (Hai chu kì bán huỷ chưa phải là hết)
Sau một chu kì bán huỷ thì đi một nửa. Sau hai chu kì bán huỷ thì chưa đi hết: còn lại một phần tư. Sau năm chu kì bán huỷ vẫn còn 3 phần trăm.
:::

::: check chk:at-eleven-at-night
1. Một tách có 80 mg, và chu kì bán huỷ là 4 h. Sau 4, 8 và 12 giờ còn lại bao nhiêu?
2. Có người uống hai tách espresso cùng một lúc thay cho một tách. Thời gian để một nửa đi mất có dài gấp đôi không?
3. Một tách lúc mười hai giờ trưa và một tách lúc sáu giờ chiều. Tách nào đáng kể hơn vào lúc mười một giờ đêm?
4. Vì sao một cái bảng không nói được bao giờ bạn ngủ thiếp đi?
:::
