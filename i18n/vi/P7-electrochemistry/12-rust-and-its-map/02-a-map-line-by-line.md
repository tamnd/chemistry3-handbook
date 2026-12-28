---
title: Tấm bản đồ, từng đường một
source: content/P7-electrochemistry/12-rust-and-its-map/02-a-map-line-by-line.md
source_hash: daf55fa9
translator: agent:vi-2026-12
reviewed_by: ""
---

Sắt có thể là kim loại, là ion mang hai hay ba điện tích dương, hoặc là một oxide. Trong một thứ nước cho sẵn, dạng nào bền? Hai con số quyết định việc ấy: điện thế của kim loại và pH. Vậy hãy lấy một tờ giấy, ghi pH dọc theo cạnh dưới và điện thế dọc theo cạnh bên. Rồi ở mỗi điểm hãy hỏi: ở đây dạng nào của sắt có năng lượng thấp nhất?

Câu trả lời chia tờ giấy thành các vùng, như các quốc gia trên bản đồ. Bạn chỉ còn phải tìm các đường biên.

::: definition def:pou-map (Bản đồ theo điện thế và pH) {lean="none: một định nghĩa"}
**Giản đồ Pourbaix** của một kim loại là tấm bản đồ có pH ở cạnh dưới và điện thế của kim loại ở cạnh bên. Mỗi vùng mang tên dạng của kim loại bền ở đó, với một nhiệt độ đã chọn và một lượng ion tan đã chọn.
:::

Tên ấy lấy theo Marcel Pourbaix, người nghĩ ra loại bản đồ này và làm cả một tập bản đồ [@wikipediapourbaix2026]. Mỗi đường biên là một định luật Nernst, và bạn biết định luật ấy từ Chương 5.

## Ba loại đường {#sec:pou-three-kinds}

Hãy nhìn xem có gì đi qua khi dạng này đổi thành dạng kia. Có electron đi qua không? Có ion hydrogen tham gia không? Có ba trường hợp, và mỗi trường hợp cho một loại đường riêng.

::: figure fig:pou-three-kinds-of-lines {fig=p7-12-three-kinds-of-lines width=1}
Chỉ electron, chỉ ion hydrogen, hoặc cả hai. Hướng của đường suy ra từ những gì đi qua, trước khi bạn biết một con số nào.
:::

Nếu chỉ electron đi qua thì pH không quan trọng, và đường nằm ngang. Nếu chỉ $\ce{H+}$ tham gia thì điện thế không quan trọng, và đường đứng thẳng. Nếu cả hai tham gia thì đường nghiêng.

## Một đường nằm ngang {#sec:pou-level-line}

Hãy bắt đầu với đường biên giữa sắt và ion của nó:
$$ \ce{Fe^2+(aq) + 2e- -> Fe(s)}. $$
Trong đó không có ion hydrogen nào. Vậy chỉ cần một con số, điện thế ứng với một lượng $\ce{Fe^2+}$ đã chọn.

Lượng nào? Một cốc nước sạch hoàn toàn không có sắt, và theo Nernst thì khi ấy sắt nào cũng tan ra một chút. Ta cần một quy ước: ta nói "nó tan" khi trong nước sẽ có hơn $10^{-6}$ mol/L. Đó là \qty{0.06}{mg} trong một lít. Những người vẽ loại bản đồ này đã dùng lượng ấy từ lâu, và ta làm theo. Đây là một lựa chọn chứ không phải định luật, và bên dưới bạn sẽ thấy một lựa chọn khác làm thay đổi những gì.

::: example ex:pou-iron-line (Đường đầu tiên)
Đường biên giữa sắt và $\ce{Fe^2+}$ với $10^{-6}$ mol/L nằm ở đâu?

*Bảng số.* Năng lượng Gibbs tạo thành của $\ce{Fe^2+(aq)}$ là −78,90 kJ/mol [@wagman1968], nên $E^\circ = \frac{-78{\,}900}{2 \times 96{\,}485} = \qty{-0.409}{V}$.

*Lượng ion.* Hai electron đi qua, nên mỗi lần nhân mười dời đường đi $59{,}16/2 = \qty{29.6}{mV}$. Sáu lần nhân mười làm thành $6 \times 0{,}02958 = \qty{0.177}{V}$, đi xuống, vì dạng oxi hoá rất loãng.
$$ E = -\qty{0.409}{} - \qty{0.177}{} = \qty{-0.586}{V}. $$

*Đọc kết quả.* Dưới −0,586 V kim loại ở lại, và trên mức ấy kim loại đi ra nước, ở mọi pH.
:::

::: figure fig:pou-first-line {fig=p7-12-first-line width=0.85}
Đường biên đầu tiên trên một tấm bản đồ trống. Hình tính ra từ [@wagman1968] cho $10^{-6}$ mol/L và 25 °C. Ta coi mỗi hoạt độ bằng nồng độ.
:::

## Một đường đứng thẳng {#sec:pou-upright-line}

Bây giờ là một đường biên không có electron. Ở điện thế cao, sắt đã mất ba electron, và nó có thể là ion hoặc oxide:
$$ \ce{Fe2O3(s) + 6H+(aq) -> 2Fe^3+(aq) + 3H2O(l)}. $$
Ở đây không có gì nhường hay nhận electron. Acid hoà tan oxide, như bạn đã biết ở cặn vôi. Vậy vôn kế không có tiếng nói. Chỉ pH quyết định, và đường biên đứng thẳng.

Năng lượng Gibbs của phản ứng này là +21,4 kJ/mol [@wagman1968], và $\lg K = -3{,}75$. Với $K = [\ce{Fe^3+}]^2/[\ce{H+}]^6$ ta được $-3{,}75 = 2 \times (-6) + 6\,\mathrm{pH}$, nên đường biên đứng ở pH 1,37. Ở bên phải nó, $\ce{Fe^3+}$ kết tủa thành chất rắn. Vì thế bạn chỉ thấy nước sắt màu vàng khi có acid mạnh.

::: figure fig:pou-upright-line {fig=p7-12-upright-line width=0.85}
Loại thứ hai. Đường biên giữa $\ce{Fe^3+}$ tan và $\ce{Fe2O3}$ rắn đứng ở pH 1,37 và không để ý gì đến điện thế. Tính như trong @fig:pou-first-line.
:::

## Một đường nghiêng {#sec:pou-leaning-line}

Phần lớn đường biên có cả hai. Khi một oxide trả kim loại của mình lại cho nước ở dạng $\ce{Fe^2+}$, nó nhận electron, và oxygen của nó cần ion hydrogen để thành nước:
$$ \ce{Fe2O3(s) + 6H+(aq) + 2e- -> 2Fe^2+(aq) + 3H2O(l)}. $$

::: derivation der:pou-slope-of-a-line (Một đường biên nghiêng bao nhiêu) {lean="none: định luật Nernst là tiền đề, và độ dốc chỉ là một dòng đại số"}
Ta tìm điện thế của một đường biên khi có $m$ ion hydrogen và $z$ electron đi vào ở vế trái.

*Bước 1. Định luật Nernst.* Với phản ứng $\text{ox} + m\,\ce{H+} + z\,\ce{e-} \rightarrow \text{red} + \text{nước}$, định luật nói
$$ E = E^\circ - \frac{RT}{zF}\ln\frac{Q}{[\ce{H+}]^m}, $$
trong đó $Q$ chứa các ion của kim loại, còn chất rắn và nước tính là 1.

*Bước 2. Tách pH ra.* Vì $\ln[\ce{H+}]^m = -m\,\mathrm{pH}\,\ln 10$,
$$ E = E^\circ - \frac{RT\ln 10}{zF}\lg Q - \frac{m}{z}\,\frac{RT\ln 10}{F}\,\mathrm{pH}. $$ {#eq:pou-border}

*Bước 3. Đọc độ dốc.* Ở 25 °C, đường biên giảm $\frac{m}{z} \times 59{,}16$ mV cho mỗi đơn vị pH. Với $m = 0$ nó nằm ngang. Với $z = 0$ thì không có $E$ nào cả, và đường đứng thẳng.
:::

Vậy bạn đọc được độ dốc ngay từ phương trình, không cần bảng nào. Đếm số $\ce{H+}$ rồi chia cho số electron.

::: example ex:pou-leaning-line (Sáu ion hydrogen và hai electron)
Đường biên giữa $\ce{Fe2O3}$ và $\ce{Fe^2+}$ nằm ở đâu?

*Độ dốc.* $m/z = 6/2 = 3$, nên đường giảm $3 \times 59{,}16 = \qty{177.5}{mV}$ cho mỗi đơn vị pH. Thế là dốc.

*Điểm bắt đầu.* Năng lượng Gibbs của phản ứng là −127,0 kJ/mol [@wagman1968], nên $E^\circ = 127{\,}000/(2 \times 96{\,}485) = \qty{0.658}{V}$. Với hai ion $\ce{Fe^2+}$ ở $10^{-6}$ mol/L ta có $\lg Q = -12$, và điều này nâng đường lên $12 \times 0{,}02958 = \qty{0.355}{V}$:
$$ E = \qty{1.013}{} - \qty{0.1775}{}\,\mathrm{pH}. $$

*Thử lại.* Ở pH 7 ta được −0,230 V. Vậy nước trung tính có điện thế cao hơn mức này giữ cho gỉ vẫn là gỉ. Dưới mức ấy gỉ có thể tan ra. Bùn không có không khí, sâu dưới đáy hồ, làm đúng như thế với sắt trong nó.
:::

::: figure fig:pou-leaning-line {fig=p7-12-leaning-line width=0.85}
Loại thứ ba. Đường biên giảm 0,1775 V cho mỗi đơn vị pH, vì sáu ion hydrogen đi cùng hai electron. Tính như trong @fig:pou-first-line.
:::

## Các vùng gặp nhau {#sec:pou-fields-that-meet}

Sắt còn một chất rắn quan trọng nữa, magnetite màu đen, $\ce{Fe3O4}$. Nó nằm giữa kim loại và $\ce{Fe2O3}$. Thêm nó vào, bản đồ có bảy đường biên. Bạn không cần bảy bảng số. Hai đường biên cắt nhau ở một điểm thì định luôn đường thứ ba, vì ở điểm ấy ba dạng có năng lượng bằng nhau.

::: figure fig:pou-close-the-fields {fig=p7-12-close-the-fields width=1 interactive=close-the-fields}
Các đường lần lượt hiện ra, và các vùng khép lại. Hình cuối là bản đồ của sắt. Trên giấy bạn thấy bốn chặng, còn trên trang mạng bạn thêm từng đường biên một. Mỗi đường biên dừng ở chỗ một dạng thứ ba tiếp quản. Hình tính ra từ [@wagman1968].
:::

::: example ex:pou-three-meet (Nơi ba dạng gặp nhau)
Sắt, $\ce{Fe^2+}$ và $\ce{Fe3O4}$ gặp nhau ở đâu? Còn $\ce{Fe^2+}$, $\ce{Fe3O4}$ và $\ce{Fe2O3}$ gặp nhau ở đâu?

*Các đường.* Đường biên giữa magnetite và sắt là $E = -0{,}087 - 0{,}0592\,\mathrm{pH}$ (tám $\ce{H+}$ và tám electron). Đường biên giữa $\ce{Fe2O3}$ và magnetite là $E = 0{,}214 - 0{,}0592\,\mathrm{pH}$ (hai và hai).

*Điểm thứ nhất.* Sắt và $\ce{Fe^2+}$ ở −0,586 V. Vậy $-0{,}087 - 0{,}0592\,\mathrm{pH} = -0{,}586$, và pH = 8,45.

*Điểm thứ hai.* $1{,}013 - 0{,}1775\,\mathrm{pH} = 0{,}214 - 0{,}0592\,\mathrm{pH}$ cho pH = 6,75, và ở đó $E = \qty{-0.185}{V}$.

*Một cách khác.* Đường biên giữa $\ce{Fe3O4}$ và $\ce{Fe^2+}$ là $E = 1{,}412 - 0{,}2366\,\mathrm{pH}$. Hãy đặt 8,45 và 6,75 vào. Bạn được −0,587 và −0,185 V, vậy nó đi qua cả hai điểm.
:::

::: figure fig:pou-three-fields-meet {fig=p7-12-three-fields-meet width=0.9}
Hai điểm gặp nhau của @ex:pou-three-meet, phóng to. Ở mỗi điểm, ba dạng của sắt có năng lượng thấp như nhau. Giữa hai điểm, vùng của magnetite kết thúc thành một cái nêm.
:::

Nếu bạn chọn một lượng sắt tan khác thì sao? Khi ấy mọi đường biên có ion dời đi, còn đường biên giữa hai chất rắn thì ở lại.

::: figure fig:pou-other-amount-other-line {fig=p7-12-other-amount-other-line width=0.95}
Bản đồ cho $10^{-6}$ mol/L (nét liền) và cho $10^{-2}$ mol/L (nét đứt). Khi có nhiều sắt hơn trong nước, vùng của $\ce{Fe^2+}$ co lại từ hai phía, tới hai đơn vị pH ở hai góc của nó. Hình tính ra từ [@wagman1968].
:::

Vậy bản đồ không ghi lượng ion thì chỉ là nửa tấm bản đồ. Trước khi dùng một tấm trong sách, hãy tìm con số ấy ở lời chú của hình.

Còn một nguồn nghi ngờ thứ hai, và nó lớn hơn bạn nghĩ. Bảng của NBS có −78,90 kJ/mol cho $\ce{Fe^2+(aq)}$. Một bảng của Cục Khảo sát Địa chất Hoa Kỳ năm 1995 có −90,0 ± 2,0 [@robie1995]. Chênh nhau 11 kJ/mol, tức là \qty{58}{mV}. Vùng của $\ce{Fe^2+}$ rộng ra, và mép phải của nó dời đi trọn một đơn vị pH. Trong @exr:pou-another-iron bạn sẽ vẽ nó. Trong cuốn này ta giữ bảng cũ hơn, để mọi thế của ta khớp với nhau.

::: figure fig:pou-check-which-line {fig=p7-12-check-which-line width=1}
Cho câu hỏi thứ nhất dưới đây. Bốn phương trình và bốn hướng, đã xáo lên.
:::

::: check chk:a-map-line-by-line
1. Hãy nối mỗi phương trình của @fig:pou-check-which-line với đường của nó: nằm ngang, đứng thẳng, giảm 59 mV, giảm 118 mV.
2. Đường của $\ce{Fe^2+}$ và sắt dừng ở pH 8,45. Nếu bạn vẽ nó tiếp sang phải thì sao?
3. Bạn nâng nhiệt độ lên 60 °C. Độ dốc của một đường nghiêng lớn lên hay nhỏ đi? Bao nhiêu, khi $m = z$? Hãy dùng $\frac{RT}{F}\ln 10 = \qty{66.1}{mV}$.
4. Trên một bản đồ như thế, có đường biên nào *đi lên* từ trái sang phải được không? Khi ấy cái gì phải đứng ở vế nào?
:::

Bạn đã có một tấm bản đồ với các quốc gia trên đó. Bây giờ nước bước vào, vì sắt không bao giờ gặp điện thế và pH mà không có nước. Nước cũng có đường biên, và chúng quyết định một miếng sắt trong cốc có thể làm gì.
