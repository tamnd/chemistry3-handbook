---
title: Bài tập
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/exercises.md
source_hash: bdc9f1ef
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Các chất không có tên là tự nghĩ ra. Không bài nào đòi một ngọn đèn, một chất màu hay một muối. Lấy 25 °C, $RT\ln 10$ = 5,708 kJ/mol và $F$ = 96,485 kJ/(mol V).

## Những bước đầu tiên

::: exercise exr:nap-five-units {level=1 kind=computation}
**Năm đơn vị.** Một acid có p$K_\mathrm{a}$ = 8,0 trong tối và 3,0 trong ánh sáng.

1. Nó mạnh lên bao nhiêu lần, và đó là bao nhiêu năng lượng cho một mol?
2. Ở pH 5 trong tối, phần nào đã mất proton? Trong ánh sáng, phần nào sẽ mất nó, nếu có đủ thời gian?
:::

::: exercise exr:nap-missing-corner {level=1 kind=data views=true}
**Thiếu cạnh nào?** @fig:nap-problem-corners cho thấy hai hình vuông, và mỗi hình thiếu một con số.

1. Hình vuông A nói về một proton, tính bằng kJ/mol. Hãy tìm cạnh còn thiếu. p$K_\mathrm{a}$ và p$K_\mathrm{a}^*$ là bao nhiêu?
2. Hình vuông B nói về một electron, tính bằng vôn. Hãy tìm thế còn thiếu.
3. Trong hình vuông nào, ánh sáng đi lên ở bên trái và ở bên phải với hai năng lượng khác nhau, và vì sao ở hình kia thì không?
:::

::: figure fig:nap-problem-corners {fig=p9-08-problem-missing-corners width=1}
Cho @exr:nap-missing-corner. Các con số là tự nghĩ ra.
:::

::: exercise exr:nap-dye-in-volts {level=1 kind=computation}
**Một chất màu với 2,5 eV.** Một chất màu có $E_{00}$ = 2,50 eV cho mỗi phân tử, $E^\circ(\ce{M+}/\ce{M})$ = +1,40 V và $E^\circ(\ce{M}/\ce{M-})$ = −1,00 V, trên thang của điện cực hydrogen.

1. Hai thế của chất màu kích thích là bao nhiêu?
2. Bước sóng nào ứng với 2,50 eV?
3. Nước có pH 7 nhận electron ở −0,41 V. Về năng lượng, chất màu kích thích có cho được một electron không? Chất màu tối có cho được không?
:::

::: exercise exr:nap-partner-before {level=1 kind=context}
**Đến dự tiệc quá muộn.** Một sinh viên chiếu sáng dung dịch của một chất màu có thời gian sống 5 ns, tắt đèn, rồi một giây sau rót đối tác vào. Không gì phản ứng. Cô ấy nói: "Năng lượng đúng rồi mà."

1. Một giây là bao nhiêu thời gian sống?
2. Trong cốc phải có gì, và vào lúc nào, để phản ứng có cơ hội xảy ra?
3. Vì sao cũng sinh viên ấy không gặp vấn đề này với một acid và một base?
:::

## Hai ý cùng một lúc

::: exercise exr:nap-two-wavelengths {level=2 kind=computation}
**Từ hai màu.** Một acid nhận ánh sáng ở 380 nm và phát sáng ở 430 nm. Base của nó nhận ánh sáng ở 430 nm và phát sáng ở 490 nm. Trong tối, p$K_\mathrm{a}$ là 8,5.

1. Không tính gì, hãy nói acid có mạnh lên trong ánh sáng không.
2. Tính p$K_\mathrm{a}^*$ từ các trung bình.
3. Tính lại chỉ với sự hấp thụ, rồi chỉ với sự phát sáng. Hai kết quả cách nhau bao xa? Điều này cho bạn biết gì về độ không đảm bảo của kết quả?
:::

::: exercise exr:nap-three-fates {level=2 kind=derivation}
**Đếm các số phận.** Một acid kích thích có thể phát sáng ($k_\mathrm{f}$), mất năng lượng thành nhiệt ($k_\mathrm{nr}$) hoặc mất proton ($k_\mathrm{PT}$). Hãy nhìn @fig:nap-clock.

1. Viết ba phần. Chứng tỏ rằng tổng của chúng là 1.
2. Gọi hiệu suất phát sáng của nó là $\Phi_0$ trong một chất lỏng không nhận proton, và là $\Phi$ trong nước. Chứng tỏ rằng $\Phi_0/\Phi = 1 + k_\mathrm{PT}\,\tau_0$, nếu không gì khác thay đổi.
3. Một acid với $\tau_0$ = 5,0 ns có $\Phi_0$ = 0,50 và $\Phi$ = 0,05. $k_\mathrm{PT}$ lớn bao nhiêu? Vậy là bạn vừa đo tốc độ của một proton bằng hai độ sáng và một thời gian sống.
:::

::: exercise exr:nap-two-dyes {level=2 kind=data views=true}
**Hai chất màu và hai đối tác.** Trong @fig:nap-problem-dyes, bạn thấy hai chất màu kích thích, S và T, với thời gian sống của chúng, và hai đối tác. Các đối tác gặp một chất màu với $7{,}4 \times 10^{9}$ L/(mol s), và một cú nhảy xuống dốc thì xảy ra ngay trong lần gặp đầu tiên.

1. Về năng lượng, chất màu nào cho được electron cho đối tác nào?
2. Đối tác P có nồng độ 1,0 mmol/L. Phần nào của S và phần nào của T gặp được nó kịp lúc?
3. S sẽ cần bao nhiêu P để làm được bằng T với 1,0 mmol/L?
4. Bạn lấy chất màu nào cho P và chất nào cho R? Hãy nói bằng một câu mỗi chất giỏi việc gì.
:::

::: figure fig:nap-problem-dyes {fig=p9-08-problem-two-dyes-one-partner width=1}
Cho @exr:nap-two-dyes. Các con số là tự nghĩ ra.
:::

::: exercise exr:nap-lost-on-the-way-back {level=2 kind=data}
**Còn gì để giữ lại.** Ion ruthenium kích thích cho một đối tác một electron. Lấy +1,29 V cho (Ru³⁺/Ru²⁺) và −0,81 V cho (Ru³⁺/Ru²⁺\*), như trong @fig:nap-way-back. Ba đối tác có −0,69; −0,52 và −0,20 V. Đối tác cuối là tự nghĩ ra.

1. Với mỗi đối tác, hãy tính số vôn mà cú nhảy đi tiêu, và số vôn còn lại trong chất lỏng sau đó.
2. Phần còn lại ấy là bao nhiêu phần trăm của 2,10 V?
3. Đối tác nào giữ lại được nhiều nhất? Vì sao một nhà hoá học vẫn có thể chọn một đối tác khác? Hãy nhìn @fig:nap-reach.
:::

::: exercise exr:nap-water-touched {level=2 kind=estimation}
**Bao nhiêu phân tử nước?** Một acid kích thích sống 10 ns trong nước.

1. Hãy ước lượng xem nó gặp bao nhiêu phân tử nước mới trong thời gian ấy. Nước có 55 mol/L, và @eq:cro-limit cho $7{,}4 \times 10^{9}$ L/(mol s).
2. Pyranine gặp bao nhiêu phân tử nước trong 90 ps của nó?
3. Một acid mất proton sau trung bình 10 ns. Phần nào của các cuộc gặp dẫn đến việc mất proton? Điều này nói gì về phân tử nước nhận proton?
:::

::: exercise exr:nap-check-a-sentence {level=2 kind=context}
**"Trong ánh sáng, phân tử này trở thành một cục pin."** Bạn đọc câu này trong một tạp chí, nói về một chất màu như ion ruthenium.

1. Điều gì trong câu ấy là đúng? Hãy nêu hai cực và điện áp.
2. Điều gì sai? Hãy nghĩ về thời gian, và về thứ nối hai cực với nhau.
3. Hãy viết một câu dài tương đương mà đúng.
:::

## Mỗi bài một buổi tối

::: exercise exr:nap-one-light-two-volts {level=3 kind=derivation}
**Một ánh sáng, hai thế.** Phân tử tối có $E^\circ(\ce{M+}/\ce{M}) = a$ và $E^\circ(\ce{M}/\ce{M-}) = b$. Ánh sáng cho vay $L = E_{00}/F$.

1. Chứng tỏ rằng ánh sáng dời hai thế đi những đoạn bằng nhau và theo hai hướng ngược nhau.
2. Hai phân tử kích thích gặp nhau, và một phân tử cho phân tử kia một electron: $\ce{2 M}^* \to \ce{M+} + \ce{M-}$. Chứng tỏ rằng cú nhảy là $2L - (a - b)$.
3. $L$ phải lớn bao nhiêu để cú nhảy này xuống dốc?
4. Hãy thử điều kiện ấy với ion ruthenium. Vì sao trong ánh sáng yếu phản ứng này hầu như không đáng kể, dù nó đi xuống dốc?
:::

::: exercise exr:nap-jump-of-ph {level=3 kind=estimation}
**Một cú nhảy pH.** Một xentimét khối nước có pH 7. Một ánh chớp kích thích một acid quang trong đó, sao cho $1{,}0 \times 10^{-5}$ mol/L proton được giải phóng.

1. pH của nước nhảy đến bao nhiêu?
2. Ánh sáng có 400 nm, và mỗi photon cho một proton. Ánh chớp đem đến bao nhiêu năng lượng? Nếu tất cả trở thành nhiệt, nước ấm lên bao nhiêu?
3. Một proton và base của nó tìm thấy nhau với khoảng $1 \times 10^{11}$ L/(mol s). Hãy ước lượng cú nhảy ấy kéo dài bao lâu.
4. Có người hỏi vì sao không đơn giản nhỏ một giọt acid vào nước. Bạn trả lời thế nào?
:::

::: exercise exr:nap-glow-in-two-steps {level=3 kind=data}
**Sự phát sáng theo hai bậc.** @fig:nap-problem-steps cho thấy phần của base trong sự phát sáng của một acid tự nghĩ ra, theo pH. Ánh sáng đến với acid và base như nhau. Nếu không mất proton, acid kích thích sống 6,0 ns, và base kích thích cũng vậy.

1. Đọc độ cao của đoạn phẳng. $k_\mathrm{PT}\,\tau_0$ lớn bao nhiêu, và $k_\mathrm{PT}$ lớn bao nhiêu?
2. Đọc p$K_\mathrm{a}$ từ bậc trên. Vì sao đó là hằng số của acid *tối*?
3. Ở pH thấp nhất, các proton của nước quay về với base kích thích với $k_\mathrm{b}[\ce{H3O+}]$, và $k_\mathrm{PT}/k_\mathrm{b} = K_\mathrm{a}^*$. Chứng tỏ rằng phần của base ở bậc dưới là $K/(1 + K + K \cdot 10^{\mathrm{p}K_\mathrm{a}^* - \mathrm{pH}})$ với $K = k_\mathrm{PT}\,\tau_0$.
4. Điểm giữa của bậc dưới nằm ở đâu? Hãy tìm p$K_\mathrm{a}^*$ từ đó. Nó không phải là chính điểm giữa.
:::

::: figure fig:nap-problem-steps {fig=p9-08-problem-glow-in-two-steps width=1}
Cho @exr:nap-glow-in-two-steps. Các con số là tự nghĩ ra.
:::

::: exercise exr:nap-leaf {level=3 kind=context}
**Vì sao chiếc lá giữ chúng xa nhau.** Trong một chiếc lá, một phân tử chlorophyll kích thích cho một đối tác một electron, đối tác này lại cho đối tác sau, và cứ thế, cho đến khi electron đã ở xa vài nanômét. Mỗi bước tốn một ít trong số vôn mà ánh sáng đã cho vay.

1. Nếu không có cái chuỗi ấy mà chỉ có một đối tác giữ electron tại chỗ thì điều gì sẽ xảy ra?
2. Chuỗi ấy tiêu năng lượng ở mỗi bước. Vì sao nó vẫn đáng giá?
3. Một nhà hoá học muốn bắt chước điều này bằng ion ruthenium và một đối tác. Hãy đề nghị hai cách khác nhau để electron không về nhà, và nói mỗi cách tốn gì.
:::

::: exercise exr:nap-star-and-speed {level=3 kind=data}
**Mạnh hơn thì nhanh hơn?** Ba acid quang mất proton cho nước. Các con số lấy từ hai bài tổng quan và một bài báo [@hurley2021; @sulzner2025; @kaiser2021].

| Acid quang | p$K_\mathrm{a}^*$ | $k_\mathrm{PT}$, s⁻¹ |
| --- | --- | --- |
| pyranine | 0,4 | 1,1 × 10¹⁰ |
| B, một chất họ hàng của pyranine | −3,9 | 3 × 10¹¹ |
| HMCH, một họ khác | −5,5 | 9,1 × 10¹¹ |

1. Vẽ $\log_{10}k_\mathrm{PT}$ theo p$K_\mathrm{a}^*$. Hằng số tốc độ thay đổi bao nhiêu cho một đơn vị?
2. Một chất họ hàng mới của pyranine có p$K_\mathrm{a}^*$ = −2,0. Hãy ước lượng hằng số tốc độ và thời gian của nó.
3. Cả ba ở trong một chất lỏng mà ở đó một sự mất khác rút ngắn $\tau_0$ xuống còn 0,10 ns. Những phần nào mất proton?
4. Bạn có dùng đường thẳng của mình cho một acid với p$K_\mathrm{a}^*$ = −9 không? Và cho 2-naphthol với 2,8? Hãy nêu một lí do cho mỗi trường hợp.
:::
