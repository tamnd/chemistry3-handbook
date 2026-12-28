---
title: Tóm tắt
source: content/Q2-computational-chemistry/07-too-many-shapes/summary.md
source_hash: "648b1a1b"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử có nhiều thung lũng, và một con số đo được là trung bình trên các thung lũng ấy. @fig:cnf-summary có bốn bước của công việc.

::: figure fig:cnf-summary {fig=q2-07-summary-funnel width=1}
Đếm, tìm, lọc, cân: từ một công thức đến một con số có thể đem so với phép đo.
:::

- *Đếm.* Một mạch có $n$ liên kết quay được thì có nhiều nhất $3^n$ hình dạng (@law:cnf-count). Pentane có chín lựa chọn và bốn hình dạng khác nhau, và một trong số đó có chỗ va.
- *Một chỗ xuất phát, một thung lũng.* Một chương trình tối ưu hoá đi xuống dốc từ chỗ xuất phát của nó. Một trăm chỗ xuất phát của alanine kết thúc ở sáu thung lũng, và hai thung lũng tốt nhất của trường lực không nằm trong số đó (@sec:cnf-one-start).
- *Tìm.* Tìm theo quy tắc thì không quên gì trong danh sách của bạn, nhưng con số bùng nổ. Tìm ngẫu nhiên thì bạn có thể dừng bất cứ lúc nào, và nói được xác suất bỏ sót một hình dạng là bao nhiêu (@law:cnf-missed). Hãy dùng hai cách khác nhau.
- *Lọc.* Trước là một phương pháp rẻ, sau là một phương pháp tốt. Cửa sổ phải rộng hơn sai số của phương pháp rẻ. Cái gì nó vứt đi thì không bao giờ trở lại (@sec:cnf-funnel).
- *Cân.* Phần của một hình dạng có số bản của nó và năng lượng Gibbs của nó (@law:cnf-share). Butane với 2,76 kJ/mol thì 60 phần trăm ở dạng anti tại 298 K.
- *Một sai số 1 kJ/mol* làm phần này dời đi khoảng 10 trên 100. Hai hình dạng khác nhau ít hơn sai số của phương pháp thì không ai biết cái nào thấp hơn (@sec:cnf-one-kilojoule).
- *Hỗn hợp* có năng lượng Gibbs thấp hơn hình dạng tốt nhất của nó, với butane là 1,25 kJ/mol. Lí do là entropy của các hình dạng (@def:cnf-entropy).
- *Alanine.* Mười hai thung lũng được tính ra, và hai hình dạng được nhìn thấy. Bốn cái quá cao. Sáu cái trượt qua những con đèo thấp vào hai hình dạng còn lại (@sec:cnf-went).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $N = 3^n$ | @eq:cnf-count | một giới hạn trên cho các liên kết có ba thung lũng mỗi cái |
| $P = (1 - p)^n$ | @eq:cnf-missed | các lần thử không phụ thuộc vào nhau |
| $w_i = g_i\,\mathrm e^{-G_i/RT}/Z$ | @eq:cnf-share | cân bằng ở một nhiệt độ |
| $G = -RT\ln Z$ | @eq:cnf-mixture | cũng như trên |
| $\langle A\rangle = \sum_i w_iA_i$ | @eq:cnf-mean | các hình dạng đổi nhanh hơn phép đo của bạn |

Ở đây $Z = \sum_j g_j\,\mathrm e^{-G_j/RT}$.
