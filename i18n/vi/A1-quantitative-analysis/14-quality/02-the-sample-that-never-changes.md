---
title: Mẫu không bao giờ thay đổi
source: content/A1-quantitative-analysis/14-quality/02-the-sample-that-never-changes.md
source_hash: 2222132c
translator: agent:vi-2026-12
reviewed_by: ""
---

Cả sáu phép thử đã làm xong và phương pháp là tốt. Đó là hồi tháng một. Làm sao mỗi sáng hỏi lại đúng câu hỏi ấy, mà không phải mỗi sáng làm lại cả sáu phép thử?

## Một người bạn trên giá {#sec:qua-control-sample}

Bạn cần một thứ mà bạn đã biết câu trả lời. Hãy hình dung một thùng nước quả lớn mà bạn trộn kĩ, rót vào hai trăm chai nhỏ rồi đông lạnh. Mỗi sáng bạn lấy một chai ra khỏi chỗ lạnh và xử lí nó như mọi mẫu khác: cùng cái đĩa, cùng dung môi, cùng burette, cùng một người. Nếu phương pháp vẫn như hồi tháng một thì con số vẫn như hồi tháng một.

::: definition def:qua-quality-control-sample (Mẫu kiểm soát chất lượng) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
Một **mẫu kiểm soát chất lượng** là một trong nhiều phần bằng nhau của một vật liệu luôn giữ nguyên. Nó đi qua toàn bộ phương pháp cùng với các mẫu chưa biết, ngày này qua ngày khác.
:::

Một mẫu như thế phải ra sao? Nó phải *đều*, để chai 7 và chai 170 chứa cùng một thứ. Nó phải *bền*, lâu hơn khoảng thời gian mà bạn muốn theo dõi. Và nó nên *giống các mẫu thật*, có cả nền mẫu của chúng, vì nước tinh khiết có chút vitamin sẽ tha thứ cho những lỗi mà nước quả không tha.

Hãy để ý danh sách này thiếu gì. Không ai hỏi đến giá trị thật. Một mẫu chuẩn có giá trị được chứng nhận và tốn tiền, và nó cho bạn biết bạn có đúng không. Một mẫu kiểm soát có thể tự làm lấy, và nó cho bạn biết bạn có *vẫn như trước* không. Hai câu hỏi ấy khác nhau, và một phòng thí nghiệm cần cả hai. Nó lấy chai đắt tiền ra vài lần mỗi năm, và chai rẻ tiền mỗi sáng.

::: figure fig:qua-three-views {fig=a1-14-three-views-control-sample width=1}
Mẫu kiểm soát theo ba góc nhìn. Bạn thấy một cái giá với những chai nhỏ, tất cả giống nhau. Mỗi chai chứa cùng một hỗn hợp với cùng một phần chất phân tích. Trong cuốn sổ, mỗi chai trở thành một điểm.
:::

## Một đường giữa và hai đường giới hạn {#sec:qua-chart}

Vào những năm 1920, Walter Shewhart có ý tưởng vẽ những con số như thế theo thứ tự thời gian, với một đường cho giá trị giữa và mỗi bên một giới hạn [@nistcontrol2012]. Ông nghĩ đến sản phẩm của một nhà máy [@harveyac21]. Phòng thí nghiệm cũng là một nhà máy, và sản phẩm của nó là những con số.

::: definition def:qua-control-chart (Biểu đồ kiểm soát) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}
Một **biểu đồ kiểm soát** cho thấy các kết quả của một mẫu kiểm soát theo thứ tự thời gian. Nó có một đường giữa và hai giới hạn, và chúng lấy từ những kết quả trước đó, từ thời gian mà người ta biết phương pháp là tốt.
:::

::: figure fig:qua-chart {fig=a1-14-three-lines-and-a-point width=1}
Các phần của một biểu đồ kiểm soát: đường giữa, hai giới hạn ở ba độ lệch chuẩn, và một điểm nằm ngoài. Hai đường chấm ở hai độ lệch chuẩn là lời cảnh báo. Các con số do chúng tôi đặt ra.
:::

Các đường ấy từ đâu mà có? Hãy đặt nằm ngang hình chuông của Tập F3 (@fig:qua-bell). Khi một phương pháp yên ổn, các kết quả kiểm soát của nó tạo thành một hình chuông như thế quanh giá trị giữa $\bar{x}$, với độ lệch chuẩn $s$. Cách chỗ giữa ba lần $s$ thì hình chuông gần như không còn gì. Vì vậy các giới hạn thường dùng là
$$ \bar{x} - 3s \quad\text{và}\quad \bar{x} + 3s. $$ {#eq:qua-limits}

::: figure fig:qua-bell {fig=a1-14-chart-from-a-bell width=1}
Một hình chuông nằm ngang trở thành một biểu đồ. Giữa hai đường chấm có 95,4 phần trăm mọi kết quả, và giữa hai giới hạn có 99,7 phần trăm. Các điểm được rút thăm.
:::

Đó là $s$ nào? Nó không phải là độ phân tán của năm lần đọc liền nhau. Mẫu kiểm soát của ngày mai sẽ gặp một nhiệt độ khác, một dung dịch khác và có lẽ một bàn tay khác. Vậy $s$ phải lấy từ những kết quả của những ngày khác nhau (@def:tru-conditions). Nếu bạn lấy độ phân tán nhỏ của một buổi sáng thì các giới hạn quá hẹp và biểu đồ báo động suốt.

Và bạn cần bao nhiêu ngày? David Harvey nói ít nhất là 7 đến 15 kết quả, và nói rằng 30 kết quả không phải là chuyện lạ [@harveyac21]. Một độ lệch chuẩn từ 20 kết quả tự nó đã không chắc khoảng 16 phần trăm, và từ 10 kết quả là 24 phần trăm. Vậy hãy bắt đầu với 20, và tính các đường. Rồi *đừng động đến chúng nữa*. Đây là chỗ người ta hay làm sai (@fig:qua-limits-first). Nếu tuần nào bạn cũng tính lại các giới hạn với cả những điểm mới thì một sự trôi sẽ kéo các đường đi theo, và biểu đồ không bao giờ báo động.

::: figure fig:qua-limits-first {fig=a1-14-limits-before-points width=1}
Đầu tiên là hai mươi kết quả, rồi đến các đường, rồi việc canh gác mới bắt đầu. Các đường ở nguyên chỗ của chúng cho đến khi có gì đó trong phương pháp thay đổi vì một lí do đã biết.
:::

## Một trong 370 {#sec:qua-one-in-370}

Bây giờ trở lại lời dự đoán. Phương pháp yên ổn, và báo động được đặt ở ba độ lệch chuẩn. Nó có reo không?

::: law law:qua-one-in-370 (Một trong 370) {evidence=lab:qua-twenty-mornings lean="none: một quy tắc cho những kết quả theo hình chuông"}
Nếu các kết quả của một phương pháp theo phân bố chuẩn và không phụ thuộc vào nhau thì 0,27 phần trăm trong số đó nằm cách chỗ giữa hơn ba độ lệch chuẩn. Đó là một trong 370.
:::

::: example ex:qua-false-alarm (Một tháng không có lỗi)
Xác suất có ít nhất một báo động giả trong 20 ngày làm việc là bao nhiêu?

*Một ngày.* Xác suất ở lại bên trong là $1 - 0{,}0027 = 0{,}9973$.

*Hai mươi ngày.* Cả hai mươi phải ở lại bên trong: $0{,}9973^{20} = 0{,}947$. Vậy trong 5,3 phần trăm những tháng như thế, báo động reo ít nhất một lần. Đó là khoảng một lần trong 19 tháng.

*Còn với các giới hạn hẹp?* Ở hai độ lệch chuẩn, 4,55 phần trăm nằm ngoài, hay 1 trong 22. Trong 20 ngày, điều này cho $1 - 0{,}9545^{20} = 0{,}61$. Cứ mười tháng thì có sáu tháng ai đó phải đi tìm một lỗi không hề có.
:::

Vậy "khoảng một lần trong 20 tháng như thế" là đúng. @fig:qua-370 cho thấy một năm rưỡi như vậy. Định luật có hai điều kiện, và bạn không nên quên chúng. Các kết quả thật có nhiều điểm ở xa hơn hình chuông, và kết quả của những ngày kề nhau thường giống nhau. Chúng ta sẽ trở lại điều kiện thứ hai cùng với quả kilôgam.

::: figure fig:qua-370 {fig=a1-14-false-alarm-count width=1}
370 ngày làm việc của một phương pháp không có lỗi. Tính trung bình, trong thời gian ấy có một ngày báo động. Trong dãy này, mà chúng tôi chọn ra từ nhiều dãy được rút thăm, đó là ngày 283.
:::

Vì sao không đặt các giới hạn rộng hơn nữa, ở bốn hay năm độ lệch chuẩn? Khi ấy không còn báo động giả. Nhưng báo động thật cũng không còn. Mỗi giới hạn là một sự đánh đổi, và bạn có thể tự tay cảm thấy nó trong @fig:qua-ring. Cái báo khói treo phía trên bếp cũng khổ sở y như thế.

::: figure fig:qua-ring {fig=a1-14-ring-or-sleep interactive=ring-or-sleep width=1}
Hai cái giá của một giới hạn. Đường xám là số ngày trung bình cho đến một báo động giả. Đường đỏ là số ngày trung bình cho đến khi biểu đồ báo động sau một độ dịch thật. Trên bản mạng, bạn dời giới hạn và độ dịch.
:::

::: pitfall pit:qua-two-limits (Các giới hạn là của bạn, không phải của khách hàng)
Các đường của biểu đồ nói phương pháp của bạn thường làm gì. Người làm viên thuốc có những đường khác, hơn hay kém 5 phần trăm, và chúng nói *viên thuốc* được phép ra sao. Một phương pháp có thể nằm trong các giới hạn của chính nó mà vẫn quá kém đối với nhà sản xuất. Nó cũng có thể báo động vì 0,3 phần trăm, điều mà không khách hàng nào nhận ra. Và đường giữa không phải là sự thật. Nó là cái mà phương pháp của bạn tìm được, có cả độ chệch của phương pháp ở trong.
:::

## Báo động reo. Bây giờ làm gì? {#sec:qua-what-now}

Điểm của sáng nay nằm ngoài. Có hai cách dễ dàng để làm sai. Một cách là nói "xui thôi", đo thêm một lần, được một điểm nằm trong, rồi làm tiếp. Cách kia là nói "giá trị bất thường" và bỏ điểm ấy đi. Cả hai có cùng một kết quả: sẽ không bao giờ có ai tìm ra.

::: figure fig:qua-what-now {fig=a1-14-what-to-do-now width=1}
Phải làm gì với một điểm nằm ngoài. Ô cuối cùng là ô quan trọng: điểm ấy ở lại trên biểu đồ, với câu chuyện của nó bên cạnh.
:::

@fig:qua-what-now có một cách tốt hơn.

1. **Dừng.** Không kết quả nào của sáng nay rời phòng thí nghiệm.
2. **Tìm.** Có phải là một lần sơ suất không? Một cái bình lấy nhầm, một con số viết sai, một bọt khí trong burette? Từ hôm qua đến nay có gì mới?
3. **Làm lại.** Lấy một chai kiểm soát mới. Nếu nó nằm trong, và nếu bạn đã tìm ra chỗ sơ suất, thì làm tiếp. Nếu nó nằm ngoài thì phương pháp đã thay đổi. Khi ấy bạn tìm nguyên nhân bằng các phép thử của @sec:qua-six-tests.
4. **Viết.** Ngày, giá trị, nguyên nhân, đã làm gì. Nếu bạn không tìm ra nguyên nhân nào, hãy viết đúng như thế.

Và bạn không bao giờ xoá. Hãy lấy quả kilôgam. Hai trong 217 giá trị nằm ngoài, và cả hai lần hiệu chuẩn ấy đều bị bỏ đi và làm lại [@nistcontrol2012]. Nhưng hai điểm ấy vẫn còn trong tập tin công khai, sau hơn ba mươi năm. Vì vậy hôm nay bạn có thể nhìn chúng, và hỏi xem có phải chúng chỉ là xui xẻo.

::: check chk:qua-read-the-chart
@fig:qua-check-charts có bốn biểu đồ ngắn của cùng một phương pháp, mỗi biểu đồ mười ngày.

1. Biểu đồ nào yên ổn?
2. Ở biểu đồ nào bạn dừng công việc ngay hôm nay, và vì sao?
3. Một biểu đồ có mọi điểm ở sát đường giữa, sát hơn nhiều so với điều các đường khiến bạn chờ đợi. Đó có phải là tin tốt không?
:::

::: figure fig:qua-check-charts {fig=a1-14-check-read-the-chart width=1}
Dùng cho phần kiểm tra. Bốn biểu đồ mười ngày, với đường giữa và các giới hạn ở ba độ lệch chuẩn. Các con số do chúng tôi đặt ra.
:::
