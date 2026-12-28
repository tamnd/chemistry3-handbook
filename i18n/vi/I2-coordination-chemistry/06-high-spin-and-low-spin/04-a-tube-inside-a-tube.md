---
title: Ống trong ống
source: content/I2-coordination-chemistry/06-high-spin-and-low-spin/04-a-tube-inside-a-tube.md
source_hash: 78a47229
translator: agent:vi-2026-12
reviewed_by: ""
---

Muốn cân thì phải có bột và phải thật kiên nhẫn. Ngày nay, câu hỏi ấy thường được đặt cho một chất lỏng, trong một dụng cụ mà gần như khoa hoá học nào cũng có: máy phổ NMR. Phương pháp này mang tên Dennis Evans, người đã công bố nó năm 1959 [@evans1959]. Chúng tôi chỉ biết bài báo ấy qua tên bài, và mô tả phương pháp theo cách người ta dùng ngày nay [@asik2020].

## Một chất, hai vạch {#sec:spn-two-lines}

Trong NMR, mỗi hạt nhân hydrogen của phân tử trả lời ở một tần số phụ thuộc vào từ trường tại chỗ nó đứng. Nhà hoá học dùng điều đó để biết trong phân tử, nguyên tử nào là láng giềng của nhau. Ở đây ta dùng nó cho một việc đơn giản hơn. Hạt nhân là một đầu dò, nó nói: *chỗ tôi đứng, từ trường mạnh chừng này.*

::: figure fig:spn-tube-in-tube {fig=i2-06-tube-in-tube width=1}
Một ống hẹp đứng trong một ống rộng. Trong cả hai ống là cùng một dung môi với cùng một chất đánh dấu. Chỉ ở ống ngoài mới có thêm phức.
:::

Dung dịch có electron độc thân trở thành một nam châm yếu trong từ trường của máy, đúng như chất bột trong ống của Gouy. Từ trường nhỏ của riêng nó cộng thêm vào từ trường lớn. Vậy một phân tử chất đánh dấu bơi trong ống ngoài chịu từ trường mạnh hơn một chút so với một phân tử y hệt ở ống trong. Hai phân tử có cùng những nguyên tử ấy, cùng những liên kết ấy. Ta tưởng phổ của chất đánh dấu chỉ có một vạch, thế mà lại có hai.

::: figure fig:spn-two-lines {fig=i2-06-two-lines-where-one-was width=1}
Vạch của chất đánh dấu, tính ra bằng máy tính. Ở trên không có phức, hai ống cho cùng một vạch. Ở dưới, ống ngoài có nickel(II), và vạch của nó đã dời đi 0,37 ppm. Thang số tăng về bên trái, theo thói quen của NMR.
:::

Đơn vị *ppm* là phần triệu của từ trường. Dời 0,37 ppm thì ít, nhưng một vạch trong phổ NMR rất hẹp, nên đọc được độ dời ấy không khó.

## Từ héc đến electron {#sec:spn-from-hertz}

Vạch dời đi bao xa? Hẳn phải tuỳ vào hai điều: nam châm của một mol mạnh đến đâu, và trong một xentimét khối có bao nhiêu mol.

::: law law:spn-evans-shift (Độ dời Evans) {lean="none: một định luật rút ra từ phép đo"}
Trong một ống dài nằm dọc theo từ trường, dung dịch có nồng độ phức $c$ làm vạch của mọi thứ trong nó dời đi một phần bằng
$$\frac{\Delta f}{f} = \frac{4\pi}{3}\,c\,\chi_\mathrm{m}$$
của tần số $f$ của máy, với $c$ tính bằng $\unit{mol/cm^3}$ và $\chi_\mathrm{m}$ tính bằng $\unit{cm^3/mol}$.
:::

::: figure fig:spn-hertz {fig=i2-06-hertz-to-electrons width=1}
Đường về, từ con số đọc được đến số electron độc thân. Hai bước cuối là hai bước của @sec:spn-staircase.
:::

::: example ex:spn-evans-shift (Dời đi 148 héc)
*Câu hỏi.* Một dung dịch chứa 20 mmol/L một phức nickel(II). Ở 400 MHz, vạch của chất đánh dấu ở ống ngoài cách vạch ở ống trong 148 Hz. Nhiệt độ là 287 K. Nickel có mấy electron độc thân?

*Độ dời.* $148\ \unit{Hz} / 400 \times 10^6\ \unit{Hz} = 0{,}370 \times 10^{-6}$, tức là 0,370 ppm.

*Nồng độ.* Một lít có 1000 xentimét khối, vậy 20 mmol/L là $2{,}0 \times 10^{-5}\ \unit{mol/cm^3}$.

*Độ cảm từ.* Theo định luật,
$$\chi_\mathrm{m} = \frac{3}{4\pi} \times \frac{\qty{0.370e-6}{}}{\qty{2.0e-5}{}} = \qty{4.42e-3}{}\ \unit{cm^3/mol}.$$

*Moment.* $2{,}828 \times \sqrt{0{,}00442 \times 287} = 3{,}18$. Đó là giá trị của nickel(II) với hai electron độc thân, như trong @ex:spn-nickel-too-high.

*Con số ấy nói gì.* Các số trong ví dụ này không đọc từ một phổ nào. Chúng tôi đi ngược lại, tính độ dời từ số đo trên bột năm 1929. Độ dời thật cũng cỡ như vậy: trong một bài báo năm 2025, ba phức của nickel, sắt và manganese làm vạch dời 0,07, 0,17 và 0,30 ppm, và từ đó các tác giả tìm ra moment 3,1, 5,0 và 5,9 [@skavenborg2025].
:::

Ba moment trong bài báo ấy nói gì? Hai electron độc thân, bốn và năm. Cả ba ion hoặc có spin cao, hoặc không có gì để chọn.

::: remark
**Sai số nằm ở đâu.** Moment tỉ lệ với căn bậc hai của độ dời, nên nồng độ sai 4 % thì moment chỉ sai 2 %. Ở đây các lớp đầy cũng đẩy ra, và ta hiệu chỉnh chúng như trước. Đáng ngại hơn là một phức tan rã trong dung dịch. Khi đó các vạch vẫn báo cáo trung thực, nhưng về một thứ không còn là chất trong lọ nữa.
:::

Còn một cách dùng nữa. Nếu đã biết kim loại và moment của nó, ta có thể dùng định luật theo chiều ngược lại để tìm *nồng độ* từ độ dời. Người ta đã làm như vậy với ion của các lanthanide trong mẫu mô [@hingorani2013].

::: figure fig:spn-check-shift {fig=i2-06-check-read-the-shift width=1}
Hai dung dịch, đều có 20 mmol/L và ở cùng nhiệt độ. Vạch nhỏ là của ống trong, vạch cao là của ống ngoài. Một dung dịch chứa nickel(II), dung dịch kia chứa manganese(II).
:::

::: check chk:spn-shift
Hãy xem @fig:spn-check-shift.

1. Dung dịch nào chứa manganese? Hãy nói vì sao nhìn ra được mà không cần tính.
2. Hai độ dời hơn kém nhau mấy lần? Nếu chỉ kể spin thì phải là mấy lần?
3. Nếu nồng độ ở A chỉ là 10 mmol/L thì vạch cao nằm ở đâu?
4. Dung dịch thứ ba, có phức cobalt(III) với sáu ammonia, chỉ cho một vạch. Máy có hỏng không?
:::
