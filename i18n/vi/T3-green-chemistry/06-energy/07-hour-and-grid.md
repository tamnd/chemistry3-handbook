---
title: "Thực hành dữ liệu: giờ và lưới điện"
source: content/T3-green-chemistry/06-energy/07-hour-and-grid.md
source_hash: 6e5a1d17
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên năm kilôoát giờ không ghi con số carbon dioxide nào. Chính bạn đặt con số ấy vào, cùng với một nơi và một lúc. Trong bài thực hành này bạn làm việc đó, rồi hỏi xem sự lựa chọn đáng giá bao nhiêu.

**Chưa có người nào làm thử.** Bài này cần giấy, bút chì và máy tính bỏ túi. Chúng tôi đã làm các phép tính, và chưa lớp học nào làm.

::: lab lab:nrj-hour-and-grid (Có đáng chờ đến đêm không?) {kind=data data=T3/grid-day}
**Câu hỏi.** Khi sấy một sản phẩm bằng điện, cái gì tiết kiệm nhiều carbon dioxide hơn: một giờ tốt hơn, một lưới điện tốt hơn, hay một hỗn hợp đặc hơn?

**Dữ liệu.** Bảng có trung bình từng hai giờ của một ngày ở đảo Anh, 17 tháng 11 năm 2025, do chúng tôi tính từ các nửa giờ của đơn vị vận hành [@carbonintensity2026]. Cả 48 giá trị nằm trong thư mục `data/T3/grid-day`. Ngày này có dao động lớn nhất của tháng đó.

| Giờ | g cho 1 kWh | Giờ | g cho 1 kWh |
| --- | ---: | --- | ---: |
| 00 đến 02 | 73 | 12 đến 14 | 136 |
| 02 đến 04 | 53 | 14 đến 16 | 193 |
| 04 đến 06 | 61 | 16 đến 18 | 212 |
| 06 đến 08 | 131 | 18 đến 20 | 213 |
| 08 đến 10 | 132 | 20 đến 22 | 201 |
| 10 đến 12 | 113 | 22 đến 24 | 170 |

Về nơi chốn, hãy lấy các trung bình năm này, từ @ex:nrj-five-kilowatt-hours: 110 g ở vùng bắc bang New York, 177 g ở Vương quốc Anh và 702 g ở Puerto Rico.

**An toàn.** Đây là công việc với một cái bảng và một cây bút chì.

**Cách làm.** Một kilôgam sản phẩm phải sấy khô trong bốn giờ không nghỉ. Một sợi dây đốt nóng làm việc ấy, và không phần nhiệt nào dùng lại.

1. Hỗn hợp có 2 phần trăm sản phẩm. Việc sấy là bao nhiêu kilôoát giờ? Dùng bảng của @sec:nrj-drying.
2. Tìm bốn giờ tốt nhất và bốn giờ xấu nhất trong ngày. Tính trung bình cho cả hai.
3. Tính số kilôgam carbon dioxide cho cả hai.
4. Tính cho cả ba nơi nữa.
5. Bây giờ hỗn hợp có 20 phần trăm. Làm lại bước 3.
6. So sánh: bốn giờ *xấu nhất* với hỗn hợp đặc, và bốn giờ *tốt nhất* với hỗn hợp loãng.
7. Một lò hơi đốt khí có hiệu suất 85 phần trăm cũng sấy được. Khí cháy cho 183 g với mỗi kilôoát giờ [@ukfactors2025]. Khi nào thì sợi dây thắng?

**Bạn ghi lại gì.** Một bảng có mười con số, và một câu khuyên chủ nhà máy.
:::

## Chúng tôi đã thấy gì {#sec:nrj-lab-hour}

Hãy che phần này lại cho đến khi viết xong câu của bạn.

*Bước 1.* 127 MJ là 35,3 kWh.

*Bước 2.* Tốt nhất là các giờ từ 02 đến 06 với 57 g, xấu nhất là từ 16 đến 20 với 212 g.

*Bước 3.* 2,0 kg và 7,5 kg.

*Bước 4.* 3,9 kg; 6,2 kg và 24,8 kg.

*Bước 5.* 10,4 MJ là 2,88 kWh: 0,16 kg và 0,61 kg.

*Bước 6.* Hỗn hợp đặc vào những giờ xấu nhất có 0,61 kg, và hỗn hợp loãng vào những giờ tốt nhất có 2,0 kg. Vậy một hỗn hợp tốt hơn vào lúc xấu thắng một hỗn hợp tồi vào lúc tốt nhất, và thắng ba lần.

*Bước 7.* Lò hơi cho $183/0{,}85 = 215$ g với mỗi kilôoát giờ nhiệt. Trong ngày này, sợi dây nằm dưới mức ấy ngay cả trong bốn giờ xấu nhất, nhưng chỉ dưới một chút xíu. Ở Puerto Rico, sợi dây thua ba lần.

Một câu tốt cho chủ nhà máy: "Trước hết hãy làm hỗn hợp đặc hơn. Rồi dùng một cái máy đưa nhiệt trở lại. Rồi mới chọn giờ."

Và một câu thì sai: "Sấy ban đêm tiết kiệm 5,5 kg." Nó tiết kiệm chừng ấy vào *ngày này*, và theo cách tính trung bình của @sec:nrj-which-hour. Vào một ngày thường của tháng đó, nửa giờ cao nhất gấp chừng hai lần rưỡi nửa giờ thấp nhất, chứ không phải bốn lần rưỡi. Nếu thích, hãy thử với một ngày khác: địa chỉ của nguồn nằm trong thư mục.
