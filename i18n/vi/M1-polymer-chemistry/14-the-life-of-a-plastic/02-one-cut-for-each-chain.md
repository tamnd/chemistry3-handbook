---
title: Mỗi mạch một nhát cắt
source: content/M1-polymer-chemistry/14-the-life-of-a-plastic/02-one-cut-for-each-chain.md
source_hash: ab8dae36
translator: agent:vi-2026-12
reviewed_by: ""
---

Chiếc kẹp trên dây phơi không mất vị khách nào, và không mất khối lượng nào mà bạn cân được. Nó mất những *liên kết*. Phải bao nhiêu liên kết đứt thì một chiếc kẹp mới gãy? Hãy đoán trước. Một nửa? Một phần mười?

## Một nhát cắt làm thành hai {#sec:lif-one-cut}

::: definition def:lif-chain-scission (Sự cắt mạch) {lean="none: một định nghĩa"}
**Sự cắt mạch** là một phản ứng làm đứt một liên kết trong mạch chính, khiến một mạch thành hai.
:::

Đó là chữ của các nhà hoá học cho một nhát cắt. Có hai kiểu. Một mạch có thể mất từng đơn vị một ở *đầu* của nó, như một chiếc khoá kéo mở ra. Đó là cách của Chương 8 (@def:cei-depolymerization). Hoặc một liên kết đứt ở đâu đó *giữa* mạch, tại một chỗ không ai chọn [@wikipediachainscission2026]. Mặt trời, nước và trục vít của một cái máy phần lớn làm điều thứ hai. Vì vậy chương này nói về những nhát cắt ngẫu nhiên.

Trước hết hãy nghĩ xem một nhát cắt *không* làm gì. Nó thay đổi công thức của chất dẻo ít đến mức không bảng nào cho thấy. Các đơn vị vẫn thế. Khối lượng vẫn thế. Chỉ có số mạch tăng thêm một. Và đó đúng là con số mà quy tắc của cả tập hỏi đến.

::: derivation der:lif-cuts (Định luật của những nhát cắt) {lean="none: một phép đếm mạch"}
Một mẫu có $N$ mạch và khối lượng $m$. Mỗi mạch nhận *trung bình* $q$ nhát cắt. Có mạch không nhận nhát nào, có mạch nhận hai. Khi ấy có $qN$ nhát cắt. Mỗi nhát cắt thêm một mạch, nên sau đó có $N + qN = N(1+q)$ mạch. Khối lượng vẫn là $m$. Trung bình số là khối lượng chia cho số mạch:
$$ M_\mathrm{n}' = \frac{m}{N(1+q)} = \frac{M_\mathrm{n}}{1+q} . $$ {#eq:lif-cuts}
:::

Các nhát cắt nằm ở đâu thì không quan trọng, và lúc trước các độ dài phân tán ra sao cũng không quan trọng. Với định luật này bạn không cần đến ngẫu nhiên. Bạn chỉ đếm.

Bạn có thể lật nó lại: $q = M_\mathrm{n}/M_\mathrm{n}' - 1$. Ai đo trung bình số lúc trước và lúc sau thì biết trong mỗi mạch bao nhiêu liên kết đã đứt, dù không ai nhìn thấy được một liên kết nào trong số đó.

::: example ex:lif-one-cut (Một liên kết trong 1300)
SRM 1475 có $M_\mathrm{n} = \qty{18310}{g/mol}$ [@nbs1475]. Mỗi mạch nhận trung bình một nhát cắt. Bây giờ trung bình số là bao nhiêu? Phần nào của các liên kết trong mạch chính đã đứt?

Với $q = 1$, trung bình là $18\,310/2 = \qty{9155}{g/mol}$. Một nhóm CH₂ có 14,03 g/mol, nên một mạch trung bình có $18\,310/14{,}03 = 1305$ nhóm, và chừng ấy liên kết giữa chúng. Một trong 1305 đã đứt, tức 0,08 phần trăm.

*Nhìn lại.* Một liên kết hỏng trong 1300, và độ dài trung bình còn một nửa. Ai nhìn các liên kết thì nói "còn như mới". Ai đếm các mạch thì nói "hỏng rồi". Cả hai đã nhìn cùng một chiếc túi.
:::

::: example ex:lif-one-in-a-thousand (Một liên kết trong một nghìn)
Bây giờ, trong cùng mẫu ấy, cứ một nghìn liên kết thì đứt một. Các mạch dài bao nhiêu?

Ở đây $q = 1305 \times 0{,}001 = 1{,}305$, và $M_\mathrm{n}' = 18\,310/2{,}305 = \qty{7940}{g/mol}$.

*Nhìn lại.* Hãy lấy một mẫu có mạch ngắn hơn mười lần. Cùng một phần liên kết bị đứt cho $q = 0{,}13$, và trung bình chỉ giảm 12 phần trăm. Mạch dài bị thiệt nhiều hơn, vì chúng có nhiều chỗ để đứt hơn.
:::

::: figure fig:lif-cut-at-random {fig=m1-14-cut-at-random interactive=cut-at-random width=1}
Mười mạch, mỗi mạch 40 hạt. Ngẫu nhiên chọn chỗ của các nhát cắt. Trên màn hình bạn chọn số nhát cắt. Bản in: mười nhát cắt, tức trung bình $q = 1$, nhưng không phải mỗi mạch một nhát.
:::

## Cả hai trung bình {#sec:lif-both-averages}

Bây giờ trung bình số đã dễ. Nhưng dự đoán của bạn lúc đầu còn phải nói Đ ra sao. Để biết điều ấy, chúng ta cần đến ngẫu nhiên.

Hãy nhìn @fig:lif-cut-at-random. Các nhát cắt rơi vào các chỗ chứ không rơi vào các mạch. Một mạch có số liên kết gấp đôi thì nhận số nhát cắt gấp đôi. Vì thế đám đông mất những mạch khổng lồ trước tiên. Một mẫu lúc đầu rộng thì trở nên *hẹp hơn*.

Nhưng một mẫu gồm những mạch bằng nhau cả thì trở nên *rộng hơn*. Từ một độ dài, bạn tạo ra nhiều độ dài: mẩu ngắn, mẩu dài, và vài mạch không bị trúng nhát nào.

Vậy loại mẫu này đi xuống còn loại kia đi lên. Chúng gặp nhau ở đâu? Hãy đi theo một mạch từ một đầu của nó, sau nhiều nhát cắt. Sau mỗi đơn vị là một liên kết. Nó còn nguyên với một xác suất $p$ nào đó, và bị cắt với xác suất $1 - p$. Ở liên kết nào cũng là xác suất ấy, và nó không nhớ gì cả. Bạn đã biết trò may rủi này. Ở Chương 5 nó làm ra đường cong Flory, nơi Đ gần bằng 2. Ở đó các mạch lớn lên nhờ nó. Ở đây chúng rã ra vì nó, và đám đông không thể biết mình đã đến từ phía nào.

::: law law:lif-towards-two (Về phía số hai) {lean="none: trò may rủi của Flory, chạy ngược"}
Những nhát cắt ở chỗ ngẫu nhiên đưa Đ về phía 2, từ trên xuống và từ dưới lên. Một đám đông có đường cong Flory thì giữ đường cong ấy: nó chỉ ngắn đi, và cả hai trung bình giảm cùng một hệ số $1 + q$.
:::

Với những mạch hoàn toàn bằng nhau trước nhát cắt đầu tiên, người ta có thể cộng tất cả các mẩu lại. Khi ấy trung bình khối là
$$ M_\mathrm{w}' = 2\,M_\mathrm{n}\; \frac{\mathrm{e}^{-q} - 1 + q}{q^2} . $$ {#eq:lif-equal-chains}

@fig:lif-one-cut-per-chain cho thấy trường hợp này và hai trường hợp khác.

::: figure fig:lif-one-cut-per-chain {fig=m1-14-one-cut-per-chain interactive=one-cut-per-chain width=1}
Cả hai trung bình và Đ theo số nhát cắt cho mỗi mạch, với những mẫu bắt đầu ở Đ = 1, 2 và 3. Mẫu rộng có hình ngọn đồi mà các nhà hoá học gọi là phân bố Schulz. Trên màn hình bạn dời số nhát cắt từ 0 đến 10. Kết quả tính.
:::

Bây giờ đến dự đoán của bạn. Trung bình số giảm từ 20 000 xuống 10 000 g/mol, với bất cứ mẫu nào. Còn Đ đi từ 3 đến 2,3, tức là *xuống*. (Con số thứ hai này cần biết hình dạng của đám đông ban đầu. Của chúng ta là hình được nêu tên trong lời chú thích. Một đám đông rộng khác, cũng có Đ bằng 3, có thể kết thúc ở 2,1.) Nếu bạn bắt đầu với những mạch bằng nhau thì nó đã đi lên, từ 1 đến 1,47. Vậy một chất dẻo già không trở nên "lẫn lộn hơn". Mọi chất dẻo già đều giống nhau hơn.

::: figure fig:lif-curves-after-cuts {fig=m1-14-curves-after-cuts width=1}
Đường cong khối lượng của một đám đông Flory sau 0, 1, 3 và 10 nhát cắt cho mỗi mạch. Hình dạng ở lại, và ngọn đồi dời sang trái. Kết quả tính.
:::

## Vì sao nó gãy sớm đến thế {#sec:lif-so-early}

Cái gì giữ một chiếc kẹp lại với nhau? Không chỉ có các liên kết dọc theo mạch. Một chất dẻo bền vì những mạch dài rối vào nhau. Mỗi mạch bị các mạch bên cạnh giữ ở vài chỗ, và nếu bạn kéo nó thì lực đi qua tất cả những nút ấy (Chương 13, @sec:hrd-length). Một mạch quá ngắn để có vài nút thì tuột ra. Nó không gánh gì cả.

Vậy độ bền không nằm ở mạch *trung bình*. Nó nằm ở những mạch dài. Và ai bị trúng trước? Xác suất để một mạch có khối lượng mol $M$ đã nhận ít nhất một nhát cắt là
$$ 1 - \mathrm{e}^{-qM/M_\mathrm{n}} . $$ {#eq:lif-hit}

::: figure fig:lif-long-ones {fig=m1-14-long-ones-are-hit-first width=1}
Xác suất nhận ít nhất một nhát cắt, theo độ dài tính bằng mạch trung bình, với ba giá trị của $q$. Kết quả tính.
:::

Hãy lấy chỉ một nhát cắt cho bốn mạch, $q = 0{,}25$. Một mạch có độ dài trung bình vẫn còn nguyên với xác suất 78 phần trăm. Một mạch dài gấp bốn đã bị cắt với xác suất 63 phần trăm. Bây giờ hãy đếm xem điều ấy làm gì với những mạch khổng lồ. Trong một đám đông Flory, 9,2 phần trăm khối lượng nằm trong những mạch dài hơn bốn lần trung bình. Sau một nhát cắt cho bốn mạch thì còn 4,0 phần trăm, và sau một nhát cắt cho mỗi mạch thì còn 0,3 phần trăm. Trong lúc ấy trung bình số đã giảm xuống còn 80 và còn 50 phần trăm.

Chiếc kẹp của bạn là thế đấy. Sau một nhát cắt cho mỗi mạch, trung bình trông chỉ kém đi một chút, nhưng trong khối lượng của những mạch dài nhất chỉ còn lại một phần ba mươi. Ở Chương 3 chúng tôi đã nói rằng trung bình số không thấy những mạch dài. Ở đây điều ấy làm một người mất một chiếc kẹp phơi.

(Một chất dẻo chịu được bao nhiêu nhát cắt trước khi giòn thì mỗi chất mỗi khác. Điều ấy phụ thuộc vào số nút, vào các tinh thể, và vào chỗ của các nhát cắt. Các con số của chúng tôi cho thấy hướng đi, chứ không phải quy tắc cho ngày chết.)

## Mặt trời bắt đầu, và oxygen làm tiếp {#sec:lif-sun}

Ai cắt? Ở ngoài trời thì đó là ánh sáng cùng với oxygen (oxi). Bạn đã biết từng bước ở @sec:whl-take.

::: figure fig:lif-sun-oxygen {fig=m1-14-sun-oxygen-chain width=1}
Vòng quay oxy hoá trong một chất dẻo. P là một mạch. Một vòng nhận vào một phân tử O₂ và để lại một nhóm peroxide, còn gốc tự do thì trở lại như mới. Về sau peroxide đứt ra, dưới ánh sáng hoặc trong nhiệt, và gốc RO• của nó có thể cắt mạch.
:::

Ánh sáng phải bắt đầu. Đây là một câu đố. Một hàng nhóm CH₂ thuần chỉ nhận ánh sáng có bước sóng ngắn hơn khoảng 250 nm. Nhưng ánh nắng ở mặt đất bắt đầu từ 280 đến 290 nm. Vậy ánh nắng phải đi xuyên qua polyethylene (polietilen) mà không gây hại. Nó vẫn gây hại, vì không chất dẻo nào thuần cả. Chút chất xúc tác còn sót, vài nhóm đã bị oxy hoá trong máy ép nóng, một chất màu: những thứ này nhận ánh sáng và cho những gốc đầu tiên [@wikipediaphotooxidation2026].

Rồi vòng quay cứ quay mà không cần thêm ánh sáng. Một gốc nằm trên mạch nhận O₂. Gốc peroxide lấy một nguyên tử hydrogen (hiđro) của mạch bên cạnh, và thế là có một gốc mới. Trong polypropylene (polipropilen), cứ hai nguyên tử carbon (cacbon) thì một nguyên tử có ba nguyên tử carbon ở cạnh. Nguyên tử hydrogen trên nó được giữ lỏng hơn những nguyên tử khác, và ở đó cuộc tấn công đi dễ nhất [@wikipediaphotooxidation2026]. Vì thế những chiếc kẹp bằng polypropylene cần những người gác tốt.

Cái ở lại là một mạch có nhóm O$-$O$-$H. Liên kết giữa hai nguyên tử oxygen thì yếu. Khi nó đứt, một nguyên tử oxygen với một electron đơn lẻ nằm lại trên mạch. Nó tạo ra một nhóm C$=$O và buông nguyên tử carbon kế tiếp ra. *Đó* là nhát cắt. Nó cũng tạo ra hai gốc từ chỗ không có gốc nào, và mỗi gốc có thể bắt đầu một vòng quay mới. Vì vậy sự già đi càng về sau càng nhanh.

Từ đó suy ra hai điều. Thứ nhất, ánh sáng và oxygen đến từ bên ngoài, nên chỗ hỏng bắt đầu ở mặt ngoài [@wikipediaphotooxidation2026]. Lớp da của chiếc kẹp có những mạch ngắn, nó co lại, nứt ra và bong thành bột trắng, trong khi phần trong vẫn còn tốt. Nhưng một vết nứt trên da là nơi chỗ gãy tiếp theo bắt đầu. Thứ hai, người ta có thể giúp bằng những thứ ngăn ánh sáng lại. Muội than đen trong một cái ống hay một sợi cáp nhận hết ánh sáng có hại trong một lớp mỏng. Vì thế rất nhiều thứ nằm ngoài trời nhiều năm có màu đen.

## Nước cắt cái đã sinh ra cùng nước {#sec:lif-water}

Polyethylene không ngại nước. Một polyester thì có. Ở Chương 4, một acid (axit) và một alcohol (ancol) đã tạo ra một ester (este) và thả ra một phân tử nước (@sec:stg-wet-melt). Mũi tên chỉ về cả hai phía. Vậy nước có thể cắt một ester.

::: figure fig:lif-water-cuts {fig=m1-14-water-cuts-an-ester width=1}
Nước ở nhóm ester, trong một mạch PET (trên) và một mạch polylactide (polilactit) (dưới). Nguyên tử oxygen của nước đi đến nguyên tử carbon của nhóm C$=$O. Cuối cùng một mẩu có đầu acid và mẩu kia có đầu alcohol.
:::

Một phân tử nước làm một nhát cắt. Thế là bao nhiêu nước? Một mạch PET có 28 200 g/mol bị cắt một lần nếu một phân tử nước đến với nó. Với một kilôgam thì đó là \qty{0.0355}{mol}, tức 0,64 g nước. Vậy nửa gam hơi ẩm trong một kilôgam mảnh nhựa là đủ để làm hỏng nó. Các nhà máy sấy PET trước khi nung chảy, và họ sấy rất kĩ (@ex:stg-damp-pellets).

Trong một cái chai nguội và khô, phản ứng này gần như không làm gì trong nhiều năm. Nước không đến được các nhóm, và nó chậm. Polylactide dễ bị cắt hơn, nhưng cả nó cũng cần hơi ấm và thời gian (Chương 12). "Nó có nhóm ester" không có nghĩa là "nó sẽ mất đi".

::: check chk:lif-after-the-cut (Sau nhát cắt)
::: figure fig:lif-check-after {fig=m1-14-check-after-the-cut width=1}
Đường cong khối lượng của bốn mẫu. Mẫu màu xám là mẫu trước các nhát cắt, một đám đông Flory. Kết quả tính.
:::

1. Mẫu nào trong P, Q và R là mẫu xám sau một nhát cắt cho mỗi mạch?
2. Trong một mẫu khác, chỉ những mạch dài bị cắt, mỗi mạch ở chính giữa. Mẫu nào? Bạn nhận ra bằng cách nào?
3. Trong mẫu thứ ba, đơn vị chỉ mất ở các *đầu*, và khối lượng rời ra thì không còn trong mẫu nữa. Đó là mẫu nào, và vì sao ngọn đồi hầu như không dời đi?
:::
