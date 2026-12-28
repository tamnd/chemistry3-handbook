---
title: Một tinh thể, nhiều ô mạng
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/03-one-crystal-many-cells.md
source_hash: 00106dae
translator: agent:vi-2026-12
reviewed_by: ""
---

Bản đồ thành phố có những ô vuông A1, A2, B1. Bạn dùng chúng để tìm một con phố, và không ai đi tìm các đường kẻ ấy trên mặt đất. Ô mạng của tinh thể cũng là một ô vuông của bản đồ như thế. Nó phải theo một quy tắc, nếu không thì bản đồ chẳng dùng được. Trong khuôn khổ quy tắc ấy, bạn được tự do.

## Quy tắc cho một ô mạng {#sec:cub-the-rule}

::: definition def:cub-unit-cell (Ô mạng cơ sở) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy lấy ba bước của mạng không cùng nằm trong một mặt phẳng. Cái hộp có ba cạnh là ba bước này gọi là **ô mạng cơ sở** của tinh thể, gọi tắt là ô mạng. Dời nó đi theo ba bước ấy, các bản sao lấp đầy không gian, không hở và không chồng lên nhau.

Các cạnh của nó có độ dài $a$, $b$ và $c$. Góc giữa các cạnh là $\alpha$ (giữa $b$ và $c$), $\beta$ (giữa $a$ và $c$) và $\gamma$ (giữa $a$ và $b$).
:::

Sáu con số ấy là tất cả những gì một tệp cần để cho biết cỡ và dạng của hộp. Với muối, đó là ba lần 564,01 pm và ba lần 90°, nên một con số là đủ. Với đường, đó là 778,9; 874,3 và 1088,3 pm cùng với 90°; 102,76° và 90° [@cod3500015]. Đây chính là góc xiên bạn đã thấy qua kính lúp. Trong hạt đường nó là 103° vì trong ô mạng nó là 103°.

::: figure fig:cub-many-cells {fig=m2-01-many-cells-one-layer width=1}
Sáu cái hộp trên cùng một mạng phẳng. Từ A đến E, hộp nào cũng có điểm mạng ở mọi đỉnh, và các bản sao của mỗi hộp phủ kín trang giấy. F thì không được: hai đỉnh của nó rơi vào giữa các điểm, nên một bản sao của F đặt bên cạnh gặp khung cảnh khác.
:::

A, B và C trong @fig:cub-many-cells trông khác nhau, vậy mà diện tích của chúng bằng nhau. Không phải tình cờ: mỗi hộp chứa một điểm. D và E chứa nhiều hơn.

## Trong một ô có bao nhiêu điểm? {#sec:cub-how-many-points}

Bạn đã biết cách đếm theo phần: một đỉnh tính một phần tám, một mặt tính một nửa (@ex:brg-count-the-cell). Còn một cách thứ hai, dùng được cho mọi cái hộp xiên. *Hãy đẩy cái hộp một chút, theo hướng nào cũng được, sao cho không còn điểm nào nằm trên vách. Rồi đếm các điểm ở bên trong.* Các cạnh hộp đã dời đi, những thứ trong hộp đã đổi chỗ, và con số vẫn thế.

::: definition def:cub-primitive (Ô nguyên thuỷ và ô có tâm) {lean="none: một định nghĩa, không có gì để chứng minh"}
Ô mạng chứa một điểm mạng gọi là **ô nguyên thuỷ**. Thể tích của nó là nhỏ nhất trong mọi ô của mạng này. Ô mạng chứa từ hai điểm mạng trở lên gọi là ô *có tâm*. Nó có bao nhiêu điểm thì thể tích của nó gấp bấy nhiêu lần.
:::

::: figure fig:cub-three-lattices {fig=m2-01-three-cubic-lattices width=1}
Ba mạng lập phương: P chỉ có điểm ở các đỉnh, I có thêm một điểm ở tâm, F có thêm một điểm trên mỗi mặt. Bên dưới ghi số điểm trong khối lập phương. Các dấu sẫm và các dấu cam là điểm mạng, không phải nguyên tử.
:::

Chữ P lấy từ *primitive*, nguyên thuỷ. Chữ I lấy từ tiếng Đức *innenzentriert*, có điểm ở bên trong. Chữ F lấy từ *face-centred*, có điểm ở giữa các mặt. Tập F7 đã thấy rằng trong không gian có tất cả mười bốn mạng (@sec:wlp-fourteen). Ba trong số đó là lập phương, và phần lớn chất rắn của chương này đứng trên ba mạng ấy. Muối và đồng có mạng F. Caesium chloride có mạng P, và sắt ở nhiệt độ phòng có mạng I.

## Cái hộp nhỏ trong khối lập phương của muối {#sec:cub-small-box}

Mạng của muối là F, nên khối lập phương của nó chứa bốn điểm. Vậy phải có một ô nguyên thuỷ với thể tích bằng một phần tư. Nó ở đâu?

::: figure fig:cub-small-cell {fig=m2-01-cube-and-small-cell width=1 interactive=cube-and-small-cell}
Khối lập phương của muối và một ô nguyên thuỷ nằm trong đó. Ô nhỏ bắt đầu ở một đỉnh của khối lập phương, và ba cạnh của nó kết thúc ở giữa ba mặt. Quanh nó vẫn là tinh thể ấy. Các quả bóng vẽ nhỏ để thấy vị trí. Tệp 9003308.
:::

::: example ex:cub-small-cell (Ô mạng có một cặp)
**Một phần tư khối lập phương.** *Từ một đỉnh của khối lập phương muối, hãy lấy ba bước đến giữa ba mặt gặp nhau ở đỉnh ấy. Chúng dài bao nhiêu, làm với nhau góc nào, và ô mạng chứa gì?*

*Lời giải.* Bước đến giữa một mặt đi nửa cạnh theo một hướng và nửa cạnh theo một hướng khác. Với $a = \qty{564.01}{pm}$, nó dài
$$ p = \sqrt{\left(\frac{a}{2}\right)^2 + \left(\frac{a}{2}\right)^2} = \frac{a}{\sqrt{2}} = \qty{398.8}{pm}. $$
Đầu mút của hai bước như thế, chẳng hạn $(\tfrac12, \tfrac12, 0)$ và $(\tfrac12, 0, \tfrac12)$, cách nhau nửa cạnh theo chiều cao và nửa cạnh theo chiều ngang. Khoảng cách lại là $a/\sqrt{2}$. Vậy ba điểm làm thành một tam giác đều, và góc là 60°.

Khối lập phương có bốn điểm mạng và thể tích $a^3$. Ô mạng có một điểm chiếm một phần tư,
$$ V_\mathrm{p} = \frac{a^3}{4} = \qty{0.04485}{nm^3}. $$
Trên điểm duy nhất ấy có một cặp, NaCl.

*Kiểm tra.* Khối lượng cũng bằng một phần tư, nên khối lượng riêng vẫn thế. Phải như vậy thôi. Bản đồ không làm thành phố thay đổi.
:::

Vậy muối có một ô mạng nhỏ, đàng hoàng, chứa đúng một đơn vị công thức, mà chẳng ai dùng nó trong hình vẽ. Hãy xoay @fig:cub-small-cell và bạn thấy vì sao. Cái hộp nhỏ bị bóp xiên và che mất điều mắt muốn thấy: muối có ba hướng vuông góc với nhau, ba hướng ấy như nhau, và hạt muối là khối lập phương. Trong khối lập phương, khoảng cách tính bằng định lí Pythagoras. Trong cái hộp nhỏ, lần nào cũng phải kèm theo côsin của 60°.

**Ta chọn ô nhỏ nhất mà vẫn cho thấy tính đối xứng.** Đây là một thói quen, không phải định luật của tự nhiên. Khi máy tính đi tìm năng lượng của các electron trong muối, nó lấy ô nhỏ, vì như thế số ion phải tính ít đi bốn lần. Cái mạch của Chương 7 còn đi xa hơn một bước: đơn vị lặp lại của nó chỉ có một nguyên tử.

::: pitfall pit:cub-smallest (Ô mạng cơ sở có phải là đơn vị nhỏ nhất?)
Nhiều sách nói rằng ô mạng cơ sở là phần nhỏ nhất cho thấy trọn hình mẫu. Với muối thì câu ấy sai: ô mạng thường dùng lớn gấp bốn lần ô nhỏ nhất. Những lời luôn đúng là: ô mạng cơ sở là một cái hộp lặp lại, và ô nguyên thuỷ là một cái hộp nhỏ nhất như thế.
:::

::: check chk:one-crystal-many-cells
1. Hãy đếm các điểm mạng của ô D và ô E trong @fig:cub-many-cells. Làm bằng hai cách: đếm theo phần và đẩy hộp.
2. Một người bạn vẽ ô mạng của muối với đỉnh ở giữa một ion sodium. Điều gì thay đổi, và điều gì không?
3. Ô lập phương của một kim loại có mạng I, và trên mỗi điểm có một nguyên tử. Ô nguyên thuỷ của nó có bao nhiêu nguyên tử, và chiếm bao nhiêu phần thể tích của khối lập phương?
:::
