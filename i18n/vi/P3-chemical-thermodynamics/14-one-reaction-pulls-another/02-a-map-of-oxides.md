---
title: Tấm bản đồ của các oxide
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/02-a-map-of-oxides.md
source_hash: 9bc2d18c
translator: agent:vi-2026-12
reviewed_by: ""
---

Với thiếc, ta đã cộng hai con số. Với mười oxide và sáu nhiệt độ thì đó sẽ là một buổi tối dài. Năm 1944, Harold Ellingham ở London có một ý hay hơn: vẽ tất cả lên một tờ giấy [@ellingham1944]. Mẹo ở đây là cho mọi đường cùng một chất chung với cùng một lượng.

## Cùng một mol oxygen {#sec:cou-same-mole}

Hãy viết mỗi phản ứng sao cho kim loại *lấy vào* đúng 1 mol $\ce{O2}$:

$$ \ce{2Zn + O2 -> 2ZnO}, \qquad \ce{4/3 Al + O2 -> 2/3 Al2O3}, \qquad \ce{Sn + O2 -> SnO2}. $$

Các phân số trông kì cục, nhưng chúng làm được một việc tốt. Hãy lấy hai phương trình bất kì trong số này và trừ cho nhau. Lần nào oxygen cũng mất đi, không phải nhân với gì trước.

::: definition def:cou-ellingham (Giản đồ Ellingham) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giản đồ Ellingham** cho thấy $\Delta G^\circ$ theo nhiệt độ của những phản ứng mà mỗi phản ứng lấy vào 1 mol $\ce{O2}$. Mỗi nguyên tố có đường của mình. Mọi chất khí có áp suất \const{p_std}, tức là 1 bar.
:::

Đây là các con số, tính từ một báo cáo của Cục Khảo sát Địa chất Hoa Kỳ [@robie1995]. Oxide đồng của chương này là thứ màu đỏ, $\ce{Cu2O}$. Thứ màu đen, $\ce{CuO}$, có nhiều oxygen gấp đôi cho mỗi nguyên tử đồng, và khi đủ nóng thì nó thành thứ màu đỏ.

| 1 mol $\ce{O2}$ đi vào | 298 K | 600 K | 800 K | 1000 K | 1200 K | 1400 K |
| --- | --- | --- | --- | --- | --- | --- |
| 2 $\ce{Cu2O}$ | −295,6 | −249,8 | −220,0 | −191,0 | −162,4 | −132,4 |
| 2 $\ce{PbO}$ | −377,8 | −318,6 | −277,8 | −238,0 | | |
| 2/3 $\ce{Fe2O3}$ | −496,3 | −442,4 | −408,3 | −375,2 | −342,1 | −309,2 |
| 2 $\ce{Fe_{0.947}O}$ | −489,8 | −449,2 | −423,6 | −398,0 | −371,8 | −345,6 |
| $\ce{SnO2}$ | −515,8 | −452,3 | −409,4 | −367,3 | −325,9 | −285,1 |
| 2 $\ce{ZnO}$ | −640,8 | −580,4 | −538,8 | −495,4 | −448,4 | −366,8 |
| 2/3 $\ce{Al2O3}$ | −1054,9 | −991,5 | −949,9 | −907,7 | −863,5 | −819,7 |
| 2 $\ce{MgO}$ | −1138,6 | −1073,4 | −1030,6 | −986,6 | −940,4 | −887,8 |
| 2 $\ce{CO}$ | −274,2 | −328,4 | −364,4 | −399,8 | −434,6 | −469,2 |
| $\ce{CO2}$ | −394,4 | −395,2 | −395,6 | −395,9 | −396,1 | −396,2 |

Mọi giá trị tính bằng kJ cho 1 mol $\ce{O2}$. Hai ô trống nằm ở trên điểm nóng chảy của $\ce{PbO}$, nơi bản báo cáo dừng lại. Công thức lạ $\ce{Fe_{0.947}O}$ không phải là lỗi, và dấu chấm trong đó là dấu phẩy thập phân của ta. Oxide giữ sắt với hai điện tích lúc nào cũng có vài chỗ trống trong tinh thể, cứ khoảng hai mươi chỗ thì một chỗ trống. Tên của nó là wüstite, và bản báo cáo đã đo chất rắn có thật. Các oxide của chì là chất độc, và ở đây chúng chỉ là những con số.

@fig:cou-ellingham-turn là tấm bản đồ. Ở cao trên bản đồ là những kim loại giữ oxygen yếu. Ở tít dưới là những kim loại giữ nó chặt. Đồng ở trên cùng và magnesium ở dưới cùng.

::: figure fig:cou-ellingham-turn {fig=p3-14-ellingham-turn width=1 interactive=ellingham-turn}
Tấm bản đồ của các oxide. Mỗi đường là một phản ứng lấy vào 1 mol $\ce{O2}$, với mọi chất khí ở 1 bar. Tính từ các bảng của [@robie1995].
:::

## Vì sao các đường đi lên {#sec:cou-why-rise}

Gần như mọi đường đều đi lên, và gần như song song với nhau. Độ dốc nói vì sao. Với mỗi chất, $G$ thay đổi theo nhiệt độ một lượng $-S$ cho mỗi kelvin. Cộng lại cho cả phản ứng thì được

$$ \frac{\mathrm{d}\,\Delta G^\circ}{\mathrm{d}T} = -\Delta S^\circ. $$ {#eq:cou-slope}

Một kim loại rắn lấy vào một chất khí và tạo ra một chất rắn. Một mol khí biến mất, và mang theo phần lớn entropy của nó, 205 J/K với $\ce{O2}$ ở 298 K. Hai chất rắn có ít entropy, và gần bằng nhau. Vậy $\Delta S^\circ$ ở gần −200 J/K với hầu hết kim loại, và đường đi lên khoảng 0,2 kJ cho mỗi kelvin (@fig:cou-slope-of-an-oxide). Độ cao của một đường tuỳ vào kim loại. Độ dốc thì tuỳ vào chất khí bị mất.

::: figure fig:cou-slope-of-an-oxide {fig=p3-14-slope-of-an-oxide width=1}
Bên trái: entropy trước và sau khi 2 mol kẽm lấy vào 1 mol $\ce{O2}$ ở 298 K. Bên phải: phần mất đi là độ dốc của đường.
:::

::: example ex:cou-slopes (Một độ dốc, tìm hai lần)
Hệ là 2 mol kẽm và 1 mol $\ce{O2}$, chúng thành 2 mol $\ce{ZnO}$ ở áp suất không đổi. Ở 298 K, đường dốc bao nhiêu?

*Từ các entropy.* Bản báo cáo có 43,20 cho $\ce{ZnO}$, 41,63 cho kẽm và 205,15 cho $\ce{O2}$, tất cả tính bằng J/(mol K). Vậy
<!-- chb:allow N007 the values come from the report at 298 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta S^\circ = 2 \times \qty{43.20}{} - 2 \times \qty{41.63}{} - \qty{205.15}{} = \qty{-202.0}{J/K}, $$
và đường đi lên 0,2020 kJ/mol cho mỗi kelvin.

*Từ tấm bản đồ.* Các giá trị ở 298,15 K và 400 K là −640,8 và −620,2 kJ/mol. Độ dốc là
$$ \frac{-\qty{620.2}{} + \qty{640.8}{}}{400 - \qty{298.15}{}} = \qty{0.202}{kJ/K}. $$

Hai cách khớp nhau. Con số thứ nhất đến từ các nhiệt dung, đo từ gần 0 K trở lên (Chương 5). Con số thứ hai có nhiệt của việc đốt kẽm ở trong.
:::

Vì sao các đường thẳng đến thế? Enthalpy và entropy của một phản ứng như vậy đều thay đổi chậm theo nhiệt độ, và các thay đổi của chúng gần như triệt tiêu nhau trong $\Delta H^\circ - T\Delta S^\circ$. Vậy $\Delta G^\circ$ gần như là một đường thẳng, với $\Delta H^\circ$ ở đầu bên trái, tại 0 K, và $-\Delta S^\circ$ là độ dốc. Bạn có thể dùng thước đọc một giá trị nằm giữa hai cột của bảng.

## Chỗ một đường bị gãy {#sec:cou-kinks}

Hãy đi theo kẽm. Đến 1000 K, nó đi lên như các đường khác. Từ 1200 đến 1400 K, nó đi lên 0,41 kJ cho mỗi kelvin, dốc gấp đôi (@fig:cou-kink-at-melting). Chuyện gì đã xảy ra? Ở 1180 K, kẽm sôi. Trên nhiệt độ ấy, phản ứng là

$$ \ce{2Zn(g) + O2(g) -> 2ZnO(s)}, $$

và bây giờ có ba mol khí biến mất chứ không phải một. Nhiều entropy bị mất hơn, nên đường dốc hơn. Magnesium cũng làm thế ở 1366 K.

::: figure fig:cou-kink-at-melting {fig=p3-14-kink-at-melting width=1}
Đường của kẽm từ 600 K đến 1800 K. Sự nóng chảy bẻ nó ít đến mức bạn không nhìn ra. Sự sôi bẻ nó mạnh, vì chất khí có nhiều entropy hơn chất lỏng rất xa.
:::

Sự nóng chảy cũng làm gãy đường, nhưng gãy ít. Một kim loại lỏng có nhiều entropy hơn kim loại rắn khoảng 10 J/(mol K), còn hơi thì nhiều hơn chất lỏng khoảng 100. Chỗ gãy không bao giờ là một bước nhảy. Ở điểm sôi, kim loại và hơi của nó có cùng $G$, nên hai mảnh của đường gặp nhau ở đó.

## Thang của oxygen {#sec:cou-oxygen-scale}

Bây giờ đến lời dự đoán của bạn. Một oxide đơn độc trong ống kín tách ra cho đến khi áp suất của oxygen có giá trị cân bằng. Với $\ce{2ZnO -> 2Zn + O2}$, oxide và kim loại đều tinh khiết, nên mỗi chất có hoạt độ 1, và hằng số là $K = p_{\ce{O2}}/p^\circ$. Đây là phản ứng của bản đồ lật ngược lại, nên $\Delta G^\circ$ của nó có dấu ngược lại. Gọi $\Delta G^\circ$ là giá trị trên bản đồ, ta có

$$ RT\ln\frac{p_{\ce{O2}}}{p^\circ} = \Delta G^\circ. $$ {#eq:cou-oxygen}

Vậy độ cao của một đường là một áp suất oxygen trên thang logarit. Mỗi điểm của bản đồ thuộc về một áp suất, và các điểm có cùng áp suất nằm trên một đường thẳng xuất phát từ 0 tại 0 K (@fig:cou-oxygen-scale).

::: figure fig:cou-oxygen-scale {fig=p3-14-oxygen-scale width=1}
Tấm bản đồ cùng thang oxygen của nó. Mỗi đường mảnh có một áp suất $\ce{O2}$, tính bằng bar. Một oxide tách ra khi khí ở quanh nó có ít oxygen hơn mức mà đường của nó nói.
:::

| Oxide | $p_{\ce{O2}}$ trên oxide và kim loại của nó ở 1000 K, bar |
| --- | --- |
| $\ce{Cu2O}$ | $1{,}1 \times 10^{-10}$ |
| $\ce{PbO}$ | $3{,}7 \times 10^{-13}$ |
| $\ce{SnO2}$ | $6{,}5 \times 10^{-20}$ |
| $\ce{Fe_{0.947}O}$ | $1{,}6 \times 10^{-21}$ |
| $\ce{ZnO}$ | $1{,}3 \times 10^{-26}$ |
| $\ce{Al2O3}$ | $3{,}9 \times 10^{-48}$ |

Oxide đồng đứng đầu trong bốn thứ bột của bạn, ở mọi nhiệt độ. Ở 1000 K, nó hơn thứ đứng sau một tỉ lần. Rồi đến thiếc, kẽm và nhôm. Hãy so với không khí, nơi oxygen có 0,21 bar. Không oxide nào trên bản đồ này tách ra trong không khí ở những nhiệt độ mà bản đồ có. Nhiệt không đủ, và phải có cái gì đó lấy oxygen đi. Với oxide nhôm thì con số $10^{-48}$ bar không còn hình dung được nữa: trong một căn phòng 30 m³ sẽ có chưa đến một phân tử. Đó là một độ cao của $\mu$ chứ không phải một chất khí mà bạn thu lại được.

## Ai lấy của ai {#sec:cou-who-takes}

Hãy lấy hai đường của bản đồ ở cùng một nhiệt độ. Kim loại của đường thấp lấy oxygen, và kim loại của đường cao mất oxygen. Khoảng chênh là $\Delta G^\circ$ của phản ứng ghép cho 1 mol $\ce{O2}$. Tất cả những điều này chỉ ở trên giấy. Có những hỗn hợp của bột kim loại với một oxide cháy trắng loá và bắn ra kim loại nóng chảy. Khoảng chênh trả lời những câu hỏi như sau:

| Ở 1000 K | $\Delta G^\circ$, kJ/mol | Có đi không? |
| --- | --- | --- |
| sắt lấy oxygen của $\ce{Cu2O}$ | $-398{,}0 + 191{,}0 = -207{,}0$ | có |
| thiếc lấy oxygen của $\ce{PbO}$ | $-367{,}3 + 238{,}0 = -129{,}3$ | có |
| kẽm lấy oxygen của $\ce{Fe_{0.947}O}$ | $-495{,}4 + 398{,}0 = -97{,}4$ | có |
| chì lấy oxygen của $\ce{Fe_{0.947}O}$ | $-238{,}0 + 398{,}0 = +160{,}0$ | không |
| đồng lấy oxygen của $\ce{ZnO}$ | $-191{,}0 + 495{,}4 = +304{,}4$ | không |

@fig:cou-who-takes-from-whom vẽ các khoảng chênh thành mũi tên.

::: figure fig:cou-who-takes-from-whom {fig=p3-14-who-takes-from-whom width=1}
Một lát cắt qua bản đồ ở 1000 K. Mũi tên đi từ oxide mất oxygen xuống oxide hình thành.
:::

Hãy cẩn thận với chữ "có". Tấm bản đồ có mọi chất khí ở 1 bar và mọi chất rắn đều tinh khiết. Trong mục này, cả hai vế chỉ có chất rắn và chất lỏng, nên không có chất khí nào trong $Q_\mathrm{r}$, và dấu của $\Delta G^\circ$ quyết định cho toàn bộ lượng chất. Nếu trong phản ứng có một chất khí thì dấu của $\Delta G^\circ$ chỉ nói cân bằng nằm ở đâu, và mục sau sẽ phải nhìn đến chất khí.

::: check chk:map-of-oxides
1. @fig:cou-check-order có các đường của ba kim loại X, Y và Z. Ở 800 K, kim loại nào lấy được oxygen của cả hai kim loại kia? Ở mọi nhiệt độ của hình có phải đều như vậy không?
2. Một trong ba đường có chỗ gãy. Ở đó đã xảy ra chuyện gì, với kim loại hay với oxide?
3. Trên một bản đồ như thế này, có một đường đi xuống từ trái sang phải. Bạn nói được gì về các chất khí trong phản ứng của nó?
:::

::: figure fig:cou-check-order {fig=p3-14-check-order width=0.8}
Dùng cho các câu hỏi. $\Delta G^\circ$ cho 1 mol $\ce{O2}$ với ba kim loại tự đặt ra.
:::
