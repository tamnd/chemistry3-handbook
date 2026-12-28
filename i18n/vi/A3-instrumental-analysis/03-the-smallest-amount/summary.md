---
title: Tóm tắt
source: content/A3-instrumental-analysis/03-the-smallest-amount/summary.md
source_hash: f5d365f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái không có gì trông ra sao? Như một ngọn đồi các số đọc. Bạn vạch một đường ở đầu trên của nó, rồi hỏi phải có bao nhiêu thì bạn mới hầu như không bao giờ bỏ sót. @fig:det-summary có cả hai độ cao trong một hình.

::: figure fig:det-summary {fig=a3-03-summary-two-lines width=1}
Cái vạch và giới hạn. Bên trái là ngọn đồi của các mẫu trắng, bên phải là ngọn đồi của một mẫu ở đúng giới hạn phát hiện. Mỗi ngọn đồi mất 5 phần trăm ở cái vạch. Một mô hình.
:::

- *Mẫu trắng không cho số đọc 0.* Các số đọc của nó phân tán quanh một trung bình, và số cao nhất trong nhiều số trông như một vết (@sec:det-twenty-nothing).
- *Mức tới hạn* là cái vạch cho một số đọc. Ở 1,645 độ lệch chuẩn phía trên mẫu trắng, nó cho 5 phần trăm báo động giả (@law:det-critical-level).
- *Nhiều câu hỏi thì nhiều báo động.* Hai mươi mẫu trắng cho ít nhất một báo động giả trong 64 trên 100 trường hợp (@ex:det-one-false-alarm).
- *Dời cái vạch là đổi cái sai này lấy cái sai kia.* Chỉ có ít nhiễu hơn hoặc nhiều tín hiệu hơn mới làm cả hai nhỏ đi (@sec:det-move-line).
- *Một mẫu nằm đúng trên vạch bị bỏ sót trong một nửa số lần* (@ex:det-half-at-the-line).
- *Giới hạn phát hiện* cao gấp đôi cái vạch, ở 3,29 độ lệch chuẩn. Nó là một lời hứa: nếu có chừng này thì chúng tôi đã thấy (@law:det-limit).
- *Một giới hạn từ bảy mẫu trắng* có thể sai đến nửa độ lớn của nó. Ít mẫu trắng thì còn cần một hệ số lớn hơn (@sec:det-few-blanks, @sec:det-limit-error).
- *Giới hạn định lượng* là mười lần độ phân tán. Ở đó một số đọc tốt đến 10 phần trăm (@def:det-quantification).
- *"Không phát hiện" cần thêm một chữ "nhỏ hơn"* và một con số. Số 0 không phải là một kết quả (@sec:det-five-sentences).
- *Phần lớn nhất của độ phân tán đặt ra giới hạn.* Hãy tìm nó trước khi mua thứ gì, và hãy nhìn vào mẫu trắng trước tiên (@sec:det-which-box, @sec:det-dirty-blank).
- *Thấp đủ dùng* là một giới hạn thấp hơn khoảng mười lần so với giá trị mà ở đó bạn phải quyết định (@sec:det-low-enough).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $y_\mathrm{C} = \bar y_\mathrm{B} + 1{,}645\,s_\mathrm{B}$ | @eq:det-critical-level | độ phân tán đã biết rõ, và các mẫu trắng theo đường cong hình chuông |
| tín hiệu $3{,}29\,s_\mathrm{B}$ | @eq:det-limit | như trên, và một lượng vết phân tán như một mẫu trắng |
| $x_\mathrm{LOD} = 3{,}29\,s_\mathrm{B}/b_1$ | @eq:det-lod | đường chuẩn thẳng ở gần 0 |
| $x_\mathrm{LOQ} = 10\,s_\mathrm{B}/b_1$ | @eq:det-loq | như trên; số mười là một thói quen |

Khi ít mẫu trắng, hệ số của Student thay chỗ cho 1,645: 2,13 với năm mẫu trắng, 1,94 với bảy, 1,83 với mười, 1,73 với hai mươi.

## Chỗ nào hay sai, và cách gỡ

| Bạn đọc hoặc làm | Cái bẫy | Điều có ích |
| --- | --- | --- |
| "Không phát hiện." | chẳng ai biết họ đã tìm kĩ đến đâu | "nhỏ hơn", kèm giới hạn |
| "Đồng: 0." | không máy nào đo được 0 | như trên |
| "1,1 thấp hơn giới hạn 1,6, vậy không có gì." | đã so một số đọc với lời hứa | so số đọc với cái vạch |
| "Giới hạn của chúng tôi là 2,514 µg/L." | bảy mẫu trắng không cho bốn chữ số | một chữ số, hoặc hai |
| "Phòng này có giới hạn thấp hơn." | đã so một cái vạch với một lời hứa | hỏi mỗi giới hạn được tính bằng cách nào |
| "Chúng tôi đã trừ mẫu trắng." | độ phân tán của mẫu trắng vẫn còn đó | làm sạch thứ rơi vào mẫu |
| "Đã tìm thấy vết." | giới hạn hạ xuống, chứ không phải nước xấu đi | cho biết lượng chất và cả hai giới hạn |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\bar y_\mathrm{B}$ | số đọc trung bình của các mẫu trắng, ở đây tính bằng đơn vị của máy | @eq:det-critical-level |
| $s_\mathrm{B}$ | độ lệch chuẩn của các mẫu trắng, theo đơn vị của số đọc | @eq:det-critical-level |
| $y_\mathrm{C}$ | mức tới hạn, theo đơn vị của số đọc | @eq:det-critical-level |
| $b_1$ | độ dốc của đường chuẩn, ở đây là số đơn vị của máy cho mỗi µg/L | @eq:det-lod |
| $x_\mathrm{LOD}$ | giới hạn phát hiện, một lượng chất hoặc một nồng độ | @eq:det-lod |
| $x_\mathrm{LOQ}$ | giới hạn định lượng, một lượng chất hoặc một nồng độ | @eq:det-loq |

## Sáu câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Bạn vạch một đường ở 5 phần trăm và đo hai mươi mẫu trắng. Bạn nghĩ sẽ gặp điều gì? (@sec:det-many-tests)
2. Cái sai nào tăng lên khi bạn đặt vạch cao hơn? (@sec:det-move-line)
3. Một mẫu nằm đúng trên vạch. Bạn tìm ra nó bao nhiêu lần trong một trăm? (@sec:det-on-the-line)
4. Vì sao giới hạn gấp đôi cái vạch? (@sec:det-twice)
5. Bạn ghi một số đọc −0,4 µg/L như thế nào? (@sec:det-five-sentences)
6. Thỉnh thoảng mẫu trắng của bạn bị rơi vào một hạt gỉ. Một cái máy yên hơn có giúp được không? (@sec:det-dirty-blank)
