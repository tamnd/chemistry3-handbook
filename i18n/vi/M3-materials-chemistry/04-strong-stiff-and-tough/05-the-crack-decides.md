---
title: Vết nứt quyết định
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/05-the-crack-decides.md
source_hash: 31736e63
translator: agent:vi-2026-12
reviewed_by: ""
---
Cửa kính có vết nứt vẫn còn trong khung. Ứng suất ở đầu vết nứt cao khủng khiếp, mà kính chẳng bận tâm. Griffith có cùng câu đố ấy trên bàn làm việc, và ông hỏi theo cách khác. Không phải "ứng suất lớn bao nhiêu?", mà là "*nếu vết nứt dài ra thì ai trả tiền?*"

## Hai cuốn sổ {#sec:tou-two-accounts}

Một vết nứt lớn lên thì tạo ra bề mặt mới, mà bề mặt tốn năng lượng. Năng lượng ấy phải đến từ đâu đó. Hãy nhìn tấm kính. Nó đang bị kéo, vậy nó là một lò xo đã nạp, với $\sigma^2/2E$ trong mỗi mét khối @eq:tou-spring-energy. Khi vết nứt mở ra, phần kính bên cạnh không còn bị kéo qua khe được nữa. Phần lò xo ấy chùng xuống và trả lại năng lượng của nó.

Vậy có hai cuốn sổ. Mỗi cuốn tăng ra sao theo chiều dài của vết nứt?

*Phần chi.* Vết nứt dài $2a$, và tấm dày $t$. Gọi $G_\mathrm{c}$ là năng lượng mà một mét vuông vết nứt tốn. Hoá đơn là $2a\,t\,G_\mathrm{c}$. Dài gấp đôi thì tốn gấp đôi.

*Phần thu.* Vùng chùng xuống ăn vào tấm một đoạn xấp xỉ chiều dài vết nứt. Vậy hãy lấy một cái đĩa bán kính $a$. Thể tích của nó là $\pi a^2t$, và với $\sigma^2/2E$ trong mỗi mét khối, nó trả lại khoảng $\pi a^2t\,\sigma^2/2E$. Dài gấp đôi thì thu gấp *bốn*.

::: figure fig:tou-energy-of-a-crack {fig=m3-04-energy-of-a-crack width=1}
Phần chi và phần thu của một vết nứt trong kính bị kéo với 50 MPa. Tổng có một cái đỉnh. Bên trái đỉnh, dài thêm thì tốn nhiều hơn thu. Bên phải đỉnh, vết nứt tự nuôi được mình.
:::

Một đường thẳng và một parabol: lúc đầu đường thẳng thắng, còn cuối cùng thì parabol thắng. Toàn bộ bí mật của @fig:tou-energy-of-a-crack chỉ có thế. Vết nứt ngắn không đủ tiền để lớn. Vết nứt dài thì mỗi bước thu nhiều hơn chi, và nó chạy.

::: derivation der:tou-griffith (Dài đến đâu là quá dài?)
Cái đĩa của ta là một phỏng đoán. Griffith đã tính phần thu chính xác cho một tấm mỏng, và nó đúng gấp đôi phỏng đoán của ta: $\pi a^2t\,\sigma^2/E$ [@wikipediafracturemechanics2026]. Tổng của hai cuốn sổ là
$$ U(a) = 2a\,t\,G_\mathrm{c} - \frac{\pi a^2\,t\,\sigma^2}{E} . $$

*Đỉnh* nằm ở chỗ độ dốc bằng 0:
$$ \frac{\mathrm{d}U}{\mathrm{d}a} = 2t\,G_\mathrm{c} - \frac{2\pi a\,t\,\sigma^2}{E} = 0 . $$

*Giải ra chiều dài.* Bề dày và thừa số 2 biến mất:
$$ a_\mathrm{c} = \frac{E\,G_\mathrm{c}}{\pi\sigma^2} . $$ {#eq:tou-griffith}

*Hoặc đặt những gì thuộc về tải ở một bên* và những gì thuộc về vật liệu ở bên kia:
$$ \sigma\sqrt{\pi a} = \sqrt{E\,G_\mathrm{c}} . $$ {#eq:tou-balance}
:::

*Đọc nó.* Bên phải chỉ có những con số của vật liệu. Bên trái có ứng suất và chiều dài vết nứt, và chỉ sự kết hợp của chúng là đáng kể. Vết nứt dài gấp bốn thì ứng suất mà chi tiết chịu được còn một nửa. Griffith đã rạch vết nứt vào kính rồi kéo, và lần nào tích của ứng suất với căn của chiều dài cũng gần như nhau [@wikipediafracturemechanics2026].

## Một con số cho vật liệu {#sec:tou-toughness}

::: definition def:tou-fracture-toughness (Độ dai phá huỷ) {lean="none: định nghĩa của một đại lượng đo được"}
Với một vết nứt có nửa chiều dài $a$ trong một tấm rộng chịu ứng suất $\sigma$, ta viết
$$ K = \sigma\sqrt{\pi a} . $$ {#eq:tou-k}
Vết nứt chạy khi $K$ đạt đến **độ dai phá huỷ** $K_\mathrm{Ic}$ của vật liệu. Con số này đi cùng với năng lượng mà một vết nứt tốn:
$$ K_\mathrm{Ic}^2 = E\,G_\mathrm{c} . $$ {#eq:tou-k-and-g}
:::

Đơn vị trông lạ: MPa m$^{1/2}$, một ứng suất nhân với căn của một chiều dài. Rồi bạn sẽ quen. Chữ số La Mã nhỏ chỉ cách mở vết nứt đơn giản nhất: kéo thẳng hai mặt ra xa nhau.

Thêm một lời dặn cho người làm việc trung thực. Ở một chi tiết không phải là tấm rộng, còn có một hệ số tính đến hình dạng. Với một vết nứt đi vào từ mép, có *chiều sâu* $a$, hệ số ấy lớn hơn 1 một chút. Trong chương này ta cho nó bằng 1.

::: example ex:tou-crack (Vết nứt mà một chi tiết sống chung được)
*Câu hỏi.* Một tấm kính và một tấm hợp kim nhôm bị kéo. Kính có $K_\mathrm{Ic}\approx\qty{0.75}{MPa.m^{1/2}}$. Với nhôm, bảng cho từ 14 đến 28, và ta lấy 24 [@wikipediafracturetoughness2026]. Các con số này để định hướng. Chúng cho biết vết nứt vào cỡ nào, và không ai xây gì bằng chúng. Vết nứt được phép dài bao nhiêu?

*Đảo phương trình lại.* Từ @eq:tou-k, $a = \dfrac{1}{\pi}\Bigl(\dfrac{K_\mathrm{Ic}}{\sigma}\Bigr)^2$.

*Kính* ở 50 MPa: $0{,}75/50 = 0{,}015$, bình phương là 0,000225, chia cho $\pi$: $\qty{0.000072}{m} = \qty{72}{µm}$. Đó là một vết xước mà bạn không nhìn thấy.

*Nhôm* ở 274 MPa, chỗ thanh thứ nhất của lớp học bắt đầu chảy: $24/274 = 0{,}0876$, bình phương là 0,00767, chia cho $\pi$: 2,4 mm.

*Nhìn lại.* Nhôm chịu ứng suất gấp năm lần *và* một vết nứt dài gấp ba mươi lần. Một vết xước một phần mười milimét là tai hoạ với tấm kính, và chẳng là gì với tấm nhôm.
:::

Còn cửa kính trong khung? Với vết nứt 20 mm và 1 MPa, @eq:tou-k cho $K = 1\times\sqrt{\pi\times0{,}010} = \qty{0.18}{MPa.m^{1/2}}$. Đó là một phần tư của mức mà kính cần. Vết nứt đứng yên, và câu đố của @sec:tou-riddle đã được giải. Nhưng đừng tin nó: một cơn gió giật, một cánh cửa đóng sầm, hoặc chỉ cần thời gian cũng có thể là đủ (@sec:tou-look-ahead).

::: figure fig:tou-crack-against-stress {fig=m3-04-crack-against-stress width=1}
Vết nứt lớn nhất còn đứng yên, tính từ @eq:tou-k. Trên các trục này, vật liệu nào cũng là một đường thẳng, và độ dai của nó chỉ dời đường ấy đi. Độ dai lấy từ một bảng dùng để định hướng [@wikipediafracturetoughness2026].
:::

## Một vết nứt tốn bao nhiêu? {#sec:tou-cost-of-a-crack}

::: example ex:tou-energy (Kính và kim loại trả giá khác nhau)
*Câu hỏi.* Một mét vuông vết nứt tốn bao nhiêu năng lượng?

*Đảo @eq:tou-k-and-g lại:* $G_\mathrm{c} = K_\mathrm{Ic}^2/E$.

*Kính:* $(0{,}75\times10^6)^2/(70\times10^9) = \qty{8}{J/m^2}$.

*Hợp kim nhôm:* $(24\times10^6)^2/(70\times10^9) = \qty{8200}{J/m^2}$.

*Thép* có 50 MPa m$^{1/2}$ và 200 GPa: 12 500 J/m².

*Nhìn lại.* Kính và nhôm có cùng môđun. Nhưng vết nứt trong kim loại tốn gấp một *nghìn* lần.
:::

Đó có phải là năng lượng bề mặt không? Hai mặt kính mới cộng lại tốn khoảng 2 J/m² [@wikipediafracturemechanics2026]. Vậy kính đã trả nhiều hơn hoá đơn bề mặt một chút. Trong kim loại, bề mặt chỉ là một phần nghìn của hoá đơn, và gần như toàn bộ năng lượng đi vào chỗ khác. Vào đâu? Ở đầu vết nứt, ứng suất cao hơn giới hạn chảy rất nhiều. Kim loại ở đó làm đúng việc của một kim loại. Nó chảy. Các hàng nguyên tử trượt, đầu nhọn trở nên tròn, và mỗi bước của vết nứt phải kéo theo một mẩu kim loại cho đến khi mẩu ấy đứt. Irwin và các đồng nghiệp đã thấy điều này vào thời Chiến tranh thế giới thứ hai, và đưa nó vào sổ tính [@wikipediafracturemechanics2026].

Vậy trong kim loại, vết nứt bị chặn lại vì kim loại *không quá bền*. Nếu bạn làm một thứ thép cứng thêm, giới hạn chảy của nó tăng, vùng chảy ở đầu vết nứt nhỏ lại, và độ dai thường giảm. Cái giũa thì cứng, và nó gãy đánh rắc.

::: remark rem:tou-yield-or-crack (Điều gì đến trước?)
Một thanh không có vết nứt bắt đầu chảy ở $\sigma_\mathrm{y}$. Một vết nứt chạy ở $K_\mathrm{Ic}$. Cả hai xảy ra ở cùng một ứng suất khi
$$ a^\ast = \frac{1}{\pi}\Bigl(\frac{K_\mathrm{Ic}}{\sigma_\mathrm{y}}\Bigr)^2 . $$
Vết nứt ngắn hơn thế thì vô hại: kim loại nhượng bộ trước, và bạn *nhìn thấy* điều đó. Với nhôm ở trên, $a^\ast$ là 2,4 mm. Với một thứ thép có 50 MPa m$^{1/2}$ và giới hạn chảy 390 MPa, nó là 5,2 mm. Ở gần $a^\ast$, phương trình đơn giản của ta không còn chính xác, vì khi ấy vùng chảy ăn sâu vào chi tiết.
:::

## Những sợi của Griffith {#sec:tou-griffiths-threads}

Bây giờ ta đọc được những con số lạ ở đầu chương. Đây là cả hai mươi con số.

::: figure fig:tou-griffiths-fibres {fig=m3-04-griffiths-fibres width=1}
Độ bền của thuỷ tinh theo bề dày của nó, do Griffith đo [@griffith1921], theo bản in lại trong [@katz2000]. Cả hai trục chia theo luỹ thừa của mười.
:::

Nếu thuỷ tinh không có độ bền của riêng nó mà chỉ có độ dai, thì mỗi độ bền là một *tin nhắn về một vết nứt*.

::: example ex:tou-fibre (Đọc vết nứt từ độ bền)
*Câu hỏi.* Chiếc que 1,02 mm gãy ở 172 MPa, còn sợi mảnh nhất, 3,3 µm, ở 3385 MPa. Vết nứt tệ nhất trong mỗi thứ sâu bao nhiêu?

*Chiếc que:* $a = \dfrac{1}{\pi}\Bigl(\dfrac{0{,}75}{172}\Bigr)^2 = \qty{6.1e-6}{m}$, sáu phần nghìn milimét.

*Sợi mảnh:* $a = \dfrac{1}{\pi}\Bigl(\dfrac{0{,}75}{3385}\Bigr)^2 = \qty{1.6e-8}{m}$, tức là 16 nm. Đó là một hàng khoảng sáu mươi nguyên tử.

*Nhìn lại.* Hãy so với bề dày. Trong chiếc que, vết nứt chiếm 0,6 phần trăm bề dày, trong sợi mảnh là 0,5 phần trăm. Một sợi 3,3 µm *không thể* có một vết nứt 6 µm. Nó bền vì trong nó không có chỗ cho một lỗi lớn.
:::

::: figure fig:tou-thin-means-short {fig=m3-04-thin-means-short-cracks width=1}
Một chiếc que và một sợi mảnh, cùng với vết nứt mà mỗi độ bền kể ra. Tỉ lệ của hai bức hình khác nhau ba trăm lần.
:::

Hãy thử ý này trên cả dãy. Nếu vết nứt tệ nhất luôn chiếm cùng một tỉ phần của bề dày $d$, thì $\sigma\propto1/\sqrt d$, và các điểm phải nằm trên một đường thẳng có hệ số góc $-\tfrac12$. Đường tốt nhất qua cả hai mươi điểm có hệ số góc $-0{,}59$, và nếu bỏ chiếc que ra thì là $-0{,}73$. Vậy các sợi được lợi nhiều hơn ý này nói một chút. Với @lab:tou-griffith-fibres, bạn tự tìm ra được điều đó.

::: note {for=history}
Griffith làm việc với những mẩu thuỷ tinh ngắn trong không khí của căn phòng, và ông thấy các sợi yếu đi khi để lâu. Một người đọc lại bảng của ông sau này ngạc nhiên vì độ bền leo lên đều đến thế. Các sợi thuỷ tinh làm cẩn thận thì hoặc không có hư hại nào, và khi ấy chúng bền, dù dày hay mảnh, hoặc đã bị chạm vào và yếu. Có lẽ những sợi năm xưa đã bị lão hoá [@katz2000]. Quy tắc "mảnh thì bền" nói về việc có bao nhiêu hư hại, chứ không nói về một sức mạnh của những thứ nhỏ.
:::

## Nhìn về phía trước {#sec:tou-look-ahead}

Sổ tính của ta biết hai câu trả lời: vết nứt đứng yên hoặc nó chạy. Đời thật có câu thứ ba. Trong không khí ẩm, nước giúp cắt các liên kết ở đầu vết nứt trong kính, và dưới một tải lặp đi lặp lại, vết nứt trong kim loại mỗi lần nhích một bước tí xíu. Khi ấy, một vết nứt hôm thứ hai còn đủ ngắn thì một năm sau đã quá dài. Chương 13 nói về chuyện đó.

::: figure fig:tou-check-which-crack {fig=m3-04-check-which-crack width=1}
Cho câu tự kiểm tra 1. Ba tấm cùng một hợp kim, mỗi tấm có một vết nứt.
:::

::: check chk:tou-the-crack-decides
1. Trong các tấm A, B và C ở @fig:tou-check-which-crack, tấm nào giữ được? Trong những tấm giữ được, tấm nào gần giới hạn của nó nhất?
2. Một vết nứt trong tấm kính lớn lên thành dài gấp bốn. Ứng suất mà tấm kính chịu được giảm đi bao nhiêu lần?
3. Vì sao bề dày của tấm biến mất trong @der:tou-griffith? Hãy nói bằng lời, không dùng phương trình.
:::
