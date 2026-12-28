---
title: Chỗ đầy và chỗ trống
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/04-full-places-and-empty-places.md
source_hash: 3d997225
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, một ô sẫm hay nhạt chẳng có nghĩa gì. Bây giờ hãy cho các màu một ý nghĩa. Phép đếm vẫn thế, và nó kể một câu chuyện mới.

## Một cái lưới, hai lời chú giải {#sec:nei-two-legends}

Hãy đọc sẫm là "ở đây có một phân tử" và nhạt là "chỗ này trống". Không có gì khác thay đổi.

::: figure fig:nei-two-legends {fig=p6-13-up-down-full-empty width=1}
Một cái lưới với hai lời chú giải. Trái: chỉ lên và chỉ xuống, như trong một nam châm. Phải: chỗ đầy và chỗ trống, như trong một chất lưu.
:::

::: definition def:nei-lattice-gas (Một chất khí trên lưới)
**Khí mạng** là một cái lưới trong đó mỗi chỗ chứa một phân tử hoặc không chứa gì. Hai phân tử ở hai chỗ láng giềng hút nhau và có năng lượng dưới không. Mọi cặp khác không có năng lượng.
:::

Có đúng là cùng cái giá của @def:nei-grid-energy không? Ở đó, một cặp bằng nhau có $-\varepsilon_\mathrm{n}$ và một cặp khác nhau có $+\varepsilon_\mathrm{n}$. Một cặp gồm hai chỗ *trống* cũng là bằng nhau, và được $-\varepsilon_\mathrm{n}$, dù ở đó chẳng có gì. Nhưng ta có thể sắp các con số theo cách khác. Hãy cho mỗi chỗ đầy số 1 và mỗi chỗ trống số 0.

| Cặp | Trên lưới có điểm | Tính theo một lực hút, và một cái giá cho mỗi chỗ đầy |
| ------------- | ---------: | -------------------------------------- |
| trống, trống | $-\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n}$ |
| đầy, trống | $+\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n}$ |
| đầy, đầy | $-\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n} - 4\varepsilon_\mathrm{n}$ |

Table: Ba mức năng lượng ấy trong hai cuốn sổ. Ở cột cuối, mỗi chỗ đầy trả $2\varepsilon_\mathrm{n}$, và hai láng giềng cùng đầy được trả lại $4\varepsilon_\mathrm{n}$.

Con số đầu tiên có ở cả ba dòng, nên nó không quan trọng. Phần còn lại là một lực hút $4\varepsilon_\mathrm{n}$ giữa hai láng giềng cùng đầy, và một cái giá $2\varepsilon_\mathrm{n}$ cho mỗi chỗ đầy trong mỗi cặp của bốn cặp của nó, tức là $8\varepsilon_\mathrm{n}$ cả thảy. Cái giá ấy là thứ phân tử phải bỏ ra khi rời kho, một bình khí lớn. Khi khí trong kho đặc hơn, cái giá thấp hơn. Ở cái giá $8\varepsilon_\mathrm{n}$, tấm đầy và tấm trống có cùng năng lượng, và không bên nào thắng bên nào.

## Chất lỏng và hơi {#sec:nei-liquid-vapour}

Bạn đã biết một thế cân bằng như vậy. Khi chất lỏng và hơi cùng đứng trong một ống, không bên nào thắng (@sec:fug-flat-line). Vậy một cái lưới có năng lượng như nhau khi đầy và khi trống là một bức tranh của đường sôi.

::: figure fig:nei-liquid-vapour {fig=p6-13-grid-as-liquid-and-vapour width=1}
Một lưới lớn ở $kT = 2{,}0\,\varepsilon_\mathrm{n}$, đọc theo hai cách. Trái: sẫm là đầy. Phần lớn các chỗ đều đầy, và có những lỗ trống, như trong một chất lỏng. Phải: bây giờ các ô nhạt của hình bên trái là chỗ đầy, vẽ màu nâu. Chỉ ít chỗ đầy, đứng riêng lẻ hoặc thành những giọt nhỏ, như trong hơi.
:::

Dưới bước chuyển, tấm có hai câu trả lời. Nó có thể gần đầy, hoặc gần trống. Tỉ lệ các chỗ đầy là
$$ \frac{1+m}{2}\ \text{trong chất lỏng} \qquad\text{và}\qquad \frac{1-m}{2}\ \text{trong hơi.} $$ {#eq:nei-densities}
Ở $kT = 2{,}0\,\varepsilon_\mathrm{n}$, đó là 0,956 và 0,044. Chất lỏng đặc gấp khoảng 22 lần hơi. Với carbon dioxide, điều này đúng ở 250 K. Khi lưới ấm lên, trong chất lỏng có thêm lỗ trống và trong hơi có thêm giọt. Ở bước chuyển, cả hai đều có một nửa, và không còn gì để phân biệt chúng. Cái vạch trong ống mất đi như thế đấy. Không phân tử nào thay đổi. Chính hai đám đông trở nên giống nhau.

Còn trên bước chuyển thì sao? Ở đó chỉ có một chất lưu. Bạn có thể làm nó đặc hơn hay loãng hơn từng chút một, và nó không bao giờ sôi.

Bức tranh này tốt đến đâu? Nó đúng ở điều chính: hai nhánh gặp nhau ở một điểm. Nó sai ở những điều khác. Phân tử thật thì bay, và chúng không ngồi vào chỗ. Trong ống có nhiều hơn bốn láng giềng, và có cả khoảng không ở trên và ở dưới. Và hãy nhìn trung điểm của hai khối lượng riêng. Trên lưới, nó bằng một nửa ở mọi nhiệt độ. Với carbon dioxide, nó giảm từ 0,59 g/cm³ ở 220 K xuống 0,47 g/cm³ ở đỉnh [@nistgas2026]. Vì sao có chuyện này là một bài tập dành cho bạn (@exr:nei-boiling-line).

## Những chỗ trên một bề mặt {#sec:nei-surface}

Một chất khí ở trên một chất rắn gửi các phân tử xuống bề mặt của nó. Một số ở lại, và mỗi phân tử chiếm một chỗ. Ở đây cái lưới không còn là đồ chơi. Một mặt tinh thể phẳng có các chỗ xếp thành hàng.

Hãy lấy trường hợp nhỏ nhất, một vòng bốn chỗ, và đếm trọn vẹn. Cho mỗi chỗ đầy một thừa số $x$. Nó chứa lực hút của bề mặt và khối lượng riêng của khí, và nó lớn lên cùng nhịp với áp suất: áp suất gấp đôi thì $x$ gấp đôi. Cho mỗi cặp *láng giềng cùng đầy* thêm một thừa số $b$, phần thưởng. Khi các láng giềng cùng đầy hút nhau, $b$ lớn hơn 1. Khi không có lực hút, $b = 1$.

::: figure fig:nei-places {fig=p6-13-places-on-a-surface width=1}
Mọi cách lấp một vòng bốn chỗ. Các cột có 0, 1, 2, 3 và 4 chỗ đầy, với 1, 4, 4 + 2, 4 và 1 cách. Một vạch ngắn đậm đánh dấu một cặp láng giềng cùng đầy.
:::

::: example ex:nei-surface-of-four (Lấp chỗ khi có phần thưởng)
*Đếm.* Không chỗ nào đầy: 1 cách. Một chỗ đầy: 4 cách. Hai chỗ đầy: 4 cách nằm cạnh nhau và 2 cách nằm đối diện nhau qua vòng. Ba chỗ đầy: 4 cách, mỗi cách có hai cặp. Bốn chỗ đầy: 1 cách với bốn cặp. Vậy
$$ q = 1 + 4x + (4b+2)\,x^2 + 4b^2x^3 + b^4x^4. $$ {#eq:nei-surface}

*Đầy một nửa.* Ở $x = 1/b$, số hạng đầu và số hạng cuối bằng nhau, số hạng thứ hai và thứ tư cũng vậy. Vì thế ở đó một nửa số chỗ đầy.

*Áp suất gấp bốn.* Hãy đi từ một nửa giá trị $x$ này đến gấp đôi nó. Tỉ lệ $\theta$ của các chỗ đầy đi

| Phần thưởng $b$ | từ | đến |
| ---: | ---: | ---: |
| 1 | 33 % | 67 % |
| 3 | 24 % | 76 % |
| 9 | 15 % | 85 % |

*Nhìn lại.* Khi có phần thưởng, bề mặt đầy lên trong một khoảng áp suất hẹp hơn. Lúc đầy một nửa và $b = 9$, vòng trống hẳn trong 30 % trường hợp và đầy hẳn trong 30 %. Khi ấy "đầy một nửa" có nghĩa là: thường thì được cả, hoặc không có gì.
:::

::: figure fig:nei-fill {fig=p6-13-fill-the-surface width=1 interactive=p6-13-fill-the-surface}
Tỉ lệ các vòng có 0, 1, 2, 3 và 4 chỗ đầy, lúc đầy một nửa, với phần thưởng 1, 3 và 9. Trong hình động, bạn đặt áp suất và phần thưởng.
:::

Khi một chỗ đầy làm cho chỗ tiếp theo dễ đầy hơn, ta nói đến **tính hợp tác**. B1 đã gặp nó trong máu, nơi bốn chỗ nhận oxygen (oxi) (@def:hbn-cooperative-binding). Ở đó nó là một con số đo được, còn ở đây bạn thấy điều có thể đứng sau nó: một cái giá giữa các láng giềng.

::: figure fig:nei-s-shaped {fig=p6-13-s-shaped-filling width=1}
Tỉ lệ các chỗ đầy trên vòng bốn chỗ theo áp suất, với phần thưởng 1, 3 và 9. Áp suất được đo từ giá trị làm đầy một nửa, và thang của nó đi theo luỹ thừa của mười.
:::

Tính thành năng lượng thì một phần thưởng như thế lớn bao nhiêu? Một lực hút $\varepsilon$ cho $b = \mathrm{e}^{\varepsilon/(kT)}$. Ở 25 °C, phần thưởng 9 là $2{,}479\,\ln9 = 5{,}4$ kJ/mol. Như thế là ít so với một liên kết hoá học, nhưng đủ để nhìn thấy.

Vòng bốn chỗ không có bước nhảy nào, và vòng một triệu chỗ cũng không. Đó là một hàng (@sec:nei-long-row). Một *bề mặt* lớn có lực hút giữa các chỗ thì có. Ở dưới $T_\mathrm{c}$ của nó, tại đúng một áp suất, nó đi từ gần trống đến gần đầy. Đó vẫn là bước chuyển của mục trước, mặc bộ áo thứ ba.

::: check chk:nei-bonus-or-price
@fig:nei-check-bonus vẽ ba vòng bốn chỗ đầy lên thế nào. Ở một vòng, các láng giềng cùng đầy hút nhau. Ở một vòng, chúng đẩy nhau. Ở vòng thứ ba, chúng không biết gì về nhau.

1. Đường cong nào là của vòng nào?
2. Đường cong của vòng có lực đẩy có một đoạn nằm ngang ở giữa. Ở đó, vòng có những cách nào?
:::

::: figure fig:nei-check-bonus {fig=p6-13-check-bonus-or-price width=0.9}
Dành cho @chk:nei-bonus-or-price. Ba vòng bốn chỗ đầy lên khi áp suất tăng.
:::
