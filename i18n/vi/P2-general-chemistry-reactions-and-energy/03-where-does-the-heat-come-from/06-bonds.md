---
title: Xuống đến các nguyên tử
source: content/P2-general-chemistry-reactions-and-energy/03-where-does-the-heat-come-from/06-bonds.md
source_hash: c08261c3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bảng số liệu nói được rằng ngọn lửa methane cho 890 kJ mỗi mol. Nó không nói được vì sao. Muốn biết vì sao, bạn phải nhìn xem trước ngọn lửa những gì đang giữ nhau, và sau ngọn lửa những gì đang giữ nhau.

Tập P1 đã làm việc này cho một ngọn lửa ở @sec:breaking-costs-making-pays: phá liên kết thì phải trả năng lượng, tạo liên kết thì được trả lại. Ở đây ta làm ba việc với quy tắc ấy. Ta rút nó ra từ định luật Hess, để nó đúng cho mọi phản ứng. Ta dùng nó để tìm xem trong một đám cháy, chất nào là chất đặc biệt. Rồi ta trở lại với hai cái túi trong túi đồ thể thao, nơi chẳng có phân tử nào vỡ ra cả.

Hãy bắt đầu với một chất khí có sổ sách đơn giản nhất. Hai phân tử hydrogen và một phân tử oxygen biến thành hai phân tử nước. @fig:hea-make-and-break đi từ trái sang phải, qua các nguyên tử rời.

::: figure fig:hea-make-and-break {fig=p2-03-make-and-break-particles width=1}
Hydrogen cháy, trên giấy, trong hai bước. Ba phân tử bị tháo thành sáu nguyên tử, rồi sáu nguyên tử nối lại theo cách mới. Các con số là cho \ce{2H2 + O2 -> 2H2O}, mọi chất đều là khí ở 25 °C, từ [@wagman1968]. Phần ở giữa chỉ có trên giấy. Ngọn lửa không đi qua đó.
:::

Đường đi lên tốn $2 \times 435{,}94$ kJ cho hydrogen và 498,34 kJ cho oxygen, tổng cộng 1370,22 kJ. Đường đi xuống trả lại 926,93 kJ cho mỗi mol nước, tức là 1853,86 kJ. Các liên kết mới trả lại nhiều hơn phần mà các liên kết cũ đòi, và chênh lệch là 483,64 kJ. Đó là phần thoát ra thành nhiệt.

Hãy so với bảng ở mục trước. Bảng cho $-241{,}82$ kJ/mol với hơi nước, và hai lần số ấy là $-483{,}64$. Hai con đường khớp nhau đến chữ số cuối cùng. Chúng buộc phải khớp, và bước tiếp theo cho thấy vì sao.

## Một trạm khác {#sec:hea-atoms-as-station}

Ở @sec:formation, mọi con đường đều đi qua các đơn chất. Ta đặt các đơn chất ở số không vì như thế cho tiện. Định luật Hess không đòi điều đó. Trạm nào cũng được, miễn là từ cả hai phía bạn đều đến được đó. Các nguyên tử riêng lẻ là một trạm như vậy.

Bạn không mua được một chai nguyên tử carbon, nhưng độ cao của chúng thì đã biết. Bảng cho $+716{,}68$ kJ/mol với $\ce{C(g)}$, $+217{,}97$ với $\ce{H(g)}$ và $+249{,}17$ với $\ce{O(g)}$. Tất cả đều nằm trên số không, vì muốn lấy từng nguyên tử ra khỏi graphite và ra khỏi các phân tử $\ce{H2}$ và $\ce{O2}$ thì bạn phải trả. Hai lần 217,97 là 435,94, và đó là giá của liên kết trong $\ce{H2}$.

Bây giờ hãy đặt cho mỗi chất J một cái giá: enthalpy bạn cần để tháo một mol của nó thành từng nguyên tử ở thể khí. Nó gọi là [enthalpy nguyên tử hoá]{.idx}, $\Delta_\mathrm{at}H^\circ_\mathrm{J}$. Nó đi lên từ chất ấy đến các nguyên tử của nó, nên nó bằng độ cao của các nguyên tử trừ đi độ cao của chất ấy:
$$ \Delta_\mathrm{at}H^\circ_\mathrm{J} = \sum_\mathrm{E} a_{\mathrm{EJ}}\,\Delta_\mathrm{f}H^\circ_\mathrm{E(g)} - \Delta_\mathrm{f}H^\circ_\mathrm{J}. $$ {#eq:hea-atomization}
Ở đây $a_{\mathrm{EJ}}$ là số nguyên tử của nguyên tố E trong một hạt J, như ở @sec:balancing-is-linear.

::: derivation der:hea-atoms-route (Liên kết cũ thì tốn, liên kết mới thì trả)
Giải @eq:hea-atomization để tìm $\Delta_\mathrm{f}H^\circ_\mathrm{J}$ rồi thay vào @eq:hea-formation, tức là tổng lấy từ bảng:
$$ \Delta H^\circ = \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J} = \sum_\mathrm{J} \nu_\mathrm{J} \sum_\mathrm{E} a_{\mathrm{EJ}}\,\Delta_\mathrm{f}H^\circ_\mathrm{E(g)} - \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{at}H^\circ_\mathrm{J}. $$
Hãy nhìn tổng kép, và cộng theo các chất trước. Với nguyên tố E, ta được $\Delta_\mathrm{f}H^\circ_\mathrm{E(g)}$ nhân với $\sum_\mathrm{J} a_{\mathrm{EJ}}\,\nu_\mathrm{J}$. Trong một phương trình đã cân bằng, tổng thứ hai này bằng không, theo @eq:eqp-kernel, vì nguyên tử nào đi vào thì cũng đi ra. Vậy độ cao của các nguyên tử bị triệt tiêu, dù chúng là bao nhiêu:
$$ \Delta H^\circ = -\sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{at}H^\circ_\mathrm{J}. $$ {#eq:hea-atoms-route}
Hệ số tỉ lượng của các chất phản ứng là số âm. Với dấu trừ ở phía trước, chúng được tính là khoản phải trả, còn các sản phẩm là khoản được trả lại:
$$ \Delta H^\circ = \text{(giá của mọi chất phản ứng)} - \text{(giá của mọi sản phẩm)}. $$
Không có gì trong những dòng này là riêng cho ngọn lửa, hay riêng cho chất khí.
:::

::: lean der:hea-atoms-route
**Máy tính đã kiểm tra điều này.** Lean lấy một phương trình cân bằng bất kì, với bao nhiêu chất và bao nhiêu nguyên tố cũng được, và kiểm tra rằng độ cao của các nguyên tử bị triệt tiêu. Vậy @eq:hea-atoms-route không cần giá trị nào của nguyên tử tự do. Lean coi như đã cho trước rằng enthalpy của một phản ứng là tổng lấy từ bảng, và đó chính là định luật Hess. Không chứng minh nào cho ta được định luật ấy. Các phép đo đã cho.
:::

Trong tất cả những điều này, các liên kết nằm ở đâu? Trong một chất khí, các phân tử ở xa nhau. Khi đó, thứ duy nhất giữ một nguyên tử của chất ấy là các liên kết trong chính phân tử của nó, và giá của chất là giá của các liên kết. Trong một chất lỏng hay một tinh thể, các hạt bên cạnh cũng giữ nữa, và @eq:hea-atomization đã tính cả phần ấy vào.

::: example ex:hea-bonds (Ngọn lửa methane, đi qua các nguyên tử)
Methane cháy thành carbon dioxide và hơi nước: \ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(g)}. Các liên kết cũ tốn bao nhiêu, và các liên kết mới trả lại bao nhiêu?

Methane có một C, bốn H và nằm ở $-74{,}81$, nên giá của nó là
$$ \qty{716.68}{kJ/mol} + 4 \times \qty{217.97}{kJ/mol} + \qty{74.81}{kJ/mol} = \qty{1663.37}{kJ/mol}. $$
Hai mol oxygen tốn $2 \times 498{,}34 = 996{,}68$ kJ. Cũng tính như thế, \ce{CO2} có giá 1608,53 kJ/mol và hơi nước 926,93 kJ/mol. Phương trình cho biết mỗi thứ cần bao nhiêu:
$$ \Delta H^\circ = \qty{1663.37}{kJ/mol} + \qty{996.68}{kJ/mol} - \qty{1608.53}{kJ/mol} - 2 \times \qty{926.93}{kJ/mol} = \qty{-802.34}{kJ/mol}. $$
Tổng qua các đơn chất cho $-393{,}51 - 2 \times 241{,}82 + 74{,}81 = -802{,}34$. Vẫn là con số ấy.
:::

Lên 2660,05 và xuống 3462,39: nhiệt của ngọn lửa là phần còn lại giữa hai con số lớn gấp ba và gấp bốn lần nó. @fig:hea-atoms-route vẽ chúng đúng tỉ lệ. (Trong tập P1, các chữ số cuối khác đi một chút, vì ở đó giá trị của các nguyên tử lấy từ một bảng mới hơn.) Vậy tại sao @sec:formation lại được 890 cho cùng ngọn lửa ấy? Ở đó nước ở thể lỏng. Khi các phân tử của hơi nước tụ lại thành chất lỏng, chúng giữ lấy nhau, và việc đó trả lại thêm 44,01 kJ cho mỗi mol nước.

::: figure fig:hea-atoms-route {fig=p2-03-atoms-route-methane width=1 interactive=atoms-route-methane}
Methane cháy, đi qua các nguyên tử, đúng tỉ lệ. Bên trái là giá của các liên kết cũ, bên phải là phần các liên kết mới trả lại. Mọi chất đều là khí ở 25 °C [@wagman1968]. Trên trang web, bạn chọn một trong sáu chất khí cháy được và đi qua sổ sách từng bước một.
:::

## Liên kết nào là liên kết rẻ? {#sec:hea-cheap-bond}

Người nấu bếp sẽ nói rằng khí ga là nhiên liệu, vậy năng lượng nằm trong khí ga. Sổ sách của ta thử được điều này. Hãy đếm những cặp electron giữ các nguyên tử với nhau. Một liên kết đơn có một cặp, một liên kết đôi có hai cặp.

Trước ngọn lửa có bốn cặp trong methane và hai cặp trong mỗi phân tử oxygen, tổng cộng tám. Sau ngọn lửa có bốn cặp trong \ce{CO2} và hai cặp trong mỗi phân tử nước, lại là tám. Vậy một mol ngọn lửa đổi tám mol cặp electron lấy tám mol cặp khác. Mỗi cặp giá bao nhiêu? @fig:hea-price-per-pair vẽ bốn phân tử và ghi giá bên dưới mỗi phân tử.

::: figure fig:hea-price-per-pair {fig=p2-03-methane-3d width=1 interactive=methane-3d}
Bốn phân tử của ngọn lửa. Các thanh cho biết giá của mỗi cặp electron, theo kJ/mol: giá của chất chia cho số cặp electron dùng chung của nó, từ [@wagman1968]. Hình dạng của các phân tử là hình dạng đo được, lấy từ các bảng của NIST [@cccbdb2022; @nistoxygen2026]. Các quả cầu được vẽ nhỏ hơn thật, để bạn thấy được các liên kết.
:::

Một cặp trong liên kết C-H giá 415,8 kJ/mol. Mức ấy gần bằng một cặp trong các sản phẩm, nơi trung bình của cả tám cặp là 432,8. Cặp trong \ce{O2} chỉ giá 249,2. Nó là kẻ lạc loài.

Hãy chia nhiệt ra theo cách này. Bốn cặp của oxygen mỗi cặp được lợi $432{,}80 - 249{,}17 = 183{,}63$ kJ, tổng cộng 734,5 kJ. Bốn cặp của methane mỗi cặp được lợi $432{,}80 - 415{,}84 = 16{,}96$ kJ, tổng cộng 67,8 kJ. Gộp lại đó là 802,3 kJ của ngọn lửa, và hơn chín phần mười trong số ấy thuộc về những cặp rẻ của oxygen. (Chia thế nào là do ta chọn. Ở đây ta so mỗi cặp cũ với trung bình của các cặp mới.)

Nếu đúng như vậy, thì nhiệt của một đám cháy phải đi theo lượng oxygen mà nó dùng, còn đó là loại nhiên liệu gì thì không quan trọng mấy. Có thể thử điều này bằng bảng số liệu. @fig:hea-heat-per-oxygen đặt mười nhiên liệu lên cùng một đồ thị.

::: figure fig:hea-heat-per-oxygen {fig=p2-03-heat-per-oxygen width=0.85}
Nhiệt của sự cháy theo lượng oxygen đã dùng, cả hai đều tính cho một mol nhiên liệu, với nước ở thể hơi. Tính từ [@wagman1968]. Đường thẳng có độ dốc 418 kJ cho mỗi mol oxygen, một quy tắc cho các chất hữu cơ [@schmidtrohr2020]. Nó không được khớp với các điểm này. Các điểm tô đặc là sáu hợp chất carbon thông thường nói trong bài.
:::

Sáu trong số các nhiên liệu là hợp chất carbon thông thường: methane, ethane (etan), ethene (etilen), methanol, ethanol và ethanoic acid. Chúng cho từ 393 đến 441 kJ với mỗi mol \ce{O2}, dù nhiệt tính cho một mol nhiên liệu trải từ 638 đến 1428 kJ. Graphite nằm ở 394. Một nhà hoá học tính điều này từ các năng lượng liên kết và được $418 \pm 12$ kJ cho mỗi mol \ce{O2} khi đốt các phân tử hữu cơ. Nhan đề bài báo của ông nói rằng oxygen mới là phân tử giàu năng lượng [@schmidtrohr2020].

Ba điểm nằm hẳn phía trên đường thẳng, và các liên kết cho biết vì sao. Ethyne có một liên kết ba, và ba cặp trong đó chỉ giá 270 kJ/mol mỗi cặp, nên nhiên liệu này tự mang theo những cặp rẻ của mình. Carbon monoxide cũng có một liên kết ba, với 359 kJ/mol cho mỗi cặp. Hydrogen thì khác. Cặp của nó không rẻ, nhưng mọi cặp mà nó nhận được đều nằm trong liên kết O-H, và đó là loại trả lại nhiều nhất.

Vậy "nhiên liệu giàu năng lượng" là một cách nói dễ dãi. Nhiệt thuộc về cả đôi, nhiên liệu cùng với oxygen. Oxygen ở khắp quanh ta và không mất tiền mua, nên ta quên nó.

## Hai cái túi không có liên kết nào để phá {#sec:hea-packs-again}

Giờ đến câu hỏi đã mở đầu chương này. Túi nóng cho 81,35 kJ với mỗi mol calcium chloride tan ra. Ở đó liên kết nào đã bị phá, liên kết nào đã hình thành?

Không phân tử nào thay đổi. Tinh thể là một khối ion, và trong dung dịch vẫn là những ion ấy. Nhưng quy tắc của mục này không cần đến chữ "liên kết". Nó chỉ cần một điều: những thứ hút nhau thì khi tách ra phải tốn năng lượng, và khi lại gần nhau thì trả năng lượng lại. Trong tinh thể, các ion trái dấu giữ lấy nhau. Trong nước, mỗi ion được giữ bởi các phân tử nước quay một đầu về phía nó (@sec:sol-salt-comes-apart). Vậy lại có hai khoản: phải trả cho tinh thể, và được nhận từ sự níu giữ của nước.

Bạn có thể thấy riêng sự níu giữ của nước, không bị tinh thể che mất. Có những muối nhận được nước vào trong tinh thể. Muối Epsom ở hiệu thuốc là $\ce{MgSO4.7H2O}$, với bảy phân tử nước xây sẵn vào trong cho mỗi ion magnesium. Khi bị nung nóng, muối mất phần nước ấy, và còn lại một thứ bột khô, magnesium sulfate (magie sunfat) $\ce{MgSO4}$. Bảng có cả hai, và @fig:hea-dry-and-wet cho thấy mỗi thứ làm gì khi gặp nước.

::: figure fig:hea-dry-and-wet {fig=p2-03-dry-and-wet width=1}
Ba muối, mỗi muối ở ba dạng: khô, tinh thể có nước bên trong, và tan trong nhiều nước. Muối khô cùng với phần nước của nó đứng ở số không. Trên đường thành dung dịch, muối khô đi xuống, còn tinh thể có nước đi lên. Tính từ [@wagman1968].
:::

Magnesium sulfate khô cho 91,22 kJ với mỗi mol tan ra. Muối Epsom lấy vào 11,78 kJ. Dung dịch cuối cùng thì như nhau, với cùng những ion ấy. Chỗ khác nhau là nước đã ở đâu. Trong muối Epsom, các ion đã giữ sẵn nước, nên khoản ấy đã được nhận từ trước, khi tinh thể lớn lên. Với muối khô thì khoản ấy còn ở phía trước.

::: example ex:hea-dry-salt (Mười gam muối khô)
Bạn cho \qty{10.0}{g} magnesium sulfate khô, \qty{120.36}{g/mol}, vào nước, tổng cộng \qty{100}{g}. Nếu không mất chút nhiệt nào thì nó ấm lên bao nhiêu?

Lượng chất là $n = \qty{10.0}{g} / \qty{120.36}{g/mol} = \qty{0.0831}{mol}$. Nó cho
$$ \qty{0.0831}{mol} \times \qty{91.22}{kJ/mol} = \qty{7.58}{kJ}. $$
Với \qty{4.18}{J/(g K)}, như của nước, nhiệt độ tăng
$$ \frac{\qty{7580}{J}}{\qty{100}{g} \times \qty{4.18}{J/(g K)}} = \qty{18.1}{K}. $$
Con số này gần bằng túi nóng ở đầu chương. Với mười gam muối Epsom, cũng phép tính ấy cho một mức giảm 1,1 K. (Bảng tính cho nhiều nước hơn ở đây rất nhiều, nên hãy coi cả hai chỉ là ước lượng.)
:::

Trở lại với cuộc bỏ phiếu. Câu trả lời thứ nhất nói rằng muối khô có sẵn nhiệt bên trong. Nhưng sờ vào thì nó cũng như căn phòng, giống hệt muối Epsom. Câu thứ hai đổ cho cú bóp, nhưng tay bạn chỉ sinh một chút công lên đường hàn, thế thôi. Câu thứ ba đúng. Các ion của muối khô và nước khi ấy chưa gặp nhau. Chúng hút nhau, và trước khi gặp, chúng có năng lượng nhờ vị trí của mình, như một hòn đá nằm trên kệ. Khi chúng đến với nhau, năng lượng ấy biến thành chuyển động của tất cả các hạt, và cái túi ấm lên.

Còn túi lạnh? Ở đó các ion giữ nhau chắc, và nước níu chúng không đủ để bù lại cái giá của việc tách chúng ra. 25,69 kJ/mol còn thiếu lấy từ chuyển động của các hạt. Nhiệt không biến mất. Nó đã dùng để tách các ion ra.

## Một liên kết mà người ta bảo là chứa năng lượng {#sec:hea-atp}

Trong tế bào của bạn có một phân tử cũng cần được xét cẩn thận như thế. ATP có ba nhóm phosphate xếp thành hàng. Khi nước tách nhóm cuối cùng ra, nhiệt thoát ra: $-20{,}5 \pm 0{,}4$ kJ/mol ở 25 °C cho phản ứng
$$ \mathrm{ATP^{4-}(aq) + H_2O(l) \rightarrow ADP^{3-}(aq) + HPO_4^{2-}(aq) + H^+(aq)}. $$
Con số này đo được nhờ một enzyme, trong một nhiệt lượng kế nhạy [@gajewski1986]. Bạn có thể gặp cụm từ "liên kết giàu năng lượng", dùng để gọi liên kết bị phá ở đây. Nghe như thể 20,5 kJ kia đã nằm sẵn trong nó.

Hãy đi qua sổ sách. Một liên kết giữa phosphorus và oxygen bị phá, và việc đó tốn năng lượng. Oxygen của nước tạo một liên kết mới với chính nguyên tử phosphorus ấy, và việc đó trả năng lượng lại. Các nguyên tử hydrogen của nước cũng chuyển sang liên kết với nguyên tử khác, và nước quanh các ion xếp lại chỗ. @fig:hea-atp cho thấy điều gì đo được và điều gì không.

::: figure fig:hea-atp {fig=p2-03-atp-note width=0.8}
Nước cắt ATP. Chỉ có bậc nhỏ giữa hai mức nét liền là đo được [@gajewski1986], và nó được vẽ đúng tỉ lệ. Độ cao của mức nét đứt thì ở đây không biết, nên hai mũi tên dài bị ngắt.
:::

Cả bước đi xuống ấy nhỏ, chưa bằng một phần hai mươi cái giá của một liên kết C-H. Cũng như với ngọn lửa, nó là hiệu giữa những gì bị phá và những gì được tạo ra. Không liên kết nào cho năng lượng khi bị phá. Nhiệt cũng không phải là lí do khiến tế bào dùng được ATP, vì trong một cơ thể có cùng một nhiệt độ ở mọi nơi, nhiệt không sinh công được. Chương 4 có con số quyết định chuyện ấy.

::: check chk:bonds
1. Chlorine và hydrogen tạo thành hydrogen chloride (hiđro clorua): $\ce{H2(g) + Cl2(g) -> 2HCl(g)}$. Bảng cho $+121{,}68$ kJ/mol với $\ce{Cl(g)}$ và $-92{,}31$ với $\ce{HCl(g)}$. Hãy tìm giá của mỗi liên kết, rồi tìm $\Delta H^\circ$ qua các nguyên tử.
2. Một người bạn nói: "Các liên kết trong \ce{CO2} bền, nên trong \ce{CO2} có nhiều năng lượng." Các liên kết bền nói gì về chỗ của nó trên thang?
3. Dùng quy tắc 418 kJ cho mỗi mol \ce{O2}. Hãy ước lượng nhiệt khi đốt một mol octane lỏng, $\ce{C8H18}$, với nước ở thể hơi. Rồi tính với $\Delta_\mathrm{f}H^\circ = -250{,}0$ kJ/mol của octane. Quy tắc lệch bao nhiêu?
4. Soda giặt là $\ce{Na2CO3.10H2O}$. Hãy xem @fig:hea-dry-and-wet: một nắm soda giặt làm nước trong xô ấm lên hay lạnh đi? Còn soda khô, $\ce{Na2CO3}$, thì sao?
5. Tổng kép trong @der:hea-atoms-route chỉ bằng không với một phương trình đã cân bằng. Nếu bỏ sót một trong hai phân tử nước của ngọn lửa thì hỏng ở đâu?
:::

Có một điều trong mục này đáng làm bạn băn khoăn. Nếu mọi thứ đều chạy về nơi chúng được giữ chặt nhất, thì túi lạnh không thể hoạt động. Muối của nó tự tan, không ai phải bắt, và nó đi lên dốc. Vậy năng lượng không phải là thứ duy nhất quyết định điều gì xảy ra. Chương 4 đi tìm phần còn lại của câu trả lời, và @sec:why-cold-pack trở lại với cái túi này.
