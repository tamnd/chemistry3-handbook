---
title: Mười sáu ô và một con xúc xắc
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/02-sixteen-squares-and-a-die.md
source_hash: 4202d858
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy cho mỗi ô bốn láng giềng. Khi ấy một ô bị lật sẽ mất nhiều hơn, và một câu chuyện dài bắt đầu. Chúng ta khởi đầu với mười sáu ô.

## Bốn láng giềng và không có mép {#sec:nei-four-neighbours}

Xếp 16 ô thành bốn hàng, mỗi hàng bốn ô. Mỗi ô có một láng giềng ở trên, ở dưới, bên trái và bên phải. Với một ô ở mép, chúng ta nối các mép lại với nhau, như đã làm với nước đá ở Chương 9: láng giềng bên phải của ô cuối hàng là ô đầu tiên của chính hàng ấy. Bây giờ mọi ô đều như nhau. Mỗi ô có bốn láng giềng, và cả lưới có $16\times4/2 = 32$ cặp.

::: figure fig:nei-sixteen {fig=p6-13-marks-on-sixteen-squares width=1}
Một lưới 16 ô. Bốn láng giềng của một ô ở trong và của một ô ở góc được đánh dấu. Ô ở góc có hai láng giềng nằm ở mép đối diện.
:::

Lật một ô thì tốn bao nhiêu? Hãy đếm những láng giềng cùng màu với nó. Sau khi lật, chúng khác màu với nó, còn những láng giềng kia thì cùng màu. Mỗi cặp đổi từ cùng màu sang khác màu tốn $2\varepsilon_\mathrm{n}$. Vậy chỉ có năm trường hợp.

::: figure fig:nei-cost-of-turn {fig=p6-13-cost-of-one-turn width=1}
Ô ở giữa bị lật. Khi có 4, 3, 2, 1 hoặc 0 láng giềng cùng màu, việc ấy tốn 8, 4, 0, $-4$ hoặc $-8\,\varepsilon_\mathrm{n}$. Dấu trừ nghĩa là năng lượng được trả cho kho.
:::

## 65 536 cách {#sec:nei-all-ways}

Cái lưới có $2^{16} = 65\,536$ cách. Một chương trình đi qua được tất cả, ghi lại từng năng lượng, và đếm. Không cần phép gần đúng nào. Hai lưới chỉ có một màu có năng lượng thấp nhất, $-32\,\varepsilon_\mathrm{n}$. Một ô sai màu tốn 8, và có 16 ô với 2 màu: 32 cách ở mức $-24$. Ở giữa, tại năng lượng 0, có 20 524 cách.

::: figure fig:nei-ways-energy {fig=p6-13-ways-against-energy width=1}
Số cách của lưới 16 ô ở mỗi mức năng lượng, đếm trọn vẹn. Thang của số cách đi lên theo luỹ thừa của mười.
:::

Ở đây hai phía của tập sách này lại gặp nhau. Thừa số đứng về phía số ít cách có năng lượng thấp, còn số cách thì đứng về phía ở giữa. Cái bạn thấy trong một mẫu là tích của hai thứ.

::: figure fig:nei-product {fig=p6-13-factor-times-ways width=1}
Tỉ lệ của mỗi mức năng lượng, tức là số cách nhân với thừa số Boltzmann rồi chia cho cái tổng. Ở nhiệt độ thấp, lưới một màu chiếm phần lớn. Ở nhiệt độ cao, phần giữa thắng.
:::

Chúng ta cần một con số nói được một cái lưới đồng màu đến đâu. Hãy cộng điểm của mọi ô, bỏ dấu của tổng, rồi chia cho số ô. Đó là điểm trung bình. Nó bằng 1 khi mọi ô cùng màu. Với một lưới lớn, nó gần bằng 0 khi các màu trộn lẫn.

::: example ex:nei-sixteen (Mười sáu ô ở ba nhiệt độ)
Phép đếm đủ cho, tính trên mỗi ô:

| $kT/\varepsilon_\mathrm{n}$ | năng lượng, tính bằng $\varepsilon_\mathrm{n}$ | điểm trung bình | cả 16 ô cùng màu |
| ---: | ---: | ---: | ---: |
| 2,0 | $-1{,}755$ | 0,919 | 66 % |
| 2,5 | $-1{,}379$ | 0,765 | 34 % |
| 3,0 | $-1{,}017$ | 0,601 | 15 % |

*Nhìn lại.* Từ 2,0 đến 3,0, sự đồng màu giảm dần từng bước. Mười sáu ô cũng không có bước chuyển đột ngột nào. Và trong một lưới nhỏ thế này, điểm trung bình không bao giờ về đến không: với 16 đồng xu cũng vậy, chỉ một phần năm số lần tung có đúng 8 mặt ngửa.
:::

## Con xúc xắc là một nhiệt kế {#sec:nei-die}

Một lưới 100 ô có $2^{100}$ cách, và không chương trình nào đi qua hết được. F5 đã chỉ một lối ra (@sec:rnd-metropolis). Đừng đếm mọi cách. Hãy *đi* từ cách này sang cách khác, theo một quy tắc ghé thăm mỗi cách nhiều lần đúng như tỉ lệ của nó.

::: definition def:nei-die (Quy tắc cho một ô)
Đến một ô, và xem lật nó thì tốn bao nhiêu. Nếu lật mà không tốn gì hoặc còn trả lại năng lượng thì hãy lật. Nếu tốn $\Delta E$ thì lật với xác suất $\mathrm{e}^{-\Delta E/(kT)}$, còn không thì để ô ấy yên. Rồi đi đến ô tiếp theo.
:::

Trên lưới của chúng ta, chỉ có hai cái giá lớn hơn không: 4 và 8. Ít như thế thì một con xúc xắc thay được máy tính.

::: example ex:nei-one-die (Con xúc xắc có nhiệt độ nào?)
Với một lần lật tốn $4\varepsilon_\mathrm{n}$, chỉ lật khi bạn gieo được mặt sáu. Xác suất của việc ấy là 1/6. Quy tắc đòi hỏi
$$ \mathrm{e}^{-4\varepsilon_\mathrm{n}/(kT)} = \frac16, \qquad\text{nên}\qquad kT = \frac{4\varepsilon_\mathrm{n}}{\ln6} = \qty{2.232}{}\,\varepsilon_\mathrm{n}. $$

*Còn khi tốn 8?* Quy tắc đòi hỏi $\mathrm{e}^{-8\varepsilon_\mathrm{n}/(kT)} = \left(\tfrac16\right)^2 = \tfrac1{36}$. Đó là hai mặt sáu trong hai lần gieo. Vậy một con xúc xắc đúng cho cả hai.

*Nhìn lại.* Con xúc xắc nhiều mặt hơn là một nhiệt kế lạnh hơn: 8 mặt cho 1,924. Một đồng xu cho 5,771.
:::

::: figure fig:nei-die-thermometer {fig=p6-13-die-as-thermometer width=1}
Trái: con xúc xắc nói gì với mỗi cái giá. Phải: nhiệt độ ứng với một đồng xu và với những con xúc xắc 4, 6, 8, 12 và 20 mặt.
:::

Bây giờ bạn có thể chơi cái lưới bằng giấy và một con xúc xắc, trong bài thực hành của chương này (@lab:nei-sixteen-squares-and-a-die). Ở nhiệt độ của con xúc xắc, phép đếm đủ cho năng lượng $-1{,}594\,\varepsilon_\mathrm{n}$ trên mỗi ô, điểm trung bình 0,856, và cả mười sáu ô cùng màu trong 50,8 % thời gian.

::: figure fig:nei-play {fig=p6-13-play-the-grid width=1 interactive=p6-13-play-the-grid}
Mười sáu ô do một chương trình chơi ở ba nhiệt độ, sau 0, 1, 2, 5, 10 và 20 lượt. Một lượt đi một lần qua mọi ô. Trong hình động, bạn chọn nhiệt độ và lượt.
:::

Phải chơi bao lâu? Những lượt đầu còn nhớ bạn đã xếp các ô thế nào. Những lượt sau thì không. Khi đó trung bình qua nhiều lượt tiến gần đến phép đếm đủ, nhưng chậm, vì lượt này trông rất giống lượt ngay trước nó.

::: figure fig:nei-game-count {fig=p6-13-your-game-against-the-count width=1}
Điểm trung bình sau 5, 10, 100, 1000 và 10 000 lượt, trong mười ván chơi của chương trình ở nhiệt độ của con xúc xắc. Vạch là phép đếm đủ.
:::

::: check chk:nei-which-step
@fig:nei-check-step vẽ một lưới có các mép nối với nhau. Bốn ô có ghi chữ.

1. Lật mỗi ô trong bốn ô ấy thì tốn bao nhiêu?
2. Với ô nào bạn cần đến con xúc xắc?
:::

::: figure fig:nei-check-step {fig=p6-13-check-which-step width=0.8}
Dành cho @chk:nei-which-step. Các mép nối với nhau. Các chữ nằm trên bốn ô có thể bị lật.
:::
