---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/11-graphs/summary.md
source_hash: 8695f66c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một dòng chữ cái đi vào, và bốn câu trả lời đi ra: các láng giềng, công thức, các vòng, và hai dòng có thể là một phân tử hay không. @fig:gph-summary vẽ con đường ấy.

::: figure fig:gph-summary {fig=f5-11-summary-graphs width=1}
Từ dòng đến các danh sách, và từ các danh sách đến các câu trả lời, kèm mục mà mỗi bước được làm.
:::

1. *Một phân tử là hai danh sách.* Một danh sách có các nguyên tử với số của chúng, danh sách kia có các liên kết ghi thành từng cặp (@def:gph-graph). Số thì đặt tuỳ ý. Trong các danh sách không có hình dạng nào.
2. *Đọc một dòng bằng một ngón tay, một cái chồng và một chỗ chờ.* Chồng dành cho các dấu ngoặc, chỗ chờ dành cho các chữ số (@alg:gph-read). Những hydrogen không ai viết ra được điền vào theo số liên kết thường gặp (@alg:gph-fill).
3. *Số vòng là số liên kết trừ số nguyên tử cộng số mảnh.* Bạn lấy đi liên kết nào trước cũng không quan trọng (@thm:gph-ring-count). Một liên kết nằm trong vòng khi bỏ nó đi mà không có gì rời ra.
4. *Chứng minh khác nhau thì dễ, chứng minh là một thì khó.* Muốn nói "khác nhau", chỉ cần một nhãn không khớp (@alg:gph-refine). Muốn nói "là một", bạn cần một bạn cặp cho mỗi nguyên tử, và "không tìm thấy chỗ khác nhau" không phải là chứng minh.

## Công thức

| Công thức | Dùng để làm gì | Khi nào nó hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $R = E - V + P$ | số vòng tính từ hai danh sách | khi danh sách thiếu một liên kết, hoặc coi $P$ bằng 1 với một muối |
| $E = V - P$ | một phân tử không có vòng; số liên kết của một đường đi | ngay khi có một vòng khép lại |
| số hydrogen = số thường gặp − số liên kết | công thức phân tử từ một dòng | với các nguyên tử mang điện tích, và với những trường hợp ít gặp |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $V$ | số nguyên tử không kể hydrogen | @sec:gph-take-away |
| $E$ | số liên kết giữa chúng; một liên kết đôi đếm một lần | @sec:gph-take-away |
| $P$ | số mảnh không nối với nhau | @sec:gph-two-pieces |
| $R$ | số vòng | @thm:gph-ring-count |
| `*Molecule`, `&m` | chính phân tử ấy chứ không phải một bản sao | @sec:gph-card-in-go |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và ngày mai mới trả lời. Trong ngoặc là mục để bạn quay lại xem.

1. Vì sao mỗi liên kết đứng hai lần trong bảng láng giềng? (@sec:gph-neighbours)
2. Vì sao dấu ngoặc cần một cái chồng, còn chữ số cần một ngăn riêng? (@sec:gph-finger)
3. Khi nào chương trình từ chối một dòng, và khi nào nó điền đầy một dòng sai mà không nói một lời? (@sec:gph-rule-ends)
4. Làm sao 28 và 31 thành 4? (@ex:gph-rings)
5. Vì sao cái lồng có bốn mặt mà chỉ có ba vòng? (@sec:gph-eye)
6. "Không tìm thấy chỗ khác nhau" chứng minh được điều gì? (@sec:gph-no-difference)
