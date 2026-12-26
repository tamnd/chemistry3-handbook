---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/03-the-balance/summary.md
source_hash: 13dbe3d1
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái gì vào thì hoặc đi ra, hoặc ở lại bên trong. @fig:mbl-summary-six-steps có câu ấy, sáu bước và phép đếm trên cùng một trang.

::: figure fig:mbl-summary-six-steps {fig=t1-03-summary-six-steps width=1}
Cả chương trên một tấm thẻ: một câu, sáu bước, và một con số cho biết có đáng bắt đầu hay không.
:::

- *Tích lại bằng vào trừ ra.* Chỉ cần một đường bao khép kín và một khoảng thời gian là có một phép cân bằng (@def:mbl-mass-balance).
- *Một chất có thêm hai số hạng,* tạo ra và tiêu hao. Không có phản ứng thì cả hai bằng không, và bạn nói rõ điều đó (@thm:mbl-general).
- *Mối nối* là chất vào bằng một mũi tên và ra bằng một mũi tên. Hãy bắt đầu từ nó (@ex:mbl-bread, @ex:mbl-syrup).
- *Trạng thái dừng* nghĩa là bên trong không có gì thay đổi, dù vẫn có dòng chảy qua. Khi đó vào bao nhiêu thì ra bấy nhiêu (@def:mbl-steady-state).
- *Lượng chứa lớn nhất* vào lúc dòng vào và dòng ra bằng nhau (@sec:mbl-store).
- *Sáu bước:* vẽ, đường bao, cơ sở, điều đã biết, đếm, giải và kiểm tra (@sec:mbl-the-card).
- *Kiểm tra bằng một phép cân bằng bạn chưa dùng.* Cách kiểm tra không bao giờ thất bại thì không phải là kiểm tra (@sec:mbl-unused-balance).
- *Đếm trước.* Số ẩn trừ số phương trình mới: bằng không là có một đáp số, nhiều hơn là còn thiếu điều cần biết, ít hơn là một món quà (@def:mbl-free).
- *Hai hộp, ba đường bao.* Đường bao quanh cả hai là tổng, và dòng ở giữa bị triệt tiêu (@thm:mbl-lines-add).
- *Bắt đầu ở đường bao không còn số nào tự do* (@sec:mbl-which-line).
- *Chỗ chênh là một phép đo.* Hãy hỏi về phần tích lại trước, rồi đến các mũi tên và đồng hồ đo, và so nó với sai số (@sec:mbl-gap, @sec:mbl-gap-and-error).
- *Con số nhỏ không có nghĩa là chuyện nhỏ* (@sec:mbl-port-wentworth).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| tích lại = vào $-$ ra | toàn bộ khối lượng, cho một đường bao và một khoảng thời gian | @eq:mbl-mass |
| tích lại = vào $-$ ra + tạo ra $-$ tiêu hao | một chất | @eq:mbl-general |
| vào + tạo ra = ra + tiêu hao | một chất, ở trạng thái dừng | @eq:mbl-steady |
| $\dot m_\mathrm{in} - \dot m_\mathrm{out}$ | sự tích luỹ của toàn bộ khối lượng | @eq:mbl-accumulation |
| $f$ | số ẩn trừ số phương trình mới | @eq:mbl-free |
| $m_2$, $w_2$ | khối lượng của dòng 2, phần của một chất trong đó | @ex:mbl-syrup |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Một lát bánh mì khô đi. Vì sao bạn bắt đầu từ phần *không* rời đi? (@sec:mbl-first-account)
2. Một tấm ảnh chụp cái bồn rửa có mực nước không đổi. Trong ảnh bạn không thấy được điều gì? (@sec:mbl-steady)
3. Ba phép cân bằng cho đường, cho nước và cho toàn bộ khối lượng. Có bao nhiêu phép là mới, và vì sao? (@sec:mbl-count-the-locks)
4. Vì sao dòng ở giữa hai hộp không còn trong phép cân bằng của đường bao quanh cả hai? (@sec:mbl-three-lines)
5. Một phép cân bằng có chỗ chênh 8 kg, và các đồng hồ đo chắc đến 14 kg. Bạn viết gì vào báo cáo? (@sec:mbl-gap-and-error)
