---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/solutions.md
source_hash: b30a9007
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:look-first
1. Số 49,4 ở phút 3 nằm giữa 46,0 và 43,9, vậy hai chữ số đã đổi chỗ, và nó vốn là 44,9. Giá trị lớn nhất (câu hỏi 5) hoặc một lần nhìn dọc cột tìm ra nó. `42,9` là một trường không phải là số (câu hỏi 6). Thời điểm 7 có mặt hai lần, còn 8 thì thiếu. Đếm số dòng (câu hỏi 1) không tìm ra điều này, vì số dòng vẫn đúng. Bạn thấy nó khi nhìn các dòng (câu hỏi 2 hoặc 3).
2. $600/2 + 1 = 301$ dòng.
3. Chỗ có số 0. Không khí không thể có áp suất 0 hPa. Có lẽ cảm biến đã tắt, hoặc một trường trống đã bị đọc thành số không. Số 1021 là một giá trị bình thường.
4. Chương trình thứ hai. Chương trình thứ nhất bỏ thời điểm ấy ra hoặc dừng lại, và bạn nhận ra có chuyện. Chương trình thứ hai đưa cho bạn một con số trông rất ổn, dài hơn hai năm, rồi đi tiếp.
:::

::: answer chk:from-lines-to-columns
1. A: dấu chấm phẩy, dấu phẩy thập phân. B: dấu phẩy, dấu chấm thập phân. C: tab, dấu chấm thập phân. D: dấu cách, dấu chấm thập phân.
2. Ở C. Giữa hai tab có một trường trống, vậy số đo nhiệt độ bị thiếu. Ở D có hai dấu cách, và chương trình nào cắt ở dấu cách thì thấy hai trường: 0,5 và 7,3. Nó không thể biết số đo nào đã mất. Với dấu chấm phẩy, hàng ấy là `0.5;;7.3`.
3. Với một cột mà 0 là giá trị có thể có, chẳng hạn nhiệt độ tính bằng °C hoặc số đo của mẫu trắng. Sẽ chẳng ai hỏi về nó. Còn một cái đĩa nặng 0 g thì người ta nhìn ra ngay.
4. Chẳng hạn: "Tệp của bạn làm chương trình của mình dừng ở dòng 3, cột 1. Ở đó có `0,0` với dấu phẩy thập phân, mà dấu phẩy cũng là dấu phân cách; bạn lưu lại tệp với dấu chấm phẩy được không?"
:::

::: answer chk:a-spectrum-in-53-characters
1. `C0`, `J1`, `T`, `k`, `L`, `l`. Các số đo là 30, 41, 52, 50, 53, 50.
2. Bước là $(700 - 400)/300 = 1$. Số đo thứ ba ở 402, sau số đầu hai bước.
3. Các độ cao đều sai, ở đây cao gấp một nghìn lần, và mọi lượng bạn tính từ độ cao cũng sai theo. Vị trí của các ngọn đồi và tỉ lệ giữa các độ cao thì đúng.
4. Dấu `%` là một bước 0. Nếu nó bị mất, không giá trị nào thay đổi, nên số cuối vẫn khớp. Nhưng thiếu một số đo, và mọi số sau nó đứng sớm một chỗ. `NPOINTS` tìm ra điều này. Vì thế một tệp tốt có cả hai, giá trị cuối và số các số đo.
:::

::: answer chk:what-the-file-does-not-say
1. Bạn đọc được một tên cho mẫu, một tên cho thiết bị, một ngày và hai cột: bước sóng tính bằng nm và độ hấp thụ. Còn thiếu: ai đo, "blue 3" là gì và được hoà tan trong gì, ánh sáng đi qua quãng dài bao nhiêu, lấy gì làm mẫu trắng, nhiệt độ, giờ đo, và người khác được làm gì với tệp.
2. Ngày 4 tháng 5 năm 2026, ngày 5 tháng 4 năm 2026 hoặc ngày 26 tháng 5 năm 2004.
3. Chữ "Sample 1", bước sóng và tên thiết bị. Số đo là dữ liệu. Trung bình là kết quả.
4. "Không đo", hoặc "đoán: 25 °C, nhiệt độ phòng". Không viết 25 °C.
:::

::: answer chk:the-raw-file-stays
1. Bước thứ ba. Hai dòng bị xoá khỏi tệp thô bằng tay. Sau này không ai thấy được chúng từng ở đó, cũng không biết vì sao chúng mất.
2. Từ `12.091.667`, nó làm ra `12.091667`. Với một lần đo dài như vậy thì đúng, và nếu không đúng, phép kiểm tra các bước sẽ phát hiện. `1.091.667.5` có ba dấu chấm, nên quy tắc không chạm đến nó. Sau đó chương trình đọc từ chối nó, và không bảng nào được ghi ra. Như vậy là tốt, vì chưa ai nghĩ đến một thời điểm như thế.
3. Nếu một ngày nào đó con số ấy khác đi, bạn muốn biết. Một dòng trống thì không sao. Bốn mươi dòng không có số là một tệp hỏng.
4. Không. Hãy chạy lại chương trình. Nếu người bạn xoá các tệp thô thì đó mới là ngày tồi tệ, và vì vậy phải có một bản sao thứ hai của chúng ở một nơi khác.
:::

## Những bước đầu tiên

::: answer exr:fil-find-the-separator
(a) A: dấu chấm phẩy và dấu phẩy thập phân. B: dấu phẩy và dấu chấm thập phân. C: dấu cách và dấu chấm thập phân. (b) 2, 3 và 2. (c) Dấu phẩy làm hai việc.
:::

::: solution exr:fil-find-the-separator
(a) Ở A, mỗi dòng có một dấu chấm phẩy, còn dấu phẩy nằm bên trong một con số. Ở B, dấu chấm nằm bên trong các con số, vậy dấu phẩy là dấu cắt. Ở C không có dấu nào khác ngoài dấu cách, và hai dấu cách liền nhau được tính là một chỗ cắt.

(b) A có 2 cột, B có 3, và C có 2.

(c) Ở D, dấu phẩy vừa là dấu phân cách vừa là dấu thập phân, như trong @ex:fil-comma. Nếu đó là thời gian và số đo, hai dòng là `0.5;1.25` và `1.0;1.31`. Bạn cần dòng thứ hai mới tương đối chắc: các thời điểm 0,5 và 1,0 nghe hợp lí, và hai số đo gần nhau cũng vậy. Dù thế, hãy hỏi chủ của tệp.
:::

::: answer exr:fil-units-from-a-head
(a) 0,25 s. (b) 41,2 mV. (c) Sai 10 lần. Chẳng hạn `time_ms` và `amplified_mV`, hoặc tốt hơn là `detector_mV` sau khi đã chia.
:::

::: solution exr:fil-units-from-a-head
(a) $250/1000 = \qty{0.25}{s}$.

(b) $412/10 = \qty{41.2}{mV}$.

(c) Không có dòng ấy, bạn sẽ coi 412 mV là điện áp của máy dò, lớn gấp mười lần thật. Một cái tên có sẵn đơn vị thì không thể rơi khỏi cột. Nhưng "mV" đúng với cả hai điện áp, nên cái tên còn phải nói đó là điện áp *nào*.
:::

::: answer exr:fil-unpack-a-line
(a) `B5` giá trị, `K4` bước +24, `J1` bước +11, `%` bước 0, `j3` bước −13, `T` số đếm 2, `k` bước −2, `N` bước +5. (b) 25, 49, 60, 60, 47, 34, 32, 37. (c) 12 so với 23.
:::

:::: solution exr:fil-unpack-a-line
Hãy đi từ trái sang phải: 25, rồi $25 + 24 = 49$, $49 + 11 = 60$, $60 + 0 = 60$, $60 - 13 = 47$. Chữ `T` nói rằng bước −13 được đi tất cả hai lần, vậy thêm một lần nữa: 34. Rồi $34 - 2 = 32$ và $32 + 5 = 37$. @fig:fil-answer-unpacked cho thấy đường đi.

Dòng nén có 12 kí tự. Các con số viết thường có $8 \times 2 = 16$ chữ số và 7 dấu cách ở giữa, tức 23 kí tự.

::: figure fig:fil-answer-unpacked {fig=f5-03-answer-unpacked width=0.9}
Dùng cho @exr:fil-unpack-a-line. Mỗi mũi tên là một bước, và mẩu đã tạo ra bước ấy đứng bên cạnh.
:::
::::

::: answer exr:fil-mean-with-a-gap
(a) 12,10 mL. (b) 8,64 mL. (c) Nó nhỏ hơn số đo nhỏ nhất.
:::

::: solution exr:fil-mean-with-a-gap
(a) Tổng năm số đo là $12{,}1 + 11{,}8 + 12{,}4 + 11{,}9 + 12{,}3 = 60{,}5$, và $60{,}5/5 = 12{,}10$.

(b) $60{,}5/7 = 8{,}64$.

(c) Trung bình nằm giữa giá trị nhỏ nhất và giá trị lớn nhất. Số nhỏ nhất từng được đọc là 11,8.
:::

## Thêm một ý nữa

::: answer exr:fil-a-day-of-milliseconds
(a) 86,4 triệu. (b) Khoảng 1,4 GB. (c) 20 ngày. (d) Câu thứ hai và câu thứ ba.
:::

::: solution exr:fil-a-day-of-milliseconds
(a) Một ngày có $24 \times 3600 = \qty{86400}{s}$, và mỗi giây có 1000 dòng: $8{,}64 \times 10^{7}$.

(b) $8{,}64 \times 10^{7} \times 16 = 1{,}4 \times 10^{9}$ byte, tức 1,4 GB. Một chương trình bảng tính khó mà mở nổi.

(c) $8{,}64 \times 10^{7}/50 = 1{,}73 \times 10^{6}$ s, tức là 20 ngày, cả ngày lẫn đêm.

(d) Mười dòng đầu và mười dòng cuối. Ở đó bạn cũng thấy luôn dấu phân cách và dấu thập phân (câu hỏi 4). Số dòng, giá trị nhỏ nhất và lớn nhất, và những trường không phải là số là việc của một chương trình đọc từng dòng. Nó không bao giờ phải giữ cả tệp.
:::

::: answer exr:fil-check-value
(a) 181, và nó không nhận ra. (b) Xem lời giải. Chỉ khi $y_i = y_j$, và khi ấy chẳng có gì thay đổi. (c) Chẳng hạn +2 ở hàng 3 và −3 ở hàng 2. (d) Tổng của 7732-18-5 là 105, tận cùng là 5. Với 7723-18-5, tổng là 104, và 4 không phải là 5.
:::

::: solution exr:fil-check-value
(a) $25 + 49 + 60 + 47 = 181$. Tổng không hỏi đến thứ tự.

(b) Trước khi đổi, hai hàng cho $i\,y_i + j\,y_j$. Sau khi đổi, chúng cho $i\,y_j + j\,y_i$. Hiệu là
$$ i\,y_j + j\,y_i - i\,y_i - j\,y_j = (j - i)(y_i - y_j). $$
Hai hàng khác nhau, nên $j - i$ khác không. Tích chỉ bằng không nếu hai số đo bằng nhau.

(c) Một lỗi $e$ ở hàng $i$ làm $W$ thay đổi $i\,e$. Hai lỗi triệt tiêu nhau nếu $i\,e_1 + j\,e_2 = 0$, như $3 \times 2 - 2 \times 3 = 0$. Không con số nào một mình tìm ra được mọi lỗi. Nó tìm ra lỗi hay gặp nhất.

(d) Từ bên phải, không kể chữ số cuối: 8, 1, 2, 3, 7, 7. Vậy $1 \times 8 + 2 \times 1 + 3 \times 2 + 4 \times 3 + 5 \times 7 + 6 \times 7 = 105$. Trong số thứ hai, chữ số 2 và chữ số 3 đã đổi chỗ, và tổng là $8 + 2 + 9 + 8 + 35 + 42 = 104$. Phép kiểm tra nói "không", và nó được làm ra chính cho kiểu nhầm này.
:::

::: answer exr:fil-mass-spectrum
(a) 138,0662 với 999, rồi 195,0877 với 443 và 110,0712 với 110. (b) 57,0215. (c) $\ce{C2H3NO}$. (d) 443,7, và trong tệp là 443. Nó cắt bớt.
:::

::: solution exr:fil-mass-spectrum
(b) $195{,}0877 - 138{,}0662 = 57{,}0215$.

(c) Hãy cộng các khối lượng. $\ce{C2HO2}$ có $24 + 1{,}00783 + 31{,}98982 = 56{,}9977$. $\ce{CHN2O}$ có $12 + 1{,}00783 + 28{,}00614 + 15{,}99491 = 57{,}0089$. $\ce{C2H3NO}$ có $24 + 3{,}02349 + 14{,}00307 + 15{,}99491 = 57{,}0215$. $\ce{C3H5O}$ có $36 + 5{,}03915 + 15{,}99491 = 57{,}0341$. Cả bốn đều nặng khoảng 57. Chỉ các chữ số sau dấu phẩy phân biệt được chúng, và chỉ nhóm thứ ba khớp. Một tệp làm tròn đến số nguyên đã đánh mất câu trả lời.

(d) $570716{,}5/1284951{,}9 \times 999 = 443{,}7$. Làm tròn thì được 444. Trong tệp là 443. Vậy chương trình cắt bớt các chữ số, và trong bản ghi không có gì nói điều đó. Với phần lớn câu hỏi thì chẳng sao. Nhưng bây giờ bạn biết điều ấy nhờ các con số chứ không nhờ phần đầu.
:::

::: answer exr:fil-two-time-zones
(a) Hà Nội, trước 40 phút. (b) Luân Đôn trước, hơn sáu giờ. (c) Ngày 8 tháng 12 năm 2020, ngày 12 tháng 8 năm 2020, ngày 20 tháng 12 năm 2008. (d) Xem lời giải.
:::

::: solution exr:fil-two-time-zones
(a) Theo giờ thế giới, phép đo ở Hà Nội diễn ra lúc $23{:}30 - 7{:}00 = 16{:}30$, còn phép đo ở Luân Đôn lúc 17:10. Hà Nội sớm hơn 40 phút.

(b) Trong cùng một ngày, 17:10 đến trước 23:30, nên có vẻ Luân Đôn đo trước, sớm hơn 6 giờ 20 phút. Thứ tự của hai sự việc đã bị đảo ngược.

(c) Ngày, tháng, năm cho 8 tháng 12 năm 2020. Tháng, ngày, năm cho 12 tháng 8 năm 2020. Năm, tháng, ngày cho 20 tháng 12 năm 2008. Trong chính cái ngày ấy không có gì để chọn giữa chúng.

(d) Xếp như từ ngữ: `03-02-26`, `12-11-25`, `25-01-26`. Xếp theo ngày thật: 12 tháng 11 năm 2025, 25 tháng 1 năm 2026, 3 tháng 2 năm 2026. Với năm đứng trước, chúng là `2025-11-12`, `2026-01-25`, `2026-02-03`, và bây giờ thứ tự của từ ngữ chính là thứ tự của các ngày. Đó là lí do hay nhất để viết như vậy.
:::

::: answer exr:fil-your-own-card
Có nhiều câu trả lời đúng. Câu trả lời của bạn là tốt nếu người không có mặt ở đó nói được đã đo gì, bằng dụng cụ nào, theo đơn vị nào, và nếu ô nào bạn không biết cũng được đánh dấu là không biết.
:::

::: solution exr:fil-your-own-card
Một ví dụ. (a) Một tủ lạnh mở cửa, và một nhiệt kế mặt tròn trên ngăn giữa, tựa vào một cái lọ. (b) Dụng cụ cảm thấy cái lọ và không khí quanh nó, và cái lọ đổi nhiệt độ chậm hơn không khí. Vậy hình vẽ có hai mũi tên, một từ cái lọ và một từ không khí. (c) Trong tệp: `6.5`. Trên tấm thẻ: nhiệt độ tính bằng °C; tủ lạnh trong bếp, ngăn giữa, sát một lọ thuỷ tinh; nhiệt kế mặt tròn, mỗi vạch 1 °C; 2026-03-14, 18:20; người đo: M.; đọc đến nửa vạch. (d) Phần lớn mọi người không còn nhớ giờ đo, và không nhớ trước đó một lát cửa tủ có mở không.
:::

::: answer exr:fil-read-a-loop
(a) 0, 0 và 0. (b) Nó in ra 0, và phải in ra −17,9. (c) Lấy con số đầu tiên làm chỗ bắt đầu. (d) Nó bỏ dòng ấy ra trong im lặng.
:::

::: solution exr:fil-read-a-loop
(a) Cái tên `largest` bắt đầu với 0. Ở đây không nhiệt độ nào lớn hơn 0, nên cả ba lần điều kiện đều sai, và `largest` vẫn là 0.

(b) Nó in ra `0`, một nhiệt độ không ai đo được, mà trông vẫn có thể có thật với một tủ đông đã tắt.

(c) Một dòng là đủ: `largest := math.Inf(-1)`. Đây là một số nằm dưới mọi số khác, nên ngay số đo đầu tiên đã lớn hơn. Một cách khác là lấy dòng đầu tiên làm chỗ bắt đầu, rồi so sánh từ dòng thứ hai trở đi.

(d) Nếu `err` không phải là `nil`, chẳng có gì xảy ra cả. Quy tắc là phải dừng lại và nói đó là dòng nào. Ít nhất chương trình phải đếm những dòng như vậy, như `03-look` vẫn làm.
:::

::: answer exr:fil-slipped-column
(a) Không. (b) Sau 4 phút, muộn một phút. (c) Cột nhiệt độ, xuống một dòng. (d) Bảng đã sửa.
:::

:::: solution exr:fil-slipped-column
(a) Dòng nào cũng có hai trường, và chỗ trống thì được phép. Chương trình đọc nhận tệp và đếm được một chỗ trống ở mỗi cột. Hai chỗ trống ở hai đầu ngược nhau của hai cột là dấu hiệu có thứ gì đó đã xê dịch, nhưng chỉ người mới thấy điều đó.

(b) Theo bảng như đang có, nước là 21,0 °C lúc 4 phút và 25,1 °C lúc 5 phút. Vậy nước bắt đầu ấm lên lúc 4 phút. Bếp bật lúc 3 phút. Nồi thì chậm, nhưng chỗ bắt đầu này rất rõ nét và muộn đúng một phút.

(c) Cột nhiệt độ đã xuống một dòng. Bảng đã sửa là

| Thời gian, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Nhiệt độ, °C | 21,0 | 21,0 | 21,1 | 21,0 | 25,1 | 29,0 | 33,1 | 37,0 | 41,1 |

(d) Lúc 3,0 phút, bếp còn nguội, và nước ấm bằng căn phòng. Lúc 5,0 phút, năng lượng đi từ bếp vào nồi rồi từ nồi vào nước, và đã đi như thế được hai phút. Với khoảng 4 °C mỗi phút, nước phải có 29 °C. Điều này khớp với bảng đã sửa chứ không khớp với bảng kia, ở đó là 25,1 °C.
::::

## Xa hơn một bước

::: hint exr:fil-when-does-packing-lose
Với một số đo: có bao nhiêu chữ số, và có dấu cách không? Ở câu (c), hãy cho các số đo đổi dấu.
:::

::: answer exr:fil-when-does-packing-lose
(a) $N(d + 1)$, $N d$ và $N s$. (b) 20 000, 16 000 và 8000. (c) Chẳng hạn 5, −5, 5. (d) Bớt một trong bốn kí tự so với dạng ép sát. Làm tròn trước thì tiết kiệm được nhiều hơn hẳn, xem lời giải.
:::

::: solution exr:fil-when-does-packing-lose
(a) Một con số viết thường cần $d$ chữ số của nó và một dấu cách. Ở dạng ép sát, chữ cái là chữ số đầu, nên $d$ kí tự là đủ. Cũng như vậy, một bước cần $s$ kí tự. Vậy các bước thắng các giá trị ép sát khi $s < d$.

(b) $4000 \times 5$, $4000 \times 4$ và $4000 \times 2$.

(c) Các giá trị 5, −5, 5 là `EeE`, ba kí tự. Các bước là −10 và +10, nên dòng là `Ej0J0`, năm kí tự. Khi các số đo nhảy qua số không, một bước có thể lớn gấp đôi mọi số đo.

(d) Các số đo có bốn chữ số và các bước có ba, nên các bước tiết kiệm một trong bốn kí tự. Thứ chiếm chỗ là nhiễu chứ không phải phổ. Bạn có thể chia mọi số đo cho 100 rồi làm tròn, và ghi hệ số 100 vào phần đầu. Khi ấy các số đo ở gần 50, còn các bước ở gần 3. Thứ bạn mất là những chữ số mà nhiễu đã làm cho vô giá trị từ trước. Với nhiễu khoảng 300, một nấc 100 vẫn nhỏ hơn. Chỉ người nào lấy trung bình của nhiều tệp như vậy mới thấy thiếu chúng.
:::

::: hint exr:fil-three-kinds
Hãy đi từ trái sang và hỏi từng kí tự: đó là chữ số, dấu cách, dấu cộng trừ hay chữ cái? Bạn làm gì với con số mình đang đọc dở?
:::

::: answer exr:fil-three-kinds
(a) Cả ba cho 12, 15, −3. (b) Xem lời giải. (c) x là 4000, và số đo là 52. (d) Chữ cái đóng vai chữ số nén không bao giờ có dấu cộng hay trừ theo sau.
:::

::: solution exr:fil-three-kinds
(a) Ở dòng thứ nhất, dấu cách ngăn các con số. Ở dòng thứ hai, dấu cộng và dấu trừ làm việc ấy. Ở dòng thứ ba, `A2` là 12, `A5` là 15, và `c` là −3.

(b) 1. Đọc các chữ số và dấu chấm cho đến khi gặp một kí tự khác. Đó là x. 2. Dấu cách kết thúc con số đứng trước nó. 3. Dấu cộng hay dấu trừ bắt đầu một con số và cho nó dấu. Dấu cách đứng trước không làm thay đổi gì. 4. Một trong các dấu `@`, `A` đến `I` và `a` đến `i` bắt đầu một con số, cho nó dấu, và là chữ số đầu của nó. 5. Một chữ số nối tiếp con số đã bắt đầu.

(c) Theo quy tắc 4, `E` là 5, và 2 theo sau: 52. Chương trình đọc nào đưa cả mẩu cho một hàm đọc số có sẵn thì nhận được 400 000 mà không có lời cảnh báo nào. Vì vậy phải cắt dòng nén ra trước.

(d) Trong `4.0E+02`, sau chữ cái có dấu cộng. Trong một dòng nén, `E+` sẽ là số đo 5 rồi đến một con số mới có dấu. Trong cùng một dòng, không ai trộn các chữ cái nén với các dấu cộng trừ thường, nên chương trình đọc phân biệt được hai trường hợp nhờ nhìn thêm một kí tự. Đó chính là cái nhìn trước ở @sec:hlo-one-or-two.
:::

::: hint exr:fil-two-files
Để tìm độ dốc, hãy lấy hai điểm xa nhau, rồi thử đường thẳng với ba điểm còn lại.
:::

::: answer exr:fil-two-files
(a) Không, và không. (b) Độ dốc là 0,5, và đường thẳng gặp trục ở 0,020. (c) Quãng đường qua dung dịch chỉ dài một nửa, và mẫu trắng chưa được trừ đi. (d) Độ dài quãng đường và mẫu trắng. Nếu chỉ xét các con số, không tệp nào sai.
:::

::: solution exr:fil-two-files
(a) Ở 500 nm, B bằng hai phần ba A, còn ở 540 nm là 54 phần trăm. Các hiệu là 0,040; 0,135; 0,210; 0,170 và 0,055.

(b) Từ 500 và 540 nm: $(0{,}250 - 0{,}080)/(0{,}460 - 0{,}120) = 0{,}170/0{,}340 = 0{,}50$. Phần không đổi là $0{,}080 - 0{,}50 \times 0{,}120 = 0{,}020$. Kiểm tra ở 580 nm: $0{,}50 \times 0{,}150 + 0{,}020 = 0{,}095$. Khớp, và hai điểm còn lại cũng khớp.

(c) Độ dốc một nửa là việc của một ống đo dài một nửa, chẳng hạn 5 mm thay cho 10 mm. Một dung dịch có nồng độ bằng một nửa cũng cho kết quả như vậy, nhưng đề bài nói đó là cùng một dung dịch. Phần không đổi 0,020 có mặt ở mọi bước sóng. Ống đo rỗng hoặc dung môi lấy đi một chút ánh sáng, và B đã không trừ nó đi như một mẫu trắng.

(d) `path_mm` và `blank`. Có hai dòng này, tệp nào cũng đổi được thành tệp kia. Không có chúng, hai người có thể cãi nhau cả tuần.
:::

::: hint exr:fil-sixteen-to-eight
Giữa hai độ cao cạnh nhau trên lưới có gì, và số đo tệ nhất nằm ở đâu giữa chúng?
:::

::: answer exr:fil-sixteen-to-eight
(a) 0,0000305 và 0,0078. (b) 0,000015 và 0,0039. (c) 14. (d) Độ cao thấp nhất và độ lớn của một nấc. Không ghi được số đo 0,217.
:::

::: solution exr:fil-sixteen-to-eight
(a) $2/65536 = 3{,}05 \times 10^{-5}$ và $2/256 = 0{,}0078$.

(b) Gọi một nấc là $h$. Số đo nào cũng nằm giữa hai độ cao cách nhau $h$. Nếu nó cách độ cao này hơn $h/2$ thì nó cách độ cao kia chưa đến $h/2$. Vậy độ cao gần nhất không bao giờ cách quá $h/2$. Từ đó ta có 0,000015 và 0,0039.

(c) Chia hai đầu cho 0,0078: $0{,}0534/0{,}0078125 = 6{,}8$ và $0{,}1598/0{,}0078125 = 20{,}5$. Sau khi làm tròn, các giá trị đi từ độ cao thứ 7 đến độ cao thứ 20, tức 14 giá trị khác nhau cho 133 số đo. Đường cong thành một cái cầu thang, mỗi bậc có khoảng mười số đo. Độ dốc giữa hai số cạnh nhau khi ấy hoặc bằng 0, hoặc lớn quá nhiều.

(d) Phần đầu cần độ cao thấp nhất, 0,05, và độ lớn của nấc, $0{,}12/256 = 0{,}00047$. Đó là một `YFACTOR` có dịch chỗ. Độ phân giải tốt hơn 17 lần. Nhưng một số đo trên 0,17 không còn độ cao nào nữa. Một chương trình tồi ghi 0,17 cho nó, và đường cong có một cái mái phẳng, trông như một hiện tượng hoá học.
:::

::: hint exr:fil-missing-unit
Hãy tính thời gian để còn một nửa ba lần, và đổi ra phút.
:::

::: answer exr:fil-missing-unit
(a) 1/h. (b) 0,0042 1/s, và 165 s. (c) `1/h`, kèm lời "do chúng tôi hiểu như vậy, theo phần lời". (d) Xem lời giải.
:::

::: solution exr:fil-missing-unit
(a) $0{,}693/4{,}2 = 0{,}165$. Theo ba đơn vị, đó là 0,165 s; 0,165 min = 9,9 s; và 0,165 h = 9,9 min. Chỉ 1/h khớp với "khoảng mười phút".

(b) Tên cột nói rằng $10^3 k = 4{,}2$, vậy $k = \qty{4.2e-3}{}\,\mathrm{s^{-1}}$. Thời gian để còn một nửa là $0{,}693/0{,}0042 = \qty{165}{s}$, chưa đến ba phút. Một số người đọc tên cột kiểu này theo chiều ngược lại và hiểu thành 4200. Một tên cột như $k / (10^{-3}\,\mathrm{s^{-1}})$ thì an toàn hơn.

(c) Vào ô đơn vị: `1/h`. Lên tấm thẻ: "Bài báo không ghi đơn vị. Chúng tôi lấy 1/h, vì phần lời nói một nửa đã hết sau khoảng mười phút." Như vậy ai cũng thấy được đó là một điều suy ra, và nó dựa vào đâu.

(d) Hãy tìm trong bài báo một con số khác phụ thuộc vào nó: một đường cong có trục thời gian, một thời điểm lấy mẫu, một hằng số thứ hai ở nhiệt độ khác có ghi đơn vị. Nếu không có gì, ô ấy để ngỏ.
:::
