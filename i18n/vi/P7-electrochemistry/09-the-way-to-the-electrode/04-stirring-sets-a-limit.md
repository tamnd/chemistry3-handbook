---
title: Khuấy lên thì có giới hạn
source: content/P7-electrochemistry/09-the-way-to-the-electrode/04-stirring-sets-a-limit.md
source_hash: 0c7d0fb8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nước đứng yên, bạn đợi bao lâu thì lớp khuếch tán dày thêm bấy lâu. Có cái thìa thì không như thế. Vì sao? Và khi ấy lớp dày bao nhiêu?

## Lớp đứng yên {#sec:way-still-layer}

Ở xa kim loại, dòng nước trộn đều mọi thứ, và đâu đâu nồng độ cũng là $c^*$. Sát kim loại, nước hầu như không chuyển động, và ở đó chất phản ứng phải tự đi. Vậy lớp dày lên như trước, cho đến khi chạm tới phần nước đang chảy. Ở đó dòng nước mang chất phản ứng mới đến, và lớp ngừng dày thêm.

::: figure fig:way-still-layer {fig=p7-09-still-layer width=1}
Nước chảy dọc một kim loại. Tốc độ của nước bằng 0 ở kim loại và tăng dần ra phía ngoài. Ta thay sự tăng dần ấy bằng một hình đơn giản: một lớp đứng yên dày $\delta$, và sau nó là nước đã trộn đều.
:::

*Lớp đứng yên* này là một mô hình. Tốc độ thật tăng từ từ, và không có mép nào rõ rệt. Nhưng mô hình giỏi một việc: nó gói tất cả sự chảy rắc rối ấy vào một độ dài. Với nước không ai khuấy, những dòng nước ấm và lạnh rất nhỏ tạo ra một lớp vài phần mười milimét. Khuấy mạnh thì lớp mỏng còn khoảng mười micrômét.

## Cái trần {#sec:way-ceiling}

Sau một thời gian ngắn, trong lớp không còn gì thay đổi nữa. Theo định luật thứ hai, đường nồng độ khi ấy thẳng (@sec:way-bend). Nó đi từ $c_\mathrm{s}$ ở kim loại đến $c^*$ ở mép của lớp, nên
$$ j = zFD\,\frac{c^* - c_\mathrm{s}}{\delta}. $$ {#eq:way-straight}
Dòng điện lớn nhất ứng với kim loại vơi nhất, $c_\mathrm{s} = 0$. Ít hơn không có gì thì không thể.

::: definition def:way-limiting-current (Dòng giới hạn) {lean="none: một định nghĩa"}
**Dòng giới hạn** là dòng điện của một điện cực dùng hết mỗi hạt ngay khi hạt vừa tới. Với một lớp đứng yên dày $\delta$, mật độ của nó là
$$ j_\mathrm{lim} = \frac{zFDc^*}{\delta}. $$ {#eq:way-limit}
:::

Trong công thức không có điện áp, không có kim loại và không có dòng trao đổi. Chỉ có chất phản ứng, đường đi và số electron của nó. Hãy so với @eq:way-cottrell: vẫn công thức ấy. Trước khi lớp chạm tới phần nước đang chảy, $\delta$ tăng. Sau đó nó đứng yên.

::: figure fig:way-limit-in-the-curve {fig=p7-09-limit-in-the-curve width=1}
Đường cong của Chương 7, thêm một cái trần, cho hai tốc độ của một đĩa quay. Đường nét đứt là lời hứa khi không có giới hạn. Tính cho dòng trao đổi 0,01 mA/cm² và $\alpha = 0{,}5$; chiều ngược lại đã bỏ qua.
:::

## Sắt, và oxygen phải tự đi {#sec:way-iron}

Một giới hạn không phải lúc nào cũng phiền. Một miếng sắt trong nước trao electron của nó cho oxygen tan ở đó. Oxygen thì ít, và nó phải tự đi đến.

::: example ex:way-oxygen (Sắt mất nhiều nhất bao nhiêu)
Sắt nằm trong nước ở 25 °C. Nước tiếp xúc với không khí giữ 0,258 mmol/L oxygen [@usgs2011], và oxygen có $D = \qty{2.1e-9}{m^2/s}$ [@wikipediadiffusivity2026]. Lớp đứng yên dày 0,5 mm; đây là giả định cho nước không ai khuấy. Mỗi $\ce{O2}$ lấy bốn electron, và sắt đi vào nước dưới dạng $\ce{Fe^2+}$. Mỗi năm sắt mất nhiều nhất bao nhiêu milimét?

*Dòng hạt.* $Dc^*/\delta = 2{,}1\times10^{-9}\times0{,}258/(5\times10^{-4}) = \qty{1.08e-6}{mol/(m^2 s)}$ oxygen.

*Dòng điện.* Nhân với $4F$ thì được $\qty{0.418}{A/m^2}$, hay 42 µA/cm².

*Sắt.* Bốn electron là hai nguyên tử sắt, nên $\qty{2.17e-6}{mol/(m^2 s)}$. Một mol sắt có 55,8 g, và một xentimét khối có 7,87 g. Vậy mỗi giây mặt kim loại lùi $1{,}54\times10^{-11}$ m.

*Một năm.* Một năm có $3{,}16\times10^7$ s, và kết quả là 0,49 mm.
:::

::: figure fig:way-oxygen-to-iron {fig=p7-09-oxygen-to-iron width=1}
Lượng sắt mất nhiều nhất trong một năm theo bề dày của lớp đứng yên, nếu sắt chỉ phản ứng với oxygen tan trong nước. Dấu chấm là @ex:way-oxygen. Hình tính ra.
:::

Đây là một giới hạn trên chứ không phải một lời dự báo. Một lớp gỉ làm đường đi dài thêm. Trong một giọt nước hay một màng nước mỏng thì đường đi ngắn hơn, và sắt có thể mất nhiều hơn. Nếu trong nước có thứ khác nhận electron, chẳng hạn một acid, thì giới hạn này không áp dụng cho thứ ấy. Chương 12 kể trọn câu chuyện.

## Một cái đĩa quay {#sec:way-disc}

"Khuấy mạnh" không phải là một số đo. Muốn có con số, ta cần một dòng chảy lần nào cũng như nhau, và chỗ nào trên kim loại cũng như nhau. Một cái đĩa tròn, phẳng, đang quay cho ta dòng chảy như thế. Nó hất phần nước chạm vào nó ra phía ngoài, và nước mới từ dưới đi lên dọc theo trục [@wikipediadiscelectrode2026].

::: figure fig:way-spinning-disc {fig=p7-09-spinning-disc width=1}
Một điện cực đĩa. Chỉ mặt tròn ở đầu dưới là kim loại, còn vỏ bọc quanh nó không dẫn điện. Động cơ làm thanh quay. Các mũi tên cho thấy nước đi thế nào.
:::

Trong trường hợp này, người ta giải được phương trình của dòng chảy. Ở đây chúng ta không giải mà lấy luôn kết quả.

::: law law:way-rotating-disc (Dòng giới hạn của một đĩa quay) {lean="none: một định luật từ lí thuyết dòng chảy, lấy từ một nguồn"}
Một đĩa nhẵn quay $\omega$ radian trong một giây có
$$ j_\mathrm{lim} = \qty{0.620}{}\,zF\,D^{2/3}\,\nu_\mathrm{k}^{-1/6}\,\omega^{1/2}\,c^*. $$ {#eq:way-levich}
Ở đây $\nu_\mathrm{k}$ là độ nhớt chia cho khối lượng riêng, tính bằng m²/s [@wikipedialevich2026]. Định luật đúng chừng nào nước còn chảy êm, không có xoáy.
:::

Người ta cũng gọi nó là phương trình Levich. Một vòng là $2\pi$ radian, nên $n$ vòng mỗi phút là $\omega = 2\pi n/60$. Phần quan trọng là $\omega^{1/2}$: quay nhanh gấp bốn thì dòng điện chỉ gấp đôi.

::: example ex:way-disc (Từ số vòng đến micrômét)
Chất phản ứng của chúng ta gặp một cái đĩa trong nước ở 25 °C, với $\nu_\mathrm{k} = \qty{0.89e-6}{m^2/s}$. Ở 900 vòng mỗi phút, giới hạn lớn bao nhiêu, và lớp đứng yên dày bao nhiêu?

*Tốc độ.* $\omega = 2\pi\times15 = 94{,}2$ rad/s, và căn bậc hai của nó là 9,71.

*Các luỹ thừa.* $D^{2/3} = 7{,}88\times10^{-7}$ và $\nu_\mathrm{k}^{-1/6} = 10{,}2$ theo đơn vị SI.

*Giới hạn.* $0{,}620\times96{\,}485\times7{,}88\times10^{-7}\times10{,}2\times9{,}71\times1 = \qty{4.67}{A/m^2}$, hay 0,467 mA/cm².

*Lớp.* $\delta = zFDc^*/j_\mathrm{lim} = 6{,}75\times10^{-5}/4{,}67 = 1{,}45\times10^{-5}$ m. Đó là 14 µm.

*Các tốc độ khác.*

| số vòng mỗi phút | giới hạn, mA/cm² | lớp đứng yên, µm |
| ------ | ------ | ------ |
| 400 | 0,311 | 22 |
| 900 | 0,467 | 14 |
| 1600 | 0,622 | 11 |
| 2500 | 0,778 | 8,7 |
:::

Trong nước đứng yên, lớp dày 14 µm sau một phần mười giây. Một động cơ giữ lớp ở đúng khoảnh khắc ấy, động cơ còn chạy thì còn giữ. Thế là @fig:way-opening-stir-and-jump được giải thích: sau 20 s để yên, lớp dày 0,21 mm, cái đĩa cắt nó xuống còn 14 µm, và dòng điện tăng khoảng 14 lần.

::: figure fig:way-spin-the-disc {fig=p7-09-spin-the-disc width=1 interactive=p7-spin-the-disc}
Lớp đứng yên và giới hạn của dòng điện ở một tốc độ. Trong hình động, bạn thay đổi tốc độ của đĩa. Con trượt thứ hai làm chậm việc bước qua; bạn sẽ cần nó ở @sec:way-two-in-a-row.
:::

Một cái đĩa thật có làm đúng thế không? Năm 2026, một nhóm ở Hungary, Estonia và Thuỵ Sĩ công bố số liệu mở về một đĩa vàng trong nước hơi kiềm [@hideg2026]. Ở điện thế đủ cao, $\ce{OH-}$ trao electron và thành oxygen:
$$ \ce{4OH- -> O2 + 2H2O + 4e-}. $$ {#eq:way-hydroxide}
Ở pH 10 chỉ có khoảng 0,1 mmol/L $\ce{OH-}$, nên kim loại chóng đói.

::: figure fig:way-root-of-the-speed {fig=p7-09-root-of-the-speed width=1}
Dòng giới hạn của một đĩa vàng theo căn bậc hai của tốc độ quay, cho ba giá trị pH. Chấm: chúng tôi đọc từ số liệu mở, ở chỗ phẳng nhất của mỗi đường cong. Đường thẳng: đi qua 0 và qua trung bình của các chấm. Số liệu: Hideg và cộng sự, 2026, CC BY 4.0 [@hideg2026]; chúng tôi lấy trung bình và chia cho diện tích đĩa.
:::

Các chấm nằm trên những đường thẳng đi qua 0, lệch không quá 8 phần trăm với ba giá trị này. Từ đường thấp nhất đến đường cao nhất, nồng độ tăng 6,4 lần, và dòng điện cũng vậy: 6,5 lần. Kim loại cũng không quan trọng. Trên platinum, trong cùng thứ nước ấy, cái trần chỉ lệch không quá 6 phần trăm so với trên vàng, dù platinum chạm trần sớm hơn hơn một phần mười vôn.

## Hai lần đợi nối nhau {#sec:way-two-in-a-row}

Dưới trần, cả hai việc đều đáng kể: đường đi và việc bước qua. Việc này nối tiếp việc kia, như hai cánh cửa trong một hành lang.

::: derivation der:way-two-waits (Hai lần đợi cộng lại)
*Bước qua.* Ở xa trạng thái nghỉ, chiều ngược lại không đáng kể. Dòng điện tỉ lệ với nồng độ ở kim loại. Gọi dòng điện là $j_\mathrm{k}$ khi nồng độ ấy đầy đủ: $j = j_\mathrm{k}\,c_\mathrm{s}/c^*$.

*Đường đi.* Từ @eq:way-straight và @eq:way-limit, $j = j_\mathrm{lim}(1 - c_\mathrm{s}/c^*)$.

*Cả hai cùng lúc.* Cái gì tới nơi thì cũng bước qua, nên hai biểu thức bằng nhau. Từ cái thứ nhất, $c_\mathrm{s}/c^* = j/j_\mathrm{k}$. Đặt vào cái thứ hai rồi chia cho $j\,j_\mathrm{lim}$:
$$ \frac1j = \frac{1}{j_\mathrm{k}} + \frac{1}{j_\mathrm{lim}}. $$ {#eq:way-two-waits}
:::

Một chia cho dòng điện là một kiểu thời gian đợi của mỗi điện tích, và những lần đợi nối nhau thì cộng lại. Tập P4 đã tìm ra cùng quy tắc ấy cho hai phân tử phải gặp nhau trước rồi mới phản ứng (@law:cro-way-and-act).

Chỉ lần đợi thứ hai phụ thuộc vào tốc độ quay. Vậy hãy vẽ $1/j$ theo $1/\sqrt\omega$. Đường đi cho độ dốc. Phần còn lại ở cuối đường thẳng, ứng với một đĩa quay nhanh vô hạn, là việc bước qua.

::: figure fig:way-two-parts-two-lines {fig=p7-09-two-parts-two-lines width=1}
Một chia cho mật độ dòng điện của đĩa vàng ở pH 10,1, với bảy tốc độ. Chấm tròn đặc, đường dưới: ở trần. Ô vuông đặc, đường trên: thấp hơn điện thế ấy 0,10 V, nơi dòng điện chưa chạm trần. Hai đường có độ dốc gần như nhau, nhưng đường trên không kết thúc ở 0. Số liệu: Hideg và cộng sự, 2026, CC BY 4.0 [@hideg2026]; các giá trị trung bình và nghịch đảo là của chúng tôi.
:::

Với đường trên, phần đợi còn lại là khoảng 1,0 cm²/mA, nên $j_\mathrm{k}$ khoảng 1 mA/cm². Đường dưới kết thúc hơi thấp hơn 0, ở −0,3, vì cái trần đo được tăng nhanh hơn căn bậc hai một chút. Các ô vuông hơi cong ra khỏi đường thẳng của chúng. Vậy mô hình hai lần đợi ở đây tốt, nhưng không hoàn hảo. Chính các tác giả dùng một mô hình phong phú hơn.

Bây giờ bạn nói được cái thìa làm gì. Nó làm $j_\mathrm{lim}$ lớn lên và để nguyên $j_\mathrm{k}$. Nếu khuấy mà dòng điện thay đổi, thì đường đi chậm. Nếu khuấy mà không có gì thay đổi, thì việc bước qua chậm.

## Một cái đĩa nhỏ đến mức chẳng ai để ý {#sec:way-tiny}

Còn một cách thứ hai để có lớp mỏng, không cần động cơ. Hãy làm kim loại thật nhỏ.

::: figure fig:way-flat-and-round {fig=p7-09-flat-and-round width=1}
Trái: các hạt đến một tấm rộng từ một phía. Phải: các hạt đến một đĩa tí hon từ mọi phía của nửa quả cầu. Càng nhìn ra xa thì càng có nhiều hạt, nên dòng điện ngừng giảm.
:::

Một tấm rộng làm vơi chất lỏng trước mặt nó, mỗi lúc một xa hơn. Một đĩa tí hon thu gom từ nửa quả cầu, và ở lớp vỏ kế tiếp lúc nào cũng còn đủ.

::: derivation der:way-sphere (Dòng hạt dừng đến một quả cầu)
*Các lớp vỏ.* Lấy một quả cầu nhỏ bán kính $r_0$ ăn mọi hạt. Ở trạng thái dừng, mỗi giây có cùng một lượng $S$ đi qua mỗi lớp vỏ, dù bán kính $r$ của vỏ là bao nhiêu:
$$ S = 4\pi r^2\,D\,\frac{\mathrm{d}c}{\mathrm{d}r}. $$

*Giải.* $\mathrm{d}c/\mathrm{d}r = S/(4\pi Dr^2)$, nên $c = c^* - S/(4\pi Dr)$.

*Ở quả cầu.* $c = 0$ tại $r_0$ cho $S = 4\pi Dr_0c^*$. Tính cho một mét vuông mặt cầu thì đó là $Dc^*/r_0$.

*Bề dày của lớp.* So với @eq:way-limit: bề dày là $\delta = r_0$.
:::

::: lean der:way-sphere
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng dòng hạt như nhau qua mỗi lớp vỏ, nồng độ 0 ở quả cầu và $c^*$ ở xa chỉ để lại chỗ cho một đáp số: $S = 4\pi Dr_0c^*$ và $c = c^*(1 - r_0/r)$. Đáp số này có đủ các tính chất ấy. Lean cũng kiểm tra phần đại số của @der:way-two-waits, theo cả hai chiều. Định luật Fick, trạng thái dừng và hai đường thẳng của hai lần đợi được đưa vào làm giả thiết.
:::

Lúc đầu lớp còn mỏng, quả cầu trông như phẳng, và định luật Cottrell đúng. Về sau còn lại phần dừng. Với một quả cầu, hai phần chỉ việc cộng lại (@exr:way-ball-in-time):
$$ j = zFDc^*\Bigl(\frac{1}{\sqrt{\pi Dt}} + \frac{1}{r_0}\Bigr). $$ {#eq:way-sphere}
Một đĩa phẳng bán kính $r$ nằm trong một bức tường cách điện thì cũng tương tự. Dòng điện dừng của nó là $I = 4zFDc^*r$ [@wikipediaultramicro2026].

::: example ex:way-small-disc (Năm micrômét)
Một đĩa có bán kính 5 µm. Với chất phản ứng của chúng ta, dòng điện dừng của nó là bao nhiêu? Bao lâu thì đạt tới? Khuấy thì có tác dụng gì?

*Dòng điện.* $I = 4\times96{\,}485\times7\times10^{-10}\times1\times5\times10^{-6} = 1{,}35\times10^{-9}$ A, hay 1,35 nA.

*Mật độ.* Diện tích là $7{,}85\times10^{-7}$ cm², nên $j$ = 1,7 mA/cm². Một tấm lớn chỉ có được mật độ ấy trong một phần trăm giây đầu tiên.

*Thời gian.* Khoảng $r^2/D = 0{,}036$ s.

*Khuấy.* $\delta = zFDc^*/j = \pi r/4 = 3{,}9$ µm. Lớp này mỏng hơn lớp đứng yên của một đĩa quay 2500 vòng mỗi phút. Phần nước đang chảy không đến đủ gần để có tác dụng.
:::

::: figure fig:way-small-disc-stands-still {fig=p7-09-small-disc-stands-still width=1}
Mật độ dòng điện sau một bước nhảy điện áp, trên hai trục chia theo luỹ thừa của mười. Đĩa lớn, bán kính 0,5 mm, đi theo căn bậc hai của thời gian (nét đứt) trong khoảng một giây, rồi mép của nó góp thêm. Đĩa tí hon, 5 µm, chẳng mấy chốc giữ yên dòng điện của mình. Tính bằng hai phần của @eq:way-sphere, với $\pi r/4$ thay cho $r_0$.
:::

Đĩa tí hon còn có món quà thứ hai. Một dòng điện cỡ nanôampe hầu như không làm mất điện áp trong chất lỏng. Tập P12 và Tập A7 dùng các đĩa này làm công cụ.

## Thiếu hụt thì tốn bao nhiêu vôn {#sec:way-lack}

Ta đã nói rằng không điện áp nào thắng được cái trần. Hãy hỏi ngược lại: một dòng điện mất bao nhiêu điện áp vì ở kim loại hiếm chất phản ứng? Hãy lấy một kim loại trong dung dịch của chính ion của nó, và cho việc bước qua nhanh đến mức không tốn gì.

::: derivation der:way-voltage-of-a-lack (Điện áp của sự thiếu hụt) {lean="none: định luật Nernst với nồng độ ở kim loại"}
*Ở kim loại.* Việc bước qua cân bằng với nồng độ có ở đó, $c_\mathrm{s}$. Vậy điện thế của kim loại khác với điện thế lúc nghỉ, theo [[nernst-equation>|phương trình Nernst]]:
$$ \eta = \frac{RT}{zF}\ln\frac{c_\mathrm{s}}{c^*}. $$

*Đường nồng độ.* Khi các ion bám vào kim loại, @eq:way-straight cho $c_\mathrm{s}/c^* = 1 - |j|/j_\mathrm{lim}$.

*Gộp lại.*
$$ \eta = \frac{RT}{zF}\ln\Bigl(1 - \frac{|j|}{j_\mathrm{lim}}\Bigr). $$ {#eq:way-lack}
Giá trị này âm, đúng như một phản ứng khử phải có. Nồng độ đứng thay cho hoạt độ.
:::

::: example ex:way-lack-in-volts (Một nửa, chín phần mười, chín mươi chín phần trăm)
Ở 50, 90 và 99 phần trăm của giới hạn thì mất bao nhiêu milivôn, với $z = 1$ và 25 °C?

*Tính.* $25{,}7\times\ln0{,}5 = -17{,}8$ mV. $25{,}7\times\ln0{,}1 = -59{,}2$ mV. $25{,}7\times\ln0{,}01 = -118$ mV.

*Nhìn lại.* Nửa đầu của giới hạn tốn 18 mV. Phần trăm cuối cùng thì không giá nào mua nổi: ở 100 phần trăm, logarit đi mãi không có điểm dừng.
:::

::: figure fig:way-lack-in-volts {fig=p7-09-lack-in-volts width=1}
Điện áp phải trả khi thiếu chất phản ứng, theo phần của dòng giới hạn. Tính cho một electron ở 25 °C.
:::

::: check chk:stirring-sets-a-limit
1. Một dòng giới hạn là 0,30 mA/cm² ở 500 vòng mỗi phút. Ở 2000 vòng mỗi phút thì là bao nhiêu?
2. Bạn tăng điện áp của một đĩa thêm 0,1 V, và dòng điện không đổi. Bạn khuấy nhanh hơn, và nó tăng. Phần nào đã chậm?
3. Trong @eq:way-two-waits, cho $j_\mathrm{k}$ lớn gấp một trăm lần $j_\mathrm{lim}$. Khi ấy $j$ khoảng bao nhiêu? Và ngược lại thì sao?
4. Vì sao dòng giới hạn không phụ thuộc vào kim loại?
:::
