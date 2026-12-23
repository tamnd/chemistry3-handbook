---
title: Tóm tắt
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/summary.md
source_hash: f29823a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong con số 0,0775 mm, bạn tin được bao nhiêu? Chúng ta đã cần năm câu hỏi để trả lời. @fig:val-summary-map xếp chúng thành một hàng, cùng với điều mà mỗi câu hỏi cho biết về tờ giấy của B. G.

::: figure fig:val-summary-map {fig=f3-01-summary-map width=1}
Từ một câu hỏi đến một kết quả, với tờ giấy của B. G. làm ví dụ. Bước nào cũng có thể làm hỏng kết quả, và không bước nào lộ ra trong các chữ số. Dữ liệu: [@youden1984, Table 1].
:::

- *Một số nhân với một đơn vị.* Phép đo hỏi: đại lượng này gấp bao nhiêu lần đơn vị? Đổi đơn vị thì con số đổi, còn đại lượng vẫn thế (@def:val-quantity-value). Nhiệt độ tính bằng °C và điểm số ở trường không có số không thật, nên số gấp đôi không có nghĩa là gấp đôi.
- *Đại lượng đo.* Trước lần đọc đầu tiên, hãy nói rõ vật nào, tính chất nào và điều kiện nào (@def:val-measurand). Nước ở 18 °C và nước ở 25 °C có hai khối lượng riêng, và một dụng cụ tốt hơn không giúp được một câu hỏi bỏ quên nhiệt độ.
- *Bước số.* Một số hiện đã làm tròn giấu đi nhiều nhất nửa bước về mỗi phía. Độ không đảm bảo đo chuẩn của nó là $d/\sqrt{12}$, tức 0,29 bước (@der:val-step). Khi các số đọc trải ra nhiều bước, bước số không phải là điều bạn cần lo.
- *Số không và hệ số.* Hiệu của hai số hiện làm mất một số không bị sai, và thương của hai hiệu còn làm mất cả một hệ số bị sai (@der:val-offset). Điều này chỉ đúng khi số không không xê dịch giữa hai lần cân.
- *Khoảng.* Sai số là khoảng cách đến giá trị thật, và bạn không biết nó. Độ không đảm bảo nói rằng nó thường lớn bao nhiêu. Lỗi làm nhầm là một chỗ sơ sẩy, và không độ không đảm bảo nào che được nó (@def:val-error).

Vậy đây là câu trả lời. Một tờ giấy của cuốn sách này, được ép bằng tay, dày 0,0770 mm, với độ không đảm bảo đo chuẩn 0,0006 mm. Bạn tin được chữ số 7 thứ nhất. Chữ số thứ hai đúng đến khoảng một đơn vị. Chữ số sau nó chỉ là một gợi ý. Với cả lớp, Youden cũng đi đến kết luận như thế. Trung bình của 95 kết quả là 0,07709 mm, và ông để một nhà toán học nói rằng "ta không thể chắc rằng chữ số bảy thứ hai trong 0,07709 là đúng" [@youden1984, page 31].

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\text{đại lượng} = \text{số} \times \text{đơn vị}$ | @eq:val-number-times-unit | số không nghĩa là "không có gì"; với °C thì chỉ đúng cho các hiệu |
| $u = \frac{d}{\sqrt{12}}$ | @eq:val-step | số hiện được làm tròn, và ta không biết gì về vị trí bên trong bước |
| $R = c\,m + z$ | @eq:val-display | hai cái sai của cân như nhau với mọi khối lượng |
| $R_2 - R_1 = c\,m$ | @eq:val-difference | số không và hệ số như nhau trong cả hai lần cân |

Công thức thứ nhất là một định nghĩa. Công thức thứ ba là mô hình của một cái cân, và cân thật có thể tệ hơn: có những cái cân chỉ quá nhiều ở giữa khoảng đo và quá ít ở cuối khoảng.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | bước số của số hiện, cùng đơn vị với số đọc | @sec:reading-a-scale |
| $R$ | số đọc, tức điều mà số hiện cho thấy | @sec:reading-a-scale |
| $u$ | độ không đảm bảo đo chuẩn, cùng đơn vị với kết quả | @sec:reading-a-scale |
| $K$ | số mảnh mà một bước được cắt ra, không có đơn vị | @sec:reading-a-scale |
| $m$, $m_\mathrm{c}$ | khối lượng của vật trên đĩa cân, và của cái đựng nó, g | @sec:zero-and-difference |
| $c$ | hệ số của cân, không có đơn vị; với cân tốt, nó bằng 1 | @sec:zero-and-difference |
| $z$ | số không của cân, tức số hiện khi đĩa cân trống, g | @sec:zero-and-difference |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và trả lời các câu này sau một ngày. Trong ngoặc là mục để đọc lại.

1. Một kết quả đổi từ 0,0775 thành 77,5. Có gì tốt lên không? (@sec:a-number-times-a-unit)
2. Hai phòng thí nghiệm giỏi không khớp nhau về bề dày của một loại giấy. Hãy nêu một lí do không phải là sai số. (@sec:what-exactly-do-you-mean)
3. Bốn mươi số đọc bằng nhau: chúng cho bạn biết điều gì, và giấu điều gì? (@sec:reading-a-scale)
4. Vì sao các nhà hoá học cân cái đựng khi nó còn trống, trong khi chẳng ai quan tâm đến khối lượng của nó? (@sec:zero-and-difference)
5. Vì sao không ai có thể viết sai số của một phép đo bên cạnh kết quả? (@sec:a-result-is-a-range)
6. Một cái cân thứ hai có nhiều chữ số hơn hứa hẹn điều gì, và không hứa hẹn điều gì? (@sec:wrong-about-measurements)
