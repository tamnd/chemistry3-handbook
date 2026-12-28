---
title: Các bảng
source: content/T4-industrial-chemistry/99-back/03-t4-tables.md
source_hash: ddb1ce59
translator: agent:vi-2026-12
reviewed_by: ""
---

Chín cái bảng mà nhiều chương cùng dùng. Một chương trình tính các Bảng A, B, C, D, G và H từ nhiệt tạo thành và entropy của cùng một bộ số liệu [@wagman1968]. Trong Bảng A, nhiệt và entropy của một phản ứng giữ nguyên. Trong B, D và H có tính thêm nhiệt dung ở 25 °C, còn trong C và G là những nhiệt dung thay đổi theo nhiệt độ, lấy từ các trang của NIST Chemistry WebBook [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026; @linstrom2026]. Trong tất cả các bảng ấy, các khí là khí lí tưởng, và không có chất xúc tác nào, không có đồng hồ nào. Chúng nói một phản ứng *có thể* đi xa đến đâu. Một nhà máy dừng lại sớm hơn.

## A. Chín phản ứng và chỗ chúng đổi chiều {#sec:t4-table-turning}

Ở 25 °C và 1 bar, cho phương trình đúng như được viết, mọi chất ở thể khí. $T_1$ là $\Delta H^\circ/\Delta S^\circ$, nhiệt độ mà ở đó $K = 1$ (@prop:rfm-turning).

| Phản ứng | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $T_1$, K | $T_1$, °C | Chương |
| :--- | --: | --: | --: | --: | --: |
| $\ce{1/2 N2 + 3/2 H2 <=> NH3}$ | −46,1 | −99,4 | 464 | 191 | 4 |
| $\ce{CH4 + H2O <=> CO + 3H2}$ | +206,1 | +214,6 | 960 | 687 | 3 |
| $\ce{CO + H2O <=> CO2 + H2}$ | −41,2 | −42,1 | 979 | 705 | 3 |
| $\ce{2NO + O2 <=> 2NO2}$ | −114,1 | −146,5 | 779 | 506 | 5 |
| $\ce{SO2 + 1/2 O2 <=> SO3}$ | −98,9 | −94,0 | 1052 | 779 | 6 |
| $\ce{C2H6 <=> C2H4 + H2}$ | +136,9 | +120,6 | 1135 | 862 | 9 |
| $\ce{C2H4 <=> C2H2 + H2}$ | +174,5 | +112,1 | 1557 | 1284 | 9 |
| $\ce{CO + 2H2 <=> CH3OH}$ | −90,1 | −219,2 | 411 | 138 | 12 |
| $\ce{CO2 + 3H2 <=> CH3OH + H2O}$ | −49,0 | −177,2 | 276 | 3 | 12 |

Dấu trừ ở cột thứ hai nói rằng phản ứng toả nhiệt, và khi ấy nó đi xa ở *dưới* $T_1$. Với dấu cộng thì nó đi xa ở *trên* nhiệt độ ấy. Ở đây nhiệt và entropy được giữ nguyên. Với những nhiệt dung thay đổi theo nhiệt độ thì mọi chỗ này đều xê dịch. Chúng tôi đã tính ba chỗ: reforming đạt $K = 1$ ở 619 °C, ethane (etan) ở 794 °C, và phản ứng chuyển hoá ở 822 °C.

## B. Ammonia ở cân bằng {#sec:t4-table-ammonia}

Phần trăm số phân tử là ammonia (amoniac), từ một phần nitơ và ba phần hydrogen (hiđro). Áp suất ở bên trái tính bằng atm, còn ở hai cột cuối tính bằng bar.

| °C | 10 atm | 30 atm | 50 atm | 100 atm | 200 bar | 300 bar |
| --: | --: | --: | --: | --: | --: | --: |
| 350 | 7,4 | 17,6 | 24,5 | 35,7 | 47,3 | 54,0 |
| 400 | 3,7 | 9,7 | 14,5 | 23,3 | 34,1 | 41,0 |
| 450 | 1,9 | 5,4 | 8,4 | 14,6 | 23,3 | 29,5 |
| 500 | 1,1 | 3,1 | 5,0 | 9,1 | 15,5 | 20,5 |
| 600 | 0,4 | 1,1 | 1,9 | 3,6 | 6,7 | 9,5 |

Đo được năm 1923, ở 10, 30, 50 và 100 atm [@larson1923]: 3,85; 10,09; 15,11 và 24,91 ở 400 °C; 2,04; 5,80; 9,17 và 16,35 ở 450 °C; 1,20; 3,48; 5,58 và 10,40 ở 500 °C. Ở đâu mô hình cũng hơi thấp, và Chương 4 nói vì sao (@sec:hab-1923-compare).

## C. Khí tổng hợp từ methane và hơi nước {#sec:t4-table-synthesis-gas}

Phần methane (metan) đã phản ứng khi cân bằng. S/C là số phân tử hơi nước cho mỗi nguyên tử carbon. Cột cuối có hằng số của phản ứng chuyển hoá.

| °C | 25 bar, S/C 2 | 25 bar, S/C 3 | 25 bar, S/C 4 | 1 bar, S/C 3 | $K$ của phản ứng chuyển hoá |
| --: | --: | --: | --: | --: | --: |
| 750 | 0,45 | 0,56 | 0,65 | 0,99 | 1,3 |
| 800 | 0,57 | 0,69 | 0,77 | 1,00 | 1,1 |
| 850 | 0,69 | 0,80 | 0,87 | 1,00 | 0,91 |
| 900 | 0,80 | 0,89 | 0,94 | 1,00 | 0,78 |

Trong những cái hộp nguội hơn ở sau lò, phản ứng chuyển hoá đi xa: $K$ là 21,1 ở 350 °C và 236 ở 200 °C.

## D. Sulfur dioxide và không khí {#sec:t4-table-trioxide}

Phần sulfur dioxide (lưu huỳnh đioxit) đã thành trioxide khi cân bằng, ở 1 bar, từ một thứ khí có 10 phần trăm $\ce{SO2}$ và 11 phần trăm oxygen (oxi).

| °C | 400 | 450 | 500 | 550 | 600 | 650 | 700 |
| :--- | --: | --: | --: | --: | --: | --: | --: |
| phần là $\ce{SO3}$ | 0,992 | 0,974 | 0,928 | 0,838 | 0,699 | 0,534 | 0,377 |

## E. Thế giới làm ra gì trong một năm {#sec:t4-table-world}

| Sản phẩm | Triệu tấn | Năm | Nguồn |
| :--- | --: | --: | :--- |
| vôi | 424 | 2023 | [@usgslime2025] |
| sulfuric acid (axit sunfuric) | 260 | 2022 | [@wikipediasulfuricacid2026] |
| ammonia | 240 | 2023 | [@wikipediaammoniaproduction2026] |
| đá phosphate (photphat) | 240 | 2024 | [@usgsphosphate2025] |
| ethene (etilen) | 233,9 | 2025 | [@wikipediaethylene2026] |
| chlorine (clo) | 112 | 2025 | [@wikipediachlorine2026] |
| hydrogen | hơn 100 | 2025 | [@wikipediahydrogenproduction2026] |
| methanol (metanol), lượng đã dùng | 97 | 2024 | [@methanex2024] |
| lưu huỳnh | 85 | 2024 | [@usgssulfur2025] |
| soda | 73 | 2024 | [@usgssodaash2025] |
| potash, đếm dưới dạng $\ce{K2O}$ | 48 | 2024 | [@usgspotash2025] |
| PET | 31 | 2025 | [@wikipediapetplastic2026] |
| phenol, theo quá trình cumene (cumen) | 10,8 | 2022 | [@wikipediacumeneprocess2026] |
| ethanal (anđehit axetic) | 0,44 | 2013 | [@wikipediaacetaldehyde2026] |

Hãy coi các con số này là gần đúng. Một phép đếm khác có 185 triệu tấn ammonia [@schueth2026] và 162 triệu tấn ethene cho năm 2020 [@meng2023]. Hydrogen dùng cho ammonia nằm trong dòng hydrogen, và ammonia dùng cho nitric acid (axit nitric) nằm trong dòng ammonia. Vì vậy đừng ai cộng cả cột lại.

## F. Một tấn {#sec:t4-table-one-tonne}

Bảng này có trang riêng của nó, @sec:t4-boxes.

## G. Ethane trong cái ống nóng {#sec:t4-table-ethane}

Phần ethane đã thành ethene khi cân bằng ở 2 bar, khi không có hơi nước, có nửa mol hoặc một mol hơi nước cho mỗi mol ethane. Cột cuối có hằng số tốc độ ở Chương 9 cho bước đầu tiên của con đường (@sec:crk-clock).

| °C | không hơi nước | 0,5 hơi nước | 1 hơi nước | $k$, 1/s |
| --: | --: | --: | --: | --: |
| 700 | 0,31 | 0,35 | 0,39 | 0,113 |
| 750 | 0,45 | 0,50 | 0,54 | 0,585 |
| 800 | 0,59 | 0,65 | 0,68 | 2,59 |
| 850 | 0,73 | 0,77 | 0,80 | 10,1 |
| 900 | 0,83 | 0,86 | 0,88 | 34,9 |

## H. Methanol theo hai con đường {#sec:t4-table-methanol}

Phần carbon là methanol khi cân bằng, từ $\ce{CO + 2H2}$ và từ $\ce{CO2 + 3H2}$.

| °C | bar | từ CO | từ CO₂ |
| --: | --: | --: | --: |
| 200 | 50 | 0,80 | 0,33 |
| 250 | 50 | 0,52 | 0,21 |
| 250 | 100 | 0,71 | 0,32 |
| 300 | 50 | 0,19 | 0,13 |
| 350 | 300 | 0,49 | 0,32 |

## I. Những nhà máy thật cần gì {#sec:t4-table-plants}

| Sản phẩm | Cái gì | Khoảng hoặc giá trị | Nguồn |
| :--- | :--- | --: | :--- |
| ammonia | năng lượng cho một tấn | 27 đến 36 GJ | [@schueth2026] |
| ammonia, một nhà máy tốt năm 1991 | năng lượng cho một tấn | 28 GJ | [@appl1997] |
| hydrogen từ methane | carbon dioxide (cacbon đioxit) cho một tấn | 6,6 đến 9,3 t | [@wikipediahydrogenproduction2026] |
| hydrogen từ nước | điện cho một tấn | khoảng 50 MWh | xem @sec:rfm-water |
| ethene | carbon dioxide cho một tấn | 1 đến 1,6 t | [@wikipediasteamcracking2026] |
| xút | điện cho một tấn | khoảng 2500 kWh | [@wikipediachloralkali2026] |

Trong các bản tính của chúng tôi, 28 GJ ở dòng thứ hai đều là methane, và khi ấy một tấn ammonia đi cùng 1,54 t carbon dioxide (@sec:hab-energy).
