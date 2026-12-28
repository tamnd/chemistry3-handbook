---
title: Các bảng
source: content/T2-transport-phenomena-and-unit-operations/99-back/02-t2-tables.md
source_hash: 62e7471e
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số trở lại trong nhiều chương. Mỗi bảng ghi nguồn của nó và chỗ giải thích nó. Nếu một cuốn sách khác cho bạn một con số khác, trước hết hãy xem đơn vị, rồi xem nhiệt độ của con số ấy.

## A. Nước, không khí và si-rô {#sec:t2-table-fluids}

Nước, không khí và một loại si-rô có 60 phần trăm đường, ở 20 °C và 1 bar. Chương nào cũng tính với những con số đã làm tròn này. Phần ghi chú của Chương 2 và Chương 3 nói chúng từ đâu ra. @sec:cnv-races giải thích $\mathrm{Pr}$.

| Chất | Khối lượng riêng, kg/m³ | $\eta$, mPa s | $c_p$, kJ/(kg K) | $\lambda$, W/(m K) | $\mathrm{Pr}$ |
| ---------------- | ---: | ---: | ---: | ---: | ---: |
| nước | 998 | 1,00 | 4,18 | 0,60 | 7,0 |
| không khí | 1,20 | 0,018 | 1,006 | 0,026 | 0,71 |
| si-rô | 1286 | 58,5 | | | |

Chất lỏng ấm lên thì độ nhớt giảm (@sec:vsc-warm). Các con số tính bằng mPa s, của nước lấy từ [@iapws2011] và của si-rô lấy từ [@nbs440]. Một bộ số cũ hơn của chính phòng thí nghiệm ấy cho si-rô 56,5 ở 20 °C, và con số 58,5 ở trên nằm giữa 56,5 và 58,9.

| Nhiệt độ, °C | 0 | 10 | 20 | 30 | 40 |
| ------------------------ | ---: | ---: | ---: | ---: | ---: |
| nước | 1,79 | 1,31 | 1,00 | 0,80 | 0,65 |
| si-rô, 60 phần trăm đường | 237 | 112 | 58,9 | 34,1 | 21,2 |

## B. Các thứ dẫn nhiệt tốt đến đâu {#sec:t2-table-solids}

Độ dẫn nhiệt $\lambda$ (@sec:cdc-conductivity) và hệ số khuếch tán nhiệt $a$ (@def:cdc-thermal-diffusivity), ở gần 20 °C. Số thứ nhất nói bao nhiêu nhiệt đi qua một bức tường, số thứ hai nói bức tường ấm lên nhanh đến đâu. Cả hai đều làm tròn từ các bảng tập hợp [@wikipediathermalconductivities2026; @wikipediathermaldiffusivity2026]. Ô trống nghĩa là sách này không cần đến con số ấy. Hai bảng tập hợp ấy không đo trên cùng những mẫu. Vì vậy ở đây không khí có 19, còn trong Bảng C nó có 21, tính từ các con số của Bảng A.

| Vật liệu | $\lambda$, W/(m K) | $a$, 10⁻⁶ m²/s |
| ------------------------ | ---: | ---: |
| không khí đứng yên | 0,026 | 19 |
| bông khoáng | 0,04 | |
| vải khô | 0,05 | |
| gỗ, ngang thớ | 0,15 | 0,08 |
| nước đứng yên | 0,60 | 0,14 |
| gạch | 0,7 | 0,5 |
| kính cửa sổ | 1,0 | 0,34 |
| thép không gỉ | 16 | 4 |
| nhôm | 235 | 97 |
| đồng | 400 | |

## C. Đồng hồ {#sec:t2-table-clock}

Các phân tử cần bao lâu để đi hết quãng đường $L$ khi không có gì mang chúng đi, tính từ $t_L = L^2/2D$ (@sec:stw-clock). Ở 25 °C, đường trong nước có $D$ = 5,2 × 10⁻¹⁰ m²/s [@bionumbers2026], và hơi nước trong không khí có 2,5 × 10⁻⁵ m²/s [@marreromason1972].

| Quãng đường | Đường trong nước | Hơi nước trong không khí |
| ------------------------ | ---: | ---: |
| 1 µm, một vi khuẩn | 1 ms | 20 ns |
| 10 µm, một tế bào | 0,1 s | 2 µs |
| 0,1 mm, một tờ giấy | 10 s | 0,2 ms |
| 1 mm, một hạt đường | 16 min | 0,02 s |
| 1 cm, một ngón tay | 27 h | 2 s |
| 10 cm, một cái cốc | 111 ngày | 200 s |
| 1 m, một cái bể | 30 năm | 5,6 h |

Chính cái đồng hồ ấy cũng chạy cho nhiệt và cho động lượng. Bạn chỉ việc đặt một số khác vào chỗ của $D$ (@sec:mfx-three-cards). Các con số tính bằng 10⁻⁶ m²/s, ở 20 °C.

| Cái gì lan ra | Con số | Trong không khí | Trong nước |
| ------------------ | ---------------- | ---: | ---: |
| động lượng | $\eta/\rho$ | 15 | 1,0 |
| nhiệt | $a = \lambda/\rho c_p$ | 21 | 0,14 |
| phân tử | $D$ | 24, hơi nước | 0,002, oxygen |

## D. Dòng chảy trong ống {#sec:t2-table-pipe}

| Số Reynolds của ống | Dòng chảy | Dùng gì |
| ------------------------ | -------------------------------- | ---------------------------- |
| dưới khoảng 2100 | chảy tầng | $f = 64/\mathrm{Re}$ |
| 2100 đến 4000 | lúc thế này, lúc thế kia | không có số nào chắc chắn |
| trên khoảng 4000 | chảy rối | đồ thị (@sec:pum-chart) |
| trên 10 000 | chảy rối, dùng cho nhiệt | $\mathrm{Nu} = 0{,}023\,\mathrm{Re}^{0{,}8}\,\mathrm{Pr}^{1/3}$ (@eq:cnv-pipe) |

Hệ số ma sát của ống nhẵn giảm từ từ, còn của ống nhám thì dừng lại ở một giá trị thấp nhất (@sec:pum-rough-wall).

| $\mathrm{Re}$ | 10⁴ | 10⁵ | 10⁶ | 10⁷ |
| ------------------------ | ---: | ---: | ---: | ---: |
| $f$ của ống nhẵn | 0,0309 | 0,0180 | 0,0116 | 0,0081 |

| Thành ống | Độ nhám $k_\mathrm{s}$, mm [@epanet2020] | $f$ thấp nhất trong ống 100 mm |
| ------------------------ | ---: | ---: |
| nhựa, ống kéo | 0,0015 | 0,009 |
| thép | 0,046 | 0,016 |
| sắt mạ kẽm | 0,15 | 0,022 |
| gang | 0,26 | 0,025 |
| bê tông | 0,3 đến 3 | 0,026 đến 0,057 |

## E. Nhiệt đi qua một bức vách {#sec:t2-table-heat}

Một phía cho được bao nhiêu, và cả bức vách cho qua bao nhiêu. Số của không khí trong phòng là số tròn của chúng tôi. Ba giá trị $h$ còn lại lấy từ @sec:cnv-four-values và @sec:cnv-correlation, còn các hệ số truyền nhiệt tổng $U$ lấy từ @sec:hxr-ladder. Đó là những ví dụ. Tốc độ khác thì cho con số khác.

| Một phía | $h$, W/(m² K) |
| ------------------------------------------------ | ---: |
| không khí trong phòng, ở sát tường | 10 |
| không khí trong ống 25 mm, $\mathrm{Re}$ = 20 000 | 58 |
| nước đứng yên, ở sát ống ấm | 570 |
| nước trong chính ống ấy, 0,8 m/s | 2900 |

| Cả hai phía | $U$, W/(m² K) |
| ------------------------------------------------ | ---: |
| không khí và không khí | 8 |
| nước và không khí | 11 |
| nước và nước, chảy chậm | 400 |
| sữa và sữa giữa các tấm mỏng | 5000 |

## F. Cái giá của một ngọn tháp {#sec:t2-table-column}

Đây là cái tháp của sách: nguyên liệu có hai chất bằng nhau, 95 phần trăm ở đỉnh, 5 phần trăm ở đáy, $\alpha$ = 2,5. Mọi con số đều do tính ra (@sec:dst-between).

| Tỉ số hồi lưu $R$, thấp nhất là 1,10 | 1,15 | 1,5 | 2 | 3 | 5 | quay về hết |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: | ---: |
| số bậc | 20,2 | 12,7 | 10,4 | 8,8 | 7,8 | 6,4 |

Tháp đắt chủ yếu vì hai chất khác nhau quá ít. Đòi độ tinh khiết cao thì tốn thêm ít hơn (@sec:dst-close). Nhiệt tính cho một mol nguyên liệu, ở mức gấp rưỡi tỉ số hồi lưu tối thiểu.

| Độ bay hơi tương đối $\alpha$ | 1,05 | 1,2 | 1,5 | 2,5 | 5 |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: |
| số bậc ít nhất | 121 | 32 | 14,5 | 6,4 | 3,7 |
| tỉ số hồi lưu tối thiểu | 36 | 8,9 | 3,5 | 1,10 | 0,35 |
| nhiệt, kJ/mol | 880 | 230 | 100 | 42 | 24 |

## G. Nước giữ một chất khí tốt đến đâu {#sec:t2-table-gases}

Tỉ số $s$ là nồng độ trong nước chia cho nồng độ trong không khí ở sát bên, ở 25 °C và khi đứng yên [@sander2023]. Cột cuối nói bao nhiêu phần của toàn bộ trở lực nằm trong màng nước, tính cho một tháp rửa (@sec:abx-ten-gases-answer).

| Khí | $s$ | Phần của màng nước, phần trăm |
| ------------------------ | ---: | ---: |
| nitơ | 0,016 | 99,99 |
| oxygen | 0,032 | 99,98 |
| carbon dioxide | 0,84 | 99,6 |
| sulfur dioxide | 32 | 86 |
| ammonia | 1460 | 12 |

## H. Công tối thiểu và công thật {#sec:t2-table-work}

Một phép tách cần ít nhất bao nhiêu, và máy dùng bao nhiêu (@sec:mbr-price-beside-least). Con số của nước biển lấy từ [@gude2020], còn của carbon dioxide lấy từ [@lizhang2024]. Cái tháp là mô hình của chính chúng tôi.

| Phép tách | Ít nhất | Máy dùng |
| ------------------------------ | ---: | ------------------------------------ |
| 1 m³ nước ngọt, lấy một nửa lượng nước biển | 1,0 kWh | 3 kWh điện |
| 1 t carbon dioxide từ khí ống khói | 44 kWh | 150 đến 200 kWh điện và 600 đến 620 kWh nhiệt |
| 1 t carbon dioxide từ không khí, bằng tầng hạt | 126 kWh | 218 đến 694 kWh điện và 1400 đến 2780 kWh nhiệt |
| 1 mol hỗn hợp có hai chất bằng nhau, trong một cái tháp | 1,23 kJ | 42 kJ nhiệt |

Nhiệt và điện là hai thứ khác nhau, nên đừng cộng chúng lại.
