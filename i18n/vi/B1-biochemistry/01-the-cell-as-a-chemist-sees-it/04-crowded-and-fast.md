---
title: Chật và nhanh
source: content/B1-biochemistry/01-the-cell-as-a-chemist-sees-it/04-crowded-and-fast.md
source_hash: 75774285
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba triệu protein trong một cái que mà không con mắt nào thấy được. Chúng trôi cách xa nhau, như cá trong hồ? Hay chúng đứng như người trong một thang máy đầy? Một căn bậc ba sẽ phân xử.

## Mỗi phân tử một chỗ {#sec:cel-room}

Hãy chia cho mỗi phân tử một phần chỗ như nhau. Với $N$ phân tử trong thể tích $V$, mỗi phần là $V/N$. Hãy hình dung phần ấy là một khối lập phương nhỏ có một phân tử ở giữa. Khi đó, từ tâm phân tử này đến tâm phân tử kế bên đúng bằng cạnh của khối:
$$ d = \left(\frac{V}{N}\right)^{1/3}. $$ {#eq:cel-spacing}

Công thức này không nói gì về độ lớn của các phân tử. Nó dùng được như nhau cho đường trong cốc trà và cho tàu trên biển, miễn là với tàu bạn lấy căn bậc hai. Nó cũng chỉ là một trung bình. Phân tử thật không đứng thành hàng, có hàng xóm ở gần hơn $d$ và có hàng xóm ở xa hơn.

::: example ex:cel-spacing (Protein kế bên cách bao xa?)
Trong 0,9 fL bên trong màng có 3,0 triệu protein. Từ tâm một protein đến tâm protein kế bên là bao xa? Giữa hai protein có bao nhiêu nước tự do?

*Lời giải.* 1 fL là 1 µm³, và 1 µm là 1000 nm, nên chỗ bên trong là $0{,}9 \times 10^{9}$ nm³. Phần của mỗi protein là $0{,}9 \times 10^{9}/(3{,}01 \times 10^{6}) = 299$ nm³, và
$$ d = \sqrt[3]{299\ \text{nm}^3} = \qty{6.7}{}\ \text{nm}. $$
Một protein lớn chừng nào? Protein đã cuộn gấp có khối lượng riêng gấp 1,3 đến 1,4 lần nước [@bionumbersdensity2026], nên một gam protein chiếm khoảng 0,73 cm³. Vậy một phân tử 33 000 g/mol có $33000/(6{,}02 \times 10^{23}) \times 0{,}73 = 4{,}0 \times 10^{-20}$ cm³, tức là 40 nm³. Quả cầu có thể tích ấy rộng 4,2 nm, nằm trong khoảng 3 đến 6 nm thường gặp ở protein [@bionumbersproteinsize2026]. Khe hở từ mặt này đến mặt kia là $6{,}7 - 4{,}2 = 2{,}5$ nm.

*Kiểm tra.* Khe hở *nhỏ hơn một protein*. Trong cả 1 fL, tính luôn lớp vách, khoảng cách sẽ là 6,9 nm, nên chọn thể tích nào cũng gần như không khác. Căn bậc ba dễ tính với sai số: nếu số đếm sai hai lần thì khoảng cách chỉ sai một phần tư.
:::

Khe hở 2,5 nm vừa đủ cho khoảng chín phân tử nước xếp hàng (@fig:cel-room). Từ protein này đến protein kế bên, tất cả chỉ có chừng ấy nước. Khi nghe "một protein trong nước", đừng nghĩ đến người bơi trong hồ. Hãy nghĩ đến người khiêu vũ trên một sàn chật kín.

::: figure fig:cel-room {fig=b1-01-room-between-neighbours width=1}
Những protein trung bình, rộng 4,2 nm, có tâm cách nhau 6,7 nm, vẽ đúng tỉ lệ. Hàng vòng tròn nhỏ là nước nằm giữa hai protein.
:::

Bao nhiêu phần chỗ đã có chủ? Các protein lấp $3{,}01 \times 10^{6} \times 40$ nm³ trong $0{,}9 \times 10^{9}$ nm³, tức là 13 phần trăm. RNA, DNA và mọi thứ hoà tan còn phải cộng thêm vào. Đo cho tất cả phân tử lớn gộp lại thì được 300 đến 400 g trong một lít *E. coli* [@wikipediacrowding2026], và với khoảng 0,73 cm³ cho mỗi gam, đó là từ 22 đến 29 phần trăm. (Vi khuẩn mẫu của chúng ta có 260 g/L. RNA đặc hơn protein, nên phần của nó nhỏ hơn thế một chút.) Một phần tư nghe chưa phải là chật nhà. Hãy nhìn @fig:cel-square rồi hẵng kết luận.

::: figure fig:cel-square {fig=b1-01-same-square-three-ways width=1}
Một ô vuông 50 nm bên trong tế bào, vẽ ba lần. Bên trái chỉ có các protein và một ribosome. Ở giữa chỉ có nước. Bên phải có cả hai. Một chương trình vẽ hình này từ các con số của chương, với những chỗ chọn ngẫu nhiên. Lát cắt dày bằng một protein.
:::

::: definition def:cel-crowding (Sự chật chội phân tử) {lean="none: một định nghĩa"}
**Sự chật chội phân tử** nghĩa là các phân tử lớn lấp nhiều chỗ đến mức một phân tử nữa cùng cỡ khó mà tìm được chỗ đứng. Không cần loại nào phải có nhiều. Điều đáng kể là thể tích mà tất cả cùng chiếm.
:::

"Một phân tử nữa cùng cỡ" là cốt lõi của câu này. Hãy lấy một ion nhỏ, rộng 0,3 nm. Giữa các protein, gần như ở đâu nó cũng tìm được chỗ. Một phân tử đường rộng 0,8 nm vẫn lọt vào được. Nhưng một protein thứ hai cần một lỗ trống lớn bằng chính nó, và tâm của nó phải cách mọi tâm khác ít nhất 4,2 nm. Khi ấy, phần lớn chỗ trống chẳng có ích gì cho nó (@fig:cel-fits).

::: figure fig:cel-fits {fig=b1-01-what-fits-between width=1}
Cùng một ô vuông đông đúc, với ba vị khách: một ion, một phân tử đường và một protein. Phần tô màu là nơi tâm của vị khách có thể đứng. Tính cho chính ô vuông đã vẽ.
:::

Vậy cũng một tế bào ấy, phân tử nhỏ thấy rộng rãi còn phân tử lớn thấy hết chỗ. Điều này có những hệ quả mà một ống nghiệm đựng dung dịch loãng không cho thấy. Giữa đám đông, hai protein vừa khít nhau thì ở bên nhau thường hơn, vì một cặp chiếm ít chỗ hơn hai cái đứng riêng [@wikipediacrowding2026]. Một chuỗi đã cuộn chiếm ít chỗ hơn một chuỗi duỗi mở, và điều đó giúp cho sự cuộn gấp (Chương 5). Năm 2001, R. John Ellis gọi sự chật chội là "hiển nhiên nhưng bị coi nhẹ" ngay trong tên bài viết của mình [@ellis2001].

::: figure fig:cel-cube {fig=b1-01-inside-in-space width=0.8 interactive=inside-in-space}
Một khối lập phương 30 nm bên trong tế bào với 90 protein của nó, tất cả vẽ thành quả cầu 4,2 nm. Trên trình đọc, bạn xoay được khối này. Trong bản in, @fig:cel-room có cùng những khoảng cách ấy trên một mặt phẳng.
:::

## Ở đây không ai phải chờ {#sec:cel-nobody-waits}

Có gì đi lọt qua một đám đông như thế không? Trong chất lỏng, phân tử không bơi. Các hàng xóm xô đẩy nó, và nó đi ngẫu nhiên (@fig:cel-walk). Với chuyến đi ngẫu nhiên như vậy, Tập P4 có một quy tắc (@rem:cro-diffusion): sau thời gian $t$, phân tử thường ở cách chỗ xuất phát $\sqrt{6Dt}$. Giải ra thời gian, ta được
$$ t \approx \frac{x^2}{6D}. $$ {#eq:cel-crossing}
Ở đây $x$ là khoảng cách và $D$ là *hệ số khuếch tán*. Đây là quy tắc ước chừng, dùng được để biết đáp án lớn cỡ nào chứ không để lấy chữ số thứ hai.

::: figure fig:cel-walk {fig=b1-01-random-walk-across width=1 interactive=random-walk}
Chuyến đi của một protein, nhìn từ trên xuống, có chỗ xuất phát và chỗ đến. Ba hình cho thấy cùng một chuyến đi sau 1, 4 và 16 phần thời gian. Vòng tròn nét đứt là khoảng cách thường gặp: thời gian gấp bốn thì vòng chỉ rộng gấp đôi. Đây là mô phỏng, và chúng tôi chọn nó trong nhiều chuyến đi vì các chỗ đến của nó nằm gần vòng tròn. Trên trình đọc, bạn tự bước lấy từng bước.
:::

Trong đám đông, $D$ là bao nhiêu? Với một protein cỡ vừa trong nước tinh khiết, nó khoảng 100 µm²/s. Trong tế bào, nó nhỏ hơn chừng mười lần, *10 µm²/s*, và với một protein lớn thì có thể chỉ là 1 µm²/s [@bionumbersdiffusion2026]. Có ba thứ làm protein chậm lại: chất lỏng ấy hơi sánh hơn nước, protein dính vào các bạn của nó một lúc, và nó va phải những protein khác rồi phải đi vòng. Các phân tử nhỏ ít bị ảnh hưởng hơn nhiều. Chúng chỉ chậm hơn trong nước khoảng bốn lần.

::: example ex:cel-crossing (Từ đầu này đến đầu kia)
Với $D = 10$ µm²/s, một protein cần bao lâu để đi 1 µm trong tế bào?

*Lời giải.*
$$ t \approx \frac{(1\ \text{µm})^2}{6 \times 10\ \text{µm}^2/\text{s}} = \qty{0.017}{}\ \text{s}. $$
Trong khoảng một phần năm mươi giây, nó có thể đến bất cứ đâu theo bề rộng của tế bào.

*Kiểm tra.* Với chiều dài 2 µm, thời gian gấp bốn, tức là 0,07 s. Một khung hình của phim kéo dài 0,04 s. Giữa hai khung hình, phần lớn protein đã đổi chỗ.
:::

Bây giờ bạn hiểu vì sao vi khuẩn không cần đường sá. Giả sử một protein phải tìm *đúng một* protein khác trong tế bào. Theo định luật về các cuộc gặp trong Tập P4 (@law:cro-smoluchowski), với cả hai cùng đi 10 µm²/s, chúng chạm nhau khoảng một lần mỗi giây. Nếu protein kia có một trăm bản sao thì chỉ mất một phần trăm giây. Chẳng có gì chở các phân tử, cũng chẳng có gì chỉ đường cho chúng. Đi ngẫu nhiên là đủ nhanh, vì căn phòng quá nhỏ.

## Bình phương khắc nghiệt với tế bào lớn {#sec:cel-large-cells}

Hãy nhìn $x^2$ trong @eq:cel-crossing. Đường xa gấp mười thì tốn thời gian gấp *một trăm* (@fig:cel-time).

::: figure fig:cel-time {fig=b1-01-time-against-size width=0.9}
Thời gian để một protein có 10 µm²/s đi hết một khoảng cách bằng chuyến đi ngẫu nhiên. Cả hai thang đều đi từng nấc mười lần. Đường nét đứt là một người chở đi 1 µm mỗi giây. Ở chỗ hai đường cắt nhau, cả hai cần thời gian như nhau. Hình tính ra.
:::

| Khoảng cách | Đó là gì | Đi ngẫu nhiên | Được chở, 1 µm/s |
| ---------- | ------------------------------ | ------------ | ------------ |
| 1 µm | bề rộng của một vi khuẩn | 0,017 s | 1 s |
| 10 µm | nửa bề rộng của tế bào HeLa | 1,7 s | 10 s |
| 100 µm | nhỏ hơn tế bào trứng của người một chút | 2,8 phút | 1,7 phút |
| 1 cm | một sợi thần kinh ngắn | 19 ngày | 2,8 giờ |
| 1 m | từ lưng xuống bàn chân | 530 năm | 12 ngày |

Hàng cuối không phải chuyện đùa. Có những tế bào thần kinh của bạn dài một mét, mà chúng làm protein ở một đầu. Nếu chỉ đi ngẫu nhiên, một protein phải mất 530 năm mới đến đầu kia. Vì vậy, tế bào lớn có *đường sá*: những sợi dài, trên đó các cỗ máy nhỏ chở hàng từng bước một, khoảng 1 µm mỗi giây [@bionumbersdiffusion2026]. Trong vi khuẩn, một con đường như thế chẳng giúp được gì. Người chở cần trọn một giây để đi hết bề rộng của tế bào, còn đi ngẫu nhiên chỉ cần một phần năm mươi của chừng ấy (@fig:cel-roads).

::: figure fig:cel-roads {fig=b1-01-why-large-cells-have-roads width=1}
Hai tế bào và quãng đường dài nhất trong mỗi tế bào. Trong vi khuẩn, đi ngẫu nhiên nhanh hơn được chở. Trong tế bào thần kinh, chỉ người chở mới đến kịp. Hai tế bào không vẽ theo cùng tỉ lệ.
:::

Đây là một lí do vì sao phần lớn tế bào đều nhỏ. Đường vào qua lớp da của tế bào và đường đi ngang qua nó không được lâu hơn công việc đang chờ. Tế bào lớn chia thành phòng thế nào và đường sá của nó được xây ra sao thì thuộc về sách sinh học. Với chúng ta, bài học thật ngắn. *Trong phòng nhỏ, sự ngẫu nhiên là người đưa thư giỏi.*

::: check chk:crowded-and-fast
1. Số protein trong một tế bào tăng gấp đôi, còn thể tích giữ nguyên. Khoảng cách giữa các hàng xóm giảm bao nhiêu lần?
2. Một giọt dung dịch loãng có một protein trong mỗi 1000 nm³. Các hàng xóm cách nhau bao xa? Dung dịch này có chật không?
3. Một phân tử nhỏ có $D = 200$ µm²/s trong tế bào. Nó cần bao lâu để đi 1 µm? Để đi 10 µm?
4. Vì sao một ion nhỏ không thấy đám đông chật như một protein thấy?
:::
