---
title: Nồi hơi trong mùa đông
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/06-a-boiler-in-winter.md
source_hash: 32595528
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài thực hành này không có ngọn lửa. Chúng tôi cố ý như vậy. Ngọn lửa ở nhà chẳng dạy bạn điều gì của chương này đáng để chịu nguy hiểm. Mọi điều cô thợ biết đều nằm trong hai số đo, và bạn đọc chúng trên giấy cũng tốt như ở dưới tầng hầm.

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào đi qua những trang này giúp chúng tôi.

## Một trăm hai mươi ngày {#sec:enr-winter}

**Câu hỏi.** Vào một ngày trong mùa đông này, có người đã chỉnh lại lượng không khí của nồi hơi. Đó là ngày nào, và việc ấy có ích gì? Trước khi bắt đầu, hãy đoán xem ống khói nóng thêm một độ thì cả mùa đông tốn thêm bao nhiêu: ______ m³ khí đốt.

::: lab lab:enr-chimney (Đọc một mùa đông từ ống khói) {kind=data data=boiler-days}

Bạn chỉ đọc, vẽ và tính. Mất khoảng 40 phút.

**Các con số là bịa ra.** Chúng tôi đã tìm một bộ số đo mở kiểu này mà không thấy bộ nào dùng được. Vì vậy một mô hình nhỏ của chúng tôi đã tạo ra 120 ngày, có sai số ngẫu nhiên như ở một máy đo thật.

::: figure fig:enr-data-boiler {fig=t1-09-data-boiler width=1}
Mỗi ngày một số đo, suốt một mùa đông: tỉ lệ oxygen trong khói khô, nhiệt độ của khói, và khí đốt của ngày hôm ấy.
:::

| Ngày | Oxygen, % | Khói, °C | Phòng, °C | Khí đốt, m³ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 7,6 | 143 | 19 | 8,8 |
| 10 | 7,6 | 144 | 19 | 8,2 |
| 20 | 7,1 | 148 | 17 | 9,1 |
| 30 | 7,5 | 146 | 17 | 13,6 |
| 40 | 7,5 | 146 | 18 | 9,8 |
| 46 | 7,6 | 148 | 18 | 11,4 |
| 47 | 3,3 | 141 | 19 | 10,6 |
| 48 | 3,8 | 141 | 19 | 9,5 |
| 60 | 3,4 | 145 | 18 | 11,6 |
| 80 | 3,6 | 144 | 17 | 11,4 |
| 100 | 3,6 | 148 | 18 | 10,3 |
| 120 | 3,4 | 151 | 17 | 9,2 |

Cả mùa đông, nồi hơi đốt 1293 m³ khí, 484 m³ trước lần chỉnh và 809 m³ sau đó. Đủ cả 120 ngày nằm trong dữ liệu của cuốn sách này, dưới tên `boiler-days`.

**Phần 1. Nhìn.**

1. Có người chỉnh không khí vào ngày nào? Cột nào cho thấy rõ nhất?
2. Cột nào cho thấy một chuyện khác, diễn ra chậm chạp suốt mùa đông?

**Phần 2. Tính.**

3. Tìm phần không khí dư của ngày 46 và ngày 47, với $e = 0{,}895\,y/(0{,}21 - y)$.
4. Tìm phần mất qua ống khói của hai ngày ấy. Hãy dùng @eq:enr-loss-rule, và thay 25 °C bằng nhiệt độ của phòng.
5. Làm như vậy cho ngày 1 và ngày 120.

**Phần 3. Điều đó có nghĩa gì?**

6. Sau ngày 47, khói vẫn tiếp tục nóng dần lên. Thêm một độ thì tốn bao nhiêu phần trăm, và trong mùa đông này đó là bao nhiêu mét khối?
7. Mười ngày trước lần chỉnh, nồi hơi đốt 11,4 m³ mỗi ngày, còn mười ngày sau đó là 10,5. Chủ nhà nói: "Cô thợ đã tiết kiệm được 8 phần trăm!" Bạn có đồng ý không?
8. Bảng còn thiếu một cột nào, nếu bạn muốn trả lời tốt câu 7?

:::

## Kết quả của chúng tôi

Hãy viết các con số của bạn ra trước khi đọc tiếp.

**Phần 1.** Đó là ngày 47. Oxygen nhảy từ 7,6 xuống 3,3 phần trăm rồi ở lại đó. Khói cũng nguội đi trong ngày ấy, khoảng 7 độ, nhưng ngày nào nó cũng nhảy lên nhảy xuống một hai độ, nên khó thấy hơn. Và chậm rãi, suốt cả mùa đông, khói nóng dần lên, khoảng chín ngày thêm một độ. Khi bụi bẩn bám lên vách giữa khói và nước thì xảy ra như thế.

**Phần 2.** Ngày 46, phần dư là $0{,}895 \times 7{,}6/13{,}4 = 0{,}51$, và ngày 47 là $0{,}895 \times 3{,}3/17{,}7 = 0{,}17$. Phần mất là
$$ (\qty{0.041}{} + \qty{0.035}{} \times \qty{0.51}{}) \times (148 - 18) = \qty{7.6}{} \quad\text{và}\quad (\qty{0.041}{} + \qty{0.035}{} \times \qty{0.17}{}) \times (141 - 19) = \qty{5.7}{} $$
phần trăm. Ngày 1 là 7,3 phần trăm, và ngày 120 là 6,3. Vậy một phần những gì cô thợ giành được lại mất đi vì bụi bẩn.

**Phần 3.** Một độ tốn $0{,}041 + 0{,}035 \times 0{,}18 = 0{,}047$ phần trăm. Trong 1293 m³ thì đó là 0,61 m³, hay khoảng 6 kWh. Bạn có đoán nhiều hơn không? Một độ gần như chẳng là gì. Mười ba độ do bụi bẩn trong mùa đông này đáng kể hơn, và nồi hơi mười năm không ai lau chùi thì cứ thế mà tăng tiếp.

Chủ nhà nói 8 phần trăm là sai. Phần mất giảm từ 7,6 xuống 5,7 phần trăm, nên lần chỉnh ấy chỉ tiết kiệm được khoảng 2 phần trăm, không hơn. Phần còn lại là thời tiết. Mười ngày sau lần chỉnh trời đỡ lạnh hơn, và bạn không thấy được điều đó trong bảng, vì thiếu nhiệt độ *ngoài trời*. Hoá đơn nhỏ hơn chẳng nói được mấy về nồi hơi, chừng nào chưa ai xem mùa đông ấy thế nào.

## Bạn thấy gì, các phân tử làm gì, các kí hiệu nói gì

**Bạn thấy:** máy đo chỉ ít oxygen hơn từ ngày này sang ngày kia, và khói nguội hơn vài độ.

**Các phân tử:** ít phân tử nitơ và oxygen đi qua ngọn lửa mà không có việc gì để làm hơn. Vậy có ít phân tử mang nhiệt ra ngoài qua mái nhà hơn.

**Các kí hiệu:** trong $(0{,}041 + 0{,}035\,e)(t - t_\mathrm{room})$, $e$ nhỏ đi, và dấu ngoặc có nhiệt độ cũng nhỏ đi. Ở đây $t_\mathrm{room}$ là nhiệt độ của phòng.

## Số liệu nói được gì, và không nói được gì

Chúng cho biết khói nóng lấy đi bao nhiêu, từng ngày một. Chúng không cho biết ngọn lửa có *an toàn* hay không. Bảng không có cột carbon monoxide, và ít oxygen hơn trong khói chỉ là tin tốt khi không có chất khí ấy. Người thợ đo nó ngay trong cùng phút ấy, bằng một máy khác. Hãy nhớ điều này mỗi khi có người đưa cho bạn xem một con số đẹp duy nhất.
