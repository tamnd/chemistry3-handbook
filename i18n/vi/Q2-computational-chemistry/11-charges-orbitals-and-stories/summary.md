---
title: Tóm tắt
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/summary.md
source_hash: "0a4cbee8"
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:chg-summary có cả chương trên một trang. Hãy che một bên lại và nói bên ấy có gì.

::: figure fig:chg-summary {fig=q2-11-summary-measured-or-chosen width=1}
Trái, những gì đám mây cho mà không cần quy tắc nào. Phải, những gì cần một quy tắc, và các từ phải đứng bên cạnh con số.
:::

- *Một đám mây.* Chương trình cho một mật độ. Trong đó không có ranh giới nào giữa các nguyên tử (@sec:chg-what-is-computed).
- *Những con số mà tự nhiên cũng có.* Moment lưỡng cực, điện thế ở một chỗ, mật độ. Chúng so được với một phép đo (@law:chg-dipole, @law:chg-potential).
- *Năm quy tắc.* Chia đôi phần xen phủ, các hàm được làm cho vuông góc trước, một bộ nhỏ của nguyên tử, phần góp của các nguyên tử tự do, và một phép khớp từ bên ngoài. Mỗi quy tắc trả lời một câu hỏi khác (@sec:chg-which-rule).
- *Bộ hàm.* Đám mây tốt lên khi có nhiều hàm hơn. Năm quy tắc thì không lại gần nhau. Một quy tắc đếm hàm có thể đi đến bất cứ đâu: với một đám mây tốt, có lần nó đã làm cho oxygen dương (@sec:chg-two-sets, @sec:chg-better-clouds).
- *Màu.* Một hình về điện thế cần có thang màu và bức tường của nó. Nó cho biết một đối tác quay thế nào, chứ không cho biết nó phản ứng nhanh bao nhiêu (@sec:chg-red-place).
- *Orbital.* Các orbital đã đầy có thể xoay vào nhau, và mọi con số của cả định thức vẫn như cũ (@law:chg-turn).
- *Các mức.* Trong một bộ lớn, các mức Hartree-Fock lệch khỏi giá của electron đầu tiên khoảng 1 eV. Các mức B3LYP lệch chừng 3 eV, và chỉ thứ tự của chúng là có ích. Khoảng chênh không phải là màu (@sec:chg-highest, @sec:chg-gap).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| -------------------------------- | ------------ | ------------------------------ |
| $\boldsymbol\mu = \sum Z_\mathrm A\mathbf R_\mathrm A - \int\rho\,\mathbf r\,\mathrm dV$ | @eq:chg-dipole | luôn luôn; với một ion phải nêu gốc toạ độ |
| $q_\mathrm A = Z_\mathrm A - \sum(\mathsf{PS})_{\mu\mu}$ | @eq:chg-mulliken | các hàm của bộ ở gần nguyên tử của chúng |
| $V = \sum Z_\mathrm A/\lvert\mathbf r-\mathbf R_\mathrm A\rvert - \int\rho/\lvert\mathbf r-\mathbf r'\rvert\,\mathrm dV'$ | @eq:chg-potential | đám mây giữ nguyên |
| $\varphi_1' = \cos\theta\,\varphi_1 + \sin\theta\,\varphi_2$ | @eq:chg-turn | cả hai orbital đều đã đầy |

Những con số đáng thuộc lòng. Một điện tích nguyên tố đi qua 100 pm là 4,80 D. Nước có 1,86 D trong pha khí. Nguyên tử oxygen của nó có từ −0,3 đến −1,2 $e$, và quy tắc quyết định điều đó.

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $q_\mathrm A$ | điện tích của nguyên tử A theo một quy tắc có tên, $e$ | @def:chg-mulliken |
| $Z_\mathrm A$, $\mathbf R_\mathrm A$ | điện tích và chỗ của một hạt nhân, $e$ và bohr | @law:chg-dipole |
| $\boldsymbol\mu$ | moment lưỡng cực, D hoặc đơn vị nguyên tử | @law:chg-dipole |
| $V$ | điện thế, kJ/mol cho mỗi $e$ | @law:chg-potential |
| $\mathsf P$, $\mathsf S$ | ma trận mật độ và ma trận xen phủ | @eq:chg-mulliken |
| $\theta$ | góc mà hai orbital được xoay đi | @eq:chg-turn |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Hãy nêu ba kết quả của một chương trình mà một phép đo phán xét được, và ba kết quả thì không. (@sec:chg-two-boxes)
2. Mọi hàm của một phân tử nước đều ngồi trên nguyên tử oxygen. Quy tắc chia đôi cho hydrogen điện tích nào, và vì sao? (@sec:chg-halves)
3. Vì sao phép khớp từ bên ngoài lại kém với một nguyên tử ở giữa phân tử? (@sec:chg-field)
4. Các điện tích có thể cho một moment lưỡng cực sai, dù đám mây có moment đúng. Phần còn thiếu nằm ở đâu? (@sec:chg-test)
5. Hai lựa chọn nào nằm khuất trong một bức tường có màu? (@sec:chg-two-choices)
6. Hai cái tai bằng nhau, hai vạch khác nhau. Làm sao hai điều này đi được với nhau? (@sec:chg-light-says)
