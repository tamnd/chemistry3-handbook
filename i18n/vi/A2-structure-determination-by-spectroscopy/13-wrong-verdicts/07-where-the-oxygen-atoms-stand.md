---
title: Các nguyên tử oxygen đứng ở đâu
source: content/A2-structure-determination-by-spectroscopy/13-wrong-verdicts/07-where-the-oxygen-atoms-stand.md
source_hash: f4532cba
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bài này làm bằng những con số từ một tinh thể thật [@pinkerton2010]. Chất trong tinh thể ấy không dùng được vào việc gì cho bạn, và bạn sẽ không gặp nó. Bạn chỉ có chỗ của các nguyên tử, và chừng ấy là đủ để dàn xếp một vụ việc kéo dài bốn năm bằng một cây bút chì.

## Câu hỏi {#sec:wrg-oxygen-question}

Trong hexacyclinol có một cây cầu gồm hai nguyên tử oxygen không? Cấu trúc năm 2002 có một cây cầu như thế. Cấu trúc ngày nay không có, và ở chỗ ấy nó có hai epoxide. Epoxide là một vòng ba cạnh, gồm một nguyên tử oxygen và hai nguyên tử carbon, cả ba đều nối với nhau.

::: lab lab:wrg-oxygen (Bảy nguyên tử oxygen và một cây thước) {kind=data data=hexacyclinol-crystal}

Bảng này có chỗ của 15 trong 30 nguyên tử nặng của một phân tử, tính theo Å, đếm từ một góc của ô mạng tinh thể. Các nguyên tử mang số như trong bài báo. Danh sách đầy đủ nằm trong tệp `places.csv` của bộ số liệu.

| Nguyên tử | $x$ | $y$ | $z$ | | Nguyên tử | $x$ | $y$ | $z$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O16 | 6,06 | 4,68 | 17,55 | | C5 | 2,33 | 7,51 | 22,31 |
| O21 | 2,34 | 3,02 | 17,85 | | C6 | 3,51 | 8,13 | 21,73 |
| O22 | 2,88 | 6,27 | 17,26 | | C7 | 4,39 | 7,42 | 20,74 |
| O26 | 5,41 | 1,30 | 20,24 | | C10 | 5,27 | 5,81 | 17,96 |
| O28 | 1,12 | 5,50 | 22,62 | | C11 | 4,23 | 5,96 | 16,88 |
| O29 | 3,54 | 7,63 | 23,09 | | C12 | 3,20 | 4,93 | 16,82 |
| O30 | 4,75 | 8,35 | 19,73 | | C13 | 3,18 | 3,91 | 17,90 |
| | | | | | C15 | 5,61 | 3,48 | 18,26 |

Khoảng cách giữa hai nguyên tử là $\sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$. Những độ dài sau đây giúp bạn phán đoán:

| Liên kết | O-O | C-O | C=O | C-C |
| --- | --- | --- | --- | --- |
| Độ dài theo Å | 1,45 | 1,42 đến 1,46 | 1,22 | 1,45 đến 1,57 |

Độ dài đầu là của hydrogen peroxide [@herberth2021], các độ dài khác là của tinh thể này.

1. *Đếm.* Từ bảy nguyên tử oxygen, bạn lập được bao nhiêu cặp?
2. *Nhìn.* Bạn không phải tính tất cả các cặp. Nếu hai nguyên tử hơn kém nhau trên 2 Å ở *một* cột, chúng không thể có liên kết với nhau. Sau lần nhìn này còn lại những cặp nào?
3. *Tính.* Tính các khoảng cách O28-O29, O21-O22 và O16-O22. Đó là ba khoảng cách ngắn nhất trong tất cả các cặp.
4. *Tính.* Những nguyên tử carbon nào liên kết với O29, với O22 và với O16?
5. *Quyết định.* Trong ba trường hợp ấy, ở trường hợp nào thì hai nguyên tử carbon có liên kết với nhau? Bạn gọi tên mỗi trường hợp là gì?
6. *Thử lại.* Chỗ của các nguyên tử có độ không đảm bảo đến 0,003 Å. Hãy giả vờ rằng nó kém đi mười lần. Câu trả lời của bạn cho câu 3 có thay đổi không?

:::

::: figure fig:wrg-oxygen {fig=a2-13-oxygen-atoms width=1}
Phân tử trong tinh thể với bảy nguyên tử oxygen. Nét đứt nối hai nguyên tử gần nhau nhất. Để so sánh, bên cạnh có vẽ một cây cầu gồm hai nguyên tử oxygen theo cùng tỉ lệ. Vẽ từ số liệu của bài thực hành [@pinkerton2010].
:::

## So sánh {#sec:wrg-oxygen-compare}

**Các cặp.** Bảy nguyên tử lập thành $7 \times 6/2 = 21$ cặp. Lần nhìn nhanh gạch bỏ *tất cả*. O28 và O29 hơn kém nhau 2,42 ở cột $x$, O21 và O22 hơn kém nhau 3,25 ở cột $y$, O16 và O22 hơn kém nhau 3,18 ở cột $x$, và mỗi cặp khác cũng có một hiệu trên 2 Å. Vậy câu hỏi đã được trả lời trước khi bạn lấy một căn bậc hai nào.

**Các khoảng cách.**

| Cặp | Khoảng cách theo Å | |
| --- | --- | --- |
| O28-O29 | 3,26 | không có liên kết |
| O21-O22 | 3,35 | không có liên kết |
| O16-O22 | 3,57 | không có liên kết |
| O29-C5, O29-C6 | 1,44; 1,45 | liên kết |
| C5-C6 | 1,45 | liên kết |
| O22-C11, O22-C12 | 1,44; 1,45 | liên kết |
| C11-C12 | 1,46 | liên kết |
| O16-C10, O16-C15 | 1,44; 1,47 | liên kết |
| C10-C15 | 2,37 | không có liên kết |

Chữ số cuối có thể lệch một đơn vị so với bộ số liệu đầy đủ, vì bảng đã được làm tròn.

**Kết luận.** O29 và O22, mỗi nguyên tử nằm trong một vòng ba cạnh: hai epoxide. O16 đứng giữa hai nguyên tử carbon không nối với nhau: một ether. Hai nguyên tử oxygen gần nhau nhất cách nhau 3,26 Å, hơn hai lần độ dài của một liên kết. Trong tinh thể này, cây cầu của năm 2002 bị loại trừ.

**Sai số.** Kém đi mười lần là 0,03 Å. Khi ấy con số 3,26 có thể lệch khoảng 0,05 Å. Muốn thành một liên kết thì nó phải thay đổi 1,8 Å.

**Điều tinh thể không nói.** Mẫu này là chất tổng hợp. Bước từ tinh thể hình kim về đến cây nấm do các phổ của cả hai chất làm, và chúng không có trong bảng này. Trong kết luận của bạn, đó là dòng thứ ba, "cái gì còn bỏ ngỏ", trừ khi bạn đọc các bài báo so sánh hai chất.

## Thay đổi một điều {#sec:wrg-oxygen-change}

O21 và O28 mỗi nguyên tử chỉ có một láng giềng carbon, C13 và C4, cách 1,22 Å. O30 cũng chỉ có một, C7, cách 1,42 Å. Đó là hai loại nhóm nào? Trong bảy nguyên tử còn lại nguyên tử nào, và nó là gì?
