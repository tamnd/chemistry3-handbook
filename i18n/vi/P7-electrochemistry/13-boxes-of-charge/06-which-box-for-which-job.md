---
title: Hộp nào cho việc nào?
source: content/P7-electrochemistry/13-boxes-of-charge/06-which-box-for-which-job.md
source_hash: 6a9a9d70
translator: agent:vi-2026-12
reviewed_by: ""
---

Không có loại pin nào tốt nhất. Có một công việc, có những chiếc hộp, và mỗi chiếc giỏi một chuyện khác. Hai con số đủ để xếp loại phần lớn các hộp ấy.

## Năng lượng và công suất {#sec:pwr-energy-and-power}

Con số thứ nhất là năng lượng cho mỗi kilôgam: nó làm việc được bao lâu? Con số thứ hai là công suất cho mỗi kilôgam: nó đưa ra nhanh đến đâu? @fig:pwr-boxes-on-one-graph có cả hai. Một tấm bản đồ như thế gọi là [đồ thị Ragone]{.idx}.

::: figure fig:pwr-boxes-on-one-graph {fig=p7-13-boxes-on-one-graph width=1}
Các hộp trên cùng một tấm bản đồ. Cả hai trục đi theo từng nấc mười lần. Mỗi loại hộp là một dải, vì mỗi loại được làm theo nhiều cách. Các đường xiên là thời gian: hộp nằm trên một đường như thế sẽ cạn sau chừng ấy thời gian, nếu làm việc ở công suất của nó. Các dải lấy từ những trang công khai [@wikipediasupercapacitor2026; @wikipedialeadacid2026; @wikipedialfp2026].
:::

Chia năng lượng cho công suất thì được một thời gian. Pin lithium có 150 Wh/kg và làm việc ở 300 W/kg thì cạn sau nửa giờ. Tụ điện có 2 Wh/kg ở 5000 W/kg thì cạn sau 1,4 s.

Vì sao góc trên bên phải không có gì? Bạn đã gặp các lí do. Hộp có nhiều năng lượng thì có các lớp dày, mà lớp dày là quãng đường dài. Hộp có công suất lớn thì có các lớp mỏng, và khi ấy kim loại và bức tường nặng hơn các hạt. Tụ điện chỉ dùng mặt ngoài của carbon, và mặt ngoài giữ được ít. Nhà sản xuất có thể dời một loại pin dọc theo sự đánh đổi này, và vật liệu mới dời được cả dải. Không ai được cả hai đầu mà không phải trả gì.

Pin nhiên liệu không hợp với tấm bản đồ này, và đó là cái hay của nó. Công suất của nó nằm ở chồng pin, còn năng lượng nằm ở bình chứa. Muốn làm việc lâu gấp đôi, bạn cần bình lớn hơn mà không cần chồng pin lớn hơn. Trong pin thường, hai thứ ấy luôn cùng lớn lên.

## Con số quyết định {#sec:pwr-number-that-decides}

Với mỗi công việc, trước tiên hãy hỏi trong hai con số thì con số nào hết trước.

::: example ex:pwr-start (Khởi động một động cơ)
Một động cơ cần 150 A ở 10 V trong hai giây, tức 1,5 kW. Chiếc hộp làm được việc này nặng bao nhiêu?

*Theo năng lượng.* $1500\times2/3600 = 0{,}83\text{ Wh}$. Ắc quy chì với 35 Wh/kg chỉ cần 24 g.

*Theo công suất.* Ắc quy chì cho 180 W/kg, nên cần $1500/180 = \qty{8.3}{kg}$.

*Công suất quyết định,* với hệ số 350. Ắc quy trong ô tô nặng là vì hai giây ấy, và một lần sạc thì nó khởi động được động cơ nhiều lần.

*Một tụ điện.* Theo năng lượng, với 2 Wh/kg: 0,42 kg. Theo công suất, với 5000 W/kg: 0,30 kg. Ở đây hai con số gần cân nhau.
:::

::: example ex:pwr-day (Một ngày trên đường)
Một chiếc ô tô đi 300 km và tốn 16 kWh cho 100 km. Bộ pin nặng bao nhiêu?

*Theo năng lượng.* 48 kWh với 150 Wh/kg: 320 kg.

*Theo công suất.* Một cú tăng tốc mạnh cần 100 kW, với 300 W/kg: 333 kg.

*Hai con số bằng nhau.* Với bộ pin nhỏ hơn, chiếc xe vừa đi được ít hơn vừa tăng tốc yếu hơn.
:::

| Công việc | Điều gì quyết định | Một hộp tốt | Bạn trả giá gì |
| --- | --- | --- | --- |
| chiếc đèn pin nằm trong ngăn kéo nhiều năm | phải giữ được điện tích | kẽm với $\ce{MnO2}$ | chỉ dùng được một lần |
| khởi động một động cơ | công suất trong vài giây | chì | khối lượng |
| xe buýt cứ phanh rồi lại chạy | công suất, một triệu lần | tụ điện | năng lượng chỉ đủ một phút |
| điện thoại, ô tô | năng lượng và công suất | lithium-ion | phải giữ gìn, và tuổi thọ |
| một đêm cho cả con phố | năng lượng, nhiều chu kì | lithium-ion, iron phosphate | giá tiền |
| một tháng tối trời | năng lượng lấy mãi không hết | hydrogen trong bình | hai phần ba số điện (@sec:cor-there-and-back) |

Table: Công việc và hộp. Bảng này so sánh khối lượng và cách dùng. Giá tiền, chỗ để và nguyên liệu có thể làm lựa chọn đảo ngược.

## Một viên pin, cả một tập sách {#sec:pwr-map}

Bạn đã đến chiếc hộp cuối cùng. Bây giờ hãy nhìn lại, vì cả tập sách nằm trong một viên pin duy nhất (@fig:pwr-map-of-the-volume).

::: figure fig:pwr-map-of-the-volume {fig=p7-13-map-of-the-volume width=1}
Một pin đang làm việc, và các chương của tập này ở những chỗ mà chúng giải thích.
:::

Các ion chở dòng điện, mỗi loại một phần (Chương 1). Điện áp nằm thành những bậc ở các ranh giới, và chỉ một pin trọn vẹn mới cho ta thấy nó (Chương 2). Các ion giữ một đám mây quanh mình (Chương 3), và ở sát kim loại chúng xếp thành một lớp (Chương 4). Lúc nghỉ, lượng chất định số vôn (Chương 5), và mức thay đổi của số vôn theo nhiệt độ là một entropy (Chương 6). Rồi dòng điện chạy. Bước qua có giá của nó (Chương 7), bức tường chọn ai được đi qua (Chương 8), và các chất phản ứng cần thời gian để đi hết quãng đường (Chương 9). Một điện áp chạy lên rồi chạy xuống, và một làn sóng nhỏ, hỏi viên pin xem bộ phận nào chậm (Chương 10 và 11). Khi hai phản ứng chung một mảnh kim loại, nó gỉ (Chương 12).

Còn lại một câu hỏi, và đó là câu cũ nhất: điện thế của *một* điện cực là bao nhiêu? Chương sau hỏi câu ấy.

::: check chk:which-box-for-which-job
1. Một chiếc hộp có 40 Wh/kg và 2000 W/kg. Ở công suất lớn nhất, nó chạy được bao lâu?
2. Vì sao bình chứa lớn gấp đôi làm ô tô dùng pin nhiên liệu đi xa gấp đôi, mà công suất không gấp đôi?
3. Một chiếc đồng hồ đeo tay cần 2 µW. Trên giấy, 2,6 Wh của một viên pin AA đủ cho nó bao lâu? Khi ấy con số nào của mục này không còn ý nghĩa, và điều gì sẽ kết thúc đời viên pin?
4. Có người muốn phanh một đoàn tàu bằng ắc quy chì. Con số nào gây rắc rối?
:::
