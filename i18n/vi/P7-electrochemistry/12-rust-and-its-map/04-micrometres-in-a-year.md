---
title: Số micrômét trong một năm
source: content/P7-electrochemistry/12-rust-and-its-map/04-micrometres-in-a-year.md
source_hash: bf912542
translator: agent:vi-2026-12
reviewed_by: ""
---

"Thép này bị ăn mòn hai micrôampe trên một xentimét vuông." Bạn có đi qua một cây cầu làm bằng thép ấy không? Không ai cảm thấy được một micrôampe. Vậy ta đổi nó ra một độ dài.

## Từ dòng điện ra bề dày {#sec:pou-current-to-thickness}

Cứ hai electron rời khỏi sắt là một nguyên tử đã đi. Đếm số electron của một năm, bạn có số nguyên tử của một năm. Lấy thể tích của chúng chia cho diện tích thì được bề dày đã mất.

::: derivation der:pou-loss (Bề dày từ một dòng điện) {lean="none: đếm electron và dùng khối lượng riêng của kim loại"}
Một kim loại có khối lượng mol $M$ và khối lượng riêng $\rho$ tan với mật độ dòng điện $j_\mathrm{corr}$, và mỗi nguyên tử nhường $z$ electron.

*Bước 1. Lượng chất.* Theo @eq:cor-faraday, một mét vuông mất $j_\mathrm{corr}t/(zF)$ mol trong thời gian $t$.

*Bước 2. Thể tích.* Một mol có thể tích $M/\rho$. Ta giả sử phần mất ở mọi chỗ trên kim loại đều như nhau.

*Bước 3. Bề dày.*
$$ d = \frac{j_\mathrm{corr}\,M\,t}{z\,F\,\rho}. $$ {#eq:pou-loss}
:::

::: example ex:pou-year (Một micrôampe trong một năm)
1 µA/cm² lấy đi bao nhiêu sắt trong một năm, và bao nhiêu kẽm?

*Đơn vị.* 1 µA/cm² là 0,0100 A/m². Một năm có $3{,}156\times10^{7}$ s.

*Sắt,* với 55,85 g/mol và 7870 kg/m³:
$$ d = \frac{\qty{0.0100}{} \times \qty{0.05585}{} \times \qty{3.156}{}\times10^{7}}{2 \times \qty{96485}{} \times 7870} = \qty{1.16e-5}{m} = \qty{11.6}{}\ \text{µm}. $$

*Kẽm,* với 65,38 g/mol và 7130 kg/m³: 15,0 µm.

*Thử lại.* Nước đứng yên của @ex:pou-where-they-cross cho 21,6 µA/cm² đi qua. Như thế là $21{,}6 \times 11{,}6 = 251$ µm, đúng một phần tư milimét của Tập P2.
:::

::: figure fig:pou-current-to-thickness {fig=p7-12-current-to-thickness width=1}
Một micrôampe trên mỗi xentimét vuông sắt. Trong một giây nó lấy đi vài triệu triệu nguyên tử, trong một ngày 32 nm, và trong một năm 11,6 µm, chừng một phần sáu bề rộng của một sợi tóc. Ở đây sợi tóc rộng 70 µm, còn tóc thật thì mỗi sợi mỗi khác.
:::

Vậy hãy giữ một con số: một micrôampe trên một xentimét vuông là chừng mười hai micrômét sắt trong một năm. Với phần lớn kim loại hằng ngày, câu trả lời nằm giữa 10 và 25.

Cây cầu với 2 µA/cm² mất 23 µm trong một năm. Trong bốn mươi năm là chừng một milimét. Bạn cứ đi qua. Thỉnh thoảng nên có người đo nó.

## Ai định nhịp? {#sec:pou-oxygen-sets-the-pace}

Trong @fig:pou-two-lines-cross, đường của sắt gặp đường của oxygen ở phần nằm ngang, tức là ở cái trần. Đó là trường hợp thường gặp với sắt trong thứ nước không phải acid mạnh mà cũng không nghèo muối. Khi ấy phần mất là lượng oxygen đi tới, chỉ thế thôi.

::: figure fig:pou-oxygen-sets-the-pace {fig=p7-12-oxygen-sets-the-pace width=1}
Ba giao điểm. Trong nước đứng yên, đường của oxygen có cái trần thấp. Nước chảy làm lớp nước mỏng đi và nâng cái trần lên, ở đây là mười lần. Trong acid, ion hydrogen cũng nhận electron, và ở gần giao điểm này chúng không có trần. Các đường do chúng tôi đặt ra, chỉ cái trần của nước đứng yên là được tính.
:::

Hãy xem điều này có nghĩa gì. Một thứ thép rẻ và một thứ tốt hơn, cả hai không có lớp màng, mất như nhau trong cùng một thứ nước đứng yên. Gỉ cũ trên kim loại là lớp thứ hai mà oxygen phải đi qua, nên nó hạ cái trần xuống. Nước chảy làm lớp nước mỏng đi. Nếu lớp ấy mỏng đi mười lần thì phần mất lớn lên mười lần, còn điện thế chỉ tăng 118 mV.

Chương 9 làm chính phép tính ấy với một lớp dày nửa milimét và được phần mất gấp đôi. Không ai biết lớp nước trong một cái ao chính xác hơn gấp đôi hay một nửa. Vậy phần mất tính ra chỉ cho biết cỡ lớn.

Trong acid, bức tranh đổi khác. Ion hydrogen nhỏ, nhanh và có rất nhiều. Khi ấy giao điểm nằm trên hai đường nghiêng, và bây giờ kim loại có vai trò: thép khác thì có đường khác. Với các con số do chúng tôi đặt ra trong hình, ở pH 2, giao điểm cho 86 µA/cm², tức là 1,0 mm trong một năm. @exr:pou-acid-crossing có các bước.

## Một cái thang cho phần mất {#sec:pou-scale-of-losses}

::: figure fig:pou-rates-side-by-side {fig=p7-12-rates-side-by-side width=1}
Phần kim loại mất trong một năm, trên cái thang mà mỗi bậc là một lần nhân mười. Các thanh tô đặc là những khoảng mà có người đã cân. Các thanh rỗng được tính trong chương này từ một dòng điện. Hai đầu của thanh "ống sắt" ứng với hai quãng thời gian khác nhau trong đất. Giá trị từ [@galvanizers2026; @aga2021; @schwerdtfeger1971].
:::

Cái thang có gần bốn luỹ thừa của mười từ lớp màng của thép không gỉ đến chiếc đinh sắt trong thứ acid do chúng tôi đặt ra. Những chiếc ống ở đầu chương nằm ở giữa, từ 1,8 µm trong một năm ở Sardis, tính trung bình bảy năm, đến 65 µm ở Berwick, tính trung bình hai năm đầu. Thép ngoài đường phố nằm trong cùng khoảng ấy, dù nó chỉ ướt trong một phần thời gian.

Vàng đứng ở đâu? Chúng tôi đã tìm một giá trị đo và không thấy giá trị nào mà mình mở ra kiểm tra được. Vì thế trong hình không có vàng.

Phần mất nào là nhỏ? Điều ấy tuỳ bức vách. Một bể nước vách 5 mm có thể mất 1 mm trong cả đời nó. Một vỏ hộp thiếc vách 0,2 mm thì không. Và mọi điều trên chỉ đúng cho kim loại mòn đều. Một cái hố là mối nguy khác. Cũng bản báo cáo ấy có một cọc thép được rút khỏi đất sau mười hai năm. Dòng điện của nó ứng với phần mất đều 17 µm trong một năm, tức là 0,2 mm cả thảy. Nhưng người ta đếm được 34 cái hố sâu từ 1,3 đến 2,6 mm [@schwerdtfeger1971]. Phần mất đều cho bạn biết về độ bền của bức vách. Nó không cho biết khi nào bức vách thủng.

## Cân hay đo? {#sec:pou-weigh-or-measure}

::: figure fig:pou-weigh-or-measure {fig=p7-12-weigh-or-measure width=1}
Hai con đường tới cùng một con số. Cái cân nói đúng về quá khứ. Dòng điện là một lời ước đoán về hôm nay.
:::

Cân là quan toà. Bạn làm sạch kim loại, cân, để nó nằm đó, làm sạch lần nữa rồi cân lần nữa. Nhưng phần mất mỏng thì đòi nhiều kiên nhẫn. Một chiếc kẹp mất 0,25 mm trong một năm thì mất 5 µm trong một tuần, chừng mười miligam. Và phải lấy kim loại ra khỏi đất.

Cú đẩy bằng dòng điện nhỏ chỉ cần một phút, và kim loại vẫn ở chỗ của nó. Tháng nào bạn cũng quay lại được. Cách này có những điểm yếu riêng. Bạn cần độ dốc của các đường, nếu không thì phải đoán. Bạn có tốc độ của hôm nay chứ không có tổng của nhiều năm. Và bạn phải biết diện tích đang gỉ.

Ở sông Mississippi người ta đã làm cả hai trên cùng những chiếc ống, nên cách này kiểm tra được cách kia. Đó là lí do ta dùng bản báo cáo cũ này. Trong @lab:pou-pipe-in-the-soil bạn sẽ tự làm phép kiểm tra ấy.

::: figure fig:pou-check-thickness {fig=p7-12-check-thickness width=0.9}
Cho các câu hỏi dưới đây. Bốn bức vách cùng mật độ dòng điện của chúng.
:::

::: check chk:micrometres-in-a-year
1. Những bức vách nào của @fig:pou-check-thickness mất ít hơn một phần mười bề dày trong mười năm?
2. Một chiếc đinh trong nước đứng yên mất 0,25 mm trong một năm. Bạn thay bằng chiếc đinh làm từ thứ thép cho dòng điện gấp mười ở mỗi điện thế. Bây giờ phần mất là bao nhiêu?
3. Đồng có thể ra đi thành $\ce{Cu+}$ hoặc thành $\ce{Cu^2+}$. Với cùng một dòng điện, trường hợp nào kim loại mất nhiều hơn?
4. Trong một hệ thống sưởi kín, chính lượng nước ấy chạy vòng quanh năm này qua năm khác, và sắt hầu như không gỉ. Trong nước thiếu gì, và thứ ấy đã đi đâu?
:::

Bạn có thể chặn oxygen bằng sơn, và làm chậm nó bằng nước đứng yên. Vài kim loại không cần cả hai. Chúng đứng ngoài mưa mà mỗi năm mất chưa tới một micrômét, và chẳng ai sơn chúng.
