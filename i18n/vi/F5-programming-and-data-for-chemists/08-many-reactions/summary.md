---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/08-many-reactions/summary.md
source_hash: 934082de
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phản ứng kết thúc bằng cơn bão trên màn hình, còn cái cốc thì yên lặng. Các phương trình đúng và chương trình đúng. Bước đi quá dài. @fig:mny-summary kể lại con đường của chương này trên năm tấm thẻ.

::: figure fig:mny-summary {fig=f5-08-summary-many width=1}
Từ danh sách các giai đoạn đến một lượt chạy mà bạn kiểm thử được.
:::

1. *Danh sách tự viết ra các phương trình.* Vế trái của một giai đoạn cho tốc độ của nó, và hai vế cùng cho các thay đổi. Bốn dòng quy tắc làm được việc này cho mọi danh sách (@alg:mny-network).
2. *Phần nhanh nhất cai quản bước đi.* Một bước chỉ nhìn vào điểm đầu của mình không được dài quá $2/\lambda$ (@der:mny-longest-step), kể cả khi phần nhanh đã xong từ lâu.
3. *Hãy nhìn từ điểm cuối.* Một bước lấy độ dốc ở điểm cuối thì phải giải một phương trình, và nó luôn êm (@der:mny-implicit). Êm không có nghĩa là chính xác.
4. *Hãy để chương trình chọn.* Một bước dài và hai nửa bước cho thấy sai số, và sai số chọn độ dài tiếp theo (@alg:mny-step-control). Dung sai là cho một bước, không phải cho đáp án.
5. *Hãy kiểm thử bằng tổng, và biết tổng không thấy được gì.* Mỗi giai đoạn đã cân bằng đều giữ đủ nguyên tử, dù các hằng số là bao nhiêu (@law:mny-atoms-stay). Một hằng số sai, một bước quá dài và một giai đoạn bị thiếu đều lọt qua bài kiểm thử này.

## Công thức

| Công thức | Dùng để làm gì | Khi nào thì hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $\mathrm{d}c_i/\mathrm{d}t = \sum_j \nu_{ij} r_j$ | từ danh sách các giai đoạn đến độ dốc của mỗi chất | khi một dòng của danh sách không phải là một giai đoạn mà là tổng của vài giai đoạn |
| $h < 2/\lambda$ | bước an toàn dài nhất tính từ điểm đầu, với tốc độ tắt lớn nhất $\lambda$ | nó hứa là êm, không hứa sai số nhỏ |
| $y_{n+1} = y_n/(1 + kh)$ | một bước nhìn từ điểm cuối, cho một sự phân huỷ | quá cao khi bước dài |
| $h_{\text{mới}} = 0{,}9\,h/\sqrt{m}$ | độ dài tiếp theo, khi sai số bằng $m$ lần mức bạn cho phép | chỉ dùng cho phương pháp mà sai số của một bước tăng theo $h^2$ |
| tốt nhất $= 2 \times$ (hai nửa) − (bước dài) | một đáp án tốt hơn mà không tốn thêm công | khi bước dài đến mức $h^2$ không còn quyết định |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $\nu_{ij}$ | thay đổi của chất $i$ trong giai đoạn $j$, không có đơn vị | @sec:mny-left-side |
| $r_j$ | tốc độ của giai đoạn $j$; ở đây là tỉ lệ mỗi giây, còn với không khí là số hạt trong 1 cm³ mỗi giây | @sec:mny-left-side |
| $h$ | độ dài của một bước theo thời gian, đơn vị s | @sec:mny-nine-seconds |
| $\lambda$ | tốc độ tắt của một cú đẩy nhỏ, đơn vị 1/s | @sec:mny-two-speeds |
| $m$ | sai số của một bước, đo bằng mức bạn cho phép, không có đơn vị | @sec:mny-tolerance |
| $x$ trong @eq:mny-sun | độ cao của Mặt Trời, từ 0 ở chân trời đến 1 ở đỉnh đầu | @sec:mny-air-day |
| `[][]float64` | một slice gồm các slice: một bảng có hàng và cột | @sec:mny-in-go |

## Sáu câu hỏi cho ngày mai

Gấp sách lại, và một ngày sau hãy trả lời. Trong ngoặc là mục để xem lại.

1. Vế nào của một giai đoạn cho tốc độ, và bạn cần cả hai vế để làm gì? (@sec:mny-left-side)
2. Tốc độ tắt là 1000 mỗi giây: một bước tính từ điểm đầu được dài bao nhiêu? (@sec:mny-longest)
3. Vì sao trong cơn bão tổng của mọi lượng vẫn đúng? (@sec:mny-why-so-late)
4. Vì sao một sự phân huỷ không bao giờ xuống dưới 0, nếu bạn nhìn từ điểm cuối? (@sec:mny-from-the-end)
5. Không có đáp án đúng, làm sao chương trình nhận ra một bước đã quá dài? (@sec:mny-two-halves)
6. Lỗi nào không bài kiểm thử nào tìm ra? (@sec:mny-air-blind)
