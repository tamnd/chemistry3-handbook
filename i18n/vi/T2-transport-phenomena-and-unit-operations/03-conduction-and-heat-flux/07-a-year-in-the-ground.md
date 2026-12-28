---
title: Một năm trong lòng đất
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/07-a-year-in-the-ground.md
source_hash: c94db17f
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một cánh đồng ở Potsdam, nước Đức, năm nhiệt kế điện nằm trong đất, ở năm độ sâu. Cơ quan thời tiết của Đức đọc chúng mỗi giờ và cho mọi người dùng các con số ấy [@dwdsoil2026]. Ở đây, bạn rút ra từ chúng một hệ số khuếch tán nhiệt mà không hề chạm vào đất.

::: lab lab:cdc-ground (Một ngày vào sâu đến đâu?) {kind=data data=T2/soil-temperatures}

**Ngày.** Đây là số đọc của ngày 3 tháng 8 năm 2026, một ngày nắng. Giờ ghi ở đây là giờ quốc tế (UTC). Đồng hồ ở Potsdam chỉ nhiều hơn hai giờ. Tệp của dự án có đủ 24 giờ.

| Giờ | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 16,4 | 18,4 | 20,8 | 22,6 | 21,2 |
| 5 | 16,0 | 17,4 | 19,6 | 22,2 | 21,2 |
| 8 | 22,9 | 19,9 | 19,4 | 21,8 | 21,2 |
| 11 | 33,5 | 28,0 | 22,9 | 21,4 | 21,1 |
| 14 | 37,3 | 33,1 | 27,1 | 21,6 | 21,1 |
| 17 | 34,0 | 32,7 | 29,2 | 22,3 | 21,0 |
| 20 | 28,0 | 28,8 | 28,3 | 23,2 | 21,0 |
| 23 | 24,5 | 25,7 | 26,5 | 23,7 | 21,0 |

*Mọi nhiệt độ tính bằng °C.* Trong cả 24 giờ, số đọc thấp nhất và cao nhất là:

| Độ sâu | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| --- | ---: | ---: | ---: | ---: | ---: |
| thấp nhất | 16,0 | 17,4 | 19,2 | 21,4 | 21,0 |
| cao nhất | 37,3 | 33,5 | 29,2 | 23,7 | 21,2 |

**Năm.** Đây là trung bình của từng tháng, từ tháng 12 năm 2025 đến tháng 11 năm 2026.

| Tháng | 5 cm | 10 cm | 20 cm | 50 cm | 100 cm |
| --- | ---: | ---: | ---: | ---: | ---: |
| tháng 12 | 1,9 | 2,2 | 2,7 | 3,7 | 5,5 |
| tháng 1 | −1,3 | −1,1 | −0,7 | 0,6 | 2,7 |
| tháng 2 | 0,3 | 0,2 | 0,1 | 0,3 | 1,7 |
| tháng 3 | 6,6 | 6,4 | 6,3 | 5,8 | 5,4 |
| tháng 4 | 12,2 | 11,8 | 11,4 | 10,3 | 8,9 |
| tháng 5 | 19,6 | 19,2 | 18,5 | 16,8 | 14,3 |
| tháng 6 | 25,4 | 24,9 | 24,2 | 22,3 | 19,3 |
| tháng 7 | 24,2 | 24,0 | 23,7 | 22,8 | 21,1 |
| tháng 8 | 23,5 | 23,3 | 23,1 | 22,4 | 21,1 |
| tháng 9 | 17,4 | 17,4 | 17,5 | 17,7 | 18,0 |
| tháng 10 | 10,5 | 10,7 | 11,1 | 12,0 | 13,5 |
| tháng 11 | 3,1 | 3,5 | 4,1 | 5,6 | 8,0 |

1. Hãy nhìn bảng của ngày trước khi tính. Ở mỗi độ sâu, giờ nào ấm nhất? Vào buổi trưa, ở độ sâu 50 cm là ấm hay mát?
2. Tính biên độ ở mỗi độ sâu: một nửa của số đọc cao nhất trừ đi số đọc thấp nhất.
3. Vẽ *logarit* của biên độ theo độ sâu, cho bốn độ sâu phía trên. Sóng nào cứ mỗi xentimét lại tắt đi cùng một số lần thì cho một đường thẳng. Đọc độ sâu $\delta$ mà ở đó biên độ giảm còn 37 %.
4. Tính $a$ từ @eq:cdc-depth, với $P = 86\,400$ s.
5. Làm lại bước 2 đến bước 4 cho năm, với $P = 3{,}156\times10^7$ s.
6. So hai giá trị của $\delta$. Tỉ số của chúng có gần $\sqrt{365}$ không? So hai giá trị của $a$. Nêu một lí do vì sao chúng không nhất thiết phải bằng nhau.
7. Vào tháng 1, trung bình đi qua 0 °C ở độ sâu nào?

:::

## Các con số nói gì {#sec:cdc-ground-answer}

Hãy che phần này lại cho đến khi bạn có bảng của riêng mình.

Giờ ấm nhất là 14 giờ ở 5 cm, 15 giờ ở 10 cm, và 17 đến 18 giờ ở 20 cm. Ở 50 cm thì đến nửa đêm đất vẫn còn đang ấm lên. Vậy vào buổi trưa, khi mặt trời đang thiêu đốt, đất ở 50 cm lại *mát nhất*. Nhiệt kế ở đó không hỏng. Nó đang cảm thấy đêm hôm trước.

| Độ sâu | Biên độ của ngày | Biên độ của năm |
| ---: | ---: | ---: |
| 5 cm | 10,7 K | 13,4 K |
| 10 cm | 8,1 K | 13,0 K |
| 20 cm | 5,0 K | 12,5 K |
| 50 cm | 1,2 K | 11,3 K |
| 100 cm | 0,1 K | 9,7 K |

Ngày tắt còn 37 % sau 20 cm, và từ đó $a = 1{,}5\times10^{-6}$ m²/s. Năm tắt còn 37 % sau 3,0 m, và từ đó $a = 0{,}9\times10^{-6}$ m²/s. Tỉ số của hai độ sâu là 15, còn căn của 365 là 19. Vậy một quy tắc với một con số đến khá gần hai làn sóng có chu kì khác nhau 365 lần. Chẳng ai nói cho đất biết quy tắc ấy.

Bây giờ là những chỗ đáng ngờ. Một ngày đơn lẻ không phải là một làn sóng, vì ngày hôm trước không giống hôm nay. Biên độ ở 50 cm hầu như chìm trong sự ấm lên chậm của tuần ấy. Lớp đất trên khô đi vào mùa hè, mà đất khô là một vật liệu khác với đất ướt. Và bước cuối cho năm dùng các độ sâu nhiều nhất là 1 m để tìm một chiều dài 3 m, nên sai số nhỏ trở thành sai số lớn. Một câu tốt cho báo cáo của bạn là: "$a$ gần $10^{-6}$ m²/s, đúng trong vòng hai lần."

Trung bình của tháng 1 đi qua 0 °C ở giữa 20 và 50 cm, vào khoảng 36 cm. Một đêm lạnh đơn lẻ có thể xuống đến độ sâu khác. Vì thế ống nước nằm sâu hơn mức ấy, và bài tập @exr:cdc-frost-depth đi tiếp từ đây.
