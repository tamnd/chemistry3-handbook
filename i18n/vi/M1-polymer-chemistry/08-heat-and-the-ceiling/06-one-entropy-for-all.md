---
title: Một entropy cho tất cả
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/06-one-entropy-for-all.md
source_hash: 45635213
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, giấy kẻ ô và một máy tính bấm có phím logarit. Một chương trình đã gõ các con số từ ảnh chụp các trang in, hai lần. Chưa có người nào so chúng với bài báo.

## Câu hỏi

@sec:freedom-lost nói rằng mọi monomer mất gần như cùng một sự tự do. Với điều đó bạn đi được bao xa? Hãy lấy *một* entropy, của styrene, cho năm monomer. Khi ấy bạn chỉ cần nhiệt của chúng để đoán trước năm cái trần. Hãy xem nó hỏng ở đâu.

Trước khi bắt đầu, hãy viết ra điều bạn đoán. Dự báo sẽ tệ nhất cho chất nào trong năm chất: styrene, methyl methacrylate, α-methylstyrene, 2-methylpropene hay butadiene (butađien)?

::: lab lab:cei-line-for-styrene (Một đường thẳng và năm dự báo) {kind=data data=heats-of-growth}

**Các con số.** Nhiệt tính bằng kJ cho một mol đơn vị, lấy từ bảng năm 1950 [@roberts1950heats, pages 222 to 224]. Các trần là của monomer nguyên chất [@wikipediaceiling2026].

| Monomer | $-\Delta H$, kJ/mol | trần trong bảng, °C |
| ------------------------ | ------------ | ------------ |
| styrene | 69,9 | 395 |
| methyl methacrylate | 54,4 | 198 |
| α-methylstyrene | 36,8 | 66 |
| 2-methylpropene | 52,7 | 175 |
| butadiene | 75,3 | 585 |

Trong bài báo, nhiệt của butadiene được ghi là giá trị ban đầu.

**Việc của bạn.**

1. **Đường thẳng.** Lấy $-70$ kJ/mol và $-104$ J/(mol K). Tính $\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$ ở 25, 100, 200, 300 và 400 °C, rồi vẽ nó theo $1000/T$.
2. **Ba cái trần từ đường thẳng.** Chất lỏng nguyên chất có 8,7 mol/L. Vẽ các đường nằm ngang cho 8,7; 1 và 0,1 mol/L, và đọc nhiệt độ ở chỗ mỗi đường gặp đường thẳng của bạn.
3. **Năm dự báo.** Tính $T_\mathrm{c} = \Delta H/\Delta S$ cho năm monomer với cùng một entropy $-104$ J/(mol K).
4. **Hiệu số.** Trừ đi trần trong bảng. Dự báo nào quá cao, dự báo nào quá thấp?
5. **Lật ngược lại.** Mỗi monomer cần entropy nào để nhiệt và trần của nó khớp với nhau? Viết năm entropy thành một hàng.
6. **Phân xử.** Một entropy cho tất cả có phải là một quy tắc tốt không? Bạn sẽ dùng nó vào việc gì, và không dùng vào việc gì?

:::

::: figure fig:cei-lab {fig=m1-08-datalab-line width=1}
Tờ giấy cho đường thẳng của bạn. Thang dưới là 1000 chia cho nhiệt độ tính bằng kelvin, còn thang trên có các nhiệt độ tính bằng °C.
:::

## So sánh

Hãy làm phần của bạn trước. Đây là các con số của chúng tôi.

- **Đường thẳng.** Năm giá trị là −15,73; −10,05; −5,29; −2,18 và 0,00. Chúng nằm trên một đường thẳng, vì chính bạn đã làm ra chúng như thế.
- **Ba cái trần.** Các đường nằm ngang ở 0, ở $-\ln 8{,}7 = -2{,}16$ và ở −4,47. Chúng gặp đường thẳng ở 400, 301 và 223 °C.
- **Năm dự báo.** 399, 250, 81, 234 và 451 °C.
- **Hiệu số.** Cộng 4 với styrene, cộng 52 với methyl methacrylate, cộng 15 với α-methylstyrene, cộng 59 với 2-methylpropene, và trừ 134 với butadiene.
- **Các entropy.** 105, 115, 109, 118 và 88 J/(mol K), số nào cũng có dấu trừ.
- **Lời phân xử.** Thứ tự của năm chất ra đúng, và bốn trong năm dự báo nằm trong vòng 60 độ. Với câu hỏi "gần 100 hay gần 400?" thì thế là đủ. Với câu hỏi "ở 190 °C nó có chịu được không?" thì không.

Dự báo tệ nhất là của butadiene. Đó cũng là monomer lớn lên theo cách khác, với hai liên kết đôi mở ra và một liên kết đôi mới ở giữa (@sec:cei-less-heat). Isoprene là chị em của nó, có thêm một nhóm methyl, và entropy đo được của isoprene là $-98{,}9$. Vậy một phần của sự khác nhau là có thật, và một phần có thể do nhiệt, vì đó là một giá trị ban đầu.

Với methyl methacrylate, ta kiểm tra được bước 5. Các nhiệt lượng kế cho $-119{,}9$ J/(mol K) (@sec:cei-size-of-the-loss), còn cái trần đòi hỏi $-115$. Hai số khác nhau 4 phần trăm, và ở cái trần, thế là 17 độ.

::: pitfall pit:cei-small-difference (Bốn phần trăm của cái gì?)
Bốn phần trăm nghe thì nhỏ. Nhưng trần được đếm từ 0 K, và bốn phần trăm của 454 K là 18 độ. Trong một thương như $\Delta H/\Delta S$, sai một phần trăm ở entropy là sai một phần trăm ở nhiệt độ *tính bằng kelvin*. Hãy nói nó ra bằng kelvin trước khi bạn nói rằng nó nhỏ.
:::

**Dữ liệu loại bỏ điều gì.** Rằng trần đi theo entropy. Từ α-methylstyrene đến butadiene, nhiệt tăng gấp đôi, còn entropy thay đổi khoảng một phần năm.

**Dữ liệu không nói được điều gì.** Các giá trị nhiệt và các trần có được tìm ra độc lập với nhau hay không. Bảng có các trần không nói mỗi trần được đo thế nào. Nếu ai đó đã tính một cái trần từ một nhiệt và một entropy thì phép so sánh của chúng ta chạy vòng tròn. Các trần đã in ra cũng cách nhau xa. Với methyl methacrylate nguyên chất, bảng có 198 °C và một bài tổng quan có 296 °C (@pit:cei-which-concentration).
