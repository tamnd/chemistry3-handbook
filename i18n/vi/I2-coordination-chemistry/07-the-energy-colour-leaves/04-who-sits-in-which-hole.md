---
title: Ai ngồi vào hốc nào?
source: content/I2-coordination-chemistry/07-the-energy-colour-leaves/04-who-sits-in-which-hole.md
source_hash: 8a19c51a
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nước, ion nào cũng được sáu láng giềng. Trong chất rắn, một ion có thể có quyền chọn. Ta có đoán trước được nó chọn gì không?

## Hai loại hốc {#sec:hmp-holes}

Trong bộ châu báu của hoàng gia Anh có hai viên đá đỏ nổi tiếng mang tên ruby, mà chúng không phải ruby. Chúng là spinel, một oxide của magnesium và nhôm, $\ce{MgAl2O4}$ [@wikipediaspinelgem2026]. Cả một họ lớn gồm khoáng vật và vật liệu mang tên của nó. Quặng sắt đen bị nam châm hút, $\ce{Fe3O4}$, cũng thuộc họ này.

Trong tất cả các chất ấy, ion oxide xếp khít nhau thành từng lớp, như những quả cam. Giữa chúng có những cái hốc, và các ion kim loại ngồi trong hốc. Có hai loại hốc.

::: figure fig:hmp-holes {fig=i2-07-two-kinds-of-holes width=1}
Hai chỗ trong cùng một tinh thể, magnesium chromite, ở 20 °C. Tính từ bản ghi 1543900 của Crystallography Open Database [@cod1543900].
:::

Hốc loại thứ nhất có bốn ion oxide vây quanh, thành hình tứ diện. Hốc loại thứ hai có sáu, thành hình bát diện. Ở đây hai loại rộng gần như nhau: 196,6 pm từ magnesium đến bốn ion oxide của nó, và 199,3 pm từ chromium đến sáu ion oxide của nó.

::: definition def:hmp-spinel (Spinel) {lean="none: a name for a crystal structure"}
**Spinel** là chất rắn $\ce{AB2X4}$ trong đó các ion X, phần nhiều là oxide, xếp khít nhau, còn các ion kim loại chiếm một hốc có bốn láng giềng và hai hốc có sáu láng giềng cho mỗi đơn vị công thức. A và B ở đây thay cho các kim loại. Khi cả hai ion B ngồi trong hốc có sáu láng giềng, người ta gọi spinel là *thuận*. Khi một ion B ngồi trong hốc có bốn, còn A và ion B kia ngồi trong hốc có sáu, người ta gọi nó là *đảo* [@wikipediaspinel2026].
:::

::: figure fig:hmp-cell {fig=i2-07-spinel-cell width=1 interactive=spinel-cell}
Một khối lập phương của magnesium chromite, dựng lên trong ba bước. Cạnh dài 832,9 pm. Trong hình động, bạn xoay được nó.
:::

Hãy đếm trong @fig:hmp-cell: 8 magnesium, 16 chromium, 32 ion oxide. Không phải hốc nào cũng có người ở. Một khối như thế có chỗ cho 64 ion có bốn láng giềng và 32 ion có sáu láng giềng, vậy cứ tám hốc nhỏ thì bảy hốc bỏ trống, còn loại kia thì trống một nửa [@tarantino2016]. Các ion thừa chỗ để ngồi theo cách khác. Vậy vì sao chúng lại ngồi như thế này?

## Một cái hốc đáng giá bao nhiêu {#sec:hmp-worth}

Hãy hỏi từng ion xem ở mỗi loại hốc nó được lợi bao nhiêu. Ở hốc có sáu, đó là năng lượng bền hoá mà bạn đã biết. Ở hốc có bốn, hai kệ đổi chỗ cho nhau: hai chỗ thấp ở $-0{,}6$ và ba chỗ cao ở $+0{,}4$, tính theo khe nhỏ hơn $\Delta_\mathrm{t}$. Nếu trong cả hai loại hốc các ion oxide đều cách bằng nhau, khe này bằng 4/9 khe lớn (@law:cfs-tetrahedron).

::: example ex:hmp-chromium-in-a-spinel (Chromium(III) sẽ mất gì)
*Câu hỏi.* Chromium(III) có ba electron d. Với nó, hốc có sáu láng giềng tốt hơn hốc có bốn bao nhiêu? Khe chừng $\qty{17400}{cm^-1}$, là giá trị khi có sáu phân tử nước [@libretextscrystalfield2022].

*Sáu láng giềng.* Ba electron ở dưới: $3 \times 0{,}4 = 1{,}2$ khe, tức 250 kJ/mol.

*Bốn láng giềng.* Hai electron ở hai chỗ thấp, electron thứ ba ở trên: $2 \times 0{,}6 - 0{,}4 = 0{,}8$ khe nhỏ. Tính theo khe lớn là $0{,}8 \times 4/9 = 0{,}356$, tức 74 kJ/mol.

*Hiệu.* $1{,}2 - 0{,}356 = 0{,}844$ khe, tức 176 kJ/mol.

*Kết quả nói gì.* Nếu phải dọn sang hốc có bốn, chromium sẽ mất 176 kJ/mol. Với nickel(II), cũng phép tính ấy và $\qty{8500}{cm^-1}$ cho 86. Vậy hai ion này phải có sáu láng giềng, nếu các kệ của chúng có tiếng nói.
:::

::: figure fig:hmp-preference {fig=i2-07-price-of-the-wrong-hole width=1}
Với sáu láng giềng, các electron d được lợi hơn bao nhiêu so với khi có bốn, tính theo khe của hình bát diện, với spin cao.
:::

::: law law:hmp-site-preference (Hốc nào có lợi hơn cho các electron d) {lean="none: a sum over two fillings, with 4/9 from a model"}
Khi spin cao và các khoảng cách bằng nhau, ở hốc có bốn láng giềng các electron d không bao giờ được lợi hơn ở hốc có sáu. Tính theo khe của hình bát diện, hốc có sáu hơn 0,844 khi có ba và tám electron d, 0,422 khi có bốn và chín, 0,267 khi có hai và bảy, 0,133 khi có một và sáu, và bằng không khi có không, năm và mười.
:::

Ta gọi phần hơn này là *lá phiếu* của một ion. Nó là một năng lượng, không phải một ý kiến. Vậy các electron d chỉ bỏ phiếu cho hốc có sáu, hoặc không bỏ phiếu. Nhưng trong mỗi công thức vẫn phải có một ion vào hốc có bốn. Ai vào? Ion nào mất ít nhất.

::: example ex:hmp-magnetite (Trong quặng sắt đen, ai bị đẩy ra?)
*Câu hỏi.* $\ce{Fe3O4}$ có một sắt(II) với sáu electron d và hai sắt(III) với năm electron mỗi ion. Ion nào ngồi trong hốc có bốn?

*Sắt(III).* Năm electron không được lợi gì ở cả hai loại hốc. Không có phiếu.

*Sắt(II).* Nó được lợi 0,4 khe khi có sáu láng giềng, và $0{,}6 \times 4/9 = 0{,}267$ khi có bốn.

*Cộng lại.* Nếu sắt(II) ngồi trong hốc nhỏ, cả nhóm được lợi 0,27 khe. Nếu một sắt(III) ngồi đó và sắt(II) sang hốc có sáu, cả nhóm được lợi 0,40. Cách thứ hai hơn 0,133 khe, tức 17 kJ/mol với khe 10 400.

*Kết quả nói gì.* $\ce{Fe3O4}$ phải là spinel đảo, và đúng là như vậy [@oneill1983].
:::

::: figure fig:hmp-magnetite {fig=i2-07-magnetite-puts-iron-two-in-six width=1}
Hai cách xếp chỗ cho ba ion sắt trong @ex:hmp-magnetite. Tam giác là hốc có bốn, hình thoi là hốc có sáu. Dấu móc chỉ cách tìm thấy trong thực tế.
:::

Oxide của manganese có cùng dạng công thức, $\ce{Mn3O4}$, thì đi ngả kia, và quy tắc cũng nói thế. Manganese(II) có năm electron d và không bỏ phiếu. Manganese(III) có bốn electron và bỏ phiếu cho hốc có sáu, với 0,422 khe, tức 106 kJ/mol khi lấy khe 21 000 của ion ấy trong nước [@libretextscrystalfield2022]. Vậy manganese(II) vào hốc nhỏ, và oxide này là spinel thuận.

::: figure fig:hmp-hausmannite {fig=i2-07-manganese-oxide-has-both width=1}
Hai loại manganese trong $\ce{Mn3O4}$, đo từ một tinh thể thiên nhiên ở 22 °C [@cod9001963].
:::

@fig:hmp-hausmannite cho thấy cả hai loại. Ion có bốn láng giềng thì cả bốn đều cách nó bằng nhau. Ion có sáu thì không. Hai trong số các ion oxide của nó ở xa hơn bốn ion kia 35 pm. Hãy giữ lấy hình này. Phần sau chỉ nói về nó.

## Một nửa số lần {#sec:hmp-half}

Dừng ở đây thì thật dễ chịu, với hai câu trả lời đẹp và một cảm giác mãn nguyện. Nhưng một quy tắc đáng giá ở chỗ nó làm được gì với *mọi* trường hợp, chứ không phải với hai trường hợp ai đó chọn sẵn.

Năm 1983, Hugh O'Neill và Alexandra Navrotsky viết về các spinel đơn giản. Họ nói rằng trong chừng một nửa số trường hợp dùng được lí thuyết này, nó không đoán đúng chỗ ngồi [@oneill1983]. Về phép đếm, họ dẫn đến một bảng do người khác lập, là Glidewell, năm 1976. Chúng tôi chưa thấy bảng ấy.

Một nửa! Tung đồng xu cũng được đến thế. Vậy chuyện gì đang xảy ra?

17 kJ/mol của quặng sắt là một lá phiếu nhỏ giữa những lá phiếu lớn hơn. Trong tinh thể, một ion cảm thấy điện tích của mọi ion khác, và điện tích của chính nó lớn đến đâu, kích thước của nó ra sao đều có vai trò. Có những ion, như kẽm(II), được tìm thấy với bốn láng giềng dù các kệ của nó chẳng nói gì về việc ấy: O'Neill và Navrotsky ghi tất cả các spinel của kẽm là thuận. Một phép tính về sau trên các spinel của sắt cũng đi đến cùng nhận định: không một yếu tố riêng lẻ nào giải thích được chỗ ngồi của các ion [@santoscarballal2015]. Và trong một tinh thể ấm thì đằng nào cũng có vài ion ngồi sai hốc, vì sự lộn xộn có cái lợi riêng của nó.

::: remark rem:hmp-when-to-trust (Khi nào thì tin quy tắc)
Hãy xem lá phiếu lớn đến đâu. Chromium(III) có 176 kJ/mol, và bốn spinel của chromium mà chúng tôi đã tra, với kim loại kia là magnesium, nickel, sắt và đồng, đều là spinel thuận [@oneill1983; @santoscarballal2015; @tarantino2016]. Nickel(II) với 86 thì vào hốc có sáu trong $\ce{NiFe2O4}$ và trong $\ce{NiAl2O4}$. Một lá phiếu 17 thì có thể thua trước hầu như bất cứ thứ gì. Còn với $\ce{MgAl2O4}$, viên đá quý cho cả họ cái tên, quy tắc im lặng. Cả hai kim loại của nó đều không có electron d.
:::

Vậy hãy dùng quy tắc này như một câu tục ngữ về thời tiết: báo bão thì hay, báo mưa phùn thì dở. Với ba và tám electron d, hãy hỏi nó trước. Với các ion khác, hãy tra bảng.

::: figure fig:hmp-check-place {fig=i2-07-check-place-the-ion width=1}
Ba spinel, kèm số electron d của các ion.
:::

::: check chk:hmp-place
Hãy điền vào @fig:hmp-check-place.

1. Nickel ferrite, $\ce{NiFe2O4}$: ion nào vào hốc có bốn?
2. Nickel chromite, $\ce{NiCr2O4}$: cả hai ion đều bỏ phiếu cho hốc có sáu. Chỉ một ion phải chịu thua. Ion nào mất ít hơn? Hãy lấy 86 và 176 kJ/mol.
3. Chính spinel, $\ce{MgAl2O4}$: quy tắc nói gì?
4. Trong ba câu trả lời của bạn, câu nào bạn chắc nhất?
:::
