---
title: Tóm tắt
source: content/Q1-quantum-chemistry/06-spin-and-pauli/summary.md
source_hash: 416a3bc3
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:spi-summary-sign kể đường đi của chương trong bốn hình. Hãy kể lại cho một người nghe, và bắt đầu từ dấu trừ.

::: figure fig:spi-summary-sign {fig=q1-06-summary-sign width=1}
Cái dấu trên mặt phẳng của hai electron, lỗ trống, các hàng của bảng tuần hoàn, và hòn đá.
:::

- *Spin.* Đo theo hướng nào cũng được một trong hai câu trả lời (@law:spi-half). Hai phần góp mô tả một spin, và mũi tên của các phần góp xoay một nửa góc của nam châm (@der:spi-half-angle).
- *Không có tên.* Đổi chỗ hai electron không làm thay đổi điều gì đo được. Vậy hàm giữ nguyên hoặc đổi dấu (@sec:spi-exchange).
- *Dấu của electron.* Với electron, đó là dấu trừ, khi vị trí và spin cùng đổi cho nhau (@law:spi-antisymmetry). Hai electron không bao giờ ở trong một trạng thái (@thm:spi-pauli).
- *Lỗ trống.* Các electron cùng spin không bao giờ được tìm thấy ở cùng một chỗ, kể cả khi không có điện tích. Hai electron làm thành singlet thì được tìm thấy ở gần nhau nhiều hơn hai electron có tên (@ex:spi-two-in-a-box).
- *Singlet và triplet.* Phần spin và phần vị trí mang dấu ngược nhau (@def:spi-singlet-triplet). Khi các orbital cố định, hai mức cách nhau $2K_{ab}$, và triplet thấp hơn (@der:spi-exchange).
- *Vì sao triplet thấp hơn.* Trong helium thật, electron ngoài của triplet vào gần hạt nhân hơn. Lực hút thắng, và lực đẩy thậm chí còn lớn hơn một chút (@sec:spi-who-lowers).
- *Định thức.* Mỗi electron một hàng, mỗi trạng thái một cột. Hai cột giống nhau nghĩa là không có trạng thái như thế, và hai hàng giống nhau nghĩa là lỗ trống (@def:spi-slater). Một định thức để các electron khác spin gặp nhau tự do (@sec:spi-what-it-promises).
- *Thế giới.* Không có cái dấu ấy thì bảng tuần hoàn không có hàng, và vật chất sẽ lún vào chính nó (@sec:from-lithium-to-stone).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $P_\uparrow = \cos^2\frac\theta2$ | @eq:spi-chance | spin đang lên theo một hướng, và nam châm hỏi theo một hướng khác, lệch $\theta$ |
| $\Psi_\pm = \frac{1}{\sqrt2}[\psi_a(1)\psi_b(2) \pm \psi_b(1)\psi_a(2)]$ | @eq:spi-two-kinds | hai orbital khác nhau, trực giao với nhau |
| $\Psi(\ldots2\ldots1\ldots) = -\Psi(\ldots1\ldots2\ldots)$ | @eq:spi-antisymmetry | luôn đúng, với electron |
| $E_\pm = E_0 + J_{ab} \pm K_{ab}$ | @eq:spi-j-and-k | bậc một, các orbital giữ cố định |
| $\Psi = \frac{1}{\sqrt{N!}}\,\lvert\,\cdots\rvert$ | @eq:spi-slater | một bộ $N$ trạng thái; phần lớn các hàm thật cần nhiều hơn một định thức |
| $E = \frac{N(N+1)(N+2)}{12}E_1$ | @eq:spi-many-in-a-box | hộp phẳng, $N$ chẵn, không có lực đẩy |

Có ba kết quả đáng thuộc lòng: một nam châm ở 60° cho 3 trong 4, hai electron cùng spin không bao giờ ở cùng một chỗ, và trong helium 1s2s, triplet nằm thấp hơn singlet 0,80 eV.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| ↑, ↓ | các trạng thái spin "lên" và "xuống" theo $z$ | @sec:spi-two-numbers |
| $a$, $b$ | phần góp của ↑ và ↓ trong trạng thái của một spin | @eq:spi-two-shares |
| $\theta$ | góc giữa hướng của spin và nam châm | @eq:spi-chance |
| $\Psi(x_1, x_2)$ | hàm của hai electron trên một đường thẳng, 1/nm | @sec:spi-plane |
| $\Psi_+$, $\Psi_-$ | hàm giữ nguyên dấu và hàm đổi dấu khi đổi chỗ | @eq:spi-two-kinds |
| $J_{ab}$ | tích phân Coulomb, lực đẩy giữa hai đám mây, eV | @eq:spi-coulomb |
| $K_{ab}$ | năng lượng trao đổi, eV | @eq:spi-exchange-integral |
| $V_{12}$ | thế năng của lực đẩy giữa hai electron, eV | @der:spi-exchange |
| $\zeta$ | điện tích mà một đám mây dường như cảm thấy | @eq:spi-all-in-1s |
| $N$ | số electron | @def:spi-slater |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày. Câu nào không nhớ ra thì đến mục ghi trong ngoặc.

1. Một nguyên tử đang lên theo $z$. Sau một nam châm xoay 90°, các xác suất là bao nhiêu, và nguyên tử đã quên điều gì? (@sec:spi-three-magnets)
2. Vì sao một lần đổi chỗ chỉ có thể mang đến thừa số $+1$ hoặc $-1$? (@sec:spi-exchange)
3. Hai electron không có điện tích và có cùng spin. Vì sao không bao giờ tìm thấy chúng ở cùng một chỗ? (@sec:spi-hold-one)
4. Singlet và triplet là gì, và cái nào có thể ở trong một orbital duy nhất? (@sec:spi-spin-functions)
5. Một định thức có hai cột giống nhau nói gì về electron? Còn một định thức có hai hàng giống nhau? (@sec:spi-three-rows)
6. Hai nguyên tử helium sẽ ra sao nếu electron mang dấu cộng? (@sec:spi-stone)
