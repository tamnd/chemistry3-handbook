---
title: Hai việc cùng một lúc
source: content/I1-main-group-chemistry/03-redox-maps-of-an-element/01-two-things-at-once.md
source_hash: 1c1437a2
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước có hoà tan nhiều chlorine thì có màu lục nhạt. Nó đứng trong một cái chai đậy kín ở phòng thí nghiệm, và không ai ngửi nó. Nếu bạn đếm các phân tử chlorine trong đó, sẽ thấy thiếu một ít. Lượng khí đã đi vào nhiều hơn lượng đang có mặt.

## Chlorine đã đi đâu {#sec:fro-where-it-went}

Phần bị thiếu đã gặp nước:
$$ \ce{Cl2(aq) + H2O <=> H+(aq) + Cl-(aq) + HClO(aq)}. $$ {#eq:fro-chlorine-water}
Bên phải có hai dạng chứa chlorine. Một là ion chloride, bạn đã quen từ muối ăn. Dạng kia là hypochlorous acid (axit hipoclorơ), một nguyên tử chlorine mang nhóm OH. @fig:fro-three-views đặt cái chai, các hạt và phương trình cạnh nhau.

::: figure fig:fro-three-views {fig=i1-03-three-views-chlorine-water width=1}
Chlorine trong nước, ba cách nhìn. Các hạt không vẽ đúng tỉ lệ, và phần lớn nước đã được bỏ bớt. Mũi tên chỉ cả hai chiều, vì phản ứng dừng lại trước khi hết chlorine.
:::

Bây giờ hãy đếm electron. Trong $\ce{Cl2}$ mỗi nguyên tử có số oxi hoá 0. Trong $\ce{Cl-}$ số đó là −1, vậy nguyên tử này đã nhận một electron. Trong $\ce{HClO}$, cặp electron giữa Cl và O thuộc về oxygen, và chlorine có +1. Nguyên tử này đã cho một electron. Hai nguyên tử vốn giống hệt nhau. Chúng ở trong cùng một phân tử. Một nguyên tử đi xuống và nguyên tử kia đi lên, như @fig:fro-up-and-down cho thấy.

::: figure fig:fro-up-and-down {fig=i1-03-up-and-down-at-once width=0.9}
Một phân tử, hai số phận. Electron mà nguyên tử chlorine này cho chính là electron mà nguyên tử kia nhận.
:::

Trong phần lớn các phản ứng oxi hoá khử, hai nguyên tố chia nhau công việc. Một bên cho electron và bên kia nhận. Ở đây một nguyên tố làm cả hai việc.

::: definition def:fro-disproportionation (Sự tự oxi hoá khử) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **sự tự oxi hoá khử**, một dạng của một nguyên tố biến thành hai dạng khác. Ở một dạng, nguyên tố có số oxi hoá cao hơn lúc trước, và ở dạng kia có số thấp hơn.
:::

Muốn biết một phản ứng có thuộc loại này không, hãy làm sổ sách. Viết số oxi hoá lên trên nguyên tố ở cả hai vế, mỗi sản phẩm một lần. @fig:fro-bookkeeping làm việc đó cho chai nước chlorine. Số electron đi lên và số electron đi xuống phải bằng nhau.

::: figure fig:fro-bookkeeping {fig=i1-03-bookkeeping-of-one-element width=0.95}
Sổ sách của chlorine, hydrogen và oxygen trong @eq:fro-chlorine-water. Hydrogen và oxygen giữ nguyên số của mình. Chlorine có mặt ở cả hai cột.
:::

Bạn đã gặp chuyện này rồi, chỉ là chưa có tên. Trong một cốc hydrogen peroxide (hiđro peoxit), phân tử này lấy electron của phân tử bên cạnh, và cả hai kết thúc thành nước và oxygen (@sec:ele-two-rungs). Trong peroxide, oxygen có −1. Nó đi xuống −2 và đi lên 0.

## Bao nhiêu phần? {#sec:fro-how-much}

"Một phần biến đổi" là câu trả lời nghèo nàn. Bảng năng lượng Gibbs có câu trả lời hay hơn.

::: example ex:fro-chlorine-in-water (Chlorine trong nước sạch)
Các năng lượng Gibbs tạo thành ở 25 °C, tính bằng kJ/mol, là: $\ce{Cl2(aq)}$ +6,94; $\ce{H2O}$ −237,129; $\ce{Cl-}$ −131,228; $\ce{HClO}$ −79,9; và số không cho $\ce{H+}$ [@wagman1982]. Vậy với @eq:fro-chlorine-water
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
$$ \Delta G^\circ = (\qty{-131.228}{} - \qty{79.9}{}) - (\qty{6.94}{} - \qty{237.129}{}) = \qty{+19.06}{kJ/mol}, $$
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
$$ K = \mathrm{e}^{-\qty{19060}{}/(\qty{8.314}{} \times \qty{298.15}{})} = \qty{4.6e-4}{}. $$
Hằng số nhỏ, vậy mà vẫn có một phần chlorine phản ứng, vì lúc đầu vế phải chưa có gì. Giả sử nước chứa $c = \qty{0.09}{mol/L}$ trước khi có chuyện gì xảy ra. Đó là khoảng lượng mà nước nhận được từ khí chlorine ở áp suất thường. Nếu $x$ trong số đó đã biến đổi thì mỗi sản phẩm có $x$:
$$ \frac{x^3}{c - x} = K. $$
Hãy thử vài giá trị. Với $x = \qty{0.030}{}$ thì vế trái là $\qty{4.5e-4}{}$, gần đúng rồi. Vậy $x = \qty{0.030}{mol/L}$, và 33 phần trăm chlorine đã biến đổi.
:::

Một phần ba. Bạn có đoán như vậy không? Nhiều người chờ đợi tất cả hoặc không có gì. Một cân bằng thì thích dừng ở khoảng giữa.

Bây giờ hãy thêm nước, thêm nữa. Phần đã biến đổi lớn lên, và lớn nhanh:

| Chlorine trong nước, mol/L | Phần đã biến đổi |
| --: | --: |
| 0,09 | 33 % |
| 0,05 | 46 % |
| 0,01 | 86 % |
| 0,001 | 99,8 % |

::: figure fig:fro-share {fig=i1-03-share-that-turned width=0.9}
Phần chlorine hoà tan đã biến thành chloride và hypochlorous acid, trong nước không có gì khác. Trên trục, mỗi bước sang trái có ít chlorine hơn mười lần. Tính với $K = \qty{4.58e-4}{}$.
:::

Hãy nhìn @fig:fro-share từ phải sang trái. Vì sao dung dịch loãng hơn lại biến đổi nhiều hơn? Ở vế trái của phương trình có một hạt hoà tan, ở vế phải có ba. Khi có nhiều chỗ, bên nhiều hạt hơn sẽ thắng (@sec:far-part-split). Nước máy có ít chlorine hơn 0,001 mol/L rất nhiều. Vì thế trong đó hầu như không còn phân tử $\ce{Cl2}$ nào, và cái mà nhà máy nước đếm là "chlorine" thật ra là thứ khác. Chúng ta sẽ trở lại chuyện này ở @sec:the-map-tilts-with-ph.

::: remark rem:fro-both-ways (Mũi tên có hai đầu)
@eq:fro-chlorine-water cũng chạy từ phải sang trái. Chloride và hypochlorous acid, cùng với $\ce{H+}$, cho chlorine và nước. Theo chiều này, hai dạng của một nguyên tố gặp nhau ở giữa, và chuyện đó cũng có một cái tên dài: comproportionation, chiều ngược của sự tự oxi hoá khử. Trong chương này, đó là chiều quan trọng hơn. Lời cảnh báo trên chai nói về chính nó.
:::

## Một nguyên tố trên cầu thang {#sec:fro-staircase}

Chlorine không dừng ở +1. @fig:fro-staircase có những dạng mà chúng ta cần, mỗi dạng đứng trên bậc của số oxi hoá của nó.

::: figure fig:fro-staircase {fig=i1-03-element-staircase width=1}
Cầu thang của chlorine trong nước. Thêm một nguyên tử oxygen là thêm một cặp electron bị lấy khỏi chlorine, và số oxi hoá tăng thêm hai. Ở bậc nào mà trong nước người ta biết cả acid lẫn ion của nó thì cả hai đều đứng trên bậc ấy.
:::

| Số | Trong acid | Trong base | Tên |
| --: | --- | --- | --- |
| −1 | $\ce{Cl-}$ | $\ce{Cl-}$ | chloride |
| 0 | $\ce{Cl2}$ | $\ce{Cl2}$ | chlorine |
| +1 | $\ce{HClO}$ | $\ce{ClO-}$ | hypochlorous acid, hypochlorite (hipoclorit) |
| +3 | $\ce{HClO2}$ | $\ce{ClO2-}$ | chlorous acid (axit clorơ), chlorite (clorit) |
| +5 | $\ce{ClO3-}$ | $\ce{ClO3-}$ | chlorate (clorat) |
| +7 | $\ce{ClO4-}$ | $\ce{ClO4-}$ | perchlorate |

Cầu thang có một bậc thấp nhất và một bậc cao nhất. Ion chloride đã nhận hết số electron mà lớp của nó chứa được, nên nó chỉ có thể đi lên. Perchlorate, theo sổ sách của chúng ta, đã giao cả bảy electron lớp ngoài cho oxygen, nên nó chỉ có thể đi xuống. Muốn tự oxi hoá khử thì phải có một bậc ở trên và một bậc ở dưới. Hai đầu cầu thang đều không có đủ cả hai.

Có đôi lời về các bậc trên. Trong cuốn sách này, các dạng từ +3 đến +7 là những điểm trên một tấm bản đồ: một con số, một hình dạng, một năng lượng. Có dạng rất nguy hiểm khi cầm đến. Sách không chỉ lối nào dẫn đến chúng, và chỗ nào một trang im lặng về điều này thì đó là im lặng có chủ ý.

::: check chk:two-things-at-once
Bốn phản ứng:

| | |
| --- | --- |
| A | $\ce{2 H2O2 -> 2 H2O + O2}$ |
| B | $\ce{Cl2 + 2 Br- -> 2 Cl- + Br2}$ |
| C | $\ce{CaCO3 + CO2 + H2O -> Ca^2+ + 2 HCO3-}$ |
| D | $\ce{2 Cu+ -> Cu + Cu^2+}$ |

1. Trong phản ứng nào có một nguyên tố vừa đi lên vừa đi xuống? Hãy viết các số oxi hoá.
2. Một bình nước chlorine đậy kín có 0,01 mol/L, và 86 phần trăm đã biến đổi. Trong ý nghĩ, bạn thêm vào một lượng nước sạch nhiều đúng bằng thế. Phần đã biến đổi tăng hay giảm?
3. Vì sao cả $\ce{Cl-}$ lẫn $\ce{ClO4-}$ đều không thể tự oxi hoá khử?
4. Trong A, oxygen của $\ce{H2O2}$ đi từ −1 xuống −2 và lên 0. Có bao nhiêu electron chuyển từ phân tử này sang phân tử kia?
:::

Sáu dạng của một nguyên tố, và hai dạng bất kì đều có thể đứng chung trong một phương trình. Không ai muốn học thuộc hết chừng ấy. Trong một cuốn sách năm 1938, một nhà hoá học đã xếp tất cả lên một hàng [@dutton2021].
