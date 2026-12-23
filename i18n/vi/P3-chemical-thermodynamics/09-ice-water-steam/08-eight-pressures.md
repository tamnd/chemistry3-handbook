---
title: Tám áp suất
source: content/P3-chemical-thermodynamics/09-ice-water-steam/08-eight-pressures.md
source_hash: 6d4dddb4
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì, một cái thước và một máy tính bỏ túi có $\ln$. Các áp suất là của các bảng trong WebBook, và một chương trình đã lấy chúng từ đó [@nistvapour2026]. Chưa có người nào làm bài thực hành này.

## Câu hỏi

Trong một bảng áp suất có giấu một nhiệt hoá hơi. Bạn tìm nó bằng một cái thước trên tờ giấy của @fig:ice-lab-paper. Sau đó bạn hỏi đường thẳng của mình một điều mà nó không thể biết.

Trước khi bắt đầu, hãy viết ra một dự đoán. Ở 372 °C, đường thẳng sẽ sai khoảng ______ phần trăm.

::: lab lab:ice-vapour-line (Một nhiệt từ tám áp suất) {kind=data data=P3/vapour-lines materials=none}

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $T$, K | 293,15 | 313,15 | 333,15 | 353,15 | 373,15 | 423,15 | 485,00 | 645,00 |
| $p^*$, bar | 0,02339 | 0,07385 | 0,19946 | 0,47414 | 1,0142 | 4,7616 | 19,792 | 215,15 |

::: figure fig:ice-lab-paper {fig=p3-09-lab-vapour-page width=1}
Giấy để vẽ. Hướng lên trên: $\ln(p^*/\mathrm{bar})$. Sang phải: $1000\,\mathrm{K}/T$. Điểm thứ nhất đã nằm sẵn ở chỗ của nó.
:::

**Việc của bạn.**

1. Tính $1000\,\mathrm{K}/T$ và $\ln(p^*/\mathrm{bar})$ cho mỗi cột. Vẽ các điểm vào @fig:ice-lab-paper.
2. Đặt thước qua các điểm từ 1 đến 5 và kẻ đường thẳng. Lấy độ dốc của nó từ hai chỗ trên đường nằm xa nhau.
3. Biến độ dốc thành $\Delta_\mathrm{vap}H$.
4. Kéo dài đường thẳng đến 645 K. Ở đó nó cho áp suất nào? Nó sai bao nhiêu phần trăm?
5. Lấy độ dốc giữa hai điểm cạnh nhau: điểm 1 và 2, điểm 4 và 5, điểm 7 và 8. Mỗi cặp cho nhiệt nào?
6. Bảng enthalpy cho 43,8 kJ/mol ở 30 °C, 41,1 ở 90 °C, và các giá trị từ 34 xuống 6 giữa điểm 7 và điểm 8. Trong ba giá trị của bạn, những giá trị nào khớp?

:::

## So sánh

- **Bước 1.** Hàng trên là 3,4112; 3,1934; 3,0017; 2,8317; 2,6799; 2,3632; 2,0619; 1,5504. Hàng dưới là −3,755; −2,606; −1,612; −0,746; 0,014; 1,561; 2,985; 5,371.
- **Bước 2.** Từ điểm 1 đến điểm 5: $(0{,}014 + 3{,}755)/(2{,}6799 - 3{,}4112) = -5{,}154$. Trên trục có sẵn 1000 K, nên độ dốc là −5154 K.
- **Bước 3.** $5154 \times 8{,}314 = 42{,}9$ kJ/mol. Đây là giá trị trung bình trong khoảng từ 20 đến 100 °C. Dùng thước, bạn sẽ được một số từ 42 đến 44.
- **Bước 4.** Đường thẳng cho $\ln p = 0{,}014 + 5{,}154 \times (2{,}6799 - 1{,}5504) = 5{,}84$, tức là 342 bar. Bảng cho 215 bar. Đường thẳng cao quá 59 phần trăm. Trên giấy, khoảng cách chỉ là nửa đơn vị, và trông thì nhỏ.
- **Bước 5.** 43,9; 41,7 và 38,8 kJ/mol.
- **Bước 6.** Hai giá trị đầu khớp trong vòng 2 phần trăm. Giá trị thứ ba không khớp chút nào: nhiệt thật ở đó thấp hơn 38,8 rất nhiều.

Giá trị thứ ba không phải là lỗi của bạn. Ở gần điểm tới hạn, hơi rất đặc, và độ dốc là $\Delta_\mathrm{vap}H/Z$ chứ không phải $\Delta_\mathrm{vap}H$ (@eq:ice-true-slope). Thương ấy vẫn ở gần 39 trong khi nhiệt giảm đến không. Vậy một độ dốc lấy từ những áp suất cao không phải là một nhiệt. Dưới 1 bar, $Z$ lớn hơn 0,98, và bạn có thể tin nó.

## Thay đổi một điều

- Đọc mỗi áp suất bằng torr chứ không bằng bar. 1 bar là 750,06 torr. Các điểm, độ dốc và nhiệt thay đổi ra sao?
- Có người dùng $t$ tính bằng °C trên trục nằm ngang và vẽ $\ln p$ theo $1/t$. Hình trông thế nào, và vì sao nó vô nghĩa ở gần 0 °C?

Đáp án. Mọi điểm đều đi lên thêm $\ln 750{,}06 = 6{,}62$, còn độ dốc và nhiệt giữ nguyên. Trong hình thứ hai, các điểm không nằm trên một đường thẳng. Ở 0 °C, giá trị $1/t$ lớn không có giới hạn, trong khi nước ở đó chẳng có gì đặc biệt xảy ra.
