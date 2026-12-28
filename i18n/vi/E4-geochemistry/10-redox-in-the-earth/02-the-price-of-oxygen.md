---
title: Giá của oxygen
source: content/E4-geochemistry/10-redox-in-the-earth/02-the-price-of-oxygen.md
source_hash: "0912b538"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Trong đá không có khí nào {#sec:rbd-no-gas}

Gần một nửa khối lượng của đá trên bề mặt là oxygen: 46,6 phần trăm [@hem1985]. Thế mà bạn không tìm thấy bọt $\ce{O2}$ nào trong đó. Oxygen ở đấy dưới dạng ion oxide, do silicon, nhôm, sắt và các kim loại khác giữ. Một hòn đá chứa nhiều oxygen mà không có chút nào để thở.

Dù vậy, các nhà địa chất vẫn nói về một dòng dung nham rằng nó có áp suất oxygen $10^{-11}$ bar. Đó là áp suất nào? Ở 1000 °C, nó sẽ là 57 triệu phân tử trong một centimét khối. Chưa ai bơm được một chất khí như thế ra khỏi dung nham. Trong khối nóng chảy hoàn toàn không có chất khí nào kiểu ấy.

Bạn đã biết câu trả lời từ đồng và oxide của nó (@sec:ext-oxide). Con số ấy là một cái giá. Có thứ gì đó trong dung nham nhận oxygen, cho đến khi oxygen ở đó đắt bằng oxygen trong một chất khí $10^{-11}$ bar. Điều nó nói là *oxygen bị giữ chặt đến đâu*.

::: definition def:rbd-oxygen-fugacity (Hoạt áp của oxygen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hoạt áp của oxygen** $f_{\ce{O2}}$ của một khối đá, một khối nóng chảy hay một thứ nước là hoạt áp (@def:fug-fugacity) của một khí oxygen sẽ cân bằng với nó. Chất khí ấy không cần có mặt.
:::

Con số thấp nghĩa là oxygen đắt: lấy nó ra tốn nhiều năng lượng. Ta ghi con số ấy theo bar, và hầu như luôn ghi logarit của nó.

::: figure fig:rbd-pump {fig=e4-10-a-pressure-nobody-pumps width=1}
Bên trái là một cái bơm đặt lên khối nóng chảy: nó không hút được gì. Bên phải là cùng con số ấy, hiểu như một cái giá. Hoạt áp càng thấp thì một mol $\ce{O2}$ càng tốn nhiều năng lượng.
:::

## Hai khoáng vật giữ giá {#sec:rbd-two-hold}

Hãy thả nước đá vào một cốc nước. Chừng nào còn cả nước đá *và* nước, cốc vẫn ở 0 °C. Đưa vào một chút nhiệt, và một ít nước đá tan. Lấy đi một chút, và một ít nước đông lại. Cặp ấy giữ nhiệt độ.

Hai khoáng vật có thể làm như thế với oxygen. Hãy lấy magnetite, $\ce{Fe3O4}$, và hematite, $\ce{Fe2O3}$. Đưa vào một chút oxygen, và một ít magnetite chuyển thành hematite:
$$ \ce{4Fe3O4(s) + O2(g) <=> 6Fe2O3(s)}. $$
Lấy oxygen đi, và một ít hematite chuyển ngược lại. Chừng nào cả hai còn đó, giá không đổi.

::: figure fig:rbd-two-minerals {fig=e4-10-two-minerals-hold-the-price width=1}
Magnetite là một cái kho còn chỗ trống cho oxygen, hematite là cái kho đã đầy. Chừng nào cả hai còn đó, oxygen đi vào sẽ chuyển từ kho này sang kho kia, và giá của nó giữ nguyên. Khi một trong hai đã hết, giá được tự do thay đổi.
:::

::: definition def:rbd-mineral-buffer (Hệ đệm khoáng vật) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **hệ đệm khoáng vật** là một nhóm khoáng vật cùng tham gia một phản ứng với oxygen. Chừng nào tất cả còn đó, ở mỗi nhiệt độ chúng giữ cố định hoạt áp của oxygen.
:::

Các phòng thí nghiệm cố ý dùng những hỗn hợp như thế. Bột nickel và nickel oxide đặt cạnh một mẫu giữ cho mẫu ở một hoạt áp oxygen suốt một thí nghiệm dài, và không ai phải vặn van nào [@wikipediamineralbuffer2026].

Giá ấy là bao nhiêu? Hãy viết phản ứng cho *một* mol $\ce{O2}$. Mọi chất rắn đều tinh khiết và tính là 1 (@sec:ext-solids), nên trong hằng số chỉ còn chất khí: $K = p^\circ / f_{\ce{O2}}$ với $p^\circ = \qty{1}{bar}$. Cùng với $\Delta G^\circ = -RT \ln K$ (@eq:ext-rule), ta được
$$ \log\,(f_{\ce{O2}}/p^\circ) = \frac{\Delta G^\circ}{\qty{2.303}{}\,RT}. $$ {#eq:rbd-buffer}
Lượng của các khoáng vật không có trong đó. Mỗi thứ một hạt là đủ, cũng như một mẩu nước đá là đủ để có 0 °C.

## Bốn cặp {#sec:rbd-four-pairs}

Có bốn hệ đệm được dùng đi dùng lại. Trong mỗi hệ, sắt hoặc nickel lên một nấc.

::: example ex:rbd-four-pairs (Bốn cái giá từ những năng lượng in sẵn)
Bốn hệ đệm giữ cố định giá trị nào ở 1000 °C và ở 1200 °C?

*Các phương trình*, mỗi phương trình cho một mol $\ce{O2}$. Fayalite, $\ce{Fe2SiO4}$, là olivine chỉ có sắt. Wüstite là một oxide của sắt có vài chỗ của sắt bỏ trống, và bảng số ghi nó là $\ce{Fe_{0.947}O}$.

| cặp | phản ứng cho một mol $\ce{O2}$ |
| --- | --- |
| hematite, magnetite | $\ce{4Fe3O4 + O2 -> 6Fe2O3}$ |
| nickel oxide, nickel | $\ce{2Ni + O2 -> 2NiO}$ |
| thạch anh, fayalite, magnetite | $\ce{3Fe2SiO4 + O2 -> 2Fe3O4 + 3SiO2}$ |
| wüstite, sắt | $\ce{1.894Fe + O2 -> 2Fe_{0.947}O}$ |

<!-- chb:allow N007 the energy is a line between two columns of the table for high temperatures, and thermo/usgs.yaml holds 25 °C -->
*Làm trọn một hệ.* Bảng cho năng lượng Gibbs tạo thành của $\ce{NiO}$ là −132,4 kJ/mol ở 1200 K và −124,0 ở 1300 K [@robie1995]. Ở 1000 °C, tức là 1273 K, nó là −126,3 theo một đoạn thẳng nối hai giá trị. Có hai mol tạo thành, nên $\Delta G^\circ = \qty{-252.5}{kJ}$ cho một mol $\ce{O2}$. Ở nhiệt độ này mẫu số $2{,}303\,RT$ là 24,37 kJ/mol. Vậy logarit là $-252{,}5/24{,}37 = -10{,}4$.

*Cả bốn.*

| hệ đệm | $\Delta G^\circ$ ở 1000 °C (kJ) | log $f$ ở 1000 °C | $\Delta G^\circ$ ở 1200 °C (kJ) | log $f$ ở 1200 °C |
|:--|--:|--:|--:|--:|
| hematite, magnetite | −136,5 | −5,6 | −79,0 | −2,8 |
| nickel oxide, nickel | −252,5 | −10,4 | −219,3 | −7,8 |
| thạch anh, fayalite, magnetite | −269,0 | −11,0 | −234,8 | −8,3 |
| wüstite, sắt | −362,1 | −14,9 | −336,1 | −11,9 |

Table: Bốn hệ đệm, tính từ [@robie1995]. $f$ tính theo bar, $\Delta G^\circ$ cho một mol $\ce{O2}$.
:::

Hematite giữ oxygen lỏng tay, nên có thể lấy được với giá 137 kJ. Sắt nằm cạnh wüstite giữ chặt hơn gấp đôi thế. Giữa hai đầu ấy là chín luỹ thừa của mười.

::: figure fig:rbd-ladder {fig=e4-10-ladder-of-buffers width=1 interactive=ladder-of-buffers}
Bốn hệ đệm từ 700 đến 1200 °C, tính từ [@robie1995]. Tất cả đi lên theo nhiệt độ, và gần như song song với nhau.
:::

Cái thang còn cho biết những khoáng vật nào sống chung được với nhau. Một khoáng vật có chỗ ở trên cao, như hematite, nhường oxygen cho một khoáng vật có chỗ ở dưới thấp, như sắt kim loại. Hai thứ phản ứng cho đến khi một thứ hết. Các khoáng vật chỉ nằm cạnh nhau lâu dài được nếu có một mức giá mà ở đó tất cả đều bền.

## Không phải độ cao mà là khoảng cách {#sec:rbd-distance}

Hãy nhìn các đường. Ở gần 1000 °C, mỗi hệ đệm hạ logarit xuống 0,15 đến 0,17 khi nó nguội đi 10 °C, mà *không có gì bị oxi hoá hay bị khử* trong đó. Vậy riêng con số $10^{-11}$ bar nói được ít. Bạn phải biết cả nhiệt độ.

Nhưng mọi đường cùng hạ xuống, và khoảng cách giữa hai đường hầu như không đổi. Từ đường thạch anh, fayalite và magnetite lên đến đường nickel là 0,68 ở 1000 °C và 0,56 ở 1200 °C. Điều đó cho một câu hỏi tốt hơn. Không phải "cao bao nhiêu?", mà là *cao hơn hay thấp hơn một hệ đệm đã biết bao nhiêu?* Phần lớn người ta đo từ thạch anh, fayalite và magnetite, và viết tắt hệ này là FMQ hoặc QFM.

::: figure fig:rbd-distance {fig=e4-10-distance-from-the-pair width=1}
Chỗ của các khối nóng chảy và của lớp manti, tính bằng luỹ thừa của mười phía trên hoặc phía dưới hệ đệm thạch anh, fayalite và magnetite. Sắt và hematite là hai hệ đệm ở 1200 °C lấy từ @ex:rbd-four-pairs. Giá trị cho thời lõi hình thành và giá trị cho lớp manti lấy từ [@aulbach2019], khoảng cho dung nham phía trên các mảng đang chìm lấy từ [@hu2024].
:::

Các khoảng cách nói gì?

- Khi lõi Trái Đất hình thành, kim loại và đá ở cạnh nhau. Lúc ấy lớp manti trên nằm *dưới* hệ đệm khoảng 4,5 luỹ thừa của mười [@aulbach2019]. Đó là chỗ sắt kim loại bền được.
- Lớp manti trên của ngày nay nằm sát hệ đệm. Nó đến chỗ ấy từ khi nào là một câu hỏi còn bỏ ngỏ, như chính bài báo ấy nói.
- Dung nham của những núi lửa phía trên một mảng đang chìm nằm *trên* hệ đệm một đến hai luỹ thừa của mười [@hu2024]. Hematite vẫn còn xa. Mảng đang chìm mang theo thứ gì đó nhận electron.

Làm sao đọc được điều ấy từ một hòn đá? Khối nóng chảy đã nguội từ lâu. Nhưng vài giọt của nó đã bị nhốt vào trong các tinh thể olivine đang lớn. Trong một giọt thuỷ tinh như thế, người ta đo được bao nhiêu phần của sắt mang điện tích 3+ và sulfur ở dạng nào [@hu2024]. Còn có những cách khác, và chúng không phải lúc nào cũng thống nhất với nhau.

::: check chk:rbd-which-pair
@fig:rbd-check-which-pair nêu năm nhóm khoáng vật. Chúng được giữ ở 1000 °C trong một thời gian dài. Nhóm nào ở lại với nhau được, và nhóm nào sẽ phản ứng? Với mỗi nhóm phản ứng, hãy nói ai lấy oxygen.
:::

::: figure fig:rbd-check-which-pair {fig=e4-10-check-which-pair width=1}
Dành cho câu tự kiểm tra ở trên. Năm nhóm khoáng vật ở 1000 °C.
:::
