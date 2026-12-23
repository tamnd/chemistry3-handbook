---
title: Tỉ số quyết định pH
source: content/P2-general-chemistry-reactions-and-energy/09-the-mixture-that-refuses-to-change/02-ratio-sets-ph.md
source_hash: f3a0eb87
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là ba cái cốc. Cốc thứ nhất có \qty{10}{mmol} acetic acid và \qty{10}{mmol} acetate trong 100 mL. Cốc thứ hai có đúng như thế trong 200 mL. Cốc thứ ba có \qty{3}{mmol} mỗi chất trong 100 mL. Cốc nào có pH thấp nhất?

Không cốc nào cả. Cả ba đều có pH 4,76 (@fig:buf-three-beakers). Có thể bạn thấy khó chịu. Cốc thứ nhất nhiều acid hơn cốc thứ ba, vậy sao nó không có tính acid mạnh hơn? Câu trả lời đã nằm trước mắt bạn từ chương trước. Chỉ cần biến đổi một phương trình.

::: figure fig:buf-three-beakers {fig=p2-09-three-beakers width=1}
Ba cốc với cùng một tỉ số. Quả cầu có gắn một quả cầu nhỏ là \qty{1}{mmol} acid, và quả cầu có dấu trừ là \qty{1}{mmol} base. Nước và các ion sodium không được vẽ.
:::

## Biến đổi hằng số acid {#sec:buf-turn-round}

::: derivation der:buf-ratio (pH của một dung dịch đệm) {lean="none: rút h từ một phương trình, và lấy logarit một lần"}
Lấy một acid yếu $\ce{HA}$ bất kì cùng với base $\ce{A-}$ của nó, và như trước, gọi $h$ là $[\ce{H3O+}]$ tính bằng mol/L.

1. Acid ở trạng thái cân bằng: $K_\mathrm{a} = h\,[\ce{A-}]/[\ce{HA}]$.
2. Rút $h$ ra. Hai chất của cặp đổi chỗ cho nhau:
$$ h = K_\mathrm{a}\,\frac{[\ce{HA}]}{[\ce{A-}]}. $$ {#eq:buf-h}
3. Lấy âm logarit của hai vế. Dấu trừ lật ngược phân số, vì âm logarit của 5 chính là logarit của $\frac{1}{5}$:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\ce{A-}]}{[\ce{HA}]}. $$ {#eq:buf-ratio}
4. Cả hai chất ở trong cùng một cốc. Vì thế thể tích trong $[\ce{A-}]/[\ce{HA}] = (n_\mathrm{A}/V)/(n_\mathrm{HA}/V)$ triệt tiêu, và bạn có thể thay hai *lượng chất* vào phân số.
:::

Đây là hằng số acid có thêm một logarit, không hơn. Sách vở gọi nó là *phương trình Henderson-Hasselbalch*. Nếu quên nó, bạn hãy viết $K_\mathrm{a}$ ra rồi rút $h$.

Hãy đọc phương trình thành lời. pH bằng $\mathrm{p}K_\mathrm{a}$ cộng với một số hạng điều chỉnh, và số hạng này chỉ phụ thuộc vào việc hai chất của cặp chia phần nhau thế nào. Khi hai phần bằng nhau thì tỉ số là 1, logarit bằng không, và pH chính là $\mathrm{p}K_\mathrm{a}$. Ba cái cốc của chúng ta là như thế.

::: example ex:buf-add-acid (4,67 và 4,85 bằng bút chì)
Cốc có \qty{10.0}{mmol} mỗi chất, và \qty{1.0}{mmol} acid mạnh được thêm vào.

*Trước hết là phản ứng, tính bằng milimol.* Base giảm còn $10{,}0 - 1{,}0 = 9{,}0$. Acid tăng lên $10{,}0 + 1{,}0 = 11{,}0$.

*Sau đó là tỉ số.*
$$ \mathrm{pH} = \qty{4.76}{} + \log_{10}\frac{\qty{9.0}{}}{\qty{11.0}{}} = \qty{4.76}{} - \qty{0.09}{} = \qty{4.67}{}. $$

Với \qty{1.0}{mmol} base mạnh thì ngược lại, $4{,}76 + \log_{10}(11{,}0/9{,}0) = 4{,}85$. Trong nước, cũng lượng acid ấy cho $-\log_{10}(0{,}0010/0{,}101) = 2{,}00$. Cân bằng điện tích đầy đủ của Chương 8 cũng cho 4,67; 4,85 và 2,00.
:::

Lỗi hay gặp là bỏ qua bước đầu và đem lượng acid thêm vào thay thẳng vào phân số. Acid mạnh không phải là một chất của cặp. Nó biến chất này của cặp thành chất kia, và chỉ sau đó bạn mới được chia.

## Lại những bậc mười {#sec:buf-steps}

@fig:buf-ratio-line vẽ phương trình này. Theo logarit của tỉ số, nó là một đường thẳng, và cứ mỗi thừa số mười thì nó lên một bậc pH. Ở chỗ nào pH ít bị xáo động nhất khi tỉ số thay đổi? Ở đây bạn không thấy được, vì trên trục này đường thẳng dốc như nhau ở mọi chỗ. Hãy giữ câu hỏi lại cho mục sau.

::: figure fig:buf-ratio-line {fig=p2-09-ratio-line width=0.9}
pH của một dung dịch đệm acetate theo tỉ số giữa base và acid, từ @eq:buf-ratio. Trục đếm theo thừa số mười. Các thanh ở phía trên cho thấy 100 hạt được chia thế nào.
:::

Có vài điểm nên thuộc lòng. Khi base nhiều gấp mười acid, bạn ở trên $\mathrm{p}K_\mathrm{a}$ một bậc. Khi gấp đôi, bạn ở trên 0,30. Khi một trăm trên một thì cứ một trăm ion mới có một phân tử acid, và chẳng mấy chốc trong cốc chỉ còn một chất.

Vậy một acid yếu làm được những dung dịch đệm tốt trong một dải quanh $\mathrm{p}K_\mathrm{a}$ của nó, mỗi bên khoảng một bậc. Muốn một pH khác, bạn cần một acid khác. @fig:buf-pick-a-partner đặt các dải của bảy acid cạnh nhau.

::: figure fig:buf-pick-a-partner {fig=p2-09-pick-a-partner width=1}
Cặp nào cho pH nào? Mỗi thanh đi từ chỗ acid nhiều gấp mười đến chỗ base nhiều gấp mười. Các giá trị $\mathrm{p}K_\mathrm{a}$ là ở 25 °C [@iupac2026; @bates1949].
:::

::: example ex:buf-make (Một dung dịch đệm cho pH 5,00)
Hãy lập công thức cho 500 mL dung dịch đệm có pH 5,00, trong đó tổng nồng độ của hai chất là \qty{0.20}{mol/L}.

*Acid nào?* $\mathrm{p}K_\mathrm{a}$ của nó nên ở gần 5,00. Acetic acid có 4,76. Tốt.

*Tỉ số nào?* $\log_{10}([\ce{A-}]/[\ce{HA}]) = 5{,}00 - 4{,}76 = 0{,}24$, nên $[\ce{A-}]/[\ce{HA}] = 10^{0{,}24} = 1{,}74$. Base nhiều hơn acid, và phải như thế khi pH ở trên $\mathrm{p}K_\mathrm{a}$.

*Bao nhiêu?* Tất cả có $0{,}500 \times 0{,}20 = \qty{0.100}{mol}$. Trong 2,74 phần có một phần là acid, tức là $0{,}100/2{,}74 = \qty{0.0365}{mol}$. \qty{0.0635}{mol} còn lại là acetate. Sodium acetate có khối lượng mol \qty{82.03}{g/mol}, nên phải cân 5,21 g. Acid lấy từ một chai \qty{1.00}{mol/L}, và cần 36,5 mL. Sau đó là nước cho đủ 500 mL.

*Thử lại.* $4{,}76 + \log_{10}(0{,}0635/0{,}0365) = 5{,}00$.
:::

## Khi nào phương trình không còn đúng {#sec:buf-three-conditions}

Một công thức dễ dùng như thế cũng dễ bị dùng sai. Chúng ta đã rút nó ra từ một cân bằng, và đã thay vào đó những lượng ghi trong công thức pha. Muốn làm vậy phải có ba điều.

**Những gì ghi trong công thức pha phải còn đúng ở trong cốc.** Chúng ta trộn hai lượng bằng nhau và nói rằng trong dung dịch chúng cũng bằng nhau. Nhưng một ít acid phân li, và sinh ra thêm một ít $\ce{A-}$. Trong một dung dịch đệm mạnh, lượng ấy chẳng thấm vào đâu. Cứ pha loãng nữa, rồi đến một lúc nó không còn nhỏ. @fig:buf-ratio-fails (a) cho thấy pH chính xác. Cho đến \qty{0.001}{mol/L} mỗi chất, hỗn hợp hai phần bằng nhau vẫn lệch khỏi 4,76 không quá 0,02. Ở \qty{0.00001}{mol/L} nó đã là 5,27, trên đường đi đến pH của nước. Quy tắc thì đơn giản: cả hai nồng độ phải lớn so với $h$ và so với $[\ce{OH-}]$.

**$\mathrm{p}K_\mathrm{a}$ phải là giá trị ở đúng nhiệt độ ấy.** Từ 25 đến 50 °C, $\mathrm{p}K_\mathrm{a}$ của acetic acid chỉ tăng 0,03 [@iupac2026]. Của ion ammonium thì giảm 0,71 [@bates1949, Table 3].

**Dung dịch phải đủ loãng để các ion không cảm thấy nhau.** Đây là điều kiện hay bị vi phạm nhất, và chính những người cẩn thận nhất cũng vi phạm. Hai nhà hoá học của Cục Tiêu chuẩn Quốc gia Mỹ, Roger Bates và S. F. Acree, pha mười sáu hỗn hợp $\ce{H2PO4-}$ và $\ce{HPO4^2-}$ với hai phần gần bằng nhau, mỗi hỗn hợp có thêm một ít muối, rồi đo pH của tất cả [@bates1943, Table 8]. Trong các dung dịch loãng, họ tìm được $\mathrm{p}K_\mathrm{a}$ là 7,198. Khi đó phương trình của chúng ta cho 7,19 với mọi hỗn hợp. @fig:buf-ratio-fails (b) cho thấy họ đo được gì.

::: figure fig:buf-ratio-fails {fig=p2-09-ratio-fails width=1}
Hai trường hợp phương trình cho kết quả sai. (a) Tính toán: hai dung dịch đệm acetate bị pha loãng dần. Các đường đứt là @eq:buf-ratio. (b) Đo ở 25 °C: các hỗn hợp phosphate có tỉ số gần bằng một [@bates1943, Table 8]. Càng nhiều ion thì pH càng thấp. Hãy để ý rằng các bậc trên trục này rất nhỏ.
:::

Khi có \qty{0.09}{mol} mỗi chất trong một kilôgam nước, pH là 6,63, thấp hơn đường thẳng hơn nửa bậc. Mỗi ion kéo về quanh mình một đám mây nhỏ mang điện trái dấu. Ion có hai điện tích, $\ce{HPO4^2-}$, được lợi nhiều nhất từ việc này, nên nó có nhiều hơn mức mà hằng số đơn giản nói, và cùng với nó là nhiều $\ce{H3O+}$ hơn. Với acetate, chỉ có một điện tích, độ lệch nhỏ hơn, nhưng chữ số thập phân thứ hai trong con số 4,76 của chúng ta cũng chỉ là giá trị trên giấy. Trong phòng thí nghiệm, người ta pha theo công thức, rồi người ta đo.

Vậy còn lại điều gì đáng tin? Nếu thêm một ít acid thì *độ thay đổi* của pH được tính đúng, vì đám đông các ion trước và sau gần như nhau. Mà người ta dùng dung dịch đệm chính là vì độ thay đổi ấy.

::: check chk:ratio-sets-ph
1. Một dung dịch đệm có $\ce{NH3}$ nhiều gấp ba $\ce{NH4+}$. pH của nó là bao nhiêu? $\mathrm{p}K_\mathrm{a}$ là 9,25.
2. Bạn muốn có pH 7,4. Chọn acetate có tốt không? Bạn sẽ cần tỉ số nào? Cặp nào tốt hơn?
3. Một dung dịch đệm có acid \qty{0.050}{mol/L} và base \qty{0.050}{mol/L} được pha loãng bằng một thể tích nước đúng bằng thể tích của nó. pH thay đổi thế nào?
4. Một bạn cùng lớp thêm \qty{2.0}{mmol} $\ce{HCl}$ vào \qty{8.0}{mmol} $\ce{HA}$ và \qty{8.0}{mmol} $\ce{A-}$, rồi viết $\log_{10}\frac{8{,}0}{8{,}0 + 2{,}0}$. Bạn ấy đã quên điều gì?
:::

Bây giờ hãy trở lại với ba cái cốc. Chúng có cùng một pH, và không điều gì trong mục này phân biệt được chúng. Nhưng thử thêm \qty{5}{mmol} acid vào mỗi cốc. Hai cốc đầu đi đến 4,28. Cốc thứ ba, vốn chỉ có \qty{3}{mmol} base, rơi xuống 1,7 (@fig:buf-five-millimoles). Vậy tỉ số không thể là toàn bộ câu chuyện.

::: figure fig:buf-five-millimoles {fig=p2-09-five-millimoles width=1}
Cũng ba cốc ấy sau khi nhận \qty{5}{mmol} acid mạnh, tính bằng milimol. Cốc thứ ba chỉ có base cho ba trong số năm milimol.
:::
