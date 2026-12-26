---
title: Tóm tắt
source: content/Q1-quantum-chemistry/08-helium/summary.md
source_hash: bc5335e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:hli-summary-ladder. Với mỗi hàm, bạn có nói được nó biết điều gì mà hàm trước đó không biết không?

::: figure fig:hli-summary-ladder {fig=q1-08-summary-ladder width=1}
Năm hàm cho helium và năm con số. Mỗi hàm biết thêm một điều so với hàm trước nó.
:::

- *Ba khoảng cách.* Năng lượng của một nguyên tử có hai electron có hai lực hút và một lực đẩy. Lực đẩy phụ thuộc vào cả hai vị trí cùng một lúc, nên bài toán không tách ra (@sec:hli-does-not-part).
- *Không có lực đẩy*, helium có −108,85 eV. Số này quá thấp, sai 38 % (@sec:hli-without-the-push).
- *Lực đẩy trung bình.* Ở ngoài một lớp vỏ tích điện, lực đẩy là lực đẩy của một điểm, còn ở bên trong thì không có lực nào (@sec:hli-shell). Với hai đám mây như nhau, trung bình là $\tfrac58\zeta$ (@der:hli-repulsion).
- *Kích thước của đám mây.* Kích thước tốt nhất là $\zeta = Z - \tfrac5{16}$ (@law:hli-best-charge). Hạt nhân giữ nguyên mọi proton. Cái rộng ra là đám mây (@sec:hli-not-the-nucleus).
- *Tương quan.* Trong một tích, không electron nào biết electron kia ở đâu (@def:hli-correlation). Các electron tránh nhau theo kiểu trong và ngoài, và theo kiểu trái và phải (@sec:hli-in-and-out).
- *Khoảng cách ở trong hàm.* Với $1 + b\,r_{12}$, helium đến gần đích còn 0,33 eV (@ex:hli-with-the-distance). Trong hàm của ta, số lần tìm thấy electron thứ hai ở ngay cạnh electron thứ nhất chỉ bằng một nửa số lần tìm thấy nó ở phía đối diện.
- *H⁻.* Với một đám mây có một kích thước, nó tan rã. Nó giữ được chỉ vì hai electron của nó tránh nhau (@ex:hli-hydride).
- *Cả gia đình.* Một công thức cho cái giá của electron thứ nhất từ He đến C⁴⁺, sai không quá 1,7 eV. Ở Ca¹⁸⁺, thuyết tương đối lên tiếng (@ex:hli-row-of-ions).

## Các công thức và giới hạn của chúng

| Công thức, tính bằng hartree | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $E = -Z^2$ | @sec:hli-without-the-push | hai electron ở 1s, không có lực đẩy |
| $V = \zeta\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right]$ | @eq:hli-cloud-potential | một đám mây $\mathrm{e}^{-2\zeta r}$ có một đơn vị điện tích, $x = \zeta r$ |
| $J = \frac58\zeta$ | @eq:hli-five-eighths | hai đám mây như nhau có dạng này |
| $E = \zeta^2 - 2Z\zeta + \frac58\zeta$ | @eq:hli-three-bills | cả hai electron ở trong $\mathrm{e}^{-\zeta r}$ |
| $E = -\left(Z - \frac5{16}\right)^2$ | @eq:hli-best | kích thước tốt nhất, cho hai electron |
| $I = \left(Z - \frac5{16}\right)^2 - \frac12Z^2$ | @eq:hli-row | cũng như trên, sai từ 1,5 đến 2 eV cho đến $Z = 8$ |

Ba con số đáng thuộc lòng: helium có −79,0 eV, đám mây tốt nhất có $\zeta = 1{,}69$, và việc tránh nhau đem lại 1,1 eV.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $r_1$, $r_2$ | khoảng cách từ mỗi electron đến hạt nhân, bohr | @eq:hli-energy |
| $r_{12}$ | khoảng cách giữa hai electron, bohr | @eq:hli-energy |
| $Z$ | số proton trong hạt nhân | @eq:hli-energy |
| $\Psi$, $\Phi$ | hàm sóng của cả hai electron, và một phỏng đoán cho nó | @sec:hli-five-terms |
| $\zeta$ | kích thước của một đám mây $\mathrm{e}^{-\zeta r}$: lớn nghĩa là hẹp, 1/bohr | @sec:hli-cloud |
| $x$ | khoảng cách theo đơn vị của đám mây, $\zeta r$ | @der:hli-cloud |
| $q$ | phần của đám mây nằm gần hạt nhân hơn | @eq:hli-cloud-charge |
| $V$ | năng lượng của một electron trong đám mây của một electron khác, hartree | @eq:hli-cloud-potential |
| $J$ | lực đẩy trung bình giữa hai đám mây, hartree | @eq:hli-five-eighths |
| $a$, $b$ | hai kích thước khác nhau; trong hàm Hylleraas, $b$ là độ tăng theo $r_{12}$ | @eq:hli-split, @eq:hli-hylleraas |
| $I$ | cái giá của electron thứ nhất, hartree hoặc eV | @eq:hli-row |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và chờ một ngày. Nếu có câu nào bạn không nhớ ra, mục ghi trong ngoặc sẽ giúp bạn.

1. Số hạng nào của năng lượng không để bài toán tách ra, và vì sao? (@sec:hli-does-not-part)
2. Một electron cảm thấy gì ở trong một lớp vỏ tích điện, và gì ở bên ngoài? (@sec:hli-shell)
3. Đám mây tốt nhất của helium rộng hơn $\mathrm{e}^{-2r}$. Những khoản nào giảm, và khoản nào tăng? (@sec:hli-knob)
4. Vì sao 1,69 và 1,34 đều đúng? (@sec:hli-not-the-nucleus)
5. Một tích không nói được điều gì? (@sec:hli-correlation)
6. Vì sao H⁻ tồn tại? (@sec:hli-hydride)
