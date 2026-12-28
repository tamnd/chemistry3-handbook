---
title: Làm sao người ta biết
source: content/P9-photochemistry/02-a-map-after-the-flash/06-how-one-knows.md
source_hash: b67974bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai có đồng hồ bấm giờ cho một nanô giây, và chưa con mắt nào thấy một phân tử chờ. Vậy một con số như 2,6 ns từ đâu ra? Mục này có hai câu trả lời. Một cách đếm ánh sáng, cách kia theo dõi một màu.

## Mỗi lần một photon {#sec:jab-one-photon}

Thời gian sống là trung bình của nhiều thời gian chờ. Vậy hãy đo một thời gian chờ, rồi đo thêm một triệu nữa.

Một ánh chớp ngắn của laser đi vào dung dịch. Cùng lúc đó, một đồng hồ điện tử bắt đầu chạy. Rồi cái máy chờ một photon duy nhất của sự phát sáng. Khi đầu dò bắt được nó, đồng hồ dừng. Thế là có một thời gian, chẳng hạn 1,7 ns. Máy tính đặt một dấu vào ô từ 1,5 đến 2,0 ns. Rồi ánh chớp kế tiếp đến [@wei2017].

::: figure fig:jab-one-photon {fig=p9-02-one-photon-at-a-time width=1 interactive=one-photon-at-a-time}
Bắt đầu, chờ, dừng, thêm một dấu. Trên trang web, bạn đi qua các bước và gửi thêm ánh chớp. Các thời gian là tự nghĩ ra.
:::

Sau nhiều ánh chớp, các ô chứa một bức tranh. Các ô sớm thì cao, các ô muộn thì thấp, và các đỉnh ô đi theo sự suy giảm. Mỗi photon chỉ kể thời gian của chính nó. Cùng nhau, chúng kể ra thời gian sống. Phương pháp này có cái tên dài *đếm đơn photon tương quan thời gian* (tiếng Anh: time-correlated single photon counting).

::: figure fig:jab-histogram {fig=p9-02-histogram-grows width=1}
Cùng một sự suy giảm tự nghĩ ra với thời gian sống 3,0 ns, nhìn bằng 50, 500 và 5000 photon. Đường kẻ là đường cong thật. Với 50 photon, bạn đoán được là nó giảm. Với 5000, bạn thấy nó giảm như thế nào.
:::

Trung bình của mọi thời gian đến là một ước lượng của $\tau$. Trong các bản ghi tự nghĩ ra của chúng tôi, đó là 3,32 ns với 50 photon, 3,13 ns với 500 và 2,96 ns với 5000. Bạn có thể trông đợi nó đúng đến mức nào? Độ phân tán của một số đếm $N$, so với chính số đếm ấy, là $1/\sqrt{N}$ (@eq:noi-share), và ở đây cũng thế: 14 phần trăm với 50 photon, 4,5 phần trăm với 500 và 1,4 phần trăm với 5000. Cả ba bản ghi đều nằm trong giới hạn này.

Có một cái bẫy, và là một cái bẫy đẹp. Đồng hồ dừng ở photon *đầu tiên*. Nếu sự phát sáng mạnh đến mức sau một ánh chớp có hai photon đến, photon thứ hai không được đếm. Photon thứ hai luôn là photon muộn. Vậy các thời gian muộn bị mất, và thời gian sống ra quá ngắn. Cách chữa nghe rất lạ: *làm cho ánh sáng yếu đi.* Người ta chỉnh máy sao cho chỉ khoảng một trong một trăm ánh chớp cho được một photon [@wikipediaultrafast2026], hoặc nhiều nhất là năm trong một trăm [@fratta2026]. Các ánh chớp khác bị phí đi, mà laser thì có rất nhiều.

## Một đường cong thành đường thẳng {#sec:jab-line}

Làm sao đọc $\tau$ từ các ô? Hãy đặt các số đếm lên một thang luỹ thừa của mười. Theo @eq:jab-decay

$$ \ln F = \ln F_0 - \frac{t}{\tau} , $$ {#eq:jab-line}

trong đó $F$ là sự phát sáng mà đầu dò thấy. Đó là một đường thẳng, và thời gian sống càng ngắn thì nó càng dốc xuống.

::: figure fig:jab-line-figure {fig=p9-02-line-on-a-power-scale width=1}
5000 photon của @fig:jab-histogram trên một thang luỹ thừa của mười. Các điểm nằm trên một đường thẳng. Nó giảm xuống còn một phần mười trong 6,9 ns, vậy $\tau = 6{,}9/2{,}303 = 3{,}0$ ns. Ở cuối, mỗi ô chỉ còn vài photon, và các điểm bắt đầu nhảy.
:::

Để đọc, bạn không cần logarit và không cần máy tính. Hãy tìm khoảng thời gian mà đường thẳng giảm xuống còn một phần mười, rồi chia cho 2,3.

Đường thẳng còn làm được nhiều hơn. Nó cho biết có phải bạn chỉ có *một* loại phân tử, trong một loại môi trường, hay không. Một chỗ gãy nghĩa là có hai thời gian sống, hoặc có điều gì khác không ổn. Ở Bài tập 11, bạn tìm ra hai chất màu trong một cốc theo cách này.

## Đi theo một màu {#sec:jab-colour}

Nhiều phân tử kích thích không cho ánh sáng. Làm sao đo thời gian của một triplet không phát sáng?

Bạn nhìn màu của nó. Phía trên một phân tử kích thích là những mức khác với phía trên một phân tử ở S₀, vì thế nó nhận ánh sáng khác. Bạn đã gặp phương pháp này ở @sec:jum-two-flashes: một ánh chớp mạnh tạo ra các phân tử kích thích, và một chùm sáng thứ hai nhìn xuyên qua cốc và thấy một màu mới đến rồi đi. Khi Ronald Norrish và George Porter dựng một cái máy như thế trong những năm sau 1945, nó thấy được những gì sống một phần nghìn giây trở xuống [@porter1967]. Hai ông cùng nhận một nửa giải Nobel Hoá học năm 1967, và nửa kia thuộc về Manfred Eigen [@nobelchemistry1967]. Ngày nay, ánh chớp thứ hai có thể theo sau ánh chớp thứ nhất chỉ vài femtô giây. Con số 180 fs của β-carotene được tìm ra bằng một phương pháp họ hàng với phương pháp này.

Hai phương pháp giúp nhau. Ánh sáng kể về những trạng thái phát sáng. Màu kể về những trạng thái không phát sáng.

## Hai bài báo, hai con số {#sec:jab-two-papers}

Bây giờ đến phần thành thật. Chúng tôi lấy 19,2 ns cho quinine, từ bản báo cáo về một chất chuẩn trong acid loãng [@velapoldi1980]. Năm 2018, một nhóm nghiên cứu ở Na Uy thử một kính hiển vi bằng quinine sulfate trong sulfuric acid đặc hơn, 1 mol/L. Họ tìm được 2,3 ns [@kristoffersen2018]. Hai con số khác nhau tám lần.

Có phải do acid không? Không. Bản báo cáo về chất chuẩn có một bảng cho câu hỏi này. Ở đó, lượng H⁺ trong sulfuric acid đi từ 0,01 đến 10 mol/L, và thời gian sống ở trong khoảng 19 đến 22 ns. Ở 1 mol/L, nó là 20,2 ns. Vậy chất lỏng không phải là lí do, và ta phải nhìn vào phép đo.

Có một điều kiểm tra được bằng dụng cụ của chương này. Laser của kính hiển vi gửi một ánh chớp cứ mỗi 12,5 ns. Trong thời gian ấy, một sự phát sáng có thời gian sống 19,2 ns chỉ giảm xuống $\mathrm{e}^{-12{,}5/19{,}2} = 0{,}52$. Vậy khi ánh chớp kế tiếp đến, một nửa ánh sáng của ánh chớp trước vẫn còn đó. Với một cái máy như thế, khó mà thấy được một thời gian sống dài hơn khoảng cách giữa hai ánh chớp. Có thể cái máy chỉ thấy một phần nhanh hơn của sự phát sáng. Đó là phỏng đoán của chúng tôi. Chính nhóm nghiên cứu viết rằng các bài báo cũ hơn đã thấy *hai* thời gian sống ở quinine, còn họ chỉ thấy một.

Hãy giữ hai thói quen từ chuyện này. *Một thời gian sống thuộc về một phân tử trong một chất lỏng nhất định, với một cái máy nhất định.* Và trước khi tin một thời gian sống, hãy hỏi cái máy đã chờ bao lâu giữa hai ánh chớp.

::: check chk:jab-lifetime-from-a-line
@fig:jab-check-line cho thấy sự phát sáng của hai chất màu trên một thang luỹ thừa của mười.

1. Hãy đọc thời gian sống của chất màu A và của chất màu B.
2. Chất màu C sống 0,5 ns. Sau bao nhiêu nanô giây thì đường của nó cắt vạch thấp nhất của hình, một phần trăm so với lúc đầu?
:::

::: figure fig:jab-check-line {fig=p9-02-check-lifetime-from-a-line width=0.95}
Cho @chk:jab-lifetime-from-a-line. Hai chất màu tự nghĩ ra.
:::
