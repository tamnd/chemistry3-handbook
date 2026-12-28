---
title: "title: Chín thứ quặng, một câu hỏi"
source: content/E4-geochemistry/12-ores/07-nine-ores-one-question.md
source_hash: "60802a80"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bạn cần trang in này, một cây bút chì, một tờ giấy xé thành chín dải, và khoảng bốn mươi phút. Thời gian là phỏng đoán. Một chương trình đã làm đúng những phép tính ấy, và kết quả của nó ở bên dưới.

Những người so sánh các thứ quặng không bắt đầu bằng một tấm bản đồ. Họ bắt đầu bằng một cái bảng như bảng này, và bằng một mối ngờ mà họ mong được gạt bỏ.

::: lab lab:vei-nine-ores (Chín thứ quặng, một câu hỏi) {kind=data data=E4/ore-grades materials=none}

*Câu hỏi.* Điều gì quyết định thiên nhiên phải gom một kim loại bao nhiêu lần: bạn đồng hành của nó, hay độ hiếm của nó?

*Trước khi bắt đầu.* Hãy che @fig:vei-times lại và viết dự đoán của bạn ra. "Kim loại thích lưu huỳnh cần được gom nhiều hơn kim loại thích oxygen": đúng, sai, hay chẳng có liên hệ gì?

| | Kim loại | Hàm lượng | Trong vỏ | Cỡ của một mỏ điển hình | Khoáng vật của quặng |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 1 | sắt | 50,8 % | 56 300 ppm | 165 triệu t | hematite, $\ce{Fe2O3}$ |
| 2 | đồng | 0,44 % | 55 ppm | 144 triệu t | chalcopyrite, $\ce{CuFeS2}$ |
| 3 | kẽm | 2,8 % | 70 ppm | 1,5 triệu t | sphalerite, $\ce{ZnS}$ |
| 4 | vàng, trong đá vôi | 2,6 ppm | 0,004 ppm | 5,1 triệu t | vàng, $\ce{Au}$ |
| 5 | chì | 2,15 % | 12,5 ppm | 5,4 triệu t | galena, $\ce{PbS}$ |
| 6 | vàng, trong mạch | 6,9 ppm | 0,004 ppm | 0,30 triệu t | vàng, $\ce{Au}$ |
| 7 | tungsten | 0,52 % | 1,5 ppm | 1,0 triệu t | scheelite, $\ce{CaWO4}$ |
| 8 | thiếc | 1,27 % | 2 ppm | 0,24 triệu t | cassiterite, $\ce{SnO2}$ |
| 9 | thuỷ ngân | 0,35 % | 0,08 ppm | 0,0095 triệu t | cinnabar, $\ce{HgS}$ |

: Hàm lượng và cỡ mỏ lấy từ [@cox1986], riêng hàm lượng của đồng lấy từ [@john2010]. Vỏ Trái Đất lấy từ [@parker1967].

*Cách làm.*

1. Đổi phần trăm ra ppm: 1 phần trăm là 10 000 ppm.
2. Tính số lần cho mỗi hàng (@eq:vei-times). Hai chữ số là đủ.
3. Viết mỗi hàng lên một dải giấy nhỏ, cùng số lần và phần của nó trong vỏ Trái Đất.
4. Nhìn vào khoáng vật và ghi *lưu huỳnh*, *oxygen* hoặc *kim loại* lên dải giấy.
5. Xếp các dải thành một hàng theo số lần, nhỏ nhất ở bên trái.
6. Bây giờ xếp chúng thành hàng thứ hai theo phần trong vỏ Trái Đất, phổ biến nhất ở bên trái. So sánh hai hàng.
7. Nhân số lần với cỡ của mỏ. Đó là lượng đá đã bị lục tìm, nếu mọi nguyên tử đều được lấy ra (@eq:vei-rock-searched).

*Các câu hỏi.*

- *(a)* Các dải lưu huỳnh nằm ở đâu trong hàng thứ nhất? Dự đoán của bạn có đúng không?
- *(b)* Bỏ hai dải vàng ra. Bao nhiêu cặp đứng cạnh nhau phải đổi chỗ để hàng theo số lần và hàng theo độ hiếm giống nhau?
- *(c)* Vì sao vàng làm hỏng hàng ấy? Hãy nhìn vào đơn vị mà người ta dùng để bán vàng.
- *(d)* Hãy nhìn hàm lượng của đồng, kẽm, chì, tungsten, thiếc và thuỷ ngân. Số lớn nhất gấp mấy lần số nhỏ nhất? Với phần của chúng trong vỏ Trái Đất thì gấp mấy lần?
- *(e)* Số lần là hàm lượng chia cho phần trong vỏ. Nếu mọi hàm lượng đều được bốc thăm từ một cái mũ, bạn có vẫn thấy mối liên hệ với độ hiếm không? Điều đó làm gì với kết quả của bạn?
- *(f)* Những mỏ nào không bao giờ có thể xuất hiện trong bảng này?

*Kết quả của chúng tôi, bằng một chương trình.*

| Kim loại | Số lần | Cùng với | Đá bị lục tìm |
| :--- | ---: | :--- | ---: |
| sắt | 9,0 | oxygen | 1,5 tỉ t |
| đồng | 80 | lưu huỳnh | 12 tỉ t |
| kẽm | 400 | lưu huỳnh | 0,60 tỉ t |
| vàng, trong đá vôi | 650 | chính nó | 3,3 tỉ t |
| chì | 1700 | lưu huỳnh | 9,3 tỉ t |
| vàng, trong mạch | 1700 | chính nó | 0,52 tỉ t |
| tungsten | 3500 | oxygen | 3,5 tỉ t |
| thiếc | 6400 | oxygen | 1,5 tỉ t |
| thuỷ ngân | 44 000 | lưu huỳnh | 0,42 tỉ t |

: Tính từ bảng ở trên.

*(a)* Ở khắp nơi. Đồng đứng thứ hai và thuỷ ngân đứng cuối. Các dải oxygen đứng thứ nhất, thứ bảy và thứ tám. Vậy bạn đồng hành không quyết định *bao nhiêu lần*. Nó quyết định kim loại rơi xuống *cùng với ai*.

Ba kim loại cao nhất có một điểm chung khác: tungsten và thiếc không nằm trong tinh thể sớm nào của một khối nóng chảy, còn thuỷ ngân đi cùng lưu huỳnh. Không kim loại nào trong ba thứ ấy có nhà ở trong các khoáng vật thông thường của đá. Nhưng đồng cũng không có, mà số lần của nó nhỏ hơn nhiều.

*(b)* Hai cặp đổi chỗ, đồng với kẽm và tungsten với thiếc. Khi ấy hai hàng khớp nhau. Nếu bạn nhắm mắt xáo bảy dải giấy, chỉ trong 17 trên 5040 trường hợp bạn được một hàng tốt như hàng này.

*(c)* Vàng là thứ hiếm nhất và đáng lẽ phải đứng xa về bên phải. Nhưng chỉ vài gam vàng đã trả đủ tiền cho một tấn đá. Vì vậy người ta thôi đòi thêm ở một số lần mà với thuỷ ngân thì chẳng đáng gì: 6,9 ppm thuỷ ngân chỉ gấp 86 lần vỏ Trái Đất.

*(d)* Từ 2,8 phần trăm đến 0,35 phần trăm là 8 lần. Với vỏ Trái Đất là từ 70 ppm đến 0,08 ppm, tức là gần 900 lần. Các hàm lượng gần như bằng nhau, đâu đó quanh một phần trăm. Các phần trong vỏ Trái Đất thì không.

*(e)* Có, bạn vẫn sẽ thấy. Độ hiếm đứng dưới vạch phân số, nên một kim loại hiếm có số lần lớn với bất kì hàm lượng nào. Cách nói công bằng về điều chúng tôi tìm thấy là: *quặng của các kim loại rẻ có quanh một phần trăm kim loại, dù kim loại ấy hiếm đến đâu. Vì vậy những thứ hiếm phải được gom nhiều hơn.* Con số một phần trăm không do thiên nhiên đặt ra. Nó là chỗ mà việc đào bắt đầu có lãi.

*(f)* Tất cả những mỏ không có lãi (@sec:vei-money). Chắc chắn có những nơi mà thiếc nhiều gấp 100 lần vỏ Trái Đất, tức là 200 ppm, và không ai ghi chúng lại là quặng thiếc.

*Điều mà bài này không cho thấy.* Rằng thiên nhiên *không thể* gom sắt 1000 lần: 1000 lần 5,6 phần trăm là thứ không tồn tại. Với một kim loại phổ biến, số lần có một cái trần. Và vỏ Trái Đất trong bảng là một giá trị trung bình mà với các kim loại hiếm người ta biết không chắc. Với 40 ppm thiếc thay vì 2, thiếc sẽ đứng ở 320 chứ không phải 6400.
:::

**Thay đổi một thứ.** Thêm ba hàng nữa: nickel ở đáy các dòng dung nham cổ, 1,5 phần trăm, 75 ppm trong vỏ. Bạc trong các mạch của hàng 6, 38 ppm so với 0,07. Đồng một lần nữa, trong những lớp bùn cổ, 2,1 phần trăm. Chúng rơi vào chỗ nào? Hãy nhìn hai hàng của đồng: một kim loại, hai kẻ mang, hai số lần. Chúng tôi được 200, 540 và 380.
