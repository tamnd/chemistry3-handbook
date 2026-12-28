---
title: Hai nghìn năm tính bằng oát
source: content/E2-environmental-chemistry/06-greenhouse-gases/08-two-thousand-years-in-watts.md
source_hash: 32ea7849
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bài thực hành thứ hai, bạn đổi không khí xưa ra oát, rồi đặt số oát bên cạnh nhiệt kế.

## Từ ppm đến một cú đẩy {#sec:ghg-ice-lab}

**Chưa có người nào làm thử.** Các đáp án đến từ một phép tính. Chưa ai làm bài thực hành này cho chúng tôi bằng bút chì và giấy kẻ ô.

::: lab lab:ghg-ice-and-forcing (Cú đẩy bắt đầu từ bao giờ?) {kind=data data=scripps-co2}

Bạn cần các bảng, một máy tính bỏ túi có phím ln, và giấy kẻ ô. Bảng thứ nhất cho CO₂ của toàn bộ không khí, tính bằng ppm. Đến năm 1950, số liệu đến từ các bọt khí trong băng ở Law Dome, và sau 1958 đến từ Mauna Loa và Nam Cực. Năm nào không có mẫu đúng năm ấy thì giá trị nằm trên nét thẳng nối hai mẫu ở hai bên.

| Năm | CO₂ | Năm | CO₂ | Năm | CO₂ |
| --- | ---: | --- | ---: | --- | ---: |
| 1000 | 280,2 | 1850 | 288,0 | 1980 | 336,9 |
| 1600 | 276,2 | 1900 | 296,0 | 2000 | 367,6 |
| 1750 | 276,5 | 1950 | 312,6 | 2020 | 410,8 |
| 1800 | 281,2 | 1960 | 316,2 | | |

Bảng thứ hai cho các trung bình mười năm. Cú đẩy của mọi thứ con người đã thay đổi là con số tính ra [@forster2026]. Mức ấm lên là đo được, so với trung bình của 1850 đến 1900 [@forster2026].

| Mười năm kể từ | Cú đẩy của mọi thứ, W/m² | Mức ấm lên, °C |
| --- | ---: | ---: |
| 1960 | 0,32 | 0,22 |
| 1970 | 0,51 | 0,28 |
| 1980 | 0,96 | 0,50 |
| 1990 | 1,42 | 0,65 |
| 2000 | 1,85 | 0,85 |
| 2010 | 2,41 | 1,06 |

1. **Dự đoán.** Đến năm nào thì đạt một nửa cú đẩy của năm 2020? Hãy viết ra một năm trước khi tính.
2. **Tính.** Tìm cú đẩy của CO₂ cho mỗi năm trong bảng thứ nhất bằng @eq:ghg-log. Lấy $C_0$ là 276,5 ppm, giá trị của năm 1750.
3. **Vẽ.** Vẽ cú đẩy theo năm, từ 1750 trở đi. Tìm năm mà cú đẩy bằng một nửa giá trị của năm 2020.
4. **Chắc chắn đến đâu?** Mỗi giá trị từ băng đúng đến khoảng 1,2 ppm. Thế là bao nhiêu W/m²? Giá trị của năm 1000 và năm 1600 cách giá trị của năm 1750 bao xa?
5. **Đặt nó bên cạnh nhiệt kế.** Vẽ mức ấm lên theo chiều lên trên và cú đẩy của mọi thứ theo chiều sang phải, mỗi hàng của bảng thứ hai một chấm. Đặt một nét thẳng đi qua giữa các chấm.
6. **Độ dốc.** Trên nét thẳng của bạn, một W/m² ứng với bao nhiêu độ? Hãy so với 0,27 của quả cầu trần trụi trong @ex:ghg-no-feedback, và với $1/1{,}30 = 0{,}77$ của một Trái Đất đã cân bằng.

:::

## Kết quả của chúng tôi

Đây là kết quả phép tính của chúng tôi. Hãy làm phần của bạn trước.

| Năm | Cú đẩy của CO₂, W/m² | Năm | Cú đẩy của CO₂, W/m² |
| --- | ---: | --- | ---: |
| 1000 | 0,07 | 1950 | 0,66 |
| 1600 | −0,01 | 1960 | 0,72 |
| 1800 | 0,09 | 1980 | 1,06 |
| 1850 | 0,22 | 2000 | 1,52 |
| 1900 | 0,37 | 2020 | 2,12 |

*Một nửa còn rất trẻ.* Cú đẩy của năm 2020 là 2,12 W/m², và một nửa của nó là 1,06. Mức ấy đạt được vào năm 1980. Vậy nửa sau đến trong 40 năm, còn nửa đầu mất 230 năm.

*Băng đủ tốt.* Sai lệch 1,2 ppm làm cú đẩy thay đổi $5{,}35 \times 1{,}2/280 = 0{,}02$ W/m². 50 giá trị trước năm 1750 có trung bình 279,0 ppm và độ lệch chuẩn 2,4 (@def:sca-standard-deviation). Vậy không khí xưa cũng có xê dịch đôi chút, khoảng vài phần trăm của một oát. Một mẫu của năm 1610 thấp hơn các mẫu khác, 271,8 ppm. Điều ấy có nghĩa gì thì còn đang tranh luận. Với con số 2,12 thì không quan trọng.

::: figure fig:ghg-push-and-warmth {fig=e2-06-push-and-warmth width=1}
Bảng thứ hai vẽ thành các chấm, và ba đường thẳng. Các giá trị đo được nằm giữa đường dưới, của một quả cầu trần trụi, và đường trên, của một Trái Đất đã cân bằng. Cả ba đường đều bắt đầu từ chấm của những năm 1960. Mức ấm lên là đo được, cú đẩy là tính ra [@forster2026].
:::

*Độ dốc nằm ở giữa.* Đường của chúng tôi cho 0,41 độ cho mỗi W/m². Như thế là nhiều hơn quả cầu trần trụi. Vậy có thứ gì đó đẩy thêm, và ta đã gặp nó: hơi nước. Và như thế là ít hơn 0,77 của một Trái Đất đã cân bằng. Biển chưa theo kịp. Cả hai điều này đứng vững hay không là tuỳ cú đẩy của màn mù, phần kém chắc chắn nhất của bảng thứ hai.

*Số liệu loại bỏ điều gì.* "Xưa nay CO₂ vẫn lên xuống như thế." Trong 1750 năm trước khi tăng, cú đẩy của nó luôn nằm giữa −0,09 và 0,14 W/m².

*Số liệu không nói điều gì.* Hai dãy số cùng tăng không chứng minh được rằng cái này gây ra cái kia. Phổ của @sec:ghg-niger, ánh sáng ở mặt đất (@sec:ghg-ground) và tầng bình lưu lạnh đi (@sec:ghg-last-layer) mới nói vì sao chúng đi cùng nhau. Các chấm chỉ nói rằng độ lớn thì khớp.

*Các con số tốt đến đâu?* Sai lệch 1,2 ppm là do các tác giả đưa ra [@etheridge1996]. Trong lớp tuyết đang thành băng, không khí của vài năm trộn vào nhau trước khi các bọt khí đóng lại. Vậy không đọc được từng năm một từ băng, nhưng đọc được những thay đổi qua mười năm [@macfarlingmeure2006].
