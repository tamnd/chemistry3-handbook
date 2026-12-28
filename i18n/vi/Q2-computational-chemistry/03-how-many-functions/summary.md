---
title: Tóm tắt
source: content/Q2-computational-chemistry/03-how-many-functions/summary.md
source_hash: "947ce49a"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong máy tính, một orbital là một tổng của những hàm cố định, và bộ hàm là danh sách các hàm ấy. Một bộ hàm hoặc đủ tốt cho một câu hỏi, hoặc không. @fig:bas-summary có bốn bước của chương.

::: figure fig:bas-summary {fig=q2-03-summary-ladder width=1}
Đếm, chữ cái, bậc thang, giới hạn: bốn điều cần biết về một bộ hàm.
:::

- *Các mảnh.* Những đường cong hình chuông trên các hạt nhân, vì tích phân của chúng có công thức. Ba hình chuông chép được hàm của hydrogen, chỉ sót 0,033 phần trăm. Một hàm rút gọn là một bó hình chuông cố định và được tính là một hàm (@def:bas-contracted).
- *Số hàm.* s cho 1 hàm, p cho 3, d cho 5, f cho 7. Nước có 7 hàm trong STO-3G, 24 trong cc-pVDZ, 58 trong cc-pVTZ và 115 trong cc-pVQZ (@sec:bas-count).
- *Các chữ cái.* D, T và Q là số hàm cho mỗi orbital ở lớp ngoài. Ngôi sao và chữ p thêm các hàm để nghiêng (@def:bas-polarization). Dấu cộng và aug thêm các hàm rộng (@def:bas-diffuse).
- *Năng lượng.* Nếu bộ nhỏ nằm trong bộ lớn thì năng lượng HF không thể đi lên (@law:bas-lower). Không con số nào khác có một định luật như thế. Moment lưỡng cực của nước đi từ 1,73 đến 2,63 D rồi đứng yên ở gần 2,0 D.
- *Hai sai số.* Bộ hàm có một, và phương pháp có một. Thêm hàm chỉ sửa được sai số thứ nhất (@fig:bas-two-errors).
- *Món vay.* Hai phân tử dùng hàm của nhau, và cặp trông quá bền. Tổng counterpoise trừ món vay đi (@eq:bas-counterpoise). Khoảng cách giữa hai tổng cho biết bộ hàm còn cách điểm cuối bao xa.
- *Giới hạn.* Hai bậc cho một ước lượng của điểm cuối, nếu quy tắc đã đúng ở đó (@eq:bas-two-rungs). Với cc-pVDZ thì thường là chưa đúng.
- *Quy tắc cho công việc.* Thêm một bậc nữa, rồi xem con số *của bạn* dời đi bao xa (@sec:bas-one-more).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $\psi = \sum_k c_k\chi_k$ | @eq:bas-sum | luôn dùng được; chỉ chính xác với một bộ hàm đầy đủ |
| $\Delta E_\mathrm{CP} = E_{AB}^{ab} - E_A^{ab} - E_B^{ab}$ | @eq:bas-counterpoise | hai phần không liên kết với nhau, ở hình dạng cố định |
| $E_X = E_\infty + A/X^3$ | @eq:bas-cube | phần tương quan của năng lượng, các bộ của cùng một họ, $X$ từ 3 trở lên |
