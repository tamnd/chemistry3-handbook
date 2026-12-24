---
title: Đếm ở trên đỉnh
source: content/P4-chemical-kinetics/08-over-the-pass/02-counting-at-the-top.md
source_hash: 7a69070f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn ngồi trên đèo với một cây bút chì. Trước mặt bạn là một đoạn đường ngắn và phẳng, và bạn đánh dấu hai đầu của nó bằng hai hòn đá. Trong một giờ có bao nhiêu người đi qua?

Hãy nhìn đoạn đường ấy. Giả sử trung bình có bốn người đứng giữa hai hòn đá, một nửa trong số họ đi sang phải, và mỗi người như thế cần một phút để đi từ hòn đá này đến hòn đá kia. Khi ấy mỗi phút có hai người rời đoạn đường ở phía bên phải, và trong một giờ có 120 người. Bạn không hỏi ai xem họ từ đâu tới. Số người đi qua là
$$ \text{số người trên đoạn đường đi sang phải} \times \frac{\text{tốc độ}}{\text{chiều dài đoạn đường}}. $$ {#eq:pas-flow}

::: figure fig:pas-count-at-the-top {fig=p4-08-count-at-the-top width=1}
Phép đếm trên đèo. Trên đoạn đường ngắn có bao nhiêu người, bao nhiêu người trong số đó đi sang phải, và nhanh đến đâu?
:::

Với các phân tử, chúng ta cần hai điều: có bao nhiêu phân tử ở trên đỉnh, và chúng đi nhanh đến đâu. Bạn đã biết cả hai, trong một bộ quần áo khác.

## Trên đỉnh có bao nhiêu? {#sec:pas-how-many}

Hãy đặt một phân tử vào một đám đông ấm. Nó có thể ở trong nhiều trạng thái: ở đây hay ở kia, chậm hay nhanh, đang xoay hay đang dao động. Khi có cân bằng, các trạng thái được lấp đầy theo một quy tắc. Một trạng thái tốn thêm năng lượng $E$ thì được lấp ít hơn, theo thừa số $\mathrm{e}^{-E/k_\mathrm{B}T}$. (P1 tìm ra thừa số này cho các tốc độ trong chất khí, @eq:gas-maxwell. P2 dùng nó cho phần nằm trên một độ cao, @der:fas-fraction-above.)

Vậy số phân tử ở một nơi phụ thuộc vào hai điều: nơi ấy cao bao nhiêu, và nó có *bao nhiêu trạng thái*. Ở cùng một độ cao, một đồng cỏ rộng có chỗ cho nhiều người hơn một con đường hẹp.

Đếm các trạng thái thế nào khi một phân tử chuyển động dọc theo một đường? Cơ học lượng tử có một quy tắc đơn giản cho việc này. Hãy vẽ một hình có vị trí trên một trục và động lượng $p = mv$ trên trục kia. Một trạng thái cần một diện tích cỡ hằng số Planck $h$. Vậy một đoạn đường dài $\delta$ và một dải động lượng $\mathrm{d}p$ gộp lại có $\delta\,\mathrm{d}p/h$ trạng thái. Đây là chỗ $h$ bước vào hoá học trong chương này, và là chỗ duy nhất.

Chúng ta viết $q$ cho số trạng thái mà hơi ấm với tới được, mỗi trạng thái được đếm với thừa số của nó. Đó là một con số không có đơn vị. P6 là nhà của phép đếm này. Ở đây chúng ta chỉ cần ý nghĩa của nó: *$q$ lớn, nhiều chỗ*.

## Chúng rời đi nhanh đến đâu? {#sec:pas-how-fast}

Ở trên đỉnh, con đường phẳng. Trong khoảnh khắc đó một phân tử chuyển động tự do, với các tốc độ của đám đông ấm. Ở P1 bạn đã gặp đám đông trong ba chiều. Ở đây chúng ta chỉ cần một hướng. Những phân tử đi sang phải có tốc độ trung bình $\sqrt{2k_\mathrm{B}T/(\pi m)}$, trong đó $m$ là khối lượng chuyển động dọc theo con đường.

Bây giờ hãy ghép hai điều lại.

::: derivation der:pas-count-at-the-top (Từ phép đếm đến tốc độ) {lean="none: một tích phân của hàm mũ của một bình phương, và một tích"}
Lấy các phân tử của một loại, A, ở trong thung lũng, và một đoạn ngắn dài $\delta$ ở trên đỉnh.

*Bước 1. Các trạng thái trên đoạn đường.* Chuyển động dọc theo con đường có $\delta\,\mathrm{d}p/h$ trạng thái trong mỗi dải động lượng. Mỗi trạng thái tốn thêm năng lượng $p^2/2m$ so với việc đứng yên trên đỉnh. Cộng tất cả lại cùng với các thừa số của chúng:
$$ q_\text{đường} = \frac{\delta}{h}\int_{-\infty}^{\infty}\mathrm{e}^{-p^2/2mk_\mathrm{B}T}\,\mathrm{d}p = \frac{\delta\,\sqrt{2\pi m k_\mathrm{B}T}}{h}. $$
Mọi chuyển động khác ở trên đỉnh, ngang qua con đường, xoay và dao động, có số đếm $q^\ddagger$.

*Bước 2. Cân bằng.* Gọi $q_\mathrm{A}$ là số đếm trong thung lũng, và $E_0$ là độ cao của trạng thái thấp nhất trên đèo so với trạng thái thấp nhất trong thung lũng, tính cho một mol. Nếu đoạn đường cân bằng với thung lũng, số các phân tử tỉ lệ với các số đếm:
$$ \frac{N_\text{đoạn}}{N_\mathrm{A}} = \frac{\delta\,\sqrt{2\pi m k_\mathrm{B}T}}{h}\;\frac{q^\ddagger}{q_\mathrm{A}}\;\mathrm{e}^{-E_0/RT}. $$

*Bước 3. Dòng.* Một nửa số phân tử trên đoạn đường đi sang phải. Tốc độ trung bình của chúng là $\sqrt{2k_\mathrm{B}T/(\pi m)}$. Theo @eq:pas-flow, số phân tử rời đi trong một giây là
$$ r = \tfrac{1}{2}\,N_\text{đoạn}\;\frac{1}{\delta}\sqrt{\frac{2k_\mathrm{B}T}{\pi m}}. $$

*Bước 4. Tích.* Chiều dài $\delta$ triệt tiêu. Từ các căn chỉ còn lại
$$ \tfrac{1}{2}\cdot\frac{\sqrt{2\pi m k_\mathrm{B}T}}{h}\cdot\sqrt{\frac{2k_\mathrm{B}T}{\pi m}} = \tfrac{1}{2}\cdot\frac{2k_\mathrm{B}T}{h} = \frac{k_\mathrm{B}T}{h}. $$
Khối lượng cũng đã triệt tiêu. Chia cho $N_\mathrm{A}$, và hằng số bậc một là
$$ k = \frac{k_\mathrm{B}T}{h}\;\frac{q^\ddagger}{q_\mathrm{A}}\;\mathrm{e}^{-E_0/RT}. $$ {#eq:pas-count}
:::

Hãy dừng lại một chút ở bước 4. Bạn đặt hai hòn đá ở đâu tuỳ ý, và kết quả không khác đi. Thế là tốt, vì chẳng ai bảo bạn phải đặt chúng ở đâu. Đoạn dài hơn thì chứa nhiều phân tử hơn, nhưng mỗi phân tử cần nhiều thời gian hơn để rời đi. Phân tử nặng hơn thì đi chậm hơn, nhưng ở cùng hơi ấm nó có nhiều trạng thái hơn. Cả hai triệt tiêu đến thừa số cuối cùng (@fig:pas-short-strip).

::: figure fig:pas-short-strip {fig=p4-08-short-strip width=1}
Một đoạn ngắn và một đoạn dài gấp ba. Trên đoạn dài có số người gấp ba, và mỗi người trong số họ mất thời gian gấp ba để rời đi. Trong một phút, số người đi qua vẫn như nhau.
:::

## Sáu triệu triệu trong một giây {#sec:pas-the-number}

Thứ còn lại ở phía trước là $k_\mathrm{B}T/h$. Ở 25 °C nó bằng
$$ \frac{k_\mathrm{B}T}{h} = \frac{\qty{1.3806e-23}{J/K}\times\qty{298.15}{K}}{\qty{6.6261e-34}{J.s}} = \qty{6.21e12}{1/s}. $$ {#eq:pas-the-number}
Trong nó không có phân tử nào. Nó như nhau với một phân tử khí nhỏ và với một protein, và nó tăng theo một đường thẳng cùng với nhiệt độ (@fig:pas-six-times-ten).

::: figure fig:pas-six-times-ten {fig=p4-08-six-times-ten-to-the-twelve width=0.85}
Con số $k_\mathrm{B}T/h$ theo nhiệt độ. Đó là một đường thẳng đi qua gốc toạ độ, và nó không biết đến chất nào.
:::

Nó có nghĩa gì? O1 gọi nó là số lần thử trong một giây (@eq:hil-from-height-to-k). Đó là một từ dễ nhớ. Nhưng đừng nghĩ đến một phân tử lao vào ngọn đồi sáu triệu triệu lần trong một giây. Không chuyển động nào trong phân tử cần phải có tần số này. Con số ấy là một nửa đám đông, một tốc độ trung bình và kích thước của một trạng thái lượng tử, ghép lại với nhau.

::: example ex:pas-how-many-at-the-top (Lúc này ai đang ở trên ấy?)
Một giai đoạn có độ cao 80 kJ/mol ở 25 °C, đã gồm mọi số đếm. Trong một mol, lúc này có bao nhiêu phân tử ở trên đèo, và chúng ở lại bao lâu?

Hãy chọn đoạn đường ngắn đến mức nó chỉ có chỗ cho một trạng thái của chuyển động dọc theo con đường. Khi ấy phần ở trên đó là $\mathrm{e}^{-80/2{,}479} = 9{,}6 \times 10^{-15}$. Trong một mol, đó là $9{,}6 \times 10^{-15} \times 6{,}02 \times 10^{23} = 5{,}8 \times 10^{9}$ phân tử. Gần như không có ai: nếu một mol ấy là toàn bộ người trên Trái Đất thì trên đèo có chưa đến một phần mười nghìn của một người.

Theo @eq:pas-count, nơi ấy trống đi $6{,}2 \times 10^{12}$ lần trong một giây, nên mỗi phân tử ở lại khoảng 0,16 ps. Trong thời gian ấy ánh sáng đi được 0,05 mm. Dòng là $5{,}8 \times 10^{9} \times 6{,}2 \times 10^{12} = 3{,}6 \times 10^{22}$ phân tử trong một giây, 6 phần trăm của một mol. Một nơi gần như trống không, mà cánh cửa không bao giờ khép, dọn hết cả một mol trong khoảng một phút.
:::

## Công thức ở dạng mà bạn sẽ dùng {#sec:pas-eyring}

@eq:pas-count có hình dạng của một hằng số cân bằng: một tỉ số của các số đếm, nhân với một hàm mũ có năng lượng. Vậy hãy đặt cho nó cái tên như thế. Gọi nó là $K^\ddagger$, và nhớ rằng chuyển động dọc theo con đường không còn ở trong nó nữa. Hằng số cân bằng nào cũng có một năng lượng Gibbs, $\Delta G^\circ = -RT\ln K$ (@der:far-k-gibbs), và một năng lượng Gibbs có bên trong nó một enthalpy và một entropy. Thế là ta có phương trình của chương này.

::: law law:pas-eyring (Phương trình Eyring) {evidence=lab:pas-eyring-1921 lean="none: đổi tên phép đếm bằng K = exp(-G/RT)"}
Ở nhiệt độ $T$, một giai đoạn có $m$ hạt tham gia có hằng số
$$ k = \kappa\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{-\Delta G^\ddagger/RT} = \kappa\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{\Delta S^\ddagger/R}\,\mathrm{e}^{-\Delta H^\ddagger/RT}. $$ {#eq:pas-eyring}
Ở đây $c^\circ$ là nồng độ chuẩn, và $\kappa$ là phần những phân tử đi qua mà không quay lại. Nếu không ai quay lại thì $\kappa = 1$. **Phương trình Eyring** đúng khi đỉnh cân bằng với thung lũng, và khi việc đi qua đỉnh là một chuyển động bình thường của các hạt nhân trên một mặt duy nhất.
:::

Có hai chữ cái mới. Với $m = 2$, số đếm ở trên đỉnh được so với *hai* hạt tự do trong một thể tích, và hằng số có đơn vị của nồng độ ở dưới vạch. Thừa số $(c^\circ)^{1-m}$ mang đơn vị này, và @sec:pas-standard-state cho thấy nó làm gì với độ cao. Chữ $\kappa$ là chỗ thật thà cho mọi điều mà những người đi đường làm sau khi bạn đã đếm họ. Chúng ta đặt nó bằng một cho đến @sec:where-it-breaks.

## Chúng ta đã giả định điều gì? {#sec:pas-what-we-assumed}

Có một chỗ phép dẫn đi nhanh. "Nếu đoạn đường cân bằng với thung lũng." Vì sao lại phải thế? Các phân tử rời đỉnh liên tục, và ở phía bên phải, lúc phản ứng mới bắt đầu, chẳng có gì quay về. Trông như thế không giống cân bằng.

Lập luận là như sau. Trước hết hãy đợi đến khi cả phản ứng cân bằng. Khi ấy đỉnh cân bằng với cả hai thung lũng, và số đi sang phải bằng số đi sang trái. Những phân tử đi sang phải đến từ thung lũng bên trái. Bây giờ hãy lấy đi mọi thứ trong thung lũng bên phải. Những phân tử đến từ bên phải thì không còn. Nhưng những phân tử đến từ bên trái không nhận ra điều đó. Chúng đi lên và đi qua như trước (@fig:pas-one-way-traffic). Vậy chúng ta chỉ đếm chúng, và với chúng thì con số của trạng thái cân bằng vẫn đúng.

::: figure fig:pas-one-way-traffic {fig=p4-08-one-way-traffic width=1}
Bên trái, cả hai thung lũng đều đầy và cân bằng: ở trên đỉnh có một dòng đi sang phải và một dòng đi sang trái. Bên phải, thung lũng bên phải trống. Dòng từ bên trái vẫn như trước. Hình vẽ minh hoạ.
:::

Để lập luận này đúng, ba điều phải đúng.

1. *Thung lũng bên trái là một đám đông ấm.* Những phân tử đi mất qua đèo phải được thay đủ nhanh, nhờ các va chạm, để các trạng thái cao vẫn đầy (@fig:pas-balance-with-the-top).
2. *Ai đã qua là qua hẳn.* Một phân tử ở trên đỉnh đi sang phải thì đi xuống đến tận đáy, và không quay lại.
3. *Con đường đi qua là một chuyến đi bình thường.* Dọc theo con đường, các hạt nhân chuyển động như trong cơ học của Newton, và các electron ở lại trạng thái thấp nhất của chúng.

::: figure fig:pas-balance-with-the-top {fig=p4-08-balance-with-the-top width=1}
Giả định của phép đếm. Các phân tử luôn trèo lên và rơi xuống do va chạm. Chỉ một ít trong số chúng ra đi qua đỉnh, và những phân tử khác lấp vào chỗ của chúng.
:::

Không điều nào trong số này là một định luật của tự nhiên. Chúng là những ván cược, và trong phần lớn các bình thì đó là những ván cược tốt. @sec:where-it-breaks cho thấy mỗi ván cược bị thua như thế nào.

::: check chk:counting-at-the-top
1. Trên một con đèo, bạn đếm được 12 người trên một đoạn 30 m. Một nửa trong số họ đi sang phải với tốc độ 1,5 m/s. Trong một phút có bao nhiêu người đi qua sang phải?
2. Bạn làm đoạn đường dài gấp đôi. Số đếm và dòng thay đổi ra sao?
3. $k_\mathrm{B}T/h$ bằng bao nhiêu ở 0 °C và ở 100 °C? Sự thay đổi này có làm một phản ứng nhanh lên nhiều được không?
4. Trong @fig:pas-check-assumptions, những câu nào trong bốn câu là giả định của lí thuyết, và câu nào là kết quả?
:::

::: figure fig:pas-check-assumptions {fig=p4-08-check-assumptions width=1}
Dành cho câu hỏi 4 của phần tự kiểm tra. Bốn câu về con đèo.
:::

Bây giờ bạn đi được từ một độ cao đến một tốc độ. Trong phòng thí nghiệm, bạn đứng ở đầu kia: bạn có một tốc độ và muốn biết độ cao.
