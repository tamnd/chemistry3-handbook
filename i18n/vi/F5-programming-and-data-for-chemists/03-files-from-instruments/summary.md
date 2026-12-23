---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/summary.md
source_hash: f500b311
translator: agent:vi-2026-12
reviewed_by: ""
---

Thiết bị đưa cho bạn một đoạn chữ chứ không phải một bảng. Bảng là thứ bạn làm ra từ đoạn chữ ấy, bằng những quy tắc, và các quy tắc có thể sai. @fig:fil-summary có con đường từ ánh sáng đến một bảng mà người lạ dùng được.

::: figure fig:fil-summary {fig=f5-03-summary-files width=1}
Cả chương trong một dòng: nhìn, đọc, hỏi, sửa bằng một chương trình, và đặt một tấm thẻ bên cạnh.
:::

1. *Hãy nhìn trước khi tính.* Sáu câu hỏi tìm ra phần lớn lỗi: bao nhiêu dòng, mười dòng đầu, mười dòng cuối, dấu phân cách, giá trị nhỏ nhất và lớn nhất, và những trường không phải là số (@alg:fil-look-first).
2. *Chương trình đọc dừng lại khi không hiểu.* Nó nói dòng nào, cột nào và đã gặp gì (@sec:fil-stop). Trường trống là chỗ trống chứ không phải số không, và nó giữ chỗ của mình (@sec:fil-empty).
3. *Một dòng nén có thể mở bằng tay.* Mỗi mẩu bắt đầu bằng một chữ cái, và đó là chữ số đầu của nó. Các bước thì ngắn, nhưng một kí tự bị mất làm hỏng mọi thứ phía sau, và giá trị cuối có mặt để nhận ra điều đó (@sec:fil-one-lost).
4. *Tệp thô giữ nguyên.* Mỗi thay đổi là một chương trình đọc tệp cũ và ghi tệp mới, đếm những gì nó đã làm và kiểm tra kết quả (@law:fil-raw-stays). Điều tệp không nói thì ghi lên tấm thẻ, và điều bạn không biết thì để ngỏ (@def:fil-metadata).

Các quy tắc này đúng cho một chiếc cân cũng như cho một vệ tinh. Chúng tốn vài phút. Một kết quả dựa trên một tệp mà một chương trình hay giúp đã thay đổi có thể tốn cả năm.

## Công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ------------------------ | ------------------------ | ------------------------ |
| $N = (t_\text{cuối} - t_\text{đầu})/\Delta t + 1$ | phải có bao nhiêu dòng | nếu các bước không bằng nhau |
| $\Delta x = (x_\text{cuối} - x_\text{đầu})/(N - 1)$ | các vị trí x của một phổ chỉ ghi y | nếu thiết bị không đo với bước đều |
| $y_n = y_1 + \sum_{k=2}^{n} d_k$ | số đo tìm lại từ các bước, và phép kiểm tra ở cuối | nếu mất một dấu, mọi giá trị sau nó đều sai |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $N$ | số các số đo | @sec:fil-count-lines |
| $\Delta t$, $\Delta x$ | bước giữa hai số đo, theo đơn vị của cột | @sec:fil-count-lines |
| $d_k$ | bước từ số đo đứng trước đến số đo $k$ | @sec:fil-differences |
| `NaN` | một giá trị nói "không phải số", dấu của chúng ta cho chỗ trống | @sec:fil-empty |
| `YFACTOR` | số phải nhân vào mỗi số nguyên y | @sec:fil-jcamp |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời. Trong ngoặc là mục cần xem lại.

1. Sáu câu hỏi nào bạn đặt ra cho một tệp mới? (@sec:fil-six-questions)
2. Vì sao chương trình đọc nghiêm ngặt giúp bạn nhiều hơn chương trình dễ dãi? (@sec:fil-stop)
3. `3;;7` và `3;0;7` khác nhau ở đâu? (@sec:fil-empty)
4. Chữ `T` trong một dòng nén đếm cái gì? (@sec:fil-packing)
5. Ba ô nào của tấm thẻ hay bị quên nhất? (@sec:fil-card)
6. Làm sao chúng ta biết 13 thời điểm đã được sửa đúng? (@sec:fil-mended)
