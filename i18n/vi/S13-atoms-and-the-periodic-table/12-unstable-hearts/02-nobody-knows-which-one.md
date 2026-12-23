---
title: Không ai biết là hạt nào
source: content/S13-atoms-and-the-periodic-table/12-unstable-hearts/02-nobody-knows-which-one.md
source_hash: 106bc40f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ chúng ta mở cái hộp của phần dự đoán. @fig:dec-sixteen-atoms-four-runs có bốn hộp, và hộp nào cũng bắt đầu với 16 nguyên tử. Chu kì bán rã là một giờ.

::: figure fig:dec-sixteen-atoms-four-runs {fig=s13-12-sixteen-atoms-four-runs width=1}
Bốn lần chạy, mỗi lần 16 nguyên tử. Một vòng tròn có chấm là một nguyên tử đã phân rã. Một chương trình máy tính đã chọn các phân rã một cách ngẫu nhiên.
:::

Sau hai giờ còn lại 2, 2, 3 và 5 nguyên tử. Không hộp nào trong bốn hộp có đúng bốn. Vậy câu trả lời cuối là đúng: chưa đến một trong bốn hộp còn lại đúng bốn nguyên tử. Nhưng con số thường ở đâu đó gần bốn. Trong 86 trên 100 hộp, nó nằm từ 2 đến 6.

Hình này sai về các nguyên tử của một mẫu thật. Chúng không ngồi thành hàng, và có nhiều nguyên tử hơn thế rất nhiều. Nó đúng về sự ngẫu nhiên.

Hãy nhìn cả các vị trí nữa. Mỗi hộp mất những nguyên tử khác nhau. Có ai nói trước được nguyên tử nào sẽ đi tiếp không? Không, và dụng cụ tốt hơn cũng không giúp gì. Hai hạt nhân francium-223 giống nhau ở mọi thứ có thể đo. Một hạt phân rã bây giờ, còn hạt kia một giờ sau.

## Nguyên tử không có tuổi {#sec:dec-no-age}

Một người 90 tuổi còn ít năm phía trước hơn một đứa trẻ. Nguyên tử thì khác, như @fig:dec-atom-has-no-age cho thấy.

::: figure fig:dec-atom-has-no-age {fig=s13-12-atom-has-no-age width=1}
Hai nguyên tử francium-223. Một nguyên tử vừa được tạo ra một phút trước, còn nguyên tử kia đã hai giờ tuổi. Trong 22 phút tới, cả hai có cùng một khả năng.
:::

Nguyên tử già không mệt, và không có gì trong nó bị mòn. Con xúc xắc cũng thế. Sau năm lần gieo không ra mặt sáu, khả năng của lần gieo tiếp theo vẫn là một phần sáu. Con xúc xắc không nhớ gì cả.

::: misconception mis:dec-atoms-age (Nguyên tử già thì sắp dùng hết)
*"Sau một chu kì bán rã, một nửa hạt nhân đã phân rã. Sau hai chu kì thì nó không còn."* Nhiều người học nói như thế về một hạt nhân riêng lẻ, ở trường phổ thông và ở đại học [@hull2026]. Nhưng một hạt nhân không phân rã từng chút một. Nó còn nguyên cho đến đúng lúc nó biến đổi. Chu kì bán rã không cho biết một hạt nhân đã đi được đến đâu. Nó cho biết khả năng lớn chừng nào. @sec:dec-no-age có hai nguyên tử khác tuổi nhau.
:::

## Nhiều nguyên tử làm thành một chiếc đồng hồ {#sec:dec-many-atoms}

Nếu một nguyên tử chỉ là ngẫu nhiên, làm sao Perey đo được 21 phút? Bà có nhiều nguyên tử. @fig:dec-twenty-atoms-two-thousand cho thấy nhiều nguyên tử làm gì.

::: figure fig:dec-twenty-atoms-two-thousand {fig=s13-12-twenty-atoms-two-thousand width=1 interactive=decay-at-will}
Phần còn lại, với 20 nguyên tử và với 2000 nguyên tử. Một chương trình máy tính đã chọn các phân rã một cách ngẫu nhiên. Đường mảnh là quy tắc: sau mỗi chu kì bán rã còn lại một nửa.
:::

Hai mươi nguyên tử tạo ra những bậc thô. Chúng là một chiếc đồng hồ tồi. Hai nghìn nguyên tử đã đi theo đường trơn. Với một triệu nguyên tử, sau một chu kì bán rã còn khoảng 500 000. Sự ngẫu nhiên hiếm khi làm con số này lệch quá 1000. Hạt radium trong một chiếc đồng hồ có nhiều nguyên tử hơn thế rất nhiều. Sự ngẫu nhiên không biến mất. Nó chỉ trở nên quá nhỏ để nhìn thấy.

::: informal (Trong sách này chúng tôi nói)
*[Chu kì bán rã]{.idx}* là thời gian mà sau đó còn lại một nửa số nguyên tử, tính theo trung bình của nhiều trường hợp. Kí hiệu của nó là $T_{1/2}$. Mỗi đồng vị có chu kì bán rã riêng.
:::

@fig:dec-half-and-half-again cho thấy điều này làm gì với một mẫu, từng bước một.

::: law law:dec-half (Một nửa rồi lại một nửa) {evidence=lab:dec-1900}
Sau mỗi chu kì bán rã, còn lại một nửa của những gì đang có. Sau $n$ chu kì bán rã, còn lại phần $(1/2)^n$. Số $n$ không cần phải là số nguyên.
:::

::: lean law:dec-half
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng định luật đúng với mọi thời gian, cả ở giữa hai chu kì bán rã trọn vẹn. Có ba điều được đưa vào mà không chứng minh. Nguyên tử không có tuổi, phần còn lại biến đổi mà không có bước nhảy, và nó không bao giờ bằng không. Phần còn lại là một trung bình của nhiều trường hợp. Trong một hộp còn bao nhiêu nguyên tử là chuyện ngẫu nhiên.
:::

::: figure fig:dec-half-and-half-again {fig=s13-12-half-and-half-again width=1}
Phần còn lại sau 0, 1, 2, 3 và 4 chu kì bán rã. Cột nào cũng cao bằng một nửa cột đứng trước.
:::

::: misconception mis:dec-two-half-lives (Sau hai chu kì bán rã thì không còn gì)
*"Một nửa mất trong chu kì thứ nhất, và nửa kia mất trong chu kì thứ hai."* Hãy nhìn cột thứ ba của @fig:dec-half-and-half-again. Trong chu kì thứ hai chỉ mất một nửa của *phần còn lại*, nên còn một phần tư. Rồi còn một phần tám, và cứ thế tiếp. Sau mười chu kì bán rã vẫn còn một phần nghìn. Một nghiên cứu với 157 học sinh 15 và 16 tuổi cũng tìm thấy những ý sai về chu kì bán rã [@tekin2006]. @lab:dec-1900 có một chất khí thật để bạn thử điều này.
:::

::: example ex:dec-how-much-is-left (Còn lại bao nhiêu francium?)
Bạn có francium-223 với $T_{1/2} = \qty{22.0}{min}$. Sau một giờ thì phần còn lại là bao nhiêu? Đó là mấy chu kì bán rã?
<!-- chb:allow U003 n is a count of half-lives here -->
$$ n = \frac{\qty{60}{min}}{\qty{22.0}{min}} = \qty{2.73}{} $$
Đây không phải là số nguyên. Sau hai chu kì bán rã còn 25 phần trăm, và sau ba chu kì còn 12,5 phần trăm. Vậy đáp án nằm ở giữa. Phím luỹ thừa trên máy tính cho ra nó:
$$ \left(\tfrac{1}{2}\right)^{\qty{2.73}{}} = \qty{0.151}{} $$
Còn lại khoảng 15 phần trăm. Ba giờ là 8,18 chu kì bán rã. Khi ấy phần còn lại là 0,0034, khoảng 3 nguyên tử trong 1000.
:::

::: example ex:dec-iodine (Khi nào thì hết iodine?)
Bác sĩ dùng iodine-131 (iot) để chữa một số bệnh của tuyến giáp, một tuyến ở cổ. Chu kì bán rã của nó là 8,03 ngày [@iaealivechart2026]. Sau 24 ngày thì đã qua ba chu kì bán rã, chỉ thiếu một chút:
<!-- chb:allow U003, N004 n is a count of half-lives here, for another case -->
$$ n = \frac{\qty{24}{d}}{\qty{8.03}{d}} = \qty{2.99}{}, \qquad \left(\tfrac{1}{2}\right)^{\qty{2.99}{}} = \qty{0.126}{} $$
Còn lại khoảng 13 phần trăm. Sau 80 ngày thì $n$ gần bằng 10. Khi ấy còn một phần nghìn. "Hết" không bao giờ là từ đúng, nhưng sẽ đến lúc phần còn lại đủ nhỏ.
:::

## Đọc chu kì bán rã từ một đường cong {#sec:dec-read-a-half-life}

Một đường cong cho bạn chu kì bán rã mà không cần công thức nào. @fig:dec-read-a-half-life cho thấy cách làm.

::: figure fig:dec-read-a-half-life {fig=s13-12-read-a-half-life width=1}
Hai cách đọc cùng một chu kì bán rã. Hãy bắt đầu ở bất cứ đâu bạn thích, rồi đi xuống còn một nửa chiều cao.
:::

Chọn một điểm trên đường cong và đọc chiều cao của nó. Đi xuống đến một nửa chiều cao ấy. Thời gian giữa hai điểm là chu kì bán rã. Bây giờ hãy bắt đầu ở một điểm khác. Thời gian lại đúng như thế. Đó là dấu hiệu của một phân rã, và một đường cong không làm như thế là một thứ khác.

Các chu kì bán rã khác nhau vô cùng nhiều. @fig:dec-half-lives-on-a-line cần một thang mà mỗi bậc làm thời gian dài thêm một trăm lần.

::: figure fig:dec-half-lives-on-a-line {fig=s13-12-half-lives-on-a-line width=1}
Chu kì bán rã của mười hai đồng vị. Từ vạch này sang vạch kế tiếp, thời gian dài gấp một trăm lần. Các giá trị: [@iaealivechart2026].
:::

Hãy so sánh hai mẫu có cùng số nguyên tử. Mẫu có chu kì bán rã ngắn có nhiều phân rã hơn trong mỗi giây, nhưng nó sớm yếu đi. Mẫu có chu kì bán rã dài thì yếu ngay từ đầu, và nó cứ như thế rất lâu.

::: check chk:nobody-knows-which-one
1. Một mẫu có 800 nguyên tử với chu kì bán rã 10 phút. Sau 30 phút còn lại khoảng bao nhiêu?
2. Một nguyên tử radium đã chờ 1600 năm mà chưa phân rã. Khả năng nó phân rã trong 1600 năm tới là bao nhiêu?
3. Bạn đọc 60 ở đầu một đường cong, và 30 sau 5 phút. Sau 10 phút bạn đọc 28. Đây có thể là phân rã của một đồng vị không?
:::
