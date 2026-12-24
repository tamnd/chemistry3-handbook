---
title: Đường thẳng để lại gì
source: content/A1-quantitative-analysis/11-calibration/02-what-the-line-leaves.md
source_hash: de5571f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập F3 dặn bạn vẽ các phần dư trước khi tin một đường thẳng (F3, @sec:fit-four-shapes). Ở đây bạn làm việc ấy như một nghề. Bạn phải quyết định có được dùng đường thẳng không, và làm gì khi không được.

## Bốn mươi điểm và một hình cung {#sec:cal-arch}

Cảm biến lực là một miếng kim loại cong đi một chút dưới một vật nặng. Một mạch điện gắn trên nó biến độ cong thành một con số. Trong những cái cân ở cửa hàng có một miếng như thế. Những cảm biến lớn nhất đo lực của một động cơ tên lửa, và chúng phải được hiệu chuẩn như mọi cái máy khác.

Tại viện tiêu chuẩn quốc gia của Hoa Kỳ, Paul Pontius đặt những tải đã biết lên một cảm biến như thế, 20 tải khác nhau, từ 150 000 đến 3 000 000 đơn vị. Rồi ông làm lại tất cả một lần nữa. Viện đã công bố bốn mươi điểm ấy để người ta thử các chương trình máy tính [@nistloadcell2012]. Ở bên trái của @fig:cal-arch, bạn thấy chúng cùng với đường tốt nhất.

::: figure fig:cal-arch {fig=a1-11-line-and-its-arch width=1}
Cảm biến lực của Pontius. Trái: bốn mươi điểm và đường tốt nhất của chúng. Phải: cũng bốn mươi điểm ấy sau khi đã bỏ đường thẳng ra, vẽ cao gấp hơn 200 lần. Số liệu từ [@nistloadcell2012].
:::

Bạn có thể nhìn thật lâu, nhìn cùng với một cái thước, và bạn vẫn không tìm ra lỗi nào ở bên trái. Con số $r^2$ là 0,99999. Ở bên phải có một hình cung. Hai đầu nằm thấp, giữa nằm cao, và hầu như không điểm nào lạc chỗ.

Hình cung ấy làm bạn mất gì? Bạn tìm ra khi dùng đường thẳng theo chiều ngược lại.

::: example ex:cal-pontius (Một đường thẳng sai hàng nghìn)
Đường thẳng qua bốn mươi điểm là $y = 0{,}00615 + 0{,}72210\,L$, với tải $L$ tính bằng triệu đơn vị. Đường cong tốt nhất có số hạng bình phương là $y = 0{,}00067 + 0{,}73206\,L - 0{,}00316\,L^2$. Cảm biến cho 1,09146, và ta biết rằng tải là 1 500 000. Hai đường nói gì?

Đường thẳng cho
$$ L = \frac{\qty{1.09146}{} - \qty{0.00615}{}}{\qty{0.72210}{}} = \qty{1.50299}{} . $$
Đó là 1 502 990 đơn vị, thừa 2990. Đường cong cho 1 499 740 đơn vị, và nó sai 260.

*Có hợp lí không?* Các điểm phân tán quanh đường cong với $2{,}05 \times 10^{-4}$, và chia cho độ dốc thì được 284 đơn vị. Vậy sai 260 là chuyện mà một lần đo của cảm biến này vẫn làm. Sai 2990 thì gấp mười lần thế. Ở đầu nhỏ còn tệ hơn: với tải 150 000, đường thẳng nói 144 080, tức là thiếu 4 phần trăm.
:::

Sai số gấp mười lần, và đó là một món quà: hình cung không nằm trong cảm biến. Nó nằm trong đường thẳng mà ai đó đã kẻ qua các điểm.

## Một hình cung lớn hay nhỏ? {#sec:cal-lack-of-fit}

Hình cung ở bên phải trông ghê gớm vì ta đã vẽ nó cao gấp hơn 200 lần. Phóng đủ to thì đường nào cũng có một hình dạng nào đó. Vậy bạn cần một thứ để so, và Pontius có thứ ấy, vì ông đã đặt mỗi tải lên *hai lần*.

Hai lần đo cùng một tải không cho cùng một số. Hiệu của chúng không dính dáng gì đến đường thẳng hay đường cong, vì tải vẫn là một. Từ 20 cặp ấy bạn có độ phân tán của một lần đo, 0,000215. Đó là nhiễu của chính cảm biến. Bây giờ hãy so sánh.

- Các điểm nằm quanh *đường thẳng* với độ phân tán 0,00217. Đó là gấp mười lần nhiễu. Vậy đường thẳng sai.
- Các điểm nằm quanh *đường cong* với 0,000205. Đó là nhiễu và không có gì khác. Vậy đường cong đủ tốt, và với những số liệu này không đường cong nào tốt hơn được.

Các nhà thống kê gọi chỗ chênh nhau giữa hai điều ấy là *sự không khớp*. Quy tắc đứng sau nó thì dễ nhớ: **hãy làm lặp lại vài mẫu chuẩn, và chính cái máy cho bạn biết một phần dư được phép lớn đến đâu.** Khi lặp lại thì hãy làm lại từ dung dịch gốc, từ đầu đến cuối. Nếu bạn chỉ đo cùng một cốc hai lần thì bạn biết được nhiễu của phép đo, và không biết gì về cái pipette của mình.

Bạn có thể xem phép thử này chuyển động ở @fig:cal-take-away.

::: figure fig:cal-take-away {fig=a1-11-take-the-line-away interactive=take-the-line-away width=1}
Đường thẳng được bỏ ra từng bước, và phần còn lại được vẽ ngày càng cao. Trên bản in bạn thấy ba bước. Trên bản mạng bạn kéo thanh trượt và chọn đường thẳng hoặc đường cong.
:::

## Hình dạng cho biết nguyên nhân {#sec:cal-shape-and-cause}

Hình cung là một trong ba kiểu mà bạn sẽ gặp hoài. @fig:cal-three-patterns đặt chúng cạnh nhau, và cái trục ở phía dưới cũng quan trọng như các điểm.

::: figure fig:cal-three-patterns {fig=a1-11-three-patterns width=1}
Ba kiểu. Hình cung và cái phễu lộ ra dọc theo nồng độ. Sự trôi chỉ lộ ra dọc theo thời gian. Số liệu mô phỏng.
:::

**Hình cung.** Hai đầu nằm về một phía, còn giữa nằm về phía kia. Tín hiệu không tỉ lệ với lượng chất. Trong một cuvette đựng chất lỏng có màu, điều này đến từ ánh sáng đi vòng qua chất màu. Ở gần đỉnh khoảng đo của mình, hầu như cái máy nào cũng làm thế.

**Cái phễu.** Các điểm nằm ngay ngắn quanh đường thẳng, nhưng ở đầu cao chúng nhảy mạnh hơn hẳn ở đầu thấp. Đường thẳng không sai, mà độ phân tán $s$ sai. Một con số không thể đúng cho cả hai đầu. Chuyện này xảy ra khi mỗi số chỉ có một sai số tính theo *phần trăm*, chẳng hạn từ một cái pipette. Ta trở lại với nó ở @sec:cal-three-ways-out.

**Sự trôi.** Dọc theo nồng độ, bạn thấy một đám mây. Rồi bạn vẽ cũng những phần dư ấy theo *thứ tự mà bạn đã đo*, và chúng đi lên. Bây giờ bạn thấy thứ tự xáo trộn của @sec:cal-order để làm gì. Nó làm sự trôi lộ ra, và bản ghi thứ tự cho bạn tìm thấy sự trôi. Vậy hãy ghi giờ bên cạnh mỗi số chỉ.

Và còn trường hợp thứ tư: một điểm nằm thật xa, còn các điểm khác đều ổn. Khi ấy có người đã làm sai với riêng cốc này, hoặc có điều gì đó mà bạn chưa biết. Hãy nhìn vào sổ trước khi làm bất cứ việc gì, và làm lại cốc ấy. Đừng bỏ một điểm đi chỉ vì nó xấu.

Con số $r^2$ không làm thay bạn việc này được sao? Hãy nhìn @fig:cal-same-r2. Chúng tôi dựng bốn lần hiệu chuẩn có cùng đường thẳng, cùng độ phân tán $s$ và cùng $r^2$, đến chữ số cuối cùng.

::: figure fig:cal-same-r2 {fig=a1-11-same-r2-four-sets width=1}
Bốn bộ, mỗi bộ tám điểm. Tất cả có cùng đường tốt nhất, cùng $s$ và $r^2 = 0{,}990$. Dưới mỗi bộ là phần còn lại. Số liệu do chúng tôi dựng nên.
:::

Ở A bạn được dùng đường thẳng. Ở B bạn cần một đường cong. Ở C bạn phải đi tìm một cái cốc. Ở D những lượng nhỏ tốt hơn nhiều so với những gì đường thẳng thừa nhận. Có bốn việc khác nhau phải làm, và một con số cho tất cả. Con số ấy đếm xem từ cốc đầu đến cốc cuối tín hiệu tăng bao nhiêu, so với độ phân tán. Nó nói *rằng* tín hiệu và lượng chất có liên hệ với nhau. Điều ấy bạn đã biết rồi, nếu không thì bạn đã chẳng mua cái máy.

## Ba lối ra {#sec:cal-three-ways-out}

Đường thẳng có một hình cung. Bây giờ làm gì?

**Lấy một đường cong.** Thêm một số hạng, $A = A_0 + B c + C c^2$, và một bảng tính tìm ra ba con số. Với cảm biến lực, độ phân tán còn lại giảm từ 0,00217 xuống 0,000205, và hình cung biến mất (hãy chọn đường cong ở @fig:cal-take-away). Giá phải trả là bạn cần nhiều mẫu chuẩn hơn, ít nhất sáu hoặc bảy, vì một đường cong cần có những điểm ở giữa giữ nó lại. Và hãy dừng ở bình phương. Một đường cong có năm số hạng thêm vào có thể đi *đúng* qua sáu điểm, và giữa các điểm thì nó tha hồ uốn lượn. Khi ấy không còn lại gì, và cũng không còn gì để báo cho bạn.

**Lấy một khoảng ngắn hơn.** Đường cong nào trông cũng thẳng nếu bạn lấy một đoạn đủ ngắn. Chỉ với các tải đến 1 050 000, sai số lớn nhất của một số chỉ giảm từ 5920 đơn vị xuống 940. Nếu mọi mẫu của bạn đều nằm trong đoạn này thì bạn không có lí do gì để hiệu chuẩn phần còn lại. Hình cung chưa mất đi, nó chỉ nhỏ hơn mức mà bạn bận tâm.

**Cho các điểm nói bằng những giọng to nhỏ khác nhau.** Đây là lối ra khỏi cái phễu. Điểm có 100 mg/L nhảy xa gấp mười lần điểm có 10 mg/L, nên nó phải được nói ít hơn. Quy tắc lấy từ Tập F3: mỗi bình phương của phần dư được chia cho phương sai của điểm ấy (@eq:fit-weights). Khi mọi điểm có cùng sai số tính theo phần trăm thì trọng số là $1/c^2$. Ở đầu thấp, điều này làm thay đổi rất nhiều, và @exr:cal-funnel cho bạn tìm ra nhiều đến đâu.

Bạn chọn lối nào? Hãy hỏi câu trả lời phải tốt đến đâu. Nếu người ta cần biết tải đến 1 phần trăm thì đường thẳng của Pontius làm được việc ở trên 600 000 đơn vị, dù có hình cung hay không. Không ai nên hiệu chuẩn lại cảm biến chỉ để có một bức hình đẹp hơn. Nếu người ta cần đến 0,1 phần trăm thì đường thẳng hỏng ở mười bốn trong hai mươi tải. Một phần dư không tốt cũng không xấu. Nó nhỏ hơn hoặc lớn hơn mức mà bạn cần.

::: check chk:cal-which-pattern
@fig:cal-check-pattern cho thấy phần còn lại của bốn lần hiệu chuẩn.

1. Gọi tên từng kiểu, và nêu nguyên nhân dễ xảy ra nhất.
2. Trong trường hợp nào thì đo mỗi cốc ba lần có ích?
3. Trong trường hợp nào bạn vẫn được dùng đường tốt nhất cho một mẫu ở giữa khoảng đo, nếu bạn ghi một độ không đảm bảo đo lớn hơn?
:::

::: figure fig:cal-check-pattern {fig=a1-11-check-which-pattern width=1}
Dùng cho phần kiểm tra. Phần còn lại của bốn lần hiệu chuẩn. Hãy nhìn các chữ dưới trục.
:::

Bây giờ bạn có một đường thẳng mà bạn được dùng. Tiếp theo, bạn đọc nó theo chiều ngược lại.
