---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/01-what-can-a-molecule-do-with-light/summary.md
source_hash: f1b1e3d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chất khí trong suốt lấy ánh sáng ở vài vị trí chính xác và không lấy ở đâu khác. Mỗi vị trí là khoảng cách giữa hai trạng thái của các phân tử, và khoảng cách ấy lớn bao nhiêu thì nói phân tử làm việc gì. @fig:wlt-summary-map có bốn việc và các chương nói tiếp về chúng.

::: figure fig:wlt-summary-map {fig=p5-01-summary-map width=1}
Từ một chỗ khuyết trong ánh sáng đến bốn việc. Mỗi ô có cỡ của gói đối với carbon monoxide và chương đọc những vạch như thế.
:::

1. Một photon được lấy trọn hoặc không được lấy. Nó chỉ bị lấy khi năng lượng của nó là hiệu giữa hai trạng thái, và khi phân tử đang ở trạng thái dưới (@law:wlt-energy-must-fit).
2. Một vạch là một hiệu, không bao giờ là một mức. Những cặp mức khác nhau có thể cho cùng một vạch.
3. Số sóng đếm các sóng trong một xentimét. Nó là một năng lượng chia cho $hc$, vì vậy bạn cộng trừ nó được.
4. Nhiệt của căn phòng là 207 cm⁻¹. Những bậc nhỏ hơn nhiều thì được nhiệt lấp đầy. Trạng thái trên của một bậc lớn gấp mười thì trống.
5. Một phân tử có thể quay, dao động, nâng một electron hoặc mất một electron. Với carbon monoxide, các gói là 3,8; 2143; 64 748 và 113 030 cm⁻¹.
6. Thứ tự lúc nào cũng thế, vì hạt nhân nặng gấp hàng nghìn lần electron.
7. Một gói lớn làm việc lớn của nó và làm luôn các việc nhỏ. Vì vậy một dải là một đám vạch.
8. Ánh sáng nâng từ dưới lên, và gọi từ trên xuống mạnh ngang như thế. Cái bạn thấy là hiệu của hai đám đông.
9. Một phân tử đã được nâng lên cũng có thể tự rơi. Với gói nhỏ, ánh sáng được gọi ra làm chủ, và với gói lớn, ánh sáng tự phát làm chủ.
10. Màu quyết định ánh sáng có bị lấy hay không. Độ sáng quyết định bao nhiêu lần.
11. Độ hấp thụ tăng tỉ lệ với số phân tử. Phần đi qua thì không.
12. Một phổ là thương của hai đường cong. Trước hết hãy hỏi mỗi trục ghi gì, và photon giàu nằm ở đầu nào.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $h\nu = E_\mathrm{upper} - E_\mathrm{lower}$ | @eq:wlt-fit | một photon, hai trạng thái sắc nét |
| $E = h\nu = hc/\lambda = hc\,\tilde\nu$ | @eq:wlt-one-energy | luôn luôn, với bước sóng trong chân không |
| $\lambda \times \tilde\nu = 10\,000$ | @eq:wlt-ten-thousand | $\lambda$ tính bằng µm và $\tilde\nu$ tính bằng cm⁻¹ |
| $N_\mathrm{upper}/N_\mathrm{lower} = \mathrm{e}^{-hc\tilde\nu/kT}$ | @eq:wlt-factor | hai trạng thái đơn lẻ, một nhiệt độ |
| gọi ra/tự phát $= 1/(\mathrm{e}^{x}-1)$ | @eq:wlt-called-over-free | $x = h\nu/kT$, và chỉ có ánh sáng của nhiệt độ $T$ |
| $A = -\log_{10}(I/I_0)$ | @eq:wlt-absorbance | một định nghĩa; dùng được đến khoảng 3 |
| $I = I_0\,\mathrm{e}^{-n\sigma l}$ | @eq:wlt-cross-section | ánh sáng có đúng một giá trị số sóng, không mạnh đến mức làm trống trạng thái dưới |
| $\sigma = 3{,}82\times10^{-21}\,\varepsilon$ | @eq:wlt-shadow | $\sigma$ tính bằng cm² cho mỗi phân tử, $\varepsilon$ tính bằng L/(mol cm) |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\nu$ | tần số, Hz | @sec:wlt-counting-waves |
| $\lambda$ | bước sóng, nm hoặc µm | @sec:wlt-counting-waves |
| $\tilde\nu$ | số sóng, cm⁻¹ | @sec:wlt-counting-waves |
| $\tilde T$, $\tilde G(v)$, $\tilde F(J)$ | số hạng phổ của một trạng thái bất kì, của một phân tử dao động và của một phân tử quay, cm⁻¹ | @def:wlt-term-value |
| $N$ | số phân tử trong một trạng thái | @sec:wlt-the-crowd-below |
| $A_{ul}$ | phần của các phân tử ở tầng trên tự rơi trong mỗi giây, s⁻¹ | @def:wlt-spontaneous-emission |
| $B$, $\rho$ | độ mạnh của phân tử đối với ánh sáng, và lượng ánh sáng vừa khớp | @sec:wlt-balance |
| $I/I_0$ | phần ánh sáng đi qua | @sec:wlt-up-or-down |
| $A$ | độ hấp thụ, không có chỉ số | @sec:wlt-up-or-down |
| $\sigma$ | tiết diện hấp thụ, cm² cho mỗi phân tử | @def:wlt-cross-section |
| $n$, $l$ | số phân tử trong một xentimét khối, và độ dài quãng đi tính bằng cm | @def:wlt-cross-section |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| nhiệt của căn phòng, 298 K | 207 cm⁻¹, 2,48 kJ/mol, 0,026 eV |
| một electronvolt | 8066 cm⁻¹ |
| một kilôjun cho mỗi mol | 83,59 cm⁻¹ |
| một cm⁻¹ | 11,96 J/mol, 29,98 GHz |
| bước sóng tính bằng µm nhân với số sóng | 10 000 |
| bậc quay thứ nhất của CO | 3,8 cm⁻¹ |
| bậc dao động thứ nhất của CO | 2143 cm⁻¹ |
| ánh sáng khả kiến | 14 300 đến 25 000 cm⁻¹ |

## Gấp sách lại

1. Hãy nói bằng hai câu một vạch tối là gì. Đừng dùng từ "mức" để gọi vạch.
2. Một vạch nằm ở 1000 cm⁻¹. Hãy cho bước sóng của nó, và nói trạng thái trên có trống trong một căn phòng không.
3. Hãy vẽ hai mức và ba điều mà ánh sáng có thể làm giữa chúng.
4. Vì sao một ngọn đèn sáng gấp mười để nguyên đường cong của phần đi qua như cũ?
5. Có người đưa cho bạn một phổ mà không nói một lời. Bốn câu hỏi đầu tiên của bạn là gì?
