---
title: Các nhiệt trở xếp thành hàng
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/03-resistances-in-a-row.md
source_hash: 4c47dc3d
translator: agent:vi-2026-12
reviewed_by: ""
---

Không bức tường nào chỉ làm từ một thứ. Cửa sổ là không khí, kính, khí, kính, rồi lại không khí. Cửa lò nướng là thép, bông khoáng và thép. Nhiệt phải đi qua tất cả, lần lượt từng lớp.

## Một lớp chặn nhiệt được bao nhiêu {#sec:cdc-resistance}

Hãy viết @eq:cdc-slab theo chiều ngược lại. Nhiệt độ phải giảm bao nhiêu thì mới đẩy được mật độ dòng $J_q$ qua lớp ấy? Câu trả lời là $J_q\,d/\lambda$. Con số $d/\lambda$ thuộc về lớp, không thuộc về thời tiết.

::: definition def:cdc-thermal-resistance (Nhiệt trở) {lean="none: một định nghĩa"}
**Nhiệt trở** $R_\mathrm{th}$ của một mét vuông lớp vật liệu là độ giảm nhiệt độ tính cho mỗi đơn vị mật độ dòng:
$$ R_\mathrm{th} = \frac{\Delta T}{J_q} , \qquad R_\mathrm{th} = \frac{d}{\lambda}\ \text{ với một lớp phẳng} . $$ {#eq:cdc-resistance}
Đơn vị của nó là m² K/W.
:::

Ai biết định luật Ohm thì đã gặp điều này rồi. Độ giảm nhiệt độ đóng vai hiệu điện thế, mật độ dòng đóng vai dòng điện. Lớp dày làm từ chất dẫn nhiệt kém thì có nhiệt trở lớn.

Không khí sát tường cũng tính là một lớp. Bên cạnh mỗi bề mặt có một lớp không khí hầu như không chuyển động, và nhiệt phải đi qua nó. Số đo được cho không khí sát tường nhà là khoảng 8 W/(m² K) ở trong nhà và 25 W/(m² K) ở ngoài, nơi có gió. Từ đó có các nhiệt trở $1/8 = 0{,}125$ và $1/25 = 0{,}040$ m² K/W. Các bảng cho thợ xây dùng gần đúng hai giá trị ấy, 0,13 và 0,04 [@wikipediatransmittance2026]. Bức xạ từ tường này sang tường kia đã nằm trong các số này. Chương 5 nói chúng từ đâu mà có.

## Chúng cộng lại {#sec:cdc-series}

Bây giờ hãy xếp ba lớp thành hàng. Ở trạng thái dừng, cùng một mật độ dòng đi qua từng lớp. Mỗi lớp lấy phần giảm nhiệt độ của mình, lớn hay nhỏ. Các phần ấy cộng lại thành độ giảm toàn bộ.

::: theorem thm:cdc-series (Các lớp xếp thành hàng) {lean="none: tổng các độ giảm trong một mô hình các lớp phẳng"}
Khi cùng một mật độ dòng ở trạng thái dừng đi qua các lớp phẳng áp sát nhau, các nhiệt trở cộng lại:
$$ J_q = \frac{T_\mathrm{hot} - T_\mathrm{cold}}{R_1 + R_2 + R_3 + \dots} . $$ {#eq:cdc-series}
Mỗi lớp lấy phần $R_i/(R_1 + R_2 + \dots)$ của độ giảm toàn bộ.
:::

::: proof
Độ giảm qua lớp thứ $i$ là $J_qR_i$, với cùng $J_q$ ở mọi lớp, vì không có gì ấm lên. Các độ giảm cộng lại thành $T_\mathrm{hot} - T_\mathrm{cold} = J_q(R_1 + R_2 + \dots)$. Chia cho tổng thì được mật độ dòng. Khi ấy độ giảm $J_qR_i$ chiếm đúng phần đã viết ở trên.
:::

::: figure fig:cdc-row-of-resistances {fig=t2-03-row-of-resistances width=1}
Bức tường như một hàng nhiệt trở. Chiều dài của mỗi hộp là nhiệt trở của nó. Cùng một dòng màu đỏ đi qua tất cả, và mỗi hộp lấy phần giảm của riêng mình.
:::

Câu thứ hai của định lí mới là câu có ích. Hãy đặt các nhiệt trở lên một vạch, chiều dài đúng tỉ lệ. Khi ấy nhiệt độ giảm đều dọc theo vạch, từ đầu nóng đến đầu lạnh. Chỉ cần một cây thước là đọc được nhiệt độ ở từng ranh giới (@fig:cdc-row-of-resistances).

::: figure fig:cdc-staircase {fig=t2-03-cdc-staircase width=1 interactive=cdc-staircase}
Nhiệt độ trong bức tường gạch có bông khoáng ở phía ngoài. Trong mỗi lớp, nó giảm theo một đường thẳng. Nó giảm dốc ở chỗ vật liệu dẫn nhiệt kém. Trên màn hình, hai thanh trượt thay đổi bề dày của gạch và của bông. Do tính ra.
:::

Từ đây có bậc thang trong @fig:cdc-staircase. Hãy nhìn lớp bông. Nó không phải là lớp dày nhất, thế mà gần như toàn bộ độ giảm nằm ở đó. *Nhiệt trở lớn nhất quyết định, tất cả các nhiệt trở khác chỉ góp thêm một chút.*

## Cửa sổ ở trang đầu {#sec:cdc-window}

::: example ex:cdc-window (Một lớp kính, hai lớp kính)
*Câu hỏi.* Bên trong là 20 °C, bên ngoài là 0 °C. Một lớp kính dày 4 mm, với $\lambda = 1{,}0$ W/(m K). Khe giữa hai lớp kính có nhiệt trở khoảng 0,18 m² K/W. Đây là giá trị làm tròn cho một khe rộng có không khí. Bao nhiêu nhiệt đi qua một lớp kính, và bao nhiêu đi qua hai lớp?

*Một lớp kính.* Các nhiệt trở là 0,125 cho không khí bên trong, 0,004 cho kính và 0,040 cho không khí bên ngoài. Tổng là 0,169 m² K/W, và
$$ J_q = \frac{\qty{20}{K}}{\qty{0.169}{m^2 K/W}} = \qty{118}{W/m^2} . $$

*Hai lớp kính.* Bây giờ cộng thêm khe và lớp kính thứ hai: $0{,}169 + 0{,}18 + 0{,}004 = 0{,}353$ m² K/W. Mật độ dòng là
$$ J_q = \frac{\qty{20}{K}}{\qty{0.353}{m^2 K/W}} = \qty{57}{W/m^2} . $$

*Nhìn lại.* Câu trả lời cho câu hỏi ở trang đầu là 60 W/m², và khe không khí đã làm phần mất đi giảm còn một nửa. Bây giờ hãy nhìn lớp kính. Trong 20 độ, nó chỉ lấy $0{,}004/0{,}169 = 2{,}4\,\%$, tức là nửa độ. Nếu làm kính dày gấp đôi, bạn chỉ bớt được 2 % phần mất đi. Kính chắn gió và mưa. Không khí giữ nhiệt lại.
:::

::: figure fig:cdc-one-pane-two-panes {fig=t2-03-one-pane-two-panes width=1}
Nhiệt độ qua một lớp kính và qua hai lớp kính. Độ giảm trong kính nhỏ quá, không nhìn thấy được. Mặt trong có 5 °C với một lớp và 13 °C với hai lớp. Do tính ra.
:::

::: figure fig:cdc-where-the-window-holds {fig=t2-03-where-the-window-holds width=1}
Ai giữ nhiệt lại? Các thanh cho thấy phần của mỗi lớp trong nhiệt trở toàn bộ. Do tính ra.
:::

Có một cái lợi mà bạn cảm thấy trước khi hoá đơn đến. Mặt trong của lớp kính đơn có $20 - 118\times0{,}125 = 5$ °C. Với hai lớp kính thì nó là 13 °C. Vì thế ngồi gần cửa sổ cũ thấy lạnh, dù không có gió lùa vào. Cơ thể cho nhiệt sang lớp kính lạnh bằng bức xạ.

## Bức tường và chiếc áo của nó {#sec:cdc-wall}

::: example ex:cdc-wall (Gạch có bông khoáng)
*Câu hỏi.* Một bức tường gạch dày 25 cm đứng giữa 20 °C và 0 °C. Nó để mất bao nhiêu nhiệt, và mất bao nhiêu khi có thêm 10 cm bông khoáng ở phía ngoài?

*Chỉ có gạch.* Gạch có $0{,}25/0{,}7 = 0{,}357$ m² K/W. Cộng không khí ở hai phía thì tổng là 0,522 m² K/W, và mật độ dòng là $20/0{,}522 = 38$ W/m².

*Có bông.* Bông có $0{,}10/0{,}04 = 2{,}5$ m² K/W. Tổng là 3,02 m² K/W, và mật độ dòng là 6,6 W/m².

*Nhìn lại.* Mười xentimét bông làm được gấp bảy lần 25 cm gạch. Thêm 10 cm nữa thì phần mất đi giảm từ 6,6 xuống 3,6 W/m². Vậy chiếc áo thứ nhất bớt được 32 W/m², còn chiếc thứ hai chỉ bớt được 3.
:::

Bông nằm ở phía nào thì có quan trọng không? Với mật độ dòng thì không, vì tổng không để ý đến thứ tự. Với bức tường thì rất quan trọng. Hãy nhìn chỗ gạch và bông chạm nhau (@fig:cdc-wet-wall).

::: figure fig:cdc-wet-wall {fig=t2-03-wet-wall width=1}
Vẫn hai lớp ấy, theo hai thứ tự. Khi bông ở phía trong, ranh giới có 3 °C, thấp hơn điểm sương của không khí trong phòng. Khi bông ở phía ngoài, cả lớp gạch đều ấm. Do tính ra cho trạng thái dừng.
:::

Khi bông ở phía ngoài, ranh giới có 17 °C. Khi bông ở phía trong, nó có 2,6 °C. Không khí trong phòng có 20 °C và chứa 60 % lượng hơi nước mà nó chứa được. Đến 12 °C thì nó bắt đầu nhả nước ra (@def:vap-dew-point). Nếu không khí này lọt qua lớp bông, nước đọng lại trên gạch lạnh, ở chỗ không ai thấy, và nấm mốc có thể mọc ở đó. Vì thế người ta làm chiếc áo ở phía ngoài, hoặc đặt một tấm kín ở phía ấm.

## Cửa lò nướng {#sec:cdc-oven}

::: example ex:cdc-oven (Lớp bông phải dày bao nhiêu?)
*Câu hỏi.* Trong lò là 200 °C, trong bếp là 20 °C. Bông thì nóng, và khi ấy độ dẫn nhiệt của nó khoảng 0,05 W/(m K). Không khí bên ngoài cho $1/10 = 0{,}10$ m² K/W. Mặt trong gần như có nhiệt độ của lò. Hai tấm thép có nhiệt trở không đáng kể. Nếu bông dày 5 cm thì mặt ngoài ấm đến đâu?

Bông có $0{,}05/0{,}05 = 1{,}0$ m² K/W. Vậy
$$ J_q = \frac{\qty{180}{K}}{\qty{1.10}{m^2 K/W}} = \qty{164}{W/m^2} , $$
và mặt ngoài có $20 + 164\times0{,}10 = 36$ °C.

| Bông | Mật độ dòng, W/m² | Mặt ngoài |
| ---: | ---: | ---: |
| 2 cm | 360 | 56 °C |
| 5 cm | 164 | 36 °C |
| 10 cm | 86 | 29 °C |
| 20 cm | 44 | 24 °C |

*Nhìn lại.* Đây là câu trả lời cho câu hỏi đầu tiên của chương. Lớp bông dày hai ba ngón tay là đủ để bàn tay chịu được mặt ngoài. Cửa lò có ô kính thì khó hơn, và nó nóng hơn.
:::

::: figure fig:cdc-oven-wall-cut {fig=t2-03-oven-wall-cut width=1}
Mặt cắt qua thành lò, với 2, 5 và 10 cm bông. Gần như toàn bộ độ giảm nằm trong bông. Vạch đứt chỉ 45 °C. Do tính ra.
:::

Thép dẫn nhiệt tốt hơn bông nóng 300 lần. Vậy hai tấm thép không cần có số hạng nào trong tổng. Nhưng một *con vít* thép xuyên qua bông từ tấm này sang tấm kia lại là chuyện khác. Nó nằm bên cạnh lớp bông, không nằm sau lớp bông. Nhiệt chọn đường dễ, và đầu ngoài của con vít này nóng. Thợ xây gọi chỗ như thế là cầu nhiệt. Bài tập @exr:cdc-side-by-side có một cái.

::: figure fig:cdc-check-largest-resistance {fig=t2-03-check-largest-resistance width=1}
Ba bức tường. Chiều dài của mỗi hộp là nhiệt trở của nó, tính bằng m² K/W. Các con số là bịa ra.
:::

::: check chk:resistances-in-a-row
1. Hãy nhìn @fig:cdc-check-largest-resistance. Với mỗi bức tường, bạn sẽ thay lớp nào trước để bớt mất nhiệt?
2. Một bức tường có các nhiệt trở 0,1; 0,6 và 0,3 m² K/W xếp thành hàng, và giữa hai phía là 30 K. Mật độ dòng là bao nhiêu? Độ giảm chia ra thế nào?
3. Có người làm hai lớp của cửa sổ đôi bằng nhựa mỏng thay cho kính, khe vẫn như cũ. Phần mất đi có thay đổi nhiều không?
:::
