---
title: Chất rắn và dung dịch
source: content/P3-chemical-thermodynamics/12-the-balance-point/04-solids-and-solutions.md
source_hash: df2d88d9
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người để những tinh thể copper(II) sulfate màu xanh lam trong một cái đĩa hở. Trong một căn hầm ẩm, chúng xanh mãi nhiều năm. Trong một căn phòng sưởi ấm vào mùa đông, chúng từ từ có một lớp vỏ nhạt màu. Không có giọt nước nào chảy ra, và không ai đun chúng. Làm sao các tinh thể biết không khí khô đến đâu?

Copper(II) sulfate làm hại mắt, có hại nếu nuốt phải, và không được đổ xuống cống. Vậy những tinh thể này phải ở trong lọ đậy kín có nhãn, trong phòng thí nghiệm của trường, còn ở đây chúng chỉ có trên giấy.

Chúng cân bằng với hơi nước, và hằng số của cân bằng ấy chứa cả chất rắn lẫn một chất khí. Vậy ta phải biết trong $K$, một chất rắn được tính là bao nhiêu.

## Cái gì được tính là một {#sec:ext-solids}

Quy tắc cho $K$ đến từ $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$. Nếu một chất có giá $\mu^\circ_\mathrm{B}$ dù quanh nó có chuyện gì, thì $RT\ln a_\mathrm{B}$ bằng không, và $a_\mathrm{B}$ là 1. Thừa số 1 không hiện ra trong một tích.

Khi nào thì như thế? Một chất rắn tinh khiết hay một chất lỏng tinh khiết ở 1 bar *chính là* đang ở trạng thái chuẩn của nó. Một mẩu vụn của nó có cùng $\mu$ như cả một ngọn núi, vì $\mu$ là giá của một mol. Nếu áp suất không phải 1 bar thì giá dời đi $V_\mathrm{m}\,\Delta p$. Với nước, đó là 1,8 J/mol cho mỗi bar, chưa đến một phần nghìn của $RT$. Vậy ở gần áp suất thường, ta ghi 1 cho nó rồi không nghĩ đến nữa.

@fig:ext-what-counts-one đặt tám trường hợp lên một trục.

::: figure fig:ext-what-counts-one {fig=p3-12-what-counts-one width=1}
Hoạt độ của tám thứ. Ba thứ không phải là 1, và hai thứ ở gần 1.
:::

Nước trong một dung dịch loãng không tinh khiết, nhưng gần như thế. Trong một dung dịch có 0,1 mol/L đường, 998 trong 1000 hạt là nước, và hoạt độ của nó là 0,998. Trong nước biển, nó vào khoảng 0,98. Như vậy vẫn đủ gần cho phần lớn các phép tính. Trong mật ong thì không, và Chương 10 phải làm tiếp. Đồng trong một đồng xu bằng đồng thiếc không phải là đồng tinh khiết. Đó là một hỗn hợp, dù ở thể rắn, và nó không được tính là 1.

Một chất rắn rời khỏi công thức, nhưng nó không rời khỏi bình. Nó phải *có mặt*. Nếu mẩu vụn cuối cùng đã hết thì phương trình của nó không còn vế trái nữa, và cân bằng cũng mất.

## Oxygen trên một oxide {#sec:ext-oxide}

Khi nóng, đồng sẫm màu lại trong không khí. Nó nhận oxygen, và trước tiên một oxide màu đỏ được tạo thành, $\ce{Cu2O}$. Có thể đảo chiều việc này để oxide trả oxygen lại không?

::: example ex:ext-copper-oxide (Trên một oxide màu đỏ có bao nhiêu oxygen?)
Hệ là $\ce{Cu2O}$ và đồng trong một bình kín ở 1000 K, và trong bình không có gì khác. Chất rắn nhả oxygen ra cho đến khi có cân bằng. Áp suất của oxygen là bao nhiêu?

Hãy viết phản ứng và hằng số của nó. Cả hai chất rắn đều tinh khiết và được tính là 1:
$$ \ce{2Cu2O(s) <=> 4Cu(s) + O2(g)}, \qquad K = \frac{p(\ce{O2})}{p^\circ}. $$
<!-- chb:allow N007 the value at 1000 K is from the tables named in the line before -->
Các bảng cho −95,5 kJ/mol cho sự tạo thành $\ce{Cu2O}$ ở 1000 K [@robie1995]. Phản ứng làm ngược việc ấy hai lần, nên $\Delta G^\circ = \qty{+191.0}{kJ/mol}$, và
<!-- chb:allow N007 the value at 1000 K is from the tables named in the line before -->
$$ \ln K = -\frac{\qty{191.0}{}}{\qty{8.314}{}} = -\qty{22.97}{}, \qquad p(\ce{O2}) = \qty{1.1e-10}{bar}. $$

*Cách thứ hai.* Hãy hỏi các giá. Oxygen ở áp suất $p$ có giá $RT\ln(p/p^\circ)$, vì một nguyên tố ở 1 bar có giá bằng không. Nó phải rẻ bằng đúng 191,0 kJ/mol mà kim loại trả cho nó. Vậy $8{,}314\,\ln(p/p^\circ) = -191{,}0$, và đó vẫn là phương trình ấy. Kim loại và oxide định giá cho oxygen, và chất khí phải theo giá đó.
:::

Đó là một áp suất mà một máy bơm chân không tốt đạt tới được. Nếu máy bơm hút oxygen đi nhanh hơn lúc nó thoát ra thì oxide biến thành kim loại. Nếu có nhiều oxygen hơn, như trong không khí với 0,21 bar, thì kim loại biến thành oxide. Ở đúng $1{,}1 \times 10^{-10}$ bar, cả hai đều có thể ở lại.

Các bảng cho phép làm cùng phép tính ấy với các kim loại khác và các nhiệt độ khác (@fig:ext-oxygen-over-oxides).

::: figure fig:ext-oxygen-over-oxides {fig=p3-12-oxygen-over-oxides width=1}
Áp suất của oxygen cân bằng với một kim loại và oxide của nó. Ở trên một đường, kim loại biến thành oxide, ở dưới đường ấy, oxide biến thành kim loại. Tính từ các bảng [@robie1995]. Đường của sắt nối $\ce{Fe2O3}$ với kim loại trên giấy. Trong một lò thật, giữa hai chất này còn có các oxide khác của sắt.
:::

Với nhôm ở 1000 K, con số ấy là $4 \times 10^{-48}$ bar. Một áp suất như thế nghĩa là gì? Một phân tử $\ce{O2}$ sẽ có cho riêng mình một hình lập phương cạnh 33 000 km, rộng hơn hai lần Trái Đất. Không bình nào chứa một chất khí như vậy, và không áp kế nào đọc được nó. Thế nhưng con số này không vô nghĩa. Nó là giá của oxygen, viết bằng một đơn vị khác: −908 kJ cho một mol. Thứ nào nhận oxygen ở một giá còn thấp hơn thì lấy được oxygen từ nhôm. Chương 14 biến chuyện này thành một cuộc mua bán.

Hãy nhìn xem các đường chạy thế nào. Đường nào cũng đi lên theo nhiệt độ, vậy oxide càng nóng thì càng dễ buông oxygen ra. Lí do ở Chương 13.

## Một muối giữ cho không khí khô {#sec:ext-dry-box}

Bây giờ đến các tinh thể màu xanh lam. Công thức của chúng là $\ce{CuSO4*5H2O}$. Nước trong đó nằm ở những chỗ cố định, và nó đi ra theo từng bậc: năm, ba, một, không.

::: example ex:ext-blue-salt (Độ ẩm trên copper(II) sulfate màu xanh lam)
Hệ là một hộp kín ở 25 °C có muối màu xanh lam, muối có ba nước, và không khí. Bậc đầu tiên là
$$ \ce{CuSO4*5H2O(s) <=> CuSO4*3H2O(s) + 2H2O(g)}, \qquad K = \left(\frac{p(\ce{H2O})}{p^\circ}\right)^{2}. $$
Trong hộp có độ ẩm bao nhiêu?

Một bảng cũ cho các năng lượng Gibbs tạo thành, tính bằng kilôcalo trên mol [@wagman1968; @wagman1969]. Muối có năm nước có −449,344 và muối có ba nước −334,65. Hơi nước có −54,634 và nước lỏng −56,687. Với hai mol hơi nước
<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
$$ \Delta G^\circ = -\qty{334.65}{} - 2 \times \qty{54.634}{} + \qty{449.344}{} = \qty{5.426}{kcal/mol} = \qty{22.70}{kJ/mol}. $$
<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
$$ \ln K = -\frac{\qty{22.70}{}}{\qty{2.479}{}} = -\qty{9.158}{}, \qquad \frac{p(\ce{H2O})}{p^\circ} = \sqrt{K} = \mathrm{e}^{-\qty{4.579}{}} = \qty{0.0103}{}. $$

<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
Không khí đầy hơi nước khi nước lỏng cân bằng với nó. Với bước đó, $\Delta G^\circ = 56{,}687 - 54{,}634 = \qty{2.053}{kcal/mol} = \qty{8.59}{kJ/mol}$, và từ đó có 0,0313 bar. Vậy độ ẩm trong hộp là $0{,}0103/0{,}0313 = 0{,}33$, tức là 33 phần trăm.

*Cách thứ hai.* So hơi nước với riêng nước lỏng thôi. Muối bán một mol nước với giá $22{,}70/2 = \qty{11.35}{kJ}$, còn nước lỏng bán với giá 8,59. Hiệu là 2,76 kJ/mol, và $\mathrm{e}^{-2{,}76/2{,}479} = 0{,}33$.
:::

Vậy là giải thích được căn hầm và căn phòng sưởi ấm. Trên 33 phần trăm, muối có năm nước vẫn xanh. Dưới mức ấy, muối nhả nước ra, và lớp vỏ là một muối có ít nước hơn. Bước này vẫn có thể chậm, vì nước phải tìm được lối ra khỏi tinh thể.

Trong một hộp kín, cũng điều ấy hoạt động như một *bộ ổn nhiệt, nhưng cho nước*. Hãy nghĩ đến một hộp có cả hai muối mà ai đó mở ra vào một ngày ẩm. Không khí mang vào một ít hơi nước, muối có ba nước nhận lấy, và độ ẩm trở về 33 phần trăm. Vào một ngày khô thì muối kia cho ra. Chừng nào cả hai còn đó, áp suất không thể dời đi, vì một con số $K$ ấn định một áp suất. Chỉ khi một trong hai muối đã hết thì độ ẩm mới trôi đi (@fig:ext-drying-over-a-salt).

::: figure fig:ext-drying-over-a-salt {fig=p3-12-drying-over-a-salt width=1}
Một hộp kín ở 25 °C với muối màu xanh lam và muối có ba nước. Hơi nước đi vào thì được nhận lấy, và hơi nước thiếu thì được trả lại. Đây là hình vẽ với các con số tính ra.
:::

Bạn có để ý rằng đây không phải là chuyện tất cả hoặc không gì cả của @sec:ext-no-valley không? Ở đó, một pit-tông giữ chất khí ở áp suất cố định, nên giá của chất khí cố định. Ở đây, chất khí có *thể tích* cố định. Áp suất của nó tăng khi muối nhả nước, và giá tăng theo cho đến khi hai bên bằng nhau. Ở thể tích không đổi, chính năng lượng Helmholtz mới giảm chứ không phải năng lượng Gibbs. Nhưng độ dốc của nó dọc con đường vẫn là tổng của các giá $\sum\nu_\mathrm{B}\mu_\mathrm{B}$, vì $\mathrm{d}A = \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$ ở $T$ và $V$ không đổi. Vậy ở đây $\Delta G = 0$ cũng là điều kiện cân bằng, và $K$ là cùng một số.

## Acid trong cốc {#sec:ext-carbonic}

Trở lại với nước có gas. Với $\ce{CO2(aq) + H2O(l) <=> H2CO3(aq)}$, nước được tính là 1, còn hai chất tan được tính bằng nồng độ của chúng:
$$ K = \frac{[\ce{H2CO3}]}{[\ce{CO2}]}. $$

::: example ex:ext-carbonic-acid (Một trong 589)
Hệ là nước ở 25 °C đang cân bằng với $\ce{CO2}$ ở 1 bar. Nó giữ 0,033 mol/L khí hoà tan. Một bài báo năm 1960, được một bài tổng quan năm 2024 trích lại, có tỉ số $[\ce{CO2}]/[\ce{H2CO3}] = 588$ [@dolago2024]. $\Delta G^\circ$ bằng bao nhiêu, và ở đó có bao nhiêu acid?

<!-- chb:allow N007 the number comes from a measured ratio, not from a table of Gibbs energies -->
$$ \Delta G^\circ = -RT\ln\frac{1}{588} = \qty{2.479}{} \times \qty{6.377}{} = \qty{+15.8}{kJ/mol}. $$
Trong 589 phân tử có một phân tử là $\ce{H2CO3}$. Vậy $[\ce{H2CO3}] = 0{,}033/589 = \qty{5.6e-5}{mol/L}$, tức là $3{,}4 \times 10^{19}$ phân tử trong một lít.

*Cách thứ hai.* Hãy nhìn độ dốc lúc đầu. Khi có một $\ce{H2CO3}$ giữa $10^6$ phân tử $\ce{CO2}$, $\Delta G = 15{,}8 + 2{,}479\ln 10^{-6} = \qty{-18.4}{kJ/mol}$. Đó là một dốc xuống rất đứng. Vậy acid phải được tạo thành, và việc đó dừng lại khi logarit đã ăn hết 15,8.
:::

@fig:ext-carbonic-acid-share cho thấy nó hiếm đến đâu.

::: figure fig:ext-carbonic-acid-share {fig=p3-12-carbonic-acid-share width=1}
Carbon dioxide hoà tan và carbonic acid cân bằng với nhau ở 25 °C: 588 trên 1. Mỗi chấm là một phân tử, và nước thì không được vẽ.
:::

Đó là câu trả lời cho trang mở đầu. Bước này lên dốc với một mol mỗi chất ở 1 mol/L, và xuống dốc trong cốc, nơi acid còn hiếm.

Bây giờ bạn có thể hỏi, ít acid như thế sao làm nước chua được. Nó cho proton rất dễ dàng. Tập P2 đã đếm toàn bộ khí hoà tan như thể đó là acid, và dùng $\mathrm{p}K_\mathrm{a} = 6{,}37$ (@sec:pro-two-steps). Nhưng trong 589 phân tử chỉ có một là phân tử acid. Nếu số ít ấy làm hết mọi việc thì mỗi phân tử phải mạnh gấp 589 lần mức trung bình:
$$ \mathrm{p}K_\mathrm{a}(\ce{H2CO3}) = \qty{6.37}{} - \log_{10} 589 = \qty{6.37}{} - \qty{2.77}{} = \qty{3.60}{}. $$
Carbonic acid là một acid mạnh hơn ethanoic acid trong giấm, acid có 4,76. Một thí nghiệm với những chớp sáng đã nhìn vào chính acid này trong khoảng thời gian ngắn mà nó tồn tại, và tìm được $3{,}45 \pm 0{,}15$ [@dolago2024]. Hai giá trị khớp nhau trong phạm vi sai số. @fig:ext-two-ways-to-count-an-acid làm phép tính cho chiếc cốc theo cả hai cách.

::: figure fig:ext-two-ways-to-count-an-acid {fig=p3-12-two-ways-to-count-an-acid width=1}
Hai cách ghi sổ cho một cốc nước dưới 1 bar $\ce{CO2}$. Một cách đếm khí hoà tan như một acid yếu, cách kia chỉ đếm $\ce{H2CO3}$. pH thì như nhau.
:::

Theo cách nào, $[\ce{H+}]$ cũng ra $\qty{1.2e-4}{mol/L}$, pH 3,9. Đó không phải là tình cờ. Tính theo logarit, hằng số của hai bước cộng lại thành hằng số của cả đoạn, và pH chỉ thấy cả đoạn. Vậy bạn cứ dùng 6,37. Chỉ đừng gọi nó là độ mạnh của $\ce{H2CO3}$.

$\ce{CO2}$ có đi qua $\ce{H2CO3}$ trên đường đến $\ce{HCO3-}$ không, hay nó nhận $\ce{OH-}$ ngay lập tức? Bài tổng quan nói rằng chuyện này vẫn đang được bàn cãi, và các hằng số không giải quyết được nó [@dolago2024]. Điều đó hợp với điều ta thấy ở @sec:ext-table. Chứng minh không biết gì về lối đi. Một thung lũng có một đáy, dù người đi bộ theo lối nào. Nếu bạn cần biết lối đi, hãy hỏi các tốc độ.

## Cùng một hỗn hợp, khác giá khởi đầu {#sec:ext-standard-states}

Tập P2 đã cho $\ce{N2O4}$ tách thành $\ce{NO2}$, một khí độc, hàn kín trong thuỷ tinh. Phản ứng có $\Delta G^\circ = \qty{+4.73}{kJ/mol}$ và $K = 0{,}148$. Giả sử một đồng nghiệp đo các khí bằng mol/L và lấy 1 mol/L làm trạng thái chuẩn. Một khí lí tưởng có 1 mol/L ở 25 °C thì có áp suất $c^\circ RT = \qty{24.8}{bar}$. Vậy mỗi áp suất riêng phần tính bằng bar lớn gấp 24,8 lần con số tính bằng mol/L. Phản ứng $\ce{N2O4 <=> 2NO2}$ biến một thành hai, và do đó
$$ K_p = \frac{(\qty{24.8}{}\,c_{\ce{NO2}})^2}{\qty{24.8}{}\,c_{\ce{N2O4}}} = \qty{24.8}{}\,K_c, \qquad K_c = \frac{\qty{0.148}{}}{\qty{24.8}{}} = \qty{0.0060}{}. $$
Người đồng nghiệp sẽ nói $\Delta G^\circ = -2{,}479 \times \ln 0{,}0060 = \qty{+12.7}{kJ/mol}$, còn ta nói +4,73. Ai đúng? @fig:ext-solution-or-gas đặt hai bên cạnh nhau.

::: figure fig:ext-solution-or-gas {fig=p3-12-solution-or-gas width=1}
Một bình cầu có $\ce{N2O4}$ và $\ce{NO2}$ ở 25 °C, mô tả từ hai trạng thái chuẩn. Các hàng trên khác nhau. Các hàng mà một dụng cụ có thể kiểm tra thì khớp nhau.
:::

Cả hai đều đúng. Họ đứng ở hai giá khởi đầu khác nhau, nên các thương số của họ cũng khác nhau, và $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ ra cùng một số cho mỗi hỗn hợp. Một $\Delta G^\circ$ không kèm trạng thái chuẩn thì chẳng nói lên điều gì. Nếu một phản ứng tạo ra số phân tử khí bằng số nó dùng thì các thừa số 24,8 khử nhau, và chọn cách nào cũng vậy. Với phản ứng khí than ướt, bạn dùng bar hay mol trên lít đều được.

::: check chk:solids-and-solutions
1. @fig:ext-check-write-k có năm phản ứng, mỗi phản ứng với một biểu thức cho $K$. Ba biểu thức đúng. Hai biểu thức nào sai, và vì sao?
2. Chiếc hộp trong @fig:ext-drying-over-a-salt được cho thêm, mỗi muối nhiều gấp đôi. Độ ẩm ra sao?
3. Đồng nằm ở 1000 K trong argon còn lẫn $10^{-6}$ bar oxygen. Nó sẽ thế nào?
4. Trong chiếc hộp có muối, sau một tuần bạn thấy độ ẩm 60 phần trăm. Hãy đưa ra hai cách giải thích.
:::

::: figure fig:ext-check-write-k {fig=p3-12-check-write-k width=1}
Dùng cho câu 1. Năm phản ứng và năm biểu thức. Áp suất tính bằng bar và nồng độ tính bằng mol/L, cả hai đều viết không kèm đơn vị.
:::
