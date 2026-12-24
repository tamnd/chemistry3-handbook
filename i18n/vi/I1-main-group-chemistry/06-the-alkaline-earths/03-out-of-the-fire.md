---
title: Ra khỏi lò lửa
source: content/I1-main-group-chemistry/06-the-alkaline-earths/03-out-of-the-fire.md
source_hash: d3f00ad7
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một phản ứng hoá học mà người ta biết từ rất lâu trước khi có chữ viết [@wikipediacalciumoxide2026]. Người ta đặt đá vôi lên lửa, đợi mấy ngày, rồi lấy ra một cục trắng nhẹ hơn mà trông gần như cũ. Gặp nước, cục ấy rã thành bột và toả nhiệt. Trộn với cát rồi trát lên tường, nó lại thành đá. Người ta đã dùng vôi để xây dựng từ hơn 9000 năm trước [@wikipediaalkalineearthmetal2026]. Chuyện gì đã xảy ra trong lửa?

## Viên đá qua ba bước {#sec:ear-three-steps}

@fig:ear-lime-cycle đi theo một viên đá trọn một vòng.

::: figure fig:ear-lime-cycle {fig=i1-06-lime-cycle width=1}
Từ đá vôi thành vôi sống, thành vôi tôi rồi trở lại. Cạnh mỗi mũi tên là nhiệt của bước ấy và thứ đi vào hoặc đi ra.
:::

Đây là ba bước, với nhiệt của chúng ở 25 °C theo [@wagman1982]:
$$ \ce{CaCO3(s) -> CaO(s) + CO2(g)}, \qquad \Delta H = \qty{+178.3}{kJ/mol}, $$ {#eq:ear-burn}
$$ \ce{CaO(s) + H2O(l) -> Ca(OH)2(s)}, \qquad \Delta H = \qty{-65.2}{kJ/mol}, $$ {#eq:ear-slake}
$$ \ce{Ca(OH)2(s) + CO2(g) -> CaCO3(s) + H2O(l)}, \qquad \Delta H = \qty{-113.2}{kJ/mol}. $$ {#eq:ear-harden}

Hãy cộng các vế trái, rồi cộng các vế phải. Mọi thứ triệt tiêu, và không còn lại gì. Các nhiệt cũng phải triệt tiêu, và đúng như thế, trừ 0,1 do làm tròn. Những gì lửa bỏ vào lại đi ra hết: hơn một phần ba khi gặp nước, phần còn lại khi vào tường.

Các tên gọi thì đã cũ. $\ce{CaO}$ là vôi, hay vôi sống, và $\ce{Ca(OH)2}$ là vôi tôi. Vôi sống không phải là thứ để trong bếp. Nó hút nước ra khỏi da và mắt, và trong lúc ấy nó nóng lên, còn vôi tôi thì có tính kiềm mạnh. Vì vậy bạn đi theo viên đá này trên giấy.

::: misconception mis:ear-lime-burns (Nung vôi không phải là đốt cháy)
"Vôi là thứ còn lại khi đá vôi cháy." Ở nhiều tiếng, cái tên cũ của nghề này còn có nghĩa là *đốt vôi*. Nhưng cháy nghĩa là một chất kết hợp với oxygen. @fig:ear-lime-burns cho thấy phép thử, và đó là cái cân. Magnesium cháy thì nặng thêm. Đá vôi thì nhẹ đi 44 phần trăm, vì có khí rời khỏi nó. Lửa trong @sec:ear-three-steps chỉ cho nhiệt, và oxygen của không khí không làm gì viên đá. Chúng tôi không biết nghiên cứu nào đếm xem bao nhiêu người nghĩ khác.
:::

::: figure fig:ear-lime-burns {fig=i1-06-misconception-lime-burns width=1}
Bên trái là hình sai: oxygen đi vào viên đá. Bên phải là điều cái cân nói: carbon dioxide đi ra khỏi nó.
:::

## Nơi khí thắng {#sec:ear-gas-wins}

Nung vôi tốn 178,3 kJ/mol. Phản ứng đi lên dốc, vậy mà khi đủ nóng thì nó vẫn chạy. Lí do là chất khí. Một mol carbon dioxide thoát ra là một khoản entropy tăng lên rất lớn, và càng nóng thì khoản ấy càng nặng kí.

::: derivation der:ear-lime-temperature (Ở nhiệt độ nào thì đá chịu thua?) {lean="none: phép tính coi nhiệt và entropy là không đổi"}
Một phản ứng có thể chạy khi năng lượng Gibbs của nó âm. Lấy $\Delta H$ và $\Delta S$ ở 25 °C và giữ chúng không đổi,
$$ \Delta G = \Delta H - T\,\Delta S. $$

Entropy của $\ce{CaO}$, $\ce{CO2}$ và $\ce{CaCO3}$ là 39,75; 213,74 và 92,9 J/(mol K). Vậy
$$ \Delta S = \qty{39.75}{} + \qty{213.74}{} - \qty{92.9}{} = \qty{+160.6}{J/(mol.K)}. $$
Gần như toàn bộ là phần của khí. Hai chất rắn bù nhau gần hết.

$\Delta G$ bằng 0 khi hai số hạng bằng nhau:
$$ T = \frac{\Delta H}{\Delta S} = \frac{\qty{178300}{J/mol}}{\qty{160.6}{J/(mol.K)}} = \qty{1110}{K}, $$
tức là 837 °C. Ở nhiệt độ này, khí bên trên viên đá có áp suất 1 bar.
:::

Đo thật thì được chừng 900 °C [@wikipedialimekiln2026]. Đường thẳng của chúng ta thấp hơn 60 độ, vì nhiệt của phản ứng ở 25 °C và trong lò không như nhau. Với một dòng tính trên tờ giấy thì đó là kết quả tốt.

Bây giờ hãy làm như vậy với ba kim loại còn lại. @fig:ear-gas-wins có cả bốn đường.

::: figure fig:ear-gas-wins {fig=i1-06-where-the-gas-wins width=1 interactive=lime-kiln-slider}
$\Delta G$ của bốn carbonate theo nhiệt độ. Ở chỗ một đường cắt mức 0, carbon dioxide có áp suất 1 bar. Độ dốc gần như bằng nhau, vì phản ứng nào cũng thả ra một mol của cùng một khí. Trên trang web, bạn chọn kim loại và áp suất. Tính từ [@wagman1982].
:::

Các đường gần như song song. Cả bốn phản ứng có cùng một khí, nên entropy cũng như nhau. Chúng chỉ bắt đầu ở những độ cao khác nhau. Magnesium carbonate chịu thua ở 575 K, calcium carbonate ở 1110, strontium carbonate ở 1372 và barium carbonate ở 1565 K.

Trong lò có nhất thiết phải có 1 bar khí trên viên đá không? Không. Khi luồng gió mang carbon dioxide đi thì áp suất của nó vẫn thấp, và viên đá chịu thua sớm hơn. Ở 0,1 bar, đường của calcium cho 992 K. Vì thế các lò vôi xưa có một cửa ở chân lò, và ngọn lửa kéo không khí đi xuyên qua đống đá (@fig:ear-stone-burner). Trong một cái nồi kín thì khí sẽ đợi bên trên viên đá, rồi chui trở lại khi nguội.

::: figure fig:ear-stone-burner {fig=i1-06-stone-burner-of-old width=0.62}
Một lò vôi cổ. Các lớp đá vôi và nhiên liệu đi vào, và vôi đi ra ở chân lò. Ảnh: xem danh sách ảnh.
:::

Ngoài trời có ít carbon dioxide đến mức đường ấy cắt mức 0 ở 792 K, và đá vôi có thể rã ra ở 520 °C. Nhưng việc ấy sẽ lâu vô cùng. Năng lượng Gibbs nói điều gì có thể xảy ra, chứ không nói bao giờ.

## Vì sao ion nhỏ buông tay {#sec:ear-small-pulls}

Magnesium carbonate rã ra sớm hơn barium carbonate cả nghìn độ. Vì sao? Bạn đã có sẵn dụng cụ cho câu này. Hãy nhìn xem phản ứng làm gì với anion. Trước phản ứng có ion carbonate, một ion lớn. Sau phản ứng có ion oxide, một ion nhỏ. Và nhỏ thích nhỏ.

::: example ex:ear-oxide-in-the-row (Thêm một hàng vào bảng)
Khi bạn đi từ magnesium đến barium thì tinh thể của *oxide* trả ít hơn bao nhiêu? Hãy đi vòng qua các ion tự do. Trước hết tinh thể carbonate tách rời. Rồi ion carbonate tự do vỡ thành ion oxide và $\ce{CO2}$, và bước này không biết kim loại nào đang đứng đó. Rồi tinh thể oxide hình thành.

Nhiệt của cả phản ứng tăng từ 100,6 lên 269,3 kJ/mol, tức là thêm 168,7. Bước thứ nhất rẻ đi 567,6, chính là số 568 của @ex:ear-two-roads. Bước thứ hai vẫn vậy. Vậy bước thứ ba phải mang về ít hơn, một khoản
$$ \qty{567.6}{} + \qty{168.7}{} = \qty{736.3}{kJ/mol}. $$

Hãy đặt nó dưới các anion khác: sulfate 500, carbonate 568, fluoride 604, hydroxide 668, oxide 736. Oxide mất nhiều nhất.
:::

Vậy khi carbonate thành oxide thì ion kim loại nhỏ được lợi nhiều nhất, và magnesium có lí do tốt nhất để làm việc ấy. Quy tắc của @mod:ear-size-match nói điều đó trong một câu, mà quy tắc ấy làm ra cho nước. Trong lửa nó cũng dùng được.

Còn một cách nói thứ hai, và nhiều sách dùng nó. @fig:ear-small-pulls vẽ một ion nhỏ ngồi sát ion carbonate và kéo electron của một nguyên tử oxygen về phía mình. Liên kết từ oxygen ấy đến carbon yếu đi. Ion barium có cùng điện tích, nhưng nó đứng xa hơn và kéo ít hơn.

::: figure fig:ear-small-pulls {fig=i1-06-small-cation-pulls width=1}
Một ion magnesium và một ion barium bên cạnh ion carbonate, kích thước đúng tỉ lệ. Phần electron lệch đi là hình phác chứ không phải đám mây đã đo.
:::

Cách nào đúng? Cả hai chỉ về cùng một hướng. Cách thứ nhất tính được từ các bảng, nên chúng ta dựa vào nó. Cách thứ hai cho bạn hình ảnh về việc một ion làm, và nó không có con số.

## Carbon dioxide hai lần {#sec:ear-cement}

Người ta làm xi măng từ đá vôi và đất sét trong lò, ở độ nóng đuổi hết carbon dioxide đi trước. Năm 2024 thế giới làm ra chừng 4000 triệu tấn xi măng [@usgscement2025]. Chia ra thì mỗi người trên Trái Đất có khoảng nửa tấn, năm nào cũng vậy.

::: example ex:ear-tonne-of-lime (Khí nằm trong đá)
Mỗi tấn vôi làm bao nhiêu carbon dioxide bay đi? Một mol $\ce{CaO}$ nặng 56,08 g, và một mol $\ce{CO2}$ nặng 44,01 g. Vậy
$$ \qty{1000}{kg} \times \frac{\qty{44.01}{}}{\qty{56.08}{}} = \qty{785}{kg}. $$
Khí này đi ra từ đá. Nó vẫn ra dù lò nóng nhờ mặt trời, và nhiên liệu còn cộng thêm vào.
:::

@fig:ear-cement có cả hai phần cho xi măng của thế giới. Xi măng thải đến 8 phần trăm lượng carbon dioxide do con người tạo ra. Một nửa đến từ đá, và 40 phần trăm đến từ nhiên liệu [@wikipediaconcreteimpact2026].

::: figure fig:ear-cement {fig=i1-06-cement-and-carbon width=1}
Carbon dioxide của ngành xi măng đến từ đâu, tính bằng phần trăm. Các phần đã làm tròn: [@wikipediaconcreteimpact2026].
:::

Lò tốt hơn và điện sạch có thể thu nhỏ phần thứ hai. Phần thứ nhất thì viết sẵn trong @eq:ear-burn. Muốn bớt nó, phải bắt lấy khí, hoặc dùng ít xi măng hơn, hoặc làm một chất kết dính chứa ít calcium lấy từ đá vôi hơn. Người ta đang thử cả ba cách.

## Hai bức tường trắng {#sec:ear-two-walls}

Vữa ngày xưa là vôi tôi trộn với cát và nước. Người thợ nề trát nó vào giữa các viên gạch, rồi không khí làm phần việc còn lại (@fig:ear-mortar). Carbon dioxide đi vào qua các lỗ nhỏ, và đá trở về theo @eq:ear-harden. Mỗi tấn vôi lấy lại đúng 785 kg khí của mình.

::: figure fig:ear-mortar {fig=i1-06-mortar-takes-it-back width=1}
Một mạch vữa vôi qua ba giai đoạn. Đá mọc từ ngoài vào trong, vì khí đến từ bên ngoài.
:::

Nó có hai chỗ yếu. Nó chậm, vì không khí phải len vào, và nó không cứng lại được ở dưới nước [@wikipedialimemortar2026]. Xi măng thì cứng lại nhờ nước và không phải đợi khí nào. Vì thế nó đã chiếm chỗ của vôi. Bê tông cũ cũng lấy lại một ít carbon dioxide, qua nhiều năm, và chỉ một phần của những gì đã mất.

Bức tường trắng thứ hai là thạch cao, và nó chơi một trò khác. @fig:ear-gypsum có ba góc nhìn về nó.

::: figure fig:ear-gypsum {fig=i1-06-three-views-gypsum width=1}
Thạch cao như bạn thấy, như các hạt của nó nằm, và như một công thức. Những tấm nước đứng giữa các lớp ion calcium và ion sulfate.
:::

Thạch cao là $\ce{CaSO4.2H2O}$. Nung nó ở khoảng 120 đến 180 °C thì nó mất ba phần tư lượng nước [@wikipediaplaster2026]. Như thế còn thấp hơn lửa lò vôi rất nhiều, vì không liên kết mạnh nào phải đứt. Khuấy bột ấy với nước thì tinh thể lấy nước trở lại:
$$ \ce{CaSO4.1/2H2O(s) + 3/2H2O(l) -> CaSO4.2H2O(s)}. $$
Công thức đầu nghĩa là cứ hai calcium sulfate thì có một nước. Các tinh thể mới mọc đan vào nhau, và sau chừng 45 phút thì khối bột nhão cứng lại. Lúc đi cũng như lúc về, sulfate vẫn nguyên vẹn. Vì thế không carbon dioxide nào bay đi, và cũng không cần đến nó.

::: figure fig:ear-check-order {fig=i1-06-check-order-of-carbonates width=0.9}
Dùng cho phần tự kiểm tra: bốn đường không tên, của carbonate của bốn kim loại.
:::

::: check chk:out-of-the-fire
1. Trong @fig:ear-check-order, đường nào thuộc về kim loại nào? Hãy nói vì sao bạn biết.
2. Một lò vôi nằm trong phòng kín, và quạt gió bị hỏng. Vì sao đá thôi nhả khí, dù nó vẫn nóng như trước?
3. Một nhà máy chỉ nung lò bằng năng lượng mặt trời và in lên bao "xi măng không có carbon dioxide". Bạn trả lời thế nào?
4. Lithium là ion nhỏ nhất của nhóm 1. Bạn nghĩ carbonate của nó rã ra sớm hơn hay muộn hơn carbonate của natri?
:::

Bạn đã theo calcium đi qua lửa và vào tường. Gà mái làm cùng việc ấy ở 40 °C mà không cần lò, và bạn cũng thế.
