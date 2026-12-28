---
title: Tóm tắt
source: content/Q2-computational-chemistry/04-finding-the-minimum/summary.md
source_hash: "7f24330e"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chuyến đi đến hình dạng tốt nhất có ba phần: chỗ xuất phát do bạn chọn, chuyến đi do chương trình làm, và một phép thử mà không ai được phép bỏ qua (@fig:min-summary).

::: figure fig:min-summary {fig=q2-04-summary-start-walk-test width=1}
Cả chương trên một trang: xuất phát, đi, dừng, thử, và tên của phương pháp.
:::

- *Ngọn đèn.* Mỗi lúc, một chương trình biết một độ cao và $3N$ độ dốc (@def:min-gradient). Tất cả độ dốc cùng nhau tốn chừng bằng vài năng lượng.
- *Chuyến đi đơn giản.* Đi ngược với độ dốc (@law:min-steepest). Hướng cứng nhất giới hạn bước đi, còn hướng mềm nhất cần một bước dài. Vì thế chuyến đi chậm trong một thung lũng hẹp.
- *Chuyến đi biết học.* Hai độ dốc cho một độ cong. Từ những ghi chép về các bước của chính nó, chương trình dựng một bảng độ cong và nhảy đến đáy của cái bát mà nó đoán (@law:min-learned).
- *Ngôn ngữ.* Độ dài, góc và độ xoắn phân biệt cứng với mềm trước khi chuyến đi bắt đầu (@def:min-internal).
- *Lúc dừng.* Độ dốc, bước đi và thay đổi của năng lượng nằm dưới các mốc của mình. Theo một hướng mềm, các mốc ấy có thể quá rộng (@ex:min-left-over).
- *Phép thử.* Mọi độ cong phải lớn hơn không (@def:min-minimum). Một chỗ xuất phát đối xứng có thể kết thúc trên một sống núi, với các lực bằng không.
- *Hai người chủ.* Điểm kết thúc thuộc về chỗ xuất phát (@law:min-near) và thuộc về phương pháp. Hãy viết "cực tiểu của HF/def2-TZVP, đi đến từ chỗ xuất phát này".

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $\mathbf s = -t\,\mathbf g$ | @eq:min-steepest | luôn xuống dốc nếu $t$ nhỏ; đứng yên nếu $t < 2/b$ với độ cong lớn nhất $b$ |
| $b = (g' - g)/s$ | @eq:min-two-slopes | độ cong gần như không đổi dọc theo cả bước |
| $\mathbf s = -\mathsf B^{-1}\mathbf g$ | @eq:min-newton | vùng đất là một cái bát; trên sống núi thì nó dẫn lên trên |
| $\mathsf B\,\mathbf s = \Delta\mathbf g$ | @eq:min-secant | một đòi hỏi đối với phỏng đoán, chỉ cho bước cuối cùng |
| $\Delta x = g/b$, $\Delta E = g^2/2b$ | @eq:min-left-over | gần đáy, dọc theo một hướng chính |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $\mathbf x$ | danh sách mọi toạ độ, bohr | @sec:min-lamp |
| $\mathbf g$ | gradient, tức là các độ dốc, $E_\mathrm{h}$/bohr | @def:min-gradient |
| $\mathbf F$ | lực, $-\mathbf g$, $E_\mathrm{h}$/bohr | @def:min-gradient |
| $\mathbf s$ | bước đi, bohr | @law:min-steepest |
| $t$ | thừa số của bước đi, bohr²/$E_\mathrm{h}$ | @law:min-steepest |
| $b$, $\mathsf B$ | độ cong và bảng các độ cong, $E_\mathrm{h}$/bohr² | @def:min-hessian |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Ở một cấu trúc, chương trình biết gì về mặt thế năng, và không biết gì? (@sec:min-lamp)
2. Hướng nào định ra bước dài nhất, và hướng nào định ra số bước? (@sec:min-how-long)
3. Làm sao người đi bộ học được một độ cong mà không phải trả tiền cho nó? (@sec:min-learned)
4. Vì sao một cú xoắn lại khó chịu khi viết bằng $x$, $y$ và $z$? (@sec:min-names)
5. Một chuyến đi đã đứng yên. Bạn còn cần phép tính nào nữa, và kết quả phải ra sao? (@sec:min-all-up)
6. Hãy nêu tên hai người chủ của một cực tiểu. (@sec:min-of-a-method)
