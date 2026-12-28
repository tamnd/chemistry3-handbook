---
title: Ba cách không cần lửa
source: content/E4-geochemistry/04-melting/04-three-ways-without-a-fire.md
source_hash: 14929e14
translator: agent:vi-2026-12
reviewed_by: ""
---

Muốn làm tan nước đá, bạn làm nó ấm lên. Với đá, phần lớn chúng ta cũng nghĩ như vậy: đâu đó bên dưới phải có một ngọn lửa. Nhưng lớp manti dưới một sống núi giữa đại dương không nhận nhiệt từ đâu cả. Trên đường đi lên, nó thậm chí còn nguội đi một chút. Và ở đó nó nóng chảy. Làm sao được?

## Áp suất giữ nó ở thể rắn {#sec:fdr-pressure}

Một khoáng vật ở dạng nóng chảy cần nhiều chỗ hơn ở dạng tinh thể. Vậy áp suất giúp tinh thể, và điểm nóng chảy tăng theo độ sâu. Nó tăng dốc đến mức nào? Bạn đã biết công thức của Clapeyron (@eq:ice-clapeyron).

::: example ex:fdr-diopside-swells (Diopside nở ra bao nhiêu khi nóng chảy?)
*Điểm nóng chảy của diopside tăng 13 °C cho mỗi 1000 bar [@morey1964]. Thể tích của nó tăng bao nhiêu khi nóng chảy?*

Công thức của Clapeyron cho $\Delta V = \Delta H \cdot (\mathrm{d}T/\mathrm{d}p)/T$. Độ dốc là $13/10^8 = \qty{1.3e-7}{K/Pa}$:

$$ \Delta V = \frac{\qty{137700}{J/mol} \times \qty{1.3e-7}{K/Pa}}{\qty{1668}{K}} = \qty{1.07e-5}{m^3/mol} . $$

Đó là 10,7 cm³ cho mỗi mol. Tinh thể nguội có 66,1 cm³ [@robie1995], vậy nó nở thêm khoảng 16 phần trăm.

*Điều này có nghĩa gì?* Chất nóng chảy có khối lượng riêng nhỏ hơn tinh thể. Vậy nó dâng lên giữa các hạt, như dầu nổi lên trong nước.

*Kiểm tra.* Nước đá làm ngược lại. Nó co lại khi tan, và đường của nó đi xuống (@sec:ice-which-way). Trong một lớp manti bằng nước đá, phần sâu sẽ nóng chảy trước.
:::

Cả lớp manti cũng có một điểm đầu của sự nóng chảy, và điểm ấy cũng tăng. Hirschmann gom nhiều thí nghiệm với đá manti khô lại và tìm được, với áp suất $p$ tính bằng GPa,

$$ t_\text{đầu} = \qty{1120.7}{} + \qty{132.9}{}\,p - \qty{5.10}{}\,p^2 \quad\text{tính bằng °C} . $$ {#eq:fdr-start-of-the-mantle}

Nó đúng đến 10 GPa, và các số đo tản ra khá nhiều quanh nó [@hirschmann2000]. Một độ sâu trước hết là một áp suất: với 3300 kg/m³ cho lớp đá bên trên, 31 km làm ra 1 GPa. Vậy đá manti bắt đầu nóng chảy ở 1121 °C trên mặt đất, ở 1322 °C tại độ sâu 50 km và ở 1497 °C tại 100 km.

## Chỉ cần đi lên {#sec:fdr-rising}

Bây giờ cho một khối manti đi lên. Nó lớn đến mức dọc đường không có nhiệt nào vào hay ra. Khi áp suất giảm, nó nở ra một chút và nguội đi một chút, khoảng nửa độ cho mỗi kilômét [@wikipediageothermal2026]. Nhưng điểm đầu của sự nóng chảy giảm nhanh hơn nhiều, ba đến bốn độ cho mỗi kilômét. @fig:fdr-pressure cho thấy cuộc đua ấy.

::: figure fig:fdr-pressure {fig=e4-04-pressure-holds-it-solid width=1 interactive=pressure-holds-it-solid}
Điểm đầu của sự nóng chảy của một loại đá manti khô theo độ sâu, và đường đi của một khối đá đang dâng lên. Chỗ hai đường cắt nhau, sự nóng chảy bắt đầu. Khối đá ta chọn sẽ lên tới nơi ở 1350 °C nếu nó không nóng chảy. Trên web, bạn chọn nó nóng bao nhiêu.
:::

Hãy đi theo khối đá 1350 °C. Ở 100 km nó có 1400 °C, và nó cần 1497 mới nóng chảy. Nó là chất rắn, còn cách những một trăm độ. Ở 67 km nó có 1383 °C, *và đường kia cũng vậy*. Màng nóng chảy đầu tiên xuất hiện. Từ đây trở đi, mỗi kilômét nó lại nóng chảy thêm. Không ai đun nóng nó. Áp suất từng giữ nó ở thể rắn đã không còn.

::: definition def:fdr-decompression-melting (Nóng chảy do giảm áp) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
Trong sự **nóng chảy do giảm áp**, một khối đá nóng bị nóng chảy vì áp suất lên nó giảm, và cùng với áp suất, điểm đầu của sự nóng chảy cũng giảm. Không có nhiệt nào được đưa thêm vào.
:::

*Vậy nhiệt để nóng chảy lấy từ đâu?* Từ chính khối đá. Sự nóng chảy cần nhiệt, và khối đá nguội đi vì thế. Với 7 phần trăm chất nóng chảy, nó nguội khoảng 37 độ, như bạn sẽ tính ở @exr:fdr-heat-for-seven. Vì vậy một khối đá đang dâng lên chỉ nóng chảy một ít. Nó trả tiền cho từng giọt bằng hơi ấm của chính mình.

## Lớp vỏ dày bao nhiêu? {#sec:fdr-column}

::: example ex:fdr-a-crust-from-a-column (Một lớp vỏ từ một cột đá)
*Lớp vỏ dưới các đại dương dày từ 5 đến 10 km [@wikipediaearthstructure2026]. Hãy lấy 7 km. Bao nhiêu manti đã phải góp phần nóng chảy cho nó, nếu 7 phần trăm của manti hoá lỏng?*

Hãy nghĩ đến một cột manti. Toàn bộ chất nóng chảy của nó đi lên và nằm trên cùng. Nếu bỏ qua thay đổi nhỏ của khối lượng riêng,

$$ \text{cột} = \frac{\text{lớp vỏ}}{F} = \frac{\qty{7}{km}}{\qty{0.07}{}} = \qty{100}{km} . $$

*Điều này có nghĩa gì?* Chất nóng chảy của một trăm kilômét làm ra bảy kilômét. Dưới một sống núi giữa đại dương, đá bị rút chất nóng chảy đến độ sâu một trăm kilômét.

*Kiểm tra.* Khối đá trong @fig:fdr-pressure bắt đầu nóng chảy ở 67 km, còn một khối nóng hơn, 1450 °C, ở 101 km. Vậy một cột cao như thế là có thể, nhưng sự nóng chảy không thể như nhau ở mọi chỗ trong cột. Gần đáy, nó chỉ mới bắt đầu, còn gần đỉnh nó đã đi được xa. Con số 7 phần trăm là một giá trị trung bình. Nó từ đâu ra, hai nguyên tố tính bằng ppm sẽ kể cho bạn ở Chương 5.
:::

## Nước, chiếc chìa khoá {#sec:fdr-water}

Quanh Thái Bình Dương có những dãy núi lửa dài, và bên dưới chúng, một mảng lạnh chìm vào lớp manti. Ở đó không có gì dâng lên, áp suất lên mảng tăng dần, và mảng thì lạnh. Theo tất cả những gì ta đã nói, không có gì được nóng chảy.

Nhưng mảng ấy từng nằm dưới đáy biển. Các khoáng vật của nó giữ nước. Trên đường đi xuống, chúng ấm lên và nhả nước ra, và nước đi lên vào phần manti nóng phía trên mảng. Mà có nước thì lớp manti nóng chảy ở nhiệt độ thấp hơn [@wikipediapartialmelting2026].

Bạn biết lí do từ lớp băng trên con đường, và nó đơn giản: nước đi vào chất nóng chảy, và hầu như không đi vào tinh thể. Vậy nó pha loãng chất nóng chảy, và chất nóng chảy thành chỗ tốt hơn. Nước còn làm được nhiều hơn thế. Trong một khối silicate nóng chảy, các tứ diện nối với nhau bằng những cầu oxygen, và nước mở các cầu ấy ra:

$$ \ce{Si-O-Si + H2O -> Si-OH + HO-Si} . $$

::: figure fig:fdr-water {fig=e4-04-water-as-a-key width=1}
Hai tứ diện chung một đỉnh, và một phân tử nước. Sau đó là hai tứ diện, mỗi cái một đỉnh riêng. Hình vẽ bỏ qua các láng giềng khác.
:::

Một gam nước là nhiều mol, vì phân tử của nó rất nhẹ. Vậy một ít nước đã có tác dụng lớn. Bao nhiêu độ thì tuỳ lượng nước, và chúng tôi chưa mở số đo nào về chuyện này. Vì vậy bạn không thấy con số nào ở đây.

## Và nhiệt, đôi khi {#sec:fdr-heat}

Có một cách thứ ba, và đó là cách mà ai cũng nghĩ đến đầu tiên. Một khối nóng chảy từ lớp manti có thể mắc lại trong lớp vỏ. Nó toả nhiệt ra ở đó, và đá xung quanh nó cũng nóng chảy. Điều này xảy ra dưới các lục địa, và Yellowstone được tính vào loại này [@wikipediapartialmelting2026]. Nhưng đá dẫn nhiệt kém, và những nguồn nhiệt mạnh thì ít. Vậy cách này hiếm nhất trong ba cách.

Còn những núi lửa ở giữa một mảng, xa mọi sống núi và mọi rãnh đại dương thì sao? Người ta gọi chúng là *điểm nóng*. Ở đó, khối đá dâng lên nóng hơn phần manti xung quanh. Nó nóng chảy do áp suất giảm, như đá ở sống núi giữa đại dương, nhưng nó bắt đầu từ sâu hơn và nóng chảy nhiều hơn. @fig:fdr-places đặt mọi nơi cạnh nhau.

::: figure fig:fdr-places {fig=e4-04-three-places width=1}
Một sống núi giữa đại dương, một điểm nóng và một dãy núi lửa phía trên một mảng đang chìm. Dưới mỗi nơi có ghi điều gì làm đá nóng chảy ở đó.
:::

## Một đường thẳng đi sai {#sec:fdr-straight-line}

Đi xuống một hầm mỏ thì càng sâu càng ấm, thêm 25 đến 30 °C cho mỗi kilômét [@wikipediageothermal2026]. Vậy sao không kéo dài đường ấy đến 100 km? Bạn được 2510 °C. Như thế là cao hơn điểm đầu của sự nóng chảy cả nghìn độ. Ngay ở 53 km, đá đã phải bắt đầu nóng chảy (@fig:fdr-straight).

::: figure fig:fdr-straight {fig=e4-04-a-straight-line-goes-wrong width=1}
Một đường thẳng 25 °C cho mỗi kilômét, từ 10 °C trên mặt đất. Nó cắt điểm đầu của sự nóng chảy ở 53 km. Nhiệt độ thật rẽ đi trước khi tới đó.
:::

Nhưng sóng S đi qua được ở 100 km và ở 1000 km. *Vậy đường ấy phải cong.* Trong lớp vỏ, nhiệt được dẫn đi, và việc đó cần độ dốc lớn. Trong lớp manti, đá đang chảy mang nhiệt theo mình, và ở đó nửa độ cho mỗi kilômét là đủ. Một độ dốc đo được chỉ đúng ở nơi nó được đo.

::: check chk:fdr-which-volcano
@fig:fdr-check-volcano mô tả ba núi lửa.

1. Mỗi núi lửa ứng với cách nóng chảy nào?
2. Dưới núi lửa nào bạn chờ đợi có nước trong chất nóng chảy?
3. Có người nói: "Dưới cả ba phải có một ngọn lửa." Bạn trả lời thế nào?

::: figure fig:fdr-check-volcano {fig=e4-04-check-which-volcano width=1}
Ba núi lửa tự nghĩ ra và những gì ở quanh chúng, cho phần tự kiểm tra.
:::
:::

Giờ chất nóng chảy đã có, nó dâng lên và nguội đi. *Trên đường đi, chuyện gì xảy ra với nó?*
