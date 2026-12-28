---
title: Một tầng hạt
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/05-a-bed-of-grains.md
source_hash: 7cc41018
translator: agent:vi-2026-12
reviewed_by: ""
---

Mưa rơi xuống bãi cát là biến mất. Mưa rơi xuống đất sét thì đọng lại cả ngày. Cả hai đều là những hạt có khe hở ở giữa. Vì sao cái này là cái sàng, cái kia lại là mặt sàn?

## Nhiều ống nhỏ quanh co {#sec:pum-crooked-pipes}

::: figure fig:pum-grains-and-ways {fig=t2-06-grains-and-ways width=1}
Một tầng hạt, cắt đôi. Giữa các hạt là những lối hẹp quanh co, lối nào cũng mở ra rồi khép lại nhiều lần. Bên phải là mô hình: một bó ống thẳng và nhỏ, có cùng khoảng trống và cùng diện tích vách.
:::

::: definition def:pum-packed-bed (Tầng hạt cố định) {lean="none: một định nghĩa"}
**Tầng hạt cố định** là một cái bình đựng đầy hạt hoặc những mảnh khác nằm yên, còn chất lỏng hay chất khí thì chảy qua khoảng trống giữa chúng. Phần thể tích trống là $\varepsilon$.
:::

Cát, gạo và những viên bi nhỏ được đổ vào rồi lắc thì có $\varepsilon$ gần 0,4. Vậy một lít cát khô còn chỗ cho 0,4 L nước. Trong hoá học, đâu cũng gặp tầng hạt cố định: cát làm trong nước, hạt chất xúc tác trong một thiết bị phản ứng cao, bột cà phê trong giấy lọc.

Trong tầng hạt, ta không biết tốc độ ở từng lối nhỏ. Ta biết lưu lượng $\dot V$ và diện tích $A$ của cái bình rỗng. Vì thế ta tính với tốc độ mà chất lỏng *sẽ có nếu bình rỗng*, $u_0 = \dot V/A$. Giữa các hạt nó nhanh hơn, trung bình là $u_0/\varepsilon$.

Bây giờ hãy đoán một điều, và đó là một điều đoán hay. Hãy coi tầng hạt như một bó ống nhỏ, có tổng khoảng trống và tổng diện tích vách như tầng hạt (@fig:pum-grains-and-ways).

::: derivation der:pum-bed (Từ cái ống đến tầng hạt) {lean="none: một mô hình coi tầng hạt như một bó ống"}
1. Trong một mét khối tầng hạt có những hạt với thể tích $1 - \varepsilon$. Quả cầu đường kính $d_\mathrm{p}$ có $6/d_\mathrm{p}$ bề mặt cho mỗi đơn vị thể tích của nó. Vậy diện tích vách trong một mét khối là $6(1-\varepsilon)/d_\mathrm{p}$, và khoảng trống là $\varepsilon$.
2. Ống có bề ngang $d$ thì mỗi mét có thể tích $\pi d^2/4$ và diện tích vách $\pi d$. Vậy bề ngang của nó bằng bốn lần thể tích chia cho diện tích vách. Các ống nhỏ của chúng ta có bề ngang
$$ d = \frac{4\,\varepsilon}{6(1-\varepsilon)/d_\mathrm{p}} = \frac{2}{3}\,\frac{\varepsilon}{1-\varepsilon}\,d_\mathrm{p} . $$ {#eq:pum-thin-pipe}
Với $\varepsilon = 0{,}40$ thì đó là $0{,}44\,d_\mathrm{p}$.
3. Khi chảy chậm, lấy $\Delta p = 32\,\eta L\bar u/d^2$ với $\bar u = u_0/\varepsilon$:
$$ \frac{\Delta p}{L} = 72\,\frac{(1-\varepsilon)^2}{\varepsilon^3}\,\frac{\eta\,u_0}{d_\mathrm{p}^2} . $$
4. Khi chảy nhanh, lấy $\Delta p = f\,(L/d)\,\rho\bar u^2/2$ với một $f$ cố định:
$$ \frac{\Delta p}{L} = \frac{3f}{4}\,\frac{1-\varepsilon}{\varepsilon^3}\,\frac{\rho\,u_0^2}{d_\mathrm{p}} . $$
:::

Mô hình cho *hình dạng* của định luật. Nó không cho được các con số đứng trước, vì những lối đi thật dài hơn lối thẳng, và chúng mở ra rồi khép lại. Hai con số ấy phải đo. Năm 1952, Sabri Ergun, một kĩ sư hoá học, đặt chúng lại với nhau [@wikipediaergun2026]:
$$ \frac{\Delta p}{L} = 150\,\frac{(1-\varepsilon)^2}{\varepsilon^3}\,\frac{\eta\,u_0}{d_\mathrm{p}^2} + \qty{1.75}{}\,\frac{1-\varepsilon}{\varepsilon^3}\,\frac{\rho\,u_0^2}{d_\mathrm{p}} . $$ {#eq:pum-ergun}

Đây là một *công thức thực nghiệm*. Nó dành cho những tầng hạt có các hạt gần cùng cỡ và gần tròn, trong một cái bình rộng bằng nhiều hạt. Chúng tôi chưa đọc bài viết năm 1952, nên không nói được độ tản của nó. Hãy tin nó như tin giản đồ cho ống nhám, sai một phần mười hoặc hơn, và tin ít hơn nữa nếu $\varepsilon$ là số đoán.

Hãy so nó với mô hình. Thay cho 72 là 150, vậy lối quanh co đắt gấp đôi lối thẳng. Còn $3f/4 = 1{,}75$ nghĩa là $f = 2{,}3$. Con số này gấp một trăm lần hệ số ma sát của một cái ống tốt. Chẳng có gì lạ: trong tầng hạt, cứ sau vài phần mười milimét nước lại đập vào một hạt mới.

## Hai phần {#sec:pum-two-parts}

::: figure fig:pum-ergun-two-parts {fig=t2-06-ergun-two-parts width=1}
Hai phần của @eq:pum-ergun cho tầng hạt 1 mm với nước. Ở tốc độ nhỏ, phần có độ nhớt gần như là tất cả. Phần có khối lượng riêng tăng theo bình phương và vượt lên ở 5 cm/s. Cả hai trục đi theo luỹ thừa của mười.
:::

Phần thứ nhất chứa độ nhớt và tăng theo tốc độ. Đó là dòng chảy êm của Chương 2. Phần thứ hai chứa khối lượng riêng và tăng theo bình phương tốc độ. Đó là những khối chất lỏng đập vào hạt. Trong ống, từ phần này sang phần kia có một bước nhảy. Trong tầng hạt thì chuyển êm hơn, vì các lối đi không đổi cùng một lúc (@fig:pum-ergun-two-parts).

Phần nào đáng kể? Hãy chia phần thứ hai cho phần thứ nhất, và còn lại số Reynolds của hạt:
$$ \frac{\text{phần thứ hai}}{\text{phần thứ nhất}} = \frac{\qty{1.75}{}}{150}\times\frac{\rho\,u_0 d_\mathrm{p}}{\eta(1-\varepsilon)} . $$ {#eq:pum-ratio}
Nếu $\rho u_0d_\mathrm{p}/\eta$ nhỏ hơn khoảng 1 thì chỉ phần thứ nhất là đáng kể. Trong lòng đất hầu như lúc nào cũng vậy. Ở đó lưu lượng tỉ lệ với áp suất, và vì thế các nhà địa chất có một định luật đơn giản đến thế cho nước ngầm.

::: example ex:pum-sand-filter (Một bộ lọc cát)
Nước trong 20 °C đi xuống với $u_0 = 5$ mm/s qua 1 m hạt có $\varepsilon = 0{,}40$. Với hạt 1 mm thì $\Delta p$ bằng bao nhiêu?

*Phần thứ nhất.* $150\times\dfrac{0{,}60^2}{0{,}40^3}\times\dfrac{0{,}0010\times0{,}005}{(0{,}001)^2} = 4200$ Pa. *Phần thứ hai.* $1{,}75\times\dfrac{0{,}60}{0{,}40^3}\times\dfrac{998\times0{,}005^2}{0{,}001} = 410$ Pa.

| Hạt | phần thứ nhất | phần thứ hai | tổng |
| ---: | ---: | ---: | ---: |
| 0,5 mm | 16,9 kPa | 0,8 kPa | 17,7 kPa |
| 1 mm | 4,2 kPa | 0,4 kPa | 4,6 kPa |
| 5 mm | 0,17 kPa | 0,08 kPa | 0,25 kPa |

*Nhìn lại.* Nước đứng cao 1 m trên tầng hạt cho 9,8 kPa. Chừng ấy đẩy nước qua hạt 1 mm thừa gấp đôi, nhưng không đủ cho hạt 0,5 mm. Những bộ lọc chạy nhanh của nhà máy nước dùng cát 0,5 đến 1,0 mm, dày 0,6 đến 1,2 m [@wikipediarapidfilter2026].
:::

::: figure fig:pum-small-grain-large-price {fig=t2-06-small-grain-large-price width=1}
Áp suất cho 1 m tầng hạt theo cỡ hạt, với nước đi 5 mm/s. Hạt nhỏ đi một nửa thì áp suất gấp bốn, chừng nào phần thứ nhất còn là chính. Cả hai trục đi theo luỹ thừa của mười.
:::

Hạt nhỏ đi một nửa, áp suất gấp bốn (@fig:pum-small-grain-large-price). Đó là chỗ khác nhau giữa bãi cát và đất sét. Hạt sét nhỏ hơn hạt cát khoảng vài trăm lần, nên với cùng lưu lượng, áp suất sẽ lớn hơn khoảng vài chục nghìn lần. Nhưng hạt nhỏ có nhiều bề mặt hơn và giữ được nhiều cặn hơn. Vì thế bộ lọc nào cũng là một cuộc mặc cả giữa nước sạch và áp suất, và một thiết bị phản ứng chứa hạt xúc tác cũng vậy.

Có một câu trả lời đã cũ cho cuộc mặc cả này: cứ chậm. Bộ lọc cát *chậm* mỗi giờ chỉ cho 200 đến 400 L qua mỗi mét vuông, tức là 0,1 mm/s [@wikipediaslowfilter2026]. Ở tốc độ ấy, cát mịn hầu như không tốn áp suất.

## Khoảng trống là quan trọng nhất {#sec:pum-void}

::: figure fig:pum-void-matters {fig=t2-06-void-matters width=1}
Áp suất theo phần thể tích trống, so với tầng hạt có 0,40. Từ 0,40 xuống 0,35, tầng hạt chỉ thấp đi 8 %, còn áp suất cho mỗi mét tăng 1,75 lần.
:::

Hãy nhìn $\varepsilon$ trong phần thứ nhất: $(1-\varepsilon)^2/\varepsilon^3$. Nếu bạn lắc tầng hạt và $\varepsilon$ giảm từ 0,40 xuống 0,35 thì thừa số này tăng từ 5,6 lên 9,9. Tổng cho các hạt 1 mm trong ví dụ tăng 1,74 lần. Trộn lẫn hạt lớn với hạt nhỏ còn tệ hơn, vì hạt nhỏ lấp các khe giữa những hạt lớn. Vậy cỡ hạt thường biết rõ, khoảng trống thì biết lơ mơ, mà chính khoảng trống lại quan trọng. Nếu có thể, hãy đo nó: đổ hạt khô đầy một cái xô, rót nước vào cho đến khi nước lên đến mặt, và xem đã rót vào bao nhiêu.

::: check chk:a-bed-of-grains
1. Lưu lượng qua một tầng cát mịn tăng gấp đôi. Áp suất tăng bao nhiêu lần? Còn trong một tầng đá to có dòng chảy nhanh thì sao?
2. Một tầng có hạt 0,2 mm. Một tầng khác có hạt 0,6 mm và cùng $\varepsilon$. Dòng chảy chậm đi qua cả hai với cùng áp suất. Hai lưu lượng so với nhau thế nào?
3. Trong bộ lọc, cặn đọng lại giữa các hạt. Con số nào trong @eq:pum-ergun bị thay đổi nhiều nhất?
:::
