---
title: Tóm tắt
source: content/E2-environmental-chemistry/13-measuring-a-trace/summary.md
source_hash: 27b830aa
translator: agent:vi-2026-12
reviewed_by: ""
---

Bản báo cáo ghi "không phát hiện". Nó không nói rằng không có gì. Nó nói người ta nhìn được xuống đến đâu, và một bản báo cáo tốt nói điều đó bằng một con số. @fig:trc-summary có cả con đường trên một trang.

::: figure fig:trc-summary {fig=e2-13-summary-trace width=1}
Từ cánh đồng đến câu văn. Ở mỗi chặng là sai số mà chặng ấy có thể gây ra, và thứ làm lộ sai số ấy. Hãy đọc từ trái sang khi bạn lập kế hoạch, và từ phải sang khi bạn đọc một bản báo cáo. Hình vẽ.
:::

- *Mẫu trắng* là những cái chai không chứa gì. Mẫu trắng phòng thí nghiệm, mẫu trắng vận chuyển và mẫu trắng hiện trường, mỗi loại đi một đoạn khác nhau của con đường (@sec:trc-blanks).
- *Mẫu trắng là một nhân chứng*, không phải một con số để trừ đi. Chất bẩn rơi thành hạt, và không rơi vào mọi chai như nhau (@sec:trc-blanks).
- *Giới hạn phát hiện* đến từ độ phân tán của các mẫu trắng, không phải từ trung bình của chúng: $c_\mathrm{L} = 3s/\text{độ dốc}$ (@ex:trc-limit).
- *Giới hạn báo cáo* nằm cao hơn. Từ đó trở lên phòng thí nghiệm mới viết một con số (@sec:trc-two-lines).
- *Khi giới hạn hạ xuống*, người ta tìm thấy nhiều hơn, dù nước vẫn như cũ. Hãy so sánh hai năm bằng cùng một cây thước (@sec:trc-limit-moves).
- *Việc lấy mẫu* thường gây sai số lớn nhất. Lượng vết nằm trong vài hạt, và một cái thìa có thể bỏ sót tất cả với xác suất $\mathrm{e}^{-n}$ (@sec:trc-one-gram).
- *Một kế hoạch* hợp với một câu hỏi. Cứ sáu ngày lấy một ngày thì tốt cho trung bình của năm và tệ cho ngày xấu nhất (@sec:trc-days).
- *Một giá trị dưới giới hạn* là một kết quả và không phải là một con số (@def:trc-censored). Số 0, nửa giới hạn và chính giới hạn là ba thứ bịa ra.
- *Những gì bạn được phép nói:* một khoảng cho trung bình, trung vị, tỉ lệ nằm trên một vạch, giá trị cao nhất (@sec:trc-allowed).
- *Nhiều cảm biến* sửa được độ phân tán và không bao giờ sửa được độ lệch chung (@law:trc-mean). Với độ lệch chung, bạn cần một người hàng xóm nói đúng.

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------------ | ------------ | ------------------------------ |
| $c_\mathrm{L} = 3s/\text{độ dốc}$ | @eq:trc-limit | $s$ đến từ những mẫu trắng đã đi cả con đường, và có đủ mẫu trắng |
| $P_0 = \mathrm{e}^{-n}$ | @ex:trc-one-grain | các hạt nằm rải rác ngẫu nhiên, và cái thìa là một phần nhỏ của cái túi |
| $E = \sqrt{b^2 + s^2/n}$ | @eq:trc-mean | mọi cái có cùng một độ lệch chung, và độ phân tán của cái này không biết gì về cái kia |
| $c = 0{,}524\,c_\text{hộp} - 0{,}0862\,H + 5{,}75$ | @eq:trc-correction | cho hiệu hộp này, cho trung bình ngày, cho thứ bụi giống như trong phép thử |

## Chỗ hay sai, và cách tránh

| Bạn đọc hay làm | Cái bẫy | Cách tránh |
| --- | --- | --- |
| "Không phát hiện." | người ta đọc thành số 0 | hỏi: dưới con số nào? |
| "Tìm thấy ở 785 nhà máy, còn trước kia ở 115." | hai cây thước | đếm cả hai bằng giới hạn kém hơn |
| "Trung bình là 0,62." | có người đã gõ các số 0 | tính hai lần, và đưa ra khoảng |
| "1,4372 µg/L" | coi các chữ số là sự thật | tìm mẫu trắng và độ không đảm bảo |
| "Chúng tôi đã trừ mẫu trắng." | coi chất bẩn là một lượng cố định | hỏi các mẫu trắng phân tán đến đâu |
| "Ba mẫu, đều sạch." | coi cái thìa là cánh đồng | hỏi một vết lớn đến đâu có thể đã bị bỏ sót |
| "Bốn mươi cái hộp nói giống nhau." | coi sự đồng ý là sự thật | hỏi chúng có gì chung |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $c_\mathrm{L}$ | giới hạn phát hiện, viết thành nồng độ, µg/L hoặc ng/L | @eq:trc-limit |
| $s$ | độ lệch chuẩn của các mẫu trắng, hoặc của từng số đọc, theo đơn vị của số đọc | @ex:trc-limit, @eq:trc-mean |
| $n$ | số hạt hiếm trung bình trong thìa, hoặc số lần đọc | @sec:trc-one-gram, @eq:trc-mean |
| $P_0$ | xác suất để trong thìa không có hạt hiếm nào | @ex:trc-one-grain |
| $b$ | độ lệch chung của mọi số đọc, µg/m³ | @eq:trc-mean |
| $E$ | sai số điển hình của trung bình, µg/m³ | @eq:trc-mean |
| $H$ | độ ẩm tương đối trong hộp, phần trăm | @eq:trc-correction |
| < 4 ng/L | một giá trị dưới giới hạn 4 ng/L | @def:trc-censored |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời. Mục cần xem lại ghi trong ngoặc.

1. Mẫu trắng hiện trường bắt được điều gì mà mẫu trắng vận chuyển không bắt được? (@sec:trc-blanks)
2. Các mẫu trắng đều cao, nhưng cái nào cũng như nhau. Giới hạn phát hiện là tốt hay xấu? (@sec:trc-hills)
3. Một phòng thí nghiệm nói 0,8, và một nơi nói "dưới 1". Ai đã làm sai? (@sec:trc-two-lines)
4. Trung bình trong thìa của bạn có một mảnh sơn. Cứ 100 thìa thì bạn bỏ sót nó ở mấy thìa? (@sec:trc-one-gram)
5. Mười giá trị, năm trong số đó dưới 1. Trung bình là bao nhiêu? (@sec:trc-gaps)
6. Một trăm cảm biến rẻ chỉ 24, và một trạm tốt chỉ 13. Bạn tin ai, và bước tiếp theo bạn làm gì? (@sec:trc-hundred)
