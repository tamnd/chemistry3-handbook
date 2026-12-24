---
title: Tóm tắt
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/summary.md
source_hash: dbd349f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:hat-summary-hydrogen. Bạn có kể lại được cả chương bằng hình này mà không cần công thức nào không?

::: figure fig:hat-summary-hydrogen {fig=q1-05-summary-hydrogen width=1}
Ba con số từ hai bài toán, hai đường cong cho một đám mây, và một công thức mà một ngọn đèn đã kiểm tra.
:::

- *Hai bài toán.* Lực hút của một hạt nhân chỉ phụ thuộc vào khoảng cách. Vậy hàm là một tích, $R(r)$ nhân với $Y(\theta, \varphi)$ (@der:hat-two-problems). Có thêm một hạt nhân hoặc một electron thứ hai thì hết (@sec:hat-trick-ends).
- *Hướng.* Các hình dạng s, p, d là những sóng khép lại được trên một quả cầu (@def:hat-spherical-harmonic). Hình vẽ của chúng là đồ thị của hướng, không phải là đường biên của nguyên tử (@sec:hat-from-table-to-drawing).
- *Các con số đếm cái gì.* Số $\ell$ đếm các nút đi qua hạt nhân, còn $m_\ell$ đếm các sóng quanh trục (@sec:hat-what-they-count).
- *Khoảng cách.* Hàm $u = rR$ tuân theo phương trình của một đường thẳng bắt đầu ở một bức tường. Chuyển động quay dựng thêm bức tường thứ hai, giữ p và d ở ngoài phần giữa (@sec:hat-extra-wall).
- *Các mức.* Năng lượng đi theo $1/n^2$ và không phụ thuộc vào $\ell$ (@law:hat-levels). Chỉ với một lực hút có đúng $1/r$ thì mới như thế.
- *Nút và trạng thái.* Tất cả có $n - 1$ nút (@law:hat-nodes), và một mức có $n^2$ trạng thái (@sec:hat-count-states).
- *Hai đường cong.* Mật độ cao nhất ở hạt nhân. Phân bố xuyên tâm của 1s có ngọn đồi ở 53 pm, vì một lớp vỏ ở xa có nhiều chỗ hơn (@sec:hat-two-curves).
- *Kích thước.* Chỉ 32 % của 1s nằm trong vòng 53 pm, và khoảng cách trung bình là 79 pm (@ex:hat-inside-one-bohr, @ex:hat-average-distances).
- *Phép thử.* Với khối lượng rút gọn, bốn vạch ra đúng đến 1 phần trong 100 000 (@ex:hat-four-lines). Một hạt nhân nặng hơn làm chúng xê dịch, nên ánh sáng cân được hạt nhân (@lab:hat-the-heavy-line).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $\psi = R(r)\,Y(\theta, \varphi)$ | @eq:hat-product | thế năng chỉ phụ thuộc vào khoảng cách |
| $V_\ell = -Ze^2/4\pi\varepsilon_0r + \hbar^2\ell(\ell+1)/2m_\mathrm{e}r^2$ | @eq:hat-line | một electron, một hạt nhân |
| $E_n = -(Z^2/2n^2)\,E_\mathrm{h}$ | @eq:hat-atomic | như trên, hạt nhân đứng yên, không có thuyết tương đối |
| $P(r) = r^2R(r)^2$ | @eq:hat-radial-distribution | mọi trạng thái là một tích |
| $\int_0^\infty x^k\mathrm{e}^{-cx}\,\mathrm{d}x = k!/c^{k+1}$ | @eq:hat-areas | $c$ lớn hơn không, $k = 0, 1, 2, \ldots$ |
| $m_\mathrm{r} = m_1m_2/(m_1 + m_2)$ | @eq:hat-reduced-mass | hai vật, không có lực từ bên ngoài |

Có ba con số đáng thuộc lòng: $a_0 = 52{,}9$ pm, $E_\mathrm{h} = 27{,}2$ eV, và một hartree là 2625 kJ/mol.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $r$, $\theta$, $\varphi$ | khoảng cách đến hạt nhân, và hai góc của một hướng | @eq:hat-angles |
| $R(r)$, $Y(\theta, \varphi)$ | thừa số cho khoảng cách và thừa số cho hướng | @eq:hat-product |
| $u(r)$ | $r$ nhân với $R(r)$ | @eq:hat-line |
| $n$, $\ell$, $m_\ell$ | ba con số của một trạng thái | @sec:hat-all-levels |
| $Z$ | số proton trong hạt nhân | @eq:hat-wave-equation |
| $V_\ell$ | lực hút cùng với năng lượng của chuyển động vòng quanh, eV | @eq:hat-line-numbers |
| $a_0$ | bán kính Bohr, 52,918 pm | @eq:hat-bohr-radius |
| $E_\mathrm{h}$ | hartree, 27,2114 eV | @def:hat-atomic-units |
| $P(r)$ | phân bố xuyên tâm, 1/pm | @def:hat-radial-distribution |
| $m_\mathrm{r}$ | khối lượng rút gọn, kg | @def:hat-reduced-mass |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày. Nếu có câu không nhớ ra, hãy mở mục ghi trong ngoặc.

1. Vì sao tách được hàm của hydrogen thành hai thừa số, còn hàm của helium thì không? (@sec:hat-trick-ends)
2. Bạn đếm cái gì để tìm $\ell$, và đếm cái gì để tìm $n$? (@sec:hat-two-kinds)
3. Vì sao không có 1p? (@sec:hat-all-levels)
4. Electron của 1s hay ở chỗ nào nhất, và hay ở khoảng cách nào nhất? Vì sao hai câu trả lời khác nhau? (@sec:hat-two-curves)
5. Tính trung bình thì trạng thái nào ở xa hơn, 3s hay 3d, và trạng thái nào đến gần hạt nhân hơn? (@sec:hat-average-distance)
6. Vì sao hydrogen nặng có những vạch khác? (@sec:hat-heavier-brother)
