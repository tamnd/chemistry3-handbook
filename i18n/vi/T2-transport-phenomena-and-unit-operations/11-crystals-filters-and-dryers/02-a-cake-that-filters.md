---
title: Bánh lọc mới là cái lọc
source: content/T2-transport-phenomena-and-unit-operations/11-crystals-filters-and-dryers/02-a-cake-that-filters.md
source_hash: d77f0943
translator: agent:vi-2026-12
reviewed_by: ""
---

Tinh thể lơ lửng trong si-rô, và si-rô phải đi. Bạn đổ hỗn hợp lên một tấm vải và hút từ phía dưới. Giây đầu tiên, nó chảy như mưa. Sau một phút, nó chảy như vòi nước. Sau một giờ, nó nhỏ giọt. Tấm vải không hề thay đổi. Vậy cái gì đã thay đổi?

## Tấm vải chỉ mở đầu {#sec:scd-cloth-begins}

Hãy nhìn tấm vải từ bên cạnh (@fig:scd-cake-grows). Lúc đầu chỉ có tấm vải. Rồi các hạt nằm lên nó, và những hạt khác nằm lên các hạt này. Giọt nào đến sau cũng phải đi qua tất cả những hạt đến trước. Vì thế, cái lọc không còn là tấm vải nữa. Cái lọc là cả đống hạt.

::: figure fig:scd-cake-grows {fig=t2-11-cake-grows width=1}
Ba thời điểm của một lần lọc, nhìn từ bên cạnh. Tấm vải vẫn như cũ. Lớp hạt trên đó dày thêm theo từng lít đã chảy qua, và dòng chảy nhỏ dần.
:::

::: definition def:scd-filter-cake (Bánh lọc) {lean="none: một định nghĩa"}
**Bánh lọc** là lớp chất rắn mà cái lọc đã giữ lại. Chỉ sau vài giây đầu, chính nó làm việc lọc. Trở lực của nó tăng theo khối lượng chất rắn nằm trên mỗi mét vuông.
:::

Vì thế, một tấm vải có lỗ rộng hơn các hạt vẫn giữ được hạt. Những hạt đầu tiên bắc cầu qua các lỗ, và chất lỏng đục trong chốc lát. Rồi nó chảy ra trong. F2 có đúng chuyện này với giấy lọc (@sec:cry-suction).

## Phép cân bằng của một bánh lọc {#sec:scd-cake-law}

Bây giờ hãy đặt con số vào. Độ chênh áp suất $\Delta p$ đẩy một chất lỏng có độ nhớt $\eta$ qua diện tích $A$. Có hai trở lực đứng nối tiếp nhau, tấm vải và bánh lọc. Ở Chương 3, các trở lực của một bức tường cộng lại, và ở đây cũng thế.

Gọi $V$ là thể tích chất lỏng trong đã chảy qua cho đến lúc này. Đó là *dịch lọc* (@def:cry-filtrate). Mỗi mét khối dịch lọc đã để lại trên vải khối lượng chất rắn $c_\mathrm{s}$. Vậy trên mỗi mét vuông có khối lượng $c_\mathrm{s}V/A$. Ta viết tốc độ của chất lỏng là
$$ \frac{1}{A}\frac{\mathrm dV}{\mathrm dt} = \frac{\Delta p}{\eta\left(r_\mathrm{c}\,c_\mathrm{s}V/A + R_\mathrm{cl}\right)} . $$ {#eq:scd-cake-rate}

Ở đây $r_\mathrm{c}$ là *trở lực riêng của bánh lọc*, tính bằng mét trên kilôgam. $R_\mathrm{cl}$ là trở lực của tấm vải. Dòng này là một mô hình, với một con số phải đo cho mỗi chất rắn. Nó nói rằng bánh lọc là một tầng hạt, chất lỏng chia đều khắp tầng, và dòng chảy trong đó chậm.

$r_\mathrm{c}$ lớn bao nhiêu? Năm 2019, một nhóm ở Anh lọc hai thứ bột khoáng có cỡ hạt gần như nhau. Họ tìm được $5{,}9\times10^{10}$ m/kg cho calcium carbonate và $7{,}4\times10^{11}$ m/kg cho bột talc [@mahdi2019]. Hơn nhau mười hai lần. Hạt talc dẹt như vảy cá, và chúng nằm chồng lên nhau như lá rụng. Vì thế không ai tính $r_\mathrm{c}$ từ cỡ hạt. Người ta đo nó.

::: theorem thm:scd-filtration (Thời gian của một bánh lọc) {lean="none: một tích phân của một hàm bậc nhất"}
Với độ chênh áp suất không đổi và $r_\mathrm{c}$ không đổi, thể tích dịch lọc $V$ cần thời gian
$$ t = \frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p}\left(\frac{V}{A}\right)^2 + \frac{\eta\,R_\mathrm{cl}}{\Delta p}\,\frac{V}{A} . $$ {#eq:scd-filtration}
Khi bánh lọc cản mạnh hơn tấm vải rất nhiều thì thể tích gấp đôi cần thời gian gấp bốn.
:::

::: proof
Lật ngược @eq:scd-cake-rate để nó cho thời gian của một thể tích nhỏ:
$$ \mathrm dt = \frac{\eta}{\Delta p}\left(r_\mathrm{c}\,c_\mathrm{s}\frac{V}{A} + R_\mathrm{cl}\right)\frac{\mathrm dV}{A} . $$
Biểu thức trong ngoặc tăng đều theo $V$. Vậy hãy lấy trung bình của giá trị lúc đầu và giá trị lúc cuối. Phần thứ nhất trong ngoặc có trung bình là $\tfrac12 r_\mathrm{c}c_\mathrm{s}V/A$, còn phần thứ hai giữ nguyên. Nhân với $V/A$.
:::

Bạn đã gặp bình phương này rồi, ở đồng hồ khuếch tán. Lí do ở đây cũng thế, và nói được trong một câu: cái gì đến trước thì đứng chắn lối những cái đến sau.

::: example ex:scd-press (Một việc, bốn cỡ)
*Câu hỏi.* Một huyền phù cho 20 kg chất rắn ứng với mỗi mét khối dịch lọc. Bộ lọc có 1 m², độ chênh áp suất là 1 bar, chất lỏng là nước, và bánh lọc có $r_\mathrm{c} = 10^{11}$ m/kg. Tấm vải có $R_\mathrm{cl} = 10^{10}$ 1/m. Lọc 0,1; 0,2; 0,4 và 0,8 m³ mất bao lâu? Các con số là số tròn của chúng tôi.

*Hai hằng số.*
$$ \frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p} = \frac{\qty{1.0e-3}{Pa.s}\times\qty{1.0e11}{m/kg}\times\qty{20}{kg/m^3}}{2\times\qty{1.0e5}{Pa}} = \qty{1.0e4}{s/m^2} , $$
$$ \frac{\eta\,R_\mathrm{cl}}{\Delta p} = \qty{100}{s/m} . $$

*Các thời gian.* Với 0,1 m³ là $100 + 10 = 110$ s, tức 1,8 phút. Những thời gian kia tính y như thế: 7 phút, 27 phút và 108 phút.

*Trở lực nào?* Ở việc thứ nhất, tấm vải chiếm 10 trong 110 giây. Ở việc cuối, nó chiếm 80 trong 6480 giây. Tấm vải ra khỏi cuộc chơi rất sớm.

*Nhìn lại.* Chất lỏng gấp tám cần thời gian gấp 59. Ai tính trước là "gấp tám" thì sẽ đứng đó một tiếng rưỡi mà ngạc nhiên.
:::

::: figure fig:scd-time-goes-with-the-square {fig=t2-11-time-goes-with-the-square width=1}
Thể tích theo thời gian trong @ex:scd-press. Đường cong oằn xuống như một người chạy đã mệt. Đường nét gạch là điều mà phút đầu tiên hứa hẹn.
:::

## Hai hằng số từ một đường thẳng {#sec:scd-two-constants}

Với một huyền phù thật, bạn tìm $r_\mathrm{c}$ và $R_\mathrm{cl}$ bằng cách nào? Bạn lọc một ít, rồi ghi thể tích và thời gian. Sau đó bạn chia @eq:scd-filtration cho $V$:
$$ \frac tV = \underbrace{\frac{\eta\,r_\mathrm{c}\,c_\mathrm{s}}{2\,\Delta p\,A^2}}_{\text{độ dốc}}\,V + \underbrace{\frac{\eta\,R_\mathrm{cl}}{\Delta p\,A}}_{\text{độ cao tại số không}} . $$ {#eq:scd-line}
Hãy vẽ $t/V$ theo $V$. Nếu mô hình đúng, bạn được một đường thẳng. Độ dốc của nó là phần của bánh lọc, và độ cao của nó tại số không là phần của tấm vải.

::: figure fig:scd-line-of-two-constants {fig=t2-11-line-of-two-constants width=1}
Bốn số đọc bịa ra của một bộ lọc nhỏ, và đường thẳng đi qua chúng. Tấm vải nằm ở chỗ đường thẳng gặp trục đứng.
:::

::: example ex:scd-two-constants (Bộ lọc nhỏ nói thay cho bộ lọc lớn)
*Câu hỏi.* Một bộ lọc 100 cm² chạy với 0,5 bar. Huyền phù cho 20 kg chất rắn ứng với mỗi mét khối dịch lọc. Các số đọc là bịa ra:

| $V$, tính bằng L | 0,5 | 1,0 | 1,5 | 2,0 |
| --- | ---: | ---: | ---: | ---: |
| $t$, tính bằng s | 71 | 239 | 512 | 878 |
| $t/V$, tính bằng s/L | 142 | 239 | 341 | 439 |

*Đường thẳng.* Qua 1,5 L, giá trị của $t/V$ tăng 297 s/L. Vậy độ dốc là 198 s/L², và tại $V = 0$, đường thẳng ở mức 43 s/L.

*Bánh lọc.* Tính theo đơn vị SI, độ dốc là $\qty{1.98e8}{s/m^6}$. Giải ra $r_\mathrm{c}$:
$$ r_\mathrm{c} = \frac{2\,\Delta p\,A^2\times\text{độ dốc}}{\eta\,c_\mathrm{s}} = \frac{2\times\qty{5.0e4}{Pa}\times(\qty{0.010}{m^2})^2\times\qty{1.98e8}{s/m^6}}{\qty{1.0e-3}{Pa.s}\times\qty{20}{kg/m^3}} = \qty{9.9e10}{m/kg} . $$

*Tấm vải.* Cũng như thế, $R_\mathrm{cl} = \qty{4.3e4}{s/m^3}\times\Delta p\,A/\eta = \qty{2.2e10}{1/m}$.

*Nhìn lại.* Bánh lọc trong @ex:scd-press có $10^{11}$ m/kg, vậy đây là một bánh lọc bình thường. Con số của tấm vải thì yếu hơn. Nó phụ thuộc vào số đọc đầu tiên, mà trong những giây đầu thì không ai đọc đồng hồ cho chuẩn được.
:::

## Thêm áp suất, và vì sao nó làm ta thất vọng {#sec:scd-pressure}

Đẩy mạnh gấp đôi thì chất lỏng chảy nhanh gấp đôi. @eq:scd-cake-rate nói thế, và với những hạt tròn và cứng thì điều ấy gần đúng. Nhưng hạt mềm hoặc dẹt thì nhường. Chúng trượt lại gần nhau, lối đi giữa chúng hẹp lại, và $r_\mathrm{c}$ tăng theo áp suất.

::: figure fig:scd-cake-that-packs {fig=t2-11-cake-that-packs width=1}
Tốc độ của một bánh lọc theo áp suất, cả hai so với lúc ở 20 kPa. Tính từ hai quy luật đo được của trở lực [@mahdi2019]. Đường nét gạch là một bánh lọc không nhường chút nào.
:::

Với hai thứ bột của mình, nhóm ở Anh đã khớp $r_\mathrm{c} \propto \Delta p^{\,n}$ và được $n = 0{,}19$ cho calcium carbonate, $n = 0{,}47$ cho talc [@mahdi2019]. Đây là một công thức thực nghiệm, dùng được từ khoảng 10 đến 70 kPa. Khi ấy tốc độ tỉ lệ với $\Delta p^{\,1-n}$. Áp suất gấp đôi làm tốc độ tăng $2^{0{,}81} = 1{,}75$ lần với chất thứ nhất, và chỉ $2^{0{,}53} = 1{,}44$ lần với chất thứ hai. Nếu $n = 1$ thì thêm áp suất chẳng được gì cả.

Vì thế, câu hỏi hay hơn không phải là "đẩy mạnh hơn bằng cách nào?". Câu ấy là "giữ cho bánh lọc mỏng bằng cách nào?".

::: figure fig:scd-plate-press-and-drum {fig=t2-11-plate-press-and-drum width=1}
Mô hình hai cái máy, có một người đứng cạnh. Máy ép chia một việc cho nhiều bánh lọc mỏng. Thùng lọc quay chậm, và một lưỡi dao lấy bánh lọc đi trước khi nó dày lên.
:::

*Máy ép nhiều tấm* treo nhiều tấm vải cạnh nhau (@fig:scd-plate-press-and-drum). Mỗi tấm nhận một phần nhỏ của công việc. Với diện tích gấp mười, thể tích trên mỗi mét vuông nhỏ đi mười lần, và thời gian ngắn đi một trăm lần. *Thùng lọc quay* đi theo ngả khác. Nó quay qua huyền phù, hút một bánh lọc mỏng lên lớp vải của mình, và cạo bánh ấy đi ở cuối mỗi vòng.

## Cái thùng quay {#sec:scd-spin}

Còn một cách đẩy nữa. Một cái thùng có lỗ ở thành quay thật nhanh, và huyền phù bị văng vào thành thùng.

::: figure fig:scd-spin-instead-of-press {fig=t2-11-spin-instead-of-press width=0.9}
Một cái giỏ quay, nhìn từ trên. Thành giỏ bắt các tinh thể đi vòng tròn. Chất lỏng tìm ra các lỗ và bay đi theo đường thẳng.
:::

Muốn giữ một vật trên vòng tròn của nó, thành thùng phải đẩy vật ấy vào phía trong, với $\omega^2 r$ cho mỗi kilôgam. Ở đây $\omega$ là góc quay trong mỗi giây, và $r$ là bán kính. Lồng của một máy giặt quay 1200 vòng mỗi phút có $\omega = 126$ 1/s. Với $r = 0{,}24$ m, ta được 3800 m/s², gấp 390 lần trọng lượng. Trong lồng ấy, mỗi giọt nước trên vải nặng bằng 390 giọt.

Đây chính là cái thùng đã chấm dứt bốn mươi ngày của những cái nón đường. Trong nón, si-rô chảy ra nhờ trọng lượng của chính nó. Trong thùng quay, chính si-rô ấy bị kéo mạnh gấp vài trăm lần, qua một bánh lọc chỉ dày bằng một bàn tay. Nhà máy đường lấy ra được những tinh thể chỉ còn khoảng 1 phần trăm nước [@epasugarcane1997].

Nhưng hãy nhìn chỗ nước cuối cùng. Khi các lối rộng giữa những hạt đã cạn, vẫn còn một ít chất lỏng ở các góc, nơi hạt chạm hạt. Không áp suất nào đẩy được nó nữa, vì không khí cứ ùa qua những lối đã trống. Ở đây, cánh cửa thứ nhất khép lại.

::: figure fig:scd-check-half-cake {fig=t2-11-check-half-cake width=0.9}
Cho câu 2. Một bánh lọc dày hay hai bánh lọc mỏng: thanh nào là thời gian?
:::

::: check chk:a-cake-that-filters
1. Một bộ lọc cho 10 L trong 5 phút, và tấm vải hầu như không đáng kể. 30 L mất bao lâu?
2. Cũng huyền phù ấy được chia cho *hai* bộ lọc cùng cỡ đặt cạnh nhau, mỗi bên một nửa. Thanh nào trong @fig:scd-check-half-cake cho biết thời gian?
3. Đường $t/V$ theo $V$ nằm ngang. Nó nói gì với bạn về bánh lọc?
4. Trong những giây đầu, trở lực nào đặt ra tốc độ, và lúc cuối thì trở lực nào?
:::
