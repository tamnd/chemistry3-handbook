---
title: Kim loại từ đất sét
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/05-aluminium.md
source_hash: 9e97e996
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngày 6 tháng 12 năm 1884, viên đá cuối cùng của Đài tưởng niệm Washington được gắn cái chóp của nó, một hình chóp bằng kim loại nặng 100 ounce. Những người xây đài muốn một kim loại quý, và họ chọn nhôm. Một ounce giá 1,10 đô la, bằng giá một ounce bạc [@nps2026]. Năm 2024, cả một kilôgam giá chưa đến 3 đô la [@usgs2025], và ta dùng nó để gói bánh mì. Giữa hai thời điểm ấy đã có chuyện gì?

Không phải là có ai tìm thêm được nhôm. Nhôm có trong đất sét và trong phần lớn các loại đá. Trong vỏ Trái Đất chỉ oxygen và silicon là phổ biến hơn. Nhưng nó luôn bị trói với oxygen, và cái khó là gỡ nó ra. Quặng tốt nhất là bauxite (bôxit). Từ 5,1 kg bauxite, nhà máy rửa lấy được 1,9 kg aluminium oxide (nhôm oxide) sạch, và trong đó có 1 kg kim loại [@doe2007].

Bạn đã biết sắt ra khỏi quặng của nó như thế nào. Carbon nóng lấy mất oxygen. Với aluminium oxide thì cách ấy chỉ làm được ở gần 2000 °C, vì oxide này giữ oxygen quá chặt. Vậy hãy nhờ đến dòng điện. Nhưng ta không dùng nước được. Trên cái thang của Chương 11, nhôm đứng cao hơn hydrogen rất nhiều, nên nước sẽ lấy hết electron và ta chỉ được khí. Trường hợp này giống natri ở @sec:cor-who-first. Phải không có nước, chỉ có chất nóng chảy. Mà oxide tinh khiết, gọi là [alumina]{.idx}, thì trên 2000 °C mới nóng chảy [@doe2007].

Lối ra là một muối. Cryolite (criolit), $\ce{Na3AlF6}$, nóng chảy ở nhiệt độ thấp hơn nhiều, và khi nóng chảy nó hoà tan alumina như nước hoà tan đường. Tháng 2 năm 1886, Charles Martin Hall, vừa học xong đại học, cho dòng điện đi qua một chất nóng chảy như thế và thấy có kim loại. Hai tháng sau, Paul Héroult làm được điều đó ở Pháp [@nps2026]. Toàn bộ nhôm mới ngày nay vẫn được sản xuất theo cách của họ, trong những bể như ở @fig:cor-aluminium-cell.

::: figure fig:cor-aluminium-cell {fig=p2-12-aluminium-cell width=1}
Mặt cắt của một bể sản xuất nhôm. Khe giữa carbon và kim loại là 4 đến 5 cm trong một cái bể rộng hơn 3 m, nên ở đây nó được vẽ to hơn thật rất nhiều. Theo [@doe2007].
:::

Hãy đọc hình từ dưới lên. Electron đi vào qua đáy bể. Chúng đến một hồ nhôm nóng chảy, và cái hồ này là cathode. Ở mặt hồ, nhôm trong chất nóng chảy nhận ba electron cho mỗi nguyên tử và nhập vào hồ. Kim loại nặng hơn lớp muối nóng chảy bên trên, nên nó nằm ở đáy, nơi không khí không tới được. Thỉnh thoảng người ta hút bớt nhôm ra bằng một cái ống. Ở phía trên, anode là những khối carbon. Oxygen rời chất nóng chảy ở đó, nhưng không ở dạng khí oxygen. Nó mang carbon theo:
$$ \ce{2Al2O3(sln) + 3C(s) -> 4Al(l) + 3CO2(g)} $$

Ở đây (sln) có nghĩa là oxide đang tan trong chất nóng chảy. Không viết (aq), vì không có nước.

Vậy là anode bị ăn dần, và cứ bốn tuần thợ lại đặt vào một cái mới.

## Sao lại đốt anode? {#sec:cor-why-carbon}

Trông thật lãng phí. Một khối kim loại thì sẽ dùng được mãi. Nhưng hãy xem carbon làm gì với điện áp. Ta lấy các năng lượng tạo thành từ bảng rồi chia cho $zF$, như ở @ex:cor-water. Với bốn nguyên tử nhôm thì $z$ là 12.

| Phản ứng, ở 25 °C | $\Delta G$ cho 4 mol Al | Điện áp nhỏ nhất |
|:--|--:|--:|
| $\ce{2Al2O3(s) -> 4Al(s) + 3O2(g)}$ | 3165 kJ | 2,73 V |
| $\ce{2Al2O3(s) + 3C(s) -> 4Al(s) + 3CO2(g)}$ | 1982 kJ | 1,71 V |

Carbon thành $\ce{CO2}$ là đi xuống dốc rất xa. Quãng đi xuống của nó trả thay một phần quãng đi lên của nhôm, và nhờ thế bớt được một vôn. Nhiệt độ cao cũng giúp vào:

::: estimate est:cor-hot-cell (Cũng phản ứng ấy ở 960 °C)
Trong bể nóng, điện áp nhỏ nhất là bao nhiêu?

Hai chất rắn đi vào và một chất khí đi ra, vậy entropy tăng, cứ bốn mol nhôm thì tăng 635 J/K. Enthalpy là \qty{2171}{kJ}. Cả hai đều lấy từ bảng ở 25 °C, và ta coi như chúng không đổi khi nóng lên. Ở \qty{1233}{K}
$$ \Delta G = 2171 - 1233 \times \qty{0.635}{} = \qty{1388}{kJ}, \qquad E = \frac{\qty{1388000}{J/mol}}{12 \times \const[5]{F}} = \qty{1.20}{V}. $$
Các kĩ sư cũng dùng 1,2 V [@doe2007]. Ta đã bỏ qua việc nhôm nóng chảy, và điều ấy hầu như không ảnh hưởng gì.
:::

Đây có phải là món quà của thiên nhiên không? Không. Phần năng lượng mà dòng điện không mang tới thì bây giờ đi vào dưới dạng nhiệt, mà trong cái bể này chính dòng điện cũng làm ra nhiệt.

## Hoá đơn cho một kilôgam {#sec:cor-aluminium-bill}

::: example ex:cor-aluminium (Một kilôgam nhôm)
Cần bao nhiêu điện tích, và bao nhiêu năng lượng?

Một kilôgam là $1000/26{,}98 = \qty{37.1}{mol}$. Mỗi nguyên tử nhận ba electron, vậy
$$ Q = 3 \times \qty{37.1}{mol} \times \const[5]{F} = \qty{1.07e7}{C}. $$
Chia cho 3600 giây của một giờ thì được 2980 A h. Con số này cố định, dù điện áp là bao nhiêu. Năng lượng là điện tích nhân với điện áp, và một kilôoát giờ (kWh) là 3,6 MJ. Ở điện áp nhỏ nhất thì cần
$$ \qty{2980}{A.h} \times \qty{1.20}{V} = \qty{3.6}{}\ \mathrm{kWh}. $$
Một bể thật làm việc ở khoảng 4,6 V, và khi đó là 13,7 kWh, nếu không electron nào bị mất.
:::

Hai điều làm cho con số này lớn, và bạn đã gặp cả hai. Một mol nhôm thì nhẹ, mà lại cần ba mol electron. Một kilôgam đồng chỉ cần 840 A h. Vậy một bể nhôm cần dòng điện khổng lồ. Những bể lớn nhất dùng 500 000 A. Theo định luật của chúng ta, mỗi ngày được 4030 kg. Nhưng một phần nhôm mới gặp $\ce{CO2}$ trong chất nóng chảy và trở lại thành oxide. Trong 100 electron, chừng 95 electron làm ra kim loại ở lại được, nên bể cho 3830 kg. Cũng vì lí do ấy, một kilôgam trong bể thật tốn $13{,}7/0{,}95 = 14{,}4$ kWh [@doe2007].

Còn điện áp thì sao? @fig:cor-aluminium-energy cho thấy nó đi đâu. Phản ứng lấy một phần tư. Phần lớn nhất là lớp muối nóng chảy, mấy xentimét giữa carbon và kim loại.

::: figure fig:cor-aluminium-energy {fig=p2-12-aluminium-energy width=1}
4,6 vôn của một bể thường gặp, và cũng thanh ấy tính bằng kWh cho một kilôgam khi không electron nào bị mất. Chỉ phần màu xanh lam là phản ứng. Các con số lấy từ [@doe2007], và chúng tôi đã gộp vài phần nhỏ lại với nhau.
:::

Sao không ai đẩy carbon lại gần kim loại hơn? Người ta có thử. Nhưng hồ nhôm không đứng yên, dòng điện lớn làm nó gợn sóng, và nếu nó chạm vào carbon thì dòng điện đi thẳng qua mà chẳng làm ra gì. Mà phần mất mát ấy cũng có ích. Không có gì khác sưởi nóng cái bể này. Lớp muối ở thể lỏng được là nhờ nó cản dòng điện.

Nếu tính cả lượng nhiệt đằng nào cũng phải đưa vào thì mức ít nhất cho một kilôgam không phải là 3,6 mà là 6,0 kWh. Một bể thường gặp năm 1948 dùng gần 19, một bể năm 1999 dùng khoảng 13 [@doe2007]. Vậy là đã đi được một nửa con đường tới mức ít nhất.

## Một chiếc lon cũ {#sec:cor-can-again}

Hãy lấy một chiếc lon rỗng. Nó nặng chừng 14 g, nhưng cứ đặt chiếc lon của bạn lên cân xem. Nhôm mới cho nó đã tốn $0{,}014 \times 14{,}4 = 0{,}20$ kWh trong bể, đủ cho một bóng đèn 10 W sáng 20 giờ. Nhà máy tái chế nấu chảy chiếc lon trong lò, ở trên 660 °C, có bộ lọc cho khói của lớp sơn. Ở đó phải làm những gì? Kim loại phải nóng lên và chảy ra, chỉ có thế. Không có oxygen nào phải gỡ đi, không có phản ứng, không có electron nào phải nâng. Mức ít nhất cho việc ấy là 0,39 kWh cho một kilôgam, so với 6,0 lúc trước. @fig:cor-can-again có những con số thật.

::: figure fig:cor-can-again {fig=p2-12-can-again width=0.85}
Một kilôgam nhôm ở Mỹ năm 2003. Các thanh màu xám tính cả nhiên liệu của nhà máy điện và carbon của anode. Cặp phía trên là toàn bộ con đường đi từ quặng. Số liệu từ [@doe2007].
:::

Lò nung mất nhiều nhiệt, nhưng chiếc lon cũ vẫn thắng gấp mười lần. Nếu tính cả than và khí đốt đứng sau dòng điện thì gấp hơn hai mươi lần. Mỗi kilôgam vỏ lon chứa sẵn công của 2980 A h, việc đã làm xong. Vì thế mới có người trả tiền cho bạn để lấy một túi lon. Ở Mỹ năm 2024, trong năm kilôgam nhôm làm ra thì hơn bốn kilôgam là từ phế liệu [@usgs2025].

Chiếc lon còn một bí mật thứ hai. Nhôm đứng cao trên thang đến mức đáng lẽ nó phải cháy hết trong không khí và nước, và lớp màng ở @sec:cor-skin đã ngăn điều đó. Vậy chính cái cách giữ chặt oxygen làm cho kim loại này đắt cũng gìn giữ nó cho chiếc lon sau.

::: check chk:aluminium
1. Trong bể, hồ kim loại là anode hay cathode? Từ nguồn điện tới, electron đi vào phần nào trước?
2. Một nhà phát minh nói rằng ông ta làm ra nhôm từ alumina trong nước nóng, với 3 V. Cái gì sẽ thoát ra ở cathode của ông ta?
3. Một nhà máy khác hạ điện áp từ 4,6 V xuống 4,2 V. Mỗi kilôgam có cần ít ampe giờ hơn không? Ít kilôoát giờ hơn không?
4. Có một loại anode mới không bị ăn mòn và cho ra khí oxygen. Nó tốt hơn ở điểm nào, và kém hơn ở điểm nào?
:::

Một bể nhôm không được nghỉ buổi tối. Mất dòng điện thì nó nguội, và lớp muối nóng chảy thành một khối rắn. Có những việc khác chờ được đến khi có gió. Mục cuối hỏi xem có thể làm gì với phần điện đến vào lúc không ai cần.
