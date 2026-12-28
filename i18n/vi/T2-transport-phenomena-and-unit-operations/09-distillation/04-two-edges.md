---
title: Hai giới hạn
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/04-two-edges.md
source_hash: fa2ea9b8
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã chọn $R = 1{,}65$, hay đúng hơn là chúng tôi đã chọn. Bạn có lấy 0,5 để tiết kiệm nhiệt được không? Có lấy 50 để tiết kiệm thép được không? Có hai giới hạn, và tiền của cả thế giới cũng không đưa bạn vượt qua được. Bạn tìm ra cả hai trong năm phút, trước khi vẽ một bước nào.

## Giới hạn thứ nhất: tất cả quay về {#sec:dst-all-back}

Hãy để toàn bộ sản phẩm đỉnh quay về, và đun toàn bộ sản phẩm đáy thành hơi trở lại. Không gì đi vào và không gì đi ra. Cái tháp chạy vòng tròn.

Với khách hàng thì việc này vô ích. Nhưng nó cho bạn biết một điều. Khi $R$ lớn vô hạn, cả hai đường làm việc nằm trên đường chéo. Chúng xa đường cong hết mức có thể, nên các bước lớn hết mức có thể (@fig:dst-all-comes-back). *Với những bậc như thế, không cái tháp nào làm được bằng ít bậc hơn.*

::: figure fig:dst-all-comes-back {fig=t2-09-all-comes-back width=1}
Tất cả quay về, và cả hai đường nằm trên đường chéo. Từ 95 phần trăm xuống 5 có 6,4 bước, trên giấy là bảy góc. Tính với $\alpha = 2{,}5$.
:::

Bạn đã biết cầu thang này. Nó là chuỗi lần sôi ở Chương 8 (@sec:eqs-chain-of-boilings). Ở đó mỗi bậc nhân tỉ số giữa A và B với $\alpha$. Vậy bạn đếm được mà không cần vẽ.

::: theorem thm:dst-fenske (Số bậc ít nhất) {lean="none: tích của các hệ số trong mô hình của một cái tháp"}
Trong một cái tháp mà tất cả quay về và mọi tầng có cùng $\alpha$, số bậc từ $x_\mathrm{B}$ đến $x_\mathrm{D}$ là
$$ N_\mathrm{min} = \frac{1}{\ln\alpha}\,\ln\!\left(\frac{x_\mathrm{D}}{1 - x_\mathrm{D}}\cdot\frac{1 - x_\mathrm{B}}{x_\mathrm{B}}\right) . $$ {#eq:dst-fenske}
Nồi đun là một trong số ấy. Đây là *công thức Fenske*.
:::

::: derivation der:dst-fenske (Nhân suốt từ dưới lên) {for=thm:dst-fenske lean="none: tích của các hệ số trong mô hình của một cái tháp"}
1. Gọi $r = x/(1 - x)$ là tỉ số giữa A và B. Trên một bậc, tỉ số trong hơi gấp $\alpha$ lần tỉ số trong chất lỏng.
2. Tất cả quay về. Vậy qua mỗi nhát cắt giữa hai tầng, A đi lên bao nhiêu thì đi xuống bấy nhiêu, và B cũng thế. Hơi đang đi lên có cùng tỉ số với chất lỏng chảy xuống qua nó.
3. Hãy bắt đầu trong nồi đun với $r_\mathrm{B}$. Hơi của nó có $\alpha\,r_\mathrm{B}$. Chất lỏng chảy xuống nồi cũng có tỉ số này. Chất lỏng ấy từ tầng kế trên đi ra, và hơi của tầng đó có $\alpha^2 r_\mathrm{B}$.
4. Sau $N$ bậc, kể cả nồi đun, hơi có $\alpha^N r_\mathrm{B}$. Nó thành chất lỏng ở đỉnh: $r_\mathrm{D} = \alpha^N r_\mathrm{B}$.
5. Lấy logarit: $N\ln\alpha = \ln(r_\mathrm{D}/r_\mathrm{B})$.
:::

Merrell Fenske công bố công thức này năm 1932, trong một bài báo về xăng [@fenske1932]. Công thức không biết gì về nguyên liệu. Nó chỉ biết hai đầu.

::: figure fig:dst-each-stage-times-alpha {fig=t2-09-each-stage-times-alpha width=1}
Chính cái tháp ấy trên một trục của các tỉ số. Mỗi vạch đi lên là gấp mười lần. Bây giờ mọi bước dài như nhau, và giữa hai sản phẩm có chỗ cho 6,4 bước.
:::

@fig:dst-each-stage-times-alpha cho thấy vì sao logarit xuất hiện. Trên trục phần mol, các bước thì nhỏ, lớn, rồi lại nhỏ. Trên trục tỉ số, chúng bằng nhau hết. Đếm số bậc là đo một chiều dài bằng bước chân $\ln\alpha$.

## Giới hạn thứ hai: hai đường chạm nhau {#sec:dst-least-reflux}

Bây giờ hãy đi theo chiều kia. Gửi về ít dần, ít dần. Đường trên xoay xuống quanh $x_\mathrm{D}$ và thoải dần. Chỗ gặp nhau leo dọc theo đường nguyên liệu, về phía đường cong. Cuối cùng nó nằm *trên* đường cong (@fig:dst-lines-touch).

::: figure fig:dst-lines-touch {fig=t2-09-lines-touch width=1}
Ở $R = 1{,}10$, hai đường gặp nhau trên đường cong. Các bước chen vào góc ấy và không bao giờ qua được. Tính cho tháp của chúng ta.
:::

Ở đó các bước làm gì? Bước nào cũng nhỏ hơn bước trước, mỗi lần theo gần như cùng một hệ số. Ở $R = 1{,}10$, chúng đến gần 0,500 bao nhiêu cũng được, và không bao giờ vượt qua. Chỗ này gọi là *điểm thắt*. Ở hai bên của nó, các tầng chứa những chất lỏng gần giống nhau, và hầu như chẳng làm gì.

::: theorem thm:dst-minimum-reflux (Hồi lưu nhỏ nhất) {lean="none: hình học của mô hình một cái tháp"}
Cho $\alpha$ như nhau ở mọi chỗ, và cho đường nguyên liệu gặp đường cong ở $(x_\mathrm{p}, y_\mathrm{p})$. Khi ấy tháp cần tỉ số hồi lưu lớn hơn
$$ R_\mathrm{min} = \frac{x_\mathrm{D} - y_\mathrm{p}}{y_\mathrm{p} - x_\mathrm{p}} . $$ {#eq:dst-rmin}
Ở **hồi lưu nhỏ nhất** (hồi lưu tối thiểu) này, số bậc lớn vô hạn. Với nguyên liệu là chất lỏng đang sôi, nó là
$$ R_\mathrm{min} = \frac{1}{\alpha - 1}\left[\frac{x_\mathrm{D}}{x_\mathrm{F}} - \alpha\,\frac{1 - x_\mathrm{D}}{1 - x_\mathrm{F}}\right] . $$ {#eq:dst-rmin-liquid}
:::

::: derivation der:dst-minimum-reflux (Một đường vừa chạm) {for=thm:dst-minimum-reflux lean="none: hình học của mô hình một cái tháp"}
1. Muốn bước từ đường cong đến đường thẳng rồi quay lại thì đường thẳng phải nằm dưới đường cong. Khi $\alpha$ không đổi, đường cong không có chỗ lõm. Vậy chỉ cần nhìn chỗ hai đường thẳng gặp nhau.
2. Chỗ này nằm trên đường nguyên liệu (@thm:dst-feed-line). Nó phải ở dưới điểm $(x_\mathrm{p}, y_\mathrm{p})$, nơi đường nguyên liệu gặp đường cong.
3. Ở giới hạn, đường trên đi qua $(x_\mathrm{D}, x_\mathrm{D})$ và $(x_\mathrm{p}, y_\mathrm{p})$. Độ dốc của nó là $(x_\mathrm{D} - y_\mathrm{p})/(x_\mathrm{D} - x_\mathrm{p})$, và độ dốc này phải bằng $R/(R + 1)$.
4. Nếu $R/(R + 1) = a/b$ thì $R = a/(b - a)$. Ở đây $b - a = y_\mathrm{p} - x_\mathrm{p}$. Đó là công thức thứ nhất.
5. Với chất lỏng đang sôi, $x_\mathrm{p} = x_\mathrm{F}$. Đặt $s = 1 + (\alpha - 1)\,x_\mathrm{F}$, đường cong cho $y_\mathrm{p} = \alpha x_\mathrm{F}/s$ và $y_\mathrm{p} - x_\mathrm{p} = (\alpha - 1)\,x_\mathrm{F}(1 - x_\mathrm{F})/s$.
6. Vậy $R_\mathrm{min} = \dfrac{x_\mathrm{D}\,s - \alpha x_\mathrm{F}}{(\alpha - 1)\,x_\mathrm{F}(1 - x_\mathrm{F})}$. Viết $s = (1 - x_\mathrm{F}) + \alpha x_\mathrm{F}$. Khi ấy tử số là $x_\mathrm{D}(1 - x_\mathrm{F}) - \alpha x_\mathrm{F}(1 - x_\mathrm{D})$. Chia cho $x_\mathrm{F}(1 - x_\mathrm{F})$, và bạn có công thức thứ hai.
:::

Một công thức loại này cho nhiều chất cùng lúc mang tên A. J. V. Underwood [@underwood1949]. Với hai chất và một $\alpha$ không đổi thì cây thước là đủ.

*Nó có đúng với mọi đường cong không?* Không. Nếu đường cong có chỗ lõm thì đường trên có thể chạm nó ở chỗ lõm ấy, xa chỗ của nguyên liệu. Khi ấy điểm thắt nằm ở đó, và @eq:dst-rmin cho một hồi lưu quá nhỏ. Với một đường cong đo được, bạn phải đặt thước lên bản vẽ.

::: example ex:dst-edges (Cả hai giới hạn của tháp chúng ta)
$\alpha = 2{,}5$, $x_\mathrm{D} = 0{,}95$, $x_\mathrm{B} = 0{,}05$, và nguyên liệu là chất lỏng đang sôi với $x_\mathrm{F} = 0{,}50$.

*Số bậc ít nhất.* Ở đỉnh, tỉ số là $0{,}95/0{,}05 = 19$. Ở đáy nó là $1/19$. Vậy $19\times19 = 361$, và
$$ N_\mathrm{min} = \frac{\ln 361}{\ln \qty{2.5}{}} = \frac{\qty{5.889}{}}{\qty{0.916}{}} = \qty{6.43}{} . $$

*Hồi lưu nhỏ nhất.* $R_\mathrm{min} = \dfrac{1}{1{,}5}\left[\dfrac{0{,}95}{0{,}50} - 2{,}5\cdot\dfrac{0{,}05}{0{,}50}\right] = \dfrac{1{,}90 - 0{,}25}{1{,}5} = 1{,}10$.

*Nhìn lại.* Bằng bản vẽ: ở phía trên $x = 0{,}50$, đường cong có $y = 0{,}714$. Khi ấy $(0{,}95 - 0{,}714)/(0{,}714 - 0{,}50) = 0{,}236/0{,}214 = 1{,}10$. Vậy $R = 1{,}65$ của chúng ta gấp rưỡi con số nhỏ nhất, và 11,7 bậc thì chưa đến hai lần số bậc ít nhất.
:::

## Giữa hai giới hạn {#sec:dst-between}

::: example ex:dst-more-reflux (Hồi lưu nhiều hơn, số bậc ít hơn)
Máy tính bước xuống dọc tháp của chúng ta cho chín tỉ số hồi lưu. Cột cuối là số bậc nhân với $R + 1$. Nó nói đại khái bạn cần bao nhiêu thép: chiều cao đi theo số bậc, và diện tích đi theo lượng hơi.

| $R$ | số bậc | nguyên liệu vào ở bậc | $N\,(R + 1)$ |
| ---: | ---: | ---: | ---: |
| 1,10 | vô hạn | | vô hạn |
| 1,15 | 20,2 | 11 | 43,5 |
| 1,32 | 14,7 | 7 | 34,1 |
| 1,50 | 12,7 | 6 | 31,8 |
| 1,65 | 11,7 | 6 | 30,9 |
| 2 | 10,4 | 5 | 31,2 |
| 3 | 8,8 | 5 | 35,3 |
| 5 | 7,8 | 4 | 46,7 |
| 10 | 7,1 | 4 | 77,8 |
| tất cả quay về | 6,4 | | vô hạn |

*Nhìn lại.* Từ 1,15 đến 1,65, bạn bớt được tám bậc. Từ 5 đến 10, bạn không bớt được nổi một bậc, mà phải đun sôi gần gấp đôi.
:::

::: figure fig:dst-steps-against-reflux {fig=t2-09-steps-against-reflux width=1}
Số bậc theo tỉ số hồi lưu, với các điểm của @ex:dst-more-reflux. Giới hạn bên trái là một bức tường. Giới hạn bên dưới là một cái sàn mà đường cong đến gần nhưng không bao giờ chạm.
:::

Đường cong trong @fig:dst-steps-against-reflux có một cái đầu gối. Ở bên trái đầu gối, tháp cao vọt lên chỉ để bớt được một chút nhiệt. Ở bên phải, nhiệt tăng mà hầu như chẳng bớt được tầng nào. Người thiết kế ngồi ở đầu gối.

## Con số chín thứ ba {#sec:dst-nines}

Bây giờ đến câu hỏi lúc đầu. Khách hàng muốn 99,9 phần trăm chứ không phải 95 nữa, và đầu kia cũng phải sạch như đầu này.

::: example ex:dst-purer (Mỗi con số chín giá bao nhiêu)
Nguyên liệu là nửa này nửa kia và đang sôi, và $\alpha = 2{,}5$. Ở mỗi hàng, $R$ gấp rưỡi hồi lưu nhỏ nhất.

| đỉnh và đáy, phần trăm | số bậc ít nhất | $R_\mathrm{min}$ | $R$ | số bậc |
| --- | ---: | ---: | ---: | ---: |
| 90 và 10 | 4,8 | 0,87 | 1,30 | 9,1 |
| 95 và 5 | 6,4 | 1,10 | 1,65 | 11,7 |
| 99 và 1 | 10,0 | 1,29 | 1,93 | 17,6 |
| 99,9 và 0,1 | 15,1 | 1,33 | 1,99 | 25,8 |
| 99,99 và 0,01 | 20,1 | 1,33 | 2,00 | 34,0 |

*Nhìn lại.* Từ 95 đến 99,9 phần trăm, số bậc đi từ 11,7 đến 25,8. Vậy tháp phải *cao gấp khoảng hai lần*. Nhiệt đi theo $R + 1$, từ 2,65 đến 2,99, và thế chỉ là nhiều hơn 13 phần trăm.
:::

::: figure fig:dst-purity-and-steps {fig=t2-09-purity-and-steps width=1}
Số bậc cho các sản phẩm có một, hai, ba và bốn con số chín ở cả hai đầu. Mỗi con số chín tốn khoảng tám bậc khi hồi lưu gấp rưỡi con số nhỏ nhất, và năm bậc ở giới hạn.
:::

Mỗi con số chín mới chia chất bẩn cho mười, ở cả hai đầu. Vậy tỉ số của hai tỉ số lớn lên 100 lần, và số bậc ít nhất tăng thêm $\ln 100/\ln 2{,}5 = 5{,}0$. Con số chín nào cũng cùng một giá, bất kể bạn đã có bao nhiêu. Con số mới không khó hơn con số trước. Nhưng 100 phần trăm có vô số con số chín, và *không cái tháp nào đến được đó*.

Đó là điều bất ngờ của logarit. Nếu bạn nói "gấp năm mươi lần", bạn đã nghĩ đến chất bẩn: từ 5 phần trăm đến 0,1 phần trăm là 50 lần. Nếu bạn nói "cao thêm 5 phần trăm", bạn đã nghĩ đến độ tinh khiết. Cái tháp thì đếm các *chữ số*.

## Hai chất gần như giống nhau {#sec:dst-close}

Nếu hai chất hầu như không khác nhau thì sao? Khi ấy $\ln\alpha$ nhỏ, mà nó lại đứng ở mẫu số.

::: example ex:dst-close-pair (Năm cặp)
Độ tinh khiết là 95 và 5 phần trăm, và nguyên liệu là chất lỏng đang sôi, nửa này nửa kia. Ở hai cột cuối, $R$ gấp rưỡi con số nhỏ nhất. Nhiệt là nhiệt cho một mol nguyên liệu, với nhiệt hoá hơi 32 kJ/mol.

| $\alpha$ | số bậc ít nhất | $R_\mathrm{min}$ | số bậc | nhiệt, kJ |
| ---: | ---: | ---: | ---: | ---: |
| 1,05 | 121 | 36 | 196 | 880 |
| 1,2 | 32 | 8,9 | 53 | 230 |
| 1,5 | 14,5 | 3,5 | 25 | 100 |
| 2,5 | 6,4 | 1,10 | 11,7 | 42 |
| 5 | 3,7 | 0,35 | 7,2 | 24 |

*Nhìn lại.* Hàng thứ nhất tốn nhiệt gấp hai mươi lần hàng thứ tư. Một cái tháp có 200 bậc không phải là không làm được. Nhưng trước khi xây nó, hãy tìm một tính chất khác mà ở đó hai chất khác nhau nhiều hơn: kích thước, điện tích, hay cách chúng kết tinh.
:::

::: figure fig:dst-close-pairs {fig=t2-09-close-pairs width=1}
Số bậc ít nhất theo $\alpha$ cho các sản phẩm 95 và 5 phần trăm. Ở $\alpha = 1$ có một bức tường: ở đó hơi không giàu hơn chất lỏng.
:::

## Nguyên liệu mang gì đến {#sec:dst-feed-edge}

::: example ex:dst-feed-state (Ba trạng thái của một nguyên liệu)
Lại là cái tháp của chúng ta. Nguyên liệu là chất lỏng đang sôi, hoặc một nửa là hơi, hoặc toàn hơi. Hồi lưu nhỏ nhất là bao nhiêu?

*Chất lỏng đang sôi.* $x_\mathrm{p} = 0{,}500$ và $y_\mathrm{p} = 0{,}714$, nên $R_\mathrm{min} = 1{,}10$.

*Một nửa là hơi.* Đường nguyên liệu là $y = 1 - x$. Nó gặp đường cong ở $x_\mathrm{p} = 0{,}387$ và $y_\mathrm{p} = 0{,}613$. Vậy $R_\mathrm{min} = (0{,}950 - 0{,}613)/(0{,}613 - 0{,}387) = 1{,}50$.

*Toàn hơi.* Đường nguyên liệu là $y = 0{,}50$. Nó gặp đường cong ở $x_\mathrm{p} = 0{,}286$. Vậy $R_\mathrm{min} = 0{,}450/0{,}214 = 2{,}10$.

*Nhìn lại.* Nguyên liệu mang đến càng nhiều hơi thì từ đỉnh phải quay về càng nhiều. Nhưng nồi đun cần ít nhiệt hơn. Ở hồi lưu nhỏ nhất, cho mỗi mol nguyên liệu, nó phải làm ra 1,05; 0,75 và 0,55 mol hơi. Phần nhiệt còn lại đã vào cùng với nguyên liệu, và cũng có người đã trả tiền cho phần ấy.
:::

::: check chk:two-edges
1. Một cặp có $\alpha = 3$. Muốn có 90 và 10 phần trăm thì cần ít nhất bao nhiêu bậc?
2. Một cái tháp chạy với 15 bậc và $R = 2$, và sản phẩm chưa đủ tinh khiết. Nêu hai thứ mà bạn thay đổi được, và mỗi thứ tốn gì.
3. Một người bán hàng nói: "Tháp của chúng tôi có nhiều mâm đến mức chỉ cần một nửa hồi lưu nhỏ nhất." Bạn trả lời thế nào?
4. Sản phẩm ở đỉnh phải đi từ 99,9 lên 99,99 phần trăm, còn đáy giữ nguyên. Ở giới hạn thứ nhất, với $\alpha = 2{,}5$, cần thêm bao nhiêu bậc?
:::
