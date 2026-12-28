---
title: Bốn mẫu chưa biết
source: content/Q2-computational-chemistry/10-spectra-from-a-file/08-four-unknowns.md
source_hash: "176510f4"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số đo được lấy từ những đường cong đã công bố, còn các con số tính được lấy từ một bảng công khai. Chưa ai làm hết bài này cho cuốn sách.

## Câu hỏi

Bốn đường cong không có tên. Một máy tính cho bạn tám hàng vạch, mỗi hàng có tên một phân tử. Ai là ai? Một trong bốn mẫu *không* thuộc về hàng nào trong tám hàng. Bạn có nhận ra điều đó không, hay bạn sẽ cho nó cái tên của hàng khá nhất? Trước hết hãy viết ra một phỏng đoán: bạn sẽ nêu được tên của bao nhiêu mẫu mà không ngờ vực?

::: lab lab:irn-four-unknowns (Bốn mẫu chưa biết) {kind=data data=Q2/frozen-films}

Bạn cần trang này, một cây bút chì và một giờ. Bạn có thể dừng sau Phần 2.

**Các đồ thị đo được.** Mỗi đồ thị đến từ một màng mỏng đông lạnh. Với mỗi đồ thị, bảng cho các dải chính, gồm vị trí và chiều cao. Dải cao nhất của một đồ thị có chiều cao 100. Chính các đồ thị ấy ở @fig:irn-lab-unknowns.

| màng | các dải: vị trí tính bằng cm⁻¹ (chiều cao) |
| :-: | --- |
| P | 3260 rộng (82), 2952 (35), 2828 (42), 1460 (16), 1128 (8), 1028 (100) |
| Q | 2976 (42), 1828 (3), 1644 (49), 1452 (50), 1372 (13), 1044 (10), 992 (43), 908 (100) |
| R | 3400 (1), 3004 (7), 1712 (100), 1420 (18), 1364 (51), 1228 (38), 1096 (10) |
| S | 3024 rất rộng (42), 1728 và 1712 (100), 1408 (31), 1364 (19), 1268 và 1248 (49), 1052 (12), 1016 (19), 928 (10) |

**Các hàng có tên.** B3LYP/6-31G*, một phân tử trong khoảng không, *trước* khi nhân với bất cứ hệ số nào, do người khác tính [@cccbdbwaves2022]. Mỗi hàng có vạch mạnh nhất ở trên 2700 cm⁻¹, rồi đến nhiều nhất bốn vạch trong số các vạch mạnh nhất từ 700 đến 2700. Cường độ ở trong ngoặc, tính bằng km/mol.

| phân tử | các vạch, cm⁻¹ (cường độ) |
| ------------------ | ---------------------------------------------------------------- |
| acetaldehyde | 2899 (138), 1841 (156), 1490 (17), 1403 (18), 1137 (25) |
| acetone | 3108 (24), 1824 (152), 1499 (23), 1413 (53), 1245 (79) |
| dimethyl ether | 3022 (160), 1528 (14), 1215 (107), 1136 (38), 958 (35) |
| ethane | 3123 (148), 1538 (15), 833 (9) |
| ethanol, dạng anti | 3007 (77), 1481 (16), 1292 (86), 1124 (23), 1043 (56) |
| formaldehyde | 2967 (165), 1851 (99), 1563 (6), 1280 (13), 1199 (1) |
| methanol | 3041 (86), 1541 (4), 1511 (7), 1400 (28), 1067 (120) |
| propene | 3144 (38), 1738 (10), 1524 (10), 1035 (10), 936 (39) |

(Trong phần này, ethane chỉ có hai vạch với cường độ ít nhất là 1. Mỗi vạch thuộc về một cặp chuyển động.)

**Phần 1. Chuẩn bị.**

1. Nhân các vạch dưới 2700 với 0,960, rồi làm tròn thành số nguyên.
2. Trong một màng, các hàng xóm có thể làm thay đổi điều gì, và thay đổi bao nhiêu? Hãy ghi ra bạn cho phép 40 cm⁻¹ với những vạch nào, và cho phép hàng trăm với những vạch nào.

**Phần 2. Đặt tên.**

3. Với mỗi màng, hãy tìm những hàng có một vạch mạnh gần dải cao nhất của màng ở dưới 2000 cm⁻¹.
4. Kiểm tra hai dải tiếp theo. Nêu một cái tên, hoặc viết "không có hàng nào".
5. Cho mỗi cái tên một điểm: 3 là chắc chắn, 2 là có vẻ đúng, 1 là đoán.

**Phần 3. Đánh giá.**

6. Dải nào của các màng không có vạch tương ứng trong hàng của chính nó, và vạch nào của một hàng không có dải trong màng? Hãy tìm một lí do cho từng trường hợp.
7. Với màng không có tên: phân tử ấy phải có những phần nào? Hãy dùng dải rộng và dải cao nhất.

:::

::: figure fig:irn-lab-unknowns {fig=q2-10-lab-four-unknowns width=1}
Bốn màng. Số liệu của Cosmic Ice Laboratory thuộc NASA [@hudsongerakines2019; @hudson2018acetone; @luna2018].
:::

## Chúng tôi đã tìm thấy gì {#sec:irn-lab-found}

Hãy cho xong các điểm của mình trước khi đọc tiếp.

*Màng P là methanol.* Trong phần của ta, vạch mạnh nhất của hàng này đứng ở 1024 sau khi nhân hệ số, và dải cao nhất đứng ở 1028. Vạch ở 1451 có dải ở 1460. Ethanol có một vạch mạnh ở 1001, nhưng vạch mạnh nhất của nó đứng ở 1240, nơi màng không có gì.

*Màng Q là propene.* Sau khi nhân hệ số, bốn vạch đứng ở 1668, 1463, 994 và 899. Các dải ở 1644, 1452, 992 và 908, và dải cao nhất ứng với vạch mạnh nhất. Không hàng nào khác có một vạch gần 1644.

*Màng R là acetone.* Sau khi nhân hệ số, bốn vạch đứng ở 1751, 1439, 1356 và 1195, còn các dải ở 1712, 1420, 1364 và 1228. Độ lệch ở C=O là 39 cm⁻¹ và ở 1228 là 33, nên đây không phải là một phép khớp sít sao. Acetaldehyde cũng có một vạch C=O mạnh, ở 1767. Nhưng nó không có gì gần 1228, nơi màng có một dải cao.

*Màng S không thuộc hàng nào.* Nó có một dải cao gần 1712, y như acetone. Vì vậy một con mắt vội vàng gọi nó là acetone, và gọi cả màng R như thế. Nhưng màng acetone có các dải tiếp theo ở 1364 và 1228, và không có gì rộng quanh 3000. Màng S có một cái gò từ 2500 đến 3300, và cái gò ấy cần một liên kết O-H bám vào một hàng xóm. Một liên kết C=O và một liên kết O-H như thế trong cùng một phân tử: không phân tử nào trong tám phân tử có cả hai. Màng ấy là acetic acid.

*Những dải không có vạch tương ứng.* Ở màng R, dải yếu tại 3400 là dải hoạ âm của C=O (@xp:irn-bands-without-a-line). Ở màng Q, dải tại 1828 cũng là một dải hoạ âm, của dải cao ở 908. Ở màng P, cả cái gò tại 3260 là một liên kết O-H trong đám đông. Một phân tử đứng riêng có dải này ở 3681 [@shimanouchi1972].

*Một vạch không có dải.* Hàng của methanol có một vạch cường độ vừa ở 1344 sau khi nhân hệ số. Danh sách của màng P không có dải nào ở đó. Trong pha khí có một dải ở 1345, và một bảng đặt cho nó cái tên uốn O-H (@sec:nmd-how-sure). Vậy nó thuộc về chính cái nhóm có kéo giãn đã mất hút trong cái gò. Đám đông làm gì với kéo giãn O-H thì cũng làm thế với uốn O-H: dải dời đi và rộng ra.

**Kết quả này loại bỏ điều gì.** "Các vạch tính được là vô dụng, vì chúng chẳng bao giờ nằm trên các dải." Ba màng đã có tên, mà không cần một đường cong quy chiếu nào.

**Kết quả này không nói điều gì.** Nó không nói rằng ba cái tên là chắc chắn. Một phân tử khác, không có trong tám phân tử này, có thể có cùng những dải cao ấy. Và phép tính không tự nó tìm ra màng S. Ta tìm ra nó vì có một dải *còn thừa*.
