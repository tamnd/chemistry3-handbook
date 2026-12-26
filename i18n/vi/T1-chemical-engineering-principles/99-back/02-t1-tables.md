---
title: Các bảng
source: content/T1-chemical-engineering-principles/99-back/02-t1-tables.md
source_hash: 21cb8376
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số trở lại trong nhiều chương. Mỗi bảng ghi nguồn của nó và chỗ giải thích nó. Nếu một cuốn sách khác cho bạn một con số khác, trước hết hãy xem đơn vị của nó, rồi xem mốc 0 của nó nằm ở đâu.

## A. Nước và hơi nước {#sec:t1-table-steam}

Nước ở ranh giới giữa chất lỏng và hơi (@sec:enf-steam-table). Enthalpy $h$ và nhiệt ẩn tính bằng kJ/kg, và nước lỏng ở 0 °C có giá trị gần bằng 0. Chương trình của chúng tôi tính các con số này bằng công thức của [@iapws2012].

| $T$, °C | Áp suất của hơi nước, kPa | $h$ của nước lỏng | Nhiệt ẩn | $h$ của hơi nước |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 1,7 | 63,0 | 2465,4 | 2528,4 |
| 20 | 2,3 | 83,9 | 2453,5 | 2537,5 |
| 40 | 7,4 | 167,5 | 2406,0 | 2573,5 |
| 60 | 19,9 | 251,2 | 2357,7 | 2608,8 |
| 80 | 47,4 | 334,9 | 2308,1 | 2643,0 |
| 100 | 101,4 | 419,1 | 2256,5 | 2675,6 |
| 120 | 198,7 | 503,8 | 2202,1 | 2705,9 |
| 150 | 476,1 | 632,3 | 2113,7 | 2745,9 |
| 180 | 1003 | 763,2 | 2014,0 | 2777,2 |

Dưới 100 °C, một phép cân bằng cần áp suất hơi theo những bước nhỏ hơn (@sec:vap-pressure-table). Bảng này lấy từ cùng các công thức ấy.

| Nhiệt độ, °C | $p^*$, kPa | Nhiệt độ, °C | $p^*$, kPa |
| ---: | ---: | ---: | ---: |
| 0 | 0,61 | 40 | 7,38 |
| 5 | 0,87 | 50 | 12,35 |
| 10 | 1,23 | 60 | 19,95 |
| 15 | 1,71 | 70 | 31,20 |
| 20 | 2,34 | 80 | 47,41 |
| 25 | 3,17 | 90 | 70,18 |
| 30 | 4,25 | 100 | 101,4 |
| 35 | 5,63 | 120 | 198,7 |

## B. Không khí khô {#sec:t1-table-air}

Một mol không khí khô nặng 28,97 g. Các phần theo số mol lấy từ [@nasaearthfacts2026], và @sec:ucf-change-a-table đổi chúng ra phần theo khối lượng. Không khí ẩm có thêm nước, nên hãy xem @sec:t1-table-steam để biết nó chứa được nhiều nhất bao nhiêu.

| Khí | Trong 100 mol, mol | Khối lượng mol, g/mol | Khối lượng, g | Phần theo khối lượng, % |
| --- | ---: | ---: | ---: | ---: |
| \ce{N2} | 78,08 | 28,014 | 2187,3 | 75,5 |
| \ce{O2} | 20,95 | 31,998 | 670,4 | 23,1 |
| \ce{Ar} | 0,93 | 39,95 | 37,2 | 1,3 |
| \ce{CO2} | 0,04 | 44,009 | 1,8 | 0,1 |
| *tổng* | 100,00 | | 2896,6 | 100,0 |

## C. Nhiệt của phản ứng và của khí nóng {#sec:t1-table-heats}

Nhiệt tạo thành ở 25 °C, từ [@linstrom2026]. Các nguyên tố ở dạng thường gặp có giá trị bằng 0 (@sec:enr-sea-level).

| Chất | $\ce{CH4}$ | $\ce{CO2}$ | $\ce{H2O}$, khí | $\ce{NH3}$ |
| ------------------ | ---: | ---: | ---: | ---: |
| kJ/mol | −74,87 | −393,52 | −241,83 | −45,90 |

Tiếp theo là nhiệt cần để làm nóng một mol khí, tính từ [@nistheats2026].

| Làm nóng một mol từ 25 °C, kJ | 100 °C | 150 °C | 200 °C | 500 °C | 1000 °C | 1500 °C | 2000 °C |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| carbon dioxide | 2,91 | 4,97 | 7,12 | 21,4 | 48,6 | 77,8 | 108,0 |
| nước, thể hơi | 2,53 | 4,25 | 5,98 | 17,0 | 37,7 | 61,4 | 87,0 |
| oxygen | 2,22 | 3,73 | 5,25 | 14,9 | 32,4 | 50,7 | 69,6 |
| nitơ | 2,19 | 3,65 | 5,12 | 14,2 | 30,6 | 48,0 | 66,0 |

## D. Khí thực và khí hoá lỏng {#sec:t1-table-gases}

Hệ số $Z$ ở 25 °C nói một chất khí lệch khỏi $pV = nRT$ bao xa [@nistgasesz2026] (@sec:vap-meet-z).

| Áp suất toàn phần, bar | Methane | Nitơ | Hydrogen |
| ---: | ---: | ---: | ---: |
| 1 | 0,998 | 1,000 | 1,001 |
| 10 | 0,983 | 0,998 | 1,006 |
| 50 | 0,918 | 0,996 | 1,030 |
| 100 | 0,852 | 1,004 | 1,060 |
| 200 | 0,824 | 1,056 | 1,123 |
| 300 | 0,913 | 1,142 | 1,188 |

Áp suất hơi của các chất trong bình gas cắm trại lấy từ [@nistvapour2026] (@sec:fls-who-leaves).

| Nhiệt độ, °C | $p^*$ của propane, bar | $p^*$ của isobutane, bar | $p^*$ của butane, bar |
| ---: | ---: | ---: | ---: |
| −20 | 2,45 | 0,725 | 0,452 |
| −10 | 3,45 | 1,08 | 0,696 |
| 0 | 4,74 | 1,57 | 1,03 |
| 10 | 6,37 | 2,21 | 1,48 |
| 20 | 8,36 | 3,02 | 2,08 |
| 30 | 10,8 | 4,05 | 2,83 |
| 40 | 13,7 | 5,31 | 3,78 |

## E. Vòng ammonia {#sec:t1-table-loop}

Một mô hình cho mỗi 100 mol khí mới có 1 phần trăm argon. Trong mỗi lượt, một phần cố định của khí phản ứng, và bảng cho thấy độ lớn của dòng xả làm thay đổi điều gì (@sec:rec-six-plants).

| Argon trong dòng xả, % | Dòng xả, mol | Ammonia, mol | Dòng tuần hoàn, mol | Nhà máy dùng được, % | Argon trước lò phản ứng, % |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 50 | 25,0 | 154 | 50,5 | 1,6 |
| 5 | 20 | 40,0 | 317 | 80,8 | 4,0 |
| 10 | 10 | 45,0 | 390 | 90,9 | 8,2 |
| 15 | 6,67 | 46,7 | 433 | 94,3 | 12,4 |
| 20 | 5,0 | 47,5 | 470 | 96,0 | 16,7 |
| 25 | 4,0 | 48,0 | 508 | 97,0 | 21,1 |

## F. Không khí cho một ngọn lửa {#sec:t1-table-flue}

Methane cháy hết với không khí khô. Từ lượng oxygen trong khí khô của ống khói, bạn tìm ra phần không khí đã dư (@sec:rxb-backwards).

| Oxygen trong khí khô, % | 0 | 2 | 3 | 4 | 6 | 8 |
| ------------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| không khí dư, % | 0 | 9,4 | 14,9 | 21,1 | 35,8 | 55,1 |

## G. Si-rô {#sec:t1-table-syrup}

Nồi cô đặc của nhà máy đường, trong một giờ. Các con số là của mô hình của chúng tôi (@sec:mbl-syrup, @sec:enf-evaporator).

| Dòng | Khối lượng, kg | Đường, % | Nhiệt độ, °C |
| ------------------ | ---: | ---: | ---: |
| nước mía vào | 1000 | 15,0 | 80 |
| si-rô ra | 230,8 | 65,0 | 100 |
| hơi nước ra | 769,2 | 0 | 100 |

Nước mía cần 3,8 kJ cho mỗi kilôgam và mỗi kelvin.
