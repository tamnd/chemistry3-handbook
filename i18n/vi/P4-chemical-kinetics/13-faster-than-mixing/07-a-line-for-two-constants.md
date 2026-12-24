---
title: Hai hằng số từ năm đường cong
source: content/P4-chemical-kinetics/13-faster-than-mixing/07-a-line-for-two-constants.md
source_hash: 5162d576
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng bên dưới, một cây bút chì và một cây thước, hoặc một bảng tính. Các bản ghi do một chương trình tính ra cho cuốn sách này, có cộng thêm sai số khoảng một phần trăm lấy từ một danh sách cố định. Ở đây không có gì được đo.

## Câu hỏi

Một hỗn hợp $\ce{A + B <=> C}$ đang ở trạng thái nghỉ. Có người cho nó một cú đẩy nhỏ và ghi lại tín hiệu đi về trạng thái nghỉ mới ra sao. Việc này được làm với năm hỗn hợp. Bạn có tìm được cả hai hằng số tốc độ từ năm bản ghi không? Và có đúng cơ chế là $\ce{A + B <=> C}$ không?

::: lab lab:jum-water (Hai hằng số từ năm bản ghi) {kind=activity materials=none}

Khoảng cách đến trạng thái nghỉ mới, tính bằng phần trăm của cú đẩy:

| Hỗn hợp | 2 µs | 4 µs | 8 µs | 12 µs | 16 µs | 24 µs |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 95 | 88 | 79 | 71 | 61 | 49 |
| 2 | 91 | 86 | 73 | 61 | 53 | 39 |
| 3 | 89 | 80 | 61 | 49 | 39 | 23 |
| 4 | 81 | 68 | 45 | 30 | 21 | 9 |
| 5 | 71 | 48 | 24 | 12 | 5 | 1 |

Và các lượng ở trạng thái nghỉ mới, tính bằng µmol/L:

| Hỗn hợp | [A] | [B] | [C] |
| --- | --- | --- | --- |
| 1 | 2,0 | 3,0 | 0,60 |
| 2 | 4,0 | 6,0 | 2,4 |
| 3 | 8,0 | 12 | 9,6 |
| 4 | 16 | 24 | 38,4 |
| 5 | 30 | 50 | 150 |

::: figure fig:jum-data-lab-water {fig=p4-13-data-lab-water width=1}
Năm bản ghi, trên trục thường. Tính ra cho cuốn sách này, có nhiễu. Hỗn hợp 1 chậm nhất.
:::

**Việc của bạn.**

1. **Năm thời gian.** Hãy vẽ logarit tự nhiên của số phần trăm theo thời gian. Kẻ một vạch thẳng qua mỗi bản ghi, từ $\ln 100$ ở thời điểm không, và đọc $\tau$. Hãy bỏ những gì thấp hơn 8 phần trăm, và nói vì sao.
2. **Một vạch thẳng.** Hãy tính $1/\tau$ và vẽ nó theo $[\mathrm{A}] + [\mathrm{B}]$. Hãy đọc độ dốc và tung độ gốc.
3. **Hằng số cân bằng, hai lần.** Một lần từ $k_1/k_{-1}$, và một lần từ các lượng lúc nghỉ, $[\mathrm{C}]/([\mathrm{A}][\mathrm{B}])$. Chúng có khớp nhau không?
4. **Một cách nhanh.** Chỉ lấy điểm ở 8 µs của mỗi bản ghi. Bạn đi được đến đâu?

:::

**Thêm một câu hỏi, về nước.** Một bản ghi của nước tinh khiết ở 25 °C cho $\tau$ = 36 µs. Chỉ có một hỗn hợp, nên không kẻ được vạch thẳng nào. Vì sao bạn vẫn lấy được một hằng số tốc độ? Hãy tìm nó.

## So sánh

Hãy làm phần của mình trước. Đây là những gì chúng tôi đọc được.

| Hỗn hợp | $[\mathrm{A}] + [\mathrm{B}]$, µmol/L | $\tau$, µs | $1/\tau$, 1/s | $\tau$ chỉ từ 8 µs |
| --- | --- | --- | --- | --- |
| 1 | 5 | 33,5 | 29 900 | 33,9 |
| 2 | 10 | 25,2 | 39 700 | 25,4 |
| 3 | 20 | 16,6 | 60 200 | 16,2 |
| 4 | 40 | 10,0 | 100 000 | 10,0 |
| 5 | 80 | 5,6 | 179 000 | 5,6 |

- **Vì sao bỏ những số nhỏ?** Sai số bằng một phần trăm của cú đẩy không hại gì ở mức 80. Ở mức 5, nó là một phần năm của giá trị, và logarit biến nó thành một bước lớn (@law:hon-weight-of-a-log).
- **Đường thẳng** có độ dốc $2{,}0 \times 10^{9}$ L/(mol s) và bắt đầu ở 20 000 mỗi giây. Chương trình đã đưa vào đúng hai số này.
- **Hằng số cân bằng** lấy từ các thời gian là $2{,}0 \times 10^{9}/(2{,}0 \times 10^{4})$ = 100 000 L/mol. Lấy từ các lượng, nó là $0{,}60 \times 10^{-6}/(2{,}0 \times 10^{-6} \times 3{,}0 \times 10^{-6})$ = 100 000 L/mol, và giống nhau ở cả năm hỗn hợp.
- **Cách nhanh** ở đây thì tốt. Nó cần một con số mà bạn đã biết, là độ lớn của cả cú đẩy. Nếu con số này sai mười phần trăm thì $\tau$ nào cũng sai theo, còn một đường thẳng qua nhiều điểm sẽ làm lộ ra điều đó.
- **Câu hỏi về nước.** Nước là hỗn hợp của chính nó, và $k_{-1}$ của nó nhỏ đến mức đường thẳng đi qua điểm không. Một điểm và điểm không thì thành một đường thẳng: $1/(36 \times 10^{-6} \times 2{,}0 \times 10^{-7}) = \qty{1.4e11}{L/(mol.s)}$ (@ex:jum-water).

**Dữ liệu loại trừ điều gì.** Một chất duy nhất biến thành một chất khác rồi trở lại, tức là không cần ai gặp ai. Khi ấy thời gian của nó sẽ như nhau ở cả năm hỗn hợp, mà ở đây nó đi từ 34 xuống 6 µs.

**Dữ liệu không nói được điều gì.** Chúng không cho biết C có phải là một chất hay không. Nếu C có hai dạng biến đổi qua lại nhanh hơn mọi thứ ở đây thì đường thẳng trông vẫn y như thế. Và các lượng lúc nghỉ không nói gì về thời gian: một hỗn hợp có cả hai hằng số nhỏ hơn một trăm lần vẫn có đúng bảng các lượng ấy.
