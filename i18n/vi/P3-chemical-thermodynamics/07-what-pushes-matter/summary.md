---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/summary.md
source_hash: 07c0eb5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Các mililít ấy là của ai? Trong hỗn hợp của trang mở đầu, nước chiếm 484 mL và cồn chiếm 481. Mỗi bên đã nhường một ít chỗ, 16 và 19 mL. Bạn tìm ra điều này bằng một cái thước, và cũng cái thước ấy tìm ra những cái giá tính bằng năng lượng. @fig:pot-summary-what-pushes có cả chương trên một trang.

::: figure fig:pot-summary-what-pushes {fig=p3-07-summary-what-pushes width=1}
Một đại lượng và bốn cách dùng: đọc nó như một độ dốc, so sánh nó ở hai nơi, tính nó bằng một logarit, và thêm một số hạng cho mỗi cách khác để giữ năng lượng.
:::

1. Thế hoá học $\mu_\mathrm{B}$ là độ biến thiên của năng lượng Gibbs khi thêm một mol B nữa, trong khi nhiệt độ, áp suất và mọi lượng chất khác giữ nguyên (@def:pot-chemical-potential).
2. Vật chất tự đi từ nơi có $\mu$ cao hơn đến nơi có $\mu$ thấp hơn, và nó dừng khi hai bên bằng nhau (@law:pot-downhill). "Từ nơi nhiều đến nơi ít" chỉ đúng khi môi trường như nhau.
3. Năng lượng Gibbs của một hỗn hợp là tổng của các lượng chất nhân với thế hoá học của chúng, không còn dư số hạng nào.
4. Với một chất khí, $\mu$ tăng theo logarit của áp suất riêng phần của nó, và trong dung dịch loãng thì theo logarit của nồng độ. Mỗi lần gấp mười là 5,71 kJ/mol ở 25 °C.
5. Các chất khí tự trộn vào nhau vì cuối cùng mỗi chất có áp suất riêng phần thấp hơn. Hai căn phòng chứa cùng một chất khí thì không được lợi gì.
6. Mỗi đại lượng gấp đôi cùng với hệ đều có một phần cho mỗi chất. Tiếp tuyến của đường cong cho một mol hỗn hợp cho cả hai phần ở hai đầu của nó.
7. Trong một hỗn hợp ở nhiệt độ và áp suất không đổi, các $\mu$ của những chất trong đó không thể thay đổi độc lập với nhau (@der:pot-gibbs-duhem).
8. Với một ion, điện áp thêm vào $zF\varphi$, và trên một ngọn đồi, độ cao thêm vào $Mgh$.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$ | @eq:pot-dg | chỉ có công của áp suất |
| $G = \sum n_\mathrm{B}\mu_\mathrm{B}$ | @eq:pot-sum | luôn đúng, với các $\mu$ của chính hỗn hợp này |
| $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ | @eq:pot-dmu-dp | một chất tinh khiết ở nhiệt độ không đổi |
| $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln(p_\mathrm{B}/p^\circ)$ | @eq:pot-gas-in-mixture | khí lí tưởng, $p^\circ = \qty{1}{bar}$ |
| $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln(c_\mathrm{B}/c^\circ)$ | @eq:pot-solute | dung dịch loãng, với ion thì thấp hơn 0,1 mol/L rất nhiều |
| $\Delta_\mathrm{mix}G = RT\sum x_\mathrm{B}\ln x_\mathrm{B}$ | @eq:pot-mixing | khí lí tưởng, 1 mol, áp suất tổng không đổi |
| $S\,\mathrm{d}T - V\,\mathrm{d}p + \sum n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0$ | @eq:pot-gibbs-duhem | chỉ có công của áp suất |
| $\tilde\mu = \mu + zF\varphi$ | @eq:pot-electrochemical | ion trong hai dung dịch có cùng dung môi |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\mu_\mathrm{B}$ | thế hoá học của B, J/mol hoặc kJ/mol | @sec:pot-open-account |
| $\mu^\circ_\mathrm{B}$ | cũng đại lượng ấy ở 1 bar với chất khí, hoặc với dung dịch loãng được kéo dài đến 1 mol/L | @sec:pot-pressure |
| $V_\mathrm{B}$ | thể tích mol riêng phần của B, cm³/mol | @sec:pot-room-of-a-mole |
| $V_\mathrm{m}$ | thể tích của một mol chất tinh khiết hoặc hỗn hợp, cm³/mol | @sec:pot-tangent |
| $x_\mathrm{B}$ | phần mol của B, không có đơn vị | @sec:pot-plain-sum |
| $z$ | số điện tích của một ion, kể cả dấu | @sec:pot-ions |
| $\varphi$ | điện thế, V | @sec:pot-ions |
| $\tilde\mu$ | thế điện hoá, J/mol hoặc kJ/mol | @sec:pot-ions |

## Những con số nên nhớ

| Đại lượng | Con số |
| -------------------------------------------- | ------------ |
| $RT$ ở 25 °C | 2,479 kJ/mol |
| áp suất hoặc nồng độ gấp đôi, 25 °C | 1,72 kJ/mol |
| gấp mười, 25 °C | 5,71 kJ/mol |
| gấp mười, tính thành điện áp với $z = 1$, 37 °C | 61,5 mV |
| 0,1 V cho một mol ion có $z = 1$ | 9,65 kJ/mol |
| thêm một bar lên nước lỏng | 1,8 J/mol |

## Gấp sách lại

1. Vì sao $\mu$ là độ dốc của $G$ chứ không phải $G$ chia cho lượng chất? Khi nào hai thứ ấy là một?
2. Hãy kể cho một người nghe vì sao vào một đêm trời trong, sương đọng trên cỏ, mà không dùng chữ "nhiều" và chữ "ít".
3. Vẽ một đường cong $V_\mathrm{m}$ võng xuống, đặt một cái thước lên nó, và chỉ xem hai thể tích riêng phần nằm ở đâu.
4. Hai số hạng nào làm nên cái giá của ion sodium trên đường ra khỏi tế bào? Đường thì không có số hạng nào trong hai số hạng ấy?
