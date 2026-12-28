---
title: Tóm tắt
source: content/T3-green-chemistry/10-life-cycle-assessment/summary.md
source_hash: 1156d66e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che phần bên phải của @fig:lca-summary. Ở mỗi cánh cửa, bạn phải nói gì trước khi một con số được phép đứng trên trang giấy?

::: figure fig:lca-summary {fig=t3-10-summary-service-line-table-factor width=1}
Bốn cánh cửa và một đòn bẩy. Câu ở dưới cùng là câu dài nhất của chương, và là loại câu duy nhất mà một bảng cân đối cho phép.
:::

- *Công việc trước hết.* So sánh một công việc với một công việc, kèm một con số, một chất lượng và một thời gian. Một kilôgam ít khi công bằng (@def:lca-functional-unit).
- *Vẽ đường ranh giới.* Từ cổng đến cổng, từ nôi đến cổng hay từ nôi đến mộ. Hãy nói rõ cái gì ở bên ngoài (@def:lca-system-boundary).
- *Khối lượng nhỏ có thể có tác hại lớn.* 20 g một khí làm lạnh đã là 12 phần trăm của một dấu chân (@ex:lca-the-small-one).
- *Mỗi quá trình một lần.* Trong cái bảng, nó là một cột, và các hàng phải cho số 0 (@def:lca-inventory).
- *Vòng kín rồi cũng đứng yên.* Hãy đi vòng quanh, hoặc giải hai hàng. Cả hai cách cho cùng một kết quả (@ex:lca-loop).
- *Khối lượng nhân hệ số, rồi cộng lại.* Đứng sau mỗi hệ số là số năm, nguồn và ngày sinh của nó (@def:lca-characterisation-factor, @sec:lca-birthday).
- *Khí hậu là một cột.* Đất, nước và chất độc có cột riêng (@sec:lca-other-columns).
- *Hãy tìm đòn bẩy.* Một con số đầu vào đáng để bạn dành thời gian khi nó lớn mà lại chưa được biết rõ (@def:lca-sensitivity, @sec:lca-lever).
- *Hiệu có thể chắc hơn tổng.* Những gì hai bảng cân đối có chung thì triệt tiêu nhau (@sec:lca-hill).
- *Hai con đường.* Với các con số của chúng tôi, con đường mới đến ibuprofen cần 17,3 kg CO₂e và con đường cũ cần 42,1, và phần dung môi quay lại có thể lật ngược điều này (@ex:lca-milestone).
- *Dựng bằng mô hình, không phải đo được* (@rem:lca-model-not-meter).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $I = \sum_i m_i F_i$ | @eq:lca-footprint | mọi hệ số thuộc về cùng một loại tác hại và cùng một số năm |
| $0{,}90\,x - 2{,}0\,y = 4{,}0$ và $y = 0{,}50 + 0{,}010\,x$ | @eq:lca-loop | mỗi thứ có một quá trình làm ra nó, và để làm ra một đơn vị, chỉ cần ít hơn một đơn vị của chính nó |

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Chúng tôi đã đo dấu chân." | Nó được dựng bằng mô hình (@sec:lca-no-meter). |
| "Sơn A cần ít hơn, 2 kg so với 3." | Cho một kilôgam. Còn cho một bức tường? (@ex:lca-two-paints) |
| "Nó đến từ xa, nên nó tệ." | Hãy tính quãng đường trước (@sec:lca-far-way). |
| "Vòng kín không bao giờ dứt, nên hãy bỏ nó đi." | Nó đứng yên sau vài vòng, và nó có thể là một phần tư của cả tổng (@sec:lca-forgotten). |
| "4,26 kg, vậy là hơn 4,1 kg." | Chỉ một chữ số là tin được (@sec:lca-hill). |
| "Con đường mới xanh hơn." | Nó cần ít hơn, với đường ranh giới này và các con số này (@sec:lca-the-sentence). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $m_i$ | khối lượng của khí $i$ cho một đơn vị chức năng, kg | @eq:lca-footprint |
| $F_i$ | hệ số đặc trưng của khí $i$, kg CO₂e cho 1 kg; không phải là lực | @eq:lca-footprint |
| $I$ | tác động lên khí hậu, kg CO₂e; không phải là dòng điện | @eq:lca-footprint |
| $x$, $y$ | lượng của một thứ phải làm ra cho một sản phẩm, kWh và kg | @eq:lca-loop |
| CO₂e | carbon dioxide tương đương; không phải là một khí mà người ta gom được | @def:lca-characterisation-factor |

## Sáu câu hỏi cho ngày mai

1. Vì sao hai người thành thật có thể cho một chiếc áo hai dấu chân?
2. Điều gì biến một đơn vị chức năng thành một lời quảng cáo?
3. Hàng đầu tiên của cái bảng bỏ ra ngoài phần điện nào?
4. Làm sao nhìn hai con số mà biết một vòng kín sẽ đứng yên?
5. Khi nào một phép so sánh chắc hơn từng tổng của nó?
6. Con số nào có thể lật ngược hai con đường, và ai sẽ phải đi đo nó?
