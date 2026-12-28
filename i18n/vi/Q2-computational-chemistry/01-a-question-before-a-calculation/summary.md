---
title: Tóm tắt
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/summary.md
source_hash: "18334e99"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con số từ máy tính có thể đúng đến chữ số cuối cùng mà không trả lời điều gì. Nó chỉ bắt đầu có nghĩa khi có người đã viết ra xem cần nó để làm gì (@fig:pln-summary).

::: figure fig:pln-summary {fig=q2-01-summary-question-to-number width=1}
Cả chương trên một trang: câu hỏi, hiệu số, mô hình, sai số cho phép, phép thử.
:::

- *Năng lượng toàn phần.* Mọi electron và mọi hạt nhân, với các hạt nhân đứng yên, đếm từ lúc tất cả tháo rời ra (@def:pln-total-energy). Gần như toàn bộ thuộc về các nguyên tử.
- *Độ lớn.* 4 kJ/mol là 0,0015 $E_\mathrm{h}$, hai phần của 100 000 trong năng lượng của nước. Hãy in năm chữ số thập phân (@ex:pln-how-large).
- *Hai kiểu đúng.* Các chương trình khớp nhau cho thấy phần tính toán đúng. Chúng không cho thấy mô hình tốt.
- *Hiệu số.* Một câu hỏi có hai vế, tính theo cùng một cách, với cùng các nguyên tử và cùng số electron (@law:pln-difference). Khi ấy phần lớn sai số biến mất.
- *Mô hình.* Một phân tử đứng yên, ở một hình dạng, trong khoảng không. Hàng xóm, chuyển động, nhiệt độ và các hình dạng khác bị mất dọc đường, và bạn nói ra điều đó.
- *Sai số.* 5,7 kJ/mol là mười lần trong một hằng số ở 25 °C (@law:pln-factor). Một phương pháp đủ tốt nếu câu trả lời không đổi bên trong dải của nó.
- *Trang giấy.* Câu hỏi, hiệu số, mô hình, phương pháp, sai số cho phép, phép thử, kết thúc. Trước hết là một trường hợp đã biết đáp án (@law:pln-known-first).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| --- | --- | --- |
| 1 $E_\mathrm{h}$ cho mỗi phân tử = 2625,5 kJ/mol | @eq:pln-water-kj | luôn luôn; đây là phép đổi đơn vị |
| $K_\text{tính} = K_\text{thật}\,\mathrm{e}^{-\delta/RT}$ | @eq:pln-factor | $\delta$ là sai số của $\Delta G^\circ$, chứ không chỉ của $E$ |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $E$ | năng lượng toàn phần khi các hạt nhân đứng yên, $E_\mathrm{h}$ hoặc kJ/mol | @sec:pln-what-it-counts |
| $\Delta$ | khoảng chênh giữa hai hình dạng, kJ/mol | @sec:pln-shares |
| $\delta$ | sai số của một năng lượng, giá trị tính trừ giá trị thật, kJ/mol | @sec:pln-factor |
| $f$ | thừa số mà hằng số bị sai đi, không có đơn vị | @law:pln-factor |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Năng lượng toàn phần được đếm từ số không nào? (@sec:pln-what-it-counts)
2. Hai chương trình khớp nhau đến mười hai chữ số thập phân. Giờ bạn biết điều gì, và chưa biết điều gì? (@sec:pln-same-digits)
3. Vì sao một phương pháp sai 1000 kJ/mol có thể cho một khoảng chênh đúng đến vài kJ/mol? (@sec:pln-what-cancels)
4. Hãy kể bốn thứ bị mất giữa cái chai và tệp đầu vào. (@sec:pln-four-steps)
5. Ở nhiệt độ phòng, bao nhiêu kilôjun thì thành mười lần? (@sec:pln-factor)
6. Trang giấy có bảy phần nào? (@sec:pln-seven-parts)
