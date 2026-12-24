---
title: Giới hạn tốc độ
source: content/P4-chemical-kinetics/12-in-a-crowd/02-the-speed-limit.md
source_hash: a0c1168b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy lấy những bạn phản ứng tốt nhất có thể có. A và B phản ứng ngay ở lần chạm đầu tiên, lần nào cũng vậy. Khi ấy hoá học của chúng không còn quan trọng nữa. Câu hỏi duy nhất là chúng tìm thấy nhau nhanh đến đâu, và đó là câu hỏi cho chất lỏng.

::: definition def:cro-diffusion-limit (Giới hạn khuếch tán) {lean="none: một định nghĩa"}
*Giới hạn khuếch tán* $k_\mathrm{D}$ là hằng số tốc độ mà hai bạn phản ứng sẽ có nếu mỗi lần chạm đầu tiên đều là một phản ứng. Một phản ứng có hằng số gần với nó gọi là **phản ứng do khuếch tán quyết định**.
:::

Không phân tử khéo léo nào, không chất xúc tác và không enzyme nào vượt qua được giới hạn này, chừng nào bạn phản ứng của nó còn phải đến bằng khuếch tán. Vậy nó đáng để tính. $k_\mathrm{D}$ lớn bao nhiêu?

## Một dòng chảy vào quả cầu {#sec:cro-stream}

Marian Smoluchowski tìm ra lối đi trong những năm cuối đời, và ông không nghĩ đến các phân tử. Ông muốn biết các hạt vàng trong nước vón lại với nhau nhanh đến đâu. Phần tóm tắt bài báo của ông nêu ra hình ảnh ấy: quanh mỗi hạt có một quả cầu hút, và hễ một hạt khác lọt vào quả cầu này thì hai hạt ở với nhau mãi mãi [@smoluchowski1918].

Hãy làm như thế với một phân tử A. Hãy giữ nó đứng yên, và vẽ một quả cầu bán kính $d$ quanh tâm của nó. Khoảng cách $d$ là khoảng cách ở đó A và B chạm nhau, tính từ tâm đến tâm. B nào đến quả cầu thì biến mất ngay. Vậy ở quả cầu không có B, còn ở rất xa nồng độ của nó là $c$. Ở giữa là một con dốc, và xuôi theo dốc có một dòng chảy (@fig:cro-stream).

::: figure fig:cro-stream {fig=p4-12-stream-to-a-ball width=0.9}
Dòng chảy vào một quả cầu. Các hạt B đến từ mọi phía, và biến mất ở vòng trong cùng. Không có gì dồn lại giữa các vòng, nên trong mỗi giây phải có cùng một số hạt đi qua mỗi vòng. Các vòng trong nhỏ, nên ở đó dòng chảy dày đặc.
:::

Bây giờ đến ý duy nhất làm nên mọi chuyện. Sau một lúc ngắn, không còn gì thay đổi nữa. Khi ấy trong mỗi giây có *cùng một* số hạt đi qua mỗi vòng quanh A, vì chúng không thể dồn lại giữa hai vòng. Nhưng diện tích của vòng ở khoảng cách $r$ là $4\pi r^2$, và càng vào trong nó càng nhỏ. Vì vậy con dốc phải dốc hơn.

::: derivation der:cro-smoluchowski (Số lần chạm đầu tiên) {}
*Dòng 1. Cùng một dòng chảy qua mỗi quả cầu.* Gọi $J$ là số mol B đến trong mỗi giây. Qua quả cầu bán kính $r$, theo dòng cuối của @rem:cro-diffusion,
$$ J = 4\pi r^2 D\,\frac{\mathrm{d}c}{\mathrm{d}r}. $$ {#eq:cro-stream}
*Dòng 2. Đường cong nào có độ dốc này?* Độ dốc bằng $J/(4\pi D)$ nhân $1/r^2$. Đường cong có độ dốc $1/r^2$ là $-1/r$. Vậy $c(r) = \text{hằng số} - \dfrac{J}{4\pi D}\cdot\dfrac1r$.

*Dòng 3. Ở rất xa.* Ở đó $1/r$ bằng không và nồng độ là $c$. Vậy hằng số ấy là $c$.

*Dòng 4. Ở quả cầu.* Ở đó không còn gì, $c(d) = 0$. Vậy $c = \dfrac{J}{4\pi D d}$, và
$$ J = 4\pi D d\,c. $$
*Dòng 5. A cũng chuyển động.* Nhìn từ chỗ ngồi của A thì như thể B đi các bước của cả hai. Hai cuộc đi ngẫu nhiên cộng lại có bình phương trung bình bằng của cuộc thứ nhất cộng với của cuộc thứ hai. Vậy $D$ là tổng, $D = D_\mathrm{A} + D_\mathrm{B}$.

*Dòng 6. Từ một A đến một mol.* Một phân tử A nuốt $J$ trong mỗi giây. Trong một lít có $N_\mathrm{A}[\mathrm{A}]$ phân tử như thế. Tốc độ là $4\pi Dd\,N_\mathrm{A}[\mathrm{A}][\mathrm{B}]$, và những gì đứng trước hai ngoặc vuông là hằng số.
:::

::: law law:cro-smoluchowski (Giới hạn do khuếch tán) {lean="none: một định luật của tự nhiên; dòng chảy ổn định là một lí tưởng"}
Hai bạn phản ứng không mang điện, phản ứng ở mỗi lần chạm đầu tiên, tại khoảng cách $d$, có hằng số tốc độ
$$ k_\mathrm{D} = 4\pi D d\,N_\mathrm{A}, \qquad D = D_\mathrm{A} + D_\mathrm{B}. $$ {#eq:cro-smoluchowski}
:::

Hãy nhìn chữ $d$. Trong chất khí, hằng số tăng theo *diện tích* của đích, $\pi d^2$. Trong chất lỏng, nó tăng theo chính $d$. Vì sao? Một phân tử khí bay lướt qua thì đi mất. Một người đi giữa đám đông mà trượt khỏi đích thì cứ đi ngang gần đó hết lần này đến lần khác, và cuối cùng trúng một cái đích nhỏ gần như chắc chắn bằng trúng một cái đích lớn.

Các dòng 2 đến 4 còn cho bạn biết một điều nữa:
$$ c(r) = c\left(1 - \frac{d}{r}\right). $$ {#eq:cro-thin}
Gần một bạn phản ứng tốt, chất lỏng bị *vơi* đi (@fig:cro-thin). Ở gấp đôi khoảng chạm thì thiếu một nửa số B, và ở gấp mười khoảng ấy thì thiếu một phần mười. A dọn sạch vùng quanh mình, và chất lỏng lấp đầy lại quá chậm. Nhìn từ bên trong, một giới hạn tốc độ trông như thế.

::: figure fig:cro-thin {fig=p4-12-thin-near-the-ball width=0.85}
Nồng độ của B quanh một phân tử A bắt lấy mọi B ở lần chạm đầu tiên. Ở rất xa, nồng độ là $c$. Tính từ @eq:cro-thin.
:::

## Bảy tỉ {#sec:cro-seven}

Để có $k_\mathrm{D}$ bạn cần $D$, và không có bảng nào cho mọi cặp phân tử. Nhưng có một cách đoán tốt. Một quả cầu bán kính $a$ bị kéo qua chất lỏng thì chịu một lực bằng $6\pi\eta a$ nhân với tốc độ của nó. Đó là một định luật của Stokes, và $\eta$ là *độ nhớt*, tức độ sánh của một chất lỏng, theo nghĩa mật ong thì sánh và nước thì loãng. Với nó, Einstein tìm ra
$$ D = \frac{k_\mathrm{B}T}{6\pi\eta a}. $$ {#eq:cro-stokes-einstein}
Hơi ấm thì đẩy, còn chất lỏng thì níu lại. Hãy đặt điều này vào @eq:cro-smoluchowski cho hai quả cầu cùng kích thước, nên $d = 2a$. Khi ấy $D = 2k_\mathrm{B}T/(6\pi\eta a)$, và
$$ k_\mathrm{D} = 4\pi \cdot \frac{2k_\mathrm{B}T}{6\pi\eta a}\cdot 2a \cdot N_\mathrm{A} = \frac{8RT}{3\eta}. $$ {#eq:cro-limit}
Bạn có thấy điều gì xảy ra với $a$ không? *Nó biến mất.* Quả cầu lớn thì chậm, nhưng dễ trúng. Hai tác dụng bằng nhau và triệt tiêu nhau (@fig:cro-size). Vậy giới hạn không biết ai đang phản ứng. Nó chỉ biết nhiệt độ và độ nhớt.

::: figure fig:cro-size {fig=p4-12-size-cancels width=1}
Hai bạn nhỏ và hai bạn lớn. Hai bạn lớn đi với tốc độ bằng một nửa, và cái đích thì rộng gấp đôi. Tích vẫn thế.
:::

::: example ex:cro-limit-in-water (Giới hạn trong nước)
Nước ở 25 °C có độ nhớt $\qty{8.90e-4}{Pa.s}$ [@iapws2011]. Giới hạn là bao nhiêu?

*Lời giải.* Theo @eq:cro-limit, $k_\mathrm{D} = 8 \times 8{,}314 \times 298{,}15/(3 \times 8{,}90 \times 10^{-4}) = 7{,}4 \times 10^{6}\ \mathrm{m^3/(mol\,s)}$. Một mét khối có 1000 lít, nên
$$ k_\mathrm{D} = \qty{7.4e9}{L/(mol.s)}. $$

*Hãy đi lối kia.* Hai phân tử nhỏ, mỗi phân tử có $D$ = $\qty{1e-9}{m^2/s}$, chạm nhau ở 0,4 nm, có $k_\mathrm{D} = 4\pi \times 2 \times 10^{-9} \times 0{,}4 \times 10^{-9} \times 6{,}022 \times 10^{23} = 6{,}1 \times 10^{6}\ \mathrm{m^3/(mol\,s)}$, tức $6{,}1 \times 10^{9}$ L/(mol s). Hai lối lệch nhau một phần năm. Bạn không thể đòi hơn: ở đây, một định luật cho những quả cầu trong chất lỏng mịn được dùng cho những phân tử không lớn hơn các "hạt" của chất lỏng.
:::

@fig:cro-seven đặt cả lối đi lên một tấm thẻ. Hãy nhớ con số này là "bảy tỉ". Nó nhỏ hơn giới hạn trong chất khí 23 lần.

::: figure fig:cro-seven {fig=p4-12-seven-billion width=1}
Từ độ nhớt đến giới hạn trong ba dòng, kèm đơn vị.
:::

## Mật ong và hexane {#sec:cro-liquids}

Theo @eq:cro-limit, một chất lỏng sánh gấp mười lần thì có giới hạn bằng một phần mười. Bảng dưới đây có vài chất lỏng ở 25 °C, và @fig:cro-liquids đặt chúng trên một đường thẳng.

| Chất lỏng | $\eta$, mPa s | $k_\mathrm{D}$, L/(mol s) |
| ------------ | ------- | ----------- |
| hexane | 0,295 | $2{,}2 \times 10^{10}$ |
| methanol | 0,55 | $1{,}2 \times 10^{10}$ |
| nước | 0,890 | $7{,}4 \times 10^{9}$ |
| ethanol | 1,07 | $6{,}2 \times 10^{9}$ |
| dầu ô liu | 56 | $1{,}2 \times 10^{8}$ |
| glycerol | 1400 | $4{,}7 \times 10^{6}$ |

Các độ nhớt lấy từ một tập số liệu [@wikipediaviscosities2026], riêng của nước thì từ [@iapws2011]. Độ nhớt của dầu ô liu được đo ở 29 °C, nên ở 25 °C dầu còn sánh hơn một chút. Mọi giới hạn ở đây đều là tính ra, và không ai buộc phải tin chúng đến 10 phần trăm.

::: figure fig:cro-liquids {fig=p4-12-limit-against-viscosity width=1}
Giới hạn theo độ nhớt ở 25 °C. Trên cả hai trục, một nấc là mười lần, nên cứ một nấc sang phải thì đường thẳng xuống một nấc. Tính từ @eq:cro-limit.
:::

Nhiệt độ tác động hai lần. $T$ đứng trên vạch phân số, còn độ nhớt ở dưới vạch thì nhỏ đi khi nước ấm. Nước ở 10 °C có giới hạn $4{,}8 \times 10^{9}$, và nước ở 40 °C có $1{,}06 \times 10^{10}$ L/(mol s). Vậy qua *ba mươi* độ ấy, một phản ứng do khuếch tán quyết định chỉ nhanh lên khoảng hai lần. Nếu bạn vẽ các hằng số của nó theo $1/T$, bạn được một năng lượng hoạt hoá 19 đến 20 kJ/mol. Có thể giữa hai bạn phản ứng chẳng có ngọn đồi nào cả. Cái bạn đo được là ngọn đồi mà *nước* phải trèo để một phân tử lách qua được các láng giềng. Hãy nhớ điều này khi một bảng cho bạn thấy một $E_\mathrm{a}$ dưới 20.

Ở giới hạn, một phân tử sống bao lâu? Nếu B lấy thừa, nó sống $1/(k_\mathrm{D}[\mathrm{B}])$. Với 1 mol/L của B trong nước, đó là 0,13 nanôgiây. Với 1 mmol/L, đó là 0,13 *micrô*giây. Trong @fig:cro-calculator, bạn chọn chất lỏng, nhiệt độ và bạn phản ứng.

::: figure fig:cro-calculator {fig=p4-12-limit-calculator width=1 interactive=limit-calculator}
Ba cách đặt: nước ở 25 °C, nước ở 60 °C và dầu ô liu ở 25 °C, mỗi cách với 1 mmol/L bạn phản ứng. Các cột là giới hạn, và các số ở dưới là thời gian sống trung bình của A. Kết quả tính toán. Trong bản đọc trên máy, bạn tự chọn cách đặt.
:::

## Các phản ứng thật có đến gần nó không? {#sec:cro-real}

Có một bảng lớn gồm những hằng số đo được cho ba bạn phản ứng không bao giờ ngồi không: electron trong nước, nguyên tử hydrogen và gốc hydroxyl [@buxton1988]. Những tia nhanh tạo ra chúng trong nước, và người ta nhìn chúng biến mất. @fig:cro-real có mười hai phản ứng của chúng.

::: figure fig:cro-real {fig=p4-12-reactions-at-the-limit width=1}
Các hằng số đo được của gốc hydroxyl, nguyên tử hydrogen và electron trong nước, ở gần nhiệt độ phòng, và giới hạn từ @eq:cro-limit ở 25 °C là đường nét đứt. Một nấc trên trục là mười lần. Dữ liệu: [@buxton1988].
:::

Có ba điều nhìn thấy được. *Nhiều* phản ứng của những bạn này đứng cách giới hạn không quá ba lần, dù các bạn ấy chẳng có gì chung. Chất lỏng định ra nhịp, chứ không phải chúng. Kế đó, một số phản ứng *không* đến gần. Gốc hydroxyl lấy một nguyên tử hydrogen từ ethanol ở một phần tư giới hạn, và nó phản ứng với ion hydrogencarbonate chậm hơn thế nghìn lần. Vậy ngay cả một gốc hung hăng cũng kén chọn. Và cuối cùng, một số điểm đứng *cao hơn* đường nét đứt. Electron và oxygen có $1{,}9 \times 10^{10}$ L/(mol s), gần gấp ba lần giới hạn. Định luật bị phá vỡ rồi sao?

Không, chỉ dạng ngắn @eq:cro-limit của nó là vỡ. Dạng ấy dành cho hai quả cầu cùng kích thước, đi như Stokes nói. Electron trong nước có $D$ bằng $4{,}9 \times 10^{-9}$, hơn hai lần của oxygen, là $2{,}1 \times 10^{-9}\ \mathrm{m^2/s}$ [@buxton1988; @wikipediadiffusivity2026]. Hãy đặt cả hai vào dạng dài @eq:cro-smoluchowski, và hằng số đo được đòi một khoảng chạm 0,36 nm. Đó là kích thước của một phân tử nhỏ. *Dạng dài vẫn đúng.* Hễ một hằng số đứng cao hơn bảy tỉ, hãy hỏi ba câu: Có bạn nào đi nhanh hơn một quả cầu cỡ nó không? Hai bạn có hút nhau không? Hay có ai đó đã nhầm đơn vị?

::: check chk:the-speed-limit
1. Trong @fig:cro-check-limit, có người ghi bốn hằng số cho các phân tử trung hoà trong nước ở 25 °C. Hằng số nào bạn không thể tin?
2. Vì sao kích thước của các bạn phản ứng biến mất khỏi @eq:cro-limit?
3. Ở gấp ba khoảng chạm tính từ một bạn A hoàn hảo, thiếu mất bao nhiêu phần số phân tử B?
4. Một phản ứng do khuếch tán quyết định trong nước được làm ấm từ 10 lên 40 °C. Một người bạn chờ đợi tốc độ tăng tám lần, "cứ mười độ thì gấp đôi". Bạn chờ đợi gì, và vì sao?
:::

::: figure fig:cro-check-limit {fig=p4-12-check-limit-in-water width=1}
Dùng cho câu 1 của phần tự kiểm tra. Bốn tấm thẻ, mỗi thẻ có một hằng số tốc độ tính bằng L/(mol s). Các phản ứng là tự đặt ra.
:::
