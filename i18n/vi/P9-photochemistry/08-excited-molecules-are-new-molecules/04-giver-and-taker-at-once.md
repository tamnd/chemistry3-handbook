---
title: Vừa cho vừa nhận
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/04-giver-and-taker-at-once.md
source_hash: fc66a492
translator: agent:vi-2026-12
reviewed_by: ""
---

Proton là một thứ mà một phân tử có thể cho đi. Electron là một thứ khác. Nếu ánh sáng làm ra một acid mới, nó có làm ra một bên cho electron mới không? Có, và nó làm ra cả một bên nhận mới. Cả hai cùng một lúc, trong cùng một phân tử.

Nghe như một điều mâu thuẫn. Một chất dễ cho electron, như natri, thì không dễ nhận electron. Làm sao một phân tử có thể giỏi lên ở cả hai việc?

## Một chỗ ở trên cao, một chỗ ở dưới thấp {#sec:nap-boxes}

Hãy nhìn các mức của electron. Trong tối, mọi mức thấp đều đầy, mỗi mức có hai electron. Mức đầy cao nhất giữ chặt các electron của nó. Mức trống thấp nhất nằm ở rất cao, và một electron từ bên ngoài sẽ phải leo lên đó.

Rồi một photon nâng một electron từ mức đầy cao nhất lên mức trống thấp nhất. Có hai điều đã thay đổi.

- Có một electron *ở trên cao*. Nó bị giữ lỏng, và nó rời đi dễ hơn mọi electron của phân tử tối.
- Có một chỗ trống *ở dưới thấp*. Một electron từ bên ngoài có thể rơi vào đó, và đó là một chỗ tốt hơn nhiều so với mức trống ở trên cao của phân tử tối.

::: figure fig:nap-boxes {fig=p9-08-boxes-that-changed width=1}
Hai mức đáng kể, trước và sau photon. Phân tử tối ở bên trái khó cho và khó nhận. Phân tử kích thích ở bên phải cho từ trên cao và nhận ở dưới thấp.
:::

Vậy không có mâu thuẫn nào. Phân tử cho từ một chỗ và nhận ở một chỗ khác. Nó giống như một ngôi nhà mà người ta đã khuân một hòn đá từ tầng hầm lên mái. Hòn đá trên mái dễ rơi, và cái hố dưới tầng hầm dễ được lấp.

::: definition def:nap-excited-redox (Tính oxi hoá khử của trạng thái kích thích) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tính oxi hoá khử của trạng thái kích thích** là việc một phân tử kích thích M\* cho hoặc nhận một electron. Cặp (M⁺/M\*) ứng với việc cho, và cặp (M\*/M⁻) ứng với việc nhận. Mỗi cặp có thế điện cực chuẩn riêng.
:::

Hãy nhớ cách viết một cặp: trước hết là bên có ít electron hơn, rồi đến bên có nhiều hơn (@sec:nad-who-takes). Trong (M⁺/M\*), phân tử kích thích đứng thứ hai, nên nó là bên cho. Trong (M\*/M⁻), nó đứng thứ nhất, nên nó là bên nhận.

## Một món vay tính bằng vôn {#sec:nap-loan}

Không ai có thể nhúng một điện cực vào một dung dịch M\* rồi chờ cho kim đứng yên. Nhưng bạn lại có thể đi vòng quanh một hình vuông. Lần này các cạnh nằm ngang không phải là proton mà là electron.

::: derivation der:nap-potentials (Hai thế từ một năng lượng của ánh sáng) {lean="none: một tổng các bước quanh một chu trình, và một phép chia cho hằng số Faraday"}
**Ta muốn gì.** $E^\circ(\ce{M+}/\ce{M}^*)$ và $E^\circ(\ce{M}^*/\ce{M-})$, từ các thế của phân tử tối và từ $E_{00}$.

**Bước 1. Con đường của bên cho.** Nhận một electron: $\ce{M+} + \ce{e-} \to \ce{M}$ có $\Delta G^\circ = -F E^\circ(\ce{M+}/\ce{M})$ (@eq:ele-gibbs, với $z = 1$). Rồi nâng M lên bằng ánh sáng, việc này tốn $E_{00}$. Tổng là $\ce{M+} + \ce{e-} \to \ce{M}^*$, và nó có
$$ \Delta G^\circ = -F E^\circ(\ce{M+}/\ce{M}) + E_{00} . $$
Chia cho $-F$:
$$ E^\circ(\ce{M+}/\ce{M}^*) = E^\circ(\ce{M+}/\ce{M}) - \frac{E_{00}}{F} . $$ {#eq:nap-giver}

**Bước 2. Con đường của bên nhận.** Đi xuống trước: $\ce{M}^* \to \ce{M}$ giải phóng $E_{00}$. Rồi nhận một electron: $\ce{M} + \ce{e-} \to \ce{M-}$ có $-F E^\circ(\ce{M}/\ce{M-})$. Tổng là $\ce{M}^* + \ce{e-} \to \ce{M-}$, và
$$ E^\circ(\ce{M}^*/\ce{M-}) = E^\circ(\ce{M}/\ce{M-}) + \frac{E_{00}}{F} . $$ {#eq:nap-taker}

**Điều chúng ta đã coi là hiển nhiên.** Như trước, $E_{00}$ thay cho một năng lượng tự do. Và ta chưa nói gì về công cần để đưa hai đối tác có điện tích lại gần nhau hay tách chúng ra. Với các ion trong nước, đó là một số hạng nhỏ; với các ion trong một chất lỏng kém phân cực thì không nhỏ.

**Kiểm tra.** Không có ánh sáng thì $E_{00}$ bằng 0, và các thế là của phân tử tối. Có ánh sáng thì thế của bên cho đi xuống trên thang, nghĩa là "cho dễ hơn", còn thế của bên nhận đi lên, nghĩa là "nhận dễ hơn".
:::

Hai phương trình mang cùng một con số, một lần với dấu trừ và một lần với dấu cộng. *Một photon cho cả hai phía vay số vôn của mình cùng một lúc.* Nhưng đó là một món vay chứ không phải một món quà, và chỉ dùng được một lần: khi electron đã rời đi từ trên cao, phân tử là M⁺ và không còn là M\*.

::: example ex:nap-loan (Ánh sáng đỏ cam đáng giá bao nhiêu)
*Câu hỏi.* Một phân tử kích thích phát sáng ở 620 nm. Ánh sáng của nó cho vay bao nhiêu vôn? Một chất màu tối mà ta tự nghĩ ra có $E^\circ(\ce{M+}/\ce{M})$ = +1,10 V và $E^\circ(\ce{M}/\ce{M-})$ = −1,20 V. Các thế của dạng kích thích là bao nhiêu?

*Đoán trước đã.* Ánh sáng nhìn thấy nằm giữa 1,8 và 3,1 eV. Với màu đỏ cam, nó phải gần 2.

*Tính.* Một mol photon ở 620 nm mang $119\,627/620$ = 192,9 kJ. Chia cho $F$ = 96,485 kJ/(mol V), bạn được 2,00 V. Khi ấy
$$ E^\circ(\ce{M+}/\ce{M}^*) = \qty{1.10}{} - \qty{2.00}{} = -\qty{0.90}{}\ \mathrm{V}, \qquad E^\circ(\ce{M}^*/\ce{M-}) = -\qty{1.20}{} + \qty{2.00}{} = +\qty{0.80}{}\ \mathrm{V} . $$

*Nhìn lại.* Trong tối, chất màu này là một thứ tẻ nhạt. Nó chỉ cho một electron khi đối tác dương hơn +1,10 V, và chỉ nhận một electron từ đối tác âm hơn −1,20 V. Trong ánh sáng, nó cho còn giỏi hơn kẽm, có thế −0,76 V, và nó nhận giỏi bằng ion bạc, có +0,80 V.
:::

::: figure fig:nap-better {fig=p9-08-better-giver-better-taker width=1}
Các thế của chất màu tự nghĩ ra trong @ex:nap-loan trên cùng một thang, trong tối và khi bị kích thích. Các thế âm hơn đứng ở trên, như các nhà hoá học của ánh sáng thích vẽ, vì trong hình vẽ như thế electron rơi xuống dưới.
:::

## Electron có nhảy được không? {#sec:nap-can-it-jump}

Bạn có một cái thang với phân tử kích thích trên đó. Bây giờ hãy đặt một đối tác bên cạnh, gọi nó là Q, và dùng quy tắc bạn đã biết với pin (@eq:ele-right-minus-left): lấy thế của nửa phản ứng *nhận* electron, rồi trừ đi thế của nửa phản ứng *cho* nó.

- M\* cho Q: $E^\circ(\ce{Q}/\ce{Q-}) - E^\circ(\ce{M+}/\ce{M}^*)$.
- M\* nhận từ Q: $E^\circ(\ce{M}^*/\ce{M-}) - E^\circ(\ce{Q+}/\ce{Q})$.

Nếu kết quả dương, cú nhảy đi xuống dốc, và về năng lượng thì electron nhảy được. Nếu kết quả âm, cú nhảy đi lên dốc. Mỗi bước 0,059 V lên dốc làm hằng số cân bằng nhỏ đi mười lần (@eq:ele-log-k).

::: figure fig:nap-who {fig=p9-08-who-can-give-to-whom width=1 interactive=who-can-give-to-whom}
Thang thế của chất màu tự nghĩ ra với hai đối tác. Trên trang web, bạn thay đổi năng lượng của ánh sáng và thế của các đối tác, rồi đọc xem ai cho được electron cho ai.
:::

Ba điều phải đến cùng nhau trước khi một electron nhảy.

1. *Năng lượng.* Cú nhảy đi xuống dốc, như bạn vừa tính.
2. *Tiếp xúc.* Electron không bơi qua chất lỏng. Các đối tác phải đến gần như chạm nhau, để các đám mây của chúng gặp nhau.
3. *Thời gian.* Chúng phải gặp nhau trước khi ánh sáng mất đi.

Điều thứ hai và điều thứ ba là hai câu hỏi ta đã gặp với proton. Ở mục sau, bạn sẽ thấy cả ba điều cùng làm việc trong một bộ số đo.

::: check chk:nap-can-it-jump
Trong @fig:nap-check-jump, bạn thấy thang thế của một chất màu kích thích và ba đối tác.

1. Chất màu kích thích cho được electron cho những đối tác nào?
2. Nó nhận được electron từ đối tác nào?
3. Chất màu tối có làm được việc nào trong số đó không?
:::

::: figure fig:nap-check-jump {fig=p9-08-check-can-it-jump width=1}
Cho @chk:nap-can-it-jump. Các con số là tự nghĩ ra.
:::
