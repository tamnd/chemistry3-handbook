---
title: Đi lên, rơi xuống, và bị gọi xuống
source: content/P5-molecular-spectroscopy/01-what-can-a-molecule-do-with-light/04-up-down-and-pushed-down.md
source_hash: df38aed4
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu mươi gói đang ở trong chất khí, và sáu mươi phân tử đang ở tầng trên. Bây giờ chúng làm gì? Chúng không thể ở đó mãi, nếu không thì sau một lúc chất khí sẽ đầy, và chỗ khuyết trong ánh sáng sẽ khép lại.

Chúng đi xuống. Nhiều phân tử trao năng lượng cho một láng giềng trong một cú va chạm, và khi ấy chất khí ấm lên một chút. Những phân tử khác trả năng lượng lại dưới dạng ánh sáng. Để làm việc ấy có hai con đường, và một trong hai lạ đến mức không ai đi tìm nó, cho đến khi Einstein cần nó cho một phép tính vào năm 1916 [@wikipediaeinsteincoefficients2026].

## Ba điều giữa hai mức {#sec:wlt-three-things}

::: figure fig:wlt-three-ways {fig=p5-01-three-ways width=1}
Tất cả những gì ánh sáng và hai mức có thể làm với nhau. Trái: một gói đến, và phân tử đi lên. Giữa: phân tử tự rơi và cho ra một gói. Phải: một gói đến, phân tử rơi, và hai gói đi tiếp.
:::

Con đường thứ nhất bạn đã biết. Đó là sự hấp thụ.

::: definition def:wlt-spontaneous-emission (Phát xạ tự phát) {lean="none: một định nghĩa"}
Một phân tử ở trạng thái trên có thể rơi xuống trạng thái dưới khi quanh nó không có ánh sáng nào, và nó cho ra một photon. Đó là **phát xạ tự phát**, ánh sáng tự phát ra. Con số $A_{ul}$ nói chuyện ấy xảy ra thường đến đâu: nó là phần của số phân tử ở tầng trên rơi xuống theo cách này trong mỗi giây.
:::

Hai chữ nhỏ dưới $A$ chỉ trạng thái trên và trạng thái dưới, theo thứ tự ấy. Không ai nói được một phân tử sẽ rơi *lúc nào*, chỉ nói được khả năng nó rơi trong giây kế tiếp, giống như với một nguyên tử phân rã. Photon có thể bay đi theo hướng nào cũng được.

::: definition def:wlt-stimulated-emission (Phát xạ cưỡng bức) {lean="none: một định nghĩa"}
Một photon vừa khớp cũng có thể làm một phân tử ở trạng thái *trên* rơi xuống. Phân tử cho ra một photon thứ hai, còn photon thứ nhất bay tiếp. Đó là **phát xạ cưỡng bức**, ánh sáng do ánh sáng gọi ra. Photon mới có cùng năng lượng với photon đã gọi nó, và đi cùng một hướng [@wikipediastimulatedemission2026].
:::

Ánh sáng được gọi ra là điều ngược hẳn với hấp thụ. Trong trường hợp này chùm sáng thiếu một gói, trong trường hợp kia nó thừa ra một gói. Không máy nào đặt sau ống nói được photon nào là photon đầu và photon nào là photon thứ hai (@fig:wlt-called-light-goes-along).

::: figure fig:wlt-called-light-goes-along {fig=p5-01-called-light-goes-along width=1}
Sáu phân tử ở tầng trên, hai lần. Ở trên, chúng tự rơi, và các photon bay đi đâu cũng được. Ở dưới, ánh sáng từ bên trái gọi chúng xuống, và các photon mới đi cùng với nó.
:::

## Đám đông ở dưới quyết định {#sec:wlt-the-crowd-below}

Ánh sáng không hỏi phân tử đang đứng ở bậc nào. Nếu gói khớp, nó đẩy phân tử ở dưới lên và đẩy phân tử ở trên xuống, và với hai trạng thái đơn lẻ, nó làm cả hai việc giỏi như nhau. (Mục sau cho thấy không thể khác được.) Vậy chùm sáng mất một gói cho mỗi phân tử đi lên, và nhận lại một gói cho mỗi phân tử bị gọi xuống.

::: figure fig:wlt-why-the-crowd-below-decides {fig=p5-01-why-the-crowd-below-decides width=1}
Mười phân tử ở dưới, hai phân tử ở trên, và ánh sáng cho mỗi phân tử cùng một cơ hội. Năm phân tử đi lên và một đi xuống. Chùm sáng đã mất bốn gói. Nếu ở trên đông bằng ở dưới thì nó không mất gói nào.
:::

Vì vậy, chỗ khuyết mà bạn thấy thật ra là một hiệu số:

$$ \text{số gói bị mất} \;\propto\; N_\mathrm{lower} - N_\mathrm{upper}. $$ {#eq:wlt-net}

Hãy đặt các con số của những mục trước vào đó.

- Với dao động của CO ở 298 K, trạng thái trên trống. Ánh sáng chỉ làm mỗi một việc là nâng lên.
- Với bậc quay thứ nhất, trạng thái trên đầy bằng 98 phần trăm trạng thái dưới. Trong mỗi 100 gói bị lấy, 98 gói được trả lại, và vạch là do phần nhỏ còn lại làm ra. Vạch này mạnh lên khi chất khí *lạnh hơn*.
- Khi ở trên đông hơn ở dưới, hiệu số đổi dấu. Chùm sáng *mạnh lên* trên đường đi.

Nhiệt không bao giờ làm được điều cuối cùng, vì thừa số Boltzmann luôn nhỏ hơn một. Bạn cần một mẹo. Năm 1953, ba người ở Đại học Columbia tại New York, Charles Townes, James Gordon và Herbert Zeiger, đã có một mẹo [@wikipediamaser2026]. Họ lấy ammonia (amoniac). Mức thấp nhất của nó tách thành một cặp, cách nhau 0,80 cm⁻¹, vì nitơ có thể ở một trong hai phía của ba hydrogen (hiđro) (@sec:box-two-wells). Trong một bình ở 298 K, cứ 1000 phân tử của cặp này thì 501 ở trạng thái dưới và 499 ở trạng thái trên. Như thế là gần đều, mà vẫn sai chiều. Vậy là họ cho một chùm phân tử đi qua một điện trường, và điện trường ấy chỉ cho những phân tử ở trạng thái trên đi tiếp vào một cái hộp kim loại. Trong hộp, một chút ánh sáng 24,0 GHz gọi những phân tử đầu tiên xuống, ánh sáng của chúng gọi thêm phân tử nữa, và cái hộp bắt đầu hát. Bài báo năm 1954 mang nhan đề "Molecular Microwave Oscillator and New Hyperfine Structure in the Microwave Spectrum of NH₃" [@gordon1954]. Cỗ máy được đặt tên là *maser*, nghĩa là vi sóng mạnh lên nhờ ánh sáng được gọi ra. Với ánh sáng khả kiến, chính ý tưởng ấy là laser.

## Hai con đường đi xuống có liên quan gì với nhau {#sec:wlt-balance}

Một phân tử ở tầng trên rơi xuống vì bị gọi nhiều đến đâu, và tự rơi nhiều đến đâu? Để trả lời, bạn không cần biết gì về phân tử. Bạn chỉ cần một cái hộp kín có cùng một nhiệt độ ở mọi chỗ.

::: derivation der:wlt-einstein (Ánh sáng được gọi ra và ánh sáng tự phát) {lean="none: một lập luận về các tốc độ, đi từ thừa số Boltzmann"}
Hãy lấy những phân tử có hai trạng thái đơn lẻ, đặt trong một cái hộp kín. Vách hộp, chất khí và ánh sáng trong hộp có nhiệt độ $T$. Hãy đợi đến khi không còn gì thay đổi nữa.

*Ba dòng.* Trong mỗi giây, một phân tử ở dưới đi lên với một khả năng tăng tỉ lệ với ánh sáng, nên ta viết nó là $B\rho$. Ở đây $\rho$ nói trong hộp có bao nhiêu ánh sáng vừa khớp, còn $B$ thuộc về phân tử. Một phân tử ở trên bị gọi xuống với khả năng $B'\rho$, và tự rơi với khả năng $A$.

*Sự cân bằng.* Số phân tử đi lên bằng số phân tử đi xuống (@fig:wlt-balance-of-einstein):
$$ N_l\,B\rho = N_u\,(A + B'\rho). $$ {#eq:wlt-balance}

*Lần dùng thứ nhất: một cái hộp nóng bao nhiêu tuỳ ý.* Khi $T$ tăng mãi, ánh sáng cũng tăng mãi, và bên cạnh $B'\rho$ ta có thể quên $A$ đi. Cùng lúc ấy $N_u/N_l$ tiến đến một. Vậy $B = B'$. Nhưng $B$ và $B'$ thuộc về phân tử và không biết gì về nhiệt độ. Nếu chúng bằng nhau trong hộp nóng thì chúng luôn luôn bằng nhau. Ánh sáng gọi xuống cũng giỏi như nâng lên.

*Lần dùng thứ hai: hộp nào cũng được.* Bây giờ $N_u/N_l = \mathrm{e}^{-x}$ với $x = h\nu/kT$. Hãy chia phương trình cân bằng cho $N_u$:
$$ \mathrm{e}^{x} B\rho = A + B\rho, \quad\text{nên}\quad \frac{B\rho}{A} = \frac{1}{\mathrm{e}^{x} - 1}. $$ {#eq:wlt-called-over-free}
Bên trái là số phân tử mà ánh sáng gọi xuống, tính cho mỗi phân tử tự rơi. Bên phải không có gì ngoài cỡ của gói và nhiệt độ.
:::

::: figure fig:wlt-balance-of-einstein {fig=p5-01-balance-of-einstein width=1}
Ba dòng giữa hai mức, trong một cái hộp có cùng một nhiệt độ. Bề rộng của mỗi mũi tên là độ lớn của dòng. Vẽ cho $x = \ln 2$: khi ấy cứ một phân tử bị gọi xuống thì có một phân tử tự rơi.
:::

Kết quả không cần biết đó là phân tử nào. Nó có thể là một chất khí, một chất nhuộm hay một kim loại trong ngọn đèn. Vì thế bỏ công như vậy là đáng.

::: example ex:wlt-by-itself-or-called (Tự rơi hay bị gọi?)
Các phân tử đã được nâng lên nằm trong một căn phòng tối ở 298 K. "Tối" nghĩa là chỉ có nhiệt của các bức tường phát ra ánh sáng. Chúng đi xuống bằng ánh sáng theo con đường nào, (a) từ bậc quay thứ nhất của CO, 3,845 cm⁻¹, (b) từ dao động uốn của CO₂, 667 cm⁻¹?

*(a)* $x = 3{,}845/207{,}1 = 0{,}01856$, và $1/(\mathrm{e}^{0{,}01856} - 1) = 53$. Cứ mỗi phân tử tự rơi thì ánh sáng gọi xuống 53 phân tử. Với vi sóng, một căn phòng tối là một nơi sáng.

*(b)* $x = 3{,}220$, và $1/(\mathrm{e}^{3{,}220} - 1) = 0{,}042$. Trong 25 phân tử, một phân tử bị gọi, những phân tử khác tự rơi.

Hãy nhìn lại lần thứ hai: với $x$ nhỏ, kết quả phải gần $1/x$ bớt đi một nửa. $1/0{,}01856 = 53{,}9$, và bớt một nửa thì còn 53,4. Với $x$ lớn, kết quả phải gần $\mathrm{e}^{-x} = 0{,}040$, và đúng thế.
:::

::: figure fig:wlt-called-over-free {fig=p5-01-called-over-free width=1}
Số photon được gọi ra cho mỗi photon tự phát trong một căn phòng 298 K, tính từ @eq:wlt-called-over-free. Hai chấm là hai vạch của ví dụ. Ở 144 cm⁻¹, hai con đường được đi nhiều như nhau.
:::

Ở 144 cm⁻¹, tức là $\ln 2$ nhân với 207, hai con đường được đi nhiều như nhau. Dưới con số ấy, trong xứ sở của chuyển động quay, ánh sáng được gọi ra làm chủ. Trên con số ấy, trong xứ sở của dao động và của electron, các phân tử trong ánh sáng của một căn phòng tự rơi. Chúng đợi bao lâu trước khi rơi thì Chương 2 kể.

## Ánh sáng gấp mười {#sec:wlt-more-light}

Hãy trở lại điều dự đoán ở trang mở đầu. Chất khí lấy 60 trong mỗi 100 photon ở 2172,76 cm⁻¹. Rồi đèn sáng gấp mười, và sau đó ánh sáng đổi sang 2174,5 cm⁻¹.

*Ngọn đèn sáng hơn.* Số photon đến nhiều gấp mười, và chất khí lấy số photon nhiều gấp mười. Mỗi photon gặp cùng một đám đông phân tử ở trạng thái dưới, và có cùng một cơ hội đi lọt như trước. Vậy tỉ lệ vẫn thế: 60 trong mỗi 100. Trên một đường cong vẽ tỉ lệ, không có gì xảy ra cả.

*Màu khác.* 2174,5 nằm giữa hai răng của chiếc lược. Răng gần nhất ở mỗi bên cách đó hơn 1,7, mà một răng chỉ rộng khoảng 0,005. Không cặp trạng thái nào của phân tử có khoảng cách ấy. Chất khí lấy khoảng 0 trong 100, và đèn sáng đến đâu cũng mặc. **Câu trả lời B đúng.**

Nếu bạn chọn A, có lẽ bạn đã nghĩ rằng chất khí chỉ có một số chỗ nhất định và chẳng mấy chốc sẽ đầy. Nếu bạn chọn C hoặc D, có lẽ bạn đã nghĩ rằng nhiều ánh sáng hơn thì đẩy mạnh hơn. Nhưng photon đến từng cái một, và mỗi phân tử thấy một gói chứ không thấy cả chùm sáng. **Màu quyết định ánh sáng có bị lấy hay không. Độ sáng quyết định bao nhiêu lần.** Một ngọn đèn yếu đúng loại thắng một ngọn đèn mạnh sai loại, và bạn đã gặp chuyện này với kim loại và electron (@sec:lin-weak-lamp-wins).

::: figure fig:wlt-check-more-light {fig=p5-01-check-more-light width=1}
Dùng cho câu hỏi 3. Cùng một chất khí, và hai ngọn đèn. Cặp đường cong nào đi với nhau?
:::

Có giới hạn nào không? Có một giới hạn, và nó nằm trong @eq:wlt-net. Nếu ánh sáng mạnh đến mức nâng các phân tử lên nhanh hơn chúng đi xuống, trạng thái trên sẽ đầy dần. Hiệu số nhỏ lại, và chất khí lấy một phần nhỏ hơn. Đèn thường hầu như không bao giờ làm được thế. Laser thì được, và Tập A9 dùng điều ấy. Trong ánh sáng mạnh, chất khí *trong hơn* chứ không tối hơn, còn ánh sáng sai màu thì vẫn đi qua.

::: check chk:up-down-and-pushed-down
1. Trong @fig:wlt-why-the-crowd-below-decides, chùm sáng sẽ mất hay được bao nhiêu gói khi có sáu phân tử ở dưới và sáu ở trên? Còn khi có hai ở dưới và mười ở trên?
2. Vì sao nhiệt không bao giờ làm ra một maser?
3. @fig:wlt-check-more-light có hai hình: ánh sáng ở sau ống, và phần ánh sáng đi qua. Một ngọn đèn sáng gấp đôi thay đổi điều gì trong mỗi hình?
4. Một nhà thiên văn tìm thấy một đám mây khí ở 10 K. Các phân tử CO đã được nâng lên trong đó tự rơi hay vì ánh sáng gọi chúng, nếu ở đó chỉ có ánh sáng của 10 K? Hãy dùng $kT/hc = 6{,}95$ cm⁻¹ và vạch ở 3,845 cm⁻¹.
:::
