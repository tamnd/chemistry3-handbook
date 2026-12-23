---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/01-hello-water/summary.md
source_hash: 621c0f5f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một dòng chữ bảy kí tự đi vào, và một danh sách nguyên tử đi ra. @fig:hlo-summary vẽ con đường từ đầu này đến đầu kia.

::: figure fig:hlo-summary {fig=f5-01-summary-hello width=1}
Từ cái nhãn đến khối lượng trên một dòng, kèm theo chỗ trong chương nơi mỗi bước được thực hiện.
:::

1. *Chương trình là một công thức nấu ăn được làm theo đúng từng chữ.* Một giá trị có một cái tên và một kiểu. Trình biên dịch tìm ra những gì vi phạm quy tắc của ngôn ngữ, và nó không tìm ra một ý nghĩ sai (@mis:hlo-it-runs).
2. *Cắt trước, đếm sau.* Chữ hoa mở đầu một kí hiệu, và chữ thường viết tiếp kí hiệu ấy. Chữ số thì đọc cho đến khi hết. Chỗ vòng lặp kết thúc là nơi sinh ra nhiều lỗi lệch một nhất (@sec:hlo-slip).
3. *Dấu ngoặc cần một cái chồng.* Mỗi dấu mở ngoặc đặt một danh sách trống lên trên cùng. Mỗi dấu đóng ngoặc nhấc nó ra và cộng vào danh sách bên dưới, bao nhiêu lần thì con số của nó cho biết (@alg:hlo-parse). Các quy tắc không hề nói chồng được cao đến đâu.
4. *Đầu vào sai thì được trả lời bằng một câu.* Chương trình nói nó gặp gì, ở đâu, đáng lẽ phải là gì, và không bao giờ âm thầm sửa (@alg:hlo-error). Những gì nó đọc được vẫn có thể là vô nghĩa, vì nó không biết hoá học (@mis:hlo-it-knows).

Bạn có thể đem bốn điều này đến bất cứ văn bản nào mà một chương trình phải đọc: bảng số liệu của một máy đo, cấu trúc phân tử trong một tệp, các đỉnh của một phổ. Hãy cắt nó ra, giữ một cái chồng ở những chỗ thứ này nằm trong thứ kia, và nói cho người ta biết sai ở đâu.

## Công thức

| Công thức | Dùng để làm gì | Khi nào không dùng được |
| ------------------------ | ------------------------ | ------------------------ |
| $M = \sum_i n_i M_i$ | tính khối lượng mol từ các số đếm $n_i$ của một danh sách | một nguyên tố không có nguyên tử khối chuẩn, chẳng hạn technetium |
| $n\,(a + b) = n\,a + n\,b$ | con số sau dấu ngoặc, cho khối lượng và cho số đếm | với các tính chất không cộng lại được, như thể tích và màu sắc |
| $n \to 10\,n + d$ | đọc một số từ các chữ số $d$ của nó, hết chữ số này đến chữ số khác | khi con số dài quá sức chứa của hộp |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $M$ | khối lượng mol, g/mol | @sec:hlo-mass |
| $n_i$ | số nguyên tử của nguyên tố $i$ trong một đơn vị | @sec:hlo-mass |
| `int`, `float64` | số nguyên; số có phần thập phân, khoảng 16 chữ số | @sec:hlo-box |
| `string`, `rune` | một xâu kí tự; một kí tự dưới dạng con số | @sec:hlo-five-baskets |
| `error`, `nil` | điều không ổn, dưới dạng một giá trị; không có gì không ổn | @sec:hlo-error-value |

## Sáu câu hỏi cho ngày mai

Hãy gập sách lại, và một ngày nữa hãy trả lời. Trong ngoặc là mục để xem lại.

1. Trình biên dịch không chê gì. Bạn vẫn chưa biết điều gì? (@sec:hlo-break-it)
2. Làm sao chương trình phân biệt được `CO` với `Co`? (@sec:hlo-one-or-two)
3. Vì sao một danh sách không đủ cho một công thức có ngoặc? (@sec:hlo-pile)
4. Số 5 trong $\ce{CuSO4.5H2O}$ đếm cái gì, và đếm đến đâu? (@sec:hlo-number-in-front)
5. Khi nào thì một dòng chữ có nhiều byte hơn kí tự? (@sec:hlo-bytes)
6. Trong một thông báo lỗi phải có ba điều nào? (@sec:hlo-messages)
