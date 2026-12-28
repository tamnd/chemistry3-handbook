---
title: Các bảng
source: content/A3-instrumental-analysis/99-back/02-a3-tables.md
source_hash: a7af031b
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số mà tập này dùng để tính. Bảng nào cũng nói con số từ đâu ra. "Tính toán" nghĩa là một chương trình của chúng tôi tính ra chúng từ một công thức trong sách, còn "mô hình" nghĩa là chúng tôi đã chọn các con số ban đầu.

Một giới hạn trong các bảng này thuộc về một phòng thí nghiệm và một ngày. Nó không hứa gì cho nơi khác, ngày khác.

## Giá trị trong ảnh và ánh sáng {#sec:a3-table-picture}

Một tệp ảnh dùng không gian màu thông thường ghi cho mỗi điểm một con số từ 0 đến 255. Bảng được tính từ công thức của không gian màu này, @eq:ins-share [@wikipediasrgb2026].

| Phần ánh sáng | 1 % | 5 % | 1/8 | 1/4 | 1/2 | 3/4 | 1 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Giá trị trong tệp | 25 | 63 | 99 | 137 | 188 | 225 | 255 |

Điện thoại làm nhiều hơn công thức này, vì nó muốn cho bạn một bức ảnh đẹp. Vì thế hãy đo đường cong của chính bạn với @lab:ins-stripes trước khi dùng một trong những con số ở đây.

## Thang đo của cái hộp {#sec:a3-table-box}

Dành cho cái hộp của Chương 4, với 500 khe trong một milimét và 300 mm từ tấm phim đến thang đo. Tính từ @eq:grt-scale.

| Ánh sáng | Bước sóng, nm | Chỗ $x$, mm | Một milimét ứng với, nm |
| --- | --: | --: | --: |
| thuỷ ngân, xanh lam | 435,83 | 67,0 | 6,2 |
| thuỷ ngân, xanh lục | 546,07 | 85,2 | 5,9 |
| thuỷ ngân, vàng | 576,96 | 90,4 | 5,9 |
| thuỷ ngân, vàng | 579,07 | 90,8 | 5,8 |
| natri, vàng | 589,3 | 92,5 | 5,8 |

Ở 546 nm, một khe 0,5 mm cho một dải rộng 3,0 nm đi qua, còn một khe 0,2 mm cho một dải 1,2 nm. Ba sai số của thang đo là 3,0 nm cho nửa milimét ở vị trí, 3,4 nm cho 2 mm ở chiều dài và 5,5 nm cho 1 phần trăm ở tấm phim. Cộng lại, chúng cho 7,1 nm (@sec:grt-own-error).

## Những vạch do thiên nhiên đặt sẵn {#sec:a3-table-lines}

Bước sóng trong không khí. Bạn cần chúng để thử một thang đo. Các vạch của thuỷ ngân có trong bảng của @lab:grt-four-mercury-lines [@barreto2019], và các vạch của natri có trong cơ sở dữ liệu của viện tiêu chuẩn Hoa Kỳ [@kramida2024].

| Nguyên tố | Các vạch, nm |
| --- | --- |
| thuỷ ngân | 435,833; 546,074; 576,960; 579,066 |
| natri | 588,995; 589,592 |

Không trang nào của cuốn sách này bảo bạn dùng một ngọn đèn có thuỷ ngân. Các vạch lấy từ một tệp mở.

## Kim loại trong nước, đo bằng plasma {#sec:a3-table-plasma}

Lấy từ Phương pháp 200.7 của cơ quan bảo vệ môi trường Hoa Kỳ [@epametals2001]. Giới hạn là con số mà các tác giả của phương pháp tìm được với máy của họ. Các giá trị hướng dẫn là về mùi vị và màu, không phải về sức khoẻ [@epasecondary2026].

| Kim loại | Vạch, nm | Của | Giới hạn, µg/L | Giá trị hướng dẫn, µg/L |
| --- | --: | --- | --: | --: |
| manganese (mangan) | 257,610 | ion | 1,4 | 50 |
| kẽm | 213,856 | nguyên tử | 1,8 | 5000 |
| đồng | 324,754 | nguyên tử | 5,4 | 1000 |
| sắt | 259,940 | ion | 6,2 | 300 |
| nickel | 231,604 | ion | 15 | |
| natri | 588,995 | nguyên tử | 29 | |
| calcium (canxi) | 315,887 | ion | 30 | |
| magnesium (magie) | 279,079 | ion | 30 | |

## Những nơi nóng {#sec:a3-table-hot}

Lấy từ sách giáo khoa mở của David Harvey [@harveyac21atoms; @harveyac21emission].

| Nơi | Nhiệt độ |
| --- | --- |
| ngọn lửa khí thiên nhiên trong không khí | 1700 đến 1900 °C |
| ngọn lửa acetylene (axetilen) trong không khí | 2100 đến 2400 °C |
| ngọn lửa acetylene trong dinitrogen oxide | 2600 đến 2800 °C |
| lò graphite, bước cuối | 2000 đến 3000 °C |
| plasma argon, 15 đến 20 mm phía trên cuộn dây | 6000 đến 8000 K |

## Những nguyên tử sẵn sàng phát sáng {#sec:a3-table-excited}

Số nguyên tử ở mức trên ứng với một nguyên tử ở mức dưới, tính từ quy tắc Boltzmann (@law:flm-excited-share). Với cả hai vạch, mức trên có số trạng thái gấp ba lần.

| Vạch | 2000 K | 2250 K | 2500 K | 7000 K |
| --- | --: | --: | --: | --: |
| natri, 589,3 nm | $1{,}5 \times 10^{-5}$ | $5{,}8 \times 10^{-5}$ | $1{,}7 \times 10^{-4}$ | 0,092 |
| kẽm, 213,856 nm | $7 \times 10^{-15}$ | $3 \times 10^{-13}$ | $6 \times 10^{-12}$ | $2 \times 10^{-4}$ |

## Bốn dung dịch chuẩn trên một cột {#sec:a3-table-furan}

Bốn dung dịch của một chất furan, mỗi dung dịch được bơm vào một lần. (Vì sao không ai coi thường một chất như thế thì đọc ở @sec:clm-when.) Chúng tôi đọc các con số từ những tệp mở của một nhóm ở Aachen [@fischer2023]. Số đĩa được tính từ thời gian và bề rộng (@sec:clm-ten).

| Nồng độ, mg/mL | 0,10 | 0,25 | 0,50 | 1,00 |
| --- | --: | --: | --: | --: |
| Thời gian, phút | 4,928 | 4,928 | 4,928 | 4,928 |
| Chiều cao | 117 340 | 290 731 | 602 133 | 1 314 180 |
| Bề rộng ở nửa chiều cao, phút | 0,0907 | 0,0909 | 0,0893 | 0,0839 |
| Diện tích | 11 700 | 29 176 | 59 524 | 124 375 |
| Số đĩa | 16 350 | 16 280 | 16 870 | 19 110 |

## Quinine trong nước tonic {#sec:a3-table-quinine}

Năm nhóm sinh viên đã đo hai loại đồ uống, A và B, bằng ánh huỳnh quang của chúng. Các con số tính bằng mg/L [@harcher2025].

| Nhóm | 1 | 2 | 3 | 4 | 5 | Trung bình |
| --- | --: | --: | --: | --: | --: | --: |
| A | 61,76 | 60,23 | 64,67 | 68,78 | 67,57 | 64,6 |
| B | 60,48 | 65,52 | 63,19 | 66,09 | 67,21 | 64,5 |

Một câu trả lời của một nhóm có độ phân tán 3,2 mg/L (@sec:vad-how-far). Bảng này nói trong một loại đồ uống có gì. Nó không khuyên người bệnh điều gì.

## Caffeine trong máy đo phổ khối lượng {#sec:a3-table-caffeine}

Ba bản ghi mở của một phòng thí nghiệm [@eawagcaffeine]. Pic cao nhất của mỗi bản ghi có chiều cao 999.

| Năng lượng va chạm | Các pic cao nhất, $m/z$ (chiều cao) |
| --- | --- |
| 30 % | 195,0879 (999); 138,0662 (41) |
| 60 % | 138,0662 (999); 195,0877 (443); 110,0712 (110) |
| 90 % | 138,0660 (999); 110,0712 (452); 123,0426 (368); 83,0603 (328); 69,0446 (246) |

Từ 195,0877 đến 138,0662, ion mất 57,0215 u, và đó là $\ce{C2H3NO}$. Từ đó đến 110,0712, nó mất 27,9950 u, và đó là CO.

## Khoảng trống và những chuyến bay {#sec:a3-table-flight}

Một mô hình, do tính toán. Quãng đường trung bình giữa hai va chạm được tính cho một đích rộng 0,50 nm² ở nhiệt độ phòng, từ @eq:msp-mean-way.

| Áp suất, Pa | $10^5$, không khí | 100 | 0,1 | $10^{-3}$ |
| --- | --: | --: | --: | --: |
| Quãng đường trung bình | 58 nm | 58 µm | 5,8 cm | 5,8 m |

Một ống dài 1 m, sau cú đẩy 20 000 V: ion có $m/z$ 195,0877 cần 7,110 µs, và ion có 196,0910 cần 7,128 µs. Bốn thanh, cách chỗ giữa 4,0 mm, với 1,5 triệu dao động trong một giây: ion có 195,0877 đi qua ở 507 V của điện áp dao động. Đỉnh của vùng mà ion đi lọt nằm ở $a = 0{,}237$ và $q = 0{,}706$.

## Số vôn của một điện cực {#sec:a3-table-volts}

Điện áp thay đổi bao nhiêu khi hoạt độ tăng mười lần, tính từ $RT \ln 10/(zF)$ (@law:sen-slope).

| Nhiệt độ, °C | 5 | 10 | 20 | 25 | 37 |
| --- | --: | --: | --: | --: | --: |
| Một điện tích, mV | 55,19 | 56,18 | 58,17 | 59,16 | 61,54 |
| Hai điện tích, mV | 27,60 | 28,09 | 29,08 | 29,58 | 30,77 |

Ở 25 °C, sai 1 mV là sai 4,0 phần trăm với ion có một điện tích, và 8,1 phần trăm với ion có hai điện tích.

## Vì sao mẫu trắng khác 0 {#sec:a3-table-blank}

Đây là bảng cho câu hỏi của tập này. Khi không có chất cần đo, máy vẫn in ra một con số, vì có thứ khác cho tín hiệu.

| Máy | Thứ gì cho tín hiệu khi không có chất cần đo | Phép thử cho thấy điều đó |
| --- | --- | --- |
| máy đo phổ | cái cốc, nước, ánh sáng đi sai đường | một mẫu trắng trong cùng cái cốc, và một cái cốc không cho gì lọt qua |
| huỳnh quang | dung môi tán xạ ánh sáng, và có chất khác phát sáng | một mẫu trắng, và một màu kích thích thứ hai |
| ngọn lửa và plasma | vạch của một nguyên tố khác ở cùng chỗ, ánh sáng của chính ngọn lửa | một vạch thứ hai của nguyên tố |
| hồng ngoại | hơi nước và carbon dioxide của không khí | một bản ghi của chùm sáng trống |
| giấy và cột | một chất khác đến cùng lúc | một chất lỏng khác hoặc một cột khác |
| máy đo phổ khối lượng | một phân tử khác có cùng khối lượng, hoặc mẫu trước đó | cụm pic đồng vị, một ion mảnh thứ hai, một mẫu trắng sau một mẫu đậm |
| điện cực | một ion khác | một dung dịch có ion kia mà không có ion cần đo |
| con đường đến máy | chai lọ, nước, không khí và bàn tay | một mẫu trắng đi hết con đường |

## Thẻ cho ba phong bì {#sec:a3-table-cards}

@fig:a3-instruments-to-print có mười bốn tấm thẻ của @lab:pik-three-cases. Hãy sao chụp trang này, hoặc in nó ra, rồi cắt các tấm thẻ. Trẻ nhỏ không đến gần cái kéo, và khi trẻ lớn hơn cắt thì có người lớn ngồi bên cạnh.

::: figure fig:a3-instruments-to-print {fig=a3-00-instruments-to-print width=1}
Mười bốn cái máy trên các tấm thẻ. Mỗi thẻ ghi một lượt đo cho biết gì và tốn bao nhiêu. Mọi điểm và số phút là một mô hình.
:::
