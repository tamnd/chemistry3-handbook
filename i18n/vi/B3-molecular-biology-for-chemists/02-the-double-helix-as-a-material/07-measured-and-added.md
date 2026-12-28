---
title: Số đo được và số cộng lại
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/07-measured-and-added.md
source_hash: e2bcb376
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi.

## Câu hỏi {#sec:dhm-added-question}

Bạn có một quy tắc với mười loại bậc, và có những chuỗi xoắn mà người ta đã đo. Hai ý tưởng thi với nhau. Ý thứ nhất nói: hãy đếm các liên kết hydrogen, và liên kết nào cũng đáng giá như nhau. Ý thứ hai nói: hãy cộng các bậc. Ý nào đến gần hơn? Tôi đoán rằng ý tốt hơn lệch khoảng ______ kJ/mol.

::: lab lab:dhm-steps-and-measured (Số đo được và số cộng lại) {kind=data data=B3/short-helices}

Tám chuỗi xoắn ngắn này lấy từ một bảng trong một bài báo mở [@yushin2023]. Bảng chỉ in một mạch, từ 5′ đến 3′. Mạch kia là mạch bạn đúng của nó. Mọi giá trị đều cho 37 °C và đã được đổi từ kcal sang kJ.

| Chuỗi xoắn | Số chữ | Liên kết hydrogen | $\Delta G^\circ$ đo được, kJ/mol |
| --- | ---: | ---: | ---: |
| CACAG | 5 | 13 | −15,1 |
| AGCCG | 5 | 14 | −23,0 |
| AGTTGC | 6 | 15 | −23,9 |
| GCCTGC | 6 | 17 | −27,2 |
| AATTGGAC | 8 | 19 | −28,9 |
| CAAATAAAG | 9 | 20 | −27,2 |
| GCACCGAC | 8 | 22 | −42,7 |
| ACATTATTATTACA | 14 | 30 | −46,4 |

**Việc của bạn.**

1. **Tự đếm một lần.** Hãy kiểm tra 19 liên kết hydrogen của AATTGGAC.
2. **Ý thứ nhất.** Với mỗi dòng, chia giá trị đo được cho số liên kết. Nếu ý này đúng, cả tám con số phải bằng nhau. Chúng có bằng nhau không?
3. **Một cặp dòng.** Tìm hai chuỗi xoắn có cùng giá trị đo được. Chúng có bao nhiêu liên kết?
4. **Ý thứ hai.** Cộng các bậc cho CACAG, GCCTGC, CAAATAAAG và GCACCGAC. Hãy dùng bảng của @sec:dna-sum, hoặc đọc @fig:dhm-ten-steps. Rồi cộng thêm 4,05 kJ/mol cho mỗi đầu có G hoặc C, và 4,31 cho mỗi đầu có A hoặc T.
5. **Các độ lệch.** Viết "số cộng lại trừ số đo được" cho bốn dòng ấy. Độ lệch lớn nhất là bao nhiêu?
6. **Một trọng tài công bằng.** Bài báo cho sai số khoảng 8 phần trăm với một năng lượng Gibbs đo được. Với −27,2 kJ/mol thì đó là bao nhiêu? Độ lệch lớn nhất của bạn có phải là thất bại của quy tắc không?
:::

## Hãy so sánh {#sec:dhm-added-compare}

::: figure fig:dhm-data {fig=b3-02-data-measured-and-added width=1}
Mười lăm chuỗi xoắn của bảng, tức mọi chuỗi có hai mạch khác nhau. Bên trái là giá trị đo được theo số liên kết hydrogen, với đường thẳng tốt nhất đi qua số không. Bên phải là giá trị đo được theo tổng các bậc, với đường thẳng mà trên đó hai số bằng nhau. Các dấu trừ được bỏ đi. Dữ liệu: Yushin và cộng sự 2023, CC BY 4.0; đã đổi sang kJ/mol và thêm các tổng.
:::

*Bước 1.* AATTGGAC có năm cặp A với T và ba cặp G với C: $5 \times 2 + 3 \times 3 = 19$.

*Bước 2.* Từ dòng đầu đến dòng cuối: 1,2; 1,6; 1,6; 1,6; 1,5; 1,4; 1,9 và 1,5 kJ/mol. Số nhỏ nhất và số lớn nhất hơn kém nhau 1,7 lần.

*Bước 3.* GCCTGC và CAAATAAAG đều có −27,2 kJ/mol, với 17 và với 20 liên kết. Chuỗi có *ít* liên kết hơn và ít chữ hơn lại chắc bằng chuỗi kia.

*Bước 4.* CACAG: $-6{,}12 - 6{,}09 - 6{,}12 - 5{,}40 = -23{,}73$, và tính cả hai đầu thì −15,6. Cũng như thế, GCCTGC cho −29,8, CAAATAAAG cho −26,6 và GCACCGAC cho −41,8 kJ/mol.

*Bước 5.* Các độ lệch là −0,6; −2,6; +0,6 và +0,9 kJ/mol. Độ lệch lớn nhất là của GCCTGC.

*Bước 6.* Tám phần trăm của 27,2 là 2,2 kJ/mol. Độ lệch 2,6 chỉ lớn hơn một chút. Vậy từ dòng này, không ai nói được rằng quy tắc sai.

Với cả mười lăm chuỗi xoắn, độ lệch điển hình là 1,3 kJ/mol khi dùng các bậc và 5,6 khi dùng các liên kết. *Một tổng theo các cặp kề nhau tốt hơn việc đếm liên kết đến bốn lần.* Dù vậy, hình bên trái không phải là một đám mây không hình thù. Nhiều liên kết hơn thì đi cùng với chắc hơn, vì nhiều liên kết hơn cũng có nghĩa là nhiều tấm hơn.

## Những con số này không làm được điều gì {#sec:dhm-added-limits}

Chúng không cho bạn biết *vì sao* một bậc đáng giá chừng ấy. Một bảng các bậc là một lời mô tả tốt, còn các lí do là những lí do ở @sec:dhm-one-cut. Bài báo không nói các chuỗi xoắn được đo trong bao nhiêu muối. Chúng tôi lấy bảng cho 1 mol/L, và sự khớp nhau khá tốt cho thấy rằng ở đó có nhiều muối. Và tám hay mười lăm chuỗi xoắn ngắn là một mẫu nhỏ. Bản thân quy tắc dựa trên 108 chuỗi.
