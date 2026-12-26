---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/summary.md
source_hash: b18bd529
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai lớp nằm trong một bồn. Trước hết hãy hỏi lớp nào có những gì, rồi hỏi mỗi lớp có bao nhiêu. @fig:fls-summary-split đặt cả hai câu hỏi lên một trang.

::: figure fig:fls-summary-split {fig=t1-07-summary-split width=1}
Cả chương trên một tấm thẻ: cái bồn với ba dòng, thấu kính với một điểm và hai cánh tay, và ba câu hỏi theo thứ tự bạn hỏi chúng.
:::

- *Hai lớp có cùng nhiệt độ và cùng áp suất, nhưng có hai thành phần.* Hơi giàu chất dễ rời đi hơn (@sec:fls-count).
- *Chất nào dễ rời đi hơn* thì nhìn vào bảng áp suất hơi (@sec:fls-who-leaves).
- *Tỉ số* $K_\mathrm{J}$ là phần trong hơi chia cho phần trong chất lỏng. Nó đến từ một phép đo, không đến từ phép cân bằng nào (@sec:fls-ratio).
- *Phân tử giống nhau* thì áp suất nằm trên đường thẳng nối hai chất tinh khiết (@rem:fls-line). Nếu chúng không giống nhau, trước hết hãy hỏi số đo (@sec:fls-how-good).
- *Hỗn hợp sôi suốt một quãng.* Quãng ấy bắt đầu ở bọt đầu tiên và kết thúc ở giọt cuối cùng (@def:fls-bubble-point).
- *Trong thấu kính,* một điểm là cả cái bồn, và hai đầu của đoạn thẳng qua nó là hai lớp. Cánh tay ở phía đối diện mới tính (@sec:fls-two-arms).
- *Bay hơi tức thời* là một cái bồn với một dòng nguyên liệu, một dòng hơi và một dòng chất lỏng (@def:fls-flash). Chữ "flash" không có lửa (@mis:fls-flash-is-fire).
- *Một phương trình* cho bạn phần hơi. Vế trái của nó đi xuống suốt, nên số đoán nào cũng cho bạn biết phải đi hướng nào (@thm:fls-split).
- *Bình gas cho đi propane trước,* nên áp suất của nó giảm trong khi nó cạn (@ex:fls-cold-cartridge). Không ai làm ấm nó. Cách đối phó với trời lạnh là một hỗn hợp khác.
- *Hình vẽ ấy dùng được cả ở nơi khác:* cho nước muối đang sôi (@sec:fls-brine) và cho biển đang đóng băng (@sec:fls-sea-ice).
- *Một bồn không tách hẳn được một hỗn hợp.* Nhiều bồn thì được, nếu chất lỏng nào cũng quay trở lại (@sec:fls-three-tanks).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ------------------------------------- | ---------------------------------- | ---------------- |
| $x_\mathrm{J}$, $y_\mathrm{J}$, $z_\mathrm{J}$ | phần của J trong chất lỏng, trong hơi, trong nguyên liệu | @sec:fls-ratio |
| $\beta$ | phần nguyên liệu đã thành hơi | @sec:fls-two-arms |
| $K_\mathrm{J} = y_\mathrm{J}/x_\mathrm{J}$ | tỉ số của J giữa hai lớp | @eq:fls-ratio |
| $p = x_\mathrm{A} p_\mathrm{A}^* + x_\mathrm{B} p_\mathrm{B}^*$ | áp suất phía trên các phân tử giống nhau | @eq:fls-line |
| $K_\mathrm{J} = p_\mathrm{J}^*/p$ | tỉ số, nếu đường thẳng đúng | @eq:fls-k-line |
| $p_\mathrm{bubble} = z_\mathrm{A} p_\mathrm{A}^* + z_\mathrm{B} p_\mathrm{B}^*$ | bọt đầu tiên | @eq:fls-bubble |
| $1/p_\mathrm{dew} = z_\mathrm{A}/p_\mathrm{A}^* + z_\mathrm{B}/p_\mathrm{B}^*$ | giọt cuối cùng | @eq:fls-dew |
| $\beta = (z - x)/(y - x)$ | hai cánh tay | @eq:fls-arms |
| $\displaystyle\sum_\mathrm{J} \frac{z_\mathrm{J}(K_\mathrm{J} - 1)}{1 + \beta(K_\mathrm{J} - 1)} = 0$ | phương trình tách | @eq:fls-split |

## Năm câu hỏi cho ngày mai

Hãy trả lời khi đã gấp sách, sau một ngày. Nếu câu nào không ra, hãy trở lại mục ghi trong ngoặc.

1. Hai bình gas nặng bằng nhau, và một bình không cho khí trong tuyết. Có thể khác nhau ở điều gì? (@sec:fls-empties)
2. Vì sao bọt đầu tiên giàu chất dễ rời đi hơn chất lỏng đã sinh ra nó? (@sec:fls-count)
3. Với một cái bồn có hai chất, các phép cân bằng cho bao nhiêu chìa khoá, và những chìa còn lại đến từ đâu? (@sec:fls-one-tank-three-streams)
4. Số đoán của bạn cho vế trái lớn hơn 0. Bạn cần nhiều hơi hơn hay ít hơn? (@sec:fls-guess)
5. Lớp nào không nhận muối, khi nước biển sôi và khi nó đóng băng? (@sec:fls-brine và @sec:fls-sea-ice)
