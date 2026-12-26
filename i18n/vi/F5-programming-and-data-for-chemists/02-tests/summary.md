---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/02-tests/summary.md
source_hash: 3b2b6adf
translator: agent:vi-2026-12
reviewed_by: ""
---

Tám đèn xanh, và tám chương trình sai. @fig:tst-summary có những câu hỏi làm cho một đèn xanh đáng giá.

::: figure fig:tst-summary {fig=f5-02-summary-tests width=1}
Năm câu hỏi trước khi bạn tin một con số. Mỗi câu là một loại bài kiểm thử.
:::

1. *Ta chọn một bài kiểm thử theo cái lỗi mà nó sẽ làm lộ.* Mỗi quy tắc một bài, mỗi biên một bài, mỗi thông báo một đầu vào sai (@alg:tst-choose). Nước không làm lộ gì, vì không thứ gì có thể hỏng chạm đến nó.
2. *Xanh thì yếu, đỏ thì mạnh.* Một đèn xanh chỉ nói về đầu vào này (@law:tst-green-is-weak). Một trăm bài cùng một kiểu là một bài.
3. *Hãy hỏi hai số có gần nhau không, đừng hỏi chúng có bằng nhau không.* Lấy dung sai là một tỉ lệ của số mong muốn. Nó phải rộng hơn sai số làm tròn và hẹp hơn lỗi nhỏ nhất mà bạn muốn thấy (@def:tst-near).
4. *Khi không ai biết đáp án, bạn vẫn biết điều gì đó về nó.* Có cái phải giữ nguyên, có cái thay đổi theo cách đã biết, có một giới hạn mà ở đó bạn biết đáp án, hoặc có cách thứ hai dẫn đến nó (@fig:tst-four).
5. *Hãy kiểm thử chính các bài kiểm thử.* Cài một lỗi và tìm đèn đỏ. Một lỗi sống sót cho bạn biết còn thiếu bài nào (@sec:tst-survivor).

Những câu hỏi này không chỉ dành cho chương trình. Trong phòng thí nghiệm, một phương pháp mới nhận một mẫu đã biết hàm lượng, và một mẫu không có chất ấy. Có người đo một mẫu hai lần, bằng hai cách. Đó cũng là những bài kiểm thử ấy, làm bằng đồ thuỷ tinh.

## Công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ------------------------ | ------------------------ | ------------------------ |
| $\lvert\text{got} - \text{want}\rvert \le s \times \lvert\text{want}\rvert$ | hỏi một số tính ra có gần số mong muốn không | khi số mong muốn là 0; khi ấy bạn cần một độ lớn có đơn vị |
| sai số của một tổng $\le n \times u \times S$, gần đúng | tổng của $n$ số dương có thể gom lại bao nhiêu sai số làm tròn | khi có những số mang dấu trừ và tổng trở nên nhỏ |
| $f(\text{before}) = f(\text{after})$ | kiểm thử một chương trình không có bảng đáp án | với một lỗi không làm $f$ thay đổi, như hai cái tên đổi chỗ |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $s$ | dung sai, một tỉ lệ không có đơn vị | @sec:tst-near |
| $u$ | tỉ lệ lớn nhất mà một lần làm tròn thay đổi, $1{,}1 \times 10^{-16}$ với `float64` | @sec:tst-gaps |
| `==`, `!=` | bằng; không bằng | @sec:tst-equal |
| `t.Errorf` | bật đèn đỏ và in ra dòng chữ | @sec:tst-what |
| `struct` | một cái hộp có các ngăn mang tên | @sec:tst-cases |

## Sáu câu hỏi cho ngày mai

Gấp sách lại, và trả lời chúng sau một ngày. Mục cần đọc lại nằm trong ngoặc.

1. Vì sao nước không tìm ra lỗi nào trong tám lỗi? (@sec:tst-table)
2. Chương trình nào cũng cần ba loại đầu vào nào để kiểm thử? (@sec:tst-choose)
3. Vì sao trong máy, 0,1 cộng 0,2 không phải là 0,3? (@sec:tst-equal)
4. Bạn tìm một dung sai từ hai phía nào? (@sec:tst-which)
5. Bốn câu hỏi nào giúp bạn khi không có bảng đáp án? (@sec:tst-four-questions)
6. Mọi đèn đều xanh. Làm sao bạn biết điều đó có ý nghĩa gì không? (@sec:tst-plant)
