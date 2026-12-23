---
title: Một cây thước biết trượt
source: content/A1-quantitative-analysis/04-speciation/05-a-ruler-that-slides.md
source_hash: 86605ee4
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười hàng của một cái bảng đã cho bạn một giá trị pH. Với cốc nước chanh kế tiếp, bạn lại bắt đầu từ đầu. Có hình vẽ nào mà mọi đáp số đã nằm sẵn ở đó, và bạn chỉ cần nhìn không?

Có một hình như thế, và bạn vẽ được nó bằng một cây thước. Mẹo là đặt logarit của mỗi nồng độ lên trục đứng.

## Vì sao logarit cho ra những đường thẳng {#sec:spc-straight}

Hãy lấy acetic acid, với nồng độ tổng $c_\mathrm{T}$. Nồng độ của ion bằng tỉ phần của nó nhân với tổng:
$$ [\ce{CH3COO-}] = \frac{K_\mathrm{a}}{h + K_\mathrm{a}}\,c_\mathrm{T} . $$ {#eq:spc-ion-share}

::: derivation der:spc-straight-lines (Hai đường thẳng và một góc)
*Ở xa về bên phải* của hằng số, $h$ nhỏ hơn $K_\mathrm{a}$ rất nhiều, và bạn có thể bỏ nó khỏi tổng. Khi đó $[\ce{CH3COO-}] = c_\mathrm{T}$. Đây là một đường nằm ngang ở độ cao $\log_{10} c_\mathrm{T}$.

*Ở xa về bên trái*, $K_\mathrm{a}$ nhỏ hơn $h$ rất nhiều. Khi đó $[\ce{CH3COO-}] = K_\mathrm{a} c_\mathrm{T}/h$, và logarit là
$$ \log_{10} [\ce{CH3COO-}] = \log_{10} c_\mathrm{T} + (\mathrm{pH} - \mathrm{p}K_\mathrm{a}) . $$ {#eq:spc-rising-line}
Đường này đi lên một đơn vị cho mỗi đơn vị pH.

Hai đường gặp nhau ở điểm có pH bằng $\mathrm{p}K_\mathrm{a}$ và độ cao bằng $\log_{10} c_\mathrm{T}$. Đường cong thật cắt cái góc này đi một chút. Ở ngay hằng số, một nửa acid là ion, và $\log_{10} \frac12 = -0{,}30$. Vậy đường cong đi qua điểm nằm dưới góc 0,30. Cách góc một đơn vị pH, nó chỉ còn nằm dưới đường thẳng 0,04.
:::

Phân tử còn nguyên cũng làm như vậy, nhưng như trong gương: nằm ngang ở bên trái, và đi xuống một đơn vị cho mỗi đơn vị pH ở bên phải. Một acid có nhiều proton hơn thì cho nhiều đường hơn, và chúng có thể dốc hơn (@fig:spc-log-lines). Quy tắc dễ nhớ: **độ dốc cho biết có bao nhiêu proton nằm giữa dạng này và dạng đang làm chủ ở đây.** Ở pH 2, citric acid còn nguyên làm chủ. $\mathrm{H_2Cit^-}$ cách nó một proton và đi lên với độ dốc 1. $\mathrm{Cit^{3-}}$ cách nó ba proton và đi lên với độ dốc 3.

::: figure fig:spc-log-lines {fig=a1-04-log-lines width=1}
Bốn dạng của citric acid, tổng cộng 0,050 mol/L, với logarit của nồng độ trên trục đứng. Hai đường xám là của nước. Trục trải qua một khoảng $10^{12}$ lần.
:::

Hãy so với bốn ngọn đồi của @fig:spc-citric-shares. Ở đó, một dạng có 1 phần trăm thì nằm sát sàn. Ở đây nó nằm dưới đỉnh hai đơn vị, và bạn vẫn đọc được nó.

## Một tờ giấy, một dải giấy {#sec:spc-sheet-and-strip}

Có hai đường giống nhau cho mọi cốc nước trên đời:
$$ \log_{10} h = -\mathrm{pH} \qquad \text{và} \qquad \log_{10} [\ce{OH-}] = \mathrm{pH} - 14 . $$ {#eq:spc-water-lines}
Chúng cắt nhau ở pH 7. Hãy vẽ chúng một lần. Đây là *tờ giấy*.

Còn các đường của acid? Hãy nhìn lại @eq:spc-rising-line. Hằng số và nồng độ chỉ cho biết cái góc nằm ở đâu. Hình dạng thì giống nhau cho mọi acid có một proton. Vậy hãy vẽ hình dạng ấy một lần, trên một dải giấy trong mà bạn nhìn xuyên qua được. Đây là *dải giấy*. Muốn đổi acid, hãy trượt dải giấy sang trái hoặc sang phải. Muốn đổi nồng độ, hãy trượt nó lên hoặc xuống (@fig:spc-sliding-paper).

::: figure fig:spc-sliding-paper {fig=a1-04-sliding-paper width=1}
Một dải giấy trên một tờ giấy, ở ba chỗ. A: acetic acid, 0,1 mol/L. B: cùng acid ấy nhưng loãng hơn một trăm lần, nên góc đi xuống hai đơn vị. C: ion ammonium, 0,1 mol/L, với góc ở pH 9,25.
:::

Một phép nhân đã thành một cú đẩy. Logarit sinh ra là để làm việc đó.

## Đọc chỗ cắt {#sec:spc-read-crossing}

Bây giờ bạn cần pH, và để có nó bạn cần cân bằng proton của @sec:spc-proton-balance. Acetic acid trong nước có $[\ce{H3O+}] = [\ce{CH3COO-}] + [\ce{OH-}]$. Hãy tìm chỗ mà đường của $\ce{H3O+}$ gặp đường cao hơn trong hai đường kia. Trong @fig:spc-read-the-crossing, nó gặp đường của ion ở pH 2,88. Ở đó hydroxide nằm thấp hơn quá tám đơn vị. Nó đang ngủ.

Sodium acetate có một cân bằng khác: $[\ce{H3O+}] + [\ce{CH3COOH}] = [\ce{OH-}]$. Vậy hãy lấy một chỗ cắt khác trên cùng hình vẽ ấy. Đường của phân tử còn nguyên gặp đường của hydroxide ở pH 8,88.

::: figure fig:spc-read-the-crossing {fig=a1-04-read-the-crossing width=1}
Hai hình vẽ và ba chỗ cắt. Bên trái, acetic acid và muối sodium của nó, 0,1 mol/L. Bên phải, sodium hydrogencarbonate, 0,1 mol/L, khi không có gì rời khỏi cốc. Mỗi chỗ cắt là một cân bằng proton: pH 2,88 cho acid, 8,88 cho muối của nó và 8,34 cho hydrogencarbonate.
:::

Với một dạng ở giữa thì cũng không khó hơn. Hydrogencarbonate có $[\ce{H3O+}] + [\ce{CO2}] = [\ce{CO3^2-}] + [\ce{OH-}]$ (@ex:spc-soda-alone). Hai đường cao nhất là $\ce{CO2}$ và $\ce{CO3^2-}$, và chúng cắt nhau ở chính giữa hai góc, tại pH 8,34. Bạn cũng đọc được mỗi thứ có bao nhiêu: dưới đỉnh 2 đơn vị, vậy mỗi thứ 1 phần trăm. Không công thức nào nói với bạn điều đó.

Dung dịch đệm thì đọc theo chiều ngược lại. Bạn biết mình đã cho vào những gì, chẳng hạn acid nhiều gấp mười lần muối. Khi đó hai đường phải cách nhau một đơn vị, với acid ở trên. Điều đó xảy ra ở bên trái góc một đơn vị, tại pH 3,76.

::: example ex:spc-two-more-crossings (Ammonium chloride và ammonia)
Hãy đẩy dải giấy đến 9,25 và độ cao $-1$, cho 0,1 mol/L.

*Ammonium chloride.* Vạch xuất phát là $\ce{NH4+}$ và $\ce{H2O}$, nên $[\ce{H3O+}] = [\ce{NH3}] + [\ce{OH-}]$. Đường của $\ce{NH3}$ là $-1 + \mathrm{pH} - 9{,}25$, và đường của $\ce{H3O+}$ là $-\mathrm{pH}$. Chúng bằng nhau ở $\mathrm{pH} = 10{,}25/2 = 5{,}12$.

*Ammonia.* Cân bằng là $[\ce{H3O+}] + [\ce{NH4+}] = [\ce{OH-}]$. Đường của $\ce{NH4+}$ là $-1 - (\mathrm{pH} - 9{,}25)$, và đường của $\ce{OH-}$ là $\mathrm{pH} - 14$. Chúng bằng nhau ở $\mathrm{pH} = 22{,}25/2 = 11{,}12$.

*Kiểm tra.* Mười lần chia đôi với dòng đầy đủ cũng cho 5,12 và 11,12.
:::

## Tin một cây thước đến đâu? {#sec:spc-trust-the-ruler}

Có hai điều làm hỏng việc đọc, và bạn thấy cả hai trên giấy.

- *Chỗ cắt nằm gần góc.* Ở đó các đường thẳng cao quá, nhiều nhất là 0,30. Nơi hai đường nghiêng cắt nhau, pH khi ấy lệch chừng một nửa sai số đó. Nơi một trong hai đường nằm ngang, pH lệch bằng cả sai số.
- *Một đường thứ ba đi sát chỗ cắt.* Khi đó hai số hạng của cân bằng cùng đáng kể, chứ không phải một.

Nếu chỗ cắt cách góc ít nhất một đơn vị, và đường kế tiếp nằm dưới nó ít nhất một đơn vị, thì mỗi điều làm pH lệch 0,02, hoặc 0,04 nếu một trong hai đường cắt nhau nằm ngang. Vậy hình vẽ đúng đến 0,05, và đến 0,1 khi có một đường nằm ngang. Cây bút chì của bạn cũng khó mà tốt hơn thế. Nếu một trong hai điều ở gần hơn, hãy vẽ chỗ uốn cong, hoặc lấy dòng của @sec:spc-line rồi chia đôi.

Đây cũng là tấm bản đồ của @fig:spc-error-map. Bờ dưới của vùng xanh lục là cái góc: quá nhiều phân tử đã phân li. Bờ trên là hydroxide.

::: check chk:spc-read-a-ph
@fig:spc-check-read-a-ph là hình vẽ của một acid HA có một proton.

1. Hằng số của nó là bao nhiêu, và tổng cộng có bao nhiêu acid?
2. Hãy đọc pH của acid trong nước, và pH của muối sodium của nó.
3. Ai đó thêm nước cho đến khi mọi thứ loãng đi mười lần. Bây giờ hai chỗ cắt nằm ở đâu?
4. Trong dung dịch của muối có bao nhiêu HA?
:::

::: figure fig:spc-check-read-a-ph {fig=a1-04-check-read-a-ph width=1}
Cho phần tự kiểm tra. Các đường của một acid HA và ion của nó, và hai đường của nước.
:::

Bạn có một cái bảng cho các tỉ phần, một dòng cho pH, và một hình vẽ cho thấy ai đang thức. Cả ba đều dựa trên hai cuốn sổ của @sec:spc-mass, một cho vật chất và một cho điện tích. Trước khi dùng chúng cho thức ăn và cho máu, hãy xem hai ý nghĩ mà chúng dẹp bỏ.
