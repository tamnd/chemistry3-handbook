---
title: Hai khoáng vật nóng chảy sớm
source: content/E4-geochemistry/04-melting/02-two-minerals-melt-early.md
source_hash: 295e5874
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hòn đá thật có bốn khoáng vật và một tá nguyên tố. Thế là quá nhiều cho tấm bản đồ đầu tiên. Vậy ta lấy hai khoáng vật không bao giờ ở chung một tinh thể, nghiền chúng, trộn chúng và nung chỗ bột. Đó là *diopside*, $\ce{CaMgSi2O6}$, thay mặt các pyroxene, và *anorthite*, $\ce{CaAl2Si2O8}$, thay mặt các plagioclase. Hai thứ cùng nhau làm ra một thứ gần với basalt.

## Hai đường gặp nhau {#sec:fdr-two-lines}

Diopside tinh khiết nóng chảy ở 1395 °C và anorthite tinh khiết ở 1557 °C [@robie1995]. Bây giờ hãy nghĩ đến một khối nóng chảy có cả hai, và thả vào đó một tinh thể diopside.

Trong khối nóng chảy, các mảnh của diopside bị các mảnh của anorthite pha loãng. Trong tinh thể không có gì bị pha loãng, vì anorthite không lọt vào được. Chất bị pha loãng có thế hoá học thấp hơn (@eq:mix-ideal-mu). Vậy khối nóng chảy đã thành chỗ tốt hơn cho diopside, và ở 1395 °C tinh thể tan đi. Bạn phải làm khối ấy nguội bớt thì tinh thể mới ở lại được. Đó cũng là lập luận cho nước đá trong nước muối, và nó cho cùng một công thức (@eq:osm-freezing-exact). Nếu khối nóng chảy là một hỗn hợp lí tưởng thì hoạt độ là phần mol $x$:

$$ \ln x = -\frac{\Delta H}{R}\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right) . $$ {#eq:fdr-ideal-liquidus}

Ở đây $\Delta H$ là nhiệt nóng chảy của khoáng vật, $T_\mathrm{m}$ là điểm nóng chảy của nó, còn $T$ là nhiệt độ mà ở đó tinh thể của nó đứng cạnh một khối nóng chảy chứa phần $x$ của nó. Cả hai nhiệt độ tính bằng kelvin.

Công thức đúng cho diopside, và nó đúng cho cả anorthite. Vậy có hai đường. Một đường đi xuống từ bên trái, một đường từ bên phải, và chúng gặp nhau ở đâu đó (@fig:fdr-lines).

::: figure fig:fdr-lines {fig=e4-04-two-lines-that-meet width=1}
Bản đồ nóng chảy của diopside và anorthite, tính bằng @eq:fdr-ideal-liquidus như một mô hình. Thành phần là phần trăm khối lượng của anorthite. Dấu chữ thập là điểm thấp nhất đã đo được.
:::

::: example ex:fdr-lowest-point (Điểm thấp nhất)
*Hai đường gặp nhau ở nhiệt độ nào?*

Diopside: 137,7 kJ/mol và 1668 K. Anorthite: 133,0 kJ/mol và 1830 K [@robie1995]. Ở điểm gặp nhau, cả hai loại tinh thể đứng cạnh cùng một khối nóng chảy. Vậy cả hai phần đều đúng cho nó, và cộng lại chúng phải bằng 1. Hãy thử 1600 K:

$$ x_\text{di} = \exp\left[-\frac{\qty{137700}{}}{\qty{8.314}{}}\left(\frac{1}{1600}-\frac{1}{1668}\right)\right] = \qty{0.656}{} , \qquad x_\text{an} = \qty{0.285}{} . $$

Tổng là 0,941, còn nhỏ quá. Ở 1620 K tổng là 1,067, lớn quá. Ở giữa, tại 1610 K, tổng bằng 1. Đó là *1337 °C*, và khối nóng chảy có 30 phần trăm anorthite theo mol, tức là 36 phần trăm theo khối lượng.

*Điều này có nghĩa gì?* Hỗn hợp bắt đầu nóng chảy ở 58 độ dưới điểm nóng chảy của diopside, và 220 độ dưới điểm nóng chảy của anorthite.

*Kiểm tra.* Bowen đo điểm này năm 1915. Ông tìm được 1270 °C và 42 phần trăm [@morey1964, page L140]. Vậy mô hình của ta có hình dạng đúng, và nó cao hơn 67 độ. Một khối silicate nóng chảy không phải là hỗn hợp lí tưởng. Hai chất giúp nhau nhiều hơn mức mà chỉ riêng chuyện pha loãng làm được.
:::

Hãy nhìn lời dự đoán của bạn. *Thấp hơn cả hai.* Ở nhiệt độ này, không thứ bột nào tự nóng chảy được một mình. Chỗ nào chúng chạm nhau, chúng cùng nóng chảy.

## Một điểm đầu và một điểm cuối {#sec:fdr-start-and-end}

Lấy một hòn đá có 20 phần trăm anorthite và nung nó chậm rãi. @fig:fdr-slices cho bạn bốn lát mỏng của nó.

::: figure fig:fdr-slices {fig=e4-04-thin-section-row width=1}
Bốn lát của một hòn đá có 20 phần trăm anorthite, vẽ như khi nhìn qua kính hiển vi. Dưới điểm đầu, tất cả là tinh thể. Ở điểm đầu, anorthite biến mất, và nó kéo theo nhiều diopside. Sau đó phần diopside còn lại nhỏ dần. Trên điểm cuối, tất cả là chất nóng chảy.
:::

Ở 1337 °C, chất nóng chảy đầu tiên xuất hiện ở những góc nơi hai khoáng vật gặp nhau. Thành phần của nó là thành phần của điểm thấp nhất, 36 phần trăm anorthite, và *điều đó chẳng liên quan gì đến thành phần của hòn đá*. Bây giờ nhiệt đi vào mà nhiệt độ đứng yên, như khi nước đá tan. Chỉ có lượng chất nóng chảy tăng lên, cho đến khi hết anorthite.

Sau đó nhiệt độ mới tăng tiếp được. Diopside tiếp tục tan và pha loãng khối nóng chảy, dọc theo đường bên trái. Ở 1366 °C, tinh thể cuối cùng biến mất, và khối nóng chảy có thành phần của hòn đá.

::: definition def:fdr-solidus-and-liquidus (Đường rắn và đường lỏng) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
**Đường rắn và đường lỏng** của một loại đá là điểm đầu và điểm cuối của sự nóng chảy. *Đường rắn* (solidus) là nhiệt độ mà ở đó chất nóng chảy đầu tiên xuất hiện khi nung đá. Dưới nó không có gì lỏng. *Đường lỏng* (liquidus) là nhiệt độ mà ở đó tinh thể cuối cùng nóng chảy. Trên nó không có gì rắn. Trên tấm bản đồ của nhiệt độ theo thành phần, cả hai là những đường. Một chất tinh khiết chỉ có một điểm nóng chảy, và ở đó hai thứ trùng nhau.
:::

Trên bản đồ của ta, đường rắn nằm ngang: *mọi* hòn đá làm từ hai khoáng vật này đều bắt đầu ở 1337 °C, dù thành phần thế nào. Đường lỏng là cặp đường đi xuống. Sự nóng chảy kết thúc ở 1366 °C với hòn đá có 20 phần trăm anorthite, và ở 1436 °C với hòn đá có 60.

Vậy câu hỏi "Hòn đá này nóng chảy ở nhiệt độ nào?" không có câu trả lời. Nó có một điểm đầu và một điểm cuối.

## Đòn bẩy {#sec:fdr-lever}

Giữa điểm đầu và điểm cuối có cả chất nóng chảy *lẫn* tinh thể. Mỗi thứ bao nhiêu? Bạn không cần vật lí mới cho câu này. Bạn chỉ cần đếm.

Gọi $w$ là phần khối lượng của anorthite. Hòn đá có $w_\text{đá}$, chất nóng chảy có $w_\text{nóng chảy}$, tinh thể có $w_\text{tinh thể}$, và $F$ là phần của hòn đá đang ở thể lỏng. Anorthite của hòn đá phải ở đâu đó, trong chất nóng chảy hoặc trong tinh thể:

$$ w_\text{đá} = F\,w_\text{nóng chảy} + (1-F)\,w_\text{tinh thể} , \qquad\text{vậy}\qquad F = \frac{w_\text{đá}-w_\text{tinh thể}}{w_\text{nóng chảy}-w_\text{tinh thể}} . $$ {#eq:fdr-lever}

Trên bản đồ, đó là một đường nằm ngang ở nhiệt độ của bạn. Nó đi từ tinh thể đến chất nóng chảy, và hòn đá là điểm tựa ở giữa. *Phần nóng chảy là cánh tay ở phía tinh thể, chia cho cả chiều dài.* Đó là đòn bẩy của nước muối (@eq:osm-lever), và ở đó nước đá là tinh thể, thứ không chứa muối.

::: example ex:fdr-lever (Một nửa nóng chảy trong một bước)
*Bao nhiêu phần của hòn đá có 20 phần trăm anorthite là lỏng khi tinh thể anorthite cuối cùng biến mất, ở 1337 °C?*

Những tinh thể còn lại là diopside tinh khiết, vậy $w_\text{tinh thể} = 0$. Chất nóng chảy có 35,8 phần trăm:

$$ F = \frac{20 - 0}{\qty{35.8}{} - 0} = \qty{0.56}{} . $$

Hơn một nửa hòn đá này nóng chảy ở cùng một nhiệt độ. Nửa kia cần thêm 29 độ nữa.

*Kiểm tra.* 100 g đá có 20 g anorthite. Chất nóng chảy nặng 56 g, và 35,8 phần trăm của nó là 20 g. Toàn bộ anorthite nằm trong chất nóng chảy, đúng như phải thế.
:::

@fig:fdr-lever-moves cho bạn làm việc ấy ở nhiệt độ nào tuỳ ý, và @fig:fdr-numbers có sẵn năm nhiệt độ.

::: figure fig:fdr-lever-moves {fig=e4-04-lever-on-a-line width=1 interactive=lever-on-a-line}
Đòn bẩy ở 1350 °C cho hòn đá có 20 phần trăm anorthite. Trên web, bạn kéo nhiệt độ và chọn hòn đá, rồi nhìn hai cánh tay, phần nóng chảy và thành phần của nó thay đổi.
:::

::: figure fig:fdr-numbers {fig=e4-04-melt-by-numbers width=1}
Một hòn đá ở năm nhiệt độ, tính bằng mô hình. Đá nóng chảy càng nhiều thì chất nóng chảy càng nghèo anorthite.
:::

Hãy đọc bảng hai lần. Lần đầu, đi xuống theo cột $F$: hòn đá nóng chảy mỗi lúc một nhiều. Lần thứ hai, đi xuống theo cột thành phần: từ 36 phần trăm nó giảm còn 20. *Một hòn đá có thể cho nhiều chất nóng chảy khác nhau.* Bạn được chất nào là tuỳ bạn dừng lúc nào.

## Hai hòn đá, một giọt đầu tiên {#sec:fdr-same-first-melt}

Lấy hòn đá thứ hai, có 70 phần trăm anorthite. Nó cũng bắt đầu ở 1337 °C, và chất nóng chảy đầu tiên của nó cũng có 36 phần trăm anorthite. Nhìn giọt đầu tiên, bạn không thể phân biệt hai hòn đá. Chúng khác nhau ở chỗ cho ra bao nhiêu chất nóng chảy ấy: 56 phần trăm ở hòn này, 47 ở hòn kia. Và những tinh thể ở lại là diopside ở hòn này, anorthite ở hòn kia.

Hãy giữ điều này cho lớp manti. Điểm thấp nhất định thành phần của chất nóng chảy đầu tiên, và nó không hỏi mỗi khoáng vật có *bao nhiêu*. Nó chỉ hỏi có *những* khoáng vật nào. Vậy hai nơi trong lớp manti có lượng olivine khác nhau vẫn có thể cho gần như cùng một thứ basalt.

::: check chk:fdr-use-the-lever
@fig:fdr-check-lever có cùng tấm bản đồ và một hòn đá mới, 60 phần trăm anorthite, ở 1400 °C.

1. Bên cạnh chất nóng chảy có những tinh thể nào?
2. Đọc thành phần của chất nóng chảy, rồi tính phần nóng chảy.
3. Hòn đá được làm nguội xuống 1300 °C. Bây giờ ở đó có gì?
4. Khi bạn nung nó, tinh thể cuối cùng biến mất ở nhiệt độ nào, và điểm đầu ở đâu?

::: figure fig:fdr-check-lever {fig=e4-04-check-use-the-lever width=1}
Tấm bản đồ với hòn đá mới, cho phần tự kiểm tra.
:::
:::

Trên bản đồ này, chất nóng chảy đầu tiên có một thành phần, thành phần của một điểm duy nhất. *Nhưng plagioclase của một hòn đá thật tự nó đã là hỗn hợp, và olivine cũng vậy. Khi ấy giọt đầu tiên là gì?*
