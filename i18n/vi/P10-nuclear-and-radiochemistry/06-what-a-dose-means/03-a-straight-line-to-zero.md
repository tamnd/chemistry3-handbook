---
title: Một đường thẳng về đến số không
source: content/P10-nuclear-and-radiochemistry/06-what-a-dose-means/03-a-straight-line-to-zero.md
source_hash: 29e2b688
translator: agent:vi-2026-12
reviewed_by: ""
---

Một liều nhỏ làm gì? Bạn không thể nhìn một người mà thấy được. Một ca ung thư không mang tấm nhãn nào ghi tên nguyên nhân của nó. Tất cả những gì người ta làm được là đếm trong những nhóm lớn rồi so sánh.

## Người ta đã đếm những gì {#sec:dse-what-was-counted}

Hai cuộc đếm lớn mang phần lớn những gì đã biết.

*Người dân Hiroshima và Nagasaki.* Các nhà nghiên cứu đã theo dõi 105 444 người, phần lớn là những người sống sót sau hai quả bom năm 1945. Từ năm 1958 đến năm 2009, họ đếm được 22 538 ca ung thư đầu tiên. Họ ước lượng rằng 992 ca trong số đó, khoảng bốn trên một trăm, là do bức xạ [@grant2017]. Những người này nhận liều trong khoảnh khắc, và với mỗi người, có ai đó đã tính liều ấy từ chỗ người ấy đứng.

*Người lao động ở ba nước.* Ở Pháp, Anh và Mỹ, 309 932 người trong ngành hạt nhân đã đeo suốt nhiều năm một tấm thẻ nhỏ ghi lại liều của họ. Tổng trung bình là khoảng 20 mGy cho cả những năm làm việc. Đến cuối, 28 089 người trong số họ đã chết vì một loại ung thư thể đặc. Tỉ suất của những cái chết này tăng theo liều, thêm 52 phần trăm cho mỗi gray. Khoảng tin cậy 90 phần trăm đi từ 27 đến 77 phần trăm [@richardson2023]. Những khoảng được lập theo cách này chứa giá trị thật trong khoảng 90 trên 100 nghiên cứu.

Hãy thử cảm nhận xem điều ấy khó đến đâu. Với liều trung bình 20 mGy, 52 phần trăm cho mỗi gray nghĩa là thêm khoảng *một* phần trăm. Khoảng 300 trong 28 089 cái chết sẽ đi cùng bức xạ. Căn bậc hai của 28 089 là 168. Vậy ngay cả trong một nhóm 300 000 người, hiệu ứng cũng chỉ lớn khoảng gấp đôi độ dao động ngẫu nhiên của con số tổng. Các nhà nghiên cứu đi được xa hơn, vì họ so sánh những người có liều nhiều với những người có liều ít.

## Các cuộc đếm dừng ở đâu {#sec:dse-where-counts-end}

Trong đời một người ở Mỹ, ung thư được tìm thấy ở khoảng 39 trên 100 người [@ncistatistics2026]. Chuyện này xảy ra mà không cần thêm bức xạ nào, và nó là phần nền của mọi cuộc đếm như thế. Cơ quan có thẩm quyền của Mỹ nói rằng sau 100 mSv nhận trong một lần, khoảng 99 trên 100 người sẽ *không* bị ung thư vì nó [@epafacts2026]. Lật ngược lại thì khoảng một trên 100 sẽ bị.

::: example ex:dse-one-in-a-hundred (Một trong một trăm, bên cạnh ba mươi chín)
*Câu hỏi.* Một nhóm 100 người, mỗi người nhận 100 mSv, tất cả trong một lần. *Bạn chờ đợi thấy gì, và nói được gì về một người trong số họ?*

*Cả nhóm.* Khoảng 39 người trong số họ dù thế nào cũng sẽ bị ung thư. Thêm khoảng một người nữa là do liều. Vậy số trung bình đi từ 39 lên 40.

*Sự ngẫu nhiên.* Trong những nhóm 100 người với xác suất 39 phần trăm, con số nhảy từ nhóm này sang nhóm khác, cỡ $\sqrt{100\times0{,}39\times0{,}61} = 4{,}9$. Thêm một ca thì chìm mất trong đó.

*Một người.* Nếu một người trong nhóm bị ung thư thì xác suất để liều là nguyên nhân vào khoảng 1 trên 40. Không ai nói được hơn thế, và không xét nghiệm nào thấy được.

*Kiểm tra.* Bây giờ hãy lấy 10 000 người như thế. Trung bình là 3900 ca khi không có liều và 4000 ca khi có. Bước nhảy là $\sqrt{10\,000\times0{,}39\times0{,}61} = 49$. Bây giờ 100 ca thêm lớn gấp đôi bước nhảy, và một cuộc đếm cẩn thận bắt đầu thấy chúng.
:::

::: figure fig:dse-hundred-people {fig=p10-06-hundred-people width=1}
Một trăm người sau khi mỗi người nhận 100 mSv. Màu xám: 39 người dù thế nào cũng sẽ bị ung thư. Vòng tròn: thêm một người. Vòng tròn nằm ở chỗ nào? Không ai biết, nên vẽ ở đâu cũng được.
:::

Bây giờ hãy giảm liều xuống. Trong @fig:dse-dots-and-line, bảy nhóm có liều khác nhau, và một chương trình đã gieo các ca một cách ngẫu nhiên.

::: figure fig:dse-dots-and-line {fig=p10-06-dots-and-a-line interactive=dse-dots-and-a-line width=1}
Bảy nhóm, mỗi nhóm 10 000 người. Đường thẳng là quy tắc đã dùng để gieo các ca, và các thanh dài hai độ không đảm bảo chuẩn về mỗi phía. Trong phần màu xám, hiệu ứng nhỏ hơn thanh. Số mô phỏng, với các nhóm tự nghĩ ra.
:::

Ở bên phải mọi thứ đều ổn. Các điểm leo lên, và đường thẳng đi cùng chúng. Trong phần màu xám của hình in, cả hai điểm nằm dưới đường của trường hợp không có liều. Ai tin vào hai điểm này sẽ nói rằng một liều nhỏ thì bảo vệ, vậy mà các ca đã được gieo theo quy tắc ngược lại. Đó là trò của sự ngẫu nhiên, và với những lần gieo khác thì các điểm nằm bên trên. Thêm người thì giúp được: các thanh ngắn lại theo căn bậc hai của số người. Nhưng phần màu xám không bao giờ biến mất. Nó chỉ hẹp lại.

Bao nhiêu người thì đủ? Hãy đòi hiệu ứng phải lớn bằng hai độ không đảm bảo chuẩn.

::: derivation der:dse-people-needed (Một cuộc đếm cần bao nhiêu người) {lean="none: một quy tắc thô từ căn bậc hai của một số đếm"}
*Hiệu ứng.* Gọi $c$ là xác suất thêm cho mỗi milisievert, vậy ở liều $E$ thì phần số ca cao hơn $c\,E$. Với một trên 100 cho 100 mSv, $c = 10^{-4}$ cho mỗi milisievert.

*Bước nhảy.* Trong một nhóm $N$ người, mà một phần $p$ dù thế nào cũng bị ung thư, thì phần ấy nhảy cỡ $\sqrt{p(1-p)/N}$ (@def:cha-binomial).

*So sánh.* Đòi $c\,E = 2\sqrt{p(1-p)/N}$, rồi giải ra số người:
$$ N = \frac{4\,p\,(1-p)}{(c\,E)^2} $$ {#eq:dse-people}
:::

Liều đứng ở đó với bình phương của nó. *Liều nhỏ đi mười lần thì cần nhiều người hơn một trăm lần.* Với 100 mSv, quy tắc cho khoảng 10 000 người, với 10 mSv thì khoảng một triệu, và với 1 mSv thì gần một trăm triệu (@fig:dse-people-needed). Và mỗi người trong số đó cần một liều đã biết, một cuộc đời đã biết và một người thật giống mình trong nhóm không có liều. Đến một lúc nào đó, không nước nào đủ lớn.

::: figure fig:dse-people-needed {fig=p10-06-why-more-people-are-needed width=1}
Số người mà một cuộc đếm cần, theo liều. Tính bằng @eq:dse-people với phần 39 phần trăm.
:::

## Bốn cách vẽ một đường {#sec:dse-four-lines}

Bạn làm gì với phần màu xám? Bạn có các điểm ở bên phải, và ở liều bằng không thì cái hại thêm bằng không. Giữa hai chỗ ấy, các cuộc đếm để ngỏ ít nhất bốn dạng.

::: figure fig:dse-four-lines {fig=p10-06-four-lines-to-zero width=1}
Bốn cách đi từ những điểm tốt đầu tiên xuống đến số không. Các đường mô hình qua những điểm tự nghĩ ra.
:::

*A*, một đường thẳng. *B*, một đường cong bắt đầu gần như nằm ngang rồi dốc dần. *C*, một ngưỡng: dưới một liều nào đó thì không có gì xảy ra cả. *D*, một đường cong nằm trên đường thẳng ở các liều nhỏ. Có người còn khẳng định một dạng thứ năm, một chỗ trũng xuống dưới số không: khi đó một ít bức xạ lại tốt cho bạn.

Các cuộc đếm lớn nói gì? Với những người lao động, một đường thẳng khớp đủ tốt với cả khoảng liều. Nhưng khi chỉ dùng các liều đến 100 mGy thì đường ấy dốc hơn khoảng gấp đôi: 112 phần trăm cho mỗi gray, với một khoảng từ 45 đến 180 phần trăm [@richardson2023]. Điều này nghiêng về *D*. Ở hai thành phố, các con số của phụ nữ khớp với một đường thẳng, còn các con số của đàn ông uốn lên, và điều này nghiêng về *B*. Chính các tác giả nói rằng dạng của đường là chưa chắc [@grant2017]. Vậy các cuộc đếm không quyết định được. Những người đặt ra quy định thì phải quyết định.

::: definition def:dse-straight-line (Đường thẳng làm quy tắc) {concept=linear-no-threshold lean="none: một quy tắc để lập kế hoạch, không có gì cần chứng minh"}
**Mô hình tuyến tính không ngưỡng** nói rằng xác suất thêm của ung thư tăng tỉ lệ với liều, xuống tận số không, và không liều nào nhỏ đến mức xác suất của nó đúng bằng không. Nửa liều là nửa xác suất.
:::

Quy tắc này dùng cho việc bảo vệ, và ở đó nó có ba mặt tốt. Nó đơn giản. Có thể cộng các liều, dù chúng đến hôm nay hay sang năm. Và nó không hứa một sự an toàn mà chưa ai chứng tỏ. Cơ quan có thẩm quyền của Mỹ dùng nó, và Viện Hàn lâm Khoa học Quốc gia ở đó khuyên dùng nó [@epafacts2026]. Không phải ai cũng đồng ý. Năm 2005, các viện hàn lâm khoa học và y học của Pháp đã bác bỏ nó đối với các liều nhỏ. Và Hội Vật lí Sức khoẻ ở Mỹ khuyên không nên ước lượng nguy cơ ở gần liều tự nhiên hoặc dưới mức ấy, vì các con số quá không chắc [@wikipedialnt2026].

*Quy tắc để lập kế hoạch không phải là định luật tự nhiên.* Không ai có thể nói "liều nhỏ này đã gây hại cho người này". Cũng không ai có thể nói "đã chứng minh rằng liều nhỏ này không gây ra gì". Điều bạn nói được là: nếu có một hiệu ứng thì nó nhỏ đến mức những cuộc đếm lớn nhất cũng không thấy được. Đó cũng là một con số, và là một con số mạnh.

::: figure fig:dse-check-line {fig=p10-06-check-what-does-the-line-say width=1}
Bốn câu về các liều nhỏ. Câu nào do đường thẳng nói, và câu nào do các cuộc đếm nói?
:::

::: check chk:a-straight-line-to-zero
1. Hãy đi qua các câu của @fig:dse-check-line. Ghi "quy tắc", "số đếm" hoặc "không cái nào" bên cạnh mỗi câu.
2. @eq:dse-people đòi bao nhiêu người ở 50 mSv?
3. Một nghiên cứu với 2000 người không tìm thấy hiệu ứng nào của 5 mSv. Đó có phải là bằng chứng rằng không có hiệu ứng nào?
4. Quy tắc cho xác suất một trên 10 000 đối với 1 mSv. Trong một thị trấn, mỗi người trong 50 người nhận 1 mSv. Vì sao nói rằng 0,005 người sẽ mắc bệnh là vô nghĩa?
:::
