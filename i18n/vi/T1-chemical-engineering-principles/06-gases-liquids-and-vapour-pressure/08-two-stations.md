---
title: Hai trạm, một ngày
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/08-two-stations.md
source_hash: 625c9996
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:vap-lab-two-stations}

Một ngày hè, độ ẩm ở Potsdam giảm từ 94 xuống 30 phần trăm trong khoảng từ sáng sớm đến chiều. Có phải không khí đã mất hai phần ba lượng nước? Và cùng ngày ấy, ở bờ biển thì trông thế nào?

Bạn không cần dụng cụ nào. Cơ quan thời tiết của Đức có sẵn dụng cụ, và họ cho không các số đo [@dwdcdc2026].

::: lab lab:vap-two-stations (Con số phần trăm giấu điều gì) {kind=data data=two-stations}

Bạn làm việc với một bảng 48 hàng: 24 giờ ở hai nơi. Dùng bảng tính thì mất khoảng 40 phút, còn dùng giấy với sáu giờ tự chọn thì lâu hơn một chút. Bạn chỉ đọc và tính.

Đó là ngày 12 tháng 8 năm 2026. Potsdam nằm trong đất liền. Warnemünde nằm bên biển Baltic, cách Potsdam khoảng 200 km về phía bắc. Các giờ ghi theo UTC, còn đồng hồ treo tường chỉ sớm hơn hai giờ. Đây là bốn trong số 24 giờ.

| Giờ, UTC | Potsdam, °C | Potsdam, phần trăm | Warnemünde, °C | Warnemünde, phần trăm |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 10,6 | 94,1 | 15,1 | 73,5 |
| 8 | 19,6 | 49,6 | 16,7 | 62,4 |
| 14 | 25,8 | 29,7 | 18,2 | 59,9 |
| 20 | 18,2 | 53,4 | 16,5 | 65,8 |

1. Trước khi tính: vào giờ nào không khí ở Potsdam có nhiều nước nhất? Hãy ghi lại.
2. Mở tệp `data/T1/two-stations/extract/two-stations.csv`. Với mỗi giờ, tìm $p^*$ ở nhiệt độ ấy. Dùng bảng ở @sec:vap-lab-glass và ước lượng giữa hai hàng.
3. Nhân với độ ẩm tương đối. Bạn có $p_\mathrm{w}$.
4. Tính dung ẩm bằng @eq:vap-humidity-ratio. Áp suất của không khí cũng có trong tệp.
5. Vẽ hai đồ thị, cái này ở trên cái kia, với cùng các giờ: ở trên là độ ẩm tương đối của hai nơi, ở dưới là số gam nước cho mỗi kilôgam không khí khô.
6. Tìm số lớn nhất và số nhỏ nhất của mỗi đường. Lấy số lớn nhất chia cho số nhỏ nhất.

:::

## Kết quả ra sao

::: figure fig:vap-data-two-stations {fig=t1-06-data-two-stations width=1}
Ngày hôm ấy ở hai nơi. Ở trên là độ ẩm tương đối, ở dưới là lượng nước. Số đo của cơ quan thời tiết Đức [@dwdcdc2026], còn lượng nước được tính từ đó bằng @eq:vap-humidity-ratio.
:::

| | Potsdam | Warnemünde |
| --- | ---: | ---: |
| Nhiệt độ, °C | 10,6 đến 25,8 | 13,5 đến 18,7 |
| Độ ẩm tương đối, phần trăm | 30 đến 94 | 57 đến 81 |
| số lớn nhất chia cho số nhỏ nhất | 3,2 | 1,4 |
| Nước, g/kg không khí khô | 5,7 đến 7,5 | 7,0 đến 8,3 |
| số lớn nhất chia cho số nhỏ nhất | 1,3 | 1,2 |

Ở Potsdam, số phần trăm giảm còn một phần ba, trong khi lượng nước chỉ thay đổi một phần tư. Vậy gần như cả lần lên xuống ấy là do *cái khung*. Ban đêm trời lạnh, khung nhỏ, và 7 gam đã làm đầy nó. Buổi chiều, khung to hơn hai lần rưỡi.

Ở bờ biển, nhiệt độ chỉ lên xuống 5 độ chứ không phải 15, vì biển ấm lên và nguội đi rất chậm. Vì thế cái khung gần như giữ nguyên. Giờ nào không khí ở bờ biển cũng có nhiều nước hơn một chút. Hai trạm và một ngày thì không cho biết vì sao, nhưng bạn đặt được một câu hỏi hay: gió từ đâu thổi tới?

## Kết quả chắc đến đâu?

Cơ quan thời tiết cũng cho con số của chính họ về áp suất của nước, có một chữ số thập phân, tính bằng hPa, ở cột `vapour_pressure_hPa`. Hãy so nó với số của bạn. Lúc 14 giờ ở Potsdam, bạn được $0{,}297 \times 3{,}32 = 0{,}99$ kPa, và trong tệp là 9,9 hPa, bằng nhau. Nếu số của bạn lệch quá 0,05 kPa, hãy xem lại cách tra $p^*$.

Các số đo có dấu "kiểm tra và hiệu chỉnh tự động". Cơ quan ấy nói rằng việc kiểm tra những tháng gần đây chưa xong, nên có con số vẫn còn có thể thay đổi. Và chúng tôi *đã chọn* ngày này, vì nó cho thấy rõ điều cần xem. Vào một ngày mưa hay một ngày đổi gió, số gam cũng lên xuống.

## Thay đổi một điều

Lấy giờ có nhiều nước nhất ở Potsdam và làm không khí ấy ấm lên 25,8 °C mà không thêm nước. Khi đó độ ẩm của nó là bao nhiêu? Nếu nó gần bằng 30 phần trăm của buổi chiều thì nhiệt độ giải thích được cả ngày. Nếu không thì đã có nước đi mất.
