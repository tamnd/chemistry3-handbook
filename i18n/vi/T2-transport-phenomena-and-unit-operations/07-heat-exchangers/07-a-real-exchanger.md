---
title: Một thiết bị thật
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/07-a-real-exchanger.md
source_hash: 2c34df1a
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngôi nhà cần không khí mới, và vào mùa đông, không khí cũ mang theo nhiệt của nhà khi nó ra đi. Trong một cái hộp có các lá mỏng, hai dòng khí đi qua nhau ngược chiều. Một nhóm nghiên cứu đã đo một cái hộp như thế và đưa các con số cho mọi người [@siegele2019]. Cái hộp có tốt như công thức của chúng ta nói không?

::: lab lab:hxr-real-steps (Cái hộp này có bao nhiêu đơn vị?) {kind=data data=T2/heat-exchangers}

**Bảng số liệu.** Không khí lạnh đến từ ngoài trời và vào phòng làm khí mới. Khí cũ đến từ phòng và ra ngoài trời. Mỗi hàng là trung bình trong 30 phút. Chúng tôi tính lưu lượng khí mới theo g/s từ thể tích, áp suất và nhiệt độ đã đo. Tệp của dự án có đủ 15 hàng.

| Lưu lượng đặt, m³/h | Khí mới, g/s | Ngoài trời, °C | Khí mới, °C | Phòng, °C | Khí cũ, °C |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 25,3 | 11,98 | 20,18 | 20,95 | 13,06 |
| 80 | 25,8 | 4,01 | 19,41 | 20,94 | 6,10 |
| 80 | 26,4 | −3,90 | 18,52 | 20,94 | −0,86 |
| 110 | 35,3 | 11,98 | 20,02 | 20,97 | 13,22 |
| 110 | 35,6 | 4,01 | 19,10 | 20,97 | 6,35 |
| 110 | 36,1 | −3,86 | 17,86 | 20,92 | −0,63 |
| 150 | 47,0 | 11,97 | 19,83 | 20,95 | 13,44 |
| 150 | 47,9 | 4,00 | 18,73 | 20,97 | 6,81 |
| 150 | 49,4 | −3,95 | 17,26 | 20,92 | 0,03 |

1. Vẽ một hàng thành hai vạch dọc theo vách. Nhiệt độ nào đứng ở đầu ấm, nhiệt độ nào ở đầu lạnh?
2. Tính hai độ chênh cho mỗi hàng, và trung bình logarit của chúng.
3. Tính phần $E$: khí mới ấm thêm bao nhiêu, chia cho cả quãng từ ngoài trời đến phòng.
4. Số đơn vị là phần khí mới ấm thêm chia cho độ chênh trung bình. Vì sao? Tính nó cho mỗi hàng.
5. Tính lượng nhiệt theo W, với 1,006 J/(g K) cho không khí. Sau đó tính $UA$.
6. So các hàng có cùng lưu lượng. Một ngày lạnh làm gì với phần $E$ và với lượng nhiệt?
7. So các hàng có cùng thời tiết. Lưu lượng đi từ 80 lên 150 m³/h. Điều gì xảy ra với $E$, với số đơn vị và với $UA$?
8. So $E$ của bạn với $N/(1+N)$.

:::

## Các con số nói gì {#sec:hxr-lab-steps}

Hãy che phần này lại cho đến khi bạn có bảng của riêng mình.

| Lưu lượng | Ngoài trời | Độ chênh trung bình, K | Phần $E$ | Số đơn vị | Nhiệt, W | $UA$, W/K |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 12 °C | 0,92 | 0,914 | 8,9 | 209 | 228 |
| 80 | 4 °C | 1,80 | 0,910 | 8,6 | 400 | 223 |
| 80 | −4 °C | 2,72 | 0,903 | 8,2 | 596 | 219 |
| 110 | 12 °C | 1,09 | 0,894 | 7,4 | 286 | 262 |
| 110 | 4 °C | 2,10 | 0,890 | 7,2 | 540 | 258 |
| 110 | −4 °C | 3,14 | 0,877 | 6,9 | 789 | 251 |
| 150 | 12 °C | 1,29 | 0,875 | 6,1 | 372 | 289 |
| 150 | 4 °C | 2,51 | 0,868 | 5,9 | 710 | 282 |
| 150 | −4 °C | 3,82 | 0,853 | 5,6 | 1054 | 276 |

*Ngày lạnh cho nhiều nhiệt hơn, nhưng không cho một thiết bị tốt hơn.* Từ 12 xuống −4 °C, lượng nhiệt tăng gần ba lần. Phần $E$ gần như ở nguyên chỗ cũ, thậm chí còn giảm một hai phần trăm. Độ chênh giữa hai dòng lớn lên theo thời tiết, và lượng nhiệt lớn lên theo độ chênh. Cái hộp vẫn là cái hộp ấy.

*Lưu lượng lớn hơn làm vách tốt hơn và kết quả kém hơn.* Từ 80 lên 150 m³/h, không khí chạy nhanh hơn, màng của nó mỏng đi, và $UA$ tăng một phần tư. Nhưng lượng không khí phải làm ấm thì gần gấp đôi. Vì thế số đơn vị giảm từ 8,9 xuống 6,1, và phần $E$ giảm theo.

*Công thức đúng đến hai phần trăm.* Với chín đơn vị, nó nói 0,90, còn số đo là 0,91. Mọi số đo đều cao hơn một chút. Điều ấy có lí do. Dòng khí cũ lớn hơn dòng khí mới vài phần trăm, dù nhóm đã yêu cầu hai dòng bằng nhau. Dòng nhỏ hơn thì đi được xa hơn (@thm:hxr-effectiveness).

Bây giờ đến những điều đáng ngờ. Nhóm cho sai số của lưu lượng là 5 %. Vào những ngày ấm, độ chênh ở hai đầu chỉ là một độ, mà nhiệt kế có thể sai từ 0,05 đến 0,10 K. Vậy số đơn vị của hàng đầu có thể là 8 hoặc 10. Một câu tốt cho bản báo cáo của bạn là: "Cái hộp này có sáu đến chín đơn vị truyền, và lưu lượng quyết định là bao nhiêu."
