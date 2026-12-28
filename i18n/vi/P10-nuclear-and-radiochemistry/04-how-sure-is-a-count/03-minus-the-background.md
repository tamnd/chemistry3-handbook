---
title: Trừ số đếm nền
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/03-minus-the-background.md
source_hash: 2f7ca547
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cất hòn đá đi. Đem nó sang một toà nhà khác, đóng cửa lại, rồi cho máy đếm chạy một lần nữa. Nó vẫn kêu lách tách.

## Những tiếng lách tách ấy từ đâu đến {#sec:sur-walls}

Với một máy đếm, một căn phòng trống không hề trống. Gạch, bê tông và đất chứa một ít kali, uranium (urani) và thorium (thori), như hầu hết mọi loại đá. Các con của uranium rỉ vào không khí dưới dạng radon (rađon) rồi lắng xuống thành bụi. Từ trên trời, các hạt muon rơi xuống. Chúng là họ hàng nặng của electron, sinh ra ở rất cao trên đầu ta, và xuyên qua một mái nhà như xuyên qua giấy [@wikipediabackgroundradiation2026]. Bản thân máy đếm làm bằng kim loại và thuỷ tinh, và trong đó cũng có những lượng vết. Bạn cũng phát ra vài tia. Trong chính cơ thể bạn, mỗi giây có khoảng 4400 nguyên tử kali-40 phân rã (@sec:dec-you).

::: figure fig:sur-where-background {fig=p10-04-where-the-background-lives width=1}
Những tiếng lách tách của một máy đếm trống từ đâu đến: bầu trời, tường và đất, không khí, và chính máy đếm.
:::

::: definition def:sur-background (Số đếm nền) {lean="none: tên của một phép đo"}
**Số đếm nền** là số mà máy đếm hiện ra khi mọi thứ đều như trong phép đo, chỉ thiếu mẫu. Tốc độ của nó là $r_\mathrm{b}$.
:::

*Mọi thứ như trong phép đo* là một đòi hỏi ngặt. Cùng một chỗ, cùng khoảng cách đến tường, cùng một giá đỡ, và nếu được thì cùng một ngày, vì lượng radon trong một căn phòng thay đổi từ ngày này sang ngày khác. Phải có một giá đỡ trống trong máy đếm, vì giá đỡ cũng chặn bớt vài tia từ mặt bàn. Trong hoá học, người ta gọi thứ này là mẫu trắng, và các quy tắc cho một mẫu trắng tốt cũng y như vậy.

## Trừ đi, và trả giá cho việc ấy {#sec:sur-take-away}

Khi có mẫu, máy đếm hiện $n_\mathrm{g}$ tiếng lách tách trong thời gian $t_\mathrm{g}$. Chỉ số g là chữ đầu của từ tiếng Anh "gross", nghĩa là tổng cộng. Khi không có mẫu, nó hiện $n_\mathrm{b}$ trong thời gian $t_\mathrm{b}$. Phần do mẫu cho là tốc độ đếm thực:
$$ r = r_\mathrm{g} - r_\mathrm{b} = \frac{n_\mathrm{g}}{t_\mathrm{g}} - \frac{n_\mathrm{b}}{t_\mathrm{b}} . $$ {#eq:sur-net-rate}

Các con số thì trừ nhau. Còn các độ không chắc? Hai người gieo xúc xắc có thể cùng xui một lúc, hoặc một lần xui và một lần hên bù cho nhau. Vậy độ không chắc của hai số đếm độc lập không chắc chắn bù nhau, mà cũng không cộng trọn vào nhau. *Bình phương* của chúng thì cộng lại, cả cho một tổng lẫn cho một hiệu (@eq:sca-squares-add).

::: derivation der:sur-net (Độ không chắc của một tốc độ đếm thực) {lean="none: quy tắc chung của F3, thay hai căn bậc hai vào"}
*Ta cần:* hai số đếm không biết gì về nhau, và những khoảng thời gian không có độ không chắc.

1. Độ không chắc của $n_\mathrm{g}$ là $\sqrt{n_\mathrm{g}}$. Chia cho thời gian, tốc độ đếm tổng có độ không chắc $\sqrt{n_\mathrm{g}}/t_\mathrm{g}$.
2. Cũng theo cách đó, tốc độ đếm nền có độ không chắc $\sqrt{n_\mathrm{b}}/t_\mathrm{b}$.
3. Bình phương cả hai, cộng lại, rồi khai căn:
$$ u(r) = \sqrt{\frac{n_\mathrm{g}}{t_\mathrm{g}^2} + \frac{n_\mathrm{b}}{t_\mathrm{b}^2}} . $$ {#eq:sur-net}

*Nó nói gì.* Trừ đi một thứ thì con số nhỏ lại, còn độ không chắc của nó thì lớn lên.
:::

::: example ex:sur-thirty-minus-twenty (Ba mươi trừ hai mươi)
*Câu hỏi.* Trong mười phút có 30 tiếng khi có mẫu và 20 tiếng khi không có mẫu. Mẫu cho bao nhiêu?

*Hiệu.* $30 - 20 = 10$ tiếng trong mười phút.

*Độ không chắc.* $\sqrt{30 + 20} = 7{,}1$. Vậy câu trả lời là $10 \pm 7$, tức là $1{,}0 \pm 0{,}7$ mỗi phút.

*Nhìn lại.* Hai số đếm có độ không chắc 18 và 22 phần trăm. Trông không đến nỗi tệ. Hiệu của chúng có độ không chắc 71 phần trăm, và nó hầu như không lớn hơn số không. Hai con số trung thực đã cho một con số kém, vì phần lớn trong 30 tiếng ấy chưa bao giờ nói về mẫu.
:::

::: figure fig:sur-subtract {fig=p10-04-subtract-and-grow width=1}
Hai số đếm và hiệu của chúng, với các con số của ví dụ. Cột thì ngắn đi, còn độ không chắc của nó thì dài ra.
:::

Bạn biết cái bẫy này từ chuyện cân đồ. Hãy cân một chiếc xe tải có người lái, rồi cân nó khi không có người lái, và bạn sẽ không biết được người ấy nặng bao nhiêu. *Khi một thứ nhỏ là hiệu của hai thứ lớn, hãy nhìn các độ không chắc trước rồi mới nhìn hiệu.*

## Chia thời gian ra sao {#sec:sur-share-time}

Bạn có hai giờ. Mẫu được nằm trong máy đếm một phần thời gian ấy, giá đỡ trống nằm phần còn lại. *Bạn sẽ chia thế nào?* Nhiều người dành hết thời gian cho mẫu, vì họ đến đây là vì mẫu. Nhưng như vậy thì không ai biết gì về số đếm nền, và tốc độ đếm thực trở nên vô giá trị.

::: derivation der:sur-share (Cách chia tốt nhất) {lean="none: điểm thấp nhất của một tổng hai phân số, chỉ ra bằng cách đưa về một bình phương"}
*Ta cần:* các tốc độ $r_\mathrm{g}$ và $r_\mathrm{b}$, ít nhất là biết áng chừng, và tổng thời gian $T = t_\mathrm{g} + t_\mathrm{b}$.

1. Trong @eq:sur-net, đặt $n = r\,t$. Khi ấy $u^2 = r_\mathrm{g}/t_\mathrm{g} + r_\mathrm{b}/t_\mathrm{b}$.
2. Nhân với tổng thời gian và mở ngoặc: $u^2\,T = r_\mathrm{g} + r_\mathrm{b} + r_\mathrm{g}\,\frac{t_\mathrm{b}}{t_\mathrm{g}} + r_\mathrm{b}\,\frac{t_\mathrm{g}}{t_\mathrm{b}}$.
3. Chỉ hai số hạng cuối phụ thuộc vào cách chia. Tích của chúng luôn là $r_\mathrm{g} r_\mathrm{b}$. Hai số có tích không đổi thì có tổng nhỏ nhất khi chúng bằng nhau.
4. Cho chúng bằng nhau, bạn được
$$ \frac{t_\mathrm{g}}{t_\mathrm{b}} = \sqrt{\frac{r_\mathrm{g}}{r_\mathrm{b}}} . $$ {#eq:sur-share}

*Nó nói gì.* Hãy cho bên kêu nhiều hơn nhiều thời gian hơn, nhưng chỉ theo căn bậc hai.
:::

::: example ex:sur-share-the-time (Hai giờ)
*Câu hỏi.* Mẫu cho 5 tiếng mỗi phút, và số đếm nền là 2 mỗi phút. Bạn chia hai giờ thế nào, và được lợi bao nhiêu so với mỗi bên một giờ?

*Cách chia tốt nhất.* Khi có mẫu thì có $5 + 2 = 7$ mỗi phút. Tỉ số là $\sqrt{7/2} = 1{,}87$ trên 1. Đó là 78 phút cho mẫu và 42 phút cho nền. Độ không chắc là $\sqrt{7/78 + 2/42} = 0{,}37$ mỗi phút.

*Mỗi bên một giờ.* $\sqrt{7/60 + 2/60} = 0{,}39$. Kết quả sẽ là $5{,}00 \pm 0{,}39$ mỗi phút.

*Nhìn lại.* Cách chia tốt nhất chỉ lợi được bốn phần trăm. Vậy không ai phải cầm đồng hồ mà dừng đúng ở phút 78. Chỉ cách chia lệch hẳn về một bên mới tệ.
:::

::: figure fig:sur-share {fig=p10-04-how-to-share-an-hour width=1}
Độ không chắc của tốc độ đếm thực khi chia hai giờ, với 7 tiếng mỗi phút khi có mẫu và 2 khi không có. Tính bằng @eq:sur-net.
:::

Đường cong trong @fig:sur-share phẳng ở giữa và dốc ở hai đầu. Nhiều lựa chọn tốt trong phòng thí nghiệm trông giống như thế. Bạn không cần tìm ra điểm tốt nhất, chỉ cần tránh xa hai bức tường.

## Một vòng lính gác {#sec:sur-guards}

Có một cách hay hơn là đợi lâu: làm cho số đếm nền nhỏ đi. Vào những năm bốn mươi, Willard Libby muốn định tuổi gỗ cổ bằng carbon-14. Trong các vật sống, mỗi gam carbon chỉ cho 14 phân rã trong một phút, và trong gỗ cổ còn ít hơn. Máy đếm để trần của ông kêu khoảng 500 tiếng trong một phút khi chưa có mẫu nào.

Ông đặt nó vào một vỏ bọc bằng sắt dày tám inch. Vỏ này chặn các tia từ tường và từ đất, và còn lại khoảng 100 tiếng mỗi phút. Đó là các muon, và sắt không chặn được chúng. Vì vậy Libby không cố chặn chúng nữa. Ông để chúng tự khai. Quanh máy đếm, ông đặt kín một vòng những máy đếm khác. Một muon đến được chỗ giữa thì phải đi qua cái vòng trước. Mỗi khi cái vòng kêu, máy đếm ở giữa được tắt đi chừng một phần nghìn giây. Những gì còn lại là 1 đến 6 tiếng mỗi phút [@nobellibby1960].

::: figure fig:sur-ring {fig=p10-04-ring-of-guards width=1}
Máy đếm của Libby nhìn từ phía trước, vẽ theo lời ông tả. Một muon đi qua cái vòng và chỗ giữa cùng một lúc nên không được đếm. Một phân rã trong mẫu chỉ làm máy ở giữa kêu.
:::

::: figure fig:sur-three-backgrounds {fig=p10-04-libby-three-backgrounds width=1}
Ba số đếm nền của máy đếm của Libby, tính bằng số tiếng lách tách mỗi phút. Với số cuối cùng, cột chỉ 3, và vạch đen đi từ 1 đến 6.
:::

::: example ex:sur-libby (Một phần trăm)
*Câu hỏi.* Một máy đếm chứa năm gam carbon và cho 75 tiếng mỗi phút với gỗ mới [@nobellibby1960]. Mẫu phải nằm trong đó bao lâu để độ không chắc là một phần trăm, với từng số đếm nền trong ba số? Hãy coi như số đếm nền đã được biết rõ nhờ những đêm đo dài.

*Quy tắc.* Chỉ số đếm khi có mẫu mới có độ không chắc. Đó là $\sqrt{r_\mathrm{g}/t}$, và ta muốn nó bằng $0{,}01\,r$. Vậy $t = r_\mathrm{g}/(0{,}01\,r)^2$.

*Gỗ mới.* Để trần: $575/0{,}5625 = 1022$ phút, 17 giờ. Trong sắt: $175/0{,}5625 = 311$ phút. Có thêm cái vòng, với số đếm nền là 3: $78/0{,}5625 = 139$ phút.

*Gỗ cổ.* Sau bốn chu kì bán rã chỉ còn 4,7 tiếng mỗi phút. Cũng quy tắc ấy bây giờ cho 160 ngày với máy đếm để trần, 33 ngày trong sắt và 2,4 ngày khi có cái vòng.

*Nhìn lại.* Với gỗ mới, những người lính gác tiết kiệm được vài giờ. Với gỗ cổ, họ quyết định rốt cuộc có tính được tuổi hay không. Mẫu càng yếu thì số đếm nền thấp càng đáng giá.
:::

Vì vậy mà Chương 7 nói được về gỗ từ thời kì băng hà cuối cùng. Phương pháp ấy không bắt đầu bằng một chiếc đồng hồ tốt hơn. Nó bắt đầu bằng một căn phòng yên tĩnh hơn.

::: figure fig:sur-check-net {fig=p10-04-check-net-rate width=1}
Dùng cho các câu hỏi tự kiểm tra. Số đếm và thời gian cho hai mẫu, tự nghĩ ra.
:::

::: check chk:sur-minus-the-background
1. Hãy tính tốc độ đếm thực của P và Q trong @fig:sur-check-net kèm độ không chắc. Bên nào chắc chắn lớn hơn số không?
2. Với P, số đếm nền được đếm lâu hơn nhiều. Như thế có phí không?
3. Vì sao giá đỡ trống phải nằm trong máy đếm khi bạn đo số đếm nền?
4. Một muon đi qua cái vòng nhưng trượt máy đếm ở giữa. Điều gì xảy ra, và có mất tiếng nào không?
:::
