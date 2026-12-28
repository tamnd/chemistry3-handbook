---
title: Một chuỗi mắt xích
source: content/P6-statistical-thermodynamics/12-ups-and-downs/03-a-chain-of-links.md
source_hash: 057d3331
translator: agent:vi-2026-12
reviewed_by: ""
---

RNA là một chuỗi, protein và cao su cũng thế. Trước khi kéo một chuỗi, bạn phải biết nó làm gì khi không ai kéo. Lần này cũng vậy, chẳng có gì để làm ngoài việc đếm.

## Mười lần tung đồng xu {#sec:ups-ten-throws}

Lấy một chuỗi mắt xích nằm trên một đường thẳng. Mỗi mắt xích chỉ sang phải hoặc sang trái. Hướng nào cũng không tốn năng lượng, và không mắt xích nào để ý đến các mắt xích kia. Một đồng xu quyết định: mặt ngửa là sang phải, mặt sấp là sang trái. Mười lần tung cho một chuỗi mười mắt xích, và đầu cuối của nó nằm đâu đó trên đường thẳng.

::: figure fig:ups-coins {fig=p6-12-chain-by-coins width=1}
Mười lần tung làm ra một chuỗi mười mắt xích. Các mắt xích được vẽ cái nọ dưới cái kia để bạn thấy từng cái. Chuỗi này kết thúc ở chỗ cách điểm đầu hai mắt xích về bên phải.
:::

::: example ex:ups-ten-links (Đầu cuối ở đâu?)
Mười mắt xích có $2^{10} = 1024$ cách. Nếu có $r$ mắt xích chỉ sang phải thì đầu cuối nằm ở $r - (10 - r) = 2r - 10$. Số cách là số cách chọn $r$ mắt xích trong mười mắt xích.

| Khoảng cách của đầu cuối, tính bằng mắt xích | 0 | 2 | 4 | 6 | 8 | 10 |
| ---------------------------- | --: | --: | --: | --: | --: | --: |
| Số cách, gộp cả hai phía | 252 | 420 | 240 | 90 | 20 | 2 |

Chuỗi duỗi thẳng có một cách về bên phải và một cách về bên trái. Hãy tính bình phương các khoảng cách, với trọng số là số cách:
$$ \frac{420\times4 + 240\times16 + 90\times36 + 20\times64 + 2\times100}{1024} = \frac{\qty{10240}{}}{1024} = 10. $$

*Nhìn lại.* Trung bình của các bình phương là 10, đúng bằng số mắt xích. Đó cũng không phải là chuyện tình cờ.
:::

::: figure fig:ups-ways {fig=p6-12-ways-of-an-end width=1}
Số cách ứng với mỗi vị trí của đầu cuối, với mười mắt xích. Chuỗi có thể dài mười mắt xích, thế mà trong gần như mọi cách, nó không dài đến thế.
:::

Một chuỗi mà mắt xích nào chỉ hướng nào cũng được, không có cái giá và không có trí nhớ, là một **chuỗi lí tưởng**. Trong không gian, một mắt xích chỉ được về mọi hướng, và quy tắc vẫn thế.

::: law law:ups-chain-size (Kích thước của một chuỗi) {lean="none: độ phân tán của một tổng trong F3, áp dụng cho các bước"}
Một chuỗi lí tưởng có $N$ mắt xích, mỗi mắt xích dài $b$. Khoảng cách $R$ giữa hai đầu của nó có trung bình của bình phương là
$$ \langle R^2\rangle = N\,b^2. $$ {#eq:ups-chain-size}
:::

::: derivation der:ups-chain-size (Chỉ còn lại chính các mắt xích) {lean="none: đại số với một tổng của những bước không biết đến nhau"}
1. Đặt một mũi tên $\vec b_i$ lên mỗi mắt xích. Đường đi từ đầu này đến đầu kia là tổng của mọi mũi tên. Bình phương của nó có một số hạng cho mỗi cặp mắt xích:
$$ R^2 = \sum_i \vec b_i\cdot\vec b_i + \sum_{i\ne j}\vec b_i\cdot\vec b_j. $$
2. Mỗi số hạng của tổng thứ nhất là $b^2$, và có $N$ số hạng như thế.
3. Trong tổng thứ hai, hãy giữ một mắt xích $i$. Mắt xích $j$ chỉ về một phía nhiều lần bằng chỉ về phía ngược lại. Vậy trung bình của mỗi số hạng là không.
:::

::: example ex:ups-long-chain (Bốn mươi nanômét trong bốn micrômét)
Một chuỗi dài có $N = 10\,000$ mắt xích với $b = 0{,}4$ nm. Đó là những con số tròn, không thuộc về phân tử nào cả. Kéo thẳng ra, nó dài
$$ Nb = \qty{10000}{}\times\qty{0.4}{nm} = \qty{4000}{nm} = 4\ \text{µm} $$
Để mặc nó, hai đầu cách nhau
$$ \sqrt N\,b = 100\times\qty{0.4}{nm} = \qty{40}{nm} $$
Đó là một phần trăm.

*Nhìn lại.* Một chuỗi dài như thế cuộn thành một cuộn lỏng lẻo cỡ vài chục nanômét. Số mắt xích gấp bốn chỉ làm nó rộng gấp đôi.
:::

::: figure fig:ups-chains {fig=p6-12-three-long-chains width=1 interactive=three-long-chains}
Ba chuỗi lí tưởng trong không gian, mỗi chuỗi 1000 mắt xích, làm bằng số ngẫu nhiên. Hai vòng tròn đánh dấu hai đầu của mỗi chuỗi. Trong hình động, bạn xoay được chúng.
:::

::: figure fig:ups-root {fig=p6-12-root-of-n width=1}
Khoảng cách giữa hai đầu theo số mắt xích. Các điểm: căn bậc hai của trung bình các bình phương, lấy từ 400 chuỗi do một chương trình làm ra. Đường thẳng: định luật $\sqrt N\,b$. Cả hai trục đi theo luỹ thừa của mười.
:::

## Bây giờ hãy kéo {#sec:ups-pull}

Giữ một đầu và kéo đầu kia sang phải với lực $f$. Một mắt xích chỉ sang phải đưa đầu cuối về phía tay bạn, và tay bạn nhận công. Vậy mắt xích như thế rẻ hơn $fb$, còn mắt xích chỉ sang trái đắt hơn $fb$. Hai trạng thái của một mắt xích cách nhau $2fb$. Với hai trạng thái thì bạn đã biết phải làm gì.

::: law law:ups-chain-force (Lực kéo của một chuỗi) {lean="none: các tỉ lệ của hai trạng thái"}
Kéo một chuỗi lí tưởng trên một đường thẳng với lực $f$. Vị trí trung bình $\langle x\rangle$ của đầu cuối là
$$ \frac{\langle x\rangle}{Nb} = \tanh\frac{fb}{kT}. $$ {#eq:ups-chain-force}
Với những mắt xích chỉ được về mọi hướng trong không gian, và với $y = fb/(kT)$,
$$ \frac{\langle x\rangle}{Nb} = \frac{\mathrm{e}^{y} + \mathrm{e}^{-y}}{\mathrm{e}^{y} - \mathrm{e}^{-y}} - \frac1y. $$ {#eq:ups-chain-space}
:::

::: derivation der:ups-chain-force (Hai trạng thái cho mỗi mắt xích) {lean="none: đại số và một tích phân"}
1. *Trên một đường thẳng.* Cái tổng của một mắt xích là $q = \mathrm{e}^{y} + \mathrm{e}^{-y}$. Trung bình của bước mà nó đi là
$$ b\,\frac{\mathrm{e}^{y} - \mathrm{e}^{-y}}{\mathrm{e}^{y} + \mathrm{e}^{-y}}. $$
Thương ấy có tên riêng, $\tanh y$. Tất cả $N$ mắt xích gộp lại cho gấp $N$ lần.
2. *Trong không gian.* Mắt xích tạo với lực kéo một góc $\theta$ và có năng lượng $-fb\cos\theta$. Viết $c = \cos\theta$. Trên một quả cầu, những lát dày như nhau có diện tích mặt ngoài như nhau, nên mọi giá trị của $c$ từ $-1$ đến 1 đều hay gặp như nhau. Cái tổng trở thành một diện tích:
$$ q = \int_{-1}^{1}\mathrm{e}^{yc}\,\mathrm{d}c = \frac{\mathrm{e}^{y} - \mathrm{e}^{-y}}{y}. $$
3. Trung bình của $c$ là đạo hàm của $\ln q$ theo $y$. Đó là @eq:ups-chain-space.
:::

Bảng dưới có cả hai chuỗi. Khi lực kéo nhỏ, dòng thứ nhất là $y$ và dòng thứ hai là $y/3$. Trong không gian, lực chỉ kéo dọc theo một trong ba hướng, và trung bình của $\cos^2\theta$ là một phần ba.

| $fb/(kT)$ | 0,1 | 0,5 | 1 | 2 | 3 | 5 | 10 |
| ------------------------- | --: | --: | --: | --: | --: | --: | --: |
| trên đường thẳng, $\langle x\rangle/(Nb)$ | 0,100 | 0,462 | 0,762 | 0,964 | 0,995 | 1,000 | 1,000 |
| trong không gian, $\langle x\rangle/(Nb)$ | 0,033 | 0,164 | 0,313 | 0,537 | 0,672 | 0,800 | 0,900 |

::: example ex:ups-pull (Một nửa chiều dài)
Kéo chuỗi có $b = 0{,}4$ nm ở 300 K cho đến khi hai đầu cách nhau một nửa chiều dài của nó. Trên đường thẳng, bạn cần $\tanh y = 0{,}5$, tức là $y = 0{,}549$:
$$ f = \qty{0.549}{}\times\frac{\qty{4.142e-21}{J}}{\qty{0.4e-9}{m}} = \qty{5.7e-12}{N}. $$
Đó là 5,7 pN, tức là 5,7 phần triệu của một phần triệu niutơn. Trong không gian, $y = 1{,}80$ và lực là 18,6 pN.

*Nhìn lại.* Số mắt xích không quan trọng. Chuỗi có gấp đôi số mắt xích thì với cùng một lực, nó cho quãng đường gấp đôi.
:::

::: figure fig:ups-force {fig=p6-12-force-against-length width=1}
Lực kéo theo khoảng cách giữa hai đầu, cho một chuỗi trên đường thẳng và một chuỗi trong không gian. Lực có đơn vị là $kT/b$. Với $b$ = 1 nm ở 25 °C, đơn vị ấy là 4,1 pN.
:::

Trong @fig:ups-pull-chain, tay bạn đặt lên chuỗi. Hãy xem các mắt xích quay đi từng cái một, và chuỗi nóng hơn thì kéo lại mạnh hơn ra sao.

::: figure fig:ups-pull-chain {fig=p6-12-pull-the-chain width=1 interactive=pull-the-chain}
Hai mươi mắt xích trên một đường thẳng, với lực kéo 0; 0,5 và 1,5 $kT/b$. Phần dưới cho thấy các mắt xích chia nhau sang phải và sang trái ra sao. Trong hình động, bạn chọn lực kéo và nhiệt độ.
:::

## Lò xo mà không có lò xo {#sec:ups-no-spring}

Kéo một lò xo thép thì các nguyên tử của nó xa nhau ra. Việc ấy tốn năng lượng, và năng lượng kéo trở lại. Kéo một chuỗi lí tưởng thì không mắt xích nào dài ra hay ngắn đi. Năng lượng của nó vẫn thế. Vậy cái gì kéo trở lại?

Hãy đếm lại. Chuỗi mười mắt xích có 252 cách để hai đầu ở cùng một chỗ, và một cách duy nhất để duỗi hết cỡ sang phải. Tay bạn lấy bớt các cách của nó. Trong nước không có bàn tay nào đưa hai đầu trở về. Các mắt xích quay ngẫu nhiên, và gần như mọi cách của chúng đều là cách ngắn. Vậy lực kéo là $T$ nhân với phần entropy bị mất, và không có gì khác.

::: figure fig:ups-no-spring {fig=p6-12-no-spring-inside width=1}
Trái: một lò xo thép bị kéo có nhiều năng lượng hơn, và các nguyên tử của nó xa nhau hơn. Phải: một chuỗi bị kéo có cùng năng lượng và ít cách hơn.
:::

Bạn có thể thử điều này mà không cần kính hiển vi. Trong @eq:ups-chain-force có $f/T$. Muốn giữ *cùng* một chiều dài ở nhiệt độ cao hơn, bạn cần một lực lớn hơn, tỉ lệ với $T$. Từ 25 °C đến 80 °C, lực ấy tăng 18 %. Một lực đến từ năng lượng của các liên kết thì chẳng có lí do gì để làm thế. M4 có phép thử với cao su, tức là một cái lưới gồm những chuỗi như vậy.

::: figure fig:ups-warm {fig=p6-12-warm-chain-pulls-harder width=1}
Cùng một chuỗi, cùng một chiều dài, ở 25 °C và ở 80 °C. Chuỗi nóng kéo mạnh hơn 18 %. Chiều dài và số mắt xích của nó vẫn thế.
:::

Khi lực kéo nhỏ, cả hai định luật đều là đường thẳng. Trong không gian,
$$ f = \frac{3kT}{Nb^2}\,\langle x\rangle. $$ {#eq:ups-soft-spring}
Vậy chuỗi là một lò xo mềm, và độ cứng của nó làm bằng $kT$. Chuỗi có 10 000 mắt xích cần 0,0078 pN cho mỗi nanômét. Chuỗi càng dài thì lò xo càng mềm.

Ở đây, thăng giáng và độ cứng cũng lại là một con số. Khi không kéo, $\langle x^2\rangle$ theo một hướng là $Nb^2/3$. Nhân nó với độ cứng, bạn được $kT$. *Ai nhìn đầu một chuỗi chao ra sao thì biết nó sẽ kéo mạnh đến đâu.*

::: remark rem:ups-real-chains (Những chuỗi thật)
Một chuỗi thật không đi xuyên qua chính mình được. Nó chiếm nhiều chỗ hơn một chuỗi lí tưởng, và trong nước hợp với nó, kích thước của nó tăng nhanh hơn căn bậc hai của $N$ một chút. Các mắt xích của nó cũng có trí nhớ: liên kết tiếp theo của chuỗi không quay ngược lại được. Điều ấy chỉ làm cho mắt xích dài ra (@exr:ups-no-turn-back). Còn khi gần duỗi hết cỡ, một chuỗi thật bị chính các liên kết của nó giữ lại, và ở đó năng lượng có vai trò.
:::

::: figure fig:ups-check-chain {fig=p6-12-check-longer-chain width=1}
Lực kéo của hai chuỗi theo khoảng cách giữa hai đầu tính bằng nanômét. Cả hai có mắt xích dài 1 nm, trong nước ở 25 °C.
:::

::: check chk:ups-longer-chain
*(a)* Trong @fig:ups-check-chain, chuỗi nào có nhiều mắt xích hơn, và nhiều gấp mấy lần? *(b)* Một bàn tay giữ cả hai chuỗi với cùng một lực nhỏ. Chuỗi nào dài hơn? *(c)* Trong nước nóng hơn, đường cong của chuỗi A thay đổi ra sao?
:::
