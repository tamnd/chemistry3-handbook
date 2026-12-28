---
title: Một giả thiết duy nhất
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/05-one-assumption.md
source_hash: c8152ffe
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã đếm số cách rồi đổi chúng ra xác suất. Với những mảnh giấy thì không ai phản đối. Bạn thấy tận mắt rằng mảnh giấy có hai mặt. Nhưng ai bảo rằng mọi cách của một chất khí đều có khả năng xảy ra như nhau?

Không ai chứng minh được điều đó. Nó là giả thiết duy nhất của tập này, và mọi điều sau trang này đều đứng trên nó.

::: law law:thr-equal-ways (Mỗi cách có cùng một xác suất) {lean="none: một giả thiết về thiên nhiên, không phải một định lí"}
Một mẫu cô lập: không năng lượng nào và không phân tử nào đi vào hay đi ra, và thể tích của nó cố định. Đã đủ lâu không ai động đến nó. Khi đó mỗi cách của nó có cùng một xác suất.
:::

P2 đã dùng câu này như một mô hình (@mod:why-equal-arrangements). Ở đây ta đọc nó chậm rãi, vì nửa nào của câu cũng dễ bị hiểu sai. @fig:thr-one-assumption đặt điều câu ấy nói bên cạnh điều nó không nói.

::: figure fig:thr-one-assumption {fig=p6-01-one-assumption width=1}
Giả thiết viết trên một tấm thẻ. Trái: điều nó nói. Phải: điều nó không nói.
:::

*"Cô lập."* Năng lượng cố định. Ta chỉ so những cách có cùng năng lượng toàn phần. Một mẫu trên bàn của bạn không cô lập, vì nó trao đổi năng lượng với căn phòng. Khi đó các cách của nó *không* có cùng xác suất, và Chương 2 tìm ra xác suất của chúng. Chương ấy đặt cả mẫu lẫn căn phòng vào một chiếc hộp lớn cô lập, rồi dùng định luật này cho cả hộp.

*"Đủ lâu."* Một chất khí vừa thoát khỏi bình cách đây một micrôgiây thì vẫn còn ở gần van. Thuỷ tinh có thể đợi lâu hơn cả thời gian đã có con người để ngắm nó, mà các phân tử của nó vẫn chưa đến được những cách khác. Định luật không nói bao lâu là đủ. Đó là câu hỏi của P4.

*"Mỗi cách."* Không phải mỗi phân bố. Đó là chỗ khác nhau mà mục đầu tiên đã nói, và mọi việc đều nhờ nó.

## Không phải cách nào cũng đến lượt {#sec:thr-not-visited}

Người ta dễ muốn đưa ra một lí do: mẫu đi qua mọi cách của nó, lần lượt từng cách, và ở mỗi cách lâu như nhau. Hãy thử lí do ấy bằng một con số.

Lấy 100 nguyên tử, và chỉ hỏi mỗi nguyên tử ở nửa nào. Có $1{,}27\times10^{30}$ cách. Nếu mỗi giây nhìn mười tỉ lần thì trong một năm bạn thấy được $3\times10^{17}$ cách. Đó là một cách trong 4 nghìn tỉ cách. Mà đây mới là 100 nguyên tử, chưa phải một chất khí.

::: figure fig:thr-not-every-way {fig=p6-01-not-every-way-is-visited width=1}
Bản đồ các cách, vẽ để cho thấy ý, không theo tỉ lệ. Gần như cả diện tích thuộc về những cách trông giống nhau khi nhìn từ ngoài. Chất khí bắt đầu với mọi nguyên tử ở nửa trái và đi một đoạn đường ngắn. Dù vậy, đoạn đường ấy vẫn là điển hình.
:::

Vậy không mẫu thật nào từng thấy quá một phần cực nhỏ trong số các cách của nó. Thế thì vì sao phép đếm vẫn dùng được? Vì nhìn từ ngoài, gần như mọi cách đều giống nhau. Trong @fig:thr-not-every-way, những cách đặc biệt là vài đốm trên một cánh đồng rộng. Một con đường bắt đầu ở đâu đó và đi đâu cũng được thì gần như lúc nào cũng ở trên cánh đồng. Bạn không cần đọc hết sách của một thư viện để biết rằng phần lớn các trang in bằng mực đen.

Đó có phải là một chứng minh không? Không. Nó làm cho định luật nghe có lí, và phần còn lại vẫn đang có người nghiên cứu. Điều ta làm được là dùng giả thiết và kiểm tra những gì suy ra từ nó. Chương nào của tập này cũng làm như vậy, với một con số mà có người đã đo.

## Đếm không phải là chuyện bừa bộn {#sec:thr-not-a-mess}

Có thể bạn đã đọc ở đâu đó rằng entropy là sự hỗn độn. Năm 2007, Judith Bennett và Mustafa Sözbilir báo cáo kết quả các bài kiểm tra và phỏng vấn 91 sinh viên hoá học ở Thổ Nhĩ Kì. Coi entropy là sự hỗn độn là một trong những ý sai hay gặp [@bennett2007]. (Chúng tôi chỉ đọc phần tóm tắt.) P2 cũng đã nhắc bạn (@sec:why-not-disorder). Bây giờ bạn có đủ công cụ để thấy nó sai ở đâu.

::: figure fig:thr-tidy-or-many {fig=p6-01-tidy-or-many width=1}
Ba tấm bảng, mỗi tấm có tám dấu trên mười sáu ô. Mỗi tấm bảng là một cách. Dưới mỗi tấm có một quy tắc mà nó tuân theo, và số tấm bảng tuân theo quy tắc ấy.
:::

Hãy nhìn các tấm bảng trong @fig:thr-tidy-or-many. Tấm nào có entropy lớn nhất? Câu hỏi này không có câu trả lời. Mỗi tấm bảng là *một* cách, và một cách thì có $\ln 1 = 0$. Entropy thuộc về một quy tắc, cái quy tắc nói rằng bạn coi những cách nào là như nhau. "Tám dấu ở đâu cũng được" có 12 870 cách. "Mỗi hàng hai dấu" có 1296 cách. "Mỗi hàng hai dấu và mỗi cột hai dấu" có 90 cách, vậy mà tấm bảng của nó có thể trông khá lộn xộn.

Vậy từ "hỗn độn" thì hỏi mắt bạn, còn phép đếm thì hỏi có bao nhiêu. Đôi khi hai bên hợp nhau. Khi nước đóng băng trong một cái chai đã được làm lạnh xuống dưới 0 °C, mắt bạn thấy trật tự lớn lên từ chỗ không có gì. Số cách của nước đúng là giảm đi. Nhưng nhiệt toả ra thì đi vào phòng, và số cách của căn phòng tăng nhiều hơn (@ex:why-ice). Đếm cả hai cùng một lúc thì không có gì mâu thuẫn.

::: remark rem:thr-second-law (Định luật thứ hai từ đâu ra)
Một mẫu cô lập đi từ ít cách sang nhiều cách, vì nhiều thì nhiều hơn. Chiều ngược lại không bị cấm. Nó chỉ hiếm theo tỉ số $W_1/W_2$, và với $10^{22}$ phân tử thì đó là một con số cỡ $10^{-10^{21}}$. Định luật thứ hai (@law:why-second-law) nói "không xảy ra", và nói như thế là đúng. Một định luật mà cứ $10^{10^{21}}$ lần nhìn mới sai một lần thì xứng đáng với lời khẳng định ấy.
:::

::: check chk:thr-which-has-entropy
Một người bạn cho bạn xem hai bức ảnh chụp 100 mảnh giấy trên sàn. Ở bức thứ nhất, 50 mảnh có chấm nằm trên, và chúng xếp thành một bàn cờ ngay ngắn. Ở bức thứ hai cũng 50 mảnh có chấm nằm trên, nhưng chúng nằm rải rác, không theo hình nào. Người ấy bảo bức ảnh thứ hai có nhiều entropy hơn. Bạn trả lời thế nào?
:::
