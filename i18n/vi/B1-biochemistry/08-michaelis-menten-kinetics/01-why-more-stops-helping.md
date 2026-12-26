---
title: Vì sao thêm nữa cũng vô ích
source: content/B1-biochemistry/08-michaelis-menten-kinetics/01-why-more-stops-helping.md
source_hash: 3972ba35
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy theo dõi một cái túi trong chốc lát. Nó trống, rồi một phân tử đường đi vào. Trong một khoảnh khắc, túi đầy. Rồi đường đi ra, đã bị cắt hoặc còn nguyên, và túi lại trống. Một enzyme chỉ có hai trạng thái ấy, *trống* và *đầy*, và nó chỉ làm ra sản phẩm khi đang đầy.

## Đếm những túi đầy {#sec:mmk-count-seats}

Hãy hình dung mười hai enzyme trong một giọt nước, mỗi enzyme có một túi. Trong một dung dịch loãng, túi để trống gần như suốt thời gian. Có thể nói là nó "chờ", nhưng trong nó không có gì mệt đi cả. Gấp đôi đường thì phân tử đường ghé qua thường xuyên gấp đôi. Bây giờ hãy sang đầu kia. Trong một thứ si-rô đặc, túi vừa trống là có ngay một phân tử đường mới chui vào. Gần như cả mười hai túi đều đầy. Gấp đôi đường lần nữa thì còn gì thay đổi được? Hầu như chẳng còn túi trống nào để lấp (@fig:mmk-seats).

::: figure fig:mmk-seats {fig=b1-08-seats-and-queue width=1}
Vẫn mười hai enzyme ấy ở ba lượng cơ chất (hình do máy tính tính ra; các vị trí là ngẫu nhiên). Từ trái sang phải có 3, 6 và 10 túi đầy. Dưới mỗi khung là điểm của nó trên đường cong.
:::

Bức hình và đường cong là một. Đi sang phải trên đường cong thì các túi đầy lên. Chiều cao của đường cong là *phần số túi đang đầy*. Nhiều người học biết bức hình, biết cả đường cong, mà vẫn không thấy hai thứ thuộc về nhau, như các cuộc phỏng vấn sinh viên đã cho thấy [@rodriguez2019a]. Vậy lần nào nhìn một đường cong như thế, bạn hãy tự nhắc: *lên cao nghĩa là đầy*.

## Định luật {#sec:mmk-law}

Có bao nhiêu túi đang đầy? Trong giọt nước có bốn thứ: E là enzyme có túi trống, S là cơ chất, ES là enzyme đầy, và P là sản phẩm (@fig:mmk-scheme).

::: figure fig:mmk-scheme {fig=b1-08-scheme-of-four width=0.95}
Sơ đồ phản ứng. Có một lối vào và hai lối ra. Trên mỗi mũi tên là hằng số tốc độ của nó.
:::

::: theorem thm:mmk-law (Định luật của Michaelis và Menten) {lean="none: phép cân bằng là một phép gần đúng, và phần đại số ở @der:cat-saturation đã được máy tính kiểm tra"}
Một enzyme có một túi cho một cơ chất. Ở trạng thái dừng, lúc bắt đầu lần đo, và khi cơ chất nhiều hơn enzyme rất nhiều, tốc độ là
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:mmk-law}
:::

::: derivation der:mmk-law (Định luật từ đâu ra)
Gọi $f$ là phần số túi đang đầy. *Lấp vào:* với mỗi enzyme trống, cơ chất tìm được túi với tốc độ $k_1[\mathrm{S}]$, và phần đang trống là $1 - f$. *Trống ra:* cơ chất đi ra nguyên vẹn với $k_{-1}$, hoặc nó phản ứng với $k_\mathrm{cat}$.

Một khoảnh khắc sau lúc đầu, hai bên bằng nhau. Đó là trạng thái dừng:
$$ k_1[\mathrm{S}]\,(1 - f) = (k_{-1} + k_\mathrm{cat})\,f. $$
Hãy chia cho $k_1$ và cho ba hằng số một cái tên chung, $K_\mathrm{M} = (k_{-1} + k_\mathrm{cat})/k_1$. Khi đó $[\mathrm{S}](1 - f) = K_\mathrm{M}f$, và
$$ f = \frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:mmk-full-share}
Mỗi enzyme đầy làm $k_\mathrm{cat}$ lượt trong một giây. Vậy $r = k_\mathrm{cat}[\mathrm{E}]_0\,f$, và giá trị lớn nhất, khi $f = 1$, là $r_\mathrm{max} = k_\mathrm{cat}[\mathrm{E}]_0$.
:::

::: lean der:mmk-law
**Máy tính đã kiểm tra điều này.** Lean kiểm tra phần đại số: lấp vào và trống ra bằng nhau khi và chỉ khi phần số túi đang đầy là $[\mathrm{S}]/(K_\mathrm{M} + [\mathrm{S}])$ với $K_\mathrm{M}$ này. Việc hai bên bằng nhau một khoảnh khắc sau lúc đầu thì đưa vào làm giả thiết. Đó là một giả thiết về enzyme.
:::

Hãy đọc định luật như một câu: *tốc độ bằng tốc độ cao nhất nhân với phần số túi đang đầy.* Mọi chuyện còn lại chỉ là khi nào nó đúng. Ba điều kiện đứng ngay trong định lí, và @sec:when-the-law-fails lần lượt phá từng cái.

::: definition def:mmk-michaelis-constant (Hằng số Michaelis) {lean="none: một định nghĩa"}
**Hằng số Michaelis** $K_\mathrm{M}$ của một enzyme đối với một cơ chất là nồng độ cơ chất mà ở đó tốc độ bằng một nửa tốc độ cao nhất. Đơn vị của nó là đơn vị của nồng độ, ở đây là mmol/L.
:::

Hãy thử định nghĩa trên định luật: với $[\mathrm{S}] = K_\mathrm{M}$, phân số là $K_\mathrm{M}/(2K_\mathrm{M})$, tức một phần hai. Vậy $K_\mathrm{M}$ là một vạch trên trục của *cơ chất*. Nó không cho biết enzyme nhanh đến đâu, và nó không thay đổi khi bạn lấy nhiều enzyme hơn. (Phần lớn sách tiếng Anh viết $v$ và $V_\mathrm{max}$ cho $r$ và $r_\mathrm{max}$ của ta. Định luật vẫn là một.)

::: figure fig:mmk-curve {fig=b1-08-field-saturation-curve width=0.97}
Định luật không có đơn vị: tốc độ tính theo phần của tốc độ cao nhất, còn cơ chất tính theo số lần $K_\mathrm{M}$. Đường cong đến gần giới hạn của nó một cách chậm chạp. Ở chín lần $K_\mathrm{M}$, nó vẫn còn thấp hơn mười phần trăm.
:::

## Đọc định luật mà không cần máy tính {#sec:mmk-multiples}

Hãy đếm cơ chất theo số lần $K_\mathrm{M}$ và gọi số ấy là $x$. Khi đó phần đang đầy là $x/(1 + x)$, và với những số đơn giản thì bạn có nó ngay.

::: example ex:mmk-multiples (Bảy con số nên nhớ)
Ở 0,1; 0,5; 1; 2; 4; 9 và 99 lần $K_\mathrm{M}$, một enzyme đạt được phần nào của $r_\mathrm{max}$?

*Lời giải.* Với $x = 4$, phần ấy là $4/5$, tức 80 phần trăm. Cũng cách ấy:

| $[\mathrm{S}]/K_\mathrm{M}$ | 0,1 | 0,5 | 1 | 2 | 4 | 9 | 99 |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- |
| Phần của $r_\mathrm{max}$, phần trăm | 9 | 33 | 50 | 67 | 80 | 90 | 99 |

*Kiểm tra.* Phần còn thiếu để đủ 100 phần trăm là $1/(1 + x)$: một phần năm ở 4, một phần mười ở 9, một phần trăm ở 99. Vậy cứ muốn thêm một chữ số 9 thì phải trả gấp mười lần cơ chất.
:::

::: example ex:mmk-factor-two (Câu hỏi ở đầu chương)
Cơ chất đi từ $\tfrac12K_\mathrm{M}$ đến $2K_\mathrm{M}$. Tốc độ tăng bao nhiêu lần?

*Lời giải.* Theo bảng, nó đi từ 33 đến 67 phần trăm, tức là *gấp đôi*. Bạn dùng cơ chất gấp bốn lần và được tốc độ gấp hai.

*Kiểm tra.* Nếu lúc đầu mọi túi đều trống, hệ số sẽ là 4. Nếu mọi túi đều đầy, nó sẽ là 1. Câu trả lời phải nằm giữa hai số ấy, và đúng là như vậy.
:::

Nếu bạn đã chọn 2, hãy so lí do của bạn với lí do này. Nếu bạn chọn 4, bạn đã nghĩ đến một giọt nước có các túi gần như trống, và ở đó thì 4 là đúng. Bạn chọn 1,3 ư? Đó là hệ số khi đi từ $2K_\mathrm{M}$ đến $8K_\mathrm{M}$.

## Hai đường thẳng {#sec:mmk-two-lines}

Một đường cong thì khó nhớ. Hai đường thẳng thì dễ (@fig:mmk-two-ends).

*Ở xa phía dưới* $K_\mathrm{M}$, bạn có thể bỏ $[\mathrm{S}]$ trong tổng ở mẫu số. Khi đó
$$ r \approx \frac{r_\mathrm{max}}{K_\mathrm{M}}\,[\mathrm{S}]. $$ {#eq:mmk-low-end}
Gấp đôi cơ chất thì gấp đôi tốc độ. Gần như mọi túi đều trống, nên cái giới hạn tốc độ là *việc gặp nhau*.

*Ở xa phía trên* $K_\mathrm{M}$, bạn có thể bỏ $K_\mathrm{M}$. Khi đó $r \approx r_\mathrm{max}$, một đường nằm ngang. Gần như mọi túi đều đầy, và cái giới hạn tốc độ là *việc làm trong túi*.

::: figure fig:mmk-two-ends {fig=b1-08-straight-start-flat-end width=0.97}
Đường cong nằm giữa hai đường thẳng của nó. Đoạn đầu thẳng và đoạn cuối nằm ngang cắt nhau đúng phía trên $K_\mathrm{M}$, và ở đó đường cong lên được nửa chiều cao.
:::

Có một cách nhìn khác nữa. Hãy theo một enzyme duy nhất và ghi lại nó chờ bao lâu, làm bao lâu. Trong @fig:mmk-one-enzyme, lượt nào cũng dài như nhau, dù có bao nhiêu cơ chất. Thêm cơ chất chỉ làm việc chờ ngắn lại. Khi hầu như không còn phải chờ nữa thì thêm cơ chất cũng hầu như chẳng được gì.

::: figure fig:mmk-one-enzyme {fig=b1-08-slide-the-substrate width=0.97 interactive=slide-the-substrate}
Một enzyme trong cùng một khoảng thời gian, ở ba lượng cơ chất (tính với các thời gian trung bình, cho một cơ chất không bao giờ đi ra nguyên vẹn). Các khối sẫm là các lượt làm việc. Chúng dài bằng nhau hết, chỉ có khoảng hở giữa chúng ngắn lại.
:::

::: figure fig:mmk-check-read {fig=b1-08-check-read-multiple width=0.95}
Cho câu kiểm tra dưới đây. Một enzyme với đường cong tự đặt ra.
:::

::: check chk:why-more-stops-helping
1. Đọc $r_\mathrm{max}$ và $K_\mathrm{M}$ từ @fig:mmk-check-read. Theo bạn, tốc độ là bao nhiêu ở 6 mmol/L?
2. Một enzyme làm việc ở 75 phần trăm tốc độ cao nhất của nó. Cơ chất bằng mấy lần $K_\mathrm{M}$? Muốn có 95 phần trăm thì cơ chất phải ở đâu?
3. Bạn lấy nhiều enzyme gấp ba lần. Điều gì xảy ra với $r_\mathrm{max}$, với $K_\mathrm{M}$, và với thời gian của một lượt?
4. Có người nói: "Có nhiều cơ chất hơn thì enzyme làm việc chăm hơn." Hãy nói lại cho đúng, trong một câu.
:::
