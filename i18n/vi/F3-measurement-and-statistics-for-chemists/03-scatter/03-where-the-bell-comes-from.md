---
title: Hình chuông từ đâu ra
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/03-where-the-bell-comes-from.md
source_hash: 0f403588
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy theo dõi một lần cân. Có người đặt một đồng xu lên cái cân nhạy. Một luồng gió ép lên đĩa cân. Cái bàn rung nhẹ. Ngón tay để lại chút mỡ trên đồng xu, hoặc miếng vải lau đi một chút. Không khí ấm hơn một phút trước. Cuối cùng số hiện làm tròn, lên hoặc xuống. Trong các nguyên nhân này không có cái nào lớn, và không cái nào biết gì về những cái khác.

Khó mà liệt kê hết các nguyên nhân thật. Vậy ta hãy dựng một số đọc từ những nguyên nhân đếm được. Mười nguyên nhân nhỏ tác động lên nó. Mỗi cái đẩy nó đi nửa bước, lên hoặc xuống, và hai khả năng ấy bằng nhau. Vậy mỗi nguyên nhân là một lần tung đồng xu: ngửa là lên, sấp là xuống. @fig:sca-coins-as-causes theo dõi ba số đọc như thế.

::: figure fig:sca-coins-as-causes {fig=f3-03-coins-as-causes width=1}
Số đọc là tổng của mười cái đẩy nhỏ. Mỗi đường bắt đầu ở giá trị thật và đi lên hoặc xuống nửa bước, mười lần. Hình vẽ ba trong số các đường có thể có. Bên phải ghi trong tất cả các đường thì bao nhiêu đường kết thúc ở mỗi độ cao.
:::

Số đọc dừng ở đâu? Muốn cao hơn năm bước, cả mười cái đẩy phải đi lên. Chỉ có một cách. Muốn dừng ở đúng giá trị thật thì năm cái đi lên và năm cái đi xuống, thứ tự nào cũng được, và có rất nhiều thứ tự. Bao nhiêu? Bạn tìm được mà không phải viết ra hết. Sau hai cái đẩy có một cách lên đỉnh, một cách xuống đáy và hai cách vào giữa. Mỗi cái đẩy mới đưa bạn đến một chỗ từ một trong hai chỗ bên cạnh, nên số cách đến hai chỗ ấy cộng lại. Sau ba cái đẩy, các con số là 1, 3, 3 và 1; sau bốn cái là 1, 4, 6, 4 và 1. Cứ thế đi đến mười, và bạn có @fig:sca-ten-coins.

::: figure fig:sca-ten-coins {fig=f3-03-ten-coins width=0.9}
Cả 1024 cách mà mười đồng xu có thể rơi, xếp theo số mặt ngửa. Các cột sẫm nằm trong một độ lệch chuẩn quanh trung bình, tức 1,58 mặt ngửa. Chúng giữ 672 cách. Các số đếm là chính xác.
:::

::: example ex:sca-ten-coins (Mười đồng xu)
Đống này rộng bao nhiêu, và bao nhiêu phần của nó nằm trong một độ lệch chuẩn?

Trung bình thật là 5 mặt ngửa. Những cách có 4 hoặc 6 mặt ngửa ở cách đó 1, những cách có 3 hoặc 7 ở cách đó 2, và cứ thế. Tổng của mọi khoảng cách bình phương là
$$ 2 \times 210 \times 1^2 + 2 \times 120 \times 2^2 + 2 \times 45 \times 3^2 + 2 \times 10 \times 4^2 + 2 \times 1 \times 5^2 = 2560. $$
Ở đây ta biết trung bình thật và biết mọi cách có thể có. Không số đọc nào phải tiêu vào việc tìm trung bình, nên ta chia cho đủ 1024:
$$ s = \sqrt{\frac{2560}{1024}} = \qty{1.58}{}. $$
Trong một $s$ quanh trung bình có 4, 5 và 6 mặt ngửa. Đó là $210 + 252 + 210 = 672$ trong 1024 cách, tức 65,6 phần trăm. Trong hai $s$ có từ 2 đến 8 mặt ngửa: 1002 cách, tức 97,9 phần trăm.
:::

Với thanh kim loại thì hai con số là 74 và 97 phần trăm. Kết quả của một nhà hoá học và mười đồng xu không giống nhau là mấy, trừ một điều: trong cả hai, nhiều thứ nhỏ cộng lại với nhau.

## Ngày càng nhiều nguyên nhân {#sec:sca-more-causes}

Vì sao lại là mười? Không ai biết có bao nhiêu nguyên nhân đẩy một số đọc thật. @fig:sca-bars-to-bell cho thấy điều gì thay đổi khi có 2, 10 và 50 nguyên nhân. Tính theo bước thì đống ấy rộng ra, nhưng hình vẽ theo đơn vị $s$ của chính nó, nên trên trang giấy cả ba ngọn đồi rộng bằng nhau. Các bậc thang mịn dần. Đường viền ngày càng sát một đường cong trơn.

::: figure fig:sca-bars-to-bell {fig=f3-03-bars-to-bell width=1 interactive=bars-to-bell}
Đống đồng xu biến thành hình chuông. Mọi cách rơi của 2, 10 và 50 đồng xu, vẽ theo tỉ phần, với đường cong hình chuông ở trên. Trục ngang là khoảng cách đến trung bình, tính theo độ lệch chuẩn. Các cột là chính xác.
:::

Không nhất thiết phải là đồng xu. Hãy lấy xúc xắc, hoặc những cái đẩy lớn nhỏ khác nhau, hoặc những nguyên nhân ít khi đẩy lên nhưng đẩy mạnh. Miễn là có nhiều nguyên nhân và không cái nào lấn át phần còn lại, tổng sẽ đến gần cùng một đường cong. Đó là một định lí toán học, [định lí giới hạn trung tâm]{.idx}, và ta dùng nó mà không chứng minh.

::: model mod:sca-bell (Đường cong hình chuông) {lean="none: một mô hình về độ phân tán của các số đọc thật"}
Giả định ba điều về một số đọc:

- Nhiều nguyên nhân đẩy nó, và các cái đẩy cộng lại.
- Không cái đẩy nào lớn hơn hẳn mọi cái khác.
- Các cái đẩy không phụ thuộc nhau.

Khi đó một đám đông lớn các số đọc có hình dáng gần đúng là **phân bố chuẩn**, còn gọi là đường cong hình chuông. Khoảng 68 phần trăm số đọc nằm trong một độ lệch chuẩn quanh trung bình, 95 phần trăm trong hai, và 99,7 phần trăm trong ba.
:::

@fig:sca-areas-of-the-bell vẽ ba tỉ phần ấy thành diện tích.

::: figure fig:sca-areas-of-the-bell {fig=f3-03-areas-of-the-bell width=1}
Bao nhiêu phần của hình chuông nằm trong một, hai và ba độ lệch chuẩn quanh trung bình. Diện tích sẫm là tỉ phần của số đọc.
:::

Ba con số này đủ cho phần lớn công việc, và bạn có thể nhớ chúng theo kiểu mấy phần mấy. Cứ ba số đọc thì một số nằm cách trung bình hơn một $s$. Cứ hai mươi số đọc thì một số nằm cách hơn hai $s$. Cứ 370 số đọc thì một số nằm cách hơn ba $s$.

Đường cong có một công thức, và bạn sẽ gặp nó trong sách khác. Với các số đọc có trung bình $\bar{x}$ và độ lệch chuẩn $s$, chiều cao của nó tại $x$ là
$$ \frac{1}{s\sqrt{2\pi}}\; e^{-(x - \bar{x})^2/(2s^2)}. $$ {#eq:sca-bell}
Thừa số đứng trước làm cho toàn bộ diện tích bằng 1. Sách này vẽ đường cong và dùng ba tỉ phần. Nó không bao giờ bắt bạn thay số vào @eq:sca-bell.

## Thanh kim loại có phải hình chuông không? {#sec:sca-rod-and-bell}

@fig:sca-magnesium-and-the-bell đặt đường cong có trung bình và $s$ của thanh kim loại lên 100 kết quả của nó. Không có gì phải chỉnh bằng mắt. Đường cong khớp với ngọn đồi khá tốt. Hình chuông hứa 68, 95 và 99,7 kết quả trong một, hai và ba $s$, còn nhà hoá học có 74, 97 và 99. Khi chỉ có 100 kết quả, tình cờ mà chênh nhau cỡ ấy là chuyện thường.

::: figure fig:sca-magnesium-and-the-bell {fig=f3-03-magnesium-and-the-bell width=0.9}
100 kết quả và đường cong hình chuông có cùng trung bình, 0,0678 phần trăm, và cùng độ lệch chuẩn, 0,0030 phần trăm. Đường cong có diện tích bằng diện tích các cột. Số liệu: [@youden1984, Table 6].
:::

Một kết quả không khớp. Kết quả lẻ loi 0,082 nằm cao hơn trung bình 4,7 độ lệch chuẩn. Trên hình chuông, cứ 370 000 số đọc mới có một số nằm xa chừng ấy hoặc xa hơn. Nhà hoá học chỉ đo 100 lần. @fig:sca-how-rare-far-out cho thấy tỉ phần giảm nhanh thế nào theo khoảng cách. Vì vậy khó tin rằng kết quả này đến từ cùng những nguyên nhân nhỏ như các kết quả khác. Có lẽ một nguyên nhân lớn hơn đã xen vào, và khi đó giả định thứ hai của mô hình không còn đúng. Hình chuông không nói được đó là nguyên nhân nào.

::: figure fig:sca-how-rare-far-out {fig=f3-03-how-rare-far-out width=0.85}
Tỉ phần số đọc của hình chuông nằm xa trung bình hơn một khoảng cách cho trước, tính cả hai phía. Mỗi bậc trên trục đứng là 100 lần. Ở chỗ đường cong gặp đường đứt nét, trong 100 số đọc có khoảng một số nằm xa chừng ấy hoặc xa hơn. Chấm đỏ là kết quả lẻ loi 0,082 của thanh kim loại. Số liệu: [@youden1984, Table 6].
:::

## Không phải đống nào cũng là hình chuông {#sec:sca-not-a-bell}

Người ta hay vẽ hình chuông trước rồi mới nhìn số đọc sau. Hãy làm ngược lại, vì giả định nào cũng có thể sai. @fig:sca-not-every-heap-is-a-bell có ba trường hợp.

::: figure fig:sca-not-every-heap-is-a-bell {fig=f3-03-not-every-heap-is-a-bell width=1}
Ba đống không phải hình chuông, cả ba đều do tính toán. (a) Chữ số cuối của một số hiện không bao giờ đứng yên. (b) Thời gian chờ tiếng lách cách kế tiếp của máy đếm, theo đơn vị thời gian chờ trung bình. (c) Chai từ hai cái máy, một máy đặt ở 500 mL, một máy ở 506 mL, mỗi máy có độ lệch chuẩn 1,2 mL. Trục đứng là tỉ phần của số đọc.
:::

- Ở (a) chỉ có một nguyên nhân: đúng lúc bạn nhìn. Các chữ số từ 0 đến 9 xuất hiện như nhau. Không có ngọn đồi nào.
- Ở (b), một máy đếm đứng cạnh một nguồn phóng xạ yếu, và bạn chờ tiếng lách cách kế tiếp. Một sự kiện duy nhất kết thúc lần chờ, nên không có gì cộng lại. Chờ ngắn là hay gặp nhất, và thỉnh thoảng bạn phải chờ lâu. Trung bình thậm chí không ở gần đỉnh của đống.
- Ở (c), mỗi máy có nhiều nguyên nhân nhỏ, nhưng có một nguyên nhân lớn hơn tất cả chúng cộng lại: máy nào đã rót chai ấy. Đống này có hai ngọn đồi. Trung bình của nó, 503 mL, là thể tích mà rất ít chai có.

Biểu đồ tần số cho thấy những điều ấy trong một cái nhìn, còn $\bar{x}$ và $s$ thì không. Vì thế hãy vẽ trước, tính sau.

Ngay cả một hình chuông đẹp cũng chỉ là mô hình. Đường cong không bao giờ xuống đến không, nên nó dành một tỉ phần tí hon cho đồng xu có khối lượng âm. Ở gần giữa, nó là người dẫn đường tốt. Ở tít ngoài hai cái đuôi, nơi có ít số đọc, đừng tin nó.

::: check chk:where-the-bell-comes-from
1. Tung bốn đồng xu. Dùng số cách sau bốn cái đẩy. Bao nhiêu phần trong tất cả các cách cho đúng hai mặt ngửa?
2. Bạn có 200 số đọc, và chúng theo hình chuông. Theo bạn, bao nhiêu số nằm cách trung bình hơn một $s$?
3. Một cái máy rót trung bình 500 mL vào chai, và $s = 2$ mL. Các lần rót theo hình chuông. Bao nhiêu phần số chai có ít hơn 496 mL?
4. Có người cân tất cả mọi người trong một trường tiểu học, cả học sinh lẫn giáo viên, rồi vẽ biểu đồ tần số. Giả định nào của hình chuông không còn đúng?
:::

Cho đến đây, mỗi số đọc đứng một mình. Trên nhãn của thanh kim loại lại là một trung bình. Trung bình có phân tán không, và phân tán bao nhiêu?
