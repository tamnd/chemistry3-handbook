---
title: Các bảng
source: content/P3-chemical-thermodynamics/99-back/02-p3-tables.md
source_hash: d912b527
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số và công thức mà tập này dùng để tính. Bảng nào cũng nói nó đúng ở nhiệt độ nào, áp suất nào, và lấy từ nguồn nào. Nếu một cuốn sách khác cho bạn một con số khác, hãy xem ba điều ấy trước khi nói rằng một trong hai con số sai.

## Các công thức và khi nào chúng đúng {#sec:p3-table-formulas}

Hãy đọc cột cuối trước tiên.

| Công thức | Số | Đúng khi |
| ------------------------------ | -------------- | ------------------------------ |
| $\Delta U = q + w$ | @eq:acc-first-law | hệ kín; luôn luôn |
| $w = -p_\mathrm{ext}\,\Delta V$ | @eq:acc-work | áp suất bên ngoài không đổi |
| $w = -nRT\ln(V_2/V_1)$ | @eq:acc-w-isothermal | khí lí tưởng, đường chậm nhất, $T$ không đổi |
| $\Delta H = \Delta U + \Delta n_\mathrm{gas}RT$ | @eq:acc-dn-gas | $T$ không đổi, các khí lí tưởng, bỏ qua thể tích của chất lỏng và chất rắn |
| $\mathrm{d}\,\Delta H/\mathrm{d}T = \Delta C_p$ | @eq:tab-kirchhoff | áp suất không đổi, dọc đường không có gì nóng chảy hay sôi |
| $\mathrm{d}S = \mathrm{d}q_\mathrm{rev}/T$ | @eq:one-entropy | nhiệt của đường *chậm nhất* |
| $\mathrm{d}S \ge \mathrm{d}q/T$ | @eq:one-clausius | hệ kín; $T$ là nhiệt độ của nguồn; chỉ bằng nhau trên đường chậm nhất |
| phần thành công $\le 1 - T_\mathrm{c}/T_\mathrm{h}$ | @eq:one-carnot | một động cơ giữa hai nguồn |
| $\Delta S^\circ = \sum S^\circ(\text{sản phẩm}) - \sum S^\circ(\text{chất phản ứng})$ | @eq:low-reaction | mọi số lấy từ một bảng, mỗi số nhân với hệ số của nó trong phương trình |
| $\Delta G = \Delta H - T\,\Delta S$, và nó giảm | @def:gib-gibbs-energy | $T$ và $p$ không đổi, không có công nào ngoài công của áp suất |
| $\Delta A = \Delta U - T\,\Delta S$, và nó giảm | @def:gib-helmholtz-energy | $T$ và $V$ không đổi, không có công nào |
| công lớn nhất $= -\Delta G$ | @eq:gib-most-work | $T$ và $p$ không đổi; không kể công đẩy không khí |
| $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$ | @eq:gib-maxwell-g | một chất tinh khiết hoặc một hỗn hợp có thành phần cố định |
| $(\partial(G/T)/\partial(1/T))_p = H$ | @eq:gib-gibbs-helmholtz | áp suất không đổi |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ | @eq:mix-activity | luôn luôn; nó định nghĩa hoạt độ |
| $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln(p_\mathrm{B}/p^\circ)$ | @eq:pot-gas-in-mixture | các khí lí tưởng |
| $\tilde\mu = \mu + zF\varphi$ | @eq:pot-electrochemical | ion trong hai dung dịch có cùng dung môi |
| $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$ | @eq:ice-clapeyron | dọc theo đường của hai pha |
| $\mathrm{d}\ln p/\mathrm{d}T = \Delta_\mathrm{vap}H/(RT^2)$ | @eq:ice-cc-slope | hơi lí tưởng và có thể tích lớn hơn chất lỏng rất nhiều |
| $\mathcal{F} = C - P + 2$ | @eq:ice-phase-rule | cân bằng, và từ bên ngoài chỉ có $T$ và $p$ |
| $p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*$ | @eq:mix-raoult | các phân tử giống nhau, hoặc B gần như tinh khiết |
| $p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}$ | @eq:mix-henry | B hiếm |
| $\Delta T = K_\mathrm{f}\,b$ | @eq:osm-freezing | dung dịch loãng, và $b$ đếm mọi hạt |
| $\Pi = cRT$ | @eq:osm-van-t-hoff | dung dịch loãng, và $c$ đếm mọi hạt |
| $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ | @eq:ext-quotient | luôn luôn, nếu dùng hoạt độ |
| $\Delta G^\circ = -RT\ln K$ | @eq:ext-rule | cùng một bảng và cùng một nhiệt độ ở hai vế |
| $\mathrm{d}\ln K/\mathrm{d}(1/T) = -\Delta H^\circ/R$ | @eq:sqz-van-t-hoff | luôn luôn, với nhiệt ở đúng nhiệt độ này |
| $K_3 = K_1K_2$ | @eq:cou-multiply | phản ứng 3 là tổng của phản ứng 1 và 2, ở một nhiệt độ |

## Khi nào dùng năng lượng nào? {#sec:p3-table-energies}

Hai câu hỏi chọn chữ cái: cái gì đi qua được thành bình, và cái gì được giữ không đổi?

| Cái bình | Hãy nhìn vào | Tự nó làm gì |
| --- | --- | --- |
| không gì đi qua, không nhiệt và không công | $S$ | nó tăng |
| cứng và kín, trong một bể có một nhiệt độ | $A$ | nó giảm |
| dưới áp suất không đổi, trong một bể có một nhiệt độ | $G$ | nó giảm |

Hai chữ còn lại không chọn chiều. Chúng đếm nhiệt: $\Delta U$ là nhiệt trong một bình cứng, và $\Delta H$ là nhiệt dưới áp suất không đổi, nếu không có công nào khác. Bảng "Khi nào dùng công cụ nào?" ở @sec:cou-which-tool bắt đầu từ câu hỏi của bạn, chứ không từ cái bình.

## Nhiệt và entropy ở 298,15 K và 1 bar {#sec:p3-table-values}

Đây là các giá trị chủ chốt của CODATA [@cox1989], còn kim cương lấy từ một ấn phẩm của USGS [@robie1995].

| Chất | $\Delta_\mathrm{f}H^\circ$, kJ/mol | $S^\circ$, J/(mol K) |
| --- | --: | --: |
| $\ce{H2}$, khí | 0 | 130,680 ± 0,003 |
| $\ce{N2}$, khí | 0 | 191,609 ± 0,004 |
| $\ce{O2}$, khí | 0 | 205,152 ± 0,005 |
| $\ce{C}$, graphite | 0 | 5,74 ± 0,10 |
| $\ce{C}$, kim cương | 1,9 | 2,38 ± 0,20 |
| $\ce{H2O}$, lỏng | −285,830 ± 0,040 | 69,95 ± 0,03 |
| $\ce{H2O}$, khí | −241,826 ± 0,040 | 188,835 ± 0,010 |
| $\ce{NH3}$, khí | −45,94 ± 0,35 | 192,77 ± 0,05 |
| $\ce{CO}$, khí | −110,53 ± 0,17 | 197,660 ± 0,004 |
| $\ce{CO2}$, khí | −393,51 ± 0,13 | 213,785 ± 0,010 |

Các bảng JANAF có −45,898 cho ammonia [@janaf1998]. Chương 13 dùng chúng từ dòng đầu đến dòng cuối. Một phép cộng lấy mỗi bảng một con số thì mang theo một sai số mà không ai nhìn thấy.

## Một năng lượng viết thành một số lần {#sec:p3-table-factor}

Ở 25 °C, $RT$ là 2,479 kJ/mol. Khi $\Delta G^\circ$ thay đổi một lượng như ở hàng trên, $K$ thay đổi số lần ghi ở dưới nó.

| Năng lượng, kJ/mol | 1 | 1,72 | 5,71 | 10 | 11,4 | 50 |
| --- | --: | --: | --: | --: | --: | --: |
| số lần ở 25 °C | 1,5 | 2 | 10 | 56 | 100 | $5{,}7 \times 10^8$ |

Vậy độ không đảm bảo 1 kJ/mol trong một bảng nhiệt là 1,5 lần trong hằng số. Càng nóng, một kilôjun càng ít nặng: ở 1000 K, nó là 1,13 lần.

## Nước {#sec:p3-table-water}

| Đại lượng | Giá trị |
| --- | --- |
| nhiệt nóng chảy ở 0 °C [@osborne1939] | 6,01 kJ/mol, 333,5 J/g |
| từ lỏng thành hơi ở 25 °C và ở 100 °C | 44,0 và 40,65 kJ/mol |
| nhiệt dung của nước lỏng | 75,3 J/(mol K), 4,18 J/(g K) |
| hằng số đông đặc $K_\mathrm{f}$ (@eq:osm-freezing) | 1,86 K kg/mol |
| điểm ba | 273,16 K; 0,0061 bar |

Áp suất của hơi khi cân bằng với nước lỏng lấy từ WebBook của NIST [@nistvapour2026].

| Nhiệt độ, °C | 0 | 20 | 25 | 40 | 50 | 80 | 100 | 120 | 150 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| áp suất, bar | 0,0061 | 0,0234 | 0,0317 | 0,0739 | 0,124 | 0,474 | 1,01 | 1,99 | 4,76 |

## Nơi ranh giới giữa chất lỏng và chất khí kết thúc {#sec:p3-table-critical}

Các điểm tới hạn lấy từ WebBook [@nistgas2026]. Hệ số lệch tâm suy ra từ áp suất sôi ở $0{,}7\,T_\mathrm{c}$, như ở @sec:fug-one-curve. Phương trình Peng-Robinson cần ba con số này và không cần gì khác.

| Khí | $T_\mathrm{c}$, K | $p_\mathrm{c}$, bar | $\omega$ |
| --- | --: | --: | --: |
| $\ce{H2}$ | 33,15 | 12,96 | −0,219 |
| $\ce{N2}$ | 126,19 | 33,96 | 0,0372 |
| $\ce{CO2}$ | 304,13 | 73,77 | 0,2239 |
| $\ce{NH3}$ | 405,56 | 113,63 | 0,256 |
| $\ce{H2O}$ | 647,10 | 220,64 | |

## Phản ứng tạo ammonia {#sec:p3-table-ammonia}

$\ce{N2 + 3H2 <=> 2NH3}$, từ các bảng JANAF [@janaf1998]. Cột cuối cho thấy ta được gì nếu giữ nhiệt ở 25 °C không đổi trên suốt đường đi.

| $t$, °C | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(mol K) | $K$ | $K$ với $\Delta H^\circ$ không đổi |
| --: | --: | --: | --: | --: |
| 25 | −91,80 | −198,1 | $5{,}4 \times 10^5$ | $5{,}4 \times 10^5$ |
| 300 | −101,99 | −222,9 | $4{,}5 \times 10^{-3}$ | $1{,}04 \times 10^{-2}$ |
| 350 | −103,37 | −225,2 | $8{,}0 \times 10^{-4}$ | $2{,}2 \times 10^{-3}$ |
| 400 | −104,62 | −227,1 | $1{,}80 \times 10^{-4}$ | $6{,}0 \times 10^{-4}$ |
| 450 | −105,74 | −228,7 | $4{,}90 \times 10^{-5}$ | $1{,}92 \times 10^{-4}$ |
| 500 | −106,75 | −230,1 | $1{,}56 \times 10^{-5}$ | $7{,}1 \times 10^{-5}$ |

Bảng tiếp theo có phần trăm ammonia khi cân bằng, với một phần nitơ và ba phần hydrogen. Số thứ nhất của mỗi cặp là cho khí lí tưởng, số thứ hai cho khí thực, tính bằng phương trình Peng-Robinson. Không có số nào được chỉnh cho khớp với hỗn hợp ammonia.

| Áp suất, atm | 350 °C | 400 °C | 450 °C | 500 °C | 550 °C |
| --: | --- | --- | --- | --- | --- |
| 10 | 7,9; 7,9 | 4,1; 4,1 | 2,2; 2,2 | 1,3; 1,3 | 0,8; 0,8 |
| 30 | 18,5; 18,9 | 10,6; 10,7 | 6,1; 6,2 | 3,6; 3,7 | 2,2; 2,3 |
| 50 | 25,7; 26,4 | 15,7; 16,1 | 9,4; 9,7 | 5,8; 5,9 | 3,6; 3,7 |
| 100 | 37,0; 38,9 | 24,9; 26,1 | 16,2; 16,9 | 10,4; 10,8 | 6,8; 7,0 |
| 200 | 48,8; 53,3 | 36,1; 39,1 | 25,5; 27,5 | 17,7; 18,9 | 12,1; 12,9 |
| 300 | 55,4; 62,2 | 43,0; 48,0 | 32,0; 35,4 | 23,1; 25,4 | 16,4; 17,9 |

Đây là những con số tính ra. Các số đo được lên đến 100 atmôtphe [@larson1923], và @lab:sqz-ammonia-1923 so chúng với nhau. Ở trên mức ấy, chữ số cuối chỉ để bạn kiểm tra phép tính của mình.

## Phản ứng khí than ướt {#sec:p3-table-water-gas}

$\ce{CO + H2O <=> CO2 + H2}$, từ các bảng JANAF [@janaf1998]. Hàng cuối là phần carbon monoxide đã phản ứng khi bạn bắt đầu với hai khí ở vế trái bằng nhau.

| $T$, K | 298,15 | 500 | 700 | 900 | 1000 | 1100 | 1300 | 1500 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| $\Delta G^\circ$, kJ/mol | −28,64 | −20,47 | −13,07 | −6,25 | −3,02 | 0,11 | 6,11 | 11,83 |
| $K$ | $1{,}04 \times 10^5$ | 138 | 9,4 | 2,31 | 1,44 | 0,99 | 0,57 | 0,39 |
| phần | 0,997 | 0,921 | 0,754 | 0,603 | 0,545 | 0,499 | 0,430 | 0,384 |

## Các oxide {#sec:p3-table-oxides}

$\Delta G^\circ$ tính bằng kJ/mol, lần nào cũng cho *một mol oxygen*, từ ấn phẩm của USGS [@robie1995]. Đây là tấm bản đồ ở @sec:cou-same-mole viết bằng số. Trong một cột, kim loại có số âm hơn lấy oxygen của kim loại kia, miễn là không có gì rời đi ở dạng khí. Vậy hãy đọc các con số, đừng đọc thứ tự các hàng: ở 600 K, thiếc có số thấp hơn, còn ở 1000 K thì sắt có số thấp hơn. Ô nào trống là vì ấn phẩm ấy không có giá trị cho chất rắn này.

| Một mol $\ce{O2}$ thành | 298 K | 600 K | 1000 K | 1200 K | 1400 K |
| --- | --: | --: | --: | --: | --: |
| 2 $\ce{Cu2O}$ | −295,6 | −249,8 | −191,0 | −162,4 | −132,4 |
| 2 $\ce{PbO}$ | −377,8 | −318,6 | −238,0 | | |
| 2/3 $\ce{Fe2O3}$ | −496,3 | −442,4 | −375,2 | −342,1 | −309,2 |
| 2 $\ce{Fe_{0.947}O}$ | −489,8 | −449,2 | −398,0 | −371,8 | −345,6 |
| $\ce{SnO2}$ | −515,8 | −452,3 | −367,3 | −325,9 | −285,1 |
| 2 $\ce{ZnO}$ | −640,8 | −580,4 | −495,4 | −448,4 | −366,8 |
| 2/3 $\ce{Al2O3}$ | −1054,9 | −991,5 | −907,7 | −863,5 | −819,7 |
| 2 $\ce{MgO}$ | −1138,6 | −1073,4 | −986,6 | −940,4 | −887,8 |
| 2 $\ce{CO}$, từ carbon | −274,2 | −328,4 | −399,8 | −434,6 | −469,2 |
| $\ce{CO2}$, từ carbon | −394,4 | −395,2 | −395,9 | −396,1 | −396,2 |

Hai hàng của carbon đứng riêng. Trong bảng, chỉ có hàng của $\ce{CO}$ giảm nhiều, và cả câu chuyện về sắt và kẽm treo ở đó (@sec:cou-two-gases).

## Những con người và việc họ làm {#sec:p3-table-people}

Các câu chuyện và nguồn của chúng nằm trong ghi chú của từng chương. Về vài người trong số này, chúng tôi đọc trong những tác phẩm về sau chứ không đọc bài báo của chính họ, và ghi chú nói rõ chỗ nào như thế.

| Ai | Việc gì | Chương |
| --- | --- | --: |
| Daniel Fahrenheit | 1724: một thang đo có số không ở trong hỗn hợp muối và nước đá | 1, 11 |
| Bá tước Rumford | 1798: việc khoan nòng pháo sinh nhiệt mãi không hết | 2 |
| William Henry | 1803: chất khí trong nước | 10 |
| Sadi Carnot | 1824: động cơ tốt nhất giữa hai nguồn | 4 |
| Émile Clapeyron | 1834: độ dốc của đường sôi | 9 |
| Robert Mayer | 1842: làm ấm nước bằng cách lắc | 2 |
| William Thomson, Huân tước Kelvin | 1848: thang nhiệt độ tuyệt đối; 1851: định luật thứ hai; một năm sau: sưởi ấm bằng một động cơ chạy ngược | 1, 4 |
| James Thomson | 1849: áp suất phải làm điểm nóng chảy của nước đá thấp xuống | 9 |
| James Joule | 1850: các quả nặng rơi và nước ấm lên, một con số | 2 |
| Rudolf Clausius | 1850: định luật thứ hai; hàm số trong phương trình Clapeyron | 4, 9 |
| James Clerk Maxwell | *Theory of Heat*: một viên gạch nhỏ, bốn hệ thức | 6 |
| Thomas Andrews | 1869: carbon dioxide ở trên thuỷ ngân, và chỗ ranh giới kết thúc | 8 |
| Johannes van der Waals | 1873: một phương trình cho cả khí và lỏng | 8 |
| Josiah Willard Gibbs | 1875 đến 1878: thế hoá học, quy tắc pha, điều kiện cân bằng | 6, 7, 9, 12 |
| Wilhelm Pfeffer | 1877: một lớp màng mỏng trong bình đất sét, và áp suất tác dụng lên nó | 11 |
| Louis Cailletet, Raoul Pictet | 1877: oxygen thành sương mù và thành chất lỏng, bằng hai cách trong cùng một tháng | 8 |
| François-Marie Raoult | những năm 1880: dung dịch đông đặc ở nhiệt độ thấp hơn bao nhiêu; 1887: áp suất ở trên nó | 10, 11 |
| Jacobus van 't Hoff | 1885 đến 1887: chất tan tuân theo định luật của chất khí | 11, 13 |
| Svante Arrhenius | 1887: các ion đã tự do trước khi có dòng điện | 11 |
| Jan von Zawidzki | 1900: áp suất của từng chất ở trên một hỗn hợp | 10 |
| Fritz Haber, Robert le Rossignol | từ 1904, và từ 1908: cân bằng của ammonia, rồi ammonia dưới áp suất | 13 |
| Gilbert Lewis | 1907: hoạt độ | 10 |
| Nathan Osborne và các cộng sự | 1913: khối lượng riêng của 24 hỗn hợp cồn và nước | 7 |
| Harmon Morse | 1914: áp suất của nước đường, trong những bình không nứt | 11 |
| H. C. Dickinson | 1915: nhiệt của một thứ bột khi cháy, cho mọi phòng thí nghiệm khác | 3 |
| Alfred Larson, R. L. Dodge | 1923: phần trăm ammonia ở sau một cái ống nóng | 13 |
| Linus Pauling | 1935: đếm các cách nằm của hydrogen trong nước đá | 5 |
| William Giauque | 1936, cùng John Stout: entropy của nước đá, từ 15 K trở lên | 5 |
| Ralph Fowler, Edward Guggenheim | 1939: chữ "thứ không" | 1 |
| Harold Ellingham | 1944: các đường của nhiều oxide trên một tấm bản đồ | 14 |
| Donald Wagman và các cộng sự | 1945: các bảng $K$ cho những chất khí làm từ than | 12 |
| George Furukawa, Robert McCoskey, Gerard King | 1951: nhiệt dung của benzoic acid, xuống đến chỗ rất lạnh | 5 |

Đây là những người đàn ông ở châu Âu và Bắc Mĩ. Điều đó cho biết thời ấy ai được làm việc trong phòng thí nghiệm, và sách đã giữ lại tên của ai. Nó không cho biết ai làm được việc này.
