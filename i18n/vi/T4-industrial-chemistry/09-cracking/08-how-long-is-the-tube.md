---
title: Cái ống dài bao nhiêu?
source: content/T4-industrial-chemistry/09-cracking/08-how-long-is-the-tube.md
source_hash: 5ef1d05e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ống của một lò cracking phải dài bao nhiêu? Nghe như câu hỏi cho một kĩ sư có máy tính lớn. Bạn trả lời được nó với một cây bút chì, năm con số và một phép logarit. Năm con số ấy *không phải là số đo*. Chúng từ mô hình của @eq:crk-model-rate mà ra, còn tốc độ của khí ở dưới đây là tự nghĩ ra. Vì vậy câu trả lời đúng về độ lớn, và không ai được phép dựa vào nó mà xây dựng thứ gì.

::: lab lab:crk-how-long (Cái ống dài bao nhiêu?) {kind=activity materials=none}

**Trước khi bắt đầu.** Bạn cần giấy kẻ ô, một cái thước, một cây bút chì và một máy tính bỏ túi có $\ln$. Bài này mất khoảng nửa giờ. Hãy đoán trước: ở 850 °C, cái ống trong đó 60 phần trăm ethane (etan) vỡ thì dài bao nhiêu? Bằng một ngón tay, một chiếc xe hơi, hay một đoàn tàu? Tôi đoán: ______.

| Nhiệt độ, °C | 700 | 750 | 800 | 850 | 900 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $k$, s⁻¹ | 0,113 | 0,585 | 2,59 | 10,1 | 34,9 |

1. Với mỗi cột, hãy tính $T$ theo kelvin, $1000/T$ và $\ln k$.
2. Vẽ $\ln k$ theo chiều đứng và $1000/T$ theo chiều ngang. Kẻ một vạch thẳng qua năm điểm.
3. Đọc độ dốc từ hai điểm nằm xa nhau. Nhân nó với $-R$ thì được ngọn đồi $E_\mathrm{a}$, như trong Tập P2 (@sec:fas-arrhenius-line).
4. Ở 800, 850 và 900 °C, khí cần bao nhiêu thời gian cho đến khi 60 phần trăm ethane đã phản ứng? Hãy dùng @prop:crk-first-order.
5. Khí chạy với tốc độ 100 m/s. Ở mỗi nhiệt độ trong ba nhiệt độ ấy, ống dài bao nhiêu?
6. Bây giờ hãy đọc @fig:crk-how-far-ethane-goes ở 800 °C, trên nét cong không có hơi. Ở đó ethane đi được đến đâu? Điều này nói gì về câu trả lời thứ nhất của bạn?

:::

## Đường thẳng nói gì {#sec:crk-line-says}

Các điểm có $1000/T$ = 1,028; 0,977; 0,932; 0,890 và 0,852, với $\ln k$ = −2,18; −0,54; 0,95; 2,31 và 3,55. Đường thẳng đi xuống 5,73 khi $1000/T$ tăng 0,175. Vậy độ dốc là $-32{,}7$ tính theo nghìn kelvin, và $E_\mathrm{a} = 32{\,}700\times8{,}314 = 272$ kJ/mol. Phải ra như thế, vì mô hình được làm bằng con số này.

60 phần trăm đã phản ứng nghĩa là còn 40 phần trăm. Vậy $kt = \ln(1/0{,}4) = 0{,}916$.

| Nhiệt độ, °C | Thời gian, s | Chiều dài ở 100 m/s |
| ---: | ---: | ---: |
| 800 | 0,35 | 35 m |
| 850 | 0,091 | 9,1 m |
| 900 | 0,026 | 2,6 m |

Một ngôi nhà, một chiếc xe buýt và một chiếc xe hơi. Một trăm độ làm ống ngắn đi hơn mười lần. Trong nhà máy của mô hình đã công bố, một ống đi qua lửa hai lần, mỗi lần khoảng 10 m [@xu2024]. Ở đó khí còn cần một quãng đường để nóng lên nữa.

## Đường thẳng không nói gì {#sec:crk-line-does-not-say}

Ở 800 °C và 2 bar, cân bằng khi không có hơi nước đứng ở 59 phần trăm. Vậy ở đó ethane khô không bao giờ đến được 60 phần trăm, dù ống dài bao nhiêu. Với nửa phân tử hơi nước cho mỗi ethane, nó đi được đến 65 phần trăm. Mức ấy chỉ trên 60 một chút, và ở đó đường quay lại rất mạnh. Vì vậy ống phải dài hơn 35 m. Dài hơn bao nhiêu? @eq:crk-first-order không nói được. Hình động @fig:crk-stop-in-time thì nói được: ở 800 °C, với hơi nước và muội của nó, cần khoảng 0,59 s. Đó là 59 m.

Và còn một điều đáng ngờ nữa. Khí có ở 850 °C suốt cả đường đi không? Nó vào ở 600 °C. Nó nóng dần trên đường, và phản ứng ăn mất một phần nhiệt khá lớn. Một kĩ sư cắt ống thành những đoạn ngắn và tính lần lượt từng đoạn. Ý tưởng cũng giống ý tưởng của bạn, chỉ tốn giấy hơn.
