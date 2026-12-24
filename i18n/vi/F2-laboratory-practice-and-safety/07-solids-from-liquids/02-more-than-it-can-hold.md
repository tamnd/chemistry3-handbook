---
title: Nhiều hơn mức giữ được
source: content/F2-laboratory-practice-and-safety/07-solids-from-liquids/02-more-than-it-can-hold.md
source_hash: aef7d40a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lọ si rô đường còn ấm được để trên kệ. Nó nguội đi, và không có gì xảy ra. Hôm sau nó vẫn trong như thuỷ tinh. Rồi một tinh thể đường rơi vào. Tinh thể ấy không tan. Nó lớn lên, và sau vài ngày cả lọ đầy tinh thể.

Tất cả số đường ấy đã ở trong si rô trong suốt ngay từ giờ đầu. Cái gì đã giữ nó ở đó, và một tinh thể đã thay đổi điều gì?

## Nước giữ được bao nhiêu {#sec:cry-curve}

Khuấy đường vào nước, đến một lúc nào đó thì nó không tan nữa. Phần thừa nằm dưới đáy, dù bạn khuấy bao lâu. Nếu bạn làm nước ấm lên thì tan thêm được. Vậy giới hạn ấy là một con số, và con số thì thuộc về một nhiệt độ.

::: definition def:cry-solubility (Độ tan và đường cong của nó) {lean="none: một định nghĩa, không có gì để chứng minh"}
[Độ tan]{.idx} của một chất rắn là khối lượng lớn nhất của chất ấy mà 100 g nước giữ được, sau khi dung dịch và chất rắn đã ở cạnh nhau cho đến lúc không còn gì thay đổi. Khi đó dung dịch là [bão hoà]{.idx key="dung dịch bão hoà"}. Độ tan vẽ theo nhiệt độ là **đường cong độ tan**.
:::

@fig:cry-solubility-five có đường cong của năm chất rắn. Đường cần một trục riêng, vì nước nóng nhận gần gấp năm lần khối lượng của chính nó. Hai chất khác là những acid yếu hầu như không tan khi lạnh. Còn muối ăn thì làm một điều lạ, hay đúng hơn là không làm gì cả: đường của nó gần như nằm ngang.

::: figure fig:cry-solubility-five {fig=f2-07-solubility-five width=1}
Năm chất rắn trong 100 g nước [@seidell1919]. Với muối Epsom, đường cong chỉ tính $\ce{MgSO4}$, không tính nước trong tinh thể. Đường của nó có góc, vì bảng có ít hàng và chất rắn dưới đáy thay đổi: nó có bảy phân tử nước khi lạnh, sáu ở trên 48 °C và một ở trên 68 °C. Hãy nhìn hai thang: đường cong của đường ăn nằm cao hơn các chất khác rất nhiều.
:::

Các con số này đã cũ. Atherton Seidell in chúng năm 1919, còn các phép đo thì cũ hơn nữa: số của đường từ năm 1892, của benzoic acid từ năm 1878. Chúng còn đúng không? Với đường, muối, muối Epsom và benzoic acid, các giá trị mới hơn mà chúng tôi tìm được ở 20 hoặc 25 °C chỉ lệch các giá trị cũ trong vòng 2 phần trăm. Với salicylic acid thì giá trị cũ cao hơn khoảng một phần mười [@pubchemsolubility2026]. Vậy hãy tin hình dạng của các đường, và đừng tin chữ số thứ ba.

## Phần phải tách ra {#sec:cry-must}

Bây giờ hãy làm nguội một dung dịch đã đầy. Nước giữ được ít hơn lúc trước, và phần chênh không còn chỗ nào để ở.

::: law law:cry-stays-in-solution (Phần ở lại trong dung dịch) {lean="none: một cân bằng khối lượng với một con số đo được, tất cả chỉ là phép trừ" evidence=lab:cry-sugar-and-epsom}
Một dung dịch có khối lượng $m$ của một chất rắn trong khối lượng $m_\text{w}$ của nước. Lúc cuối nó lạnh, và ở đó 100 g nước giữ được khối lượng $m_\text{s}$. Nếu không mất nước và các tinh thể không mang nước theo, thì khối lượng tách ra nhiều nhất là
$$ m_\text{out} = m - m_\text{s} \times \frac{m_\text{w}}{\qty{100}{g}}. $$
Nếu số này nhỏ hơn không thì không có gì tách ra.
:::

Đầu nóng của đường cong không có trong công thức. Nó chỉ nói lúc đầu chất rắn có tan hết không. Chính đầu lạnh quyết định bạn mất bao nhiêu.

::: example ex:cry-sugar-and-salt (Hai cái cốc của phần Dự đoán)
Cả hai cốc đều có 100 g nước, và cả hai đều đầy ở 50 °C. Ở 20 °C thì bao nhiêu tách ra?

Đường: 260,4 g đã tan, và 203,9 g ở lại được. Vậy 56,5 g tách ra, tức 22 phần trăm số đường.

Muối: 36,67 g đã tan, và 35,82 g ở lại được. Vậy 0,85 g tách ra, tức 2 phần trăm số muối.
:::

Nếu bạn đã đoán "gần như nhau" thì cũng có nhiều người đoán như bạn, vì cả hai đều tan rất tốt. Nhưng một chất tan *tốt đến đâu* là độ cao của đường cong, còn phần bạn lấy lại được là hiệu của hai độ cao. @fig:cry-two-drops đặt hai chất cạnh nhau. Không ai lấy muối ra bằng cách làm nguội. Người ta lấy nước đi.

::: figure fig:cry-two-drops {fig=f2-07-two-drops-of-the-curve width=1}
Từ 50 xuống 20 °C. Phần đậm của mỗi thanh là phần mà nước lạnh còn giữ được, phần nhạt thì phải tách ra. Với muối, phần nhạt mỏng như đường kẻ ở cuối thanh. Số phần trăm là phần chất rắn mà bạn lấy lại được.
:::

Một cái cốc nhỏ hơn cũng có những tỉ lệ ấy. Hãy lấy 100 g đường trong 40 g nước ở 50 °C, nơi 104 g sẽ tan được. Ở 20 °C, nước giữ $203{,}9 \times 0{,}40 = \qty{81.6}{g}$, và 18,4 g tách ra. Bây giờ hãy thử với @fig:cry-cool-the-sugar, và chỉ thêm 10 g nước. Ở 20 °C không có tinh thể nào hết.

::: figure fig:cry-cool-the-sugar {fig=f2-07-cool-the-sugar width=1 interactive=cool-the-sugar}
100 g đường trong 40 g nước ở ba nhiệt độ. Phần đậm đã tan, phần nhạt là tinh thể.
:::

Định luật có một điều kiện dễ bỏ sót: tinh thể không mang nước theo. Muối Epsom thì có. Cứ một đơn vị $\ce{MgSO4}$ thì bảy phân tử nước đi vào tinh thể, $\ce{MgSO4.7H2O}$, và dung dịch vơi đi trong khi tinh thể lớn lên.

::: example ex:cry-epsom (Tinh thể mang nước theo)
100 g muối Epsom được hoà tan trong 50 g nước ở 50 °C. Bao nhiêu tách ra ở 20 °C, nơi 100 g dung dịch bão hoà chứa 26,2 g $\ce{MgSO4}$?

Trong khối lượng muối Epsom, 48,8 phần trăm là $\ce{MgSO4}$. Vậy có 48,8 g của nó trong 150 g dung dịch. Gọi $x$ là khối lượng tinh thể tính bằng gam. Phần còn lại là $150 - x$ gam dung dịch, và trong đó có $48{,}8 - 0{,}488x$ gam $\ce{MgSO4}$:
$$ \qty{48.8}{} - \qty{0.488}{}x = \qty{0.262}{}\,(150 - x), \qquad x = \frac{\qty{48.8}{} - \qty{39.3}{}}{\qty{0.488}{} - \qty{0.262}{}} = 42. $$
Khoảng 42 g tách ra. Con số này kém chắc hơn độ tan ở trong nó: nếu nước giữ thêm 1,5 phần trăm thì phần tách ra ít đi 3 phần trăm.
:::

Các tinh thể trong ví dụ giữ 21 g nước, gần một nửa lượng nước đã đổ vào.

## Phần có thể chờ {#sec:cry-wait}

Đường cong nói phần nào phải tách ra. Nó không nói khi nào. Si rô trên kệ đã nguội xuống dưới giới hạn của mình, mà vẫn trong.

::: definition def:cry-supersaturated (Quá bão hoà) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một dung dịch trong, chứa lượng chất rắn đã tan nhiều hơn độ tan cho phép, thì đang **quá bão hoà**. Nó có thể chờ rất lâu, nhưng nó không ở trạng thái nghỉ: ngay khi có tinh thể của chất ấy, tinh thể lớn lên cho đến khi dung dịch trở về đường cong.
:::

@fig:cry-clear-and-over-full vẽ con đường của lọ si rô trên đồ thị. Nó đi sang trái ở cùng một độ cao, vì không có gì rời khỏi nước. Ở 46 °C nó cắt qua đường cong mà không ai thấy gì. Ở 20 °C có 250 g đường cho mỗi 100 g nước, mà giới hạn là 204 g. Rồi tinh thể rơi vào, và con đường đi thẳng xuống.

::: figure fig:cry-clear-and-over-full {fig=f2-07-clear-and-over-full width=0.9}
Lọ si rô có 100 g đường trong 40 g nước. Nó nguội đi từ phải sang trái và cắt qua đường cong mà không có dấu hiệu nào. Đoạn đi xuống ở 20 °C bắt đầu bằng một tinh thể, và kéo dài nhiều ngày.
:::

Vì sao tinh thể đầu tiên không tự sinh ra? Vì nó phải bắt đầu từ nhỏ, mà nhỏ là một kích cỡ tệ đối với tinh thể. Lúc nào cũng có phân tử rời khỏi nó và phân tử đến với nó. Phân tử ở bên trong được giữ từ mọi phía, còn phân tử ở bề mặt chỉ được giữ từ vài phía nên dễ rời đi hơn. Bây giờ hãy đếm. Trong một khối 3 nhân 3 nhân 3 phân tử, 26 trong 27 phân tử nằm ở bề mặt. Trong một khối có 100 phân tử ở mỗi cạnh thì con số ấy là 6 phần trăm. Tinh thể tí hon tan rã nhanh hơn nó lớn lên, còn tinh thể lớn thì yên ổn. Giữa hai thứ ấy có một kích cỡ mà chỉ nhờ may mắn mới đạt tới.

Một tinh thể từ bên ngoài thì bỏ qua được phần may mắn. Đó là **mầm tinh thể**, và trong @fig:cry-seed-in-the-syrup, các phân tử tìm thấy một bức tường của đồng loại, với chỗ ngồi đã có sẵn.

::: figure fig:cry-seed-in-the-syrup {fig=f2-07-seed-in-the-syrup width=1}
Các phân tử đường vẽ thành những viên gạch sáu cạnh, bỏ nước ra ngoài. (a) Không có mầm, chúng gặp nhau rồi lại rời nhau. (b) Ở mầm, chúng tìm thấy những chỗ giữ được chúng từ nhiều phía.
:::

Một hạt bụi hay một vết xước trên thuỷ tinh cũng có thể giúp theo cách ấy, bằng cách giữ những phân tử đầu tiên lại với nhau. Vì thế, trong hai lọ lấy từ cùng một nồi, một lọ có thể đầy tinh thể vào thứ hai trong khi lọ kia trong suốt cả tháng.

Từ đó suy ra hai điều. Một chất lỏng trong không nói gì về lượng chất ở trong nó. Và nếu không có tinh thể nào thì không có nghĩa là bạn đã mất chất rắn: có thể nó chỉ đang chờ. @fig:cry-three-views gom cả câu chuyện vào ba bức hình.

::: figure fig:cry-three-views {fig=f2-07-three-views-crystal width=1}
Một tinh thể đường trong si rô của nó. Phân tử đến và đi cùng một lúc. Trên giới hạn thì số đến nhiều hơn, còn ở đúng giới hạn thì hai số bằng nhau.
:::

::: check chk:cry-curve
1. Bạn có 100 g nước ở 60 °C đã bão hoà đường. Bao nhiêu tách ra ở 20 °C? Các độ tan là 287,3 g và 203,9 g.
2. Bạn có 30 g muối trong 100 g nước ở 50 °C, và làm nguội xuống 20 °C. Định luật cho gì, và bạn thấy gì?
3. Một người bạn nói: "Muối tan tốt, nên khi làm nguội tôi sẽ lấy lại được nhiều." Người bạn ấy lẫn lộn điều gì?
4. Một lọ si rô trong ở 20 °C và vẫn trong khi cho một tinh thể đường vào. Tinh thể nhỏ dần. Bây giờ bạn biết gì?
5. Hai lọ lấy từ cùng một si rô. Ở lọ này tinh thể xuất hiện sau một ngày, ở lọ kia sau ba tuần. Cuối cùng, lọ nào có nhiều chất rắn hơn?
:::
