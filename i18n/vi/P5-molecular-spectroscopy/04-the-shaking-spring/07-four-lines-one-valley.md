---
title: Bốn vạch, một thung lũng
source: content/P5-molecular-spectroscopy/04-the-shaking-spring/07-four-lines-one-valley.md
source_hash: aeca559b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số của bài thực hành này lấy từ hai danh sách công khai. Một chương trình đã làm các phép tính, và chưa có người đọc nào làm bài này cho chúng tôi.

## Câu hỏi

Người ta nói hai hằng số mô tả mọi thanh ngang thấp của một liên kết. Nếu thế thì bốn vạch phải nằm trên một đường thẳng, khi bạn chia mỗi vạch cho số bậc của nó. Có đúng thế không? Và thung lũng bạn lấy được từ chúng đáng tin đến đâu?

::: lab lab:shk-four-lines-one-valley (Bốn vạch và một cái thước) {kind=data data=overtones materials="none"}

Bạn cần giấy kẻ ô, hoặc một chương trình vẽ điểm, và một máy tính bỏ túi. Công việc mất khoảng 40 phút. Bảng có chỗ của các dải của hai chất khí, ứng với một, hai, ba và bốn bậc từ thanh ngang thấp nhất. Chúng lấy từ các danh sách của ExoMol, mà các tác giả đã làm khớp với các vạch đo được [@exomolco; @exomolhcl]. Tệp dữ liệu là `data/P5/overtones`.

| Số bậc $n$ | HCl: $\tilde\nu_n$, cm⁻¹ | $\tilde\nu_n/n$ | CO: $\tilde\nu_n$, cm⁻¹ | $\tilde\nu_n/n$ |
| ------ | ------------ | ------------ | ------------ | ------------ |
| 1 | 2885,98 | | 2143,27 | |
| 2 | 5667,98 | | 4260,06 | |
| 3 | 8346,78 | | 6350,44 | |
| 4 | 10 922,83 | | 8414,47 | |

1. **Đoán.** Liên kết nào trong hai liên kết có cái thang thẳng hơn? Hãy nói vì sao, trước khi tính.
2. **Chia.** Chia mỗi số cho số bậc của nó, và giữ một chữ số sau dấu phẩy.
3. **Vẽ.** Vẽ $\tilde\nu_n/n$ theo $n + 1$, mỗi chất khí trên một tờ riêng. Cho trục đứng bắt đầu ở hơi thấp hơn số nhỏ nhất. Chừa chỗ ở bên trái, đến tận $n + 1 = 0$.
4. **Cái thước.** Đặt thước qua bốn điểm. Theo @eq:shk-per-step, độ dốc là $-\tilde\omega_\mathrm ex_\mathrm e$, và đường thẳng gặp trục $n + 1 = 0$ ở $\tilde\omega_\mathrm e$. Hãy đọc cả hai.
5. **Lò xo.** Tính độ cứng từ $\tilde\omega_\mathrm e$ bằng @eq:shk-stiffness. Các khối lượng rút gọn là 0,9796 và 6,8562 u.
6. **Độ sâu.** Tính $D_\mathrm e$ bằng @eq:shk-depth, trừ đi năng lượng của thanh ngang thấp nhất, rồi đổi kết quả ra kJ/mol. (Một cm⁻¹ là 0,01196 kJ/mol.)
7. **So sánh.** Đặt các con số của bạn cạnh 428 kJ/mol của hydrogen chloride [@janaf1998] và 1072 kJ/mol của carbon monoxide [@koput2024]. Cho biết cả hai sai số tính bằng phần trăm, kèm dấu.

:::

## So sánh

Hãy làm phần của bạn trước. @fig:shk-data-lines là hình vẽ của chúng tôi.

::: figure fig:shk-data-lines {fig=p5-04-data-four-lines width=1}
Chỗ của các vạch chia cho số bậc, cho cả hai chất khí. Hai hình ở hai độ cao khác nhau, và có cùng số cm⁻¹ cho mỗi xentimét. Các điểm lấy từ các danh sách của ExoMol, các đường thẳng do chúng tôi làm khớp.
:::

| | HCl | CO |
| ------------------------ | ------------ | ------------ |
| $\tilde\nu_n/n$, cm⁻¹ | 2886,0; 2834,0; 2782,3; 2730,7 | 2143,3; 2130,0; 2116,8; 2103,6 |
| $\tilde\omega_\mathrm e$, cm⁻¹ | 2989,4 | 2169,7 |
| $\tilde\omega_\mathrm ex_\mathrm e$, cm⁻¹ | 51,75 | 13,22 |
| Độ cứng, N/m | 516 | 1902 |
| $D_\mathrm e$, cm⁻¹ | 43 170 | 89 040 |
| Từ thanh ngang thấp nhất, kJ/mol | 499 | 1052 |
| Sai số, phần trăm | +17 | −2 |

Cái thang của carbon monoxide thẳng hơn. Các nguyên tử của nó nặng hơn, nên chúng đung đưa hẹp hơn, và chúng ở lại trong phần thung lũng trông giống một parabol.

**Các con số nói gì.** Các điểm nằm trên đường thẳng, lệch không quá 0,2 cm⁻¹, bốn vạch cho hai hằng số. Vậy công thức tốt cho các thanh ngang thấp nhất. Độ cứng giống như khi tính từ hai vạch.

**Điều mà các con số không nói.** Chúng không nói có gì ở cao hơn hẳn thanh ngang thứ tư. Với một chất khí, độ sâu ra quá lớn, với chất kia thì hơi quá nhỏ. Bản thân các điểm không báo trước cho bạn nó sẽ lệch về phía nào. Một đường thẳng đi qua những điểm tốt không phải là giấy phép để đi theo nó đến tận mép giấy.

**Nếu số của bạn khác.** Nếu $\tilde\omega_\mathrm e$ của hydrogen chloride ra gần 2938, bạn đã vẽ theo $n$ chứ không phải theo $n + 1$. Nếu độ sâu ra lớn gấp bốn, hãy tìm số bốn trong @eq:shk-depth.

**Thay đổi một điều.** Bỏ các điểm của ba và bốn bậc, và chỉ đọc các hằng số từ hai điểm đầu. Độ sâu thay đổi bao nhiêu? Điều này cho bạn biết gì về các chữ số cuối trong câu trả lời của bạn?
