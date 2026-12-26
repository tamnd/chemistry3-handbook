---
title: Tóm tắt
source: content/P7-electrochemistry/03-ions-are-never-alone/summary.md
source_hash: afcdd998
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ion được tính ít hơn một vì nó kéo về quanh mình một chút phần dư của điện tích trái dấu. Phần dư ấy rất loãng, nó là trung bình của nhiều khoảnh khắc, và nó đáng giá vài phần mười kilôjun. @fig:com-summary-map vẽ con đường đi từ lực kéo đến căn bậc hai.

::: figure fig:com-summary-map {fig=p7-03-summary-map width=1}
Từ một lực kéo đến bốn thứ mà bạn đo được. Các khung đậm là những con số mà thí nghiệm cho.
:::

1. Quanh một ion, lực kéo của điện tích và cái xô của nhiệt tạo ra một phần dư nhỏ trái dấu. Số trung bình ấy là đám mây ion.
2. Điện tích của đám mây đúng bằng và trái dấu với điện tích của ion, vì cả dung dịch không mang điện.
3. Ở 0,01 mol/L, quả cầu có bán kính bằng độ dài Debye chứa 0,7 ion mỗi loại. Một bức ảnh không cho thấy đám mây. Hàng trăm bức thì có.
4. Bề dày tỉ lệ với một chia cho căn của lực ion (@def:com-debye-length). Nó là tính chất của dung dịch, không phải của ion.
5. Con đường đến đó có bốn bước: xác suất, điện tích, một đường thẳng và định luật của điện trường. Đường thẳng tốn ít khi điện tích là một và tốn nhiều khi điện tích là ba.
6. Đối với ion, đám mây có tác dụng như điện tích của nó đặt ở khoảng cách $\lambda_\mathrm{D}$. Điều đó hạ năng lượng của ion, và $\ln\gamma$ bằng trừ một nửa tỉ số của hai độ dài (@der:com-limiting-law).
7. Định luật giới hạn chỉ nhìn thấy điện tích. Nó dừng ở khoảng 0,005 mol/kg, nơi đám mây không còn dày hơn hẳn một ion.
8. Một cỡ $a$ đưa định luật đi xa hơn (@law:com-with-size). Đó là một con số mà bạn khớp. Không phải lúc nào nó cũng là một khoảng cách.
9. Một muối lạ cho chất rắn tan thêm, vì nó làm các ion trong nước được tính ít hơn.
10. Đám mây hãm một ion đang đi hai lần: nước của đám mây chảy theo chiều ngược lại, và đám mây đến muộn. Cả hai tỉ lệ với căn của nồng độ.

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------ | ------------ | ------------------------------ |
| $\lambda_\mathrm{D} = \sqrt{\varepsilon_\mathrm{r}\varepsilon_0RT/(2F^2\rho I_m)}$ | @eq:com-length | luôn luôn, vì là định nghĩa |
| $\varphi(r) = \frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0r}\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$ | @eq:com-cloud | $e\varphi$ nhỏ hơn hẳn $k_\mathrm{B}T$ |
| $\ln\gamma_\mathrm{B} = -z_\mathrm{B}^2\,r_\mathrm{c}/(2\lambda_\mathrm{D})$ | @eq:com-two-lengths | đến khoảng 0,005 mol/kg |
| $\lg\gamma_\pm = -A\,\lvert z_+z_-\rvert\sqrt{I_m}$ | @eq:com-limiting-salt | cùng định luật ấy, cho một muối |
| $\lg\gamma_\pm = -\frac{A\,\lvert z_+z_-\rvert\sqrt{I_m}}{1 + Ba\sqrt{I_m}}$ | @eq:com-with-size | đến 0,1 mol/kg, với $a$ đã khớp |
| $s = s_0/\gamma_\pm$ | @eq:com-solubility | không có ion chung, không có cặp ion |
| $v_\text{gió} = \lvert z_\mathrm{B}\rvert eE/(6\pi\eta_\mathrm{v}\lambda_\mathrm{D})$ | @eq:com-wind | dung dịch loãng |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $r_\mathrm{c}$ | tầm với của một điện tích đơn khi chống lại nhiệt, nm | @sec:com-pull-and-heat |
| $\lambda_\mathrm{D}$ | độ dài Debye, nm | @sec:com-four-steps |
| $I_m$ | lực ion, mol/kg | @sec:com-four-steps |
| $\gamma_\pm$ | hệ số hoạt độ trung bình, không có đơn vị | @sec:com-pairs |
| $A$ | độ dốc của định luật giới hạn, không có đơn vị | @sec:com-what-it-feels |
| $B$ | một chia cho độ dài Debye ở 1 mol/kg, 1/nm | @sec:com-size |
| $a$ | khoảng cách ngắn nhất của hai ion, một số phải khớp, nm | @sec:com-size |
| $s$, $s_0$ | độ tan khi có và không có muối lạ, mol/L | @sec:com-more-dissolves |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| tầm với của một điện tích đơn trong nước ở 25 °C | 0,715 nm |
| độ dài Debye ở 0,1, 0,01 và 0,001 mol/kg | 0,96, 3,0 và 9,6 nm |
| số ion mỗi loại trong quả cầu ở 0,01 mol/L | 0,7 |
| phần đám mây nằm trong một độ dài Debye | 26 phần trăm |
| năng lượng mà đám mây lấy đi ở 0,01 mol/kg | 0,29 kJ/mol |
| $A$ và $B$ trong nước ở 25 °C | 0,510 và 3,28 nm⁻¹ |
| $\gamma$ ở 0,1 mol/kg, điện tích đơn | khoảng 0,78 |
| thời gian để đám mây hình thành lại, 0,01 mol/L | 2 ns |

## Gập sách lại

1. Vẽ đám mây của một ion dương hai lần: một lần là một khoảnh khắc, một lần là số trung bình.
2. Vì sao điện tích của đám mây đúng bằng −1, dù không ion nào bắt buộc phải có mặt ở đó?
3. Tìm ra căn của nồng độ trên mặt sau phong bì, chỉ với ba từ "quả cầu", "số ion" và "độ lệch".
4. Một hệ số hoạt độ bằng 0,90. Hãy kể cho một người bạn: cái gì bớt đi 10 phần trăm, và cái gì thì không.
5. Bạn có một muối mới và một buổi chiều. Phép đo nào giúp bạn nhiều nhất, và bạn tính gì từ nó?
