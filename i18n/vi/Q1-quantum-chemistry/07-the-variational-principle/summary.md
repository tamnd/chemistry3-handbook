---
title: Tóm tắt
source: content/Q1-quantum-chemistry/07-the-variational-principle/summary.md
source_hash: 0b9a44ee
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:gue-summary. Bạn có kể lại được cả chương bằng bốn hình này mà không dùng công thức nào không?

::: figure fig:gue-summary {fig=q1-07-summary-guess width=1}
Một phỏng đoán, năng lượng của nó ở phía trên một vạch, một cái núm đưa năng lượng xuống, và một bảng các diện tích tìm ra hàm trộn tốt nhất.
:::

- *Một đường cong giá bao nhiêu.* Năng lượng của một đường cong bất kì trong hộp là diện tích dưới bình phương của độ dốc chia cho diện tích dưới bình phương của độ cao (@eq:gue-steepness). Đường cong dốc thì đắt.
- *Giới hạn.* Năng lượng của một phỏng đoán là trung bình của các mức đúng. Vậy không phỏng đoán nào nằm thấp hơn mức thấp nhất (@law:gue-variational).
- *Bình phương.* Một phần góp sai $\epsilon$ trong đường cong chỉ tốn $\epsilon^2$ trong năng lượng (@der:gue-square-of-the-error). Vì thế một phỏng đoán xoàng cũng có thể có năng lượng tốt.
- *Một cái núm.* Hãy tính năng lượng với một con số để ngỏ, rồi đi đến chỗ thấp nhất (@alg:gue-one-knob). Một hình chuông cho hydrogen (hiđro) được −0,424 $E_\mathrm{h}$, còn giá trị đúng là −0,5 (@ex:gue-one-bell).
- *Họ hàm.* Phương pháp tìm ra thành viên tốt nhất của một họ, và không bao giờ hơn thế. Hình chuông không có đỉnh nhọn, dù bề rộng của nó là bao nhiêu (@sec:gue-bell-wrong).
- *Hàm trộn.* Với một hàm trộn của những hàm cho trước, bạn không cần dò tìm. Hàm trộn tốt nhất là một vectơ riêng của một bảng các diện tích, và năng lượng của nó là giá trị riêng (@der:gue-two-equations).
- *Thêm hàm.* Thêm một hàm thì năng lượng giảm hoặc giữ nguyên (@thm:gue-more-functions). Một hàm tồi có thể giúp được rất nhiều, như hình chuông hẹp (@ex:gue-two-bells).
- *Sự xen phủ.* Các hàm xen phủ nhau là những trục nghiêng về phía nhau. Bạn đưa sự xen phủ vào phương trình, hoặc trước hết bạn làm cho các trục vuông góc (@sec:gue-make-square).
- *Năng lượng giấu đi điều gì.* Một đại lượng lấy từ chỗ electron ít khi có mặt vẫn có thể sai khi năng lượng đã tốt (@sec:gue-what-energy-hides).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $E[\phi] = \frac{\int\phi\hat H\phi\,\mathrm{d}\tau}{\int\phi^2\,\mathrm{d}\tau} \ge E_1$ | @eq:gue-variational | phỏng đoán bất kì theo đúng các quy tắc, với toán tử đúng |
| $\frac{E}{E_1} = \frac{L^2}{\pi^2}\frac{\int\phi'^2\,\mathrm{d}x}{\int\phi^2\,\mathrm{d}x}$ | @eq:gue-steepness | hộp có sàn phẳng, và $\phi$ bằng 0 ở hai bức tường |
| $E - E_1 = \frac{\epsilon^2}{1 + \epsilon^2}(E_j - E_1)$ | @eq:gue-square | một trạng thái sai $j$ với phần góp $\epsilon$ |
| $\frac{E}{E_\mathrm{h}} = \frac32 g - 2\sqrt{\frac{2g}{\pi}}$ | @eq:gue-bell-energy | một hình chuông ở một proton, $g$ khi đo độ dài bằng bohr |
| $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$ | @eq:gue-two-by-two | các viên gạch đã chuẩn hoá và không xen phủ |
| $(H_{11} - E)(H_{22} - E) = (H_{12} - ES_{12})^2$ | @eq:gue-determinant | hai hàm đã chuẩn hoá |
| $\mathsf{HC} = \mathsf{SCE}$ | @eq:gue-secular | số hàm cho trước bất kì |

Ba con số đáng thuộc lòng: 1,3 phần trăm cho parabol trong hộp, 15 phần trăm cho một hình chuông ở hydrogen, và 0,24 cho mật độ của hình chuông này ở hạt nhân.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\phi$ | một hàm thử | @sec:gue-cost-of-a-curve |
| $E[\phi]$ | năng lượng trung bình của $\phi$, J, eV hoặc $E_\mathrm{h}$ | @eq:gue-average |
| $E_1, E_2, \ldots$ | các mức đúng, đếm từ dưới lên | @law:gue-variational |
| $c_1, c_2, \ldots$ | phần góp của các trạng thái hoặc của các viên gạch | @eq:gue-mixture |
| $\epsilon$ | phần góp của một trạng thái sai | @eq:gue-square |
| $g$ | số mũ của một hình chuông, khi đo độ dài bằng bohr | @eq:gue-bell |
| $\zeta$ | số mũ của $\mathrm{e}^{-\zeta r}$, khi đo độ dài bằng bohr | @ex:gue-right-family |
| $H_{ab}$, $\mathsf{H}$ | tích phân năng lượng của hai viên gạch $a$ và $b$, và bảng của chúng | @eq:gue-element |
| $S_{ab}$, $\mathsf{S}$ | độ xen phủ của các viên gạch, không có đơn vị, và bảng của chúng | @eq:gue-overlap |
| $\mathsf{C}$, $\mathsf{E}$ | các hàm trộn tốt nhất xếp thành cột, và năng lượng của chúng | @law:gue-secular |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và chờ một ngày. Nếu có câu nào bạn không nhớ ra, mục ghi trong ngoặc sẽ giúp bạn.

1. Vì sao không phỏng đoán nào nằm thấp hơn mức thấp nhất? Hãy nói bằng điểm số của một lớp học. (@sec:gue-average)
2. Làm sao một đường cong sai một phần mười lại có năng lượng chỉ sai một phần trăm? Khi nào thì tệ hơn nhiều? (@sec:gue-square)
3. Hai khoản của một hình chuông quanh một proton là gì, và với hình chuông hẹp thì khoản nào thắng? (@sec:gue-bell)
4. Làm sao tìm được hàm trộn tốt nhất của hai hàm mà không phải dò tìm? (@sec:gue-secular-two)
5. Hai hàm xen phủ nhau. Trong phương trình có gì thay đổi, và làm sao để gỡ sự xen phủ ra? (@sec:gue-overlap)
6. Có người cho bạn xem một hàm có năng lượng tuyệt vời. Bạn hỏi gì? (@sec:gue-what-energy-hides)
