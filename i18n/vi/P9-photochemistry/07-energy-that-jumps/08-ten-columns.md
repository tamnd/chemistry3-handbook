---
title: Mười cột và một căn bậc sáu
source: content/P9-photochemistry/07-energy-that-jumps/08-ten-columns.md
source_hash: 414ba25c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phổ thật, mười cột, và một phép cộng mà một chương trình đã làm trước bạn. Bạn cần một cây bút chì và một máy tính bỏ túi có phím căn, hoặc rất nhiều kiên nhẫn.

## Câu hỏi {#sec:rul-columns-question}

*Một khoảng cách Förster do ai đó tính bằng tay thì tốt đến đâu?*

Bên cho là mTurquoise2, và bên nhận là mVenus. Các con số là độ cao của các phổ mở ở mỗi nanômét thứ mười lăm [@fpbasespectra2026]. $F$ là sự phát sáng của bên cho, với đỉnh là một. $a$ là dải của bên nhận, với đỉnh là một. Hàng cuối đỡ cho bạn phép tính luỹ thừa bốn: đó là $(\lambda/100\ \mathrm{nm})^4$.

| $\lambda$, nm | 435 | 450 | 465 | 480 | 495 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $F$ | 0,00 | 0,04 | 0,63 | 0,92 | 0,76 |
| $a$ | 0,03 | 0,05 | 0,12 | 0,29 | 0,40 |
| $(\lambda/100)^4$ | 358 | 410 | 468 | 531 | 600 |

Table: Hai protein, nửa đầu.

| $\lambda$, nm | 510 | 525 | 540 | 555 | 570 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $F$ | 0,70 | 0,42 | 0,29 | 0,19 | 0,11 |
| $a$ | 0,86 | 0,48 | 0,03 | 0,00 | 0,00 |
| $(\lambda/100)^4$ | 677 | 760 | 850 | 949 | 1056 |

Table: Hai protein, nửa sau.

**Chưa có người nào làm thử bài này.** Một chương trình đã đi qua tất cả các bước.

::: lab lab:rul-overlap-by-hand (Tính sự xen phủ bằng tay) {kind=data data=glowing-spectra}

1. *Đoán.* Nhìn hai hàng $F$ và $a$. Cột nào sẽ góp nhiều nhất vào sự xen phủ? Viết ra.
2. *Nhân.* Ở mỗi cột, tính $F \times a \times (\lambda/100)^4$. Ba chữ số là đủ.
3. *Cộng.* Cộng mười tích lại. Cộng cả mười con số $F$. Chia tổng thứ nhất cho tổng thứ hai.
4. *Đơn vị.* Nhân với hệ số của bên nhận, 104 000 L/(mol cm), và với $10^8$, vì $(100\ \mathrm{nm})^4 = 10^8\ \mathrm{nm^4}$. Đó là $J_\mathrm{ov}$.
5. *Căn.* Đặt nó vào @eq:rul-r0 với $\kappa^2 = 2/3$, $\Phi_\mathrm{f} = 0{,}93$ và $n = 1{,}33$. Tích của ba thừa số đứng trước $J_\mathrm{ov}$ là 0,198. Lấy căn bậc sáu, chẳng hạn là căn bậc ba của căn bậc hai.
6. *Làm hỏng nó.* Cho $J_\mathrm{ov}$ lớn thêm một phần mười, và tính $R_0$ lần nữa.

:::

## So sánh {#sec:rul-columns-compare}

*Bước 1.* Tích lớn nhất đứng ở 510 nm. Bên cho có đỉnh ở 474 nm và bên nhận ở 515 nm. Sự xen phủ nằm giữa chúng, gần bên nhận hơn.

*Bước 3.* Các tích là 0; 0,8; 35,4; 141,7; 182,4; 407,6; 153,2; 7,4; 0 và 0. Tổng của chúng là 928. Tổng của $F$ là 4,06, và tỉ số là 229.

*Bước 4.* $J_\mathrm{ov} = 229 \times 104\,000 \times 10^8 = 2{,}38 \times 10^{15}\ \mathrm{L\,nm^4/(mol\,cm)}$. Chương trình, với một cột cho mỗi nanômét, tìm được $2{,}30 \times 10^{15}$. Bạn cao hơn 3 phần trăm.

*Bước 5.* $0{,}198 \times 2{,}38 \times 10^{15} = 4{,}71 \times 10^{14}$. Căn bậc hai là $2{,}17 \times 10^7$, căn bậc ba của số này là 279, và $0{,}0211 \times 279 = 5{,}89$ nm. Chương trình có 5,85 nm.

*Bước 6.* Tầm với tăng từ 5,89 lên 5,98 nm, tức 1,6 phần trăm.

Vậy mười cột và một cây bút chì cho một cái thước tốt chẳng kém của ai. Sai số trong phép cộng của bạn nhỏ hơn nhiều so với độ không đảm bảo đến từ các mũi tên.

## Thay đổi một điều {#sec:rul-columns-change}

Chỉ lấy năm cột 435, 465, 495, 525 và 555 nm. Rồi chỉ lấy năm cột kia. Hai sự xen phủ cách nhau bao xa, và hai khoảng cách thì sao? Các sự xen phủ là $1{,}93$ và $2{,}81 \times 10^{15}$. Một cái nhỏ quá 16 phần trăm và cái kia lớn quá 22 phần trăm. Các khoảng cách là 5,68 và 6,05 nm. Phần nào của phép tính đã cứu bạn?
