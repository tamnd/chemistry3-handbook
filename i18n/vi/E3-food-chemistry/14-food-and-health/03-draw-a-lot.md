---
title: Hãy bốc thăm
source: content/E3-food-chemistry/14-food-and-health/03-draw-a-lot.md
source_hash: ffeb005a
translator: agent:vi-2026-12
reviewed_by: ""
---

Yếu tố gây nhiễu đã ở trong nhóm trước khi bạn bắt đầu. Những người chọn cà phê mang theo cả thuốc lá của mình. Vậy hãy lấy quyền chọn khỏi tay họ. Hãy lấy nó khỏi tay bác sĩ, và khỏi tay chính bạn nữa. Hãy giao nó cho một đồng xu.

## Việc bốc thăm làm gì {#sec:trl-what-a-lot-does}

::: definition def:trl-randomised-trial (Thử nghiệm ngẫu nhiên có đối chứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một **thử nghiệm ngẫu nhiên có đối chứng**, việc bốc thăm quyết định ai nhận thứ đang được thử và ai nhận một thứ khác để so sánh. Sau một khoảng thời gian đã định từ trước, người ta đếm cùng một điều ở cả hai nhóm.
:::

Hãy xem việc bốc thăm làm gì với những người hút thuốc. Nó không biết ai hút. Vì vậy khoảng một nửa số người hút rơi vào mỗi nhóm. Những người dậy sớm cũng thế, những người có quả tim yếu cũng thế, những người nói dối khi được hỏi cũng thế, và, đây là điều tuyệt vời, mọi thứ chưa ai nghĩ tới cũng thế. Một cái bảng chỉ loại ra được những gì đã hỏi. Việc bốc thăm rải đều tất cả.

::: figure fig:trl-lots {fig=e3-14-draw-a-lot width=1 interactive=lots-for-two-groups}
Bốn mươi người, trong đó mười hai người hút thuốc (sẫm màu). Các lá thăm chia họ thành hai nhóm hai mươi người. Vẽ bằng số ngẫu nhiên của máy tính. Trên bản web, bạn chọn nhóm lớn đến đâu rồi bốc thăm lại.
:::

"Khoảng một nửa" là chữ yếu ở đây. Với nhóm nhỏ, việc bốc thăm có thể lệch. Hãy lấy một đám đông có 30 trong 100 người hút thuốc, và rút ra hai nhóm mười người. Khi ấy phần người hút thuốc ở hai nhóm thường khác nhau 20 điểm phần trăm. Với hai nhóm 100 người thì là 6,5 điểm, và với 1000 người thì là 2. Chênh lệch giảm theo căn bậc hai của số người, như với mọi trung bình (@def:tru-trueness có loại sai số kia, loại mà thêm người cũng không chữa được).

$$\text{chênh lệch thường gặp} = \sqrt{\frac{2\,p\,(1-p)}{n}}$$ {#eq:trl-gap}

Ở đây $p$ là phần trong đám đông và $n$ là số người trong mỗi nhóm. Với $p = 0{,}30$ và $n = 100$, đó là $\sqrt{0{,}42/100} = 0{,}065$. Bây giờ bạn thấy lỗ hổng thứ nhất trong thử nghiệm của Lind. Mỗi nhóm của ông có hai người.

## Viên thuốc chẳng có gì bên trong {#sec:trl-placebo}

Lỗ hổng thứ hai là ai cũng biết. Người biết mình được nhận thứ mới thì thấy khoẻ hơn, ăn ngon hơn, và nói với bác sĩ như vậy. Bác sĩ biết điều ấy thì nhìn họ thiện cảm hơn. Chẳng ai cần phải gian dối.

Vì vậy nhóm kia nhận một thứ trông y hệt mà không có tác động, gọi là *giả dược* (placebo). Với một viên thuốc thì việc này dễ. Và cho đến lúc kết thúc, cả người tham gia lẫn người khám cho họ đều không biết ai có gì. Cách này gọi là *mù đôi*. Với thức ăn thì khó. Bạn không thể đưa cho người ta một cây bắp cải trông, ngửi và nhai như bắp cải mà lại không phải bắp cải. Vì vậy các thử nghiệm với thức ăn phần lớn thiếu phần này, và khi đọc một thử nghiệm như thế, bạn nên biết điều ấy.

Cho một nửa số người một viên thuốc chẳng có gì bên trong thì có công bằng không? Công bằng, chừng nào chưa ai biết viên thật có giúp được không. Khi đã biết rồi thì không còn công bằng nữa, và thử nghiệm phải dừng.

## Một viên thuốc đã gây hại {#sec:trl-beta-carotene}

Năm 1981, bốn nhà nghiên cứu xem lại những gì người ta biết về ung thư và thức ăn. Thức ăn của người ta càng có nhiều beta-carotene thì họ càng ít bị ung thư. Các tác giả viết ra vài cách mà sắc tố màu cam này có thể bảo vệ. Và họ nói rõ còn thiếu gì: những thử nghiệm có đối chứng [@peto1981]. Bạn đã biết beta-carotene từ @sec:rgo-long-row, và bạn biết nó phản ứng với các gốc tự do (@sec:rgo-carotene-and-air). Vậy tại sao không đưa nó dưới dạng viên cho những người cần giúp nhất?

Một thử nghiệm lớn ở Hoa Kỳ đã làm điều này. Có 18 314 người tham gia. Họ là người đang hút thuốc, người từng hút thuốc, hoặc công nhân đã hít phải amiăng. Việc bốc thăm cho một nửa nhận beta-carotene cùng vitamin A, và nửa kia nhận giả dược. Thử nghiệm kết thúc sớm hơn dự định 21 tháng. Những người dùng viên thuốc bị ung thư phổi *nhiều* hơn, gấp 1,28 lần những người kia, và số người qua đời ở nhóm ấy cũng nhiều hơn [@omenn1996].

::: figure fig:trl-pill {fig=e3-14-beta-carotene-trial width=1}
Điều thử nghiệm tìm thấy, viết thành tỉ số giữa nhóm dùng viên thuốc và nhóm dùng giả dược. Tỉ số 1 nghĩa là không có khác biệt. Các vạch là những khoảng 95 phần trăm. Tất cả đều nằm bên phải số 1. Số liệu: [@omenn1996].
:::

Sai ở đâu? Không phải ở thử nghiệm. Nó đã làm đúng việc của nó. Chỗ sai là bước đi từ "những người ăn rau" đến "beta-carotene". Một củ cà rốt có hàng trăm chất khác. Người ăn cà rốt hút thuốc ít hơn. Và một lượng lớn của một sắc tố trong phổi của người hút thuốc không giống một lượng nhỏ chất ấy trong đĩa rau trộn. Ở đây chúng tôi không nói tác hại đến bằng cách nào, vì người ta đã giải thích nó theo nhiều hơn một cách.

Hãy để ý việc bốc thăm đã trả lời loại câu hỏi nào. Đó là câu hỏi về *viên thuốc này*, ở *những người này*. Thử nghiệm không nói gì về cà rốt.

Và việc bốc thăm không phải lúc nào cũng đem tin xấu. Một thử nghiệm ở Anh với những phụ nữ có nguy cơ cao cho một số người trong họ dùng folic acid (axit folic), một trong các vitamin B, trước và lúc bắt đầu thai kì. Trong 1195 thai kì đi đến cuối, có 27 trường hợp mang một dị tật nặng nhất định ở ống thần kinh của đứa trẻ. Sáu trường hợp nằm ở các nhóm có folic acid, và 21 ở các nhóm kia. Một hỗn hợp bảy vitamin khác không tạo ra khác biệt rõ rệt [@mrc1991]. Chỉ có so sánh mới phân biệt được chất này với những chất kia.

## Hai tuần và hai chế độ ăn {#sec:trl-two-weeks}

Có bốc thăm cho cả bữa ăn được không? Được, nếu người ta chịu sống trong một bệnh viện nghiên cứu. Năm 2019, một nhóm quanh Kevin Hall công bố một thử nghiệm như thế. Hai mươi người lớn ở lại bốn tuần. Trong hai tuần họ nhận các bữa ăn từ thực phẩm chế biến nhiều, và trong hai tuần là các bữa ăn từ thực phẩm chế biến ít. Việc bốc thăm quyết định loại nào đến trước. Bữa ăn của cả hai loại đưa ra cùng một lượng năng lượng, đường, chất béo, muối và chất xơ, và ai cũng được ăn bao nhiêu tuỳ thích [@hall2019diets].

::: figure fig:trl-two-diets {fig=e3-14-two-weeks-two-diets width=1}
Hai tuần với mỗi chế độ ăn, hai mươi người lớn. Bên trái là phần năng lượng họ ăn nhiều hơn mỗi ngày với thực phẩm chế biến nhiều, và ở những chất dinh dưỡng nào. Bên phải là thay đổi của khối lượng cơ thể. Các vạch là độ không đảm bảo mà nghiên cứu đưa ra. Số liệu: [@hall2019diets].
:::

Với thực phẩm chế biến nhiều, người ta ăn nhiều hơn 508 kcal mỗi ngày, với độ không đảm bảo 106. Khối lượng của họ tăng 0,9 kg. Với loại kia, nó giảm cũng bấy nhiêu [@hall2019diets].

::: example ex:trl-two-weeks (Hai con số có khớp nhau không?)
*Câu hỏi.* Nhiều hơn 508 kcal mỗi ngày trong hai tuần: điều đó có khớp với việc tăng 0,9 kg không?

*Hướng làm.* Cộng năng lượng lại. So với năng lượng trong một kilôgam mỡ của cơ thể. Mỡ có khoảng 9 kcal trong một gam.

*Lời giải.* $14 \times 508 = 7100$ kcal, tức là 29,8 MJ. Nếu là mỡ tinh khiết thì đó là $7100/9 = 790$ g.

*Kiểm tra.* Nghiên cứu tìm thấy $0{,}9 \pm 0{,}3$ kg. 0,79 kg nằm bên trong. Năng lượng đã ăn và khối lượng đã tăng kể cùng một câu chuyện, dù người ta đo chúng bằng hai cách khác nhau.

*Điều này có nghĩa là:* phép tính không nói rằng toàn bộ phần tăng là mỡ. Trong hai tuần, nước trong cơ thể cũng thay đổi. Nó nói rằng hai kết quả không mâu thuẫn với nhau. Đây là câu hỏi về hai mươi người trong một nghiên cứu. Nó không phải là quy tắc cho một người muốn đếm.
:::

Vì sao họ ăn nhiều hơn? Thử nghiệm không nói được. Có thể thực phẩm chế biến mềm hơn và ăn nhanh hơn, hoặc vì một điều khác. Năng lượng trong mỗi gam là một nghi can. Khi tính cả đồ uống thì nó gần như bằng nhau ở hai chế độ ăn. Không tính đồ uống thì mỗi gam thực phẩm chế biến có nhiều hơn khoảng 85 phần trăm [@godsey2025]. Và hai tuần trong bệnh viện không phải là bốn mươi năm ở nhà. Một thử nghiệm cho câu trả lời chắc chắn cho một câu hỏi nhỏ. Một nghiên cứu thuần tập cho câu trả lời không chắc chắn cho một câu hỏi lớn. Bạn cần cả hai.

## Điều lá thăm không được phép quyết định {#sec:trl-not-by-lot}

Với một số câu hỏi, sẽ không bao giờ có thử nghiệm. Không ai được phép đưa cho người khác một thứ đã biết là có hại, chỉ để đếm người chết. Không ai có thể bảo mười nghìn người nhịn ăn quả trong ba mươi năm, và nếu có ai bảo thì họ cũng không nghe. Vì vậy với những câu hỏi chậm nhất và quan trọng nhất thì còn lại nghiên cứu thuần tập, với mọi lỗ hổng của nó, và việc bốc thăm giúp ở những câu hỏi ngắn.

::: figure fig:trl-check-trial {fig=e3-14-check-why-not-a-trial width=1}
Bốn câu hỏi về thức ăn. Với câu nào thì bốc thăm được? Dùng cho các câu tự kiểm tra dưới đây.
:::

::: check chk:trl-lots
1. Trong bốn câu hỏi ở @fig:trl-check-trial, câu nào hỏi được bằng cách bốc thăm, câu nào không? Với mỗi câu, hãy nêu một lí do.
2. Trong một thử nghiệm, người ta được tự chọn nhóm, vì như vậy lịch sự hơn. Ta mất gì?
3. Trong một thử nghiệm với 2 × 20 người, một nhóm có mười một người hút thuốc, nhóm kia có ba. Có ai gian lận không?
:::

**Nếu không có nó.** Bỏ việc bốc thăm đi, và viên beta-carotene đã được đem bán với những lí do đẹp nhất: một nghiên cứu thuần tập rõ ràng, một câu chuyện hay về các gốc tự do, và một màu cam mà ai cũng tin.
