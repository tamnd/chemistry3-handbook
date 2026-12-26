---
title: Tóm tắt
source: content/P7-electrochemistry/01-can-water-carry-a-current/summary.md
source_hash: c563180b
translator: agent:vi-2026-12
reviewed_by: ""
---

Thứ đi qua cái hộp là một đám đông ion, đi bộ, theo hai chiều mà chỉ có một số đếm. Bạn đã tìm ra tốc độ của từng loại mà không nhìn thấy ion nào, chỉ bằng cách chia một điện trở, rồi chia nữa, chia nữa. @fig:mob-summary-map vẽ trọn con đường.

::: figure fig:mob-summary-map {fig=p7-01-summary-map width=1}
Từ số chỉ của một đồng hồ đến một loại ion. Đi xuống ở giữa: cái bạn chia bỏ ở mỗi bước. Ở hai bên: những gì bạn biết được từ con số cuối cùng.
:::

1. Trong kim loại, electron mang dòng điện, còn trong chất lỏng thì ion. Ở chỗ đổi thứ mang điện, một phản ứng hoá học lấy hoặc cho electron.
2. Ion dương và ion âm đi ngược chiều nhau, và hai dòng ấy cộng lại. Mỗi giây, cùng một điện tích đi qua mọi vạch của mạch.
3. Độ dẫn điện thuộc về chất lỏng, không thuộc về cái hộp (@def:mob-conductivity). Độ dẫn điện mol là phần của một mol (@def:mob-molar-conductivity).
4. Với chất điện li mạnh, $\Lambda$ giảm theo một đường thẳng khi vẽ theo $\sqrt{c}$, chừng nào dung dịch còn loãng (@law:mob-root-line).
5. Trong nước nhiều vô tận, mỗi loại ion có phần của riêng mình, và các phần cộng lại (@law:mob-independent-ions). Nhờ thế bạn tính được những giới hạn không ai đo được.
6. Trong acid yếu, phần lớn phân tử chẳng chở gì. Nước nhiều gấp mười thì độ dẫn điện còn khoảng một phần ba, không phải một phần mười.
7. Trong điện trường, một ion đi với tốc độ không đổi, vì nước cản nó. Ở 1 V/cm, các ion thường gặp đi được 1,4 đến 2,8 cm trong một giờ.
8. Cũng lực cản ấy cản một ion đang loang ra. Vì vậy $D$ suy ra được từ độ linh động (@der:mob-einstein).
9. Ion nhỏ giữ nhiều nước hơn và thường đi chậm hơn. $\ce{H+}$ và $\ce{OH-}$ nhanh, vì điện tích chuyển từ phân tử này sang phân tử khác.
10. Số tải của ion là phần của một loại ion trong dòng điện. Nó quyết định chất lỏng ở hai điện cực thay đổi thế nào.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\kappa = l/(RA)$ | @eq:mob-kappa | dòng điện đi thẳng từ bản này sang bản kia, và các chỗ giáp ranh không đáng kể |
| $j = \kappa E$ | @eq:mob-field | ở từng điểm của chất lỏng, với điện trường như trong một bình đo |
| $\Lambda = \kappa/c$ | @eq:mob-molar | luôn luôn, sau khi bớt phần của nước |
| $\Lambda = \Lambda^\circ - S\sqrt{c}$ | @eq:mob-root | chất điện li mạnh, tới khoảng 0,01 mol/L với HCl |
| $\Lambda^\circ = \sum\nu_\mathrm{B}\lambda^\circ_\mathrm{B}$ | @eq:mob-sum | dung dịch loãng vô cùng |
| $\alpha = \Lambda/\Lambda^\circ$ | @eq:mob-degree | chất điện li yếu, có ít ion |
| $\lambda_\mathrm{B} = \lvert z_\mathrm{B}\rvert F u_\mathrm{B}$ | @eq:mob-lambda | luôn luôn |
| $r = \lvert z_\mathrm{B}\rvert e/(6\pi\eta_\mathrm{v}u_\mathrm{B})$ | @eq:mob-radius | viên bi lớn so với các phân tử; với ion thì chỉ là chỉ dẫn thô |
| $D_\mathrm{B} = u_\mathrm{B}RT/(\lvert z_\mathrm{B}\rvert F)$ | @eq:mob-einstein | dung dịch loãng |
| $t_\mathrm{B} = c_\mathrm{B}\lambda_\mathrm{B}/\sum c_i\lambda_i$ | @eq:mob-share | luôn luôn, với $\lambda$ của chính dung dịch này |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\kappa$ | độ dẫn điện, S/m | @sec:mob-length-and-area |
| $\Lambda$, $\Lambda^\circ$ | độ dẫn điện mol, và giá trị của nó ở giới hạn, S m²/mol | @sec:mob-per-mole |
| $\lambda_\mathrm{B}$ | độ dẫn điện mol của một loại ion, S m²/mol | @sec:mob-bricks |
| $u_\mathrm{B}$ | độ linh động, m²/(V s), luôn dương | @sec:mob-speed |
| $z_\mathrm{B}$ | số điện tích của ion, kèm dấu | @sec:mob-speed |
| $E$ | điện trường, V/m, chỉ trong chương này | @sec:mob-length-and-area |
| $j$ | mật độ dòng điện, A/m² | @sec:mob-length-and-area |
| $D_\mathrm{B}$ | hệ số khuếch tán, m²/s | @sec:mob-two-jobs |
| $\eta_\mathrm{v}$ | độ nhớt, Pa s | @sec:mob-drag |
| $t_\mathrm{B}$ | số tải của ion, không có đơn vị | @sec:mob-share |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| độ dẫn điện của nước tinh khiết nhất, 25 °C | $5{,}5\times10^{-6}$ S/m |
| độ dẫn điện của nước biển | 5 S/m |
| $\lambda^\circ$ của một ion thường gặp có một điện tích | 40 đến 80 × 10⁻⁴ S m²/mol |
| $\lambda^\circ$ của $\ce{H+}$ | 350 × 10⁻⁴ S m²/mol |
| tốc độ của $\ce{K+}$ trong 1 V/cm | 7,7 µm/s, 2,8 cm trong một giờ |
| $D$ của một ion thường gặp | hơn $10^{-9}$ m²/s một chút |
| độ dẫn điện tăng cho mỗi độ, gần 25 °C | khoảng 2 phần trăm |

## Gập sách lại

1. Một người bạn nói chất lỏng là một sợi dây dẫn tồi. Trong câu ấy, điều gì đúng và điều gì sai?
2. Hãy kể bằng bốn bước, làm sao từ một đồng hồ chỉ ôm mà đi đến tốc độ của một ion.
3. Vì sao bạn tìm được $\Lambda^\circ$ của acetic acid từ ba chất điện li mạnh, dù không đo được nó? Hãy kể tên ba chất ấy.
4. Vẽ phác $\Lambda$ theo $\sqrt{c}$ cho một acid mạnh và một acid yếu.
5. Vì sao acid loãng đi ở một điện cực, dù cường độ dòng điện chỗ nào cũng như nhau?
