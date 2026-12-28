---
title: Những chất rắn nở ra
source: content/M3-materials-chemistry/10-heat/03-solids-that-grow.md
source_hash: 92eef591
translator: agent:vi-2026-12
reviewed_by: ""
---
Một tấm đồng được dán vào silicon ở 20 °C. Không ai kéo nó và cũng không ai đẩy nó. Ở 100 °C, cả hai đều chịu ứng suất, và tấm bị cong. Lực ấy từ đâu ra?

## Vì sao liên kết dài ra {#sec:xpn-why-longer}

"Các nguyên tử rung mạnh hơn, nên chúng cần nhiều chỗ hơn." Nhiều người nói thế, nhưng như vậy chưa đủ. Hãy xem hai nguyên tử và năng lượng của liên kết giữa chúng, như ở P5 (@sec:shk-morse). Khi các nguyên tử rung, khoảng cách giữa chúng đi qua đi lại giữa hai đầu. Càng nhiều nhiệt thì khoảng đi lại càng rộng. Nếu thung lũng năng lượng dốc như nhau ở hai bên thì điểm *giữa* của khoảng đi lại vẫn ở chỗ cũ. Các nguyên tử rung mạnh hơn, mà chất rắn chẳng nở ra chút nào.

Nhưng thung lũng bị lệch. Đẩy hai nguyên tử lại gần nhau thì tốn nhiều. Kéo chúng ra xa thì tốn ít hơn, và càng xa càng ít hơn nữa. Vì vậy mỗi lần rung, chúng đi ra xa nhiều hơn đi vào, và điểm giữa dời ra ngoài.

::: figure fig:xpn-valley {fig=m3-10-valley-that-leans width=1 interactive=valley-that-leans}
Một liên kết vẽ thành thung lũng năng lượng, và điểm giữa hai đầu của khoảng rung. Đây là một mô hình với đường cong Morse của P5, không phải một chất rắn nhất định nào. Trên trang web, bạn thay đổi năng lượng.
:::

Với đường cong Morse, độ dời này tính ra trong một dòng.

::: derivation der:xpn-middle (Điểm giữa dời bao xa) {lean="none: phép biến đổi đại số với một lôgarit"}
*Ta cần:* đường cong Morse $V = D\,(1 - \mathrm{e}^{-ax})^2$ từ @eq:shk-morse, trong đó $x$ là khoảng cách tính từ đáy thung lũng ra ngoài.

1. Với năng lượng $V$, khoảng rung kết thúc ở chỗ $1 - \mathrm{e}^{-ax} = \pm\sqrt{V/D}$.
2. Vậy hai đầu là $x = -\dfrac{1}{a}\ln\!\big(1 \mp \sqrt{V/D}\big)$. Đầu phía ngoài có dấu trừ.
3. Điểm giữa là một nửa tổng của chúng. Hai lôgarit nhập lại làm một, vì $(1-\sqrt{V/D})(1+\sqrt{V/D}) = 1 - V/D$:
$$ x_\mathrm{mid} = -\frac{1}{2a}\ln\!\Big(1 - \frac{V}{D}\Big) \approx \frac{1}{2a}\,\frac{V}{D} . $$ {#eq:xpn-middle}

*Điều này nói gì.* Chỗ $x_\mathrm{mid}$ là điểm giữa. Độ dời tăng đều theo năng lượng, và năng lượng tăng đều theo nhiệt độ. Vì vậy, cứ mỗi kelvin, chất rắn lại dài thêm cùng một phần chiều dài. Thung lũng sâu, với $D$ lớn, thì dời ít hơn.
:::

## Con số cho sự nở {#sec:xpn-growth}

::: definition def:xpn-expansion (Sự nở nhiệt) {concept=thermal-expansion lean="none: định nghĩa của một con số đo được"}
**Sự nở nhiệt** là việc một chất rắn lớn ra khi nó ấm lên. *Hệ số nở dài* $\alpha_\mathrm{L}$ là phần chiều dài mà chất rắn dài thêm cho mỗi kelvin:
$$ \Delta L = \alpha_\mathrm{L}\, L\, \Delta T . $$ {#eq:xpn-expansion}
Hệ số này được cho bằng $10^{-6}\,\mathrm{K^{-1}}$, tức là bằng µm cho mỗi mét và mỗi kelvin.
:::

Thép có 11,7. Một thanh dài một mét dài thêm 11,7 µm cho mỗi kelvin, bằng khoảng một phần mười bề rộng một sợi tóc. F1 có con số cho *thể tích* (@sec:var-alpha-kappa). Một chất rắn nở như nhau theo mọi hướng thì con số cho thể tích lớn gấp ba.

Chất rắn nào nở ít nhất? Phép dẫn ở trên cho một gợi ý. Thung lũng sâu nghĩa là liên kết mạnh, và liên kết mạnh cũng có nghĩa là nhiệt độ nóng chảy cao.

::: figure fig:xpn-strong-bonds {fig=m3-10-strong-bonds-grow-less width=1}
Mười bốn kim loại. Đường kẻ là một quy tắc gần đúng: dài thêm 2 phần trăm cho đến lúc nóng chảy. Độ nở ở 20 °C lấy từ [@corruccini1961].
:::

Hãy nhân độ nở của một kim loại với nhiệt độ nóng chảy của nó tính bằng kelvin. Với mười bốn kim loại trong hình, bạn được từ 1,0 đến 2,4 phần trăm. Cho mỗi kelvin, tungsten nở ít hơn nhôm năm lần, nhưng nó còn nở tiếp trong số kelvin nhiều gấp bốn. Nói đại khái, một kim loại nóng chảy khi nhiệt đã làm nó dài thêm khoảng hai phần trăm.

Thuỷ tinh và gốm theo chiều của quy tắc chứ không theo con số. Thuỷ tinh silica chỉ có 0,5. Tấm lưới thưa gồm nhiều vòng của nó còn chỗ, nên nguyên tử có thể rung ngang vào các khoảng trống. Và giữa sắt và nickel có một hợp kim với khoảng 36 phần trăm nickel, nở ít hơn thép mười lần [@wikipediathermalexpansion2026]. Ở đó, trật tự từ của sắt thay đổi theo nhiệt và chống lại sự nở. Người ta chọn một hợp kim như thế khi một chiều dài phải giữ nguyên.

## Cho nó chỗ, hoặc trả bằng ứng suất {#sec:xpn-room}

Một thanh thép nằm giữa hai bức tường không xê dịch. Nó ấm lên 40 K. Nó muốn dài thêm một phần $\alpha_\mathrm{L}\Delta T$, mà không được. Vậy cũng như có người để cho nó dài ra rồi đẩy nó về bằng đúng biến dạng ấy. Ứng suất là môđun nhân với biến dạng này:
$$ \sigma = E\,\alpha_\mathrm{L}\,\Delta T . $$ {#eq:xpn-walls}

Với 200 GPa, đó là $200\,000 \times 11{,}7 \times 10^{-6} \times 40 = \qty{94}{MPa}$. Hãy xem trong công thức thiếu gì. *Chiều dài* không có mặt. Một thanh ngắn giữa hai bức tường chịu cùng ứng suất như một thanh dài.

Cách chữa thì rẻ. Hãy cho nó chỗ.

::: figure fig:xpn-gaps {fig=m3-10-gaps-in-a-bridge width=1}
Ba cách cho chỗ: một khe có răng, một con lăn dưới một đầu, và một khúc uốn vòng trong ống dài. Độ xê dịch được vẽ lớn quá mức.
:::

## Hai chất rắn bị buộc vào nhau {#sec:xpn-tied}

Bây giờ trở lại tấm đồng trên silicon. Không có bức tường nào giữ chúng. Mỗi tấm giữ tấm kia.

::: example ex:xpn-tied (Đồng trên silicon)
*Câu hỏi.* Một tấm đồng dài 10 mm nằm trên silicon. Cả hai ấm lên 80 K. Nếu được tự do, tấm đồng sẽ dài hơn bao nhiêu?

*Tính.* Hai con số là 16,7 và 2,3, tính bằng $10^{-6}$/K. Hiệu là 14,4. Vậy $14{,}4 \times 10^{-6} \times 80 \times \qty{10}{mm} = \qty{0.0115}{mm}$, tức 11,5 µm.

*Nhìn lại.* Đó là một phần mười sợi tóc, nghe chẳng là gì. Tính ra biến dạng thì nó là 1,2 phần nghìn. Lớp nằm giữa hai tấm phải chịu lấy phần này, mỗi lần con chip ấm lên rồi nguội đi. Nhiều lần nhỏ có thể cộng lại thành một vết nứt (Chương 13).
:::

Vì thế tấm nằm dưới con chip bị hỏi hai câu. Nó phải dẫn nhiệt, và phải nở như silicon. Đồng thắng câu đầu và thua câu sau. Ở câu sau, alumina gần silicon hơn nhiều, với 4,6.

Nếu hai dải đều mỏng, chúng tìm ra một lối khác. Chúng cong đi.

::: figure fig:xpn-double-strip {fig=m3-10-double-strip width=1 interactive=double-strip}
Hai dải dày bằng nhau, gắn vào nhau trên suốt chiều dài, gọi là băng kép. Dải nở nhiều hơn nằm ở phía ngoài của đoạn cong. Độ cong được tính ra, và chiều cao của nó được vẽ đúng cỡ thật. Trên trang web, bạn thay đổi nhiệt độ.
:::

::: derivation der:xpn-strip (Độ cong của một băng kép) {lean="none: phép biến đổi đại số với cân bằng của lực và của sự quay"}
*Ta cần:* hai dải có cùng bề dày $t$, bề rộng $b$ và môđun $E$. Một dải muốn dài hơn dải kia một phần $\Delta\alpha\,\Delta T$. Cặp dải uốn thành một cung có độ cong $c$, bằng 1 chia cho bán kính.

1. Dải nở nhiều hơn bị một lực $F$ ép lại. Dải kia bị kéo bằng cùng lực $F$. Mỗi lực gây ra biến dạng $F/(Ebt)$.
2. Hai lực cách nhau $t$, nên chúng làm quay với $Ft$. Hai dải bị uốn quay ngược lại, mỗi dải với $Ebt^3c/12$. Vậy $Ft = Ebt^3c/6$, và biến dạng là $F/(Ebt) = tc/6$.
3. Ở chỗ hai dải áp vào nhau, chúng có cùng một chiều dài. Phần chênh lệch khi tự do được bù bằng hai biến dạng ở bước 1 và bằng sự uốn của hai dải, mỗi dải $tc/2$:
$$ \Delta\alpha\,\Delta T = 2\cdot\frac{tc}{6} + 2\cdot\frac{tc}{2} = \frac{4}{3}\,tc . $$
4. Vậy
$$ c = \frac{3\,\Delta\alpha\,\Delta T}{4\,t} . $$ {#eq:xpn-strip}

*Điều này nói gì.* Môđun đã biến mất. Một cặp mỏng cong nhiều hơn một cặp dày. Với một dải dài $L$ được giữ ở một đầu, đầu kia dời đi khoảng $L^2c/2$.
:::

Một băng như thế biến nhiệt độ thành chuyển động mà không cần pin. Nó có thể đóng một chỗ tiếp điện hoặc quay một cây kim. Trong bài thực hành ở cuối chương, bạn tính một băng kép và vẽ nó đúng cỡ thật (@lab:xpn-two-strips-that-grow).

::: figure fig:xpn-check-bow {fig=m3-10-check-which-side-bows width=1}
Hai dải, A có 17 và B có 12 phần triệu cho mỗi kelvin. Chúng được gắn vào nhau ở 20 °C, và ở nhiệt độ ấy chúng thẳng.
:::

::: check chk:xpn-bow
1. Cặp dải trong @fig:xpn-check-bow được làm ấm lên 120 °C. Hình nào trong hai hình là đúng?
2. Cũng cặp dải ấy được làm lạnh xuống −30 °C. Bây giờ bạn thấy gì?
3. Một tấm thép có một lỗ tròn. Tấm thép ấm lên. Cái lỗ to ra hay nhỏ lại?
4. Một thanh ray thép nằm sát giữa hai thanh khác, không có khe. Người ta làm nó ngắn đi một nửa. Ứng suất của nó trong một ngày nóng thay đổi thế nào?
:::
