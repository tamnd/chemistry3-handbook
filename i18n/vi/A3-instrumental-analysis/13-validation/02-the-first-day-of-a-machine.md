---
title: Ngày đầu tiên của một cái máy
source: content/A3-instrumental-analysis/13-validation/02-the-first-day-of-a-machine.md
source_hash: bae3f048
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba cánh cửa {#sec:vad-three-doors}

Một cái máy mới nằm trong thùng ở hành lang. Nó có tên tuổi, nó đắt tiền, và trên cùng có một tờ giấy chứng nhận. Tờ giấy nói rằng mọi phép thử đều đạt. *Hôm nay nó có được đo nước của bạn không?*

Chưa. Các phép thử ấy làm trên bàn của nhà sản xuất, trước khi một chiếc xe tải chở máy đi một nghìn kilômét. Và chúng làm với mẫu của nhà sản xuất, một mẫu sạch. Vì thế cái máy phải đi qua ba cánh cửa (@fig:vad-first-day). Các phòng thí nghiệm làm thuốc đặt tên cho từng cánh cửa [@todde2017].

::: figure fig:vad-first-day {fig=a3-13-first-day width=1}
Ba cánh cửa cho một cái máy mới. Các tên dưới cánh cửa là tên trong những quy định về thuốc.
:::

*Nó đã ở đây chưa?* Đúng cái máy cần có đã đến, đủ mọi bộ phận và giấy tờ, và đứng đúng chỗ của nó, xa cửa sổ và xa cửa ra vào. Việc này gọi là *đánh giá lắp đặt* (installation qualification).

*Nó có chạy không?* Từng bộ phận, xét riêng, làm đúng điều nó hứa. Một cái bơm đặt ở 1 mL/phút chảy vào một cái bình trên cân trong mười phút, và bạn cân được 10 g nước. Các vạch đã biết của một cái đèn hiện ra ở đúng bước sóng, như trong @sec:grt-known-line. Đây là *đánh giá vận hành* (operational qualification).

*Nó có làm được việc của ta không?* Bây giờ nó nhận các mẫu của bạn, ngày này qua ngày khác, với người của bạn. Đây là *đánh giá hiệu năng* (performance qualification).

Tờ giấy chứng nhận giúp được ở cánh cửa thứ hai và không nói gì về cánh cửa thứ ba. Và sau cánh cửa thứ ba còn có việc thẩm định phương pháp, đó lại là chuyện khác. Các cánh cửa thử một *cái máy*. Thẩm định thử *cả một cách làm việc*, từ mẫu đến con số, và cái máy là một phần của cách ấy.

## Mỗi buổi sáng một phép thử nhỏ {#sec:vad-morning-test}

Cái máy đã qua các cánh cửa vào tháng Một. Hôm nay là một ngày tháng Sáu. Một cái gioăng đã cũ, và có người vừa rót thêm dung môi. *Hôm nay nó có được làm việc không?*

Không ai lặp lại được mọi phép thử mỗi buổi sáng. Vì thế người ta chọn vài con số hay hỏng trước nhất. Với một máy sắc kí lỏng, bạn tiêm vài lần một hỗn hợp đã biết và nhìn bốn điều (@fig:vad-morning-test). Các phòng thí nghiệm gọi đó là *phép thử sự phù hợp của hệ thống* (system suitability test).

::: figure fig:vad-morning-test {fig=a3-13-morning-test width=1}
Một pic của buổi sáng và những con số người ta đọc từ nó. Con số thứ tư cần những lần tiêm lặp lại. Một mô hình.
:::

- *Thời gian.* Nếu pic ra sớm hoặc muộn thì dòng chảy, dung môi hoặc nhiệt độ đã thay đổi.
- *Số đĩa.* Theo @law:clm-plates, pic ở @fig:vad-morning-test có $5{,}54 \times (3{,}40/0{,}160)^2 = 2502$ đĩa.
- *Cái đuôi.* Hãy đo bề rộng ở một phần hai mươi chiều cao. Gọi $a$ là phần trước đỉnh và $b$ là phần sau đỉnh. Khi ấy
$$ T = \frac{a+b}{2a} $$ {#eq:vad-tail}
bằng 1 với một pic có hai bên bằng nhau, và lớn hơn 1 với một pic có đuôi. Ở đây nó là $(0{,}15 + 0{,}24)/0{,}30 = 1{,}3$.
- *Độ phân tán của các diện tích* qua năm hoặc sáu lần tiêm. Nó thử cùng một lúc giọt mẫu, cái van và đầu dò.

Một mẫu trắng cũng phải có mặt. Một pic trong mẫu trắng là từ mẫu trước hoặc từ đồ thuỷ tinh.

Giới hạn thế nào là tốt? Đây là vài giới hạn có thật. Một nhóm nghiên cứu đo vitamin C, caffeine và chất đắng của quả bưởi muốn có ít nhất 2000 đĩa và đuôi nhiều nhất là 2 [@abualhasan2026]. Họ tìm được:

| Chất | Số đĩa | Đuôi |
| --- | --: | --: |
| vitamin C | 2094 | 1,4 |
| caffeine | 2292 | 1,3 |
| naringin, từ quả bưởi | 3660 | 1,5 |

Cả ba đều đạt. Nhưng vitamin C chỉ hơn giới hạn chưa đến 5 phần trăm. Một phép thử như thế cho bạn biết nhiều hơn là có hay không. Nó cho bạn biết phải canh chừng con số nào.

## Một cái cột già đi {#sec:vad-old-column}

Một cái cột không vỡ như cái cốc. Nó phai dần. Một ít chất bẩn của mỗi mẫu đọng lại ở đầu cột, và các pic rộng ra, dài ra.

::: figure fig:vad-old-column {fig=a3-13-column-gets-old width=1}
Bốn mươi buổi sáng của một cái cột. Số đĩa giảm và cái đuôi dài ra. Vào buổi sáng thứ 35, cái đuôi vượt giới hạn. Các đường nét đứt là những giới hạn. Một mô hình.
:::

Hãy đọc @fig:vad-old-column từ trái sang phải. Không buổi sáng nào trông tệ khi đứng cạnh buổi sáng trước nó. Chỉ cả hàng mới cho thấy điều gì đang đến. Nếu giữ một biểu đồ, bạn có thể đặt mua một cái cột mới vào tuần thứ 6, thong thả. Nếu chỉ ghi "đạt" vào một danh sách, bạn sẽ biết điều đó đúng vào ngày không còn gì chạy nữa.

Đây chính là biểu đồ kiểm soát của A1 (@def:qua-control-chart), với một điểm khác. Ở đó bạn canh *kết quả* của một mẫu không bao giờ thay đổi. Ở đây bạn canh *cái máy*, trước khi có kết quả. Bạn cần cả hai. Một cái máy có thể có những pic rất đẹp và một dung dịch chuẩn sai.

::: figure fig:vad-may-it-work {fig=a3-13-may-it-work-today width=1}
Năm buổi sáng của một cái máy. Các giới hạn ghi ở trên cùng. Cột cuối là quyết định, kèm lí do. Các con số do chúng tôi đặt ra.
:::

## Bốn con số, bốn cái chuông {#sec:vad-four-alarms}

Nếu bốn con số là tốt thì sao không canh mười? Vì con số nào cũng có thể reo mà không có lí do.

::: example ex:vad-false-alarm (Bốn con số và hai mươi buổi sáng)
Một phòng thí nghiệm đặt giới hạn ở hai độ lệch chuẩn cho cả bốn con số. Cái máy hoàn toàn ổn. Phép thử làm công việc phải dừng thường xuyên đến mức nào?

Một con số ở lại bên trong với xác suất 0,9545. Ta coi bốn con số là độc lập. Vậy cả bốn ở lại bên trong với xác suất $0{,}9545^4 = 0{,}830$. Tức là trong 100 buổi sáng thì có 17 buổi chuông reo mà chẳng có gì hỏng.

Một tháng có 20 buổi sáng làm việc. Xác suất để tất cả đều yên ổn là $0{,}830^{20} = 0{,}024$. *Trong 100 tháng thì có 98 tháng gặp ít nhất một báo động giả.*

Với giới hạn ở ba độ lệch chuẩn, một con số ở lại bên trong với xác suất 0,9973. Vẫn phép tính ấy cho báo động giả ở 1,1 phần trăm số buổi sáng, và ở 19 trong 100 tháng.
:::

Bạn đã gặp phép tính này cho một con số ở @ex:qua-false-alarm. Với bốn con số thì tệ hơn. Và người ta quen dần với báo động. Sau lần giả thứ năm, sẽ có người tắt chuông, hoặc bấm "làm lại" cho đến khi phép thử đạt. Vậy hãy chọn ít con số, đặt giới hạn ở chỗ công việc bắt đầu bị hại, và viết sẵn từ trước bạn sẽ làm gì khi một con số rơi ra ngoài. "Chúng tôi lặp lại một lần, và nếu lại trượt thì chúng tôi dừng" là một kế hoạch. "Chúng tôi lặp lại cho đến khi đạt" là một cách để không nhìn thấy.

## Còn máy đo phổ của chính bạn? {#sec:vad-own-morning}

Bạn cũng có một cái máy: cái hộp, tấm phim và chiếc điện thoại (@lab:grt-own-spectrometer). Phép thử buổi sáng của nó cần ba tấm ảnh, và các quy tắc an toàn của bài thực hành ấy cũng áp dụng cho chúng.

1. Một mẫu trắng. Nó cho biết có ánh sáng lọt vào từ đâu đó không, và có gì bám trên cốc không.
2. Một cốc đã biết, chẳng hạn cốc ở giữa hàng của bạn. Độ hấp thụ của nó phải như lần trước, trong phạm vi độ phân tán của bạn.
3. Vẫn cốc ấy một lần nữa, sau khi bạn đã lấy nó ra rồi đặt lại.

Nếu tấm ảnh thứ ba khác tấm thứ hai nhiều hơn mọi khi thì cái cốc không đứng đúng chỗ. Nếu hai tấm khớp nhau mà khác tuần trước thì hãy kiểm tra cái đèn hoặc dung dịch. Bạn đã biết ba tấm ảnh này từ những chương đầu. Bây giờ chúng có một mục đích: chúng quyết định xem các con số của hôm nay có được ghi vào sổ không.

::: check chk:vad-may-it-work
@fig:vad-check-work là phép thử sáng nay của một cái máy mà hôm qua vẫn tốt.

1. Con số nào nằm ngoài giới hạn của nó?
2. Hãy nêu một nguyên nhân phù hợp. Những nguyên nhân nào không phù hợp, vì nếu vậy thì một con số khác cũng đã thay đổi?
3. Bạn làm gì trước tiên?
:::

::: figure fig:vad-check-work {fig=a3-13-check-may-it-work width=1}
Câu hỏi kiểm tra. Sáu lần tiêm hỗn hợp đã biết sáng nay, mỗi lần có bốn con số. Ba giới hạn vẽ bằng nét đứt. Với các diện tích, giới hạn là độ phân tán 2 phần trăm. Một mô hình.
:::
