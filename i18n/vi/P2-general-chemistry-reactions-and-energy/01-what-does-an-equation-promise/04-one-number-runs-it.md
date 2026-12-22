---
title: Một con số điều khiển tất cả
source: content/P2-general-chemistry-reactions-and-energy/01-what-does-an-equation-promise/04-one-number-runs-it.md
source_hash: cff8a77b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy dừng cuốn phim về cái cốc ở giữa chừng. Cốc vẫn đang sủi bọt, và cân chỉ \qty{297.0}{g}. Vậy 3,0 g carbon dioxide đã bay đi. Còn thêm một ít, khoảng 0,15 g, vẫn tan trong nước. Ở đây ta bỏ qua phần ấy; nó làm lượng baking soda thay đổi 0,3 g. Trong nước còn bao nhiêu baking soda? Bao nhiêu acid? Bao nhiêu citrate đã tạo thành? Bạn không cân được chúng, vì cả ba cùng tan trong một cốc nước. Thế mà bạn vẫn biết được hết, chỉ từ 3,0 g ấy.

Bắt đầu từ chất khí. Với 44,009 g/mol, 3,0 g khí là \qty{0.068}{mol}. Mỗi lần xảy ra, phản ứng tạo ba $\ce{CO2}$. Vậy số lần bằng một phần ba con số này, \qty{22.7}{mmol}. Một việc có thể xảy ra 22,7 mmol lần sao? Sao lại không. Mol là một cách đếm, giống như một tá nhưng lớn hơn rất nhiều, và bạn đếm số lần cũng được như đếm phân tử. Mỗi lần, phản ứng lấy ba $\ce{NaHCO3}$ và một acid, rồi để lại một citrate. Bây giờ bạn viết được cả danh sách, mà chỉ cần đọc cân một lần. @fig:eqp-stopped-film ghi danh sách ấy bằng gam.

::: figure fig:eqp-stopped-film {fig=p2-01-stopped-film width=1}
Cuốn phim dừng ở 297,0 g. Các thanh nét đứt là lượng bột lúc đầu. Mọi thứ ở bên phải đều suy ra từ con số trên cân. 0,15 g khí có thể còn trong nước được bỏ qua.
:::

::: definition def:eqp-extent (Độ tiến triển của phản ứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Chất J có số tỉ lượng $\nu_\mathrm{J}$ trong một phương trình. Phản ứng làm lượng của nó thay đổi từ $n_{\mathrm{J},0}$ thành $n_\mathrm{J}$. **Độ tiến triển của phản ứng** là
$$ \xi = \frac{n_\mathrm{J} - n_{\mathrm{J},0}}{\nu_\mathrm{J}}. $$ {#eq:eqp-extent}
Kí hiệu là chữ Hi Lạp xi, và đơn vị là mol. Nó cho biết phản ứng theo phương trình đã xảy ra bao nhiêu lần, tính bằng mol.
:::

Định nghĩa nói về một chất J mà không nói đó là chất nào. Bạn được lấy chất nào cũng được sao? Đúng vậy, và chính vì thế mà con số này hữu ích.

::: derivation der:eqp-extent (Mọi lượng chất từ một con số)
Giả sử phản ứng xảy ra $N$ lần. Mỗi lần, số hạt của J thay đổi $\nu_\mathrm{J}$, nên sau $N$ lần nó đã thay đổi $\nu_\mathrm{J} N$. Chia cho hằng số Avogadro để được mol:
$$ n_\mathrm{J} - n_{\mathrm{J},0} = \nu_\mathrm{J}\,\frac{N}{N_\mathrm{A}}. $$
Phân số $N/N_\mathrm{A}$ chính là $\xi$ trong định nghĩa, và trong đó không có J. Vậy $\xi$ như nhau với mọi chất, và
$$ n_\mathrm{J} = n_{\mathrm{J},0} + \nu_\mathrm{J}\,\xi. $$ {#eq:eqp-amounts}

Phản ứng đi xa được đến đâu? Không lượng chất nào xuống dưới không. Với một chất bị tiêu thụ, $\nu_\mathrm{J}$ âm, và $n_{\mathrm{J},0} - |\nu_\mathrm{J}|\,\xi \ge 0$ cho $\xi \le n_{\mathrm{J},0}/|\nu_\mathrm{J}|$. Mỗi chất phản ứng đặt ra một giới hạn như thế. Giới hạn nhỏ nhất có hiệu lực:
$$ \xi_\text{max} = \text{số nhỏ nhất trong các } \frac{n_{\mathrm{J},0}}{|\nu_\mathrm{J}|} \text{ của các chất phản ứng.} $$ {#eq:eqp-xi-max}
:::

::: lean der:eqp-extent
**Máy tính đã kiểm tra điều này.** Các lượng chất lúc đầu không âm, và $\xi$ bắt đầu từ không. Lean đã kiểm tra rằng không lượng chất nào xuống dưới không khi và chỉ khi $\xi \le n_{\mathrm{J},0}/|\nu_\mathrm{J}|$ với mỗi chất bị dùng đi. Với một phương trình đã cân bằng, nó còn kiểm tra rằng số nguyên tử của mỗi nguyên tố và điện tích là như nhau ở mọi $\xi$. Lean không kiểm tra rằng một phản ứng đi được đến $\xi_\text{max}$. Nhiều phản ứng dừng lại sớm hơn.
:::

Theo @eq:eqp-amounts, mỗi lượng chất là một đường thẳng theo $\xi$, và @fig:eqp-extent-lines vẽ các đường ấy cho cái cốc. Đặt ngón tay lên trục nằm ngang rồi đưa sang phải. Mọi đường cùng chuyển động. Độ dốc của mỗi đường là số tỉ lượng của chất đó.

::: figure fig:eqp-extent-lines {fig=p2-01-extent-lines width=1}
Cái cốc với 10,0 g baking soda và 7,62 g acid. Đơn vị là một phần nghìn mol. Đường nét đứt là lúc 3,0 g khí đã bay đi, nếu không có khí nào ở lại trong nước. Nước có cùng đường với $\ce{CO2}$, không kể phần nước có sẵn trong cốc.
:::

Trên đường nét đứt bạn đọc được các câu trả lời: còn 51 mmol baking soda và 17 mmol acid, và có 23 mmol citrate. Tính bằng gam, còn 4,3 g baking soda.

Số tự do $t$ của mục trước đã trở lại, với một công việc mới. Ở đó nó chỉ nhân các hệ số lên. Bây giờ nó đếm số lần phản ứng đã xảy ra trong cốc của bạn. Điều này cũng cho thấy $\xi$ phụ thuộc vào cái gì. Nếu một người bạn viết phương trình với mọi số gấp đôi, thì mỗi "lần" của bạn ấy lớn gấp đôi, và $\xi$ của bạn ấy bằng một nửa của bạn. Số gam thì như nhau. Vì vậy, khi đưa ra một độ tiến triển, hãy đưa kèm phương trình.

## Chất nào làm phản ứng dừng lại? {#sec:eqp-who-stops}

Trong cái cốc của hình trên, cả hai thứ bột về không tại cùng một điểm. Chúng tôi đã chọn khối lượng để được như vậy. Nếu bạn lấy bừa, một trong hai chất sẽ hết trước.

::: example ex:eqp-extent (Mỗi thứ năm gam)
Bạn trộn 5,00 g baking soda và 5,00 g citric acid trong nước. Chất nào hết trước, và bao nhiêu khí tạo thành?

Lượng chất lúc đầu là
$$ \frac{\qty{5.00}{g}}{\qty{84.006}{g/mol}} = \qty{0.05952}{mol}, \qquad \frac{\qty{5.00}{g}}{\qty{192.123}{g/mol}} = \qty{0.02602}{mol}. $$
Baking soda cho phép $\xi \le \qty{0.05952}{mol}/3 = \qty{0.01984}{mol}$. Acid cho phép $\xi \le \qty{0.02602}{mol}$. Số nhỏ hơn có hiệu lực, vậy baking soda hết trước, tại $\xi_\text{max} = \qty{0.01984}{mol}$.

Khí: $3 \times \qty{0.01984}{mol} \times \qty{44.009}{g/mol} = \qty{2.62}{g}$.

Acid còn thừa: $(\qty{0.02602}{mol} - \qty{0.01984}{mol}) \times \qty{192.123}{g/mol} = \qty{1.19}{g}$.
:::

Hãy xem điều gì đã quyết định. Hai khối lượng bằng nhau. Số mol baking soda thậm chí còn gấp hơn hai lần số mol acid, thế mà nó vẫn hết trước, vì mỗi lần phản ứng lấy ba phần của nó. [[limiting-reagent>|Chất phản ứng hết]] là chất có $n_{\mathrm{J},0}/|\nu_\mathrm{J}|$ nhỏ nhất, chứ không phải chất có khối lượng nhỏ nhất hay lượng chất nhỏ nhất. @fig:eqp-xi-max vẽ điều này bằng hai đường đi xuống.

::: figure fig:eqp-xi-max {fig=p2-01-xi-max width=1}
Năm gam mỗi thứ bột. Baking soda bắt đầu cao hơn và giảm dốc gấp ba lần. Nó về không trước và làm phản ứng dừng lại. Những đoạn chấm chấm sẽ cần các lượng chất nhỏ hơn không.
:::

Bây giờ bạn có thể tự tay cho phản ứng chạy trong @fig:eqp-extent-slider. Các chất phản ứng vơi đi, các sản phẩm đầy lên, mỗi chất theo bước của riêng nó.

::: figure fig:eqp-extent-slider {fig=p2-01-extent-slider width=1 interactive=extent-slider}
Lượng của cả năm chất tại ba độ tiến triển, với năm gam mỗi thứ bột. Cuối cùng baking soda hết và còn thừa một ít acid. Nước có sẵn trong cốc không được tính.
:::

## Gấp đôi baking soda {#sec:eqp-twice-the-soda}

Ở đầu chương bạn đã viết ra một dự đoán. Cùng lượng acid, gấp đôi baking soda: cốc có nhẹ đi gấp đôi không? Hãy tính bằng @eq:eqp-xi-max. Cốc thứ nhất có 10,0 g baking soda và 7,62 g acid. Cả hai cho phép $\xi = \qty{39.7}{mmol}$. Ở cốc thứ hai, baking soda cho phép 79,4 mmol, nhưng acid vẫn chỉ cho phép 39,7, không hơn. Phản ứng dừng đúng chỗ nó đã dừng lần trước. @fig:eqp-who-stops-first so sánh hai cốc ấy với một cốc thứ ba.

::: figure fig:eqp-who-stops-first {fig=p2-01-who-stops-first width=1}
Mỗi thứ bột cho phản ứng đi xa đến đâu, với ba cái cốc. Thanh ngắn hơn trong mỗi cặp quyết định, và đường nét đứt đánh dấu nó. Gấp đôi baking soda không làm đường ấy nhúc nhích.
:::

Vậy cốc thứ hai cũng nhẹ đi đúng 5 gam, và 10 g baking soda nằm lại trong nước. Nếu bạn đã viết "gấp đôi", thì có rất nhiều người nghĩ như bạn. Ý nghĩ đằng sau là càng nhiều bột thì càng nhiều khí. Nó đúng chừng nào thứ bạn thêm vào chính là thứ sẽ hết trước. Với một trong ba cái cốc, thêm baking soda thì có ích thật. Đó là cốc nào?

## Nhiều hơn chính nó {#sec:eqp-petrol}

Thêm một con số nữa, và con số này làm nhiều người ngạc nhiên. Một chiếc ô tô đốt 1 kg xăng, tức khoảng 1,4 lít. Bao nhiêu carbon dioxide thoát ra khỏi ống xả? Chắc không thể quá 1 kg, hay là có thể?

::: example ex:eqp-petrol (Một kilôgam xăng)
Xăng là một hỗn hợp. Hãy để octane (octan), $\ce{C8H18}$, đại diện cho nó:
$$ \ce{2C8H18 + 25O2 -> 16CO2 + 18H2O} $$
Một kilôgam là $\qty{1000}{g} / \qty{114.232}{g/mol} = \qty{8.754}{mol}$. Mỗi lần phản ứng lấy hai octane, nên
$$ \xi = \frac{\qty{8.754}{mol}}{2} = \qty{4.377}{mol}. $$
Khối lượng carbon dioxide là
$$ 16 \times \qty{4.377}{mol} \times \qty{44.009}{g/mol} = \qty{3082}{g}. $$
:::

Đó là gấp ba lần khối lượng xăng. Định luật ở mục đầu đã sai chăng? Hãy hỏi xem còn thứ gì khác đi vào. Oxygen đến từ không khí, và ở trạm xăng không ai trả tiền cho nó. Nó nặng 3,50 kg, như @fig:eqp-octane-to-co2 cho thấy. Mỗi nguyên tử carbon có khối lượng 12 rời động cơ cùng với hai nguyên tử oxygen, mỗi nguyên tử 16.

::: figure fig:eqp-octane-to-co2 {fig=p2-01-octane-to-co2 width=1}
Phía trên là các khối lượng đi vào động cơ và đi ra, với 1 kg octane. Phía dưới là cùng lượng nhiên liệu ấy trong một cái chai, cạnh lượng carbon dioxide của nó ở 25 °C và 1 bar, vẽ cùng một tỉ lệ. Thể tích nhiên liệu tính từ khối lượng riêng của nó, 0,70 g/mL [@pubchem2026].
:::

Bạn không nhìn thấy và cũng không cảm thấy khối lượng này, vì nó bay đi dưới dạng một chất khí không màu. Đây lại chính là cái cốc trên cân nhà bếp. Chỉ có các con số là lớn hơn.

::: check chk:one-number-runs-it
1. Ammonia (amoniac) tạo thành theo $\ce{N2 + 3H2 -> 2NH3}$. Lúc đầu bạn có 1,0 mol $\ce{N2}$, 2,0 mol $\ce{H2}$ và không có ammonia. Tại $\xi = \qty{0.5}{mol}$ có những gì? $\xi$ lớn nhất là bao nhiêu?
2. Trong @fig:eqp-extent-lines, vì sao đường của baking soda và đường của carbon dioxide cắt nhau đúng ở giữa?
3. Trả lời câu hỏi bên dưới @fig:eqp-who-stops-first: cốc nào cho nhiều khí hơn khi bạn thêm baking soda? Nó dùng được thêm bao nhiêu baking soda?
4. Một người bạn dùng $\ce{C8H18 + 12.5O2 -> 8CO2 + 9H2O}$ cho xăng. Với 1 kg, $\xi$ của bạn ấy là bao nhiêu, và khối lượng $\ce{CO2}$ của bạn ấy là bao nhiêu?
5. $\xi$ có thể âm không? Hãy nghĩ đến một bình mà lúc đầu chỉ có các sản phẩm.
:::

Bây giờ, chỉ với một cây bút chì, bạn tính được độ tiến triển lớn nhất của mọi phản ứng. Cái cốc trên bàn đã đến gần con số đó. Nhưng hãy xem phép tính đã ngầm cho là đúng những gì: rằng phản ứng tự bắt đầu, và rằng nó chạy cho đến khi một chất hết.
