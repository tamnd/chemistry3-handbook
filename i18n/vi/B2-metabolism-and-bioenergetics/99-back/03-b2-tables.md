---
title: Các bảng
source: content/B2-metabolism-and-bioenergetics/99-back/03-b2-tables.md
source_hash: b766b3d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số mà tập này dùng để tính. Nhiều con số đã làm tròn, và con số lấy từ tế bào thì ứng với một loại tế bào vào một ngày. Con số nào có chữ "khoảng" thì có thể lệch gấp đôi.

## Cả tấm bản đồ {#sec:b2-whole-map}

Mỗi chương đã vẽ một hai con phố. Ở đây chúng đứng chung với nhau. Hãy lấy tay che bản đồ rồi tự vẽ lại. Các tên trên đó là đủ, và không ai hỏi bạn tên các enzyme.

::: figure fig:b2-whole-map {fig=b2-00-whole-map width=1}
Mọi con phố của tập này. Con số trên một con phố là chương đi qua nó. Màu đen là carbon, xanh lam là electron, cam là proton cùng số ATP mà chúng trả tiền, và xanh ngọc là nitơ. Không tế bào nào có cả tấm bản đồ này.
:::

## Những gì không đổi {#sec:b2-table-constants}

| Cái gì | Giá trị | Gặp ở đâu |
| :------------------------------------- | :-------------------------- | :-------------- |
| $RT$ | 2,479 kJ/mol ở 25 °C, 2,579 ở 37 °C | @sec:fre-distance |
| một thừa số mười trong $Q$ | 5,71 kJ/mol ở 25 °C, 5,94 ở 37 °C | @sec:fre-ten-times |
| $F$ | 96,485 kJ/mol cho một vôn và một electron | @sec:nad-worth-of-a-step |
| một đơn vị pH đổi ra điện áp | 59,2 mV ở 25 °C, 61,5 ở 37 °C | @sec:mtc-one-axis |
| một mol khí | 24,8 L ở 25 °C và 1 bar | @sec:nut-four-units |
| một mol photon | 119 630 kJ/mol, chia cho bước sóng tính bằng nm | @sec:psn-price |

## Nhiên liệu {#sec:b2-table-fuels}

| Cái gì | Giá trị | Gặp ở đâu |
| :------------------------------------- | :-------------------------- | :-------------- |
| glucose, nhiệt cháy | 2805 kJ/mol, 15,6 kJ/g | @sec:nut-mole-to-gram |
| glucose, năng lượng Gibbs khi cháy | 2883 kJ/mol | @sec:mtc-why-38 |
| palmitic acid, nhiệt cháy | 9978 kJ/mol, 38,9 kJ/g | @sec:nut-mole-to-gram |
| các hệ số của nhãn thực phẩm | chất béo 37, carbohydrate 17, protein 17 kJ/g | @sec:nut-three-factors |
| nhiệt ứng với một mol O₂ | glucose 468, palmitic acid 434, protein khoảng 460 kJ | @sec:nut-oxygen-counts |
| CO₂ thải ra trên O₂ dùng đi | glucose 1,00, chất béo khoảng 0,70, protein khoảng 0,8 | @sec:nut-ratio |
| ATP của một palmitic acid | 106, với 2,5 và 1,5 cho một khay | @sec:ket-seven-cuts |
| một ngày của người làm ví dụ | 10 MJ, tức là 116 W; 21,7 mol O₂ | @sec:nut-hundred-watts |

## ATP và giá của nó {#sec:b2-table-atp}

Mọi năng lượng Gibbs đều ứng với ATP + H₂O → ADP + phosphate, tính bằng kJ/mol.

| Cái gì | Giá trị | Gặp ở đâu |
| :------------------------------------- | :-------------------------- | :-------------- |
| con số của bảng, $\Delta G^{\circ\prime}$ | −30,5 | @sec:adp-where-rest |
| *E. coli* sống bằng glucose | −48 | @sec:adp-three-cells |
| hồng cầu | −55 | @sec:adp-three-cells |
| bên trong ti thể | khoảng −40 | @sec:mtc-is-it-enough |
| phosphocreatine + ADP, hằng số cân bằng | 166 ở pH 7 | @sec:adp-second-store |
| urea, một phân tử | 4 liên kết phosphate | @sec:ure-four-bonds |
| hai lactate thành một glucose | 6 ATP và GTP, và 2 trở lại trên đường đi xuống | @sec:bdy-cori |
| một triose mới trong lá | 9 ATP và 6 NADPH, cho 3 CO₂ | @sec:psn-five-threes |

## Mười bước {#sec:b2-table-ten-steps}

$\Delta G^{\circ\prime}$ ứng với 25 °C và pH 7, còn $\Delta G$ được tính cho một hồng cầu [@wikipediaglycolysis2026]. Cả hai là cho một lượt của bước, theo kJ/mol. Các bước 6 đến 10 chạy hai lần cho một glucose. Ba bước có cú rơi lớn trong tế bào, và đó là các cổng (@sec:gly-three-gates). Một dấu cộng nhỏ ở cột cuối không phải là đường lên dốc thật. Đó là độ không đảm bảo của các lượng chất (@sec:gly-cannot-be-right).

| Bước | Chuyện gì xảy ra | $\Delta G^{\circ\prime}$ | $\Delta G$ |
| ---: | :------------------------------------------ | ---------: | ---------: |
| 1 | glucose nhận một phosphate từ ATP | −16,7 | −33,9 |
| 2 | C=O dời từ C1 sang C2 | +1,7 | −2,9 |
| 3 | thêm một phosphate từ ATP | −14,2 | −18,8 |
| 4 | sáu nguyên tử carbon thành ba và ba | +23,9 | −0,3 |
| 5 | nửa này trở thành giống nửa kia | +7,6 | +2,4 |
| 6 | hai electron sang NAD⁺, và phosphate đi vào | +6,3 | −1,3 |
| 7 | ATP đầu tiên được làm ra | −18,9 | +0,1 |
| 8 | phosphate dời sang carbon ở giữa | +4,4 | +0,8 |
| 9 | nước rời đi | +1,8 | +1,1 |
| 10 | ATP thứ hai được làm ra | −31,7 | −23,0 |

## Cái thang của các electron {#sec:b2-table-ladder}

Đây là các thế chuẩn ở pH 7, tính bằng vôn. Một đôi electron rơi từ đầu bảng này xuống cuối bảng, và cứ 0,1 V thì đáng giá 19,3 kJ cho hai mol electron.

| Bên nhận / bên cho | Thế | Gặp ở đâu |
| :------------------------------------- | ----------: | :-------------- |
| acetate / acetaldehyde | −0,58 | @sec:nad-who-takes |
| H⁺ / H₂ | −0,41 | @sec:nad-who-takes |
| NAD⁺ / NADH, và NADP⁺ / NADPH | −0,32 | @sec:nad-worth-of-a-step |
| FAD tự do / FADH₂ | −0,22 | @sec:nad-flavin |
| pyruvate / lactate | −0,19 | @sec:nad-worth-of-a-step |
| oxaloacetate / malate | −0,17 | @sec:cit-uphill |
| fumarate / succinate | +0,03 | @sec:nad-flavin |
| Q / QH₂ | +0,07 | @sec:rsp-place-on-ladder |
| cytochrome *c*, Fe³⁺ / Fe²⁺ | +0,25 | @sec:rsp-place-on-ladder |
| O₂ / nước | +0,82 | @sec:nad-worth-of-a-step |
| P680⁺ / P680 | khoảng +1,3 | @sec:psn-two-lifts |

Từ NADH đến O₂, cú rơi là 1,14 V, tức là 220 kJ/mol. Trong tế bào, tỉ số NAD⁺ trên NADH không phải là một. Trong nước của tế bào nó khoảng 1000, và trong ti thể khoảng 10 (@sec:nad-real-potential).

## Hai bức tường {#sec:b2-table-ledger}

| Cái gì | Giá trị | Gặp ở đâu |
| :------------------------------------- | :-------------------------- | :-------------- |
| H⁺ qua tường cho một NADH | 10 | @sec:rsp-ten |
| H⁺ qua tường cho một QH₂ | 6 | @sec:rsp-ten |
| một mol H⁺ qua tường | khoảng 17,4 kJ | @sec:mtc-one-axis |
| số răng của vành | 8 ở bò, 14 trong lá | @sec:mtc-teeth |
| H⁺ cho một ATP ở cái vành | 2,67 với 8 răng, 4,67 với 14 | @sec:mtc-teeth |
| H⁺ cho một ATP trong nước của tế bào | 3,67 với 8 răng, 4,33 với 10 | @sec:mtc-is-it-enough |
| ATP cho một NADH | 2,73 ở mức giới hạn, đo được khoảng 2,5 | @sec:mtc-tray |
| ATP cho một QH₂ | 1,64 ở mức giới hạn, đo được khoảng 1,5 | @sec:mtc-tray |
| ATP cho một glucose | 34,5 hoặc 32,4 ở mức giới hạn, khoảng 30 trong tế bào | @sec:mtc-ledger |
| photon cho một O₂ | ít nhất 8 | @sec:psn-two-lifts |

## Một cơ thể trên một trang {#sec:b2-table-body}

Các con số này là của ví dụ trong Chương 14, một người không có thật. Bạn không tìm thấy mình trong đó.

| Cái gì | Giá trị | Gặp ở đâu |
| :------------------------------------- | :-------------------------- | :-------------- |
| glucose trong máu | khoảng 25 mmol, tức là 4,5 g | @sec:bdy-level |
| glucose mà não lấy | khoảng 5 g trong một giờ | @sec:bdy-level |
| glycogen trong gan và trong cơ | khoảng 100 g và 400 g, cộng lại 8,8 MJ | @sec:bdy-stores |
| chất béo | 12 kg, tức là 444 MJ | @sec:bdy-stores |

## Người ta tìm ra khi nào {#sec:b2-time-line}

| Năm | Người ta tìm ra điều gì | Chương |
| :----------- | :------------------------------------------------------------ | :------ |
| trước 1650 | cây liễu của van Helmont nặng thêm 164 pound, và đất của nó mất hai ounce | 12 |
| 1779 | Ingenhousz thấy rằng cây cần ánh sáng để làm không khí tốt lên | 12 |
| 1857 | Pasteur thấy rằng nấm men có không khí thì lên men ít hơn | 6 |
| 1884 | MacMunn mô tả các vạch tối của cytochrome | 10 |
| 1903 | Atwater và Benedict đếm nhiệt và khí của người trong một căn phòng kín | 1 |
| 1904 | Knoop thấy rằng acid béo bị cắt theo từng cặp | 8 |
| 1906 | Harden và Young đun sôi dịch ép nấm men, và một thứ trong đó vẫn giúp được: NAD⁺ | 4 |
| 1925 | Keilin tìm lại được các vạch và đặt tên cho cytochrome | 10 |
| 1927 | hai nhóm tìm ra phosphocreatine | 3 |
| 1932 | Krebs và Henseleit công bố cái vòng đầu tiên, vòng của urea | 9 |
| 1937 | Krebs đề xuất cái vòng của citric acid | 7 |
| 1941 | Ruben, Randall, Kamen và Hyde đánh dấu oxygen của nước | 12 |
| 1948 | Ogston thấy một enzyme phân biệt hai đầu giống nhau bằng cách nào | 7 |
| khoảng 1950 | Calvin, Benson và Bassham đi theo CO₂ được đánh dấu trong tảo | 12 |
| 1961 | Mitchell nói rằng giữa chuỗi và ATP không có phân tử nào | 11 |
| 1966 | các bọng màu lục làm ra ATP trong bóng tối sau khi ở trong bồn acid | 11 |
| khoảng 1970 | hai nhóm thấy rằng các quyền kiểm soát của một con đường cộng lại bằng một | 13 |
| 1997 | một nhóm ở Nhật Bản làm cho cái trục đang quay nhìn thấy được | 11 |
