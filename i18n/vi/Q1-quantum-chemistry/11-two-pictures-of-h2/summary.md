---
title: Tóm tắt
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/summary.md
source_hash: 85df71f0
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cuốn sách, hai hàm, một phân tử. @fig:pic-summary có cả chương trên một trang.

::: figure fig:pic-summary {fig=q1-11-summary-two-pictures width=1}
Cả chương trong bốn hình: bốn góc cho một orbital, hai góc cho mỗi nguyên tử một electron, một lần trộn ở giữa, và đường cong đã biết.
:::

1. *Một orbital cho cả hai.* Hai electron trong $\psi_+$ cho bốn số hạng, hai cộng hoá trị và hai ion, với trọng số bằng nhau ở mọi khoảng cách. Cả hai electron ở cùng một nửa trong 50 phần trăm số lần nhìn.
2. *Mỗi nguyên tử một electron.* Heitler và London giữ lại hai số hạng cộng hoá trị. Vùng chung làm nên liên kết, và phần lớn năng lượng của nó cũng là thứ đã gặp trong Chương 10.
3. *"Trao đổi" là một bước trên giấy và một diện tích.* Nó không phải là sự đi lại của các electron.
4. *Ở gần liên kết, cả hai bức tranh đều tạm được.* Với kích thước nguyên tử tốt nhất, chúng có 3,49 và 3,78 eV, còn độ sâu đã biết là 4,75 eV.
5. *Ở xa, bức tranh thứ nhất thất bại.* Một nửa của nó vẫn là các ion, và nó kết thúc quá cao chừng 8 eV. Bức tranh thứ hai thì đúng ở đó.
6. *Một lần trộn sửa được cả hai, và khi ấy chúng là một hàm.* Hàm này có 4,03 eV và 75,7 pm. Bức tranh thứ nhất lấy bớt một ít cấu hình thứ hai. Bức tranh thứ hai thêm vào một ít số hạng ion.
7. *Phần còn lại, 0,72 eV,* là hình dạng của các nguyên tử và những cách khác để hai electron tránh nhau.
8. *Spin như nhau thì đẩy nhau.* Vì thế nguyên tử hydrogen chỉ có một liên kết, và vì thế hai phân tử hydrogen không thành một.

## Các công thức và giới hạn của chúng

A(1) thay cho hàm của nguyên tử A ở vị trí của electron 1. Khoảng cách tính bằng bohr và năng lượng tính bằng hartree.

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | -------------- | ------------------------------ |
| $[\mathrm{A}(1) + \mathrm{B}(1)][\mathrm{A}(2) + \mathrm{B}(2)] = C + I$ | @eq:pic-four-terms | cả hai electron ở trong tổng của hai hàm |
| $\Psi_\mathrm{VB} \propto \mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)$ | @def:pic-valence-bond | singlet, mỗi nguyên tử một electron |
| $E_\pm = \dfrac{Q \pm X}{1 \pm S^2}$ | @eq:pic-heitler-london | như trên; dấu trừ cho triplet |
| $\lambda = \dfrac{1 - t}{1 + t}$, $t = -c\,\dfrac{1 + S}{1 - S}$ | @der:pic-one-mixing | hai nguyên tử như nhau, mỗi nguyên tử một hàm |

## Những con số nên nhớ

| Cái gì | Giá trị |
| ---------------------------------------- | -------------------------- |
| độ dài và độ sâu của $\ce{H2}$ | 74,1 pm; 4,75 eV |
| một orbital, kích thước tốt nhất | 73,3 pm; 3,49 eV |
| mỗi nguyên tử một electron, kích thước tốt nhất | 74,8 pm; 3,78 eV |
| hai hàm sau khi sửa | 75,7 pm; 4,03 eV |
| trọng số của các số hạng ion trong đó | 0,26 của các số hạng cộng hoá trị |
| cái giá của $\ce{H+}$ và $\ce{H-}$ từ hai nguyên tử | 12,84 eV |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| A(1), B(2) | $\phi_\mathrm{A}$ ở vị trí của electron 1, $\phi_\mathrm{B}$ ở vị trí của electron 2 | @sec:pic-two-in-the-low-level |
| $\Psi_\mathrm{MO}$ | cả hai electron trong một orbital | @def:pic-mo-function |
| $\Psi_\mathrm{VB}$ | mỗi nguyên tử một electron | @def:pic-valence-bond |
| $C$, $I$ | cặp số hạng cộng hoá trị và cặp số hạng ion | @der:pic-half-ionic |
| $Q$ | năng lượng của hai nguyên tử có các electron mang tên, hartree | @sec:pic-which-area |
| $X$ | năng lượng thuộc về cả hai tích cùng nhau, hartree | @sec:pic-which-area |
| $K$ | lực đẩy giữa hai electron trong vùng chung, một phần của $X$, hartree | @sec:pic-which-area |
| $c$ | hệ số đứng trước cấu hình thứ hai | @sec:pic-one-mixing |
| $\lambda$ | trọng số của các số hạng ion, với 1 cho các số hạng cộng hoá trị | @sec:pic-one-mixing |
| $S$, $\zeta$, $R$ | độ xen phủ, kích thước của nguyên tử, khoảng cách, như trong Chương 10 | @sec:pic-two-in-the-low-level |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và chờ một ngày. Nếu có câu nào bạn không nhớ ra, mục ghi trong ngoặc sẽ giúp bạn.

1. Vì sao một orbital đặt cả hai electron ở một nguyên tử trong một nửa số lần nhìn, ở mọi khoảng cách? (@sec:pic-half-and-half)
2. Phần nào của $X$ làm nên liên kết, và phần nào chống lại nó? (@sec:pic-which-area)
3. Đường cong của một orbital kết thúc ở đâu, và ở đó có gì? (@sec:pic-far-away)
4. Bức tranh thứ nhất cần gì để trở nên đúng, và bức tranh thứ hai cần gì? (@sec:pic-one-mixing)
5. Vì sao "ion 7 phần trăm" là một câu có giấu một sự lựa chọn ở trong? (@sec:pic-how-ionic)
6. Vì sao một nguyên tử hydrogen không giữ được hai bạn cặp? (@sec:pic-what-a-bond-is)
