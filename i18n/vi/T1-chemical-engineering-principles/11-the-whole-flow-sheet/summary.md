---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/summary.md
source_hash: da57c080
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vòng không có chỗ bắt đầu, nên bạn tự tạo ra một chỗ. Bạn cắt, bạn đoán, bạn đi vòng, rồi bạn hỏi mình có được tin kết quả hay không. @fig:wfs-summary-whole-sheet gom cả chương vào một trang.

::: figure fig:wfs-summary-whole-sheet {fig=t1-11-summary-whole-sheet width=1}
Đường đi qua toàn bộ sơ đồ dòng trong sáu bước: thứ tự, cắt, đoán, đi vòng, dừng, kiểm tra.
:::

- *Thứ tự.* Một hộp giải được khi mọi dòng vào của nó đã biết. Gạch nó đi rồi nhìn lại. Những hộp còn lại dính với nhau trong các vòng (@sec:wfs-strike-out).
- *Cắt* mỗi vòng một lần, ở một dòng mà nhiều vòng cùng dùng, hoặc ở một dòng có ít con số (@def:wfs-tear-stream).
- *Đoán* thứ chảy qua chỗ cắt. Đích không phụ thuộc vào số đoán, chỉ số vòng là phụ thuộc (@sec:wfs-any-start).
- *Đi vòng.* Số quay về là số đoán tiếp theo (@def:wfs-iteration). Trong vòng ammonia, 0,78 của một sai số quay về với chất phản ứng, và 0,975 với argon (@ex:wfs-slow-one).
- *Dừng* khi phần *còn lại* nhỏ, chứ không phải khi mức thay đổi nhỏ. Phần còn lại bằng $s/(1 - s)$ lần mức thay đổi cuối (@thm:wfs-rest).
- *Kiểm tra* đích bằng đường bao quanh toàn bộ, thứ mà các vòng chưa dùng đến. Nó tìm ra những lỗi mà không vòng nào tìm được (@rem:wfs-check).
- *Nhảy.* Hai vòng cho một đường thẳng, và đường thẳng cho đích. Với quy tắc là đường thẳng thì bước nhảy đúng chính xác, còn với đường cong thì nó là một số đoán tốt hơn (@thm:wfs-jump).
- *Độ dốc* giữa $-1$ và 1 đưa các vòng về đích. Ngoài khoảng ấy, chúng chạy ra xa, và khi đó bạn đi vòng theo chiều kia hoặc nhảy (@ex:wfs-two-pans).
- *Mỗi lần chỉ vặn một cái núm.* Thêm nguyên liệu thì thêm ammonia. Chất xúc tác tốt hơn thì vòng nhỏ hơn (@sec:wfs-four-screws).
- *Đo* trước hết những dòng cắt qua đường bao lớn, rồi đến dòng tuần hoàn, vì nó cho bạn biết nhà máy làm việc ấy như thế nào (@ex:wfs-who-did-it).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $x_k$ | số đoán cho vòng $k$ | @def:wfs-iteration |
| $g$ | quy tắc của một vòng: từ số bạn đoán đến số quay về | @def:wfs-iteration |
| $x_{k+1} = g(x_k)$ | đi một vòng | @def:wfs-iteration |
| $s$ | phần của sai số còn lại sau một vòng | @thm:wfs-rest |
| $d$ | mức thay đổi trong vòng cuối | @thm:wfs-rest |
| $s\,d/(1 - s)$ | sai số còn lại | @eq:wfs-rest |
| $q$ | độ dốc của đường thẳng qua hai vòng | @thm:wfs-jump |
| $x_1 + (g_1 - x_1)/(1 - q)$ | chỗ bước nhảy rơi xuống | @eq:wfs-jump |

Với quy tắc là đường thẳng thì $q$ và $s$ là cùng một số. Chúng tôi dùng hai chữ vì $q$ là thứ bạn đo được từ hai vòng, còn $s$ là thứ nhà máy làm.

## Năm câu hỏi cho ngày mai

Hãy trả lời khi đã gấp sách, sau một ngày. Nếu câu nào không nhớ ra, hãy trở lại mục ghi trong ngoặc.

1. Bạn có một tờ giấy với mười hai hộp. Làm sao biết hộp nào nằm trong một vòng? (@sec:wfs-strike-out)
2. Vì sao argon lặng muộn hơn hydrogen nhiều đến thế? (@sec:wfs-comes-last)
3. Trong vòng cuối, một con số thay đổi nửa mol. Vì sao bạn vẫn chưa biết đích còn cách bao xa? (@sec:wfs-what-is-left)
4. Đường bao quanh toàn bộ tìm ra điều gì mà bao nhiêu vòng cũng không tìm được? (@sec:wfs-ask-outside)
5. Thiết bị phản ứng được chất xúc tác tốt hơn. Ammonia thay đổi thế nào, và dòng tuần hoàn thay đổi thế nào? (@sec:wfs-four-screws)
