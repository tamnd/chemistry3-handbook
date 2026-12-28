---
title: Tóm tắt
source: content/Q2-computational-chemistry/12-how-wrong-is-it/summary.md
source_hash: "d4c4457d"
translator: agent:vi-2026-12
reviewed_by: ""
---

Sai số là số tính được trừ đi giá trị quy chiếu, và muốn tin con số tiếp theo, bạn cần một danh sách sai số, một tên gọi cho mỗi con số của nó, và một ranh giới (@fig:err-summary).

::: figure fig:err-summary {fig=q2-12-summary-error-sentence width=1}
Một câu có năm phần. Bỏ đi một phần thì một câu hỏi còn bỏ ngỏ.
:::

- *Trọng tài.* Một khoảng chênh có thể đến từ phương pháp, từ giá trị quy chiếu, từ một đại lượng khác hoặc từ một phân tử khác (@law:err-same-thing). Trọng tài cũng có thanh sai số.
- *Bốn con số.* Sai số trung bình cho biết phía lệch, sai số tuyệt đối trung bình cho biết độ lớn thường gặp, căn của trung bình bình phương báo có sai số lớn, và trường hợp tệ nhất tìm ra dòng xấu (@def:err-me).
- *Cái gì mất đi.* Trong một hiệu, sai số của hai vế triệt tiêu nhau đến mức chúng đi cùng nhau (@law:err-difference). Liên kết bằng nhau ở cả hai vế là cách tốt nhất để được như thế (@def:err-isodesmic).
- *May mắn.* Những sai số có nguyên nhân khác nhau cũng có thể triệt tiêu nhau. Nếu bạn không nói được lí do thì đừng trông vào đó.
- *Danh sách.* Nó nói về những phân tử giống các phân tử của nó. Hãy chia theo loại trước khi lấy trung bình (@sec:err-lists-hide), và phán xét bằng một danh sách khác với danh sách bạn đã dùng để chọn (@law:err-two-lists).
- *Cái tiếp theo.* Khoảng của nó, tính về mỗi phía, bằng khoảng hai lần độ phân tán của các sai số cũ, dù danh sách dài bao nhiêu (@law:err-next).
- *Bài báo cũ.* Các bảng có những dòng sai. Hãy nghi ngờ chúng bằng một phép thử bạn đã viết ra từ trước, và dùng nó cả cho những dòng làm bạn vừa lòng (@law:err-same-test).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $d = \text{tính được} - \text{quy chiếu}$ | @eq:err-d | cả hai là cùng một đại lượng của cùng một phân tử |
| ME, MAE, RMSE | @eq:err-four | luôn luôn; khi $n = 15$, độ không đảm bảo của MAE là một phần năm của nó |
| $\vert\mathrm{ME}\vert \le \mathrm{MAE} \le \mathrm{RMSE} \le \max\vert d_i\vert$ | @eq:err-order | luôn luôn |
| $s^2 = s_1^2 + s_2^2 - 2rs_1s_2$ | @eq:err-difference | luôn luôn, với độ lệch chuẩn của các sai số |
| $\mathrm{ME} \pm t\,s\sqrt{1 + 1/n}$ | @eq:err-next | phân tử mới đến từ cùng một cái túi, và các sai số có dạng hình chuông |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $d$ | sai số, số tính được trừ giá trị quy chiếu, kJ/mol | @eq:err-d |
| ME, MAE, RMSE | sai số trung bình, sai số tuyệt đối trung bình, căn của trung bình bình phương sai số, kJ/mol | @def:err-me |
| $s$ | độ lệch chuẩn của các sai số quanh trung bình của chúng, kJ/mol | @def:sca-standard-deviation |
| $r$ | độ tương quan của hai sai số, không có đơn vị | @law:err-difference |
| $t$ | thừa số của Student cho 95 trong 100 trường hợp, không có đơn vị | @law:err-next |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Hãy kể bốn lí do làm cho con số tính được lệch với con số trong bảng. (@sec:err-four-ways)
2. Bạn nói gì với một người có một phân tử mới, và vì sao không nói sai số tuyệt đối trung bình? (@sec:err-tell-a-friend)
3. Vì sao hai con số cùng sai 6,7 kJ/mol lại cho được một hiệu đúng? (@sec:err-two-wrong)
4. Điều gì làm cho trung bình qua nhiều loại phân tử thành một con số tồi? (@sec:err-lists-hide)
5. Danh sách dài ra gấp trăm lần. Cái gì nhỏ đi, và cái gì thì không? (@sec:err-next-one)
6. Khi nào bạn được phép nghi ngờ phép đo? (@sec:err-same-test)
