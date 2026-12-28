---
title: Tóm tắt
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/summary.md
source_hash: 596f0409
translator: agent:vi-2026-12
reviewed_by: ""
---

Tệp của một tinh thể có một ô mạng, một kí hiệu và một danh sách ngắn. Kí hiệu làm ra mọi nguyên tử khác từ danh sách. Cả chương nằm trong một dòng ấy.

::: figure fig:rpt-summary-patterns {fig=m2-02-summary-patterns width=1}
Từ các phép đến các nguyên tử: những phép quay hợp với sự lặp lại, các mạng, các phép có kèm phép đẩy, các nhóm, và kí hiệu lấp đầy một ô mạng.
:::

- *Một hình mẫu lặp lại chỉ có các phép quay bậc 2, 3, 4 và 6* (@sec:rpt-pentagons).
- *Mạng cho biết tinh thể lặp lại như thế nào, chứ không cho biết cái gì lặp lại* (@def:rpt-bravais).
- *Trước hết là các phép, rồi đến hệ, rồi đến ô mạng.* Các cạnh bằng nhau không làm nên tinh thể lập phương (@sec:rpt-cube-with-no-cube).
- *Có 14 mạng.* 14 ô còn lại của bảng là một mạng đã biết đang cải trang, hoặc làm hỏng một trục (@der:rpt-fourteen).
- *Phép xoắn vừa quay vừa leo* (@def:rpt-screw). Nó leo $m/n$ của cạnh, và có mười một loại.
- *Phép trượt gương vừa soi gương vừa đẩy* (@def:rpt-glide). Phép xoắn giữ nguyên tay của phân tử, phép trượt gương thì đổi tay.
- *Có 230 nhóm không gian, và 219 nếu hai ảnh trong gương của nhau được tính là một* (@prop:rpt-count). Đây là một phép đếm, không phải một phép đo.
- *Đọc một kí hiệu trong ba bước:* chữ cái, các chỗ, cái còn lại (@sec:rpt-sentence).
- *Một tệp liệt kê đơn vị bất đối xứng* (@def:rpt-asymmetric-unit). Số bản sao nhân với số phép giữ yên thì bằng số phép (@eq:rpt-multiplicity).
- *Những phân tử cùng một tay cần một trong 65 nhóm* (@sec:rpt-hand).
- *Giả tinh thể có trật tự mà không lặp lại.* Chứng minh chống lại bậc 5 vẫn đứng vững (@sec:rpt-quasi).

## Các công thức

| Công thức | Ý nghĩa | Ở đâu |
| ------------------------------ | ------------------------------------------ | ---------------- |
| $(x,y,z)\to(-x,\,y+\tfrac12,\,-z)$ | trục $2_1$ dọc theo $b$, đi qua gốc toạ độ | @eq:rpt-two-one |
| $s = (m/n)\,c$ | độ leo của trục xoắn $n_m$ | @eq:rpt-climb |
| $(x,y,z)\to(x,\,-y,\,z+\tfrac12)$ | mặt trượt $c$ vuông góc với $b$ | @eq:rpt-c-glide |
| $m = N/h$ | số bản sao của một vị trí trong ô mạng | @eq:rpt-multiplicity |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau đây một ngày. Câu nào không nhớ ra thì trở lại mục ghi trong ngoặc.

1. Một ô mạng có ba cạnh bằng nhau và ba góc vuông. Trước khi nói "lập phương", bạn hỏi gì? (@sec:rpt-cube-with-no-cube)
2. Trục $2_1$ dọc theo $b$ đưa $(x, y, z)$ đến đâu? (@sec:rpt-screws)
3. Bốn dấu trong $P2_1/c$ nói gì? (@sec:rpt-sentence)
4. Trong 192 phép có 48 phép giữ yên một vị trí. Vị trí ấy có bao nhiêu bản sao? (@sec:rpt-special)
5. Vì sao đường tự nhiên không thể kết tinh trong nhóm $P\bar 1$? (@sec:rpt-hand)
