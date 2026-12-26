---
title: Mười ba nhiệt độ
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/05-thirteen-temperatures.md
source_hash: 728ea434
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây và một bảng tính, hoặc một máy tính bỏ túi và một chút kiên nhẫn. Chương này không có bài thực hành ở nhà. Điện áp của một cái pin làm trong bếp thay đổi vì vết bẩn trên kim loại nhiều hơn là vì mười độ, nên nó chẳng dạy bạn được gì về entropy.

## Câu hỏi {#sec:ent-the-question}

Từ mười ba điện áp, bạn biết được bao nhiêu về một phản ứng, và đầu nào của bảng giữ con số nào?

::: lab lab:ent-one-cell-many-temperatures (Một cái pin, nhiều nhiệt độ) {kind=data data=P2/bates-bower-1954 materials=none}

Bảng ghi điện áp chuẩn của pin hydrogen với silver chloride [@bates1954]. Hydrogen có áp suất 1 atm.

| $t$, °C | $E^\circ$, mV | $t$, °C | $E^\circ$, mV |
| --- | --- | --- | --- |
| 0 | 236,55 | 35 | 215,65 |
| 5 | 234,13 | 40 | 212,08 |
| 10 | 231,42 | 45 | 208,35 |
| 15 | 228,57 | 50 | 204,49 |
| 20 | 225,57 | 55 | 200,56 |
| 25 | 222,34 | 60 | 196,49 |
| 30 | 219,04 | | |

**Với máy tính bỏ túi.** Ba hàng là đủ.

1. Lấy các hàng 10, 25 và 40 °C. Độ dốc ở 25 °C là điện áp cuối trừ điện áp đầu, chia cho 30 K. Tính $\Delta S^\circ$.
2. Độ cong là $(E_{10} + E_{40} - 2E_{25})/(15\ \text{K})^2$. Tính $\Delta C_p^\circ$ bằng @eq:ent-heat-capacity.
3. Tính $\Delta G^\circ$ và $\Delta H^\circ$ ở 25 °C.

**Với bảng tính.** Lấy mọi hàng.

4. Khớp một đường thẳng. Vẽ phần còn lại. Bạn có thấy cái cung không?
5. Khớp một đường cong bậc hai theo $x = t - 25$ °C. Tính bốn đại lượng ở 25 °C.
6. Trước khi làm tiếp, hãy viết ra đại lượng nào sẽ xê dịch nhiều nhất khi bạn bỏ một đầu của bảng.
7. Bỏ 0, 5 và 10 °C rồi khớp lại. Sau đó thay vào đấy, hãy bỏ 50, 55 và 60 °C.
8. Cộng 1 mV vào một điện áp do bạn chọn. Những đại lượng nào nhận ra điều đó?
:::

Hãy tự làm trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh {#sec:ent-compare}

**Ba hàng.** Độ dốc là $(212{,}08 - 231{,}42)/30 = \qty{-0.6447}{mV/K}$, nên $\Delta S^\circ = \qty{-62.2}{J/(K.mol)}$. Độ cong là $-1{,}18/225 = -0{,}00524$ mV/K², nên $\Delta C_p^\circ = \qty{-151}{J/(K.mol)}$. Với $\Delta G^\circ = -21{,}45$ bạn được $\Delta H^\circ = \qty{-40.0}{kJ/mol}$. Ba hàng và một máy tính bỏ túi chỉ lệch các bảng chưa đến một phần trăm, trừ độ cong.

**Mọi hàng.** Ở 25 °C, bốn đại lượng là −21,46 kJ/mol, −62,0 J/(K mol), −39,9 kJ/mol và −162 J/(K mol).

::: figure fig:ent-ends-left-out {fig=p7-06-ends-left-out width=1}
Entropy và nhiệt dung ra sao khi bỏ đi vài hàng. Mỗi chấm là một lần khớp bậc hai mới. Hai đường là các giá trị lấy từ cả mười ba hàng. Tính từ [@bates1954].
:::

**Hai đầu.** Không có đầu lạnh, nhiệt dung là −151, và không có đầu nóng, nó là −172 J/(K mol). Entropy xê dịch 0,6 và 0,1 J/(K mol). Hai đầu kéo cong đường này, như hai tay bạn kéo hai đầu một cánh cung. Ở giữa bảng, không ai cảm thấy được độ cong.

**Một lần đọc sai.** Thừa 1 mV ở 0 °C thì nhiệt dung mất 25 trong 162 J/(K mol) của nó, và entropy xê dịch 1,1. Thừa 1 mV ở 30 °C thì entropy xê dịch 0,3.

::: figure fig:ent-entropy-with-temperature {fig=p7-06-entropy-with-temperature width=1}
Entropy của phản ứng lấy từ từng cặp hàng xóm trong bảng, cách nhau năm độ. Đường thẳng đến từ đường cong bậc hai. Các vạch cho biết chỗ sai nếu mỗi điện áp sai 0,03 mV. Tính từ [@bates1954].
:::

**Hàng xóm.** Bạn cũng có thể bỏ qua phép khớp và lấy từng cặp hàng xóm. Cách này cho mười hai entropy, từ −47 ở đầu lạnh đến −79 J/(K mol) ở đầu nóng. Chúng nhảy vài đơn vị, vì 0,03 mV trên 5 K đã là 0,8 J/(K mol). Đường cong đáng công làm: nó để cho mọi hàng cùng nói về một con số.

Mười ba điện áp này có bị làm trơn dọc theo nhiệt độ không? Trang giấy của Chương 5 đã được làm trơn, nên hỏi thế là phải. Ở đây các tác giả tính riêng từng nhiệt độ. Bên cạnh các giá trị ấy, họ in một công thức cho mọi nhiệt độ, và cho đến 60 °C hai bên lệch nhau nhiều nhất là 0,08 mV [@bates1954, Table 1]. Vậy những cú nhảy nhỏ trong @fig:ent-entropy-with-temperature đến từ công việc với những cái pin thật.

## Thay đổi một điều {#sec:ent-change-one-thing}

- Chỉ lấy bốn hàng: 0, 20, 40 và 60 °C. Bạn đi được đến đâu?
- Tính bốn đại lượng ở 50 °C thay vì 25 °C. Đại lượng nào thay đổi nhiều nhất tính theo phần trăm?
- Bảng còn đi tiếp: 187,82 mV ở 70, 178,73 ở 80, 169,52 ở 90 và 165,11 ở 95 °C. Đường cong của bạn có trúng các số này không? Điều đó nói gì về việc dùng một đường cong ở ngoài vùng số liệu của nó?
