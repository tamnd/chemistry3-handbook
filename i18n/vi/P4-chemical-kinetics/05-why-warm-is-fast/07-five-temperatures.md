---
title: Năm nhiệt độ
source: content/P4-chemical-kinetics/05-why-warm-is-fast/07-five-temperatures.md
source_hash: dab215e6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần cái bảng dưới đây và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã gõ các con số từ ảnh chụp những trang in. Lần gõ thứ hai, cũng bằng một chương trình, khớp với lần đầu. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Ở P2, các hằng số này cho bạn độ dốc 103 kJ/mol (@lab:fas-n2o5). Bây giờ hãy hỏi năm điểm *biết* gì, và không biết gì. Bạn tin được đường thẳng ra xa đến đâu? Có một điểm nào gánh tất cả không? Và nếu có chỗ cong thì bạn có thấy không?

::: lab lab:war-five-temperatures (Năm điểm biết gì) {kind=data data=daniels-johnston-1921}

Đừng điều chế chất này. Nó là một chất oxi hoá mạnh, và khí màu nâu thoát ra từ nó làm hại phổi. Mọi việc ở đây đều là với các con số.

Trung bình của các lần chạy ở mỗi nhiệt độ, cho $\ce{N2O5}$ ở thể khí [@daniels1921]:

| Nhiệt độ, °C | 25 | 35 | 45 | 55 | 65 |
| --- | --- | --- | --- | --- | --- |
| $10^5 k$, mỗi giây | 3,383 | 13,47 | 49,83 | 150,0 | 486,7 |

Ở 0 °C các tác giả đo chất *rắn*, một lần chạy: $\qty{7.867e-7}{s^{-1}}$.

**Việc của bạn.**

1. **Đường thẳng.** Tính $1/T$ và $\ln k$ rồi khớp năm điểm. Viết ra độ dốc, $\ln A$, cả hai độ không đảm bảo đo, và độ phân tán.
2. **Điểm giữa.** Tìm $T_\mathrm{m}$, $\ln k_\mathrm{m}$ và độ không đảm bảo đo của nó. Thử @eq:war-centred: thay $1/T = 0$ vào và xem bạn có nhận lại được $\ln A$ của mình không.
3. **Dự báo.** Đường thẳng nói gì cho 0 °C, và nó chắc chắn đến đâu? Chất rắn có nằm trên đường thẳng không?
4. **Sáu điểm.** Đưa chất rắn vào làm điểm thứ sáu. Độ không đảm bảo đo của độ dốc thay đổi ra sao? Bạn có được phép làm thế không?
5. **Bỏ một điểm.** Khớp bốn điểm, năm lần, mỗi lần bỏ một điểm khác. Điểm nào có tiếng nói lớn nhất?
6. **Những điểm cạnh nhau.** Tính độ dốc từ mỗi cặp điểm cạnh nhau: 25 và 35, 35 và 45, và cứ thế. Bốn con số khác nhau. Đó có phải là một chỗ cong không?
7. **Nhiệt kế.** Giả sử cái bể 65 °C thật ra ở 66. Độ dốc sẽ là bao nhiêu? Và nếu *cả* năm đều cao hơn một độ thì sao?

:::

::: figure fig:war-data-table {fig=p4-05-data-lab-table width=0.85}
Năm hằng số và chất rắn. Trục của các hằng số là trục logarit, và mỗi vạch là một thừa số mười.
:::

## So sánh

Hãy làm xong phần của bạn trước đã. Đây là các con số của chúng tôi.

- **Đường thẳng.** $E_\mathrm{a} = 103{,}6 \pm 1{,}0$ kJ/mol, $\ln(A\,\mathrm{s}) = 31{,}5 \pm 0{,}4$, và các điểm phân tán 0,039.
- **Điểm giữa.** $T_\mathrm{m}$ = 317,5 K và $\ln(k_\mathrm{m}\,\mathrm{s}) = -7{,}728 \pm 0{,}018$. Với $1/T = 0$ bạn nhận lại được $-7{,}728 + 12\,459 \times 3{,}1494 \times 10^{-3} = 31{,}51$.
- **Dự báo.** $\qty{7.5e-7}{s^{-1}}$ ở 0 °C, chắc chắn đến 7 phần trăm. Chất rắn cao hơn 5 phần trăm, nên nó nằm trong dải.
- **Sáu điểm.** Độ dốc trở thành $103{,}1 \pm 0{,}5$ kJ/mol. Độ không đảm bảo đo giảm còn một nửa, vì khoảng nhiệt độ bây giờ dài hơn nhiều. Có được phép không? Đó là số học, và số học cho phép mọi thứ. Nhưng khi ấy bạn đã *giả định* rằng chất rắn và chất khí có cùng một hằng số, và bạn không còn dùng đường thẳng để kiểm tra điều đó được nữa.
- **Bỏ một điểm.** Các độ dốc là 102,8 khi không có 25 °C; 103,7 khi không có 35; 103,6 khi không có 45; 104,2 khi không có 55 và 103,3 khi không có 65. Không điểm nào làm độ dốc dịch đi nhiều hơn độ không đảm bảo đo của nó. Nếu bạn bỏ một đầu, độ không đảm bảo đo tăng từ 1,0 lên 1,7. Nếu bạn bỏ điểm giữa thì nó không tăng. (Nó còn giảm xuống 0,8, vì điểm ấy nằm hơi lệch khỏi đường thẳng.) Ở đây bạn thấy điều đó thêm một lần: các đầu làm hết việc.
- **Những điểm cạnh nhau.** 105,5; 106,6; 95,7 và 108,6 kJ/mol. Với độ phân tán 0,039, mỗi số này có độ không đảm bảo đo 4 đến 5 kJ/mol. Số thấp nhất cách trung bình của các số kia khoảng hai lần độ không đảm bảo đo. Các con số đi xuống rồi lại đi lên, không cho thấy xu hướng nào. Vậy đây là độ phân tán, chứ không phải một chỗ cong. Một chỗ cong sẽ làm chúng chạy theo một chiều.
- **Nhiệt kế.** Một độ ở 65 °C cho 101,8 thay cho 103,6. Một độ ở cả năm nhiệt độ cho 104,2. Một sai số mà mọi điểm cùng chịu hầu như không làm đường thẳng xoay đi. Một sai số ở một đầu thì có.

**Dữ liệu loại bỏ điều gì.** Một chỗ cong mạnh. Nếu bạn khớp một đường cong thay cho đường thẳng, độ dốc thay đổi $-4 \pm 8$ kJ/mol từ 25 đến 65 °C. Vậy một thay đổi cỡ 20 bị loại, còn một thay đổi cỡ 5 thì có thể nấp trong các điểm này.

**Chúng không nói được điều gì.** Đây có phải là một giai đoạn không. Một đường thẳng không nói "một giai đoạn". P2 cho thấy phản ứng này có nhiều giai đoạn, với một cân bằng nhanh đứng trước (@mech:fas-n2o5). Các hằng số của nó nhân với nhau, và theo @law:war-composite thì đường vẫn thẳng.
