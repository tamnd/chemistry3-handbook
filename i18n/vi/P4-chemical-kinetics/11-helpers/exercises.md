---
title: Bài tập
source: content/P4-chemical-kinetics/11-helpers/exercises.md
source_hash: 460ab553
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Những con số không có nguồn là tự đặt ra. Bài nào ở nhiệt độ khác 25 °C thì có nói rõ.

## Những bước đầu tiên

::: exercise exr:hel-share {level=1 kind=computation}
Một phản ứng tự nó có $k_0 = \qty{2.0e-6}{s^{-1}}$, và với một chất giúp việc thì có $k_\mathrm{c} = \qty{0.40}{L/(mol.s)}$. Phần nào đi theo lối mới khi có $\qty{5.0e-6}{mol/L}$ chất giúp việc, và phần nào khi có $\qty{1.0e-4}{mol/L}$? Hai chu kì bán huỷ là bao nhiêu?
:::

::: exercise exr:hel-order-in-the-metal {level=1 kind=context views=true}
Trong một bình, bạn nhìn thấy mười ion của một kim loại. Hai ion là $\ce{M^{3+}}$ và tám ion là $\ce{M^{2+}}$. Trong vòng tròn, $\ce{M^{3+}}$ lấy một electron của X, còn $\ce{M^{2+}}$ cho Y một electron.

- *Các hạt:* phần lớn thời gian, một ion chờ chất nào?
- *Kí hiệu:* bậc theo X, theo Y và theo kim loại là bao nhiêu?
- *Bạn thấy gì:* có người thêm rất nhiều X. Bây giờ mười ion trông thế nào, và phản ứng có nhanh hơn nhiều không?
:::

::: exercise exr:hel-filled-places {level=1 kind=computation}
Một chất khí bám lên một kim loại với $K$ = 0,020 mỗi kPa. Phần nào của các chỗ đã đầy ở 5, 50 và 500 kPa? Ở áp suất nào thì 80 phần trăm đã đầy? Ở áp suất nào thì bậc theo chất khí bằng một nửa?
:::

::: exercise exr:hel-same-end {level=1 kind=computation views=true}
Trong $\ce{A <=> B}$, chiều thuận có 0,010 mỗi giây, và $K$ = 4. Một chất giúp việc làm chiều thuận nhanh gấp hai mươi lần.

- *Kí hiệu:* hai hằng số của chiều nghịch là bao nhiêu, khi không có và khi có chất giúp việc?
- *Bạn thấy gì:* lúc đầu chỉ có A. Mất bao lâu để đi được nửa đường đến điểm cuối, khi không có và khi có chất giúp việc? Điểm cuối ở đâu?
- *Các hạt:* lúc đầu chỉ có B, và bạn nhìn thấy mười phân tử. Khi có chất giúp việc, đến cuối có bao nhiêu phân tử là A?
:::

## Hai ý cùng một lúc

::: exercise exr:hel-longest-life {level=2 kind=context}
Một chất thuốc Z tự đặt ra bị phân huỷ trong nước. Nó có $k_0 = \qty{1.0e-7}{s^{-1}}$, $k_\mathrm{H} = \qty{2.0e-3}{L/(mol.s)}$ và $k_\mathrm{OH} = \qty{20}{L/(mol.s)}$. Đường cong của nó ở trong @fig:hel-problem-longest-life. Lấy $K_\mathrm{w} = 1{,}0 \times 10^{-14}$.

- *(a)* Ở pH nào thì nó giữ được lâu nhất? Ở đó $k'$ bằng bao nhiêu?
- *(b)* Mất bao lâu thì hết 10 phần trăm, ở pH này và ở pH 8?
- *(c)* Một nhà máy thêm dung dịch đệm cho pH này và in một ngày hạn dùng lên chai. Có người có kết quả câu (b) của bạn, để chai trong ô tô nóng, và nói "Tôi tính được nó còn tốt đến bao giờ". Hãy nêu hai điều mà phép tính ấy không biết.

(Với một thứ thuốc thật, chỉ có hạn dùng trên bao bì là có giá trị, và không phép tính nào của bạn kéo dài nó ra được.)
:::

::: figure fig:hel-problem-longest-life {fig=p4-11-problem-aspirin-and-ph width=0.8}
Hằng số tốc độ của chất Z tự đặt ra theo pH. Ba đường mảnh là ba lối của nó.
:::

::: exercise exr:hel-two-constants {level=2 kind=data}
Sáu tốc độ của một enzyme, tính bằng µmol/(L s), ở sáu lượng S, tính bằng mmol/L:

| S | 2,0 | 5,0 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| $r_0$ | 1,72 | 3,31 | 5,05 | 6,60 | 8,35 | 9,10 |

Hãy tìm $r_\mathrm{max}$ và $K_\mathrm{M}$ bằng một cái thước kẻ và đồ thị $[\mathrm{S}]/r_0$ theo $[\mathrm{S}]$. Sau đó hãy nói bạn sẽ đo lại *hai* điểm nào nếu có thời gian cho hai lần chạy nữa, và vì sao.
:::

::: exercise exr:hel-does-it-close {level=2 kind=derivation}
Phản ứng mong muốn là $\ce{X + Y -> X^+ + Y^-}$. Ba người đề nghị ba vòng tròn với một kim loại. Vòng nào khép kín? Những vòng còn lại sai ở đâu?

<!-- chb:allow Q003 the problem asks the reader to find the fault in the charge -->
- *(a)* $\ce{M^{2+} + X -> M^{+} + X^+}$, rồi $\ce{M^{+} + Y -> M^{3+} + Y^-}$.
- *(b)* $\ce{M^{3+} + X -> M^{2+} + X^+}$, rồi $\ce{M^{2+} + Y -> M^{3+} + Y^-}$.
- *(c)* $\ce{M^{3+} + X -> M^{2+} + X^+}$, rồi $\ce{M^{2+} + X -> M^{+} + X^+}$, rồi $\ce{M^{+} + 2Y -> M^{3+} + 2Y^-}$.

Với *(c)*, hãy viết thời gian của một vòng, với các hằng số $k_1$, $k_2$ và $k_3$. Cho giai đoạn cuối có tốc độ $k_3[\mathrm{M^+}][\mathrm{Y}]$. Một vòng dùng hết bao nhiêu X?
:::

::: exercise exr:hel-order-one-half {level=2 kind=derivation}
Một chất khí $\ce{A2}$ tách ra trên một kim loại, và mỗi nguyên tử chiếm một chỗ. Nó đáp xuống *hai* chỗ trống, và nó rời đi khi *hai* nguyên tử gặp nhau. Bản cân đối là $k_\mathrm{on}\,p\,(1-\theta)^2 = k_\mathrm{off}\,\theta^2$. Hãy tìm $\theta$. Ở áp suất thấp, bậc theo $\ce{A2}$ là bao nhiêu nếu tốc độ tỉ lệ với số nguyên tử, $r = k\theta$? Và nếu cần hai nguyên tử, $r = k\theta^2$?
:::

::: exercise exr:hel-too-much {level=2 kind=computation}
Hai người khách chung nhau một bề mặt như trong @eq:hel-two-on-one, với $b$ = 1. Hãy tính $ab/(1+a+b)^2$ với $a$ = 0,5; 1; 2; 5; 10; 20 và 50, rồi vẽ đường cong. Một nhà máy chạy ở $a$ = 20. Tốc độ thay đổi mấy lần nếu có người giảm A đi một nửa? Và nếu có người làm $b$ lớn gấp ba rồi tìm $a$ tốt nhất cho nó?
:::

::: exercise exr:hel-how-much-enzyme {level=2 kind=estimation}
Bạn có một dung dịch chứa 0,10 mol/L S, và trong mười phút phải hết 99 phần trăm của nó. Enzyme có $K_\mathrm{M}$ = 0,010 mol/L và $k_\mathrm{cat}$ = 1000 mỗi giây, và khối lượng mol của nó là 50 000 g/mol. Bạn cần bao nhiêu miligam cho một lít? Hãy đoán trước: một gam, một miligam, hay một micrôgam? Phần nào của mười phút dành cho 90 phần trăm đầu tiên?
:::

::: exercise exr:hel-which-is-dead {level=2 kind=context}
Trên giấy: bốn cốc nhận cùng một lượng peroxide và "cùng một" enzyme. Cốc A sủi bọt rồi dừng, và peroxide mới làm nó sủi bọt trở lại. Cốc B sủi bọt rồi dừng, và peroxide mới không làm được gì. Cốc C không sủi bọt lần nào. Cốc D sủi bọt chậm, và nó nhanh gấp bốn lần khi bạn thêm nước vào. Điều gì có thể đã xảy ra trong mỗi cốc? Với cốc nào bạn có hai câu chuyện, và phép thử nào phân xử được?
:::

## Cho một buổi tối dài

::: exercise exr:hel-product-in-the-pocket {level=3 kind=derivation}
Sản phẩm P cũng thích cái túi. Nó ngồi trong đó và không làm gì: $\ce{E + P <=> EP}$ với hằng số $K_\mathrm{P} = [\mathrm{E}][\mathrm{P}]/[\mathrm{EP}]$.

- *(a)* Hãy suy ra tốc độ. Bây giờ enzyme trống, bận hoặc bị chắn.
- *(b)* Lúc đầu bạn có $[\mathrm{S}]_0$ và không có sản phẩm. Hãy lấy trường hợp đặc biệt $K_\mathrm{P} = K_\mathrm{M}$. Hãy chỉ ra rằng *cả lần chạy* trông giống bậc một, dù $[\mathrm{S}]_0$ là bao nhiêu.
- *(c)* Hằng số đo được $k'$ là gì? Bạn tăng $[\mathrm{S}]_0$ gấp đôi. $k'$ làm gì? Hãy so với một phản ứng bậc một thật sự.
:::

::: exercise exr:hel-noise {level=3 kind=data}
Một enzyme có $r_\mathrm{max}$ = 10 và $K_\mathrm{M}$ = 5. Bạn đo ở S = 1, 2, 5, 10 và 20. Nếu không có sai lệch nào thì các tốc độ là 1,67; 2,86; 5,00; 6,67 và 8,00. Bây giờ số đọc đầu tiên ra 1,50 còn mọi số khác đều đúng. Hãy lấy cả hai hằng số từ $1/r$ theo $1/[\mathrm{S}]$ và từ $[\mathrm{S}]/r$ theo $[\mathrm{S}]$, bằng đường thẳng bình phương tối thiểu hoặc bằng một cái thước kẻ cẩn thận. Cách nào bị hại nhiều hơn, và vì sao? Rồi cho số đọc *cuối cùng* là 7,83 thay cho 8,00, còn số đầu tiên thì đúng. Hãy đoán trước xem cách nào bị hại.
:::

::: exercise exr:hel-two-barriers {level=3 kind=computation}
Lối cũ có $A = 1{,}0 \times 10^{13}$ mỗi giây và 100 kJ/mol. Lối mới, với lượng chất giúp việc bạn dùng, có $\qty{1.0e4}{s^{-1}}$ và 50 kJ/mol.

- *(a)* Ở nhiệt độ nào thì hai lối gánh bằng nhau?
- *(b)* Phần nào đi theo lối mới ở 0, 20, 40, 60 và 100 °C?
- *(c)* Có người đo độ dốc của $\ln k'$ theo $1/T$ từ 0 đến 10 °C và từ 90 đến 100 °C. Mỗi lần ra năng lượng hoạt hoá khoảng bao nhiêu?
- *(d)* "Chất xúc tác là để cho những lò phản ứng nóng." Bạn nói gì?
:::

::: exercise exr:hel-general-acid {level=3 kind=derivation}
Một dung dịch đệm có acid HA và base $\ce{A-}$ của nó với lượng bằng nhau. Bây giờ chính acid HA cũng giúp được, với $k_\mathrm{HA}$, bên cạnh nước, $\ce{H+}$ và $\ce{OH-}$.

- *(a)* Hãy viết $k'$ thành tổng của bốn lối.
- *(b)* Bạn giữ nguyên pH và thay đổi lượng đệm, $c = [\mathrm{HA}] + [\ce{A-}]$. Bạn được gì khi vẽ $k'$ theo $c$? Độ dốc và chỗ bắt đầu là gì?
- *(c)* Bạn đo được 3,0; 4,0 và 6,0 (tính bằng $10^{-5}$ mỗi giây) ở $c$ = 0,05; 0,10 và 0,20 mol/L. Hãy tìm $k_\mathrm{HA}$ và tốc độ khi không có đệm. Có người chỉ đo ở 0,20 mol/L và công bố "tốc độ ở pH này". Con số ấy sai bao nhiêu?
- *(d)* Bạn làm thế nào để biết chất giúp là HA hay $\ce{A-}$?
:::

::: exercise exr:hel-next-with-yeast {level=3 kind=context}
Bạn đã làm @lab:hel-yeast-and-peroxide trên giấy, và đường cong của bạn cong đi. Có bốn câu chuyện khớp với nó: enzyme đã đầy; peroxide đậm làm chết enzyme; peroxide vào tế bào quá chậm; bọt giữ khí lại. Bạn được làm thêm ba lần chạy, với cùng cái chai ấy, cùng những giới hạn ấy và cùng khung an toàn ấy. Hãy lập kế hoạch. Với mỗi lần chạy, hãy viết xem từng câu chuyện trong bốn câu chuyện nói điều gì sẽ xảy ra. Câu chuyện nào vẫn chưa được thử?
:::
