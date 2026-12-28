---
title: Cái trần
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/03-the-ceiling.md
source_hash: dc7fc350
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 400 °C sự lớn lên của polystyrene ngừng lại. Nhưng "ngừng" chưa phải là hình ảnh đúng. Đầu đang sống vẫn nhận monomer, rất nhiều trong mỗi giây. Nó lại mất chúng đi cũng nhanh như thế.

::: figure fig:cei-growth-against-reversal {fig=m1-08-growth-against-reversal width=1 interactive=growth-against-reversal}
Một đầu đang sống và hai dòng của nó. Các đơn vị đi vào từ đám monomer xung quanh, và các đơn vị đi ra. Bề rộng của mũi tên cho thấy dòng nào mạnh hơn ở ba nhiệt độ. Tính cho $-70$ kJ/mol, $-104$ J/(mol K) và chất lỏng nguyên chất.
:::

## Đi tới và đi lui {#sec:cei-forward-and-back}

::: derivation der:cei-balance (Monomer cân bằng với một đầu đang sống) {lean="none: hai tốc độ được đặt bằng nhau"}
Một mạch đang sống có $n$ đơn vị nhận một monomer hoặc mất một monomer:
$$ \mathrm{M}_n^{\bullet} + \mathrm{M} \rightleftharpoons \mathrm{M}_{n+1}^{\bullet}. $$
Bước đi tới có hằng số tốc độ $k_\mathrm{p}$ và cần một monomer. Vậy trong mỗi giây một mạch nhận $k_\mathrm{p}[\mathrm{M}]$ đơn vị. Bước đi lui có hằng số $k_\mathrm{dp}$ và không cần gì ngoài chính cái mạch. Trong mỗi giây một mạch mất $k_\mathrm{dp}$ đơn vị. Mạch giữ nguyên độ dài khi hai bên bằng nhau:
$$ k_\mathrm{p}\,[\mathrm{M}]_\mathrm{eq} = k_\mathrm{dp}, \qquad [\mathrm{M}]_\mathrm{eq} = \frac{k_\mathrm{dp}}{k_\mathrm{p}}. $$ {#eq:cei-balance}
Độ dài $n$ không có trong kết quả này, và số mạch cũng không. Chỉ có monomer là đáng kể.

Bây giờ vẫn thế cân bằng ấy, nhưng tính bằng năng lượng. Sự lớn lên ở nồng độ $[\mathrm{M}]$ có $\Delta G = \Delta H - T\Delta S_{[\mathrm{M}]}$, với entropy của @eq:cei-entropy-and-room. Khi cân bằng thì $\Delta G$ bằng không, và vì thế
$$ \ln\frac{[\mathrm{M}]_\mathrm{eq}}{c_\mathrm{pure}} = \frac{\Delta H}{RT} - \frac{\Delta S}{R}. $$ {#eq:cei-monomer-left}
Hai con đường dẫn đến cùng một nồng độ: một đường đếm số lần xảy ra trong một giây, còn đường kia cân nhiệt với sự tự do.
:::

Hãy nghĩ đến nước trong một cái lọ kín. Lúc nào cũng có một ít nước nằm trong không khí phía trên, và ít hay nhiều là do nhiệt độ chứ không phải do lượng nước. Monomer ở quanh một mạch đang sống cũng giống hơi nước ấy. Lúc nào cũng còn lại một ít. Khi ấm lên thì còn lại nhiều hơn.

::: example ex:cei-styrene-left (Còn lại bao nhiêu styrene?)
Các mạch polystyrene đang sống nằm cân bằng với monomer của chúng. Có bao nhiêu monomer tự do ở 25, 100, 200, 300 và 395 °C?

Ở 100 °C, tức 373,15 K, @eq:cei-monomer-left cho
$$ \ln\frac{[\mathrm{M}]_\mathrm{eq}}{c_\mathrm{pure}} = \frac{-70000}{\qty{8.314}{} \times \qty{373.15}{}} + \frac{104}{\qty{8.314}{}} = -\qty{22.56}{} + \qty{12.51}{} = -\qty{10.05}{}, $$
và $\mathrm{e}^{-10{,}05} = 4{,}3 \times 10^{-5}$. Nhân với 8,7 mol/L thì được nồng độ.

| Nhiệt độ, °C | phần của chất lỏng nguyên chất | mol/L |
| --- | --- | --- |
| 25 | $1{,}5 \times 10^{-7}$ | $1{,}3 \times 10^{-6}$ |
| 100 | $4{,}3 \times 10^{-5}$ | $3{,}7 \times 10^{-4}$ |
| 200 | 0,0051 | 0,044 |
| 300 | 0,11 | 0,98 |
| 395 | 0,91 | 7,9 |

Từ hàng đầu đến hàng cuối, lượng monomer tự do tăng gần bảy luỹ thừa của mười.
:::

::: figure fig:cei-monomer-left {fig=m1-08-monomer-left width=1}
Lượng monomer còn lại khi cân bằng với các mạch đang sống, với các con số của styrene. Thang bên trái đi theo từng bước gấp mười. Tính từ @eq:cei-monomer-left.
:::

## Mỗi nồng độ một nhiệt độ {#sec:cei-one-temperature}

Hãy đọc @fig:cei-monomer-left từ phía bên cạnh. Bạn có một dung dịch với 1 mol/L monomer. Đường cong lên đến độ cao ấy ở khoảng 300 °C. Dưới nhiệt độ này, 1 mol/L là nhiều hơn mức mà thế cân bằng cho phép, nên các mạch lớn lên cho đến khi đủ monomer bị dùng hết. Trên nhiệt độ này, 1 mol/L là ít hơn mức mà thế cân bằng đòi hỏi. Khi ấy không mạch dài nào lớn lên được, và mọi mạch đang sống đều mở ra.

::: definition def:cei-ceiling-temperature (Nhiệt độ trần) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nhiệt độ trần** $T_\mathrm{c}$ của một monomer ở nồng độ $[\mathrm{M}]$ là nhiệt độ mà ở đó sự lớn lên của một mạch dài và quá trình ngược lại cân bằng nhau. Trên nhiệt độ ấy, monomer này ở nồng độ này không tạo thành mạch dài.
:::

::: law law:cei-dainton-ivin (Nhiệt độ trần) {evidence=lab:cei-line-for-styrene lean="none: thế cân bằng của phần suy ra, giải theo nhiệt độ"}
Với $\Delta H$ và $\Delta S$ của sự lớn lên từ chất lỏng nguyên chất có nồng độ $c_\mathrm{pure}$,
$$ T_\mathrm{c} = \frac{\Delta H}{\Delta S + R\,\ln([\mathrm{M}]/c_\mathrm{pure})}. $$ {#eq:cei-ceiling}
Với chất lỏng nguyên chất thì logarit bằng không, và $T_\mathrm{c} = \Delta H/\Delta S$. Nếu entropy được cho ứng với 1 mol/L thì 1 mol/L đứng vào chỗ của $c_\mathrm{pure}$.
:::

Cái tên có trước lời giải thích. Trong những năm 1930, nhiều người thử nối sulfur dioxide (lưu huỳnh đioxit) với các olefin, tức các alkene (anken). Snow và Frey thấy rằng việc này chỉ được khi lạnh, và nó dừng ngay khi đến một nhiệt độ nhất định. Họ gọi đó là nhiệt độ trần, và họ nghĩ rằng lỗi là ở một chất nào đó làm dừng các mạch. Trong nhóm của Frederick Dainton ở Cambridge, cùng bức tường ấy hiện ra, dù các mạch được khởi đầu bằng gì, nhưng nó dời chỗ theo nồng độ của monomer. Tại một cuộc họp, Dainton đề xuất rằng sự lớn lên cũng có thể chạy ngược lại, và viết ra tốc độ. Năm 1948, ông và học trò của mình là Kenneth Ivin công bố định luật này [@lohmann2024]. (Chúng tôi đọc câu chuyện này trong một bài tổng quan, không phải trong các bài báo cũ.)

::: example ex:cei-ceiling-moves (Trần hạ xuống trong dung môi)
Sự lớn lên của polystyrene dừng ở nhiệt độ nào, trong chất lỏng nguyên chất và ở 1; 0,1 và 0,01 mol/L?

Với chất lỏng nguyên chất, $T_\mathrm{c} = 70000/104 = 673$ K, tức 400 °C. Với 1 mol/L thì ta đã tìm được entropy, $-122{,}0$ J/(mol K). Vậy $T_\mathrm{c} = 70000/122{,}0 = 574$ K, tức 301 °C. Cứ thêm một hệ số mười nữa thì lại lấy đi $8{,}314 \times 2{,}303 = 19{,}1$ J/(mol K).

| Nồng độ, mol/L | entropy, J/(mol K) | trần, °C |
| --- | --- | --- |
| 8,7 (nguyên chất) | −104,0 | 400 |
| 1 | −122,0 | 301 |
| 0,1 | −141,1 | 223 |
| 0,01 | −160,3 | 164 |

Đây là câu trả lời cho câu hỏi ở đầu chương. Dung môi không tham gia vào việc gì cả, vậy mà trần hạ xuống.
:::

::: figure fig:cei-against-concentration {fig=m1-08-ceiling-against-concentration width=1}
Nhiệt độ trần với các con số của styrene, theo nồng độ của monomer. Mỗi bước trên thang dưới là một hệ số mười. Dưới đường này các mạch lớn lên được, trên đường này chúng mở ra. Tính từ @eq:cei-ceiling.
:::

Vậy một nhiệt độ trần không kèm nồng độ thì chỉ là một nửa con số. Cũng bài tổng quan ấy trích một câu thẳng thắn của Ivin: "không bao giờ nên nói về $T_\mathrm{c}$ của một polymer: điều đó không có nghĩa nhiệt động lực học" [@lohmann2024]. Trần thuộc về một monomer, ở một nồng độ nói rõ, trong một dung môi nói rõ và dưới một áp suất nói rõ. Trong sách này, "trần của styrene" mà không kèm gì thêm thì có nghĩa là của chất lỏng nguyên chất.

## Một đường thẳng {#sec:cei-a-straight-line}

@eq:cei-monomer-left có dạng của một đường thẳng. Hãy đặt $1/T$ lên trục ngang và $\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$ lên trục đứng. Độ dốc là $\Delta H/R$, và đường ấy gặp trục đứng ở $-\Delta S/R$. Bạn đã thấy một đường như thế cho các hằng số cân bằng (@der:far-van-t-hoff, Chương 5).

::: figure fig:cei-line {fig=m1-08-dainton-ivin-line width=1}
Logarit của lượng monomer còn lại theo $1/T$, với các con số của styrene. Khi lạnh đi, tức sang bên phải, nó hạ xuống. Ở chỗ nó bằng không, chất lỏng nguyên chất ở đúng trần của mình. Tính từ @eq:cei-monomer-left.
:::

Đó là cách tìm hai con số khi không có nhiệt lượng kế. Giữ các mạch đang sống ở năm nhiệt độ, mỗi lần đo lượng monomer tự do, rồi vẽ đường thẳng.

::: figure fig:cei-heat-until {fig=m1-08-heat-until-it-lets-go width=1 interactive=heat-until-it-lets-go}
Mười đơn vị và một đầu đang sống trong chất lỏng nguyên chất ở năm nhiệt độ, với các con số của styrene. Các quả cầu rỗng là monomer tự do. Số lượng ở 300, 350 và 395 °C theo đúng thế cân bằng, còn ở 25 °C và ở 200 °C thì trong mười đơn vị không có đơn vị nào tự do. Kết quả tính. Hình vẽ quá nhỏ để cho một trung bình thật.
:::

## Khi các dấu đảo lại {#sec:cei-a-floor}

Có phải sự lớn lên lúc nào cũng có trần không? Chỉ khi nó toả nhiệt và tốn sự tự do. Đảo cả hai dấu thì bạn được một cái *sàn*: dưới nó không gì lớn lên, và trên nó các mạch hình thành.

Bạn đã gặp một cái sàn như thế. Lưu huỳnh lỏng thì loãng và vàng khi vừa nóng hơn nhiệt độ nóng chảy một chút. Nó gồm các vòng tám nguyên tử. Ở 159 °C nó hoá nâu và đặc quánh như mật ong lạnh, vì các vòng mở ra và nối thành những mạch dài (@mod:sul-ring-chain, Chương 10). Mở các vòng thì *tốn* nhiệt, 16,0 kJ cho một mol vòng. Và một mạch uốn được theo nhiều cách hơn một cái vòng chặt, nên ở đây entropy tăng, thêm 37,0 J/(mol K).

::: figure fig:cei-floor {fig=m1-08-a-floor-in-place-of-a-ceiling width=1}
Một cái trần và một cái sàn. Bên trái là các con số của styrene: $\Delta G$ âm khi lạnh. Bên phải là các con số của lưu huỳnh: $\Delta G$ âm khi nóng. Dưới đường số không, các mạch lớn lên. Tính từ hai cặp số.
:::

Các vòng không căng mà cũng không chen chúc có thể cư xử như vậy [@deng2023]. Chương 12 nói về các vòng mở ra.

::: check chk:the-ceiling
1. Hai hằng số tốc độ của @eq:cei-balance đếm gì, và vì sao chỉ một trong hai có monomer đứng cạnh?
2. Hãy đọc @fig:cei-check-read. Trong một dung dịch 0,1 mol/L của monomer này, các mạch bắt đầu mở ra ở nhiệt độ nào?
3. Một bài báo viết: "Nhiệt độ trần của polymer này là 90 °C." Hãy nêu hai điều còn thiếu hoặc sai.
4. Một phản ứng có $\Delta H > 0$ và $\Delta S < 0$: nó có trần, có sàn hay không có cái nào?
:::

::: figure fig:cei-check-read {fig=m1-08-check-read-the-ceiling width=0.85}
Cho câu 2 của phần tự kiểm tra. Một monomer do chúng tôi đặt ra: nồng độ tự do của nó khi cân bằng với các mạch đang sống. Tính từ một nhiệt và một entropy cũng do chúng tôi đặt ra.
:::
