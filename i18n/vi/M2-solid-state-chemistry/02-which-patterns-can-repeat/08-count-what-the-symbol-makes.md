---
title: "Thực hành với dữ liệu: đếm các nguyên tử"
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/08-count-what-the-symbol-makes.md
source_hash: ab5db6b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu tệp lấy từ ngăn kéo. Mỗi tệp có một kí hiệu và một danh sách ngắn. Bạn hãy nói trong ô mạng có bao nhiêu nguyên tử, rồi đặt ô mạng lên một cái cân bằng giấy.

::: lab lab:rpt-count-the-atoms (Từ danh sách đến ô mạng) {kind=data data=M2/six-records}
**Câu hỏi.** Kí hiệu có làm ra đúng số nguyên tử từ danh sách không? Và trong sáu tệp, tệp nào có ô mạng không đầy?

**Dữ liệu.** Cả sáu đều là các mục của Crystallography Open Database: muối [@cod9003308], rutile [@cod9004141], thạch anh [@cod1526860], sucrose [@cod3500015], aspirin [@cod2104857] và một oxide (oxit) của sắt [@cod9009767]. Cột áp chót là số phép giữ yên vị trí ấy.

| Tệp | Nhóm | Số phép $N$ | Thể tích, 10⁶ pm³ |
| ------------ | ------------ | -----: | --------: |
| muối | $Fm\bar 3m$ | 192 | 179,4 |
| rutile | $P4_2/mnm$ | 16 | 62,42 |
| thạch anh | $P3_121$ | 6 | 112,35 |
| sucrose | $P2_1$ | 2 | 722,8 |
| aspirin | $P2_1/c$ | 4 | 858,6 |
| oxide của sắt | $Fm\bar 3m$ | 192 | 79,86 |

| Tệp | Dòng trong danh sách | Số phép giữ yên $h$ | Phần được lấp |
| ------------ | ---------------------------- | -----: | -----: |
| muối | Na | 48 | 1 |
| | Cl | 48 | 1 |
| rutile | Ti | 8 | 1 |
| | O | 4 | 1 |
| thạch anh | Si | 2 | 1 |
| | O | 1 | 1 |
| sucrose | 45 dòng, $\mathrm{C_{12}H_{22}O_{11}}$ | 1 | 1 |
| aspirin | 21 dòng, $\mathrm{C_9H_8O_4}$ | 1 | 1 |
| oxide của sắt | Fe, vị trí thứ nhất | 48 | 0,87 |
| | Fe, vị trí thứ hai | 24 | 0,0275 |
| | O | 48 | 1 |

**An toàn.** Bài này chỉ dùng một cái bảng và một cây bút chì.

**Cách làm.**

1. Với mỗi dòng, tính số bản sao $N/h$ (@eq:rpt-multiplicity).
2. Nhân với phần được lấp rồi cộng lại. Trong ô mạng có bao nhiêu nguyên tử của mỗi nguyên tố?
3. Như thế là bao nhiêu đơn vị công thức?
4. Dùng thể tích để tính khối lượng riêng. Khối lượng mol tính bằng g/mol: H 1,008; C 12,011; O 15,999; Na 22,990; Si 28,085; Cl 35,45; Ti 47,867; Fe 55,845.
5. Hãy nhìn vào oxide của sắt. Viết công thức của nó với số chữ số thập phân mà bạn tin được.
6. Giả sử có người lấp mọi vị trí của oxide sắt bằng FeO, không chừa chỗ trống nào. Khối lượng riêng sẽ là bao nhiêu?

**Bạn ghi lại gì.** Một cái bảng sáu hàng: số nguyên tử, số đơn vị công thức, khối lượng riêng. Và một câu về tệp cuối cùng.
:::

## Chúng tôi tìm thấy gì {#sec:rpt-lab-count}

Hãy che phần này lại cho đến khi bảng của bạn xong. Một chương trình của chúng tôi đã đọc sáu tệp, dùng từng phép ghi trong đó, rồi bỏ những bản sao rơi trùng lên nhau. Nó tìm ra đúng những con số mà quy tắc $N/h$ cho.

| Tệp | Số nguyên tử | $Z_\mathrm{f}$ | Khối lượng riêng, g/cm³ |
| ------------ | -----------------: | ---: | -----: |
| muối | 4 + 4 = 8 | 4 | 2,164 |
| rutile | 2 + 4 = 6 | 2 | 4,249 |
| thạch anh | 3 + 6 = 9 | 3 | 2,664 |
| sucrose | 90 | 2 | 1,573 |
| aspirin | 84 | 4 | 1,394 |
| oxide của sắt | 3,70 + 4 = 7,70 | 4 | 5,627 |

*Bước 5.* Vị trí thứ nhất có 4 bản sao, lấp đến 0,87, tức là 3,48 nguyên tử sắt. Vị trí thứ hai có 8 bản sao, lấp đến 0,0275, tức là 0,22. Cộng lại là 3,70 cho 4 nguyên tử oxygen: $\mathrm{Fe_{0{,}925}O}$.

Một vị trí được lấp đến 0,87 nghĩa là gì? Không nguyên tử nào bị cắt. Trong 100 ô mạng, có 87 ô mà một nguyên tử sắt nằm ở đó, và 13 ô thì thiếu nó. Tệp cho biết giá trị trung bình của mọi ô. Kí hiệu $Fm\bar 3m$ cũng thuộc về giá trị trung bình ấy. Một ô riêng lẻ có một chỗ trống thì hầu như chẳng còn đối xứng nào.

*Bước 6.* Nếu không có chỗ trống thì trong ô có 4 FeO, và khối lượng riêng sẽ là $4\times 71{,}844/(79{,}86\times 0{,}6022) = 5{,}98$ g/cm³. Sáu phần trăm chênh lệch là đủ lớn để cái cân tìm ra. Chương 9 làm việc ấy, và hỏi những chỗ trống được việc gì.

Hãy nhìn vào bảng một lần nữa. Thạch anh ra 2,664, còn một cuốn sách tra cứu về khoáng vật cho 2,65 với thạch anh tinh khiết đã đem cân [@handbookquartz]. Thế là ít hơn nửa phần trăm. Bạn nghĩ ra lí do nào không? Các cạnh trong tệp này ngắn hơn một chút so với các tệp khác. Tệp không ghi nhiệt độ. Chúng tôi không biết gì hơn, và để câu hỏi lại ở đây.
