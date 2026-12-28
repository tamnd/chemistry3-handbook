---
title: Đọc hơi thở của một con sông
source: content/E2-environmental-chemistry/08-oxygen-nutrients-and-dead-rivers/07-read-the-breath-of-a-river.md
source_hash: 9fc5f057
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập bài thực hành này trên giấy. Mọi con số trong bảng đều đo được. Chưa bạn đọc nào làm hết bài này.

## Câu hỏi

Bạn đã xem ba ngày của sông Stour trong @fig:bod-day-and-night. Đây là ba tuần. Từ hai con số mỗi ngày, bạn đọc ra được gì về một con sông mà bạn chưa bao giờ đến?

Hãy viết ra trước khi bắt đầu: bạn nghĩ giá trị thấp nhất rơi vào giờ nào? Và trong một tuần nước xanh vì tảo, giá trị thấp nhất của ban đêm sẽ thấp hơn hay cao hơn so với một tuần nước trong?

::: lab lab:bod-river-breath (Ba tuần của sông Stour) {kind=data data=stour-oxygen-2018}

**Số liệu.** Sông Stour ở Bures Mill, nước Anh, từ ngày 31 tháng 8 đến ngày 20 tháng 9 năm 2018. Một máy đo đặt trong nước cứ nửa giờ cho một giá trị. Bảng có giá trị thấp nhất và cao nhất của mỗi ngày, cùng với phần của độ bão hoà tính bằng phần trăm, và trung bình của chlorophyll. Chlorophyll là màu lục của tảo. Cơ quan Môi trường Anh ghi các giá trị là "chưa kiểm tra", tức là chưa ai xem đầu đo có bị bẩn không. Giờ là giờ ghi trong tập số liệu. Khi một ngày có giá trị thấp nhất hoặc cao nhất nhiều hơn một lần, bảng ghi lần cuối. Nguồn: Environment Agency [@eastour2018], Open Government Licence v3.0. Tất cả 1008 hàng nằm trong `data/E2/stour-oxygen-2018`.

| Ngày | Thấp nhất, mg/L | Lúc | Phần, % | Cao nhất, mg/L | Lúc | Phần, % | Màu lục, µg/L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 31 tháng 8 | 6,78 | 06:31 | 70 | 8,40 | 15:01 | 88 | 4 |
| 1 tháng 9 | 6,79 | 05:31 | 69 | 8,99 | 16:31 | 95 | 4 |
| 2 tháng 9 | 7,35 | 07:31 | 75 | 9,81 | 17:01 | 103 | 5 |
| 3 tháng 9 | 7,72 | 07:31 | 78 | 10,73 | 17:01 | 113 | 6 |
| 4 tháng 9 | 8,06 | 08:01 | 82 | 10,49 | 16:31 | 109 | 8 |
| 5 tháng 9 | 8,27 | 06:31 | 85 | 10,16 | 15:31 | 105 | 12 |
| 6 tháng 9 | 8,47 | 07:31 | 87 | 12,51 | 16:31 | 132 | 16 |
| 7 tháng 9 | 9,34 | 07:31 | 95 | 14,50 | 17:01 | 150 | 37 |
| 8 tháng 9 | 10,19 | 06:01 | 103 | 15,34 | 16:31 | 157 | 48 |
| 9 tháng 9 | 10,72 | 07:01 | 108 | 15,60 | 17:31 | 161 | 45 |
| 10 tháng 9 | 10,64 | 07:31 | 108 | 15,14 | 16:31 | 156 | 41 |
| 11 tháng 9 | 10,59 | 08:01 | 108 | 14,00 | 15:31 | 146 | 36 |
| 12 tháng 9 | 9,77 | 07:31 | 100 | 12,06 | 15:01 | 125 | 30 |
| 13 tháng 9 | 9,01 | 08:01 | 91 | 12,34 | 17:01 | 128 | 25 |
| 14 tháng 9 | 8,36 | 08:01 | 84 | 10,72 | 16:01 | 109 | 21 |
| 15 tháng 9 | 7,58 | 08:01 | 76 | 10,28 | 17:01 | 105 | 15 |
| 16 tháng 9 | 6,63 | 08:31 | 67 | 8,50 | 17:31 | 88 | 8 |
| 17 tháng 9 | 5,87 | 08:31 | 60 | 7,67 | 18:01 | 80 | 5 |
| 18 tháng 9 | 5,55 | 05:31 | 57 | 7,02 | 18:01 | 73 | 4 |
| 19 tháng 9 | 5,35 | 09:31 | 55 | 6,92 | 20:31 | 72 | 4 |
| 20 tháng 9 | 5,58 | 08:01 | 58 | 6,47 | 19:31 | 68 | 4 |

**Việc cần làm.**

1. *Giờ giấc.* Đánh dấu năm lần sớm nhất và năm lần muộn nhất của giá trị thấp nhất. Nó nằm giữa giờ nào và giờ nào? Làm như vậy với giá trị cao nhất.
2. *Độ dao động.* Với mỗi ngày, hãy tính giá trị cao nhất trừ giá trị thấp nhất. Tuần nào dao động lớn nhất? Lấy 31 tháng 8 đến 6 tháng 9 là tuần 1, rồi 7 đến 13, rồi 14 đến 20.
3. *Đồ thị.* Vẽ các giá trị thấp nhất và cao nhất của mọi ngày trong một hình, thành hai dãy chấm. Vẽ màu lục ở bên dưới.
4. *Quá đầy.* Những ngày nào con sông có nhiều hơn độ bão hoà ngay cả ở lúc thấp nhất? Khi ấy oxygen đi qua mặt nước theo chiều nào?
5. *Nguy hiểm.* Ngày nào con cá khổ nhất? Ngày ấy có nằm trong tuần xanh không?
6. *Nhận xét.* Hãy viết ba câu. Câu thứ nhất bắt đầu bằng "Số liệu cho thấy rằng". Câu thứ hai bắt đầu bằng "Tôi tin, nhưng số liệu không cho thấy, rằng". Câu thứ ba bắt đầu bằng "Để tìm ra, tôi sẽ đo".

:::

## Chúng tôi tìm thấy gì

*Giờ giấc.* Giá trị thấp nhất đến trong khoảng 05:31 đến 09:31, và phần lớn các ngày vào khoảng từ sáu giờ đến hơn tám giờ một chút. Giá trị cao nhất đến trong khoảng 15:01 đến 20:31, và phần lớn các ngày từ bốn đến sáu giờ chiều. Không giá trị thấp nhất nào nằm gần nửa đêm.

*Độ dao động.* Trong tuần 1, nó đi từ 1,6 đến 4,0 mg/L, trong tuần 2 từ 2,3 đến 5,2, và trong tuần 3 từ 0,9 đến 2,7. Những ngày dao động mạnh nhất là những ngày xanh nhất. Đó đúng là điều bạn dự đoán nếu những sinh vật màu lục thở thay cho con sông.

*Quá đầy.* Từ ngày 8 đến ngày 12 tháng 9, nước có bằng hoặc hơn độ bão hoà ngay cả ở cuối đêm. Chiều ngày 9 tháng 9, nước có 161 phần trăm. Khi ấy oxygen rời nước ra không khí, suốt ngày và suốt đêm.

*Nguy hiểm.* Vào ngày 19 tháng 9, với 5,35 mg/L và 55 phần trăm. Ngày ấy không nằm trong tuần xanh. Nó đến sáu ngày sau khi tuần xanh hết, khi màu lục gần như đã mất.

Bạn có đoán đúng không? Nếu bạn nghĩ những đêm thấp nhất nằm trong tuần xanh nhất thì con sông này đã làm ngược lại. Buổi tối của tuần xanh có nhiều oxygen đến mức ban đêm không dùng hết.

**Kết quả của bạn loại bỏ điều gì.** "Nhiều tảo hơn thì ít oxygen hơn, ngay lập tức." Trong ba tuần này, những ngày xanh nhất có nhiều oxygen nhất, cả ban ngày lẫn ban đêm. "Tại hơi ấm." Nhiệt độ trung bình của ba tuần là 16,8; 16,4 và 16,5 °C.

**Điều mà nó không nói.** Nó không nói *vì sao* oxygen giảm sau tuần xanh. Câu chuyện của mục trước khớp với nó: tảo đã chết, và thứ mục rữa thì lấy oxygen. Nhưng một tuần nhiều mây cũng cho ít oxygen hơn, và một cơn mưa cuốn thứ gì đó xuống sông cũng vậy. Máy đo không nhìn thấy Mặt Trời, cũng không nhìn thấy mưa. Chúng tôi tìm được một câu chuyện hay và không tìm được bằng chứng. Viết điều này dưới một đồ thị đẹp thì khó, và đó là câu có ích nhất của bài.
