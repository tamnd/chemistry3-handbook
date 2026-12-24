---
title: Đường đi xuống
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/03-the-line-that-falls.md
source_hash: aa4a7925
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bảng các oxide có một hàng đi ngược chiều. Carbon cháy thành $\ce{CO}$ bắt đầu ở −274 kJ tại 298 K và kết thúc ở −469 kJ tại 1400 K. Mọi đường khác leo lên hoặc nằm ngang, còn đường này đi xuống. Vậy dù đường của một kim loại nằm thấp đến đâu, ở một nhiệt độ nào đó đường của carbon cũng xuống đến nơi. Chỉ riêng đường này là lí do khiến ta có những cây cầu bằng sắt.

## Một khí đi vào, hai khí đi ra {#sec:cou-two-gases}

Độ dốc là $-\Delta S^\circ$, vậy hãy đếm khí:

$$ \ce{2C(s) + O2(g) -> 2CO(g)}. $$ {#eq:cou-carbon-to-co}

Một mol khí đi vào và hai mol đi ra (@fig:cou-one-gas-becomes-two). Với các entropy của bản báo cáo, tính bằng J/(mol K),

$$ \Delta S^\circ = 2 \times \qty{197.27}{} - 2 \times \qty{5.74}{} - \qty{205.15}{} = \qty{+177.9}{J/K}. $$

Một kim loại làm mất một chất khí, và đường của nó đi lên 0,2 kJ cho mỗi kelvin. Carbon thì được thêm khí, và đường của nó đi xuống 0,178 kJ cho mỗi kelvin.

::: figure fig:cou-one-gas-becomes-two {fig=p3-14-one-gas-becomes-two width=1}
Chuyện gì xảy ra với chất khí. Trên: một kim loại lấy một phân tử $\ce{O2}$ vào chất rắn. Giữa: từ phân tử ấy, carbon tạo ra một phân tử $\ce{CO2}$. Dưới: từ phân tử ấy, carbon tạo ra hai phân tử $\ce{CO}$.
:::

Carbon cũng có thể cháy thành $\ce{CO2}$. Một khí đi vào và một khí đi ra, $\Delta S^\circ$ chỉ là +2,9 J/K, và đường nằm ngang. Còn chính $\ce{CO}$ cũng cháy được, $\ce{2CO + O2 -> 2CO2}$. Ở đó ba khí thành hai, $\Delta S^\circ$ là −172,1 J/K, và đường đi lên như thể $\ce{CO}$ là một kim loại. @fig:cou-carbon-three-lines có cả ba.

::: figure fig:cou-carbon-three-lines {fig=p3-14-carbon-three-lines width=1}
Ba đường của carbon, mỗi đường cho 1 mol $\ce{O2}$. Chúng gặp nhau tại một điểm ở 978 K.
:::

Chúng gặp nhau tại một điểm là do tình cờ chăng? Không. Hãy lấy phản ứng tạo $\ce{CO2}$ hai lần rồi trừ đi phản ứng tạo $\ce{CO}$, và bạn có phản ứng thứ ba. Vậy ở mỗi nhiệt độ, giá trị thứ ba bằng hai lần giá trị thứ hai trừ đi giá trị thứ nhất. Nơi nào hai giá trị đầu bằng nhau thì giá trị thứ ba cũng bằng chúng. Ở 1000 K, điều này viết là $2 \times (-395{,}9) - (-399{,}8) = \qty{-392.0}{kJ/mol}$.

Bên trái 978 K, đường của $\ce{CO2}$ thấp hơn đường của $\ce{CO}$, và bên phải thì thứ tự đảo lại. Lửa nguội tạo ra $\ce{CO2}$ trên lớp than của nó, còn lửa nóng thì tạo ra $\ce{CO}$. Chương 4 của tập về các phản ứng hoá học tìm được 981 K cho điểm này. Chương ấy giữ nguyên enthalpy và entropy của nhiệt độ phòng và lấy chúng từ một bảng khác, vậy mà chỉ khác có 3 K.

## Từ đâu thì carbon thắng {#sec:cou-who-first}

::: example ex:cou-who-first (Từ nhiệt độ nào trở lên?)
Hệ là một oxide kim loại và carbon. Khí thoát ra được, và mỗi chất khí có 1 bar. Từ nhiệt độ nào trở lên thì carbon lấy được oxygen của $\ce{SnO2}$, của $\ce{Fe_{0.947}O}$ và của $\ce{ZnO}$?

Ta tìm giao điểm của hai đường, và giữa hai cột của bảng ta kẻ một đoạn thẳng.

*Thiếc.* Ở 800 K, carbon có −395,6 (thành $\ce{CO2}$) và thiếc có −409,4, vậy thiếc thấp hơn 13,8 kJ. Ở 1000 K, carbon có −395,9 và thiếc có −367,3, và bây giờ carbon thấp hơn 28,6 kJ. Trong 200 K, khoảng chênh thay đổi 42,4 kJ, vậy nó bằng 0 ở
$$ T = 800 + 200 \times \frac{\qty{13.8}{}}{\qty{42.4}{}} = \qty{865}{K}. $$
Nhiệt độ này thấp hơn 978 K, vậy ta lấy đường của $\ce{CO2}$ là đúng.

*Sắt.* Trên 978 K, ta cần đường của $\ce{CO}$. Ở 800 K, wüstite thấp hơn $423{,}6 - 364{,}4 = \qty{59.2}{kJ}$; ở 1000 K, carbon thấp hơn 1,8 kJ. Giao điểm ở $800 + 200 \times 59{,}2/61{,}0 = \qty{994}{K}$.

*Kẽm.* Cũng làm thế giữa 1200 và 1400 K thì được \qty{1224}{K}. Bản báo cáo có các giá trị cách nhau 100 K, và với chúng thì ba giao điểm ra vẫn như vậy.
:::

@fig:cou-crossings có mọi giao điểm trên một trục nhiệt độ. Từ mép trái của bản đồ, đường của $\ce{Cu2O}$ đã nằm phía trên đường của $\ce{CO2}$, và $\ce{PbO}$ cũng thế. Xét về cân bằng thì carbon lấy được oxygen của chúng ở nhiệt độ nào cũng được. Ở đầu kia là oxide nhôm. Đường của nó và đường của $\ce{CO}$ vẫn chưa gặp nhau ở 1800 K, nơi bản báo cáo dừng lại. Nếu ta dùng thước kéo dài cả hai thì chúng gặp nhau ở gần 2300 K.

::: figure fig:cou-crossings {fig=p3-14-crossings width=1}
Nhiệt độ thấp nhất mà carbon lấy được oxygen, với mỗi chất khí ở 1 bar. Giá trị của nhôm là một đường kéo dài ra ngoài bảng.
:::

Con số 1 bar có vai trò của nó. Nếu $\ce{CO}$ có dưới 1 bar thì đường của carbon nằm thấp hơn, và oxide chịu nhường ở nhiệt độ thấp hơn. Một cái bơm giúp được ở đây, và một dòng khí khác cuốn $\ce{CO}$ đi cũng vậy.

## Oxygen cuối cùng là khó nhất {#sec:cou-furnace-gas}

Trong một cái lò, hạt quặng hiếm khi chạm vào than. Chất khí quanh nó làm việc ấy, và câu hỏi là khí này phải giàu $\ce{CO}$ đến mức nào. Quặng sắt, $\ce{Fe2O3}$, mất oxygen qua ba bước, trước hết thành $\ce{Fe3O4}$, rồi thành wüstite, rồi thành sắt. Bước cuối là

$$ \ce{Fe_{0.947}O(s) + CO(g) <=> 0.947Fe(s) + CO2(g)}. $$ {#eq:cou-wustite}

::: example ex:cou-iron (Khí phải giàu đến mức nào?)
Hệ là một hạt wüstite ở 1000 K, và một dòng $\ce{CO}$ cùng $\ce{CO2}$ chảy qua nó. Ta hỏi với phần $\ce{CO}$ nào thì không có gì thay đổi.

*Hai đường.* $\ce{CO}$ lấy 1 mol $\ce{O2}$ với −392,0 kJ, và wüstite giữ nó với −398,0 kJ. @eq:cou-wustite chuyển nửa mol, vậy
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta G^\circ = \tfrac12(\qty{-392.0}{} + \qty{398.0}{}) = \qty{+3.0}{kJ/mol}, \qquad K = e^{-\qty{3.0}{}/(\qty{0.008314}{} \times 1000)} = \qty{0.70}{}. $$

*Chất khí.* Cả hai chất rắn đều tinh khiết, nên $K = p_{\ce{CO2}}/p_{\ce{CO}}$. Khi cân bằng, cứ một phần $\ce{CO}$ thì có 0,70 phần $\ce{CO2}$. Phần $\ce{CO}$ là
$$ \frac{1}{1 + \qty{0.70}{}} = \qty{0.59}{}. $$
Khí có hơn 59 % $\ce{CO}$ thì làm ra sắt. Khí có ít hơn thì biến sắt thành wüstite.

<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
*Ta đã bỏ qua điều gì.* Kết quả này là cho chất rắn có thật, với những chỗ trống của nó. Với một $\ce{FeO}$ tự đặt ra, có đúng một sắt cho mỗi oxygen, cũng bản báo cáo ấy có các giá trị khác, và chúng cho +9,9 kJ/mol, $K = 0{,}30$ và 77 %. Vậy hãy luôn nói rõ bạn muốn nói đến oxide nào.
:::

Ở đây $\Delta G^\circ$ là số dương, thế mà phản ứng vẫn đi khi khí thích hợp. Dấu của $\Delta G^\circ$ nói về các chất khí tinh khiết, mỗi chất ở 1 bar. Dấu có giá trị là dấu của $\Delta G$, với khối khí có thật ở trong đó.

Các bước trước cần bao nhiêu $\ce{CO}$? Cũng phép tính ấy với $\ce{Fe3O4}$, −790,0 kJ/mol ở 1000 K [@robie1995, page 193], cho câu trả lời:

| Bước ở 1000 K | Phần $\ce{CO}$ ít nhất |
| --- | --- |
| $\ce{Fe2O3}$ thành $\ce{Fe3O4}$ | một vết, 0,003 % |
| $\ce{Fe3O4}$ thành $\ce{Fe_{0.947}O}$ | 38 % |
| $\ce{Fe_{0.947}O}$ thành sắt | 59 % |

Vậy oxygen đầu tiên ra đi dễ dàng, và oxygen cuối cùng thì khó. Lò cao tận dụng điều này. Quặng chìm từ trên xuống và khí bay từ dưới lên. Khí giàu gặp wüstite trước. Khi rời đi với 59 % $\ce{CO}$, nó không còn ích gì cho bước cuối, nhưng vẫn đủ giàu cho hai bước trước đó, ở chỗ cao hơn trong lò. Đường cong đi lên từ từ trong @fig:cou-gas-in-a-furnace là mức mà wüstite cần.

::: figure fig:cou-gas-in-a-furnace {fig=p3-14-gas-in-a-furnace width=1}
Phần $\ce{CO}$ trong một khối khí gồm $\ce{CO}$ và $\ce{CO2}$, tổng cộng 1 bar. Đường cong đi lên từ từ là mức mà wüstite cần. Đường cong dốc là mức mà than nóng cấp được. Hai đường gặp nhau ở 964 K.
:::

Hình này còn có mặt bên kia. Than nóng biến $\ce{CO2}$ trở lại thành $\ce{CO}$, và nhờ thế khí lại giàu lên:

$$ \ce{C(s) + CO2(g) <=> 2CO(g)}. $$

Ở 800 K, than chỉ giữ được 9 % $\ce{CO}$ trong khí; ở 1000 K là 70 % và ở 1200 K là 98 %. Hai đường cong cắt nhau ở 964 K, và chỉ ở trên đó than mới cấp được mức mà wüstite cần. Ở @ex:cou-who-first, ta có 994 K cho cùng cặp này. Ở đó một mình $\ce{CO}$ có 1 bar, còn ở đây nó có 0,57 bar, phần còn lại là $\ce{CO2}$. $\ce{CO}$ ít hơn thì nhiệt độ thấp hơn, đúng như ta đã nói.

## Kẽm bay đi thành hơi {#sec:cou-zinc}

Kẽm sôi ở 1180 K, và mãi đến gần 1220 K carbon mới lấy được oxygen của nó. Vậy kim loại này không chảy ra ở đáy như thiếc. Nó bay đi cùng với khí:

$$ \ce{ZnO(s) + C(s) <=> Zn(g) + CO(g)}. $$

Trong một cái nồi hở, hai chất khí cộng lại có 1 bar, mỗi chất một nửa. Khi đó chỉ cần $K = 0{,}5 \times 0{,}5 = 0{,}25$, và điều này đạt được sớm hơn một chút, ở 1177 K (@fig:cou-zinc-leaves-as-vapour).

::: figure fig:cou-zinc-leaves-as-vapour {fig=p3-14-zinc-leaves-as-vapour width=1}
Kẽm và carbon ở gần giao điểm của chúng. Sau chỗ gãy, đường của kẽm dốc, và các đường cắt nhau với một góc rộng. Các nét đứt là cho những chất khí với 0,5 bar mỗi chất.
:::

Bây giờ hãy nghĩ đến lối ra. Hơi kẽm cùng với $\ce{CO}$ đi đến một chỗ nguội hơn, và ở đó cân bằng nằm về phía bên kia. Bên trái giao điểm, kẽm có đường thấp hơn, và nó lại lấy oxygen của carbon. Thay cho kim loại, bạn tìm thấy oxide trắng và muội than. Nhà máy kẽm phải làm nguội hơi nhanh hơn tốc độ nó kịp phản ứng. Vậy tấm bản đồ nói một phản ứng có thể đi theo chiều nào, và trong một cái ống nguội hơn, cũng tấm bản đồ ấy nói ngược lại.

## Tấm bản đồ không phải là đồng hồ {#sec:cou-not-a-clock}

Ở 298 K, đường của carbon thấp hơn đường của $\ce{Cu2O}$, thấp hơn 98,8 kJ cho 1 mol $\ce{O2}$. Hai thứ bột ấy trộn với nhau nằm trong lọ thì sau một năm vẫn là hai thứ bột. Đây là ba cặp như thế:

| Ở 298 K | $\Delta G^\circ$ cho 1 mol $\ce{O2}$, kJ/mol | Điều ta thấy | Vì sao |
| --- | --- | --- | --- |
| $\ce{Cu2O}$ và carbon | −98,8 | hai thứ bột trong nhiều năm | oxygen không rời được chỗ của nó trong tinh thể |
| than trong không khí | −394,4 | một đống than | bước đầu tiên cần nhiệt độ cao |
| nhôm trong không khí | −1054,9 | lá nhôm sáng bóng | một lớp oxide mỏng và kín che kim loại |

Tấm bản đồ nói cân bằng nằm ở đâu. Nó không có lời nào về việc đi đến đó mất bao lâu. Một chữ "không" của bản đồ là dứt khoát, với các áp suất này và nhiệt độ này. Một chữ "có" thì chỉ là giấy phép. Mọi thứ đi nhanh đến đâu là chủ đề của tập về động hoá học.

## Thứ tự của các kim loại {#sec:cou-order-of-metals}

Bây giờ đến câu hỏi của trang đầu. @fig:cou-metals-in-history có bốn kim loại, cùng năm của những hiện vật xưa nhất mà chúng tôi biết và nhiệt độ thấp nhất đọc từ bản đồ.

::: figure fig:cou-metals-in-history {fig=p3-14-metals-in-history width=1}
Niên đại xưa nhất theo nhiệt độ thấp nhất mà carbon làm được việc ấy. Đồng đứng ở mép trái, vì oxide của nó chịu nhường ở mọi nhiệt độ. Niên đại lấy theo [@radivojevic2021], [@erbsatullo2019] và [@kvande2014]; thiếc ở đây nằm trong đồng thiếc.
:::

Kim loại giữ oxygen càng chặt thì đến càng muộn. Tấm bản đồ cho điều này một lí do tốt, thế nhưng đó vẫn chưa phải là toàn bộ câu chuyện.

- *Kim loại phải chảy ra hoặc phải rèn được.* Oxide đồng nhả oxygen trong một ngọn lửa vừa phải, nhưng mãi đến 1358 K đồng mới nóng chảy. Người làm đồng cần một ngọn lửa nóng hơn mức mà bản đồ đòi. Sắt nóng chảy ở 1809 K, và các lò thời đầu không cho sắt lỏng. Chúng cho một cục xốp mà người thợ rèn phải đập.
- *Phải có quặng.* Quặng thiếc dễ khử nhưng hiếm. Nhiều nơi có đồng từ lâu mà không có thiếc.
- *Bốn điểm thì không nhiều.* Thứ tự này cũng sẽ hiện ra nếu người ta học được cách đốt lửa ngày càng nóng hơn, và điều đó đã xảy ra thật. Tấm bản đồ nói vì sao cần những ngọn lửa nóng hơn.

Với nhôm thì lửa của carbon hết sức. Ở 2300 K, hầu như không lò nào chịu nổi. Lối thoát là một đối tác khác, có phần chung là electron chứ không phải oxygen. Một chiếc máy phát điện kéo electron ra khỏi các ion oxide và đẩy chúng vào kim loại. Nó phải kéo mạnh đến đâu? Ở 1200 K, khoảng chênh giữa nhôm và carbon cháy thành $\ce{CO2}$ là $863{,}5 - 396{,}1 = \qty{467.4}{kJ}$ cho 1 mol $\ce{O2}$, và có bốn mol electron chuyển đi:

$$ E = \frac{\qty{467400}{J/mol}}{4 \times \const[5]{F}} = \qty{1.21}{V}. $$

@est:cor-hot-cell trong tập về các phản ứng hoá học có 1,20 V cho 1233 K, tính từ các bảng khác. Vậy nhôm đã đợi một dòng điện rẻ, và dòng điện ấy đến cùng với máy phát điện vào cuối thế kỉ 19 [@kvande2014].

## Hydrogen thay cho carbon {#sec:cou-hydrogen}

Mỗi tấn sắt làm bằng carbon để lại $\ce{CO2}$ trong không khí. Hydrogen có làm được việc này không? Đường của nó, $\ce{2H2 + O2 -> 2H2O}$, có −385,2 kJ ở 1000 K. Với wüstite, ta được

$$ \ce{Fe_{0.947}O + H2 <=> 0.947Fe + H2O}, \qquad \Delta G^\circ = \tfrac12(\qty{-385.2}{} + \qty{398.0}{}) = \qty{+6.4}{kJ/mol}, $$

và $K = 0{,}46$. Khí cần hơn 68 % hydrogen, so với 59 % của $\ce{CO}$. Vậy ở 1000 K, hydrogen yếu hơn một chút, nhưng vẫn làm được. Trong @fig:cou-hydrogen-for-iron, đường của nó đi lên chậm hơn đường của $\ce{CO}$ đang cháy, vì $\ce{H2}$ có ít entropy đến mức bước đi đến $\ce{H2O}$ được thêm nhiều entropy hơn bước đi từ $\ce{CO}$ đến $\ce{CO2}$. Chúng cắt nhau ở 1113 K, và trên nhiệt độ ấy hydrogen là bên mạnh hơn.

::: figure fig:cou-hydrogen-for-iron {fig=p3-14-hydrogen-for-iron width=1}
Hai chất khí lấy đi oxygen cuối cùng của sắt. Bên trái: các đường cho 1 mol $\ce{O2}$. Bên phải: phần khí mà wüstite cần.
:::

Thứ rời khỏi lò là nước. Nhưng hydrogen phải đến từ đâu đó. Nếu lấy nó ra từ nước thì phải leo lại chính đường ấy, bằng dòng điện. Tấm bản đồ cho ta chuyển hoá đơn sang chỗ khác, chứ không làm nó nhỏ đi.

::: check chk:line-that-falls
1. Một phản ứng tạo ra 3 mol khí từ 1 mol khí. Đường của nó trên bản đồ đi lên hay đi xuống? Nó có dốc hơn đường của $\ce{2C + O2 -> 2CO}$ không?
2. @fig:cou-check-carbon có hai đường, của một kim loại M tự đặt ra và của carbon. Từ nhiệt độ nào trở lên thì carbon làm ra được M? Một cái bơm thay đổi điều gì?
3. Ở 1000 K, một khối khí có 50 % $\ce{CO}$ và 50 % $\ce{CO2}$. Một mẩu sắt và một mẩu $\ce{Fe2O3}$ nằm trong đó. Mỗi mẩu sẽ ra sao?
:::

::: figure fig:cou-check-carbon {fig=p3-14-check-carbon width=0.8}
Dùng cho các câu hỏi. Kim loại M là tự đặt ra, đường của carbon là có thật.
:::
