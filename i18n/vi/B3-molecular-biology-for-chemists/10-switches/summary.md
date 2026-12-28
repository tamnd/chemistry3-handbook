---
title: Tóm tắt
source: content/B3-molecular-biology-for-chemists/10-switches/summary.md
source_hash: 5b1ab843
translator: agent:vi-2026-12
reviewed_by: ""
---

Ai đã nhận ra đường sữa? Vài enzyme tình cờ có mặt đã biến một ít đường sữa thành một chất họ hàng. Chất họ hàng ấy lấp đầy một cái túi trong một protein, và protein ấy buông DNA ra. Phần còn lại là các tỉ lệ thời gian. Bạn có thể tính chúng từ một danh sách các trạng thái, và cũng danh sách ấy dùng được cho một phân tử trong tế bào hay cho một nghìn.

Hãy lấy dự đoán của bạn ra. Một protein ức chế trong một tế bào 1 fL là 1,7 nmol/L. Với hằng số 1 nmol/L, nó giữ chỗ ấy 62 phần trăm thời gian. Nếu bạn đã viết 1 phần trăm thì có lẽ bạn nghĩ rằng một phân tử gần như không là gì. Trong một tế bào, nó là một nồng độ.

::: figure fig:swi-summary {fig=b3-10-summary-switch width=1}
Từ các trạng thái đến các trọng số, và từ các trọng số đến các tỉ lệ. Phía dưới là điều mỗi thay đổi làm với một trọng số.
:::

- *Một phân tử.* Trong một tế bào 1 fL, một phân tử là 1,66 nmol/L. Tỉ lệ thời gian mà một chỗ bị chiếm là $c/(c + K_\mathrm{R})$ (@eq:swi-taken), và $c$ tính mọi phân tử.
- *Trạng thái và trọng số.* Hãy liệt kê các trạng thái loại trừ lẫn nhau. Cho trạng thái trống trọng số 1. Tỉ lệ của một trạng thái là trọng số của nó chia cho tổng (@law:swi-shares-from-weights).
- *Đám đông.* Chỗ tốt phải chống lại hàng triệu chỗ kém. Trọng số của $n$ protein ức chế là $(n/N)\,\mathrm{e}^{\Delta\varepsilon/RT}$.
- *Mức thay đổi.* Một protein ức chế làm gen giảm còn $1/(1 + w_\mathrm{R})$ (@eq:swi-fold-change). Polymerase triệt tiêu khi nó gắn yếu.
- *Đường.* Nó không đẩy. Nó khớp tốt hơn vào hình dạng buông. Hai túi phải cùng trống làm cho đường cong dốc hơn.
- *Nhiều hơn một công tắc.* Một trợ thủ làm tăng trọng số của polymerase. Một vòng lặp làm protein ức chế giữ tốt hơn. Hai gen kìm giữ lẫn nhau có thể nhớ.
- *Phần còn lại.* Tắt không bao giờ là số không, và nếu là số không thì protein ức chế này không làm việc được.

## Chỗ hay sai, và cái gì giúp được

| Chỗ hay sai | Cái gì giúp được |
| --- | --- |
| Bạn nói "tế bào nhận ra" | Nêu tên phân tử gắn vào, và nó buông cái gì ra |
| Bạn coi một phân tử là không đáng kể | Chia cho thể tích của tế bào |
| Bạn trừ protein ức chế đã gắn ra khỏi nồng độ | Các lần đến chỉ tính khi chỗ ấy trống, và khi đó mọi phân tử đều đang bơi |
| Bạn xếp polymerase và protein ức chế vào cùng một trạng thái | Hỏi xem cả hai có thể ở đó cùng một lúc không |
| Bạn quên trạng thái trống trong tổng | Trọng số của nó là 1, và nó luôn có trong danh sách |
| Bạn dùng một hằng số từ ống nghiệm cho tế bào | Các chỗ sai là một phần của hằng số |
| Bạn nói "đường bật protein ức chế lên" | Đường làm protein ức chế buông ra |

## Năm câu hỏi cho ngày mai

1. Vì sao một protein ức chế hỏng có thể được chữa bằng một DNA thứ hai, còn một chỗ hỏng thì không?
2. Một tế bào tăng gấp đôi thể tích và không làm thêm protein ức chế. Điều gì xảy ra với trọng số, và với tỉ lệ trống?
3. Vì sao polymerase triệt tiêu trong mức thay đổi?
4. Điều gì sẽ xảy ra với một con vi khuẩn mà operon của nó không bao giờ rò rỉ?
5. Hai tế bào có cùng các gen và cùng thức ăn. Làm sao chúng vẫn có thể khác nhau?
