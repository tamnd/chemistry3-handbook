---
title: Hằng số và cách viết
source: content/F1-mathematics-for-chemists/00-front/04-f1-constants.md
source_hash: d2f32f63
translator: agent:vi-2026-12
reviewed_by: ""
---

Toán học còn một chỗ khó chẳng dính gì đến việc suy nghĩ: bạn phải biết người viết viết theo kiểu nào. Trang này nói kiểu của chúng tôi. Hãy mở lại nó khi có kí hiệu làm bạn bối rối, và xem @sec:f1-symbols nếu bạn cần danh sách đầy đủ các chữ cái.

## Các hằng số

Tập này chỉ cần vài hằng số của tự nhiên. Từ năm 2019, phần lớn trong số đó có giá trị chính xác, vì các đơn vị được định nghĩa bằng chính chúng. Các giá trị ở đây là của CODATA 2022 [@codata2022].

| Hằng số | Kí hiệu và giá trị |
| --- | --- |
| hằng số Avogadro | $N_\mathrm{A} = \const[6]{N_A}$ |
| hằng số khí | $R = \const[6]{R}$ |
| hằng số Boltzmann | $k_\mathrm{B} = \const[6]{k_B}$ |
| hằng số Faraday | $F = \const[6]{F}$ |
| tốc độ ánh sáng | $c = \const[6]{c}$ |

Ba con số sau không có đơn vị, và bạn sẽ gặp đi gặp lại chúng:

| Con số | Giá trị | Nó từ đâu đến |
| --- | --- | --- |
| $\mathrm{e}$ | 2,718 282 | sự tăng theo những bước ngày càng nhỏ (@sec:the-number-e) |
| $\ln 2$ | 0,693 147 | mọi chu kì bán huỷ @eq:lgs-half-life |
| $\ln 10$ | 2,302 585 | đổi từ logarit này sang logarit kia @eq:lgs-change |

Một phép tính trong sách giữ mọi chữ số và chỉ làm tròn một lần, ở cuối. Nếu chữ số cuối của bạn lệch một đơn vị so với của chúng tôi thì có lẽ bạn đã làm tròn dọc đường. Toán của bạn không sai gì cả.

## Chúng tôi viết thế nào

| Bạn thấy | Bạn đọc là | Bạn gặp ở |
| ----------------- | ---------------------------------------- | -------- |
| $[\mathrm{A}]$ | nồng độ của A, tính bằng mol/L | Chương 2 |
| $[\mathrm{A}]_0$ | nồng độ của A lúc đầu | Chương 7 |
| $t/\mathrm{s}$ | thời gian chia cho một giây: một con số thuần tuý | Chương 1 |
| $x \approx y$ | $x$ vào khoảng $y$ | Chương 1 |
| $x \propto y$ | $x$ tỉ lệ với $y$: cái này gấp đôi thì cái kia cũng gấp đôi | Chương 11 |
| $\Delta c$ | độ thay đổi của $c$, lúc cuối trừ lúc đầu | Chương 1 |
| $\mathrm{d}c/\mathrm{d}t$ | độ dốc của $c$ theo $t$ tại một thời điểm | Chương 4 |
| $\displaystyle\int_a^b f\,\mathrm{d}x$ | diện tích dưới $f$ từ $a$ đến $b$ | Chương 5 |
| $(\partial p/\partial T)_V$ | độ dốc của $p$ theo $T$ khi giữ $V$ không đổi | Chương 6 |
| $\sum_i x_i$ | tổng của mọi giá trị $x$ | Chương 2 |
| $\bar{x}$ | trung bình của các giá trị $x$ | Chương 2 |
| $\mathbf{a}$ | một mũi tên có độ dài và có hướng, một vectơ | Chương 8 |
| $\mathbf{a}\cdot\mathbf{b}$ | tích vô hướng của hai mũi tên, một con số | Chương 8 |
| $N!$ | $1 \times 2 \times 3$ và cứ thế đến $N$ | Chương 11 |

**Chữ nghiêng và chữ đứng.** Chữ cái viết nghiêng là một đại lượng, chẳng hạn khối lượng $m$. Chữ cái viết đứng là một đơn vị hoặc một cái tên: m là mét. Vì vậy $m = \qty{5}{g}$ và độ dài 5 m chẳng có gì chung ngoài chữ cái ấy.

**Hai loại logarit.** Chúng tôi viết $\log_{10}$ cho logarit cơ số mười và $\ln$ cho logarit cơ số e. Sách khác có khi chỉ viết "log", và nghĩa là một trong hai. Trên máy tính bỏ túi, phím "log" gần như luôn là cơ số mười. Khi không chắc, hãy gõ 100: phím nào cho ra 2 thì phím ấy là cơ số mười.

**Logarit chỉ nhận những con số thuần tuý.** pH là số đối của logarit của nồng độ đã *chia cho* 1 mol/L @eq:lgs-ph. Khi trong một công thức có $\ln k$, chúng tôi muốn nói con số của $k$ tính theo đơn vị mà phần chữ đã nêu.

**Đơn vị đứng ở đâu.** Ở trục của một hình, bạn đọc thấy $t$ (min). Ở đầu một cột, bạn cũng có thể thấy $t/\mathrm{min}$, hoặc "Thời gian, min". Cả ba nói cùng một điều: các con số ấy là số phút.
