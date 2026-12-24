---
title: Mắt giữ chất màu của mình như thế nào
source: content/O2-organic-chemistry-ii/03-nitrogen-meets-carbonyl/04-how-the-eye-holds-its-dye.md
source_hash: 0a85b268
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại với ngôi sao. Phân tử bắt lấy ánh sáng của nó là retinal, một aldehyde có 20 nguyên tử carbon. Cơ thể tạo ra nó từ vitamin A, và có thể tạo vitamin A từ chất màu cam của củ cà rốt [@wikipediaretinal2026]. Đây không phải là lời khuyên uống thêm thứ gì: quá nhiều vitamin A làm sẵn thì có hại, nhất là khi mang thai và với trẻ em [@wikipediahypervitaminosisa2026].

::: figure fig:imi-bent-straight {fig=o2-03-retinal-bent-and-straight width=1}
Retinal ở hai dạng. Bên trái, liên kết đôi giữa nguyên tử carbon 11 và 12 là *cis*, và mạch bị cong. Bên phải, nó là *trans*, và mạch duỗi ra. Các nguyên tử khác vẫn như nhau.
:::

Hãy nhìn đầu mạch trong @fig:imi-bent-straight. Ở đó có một C=O. Protein bao quanh nó gọi là opsin, và mạch của protein ấy có nhiều amino acid. Một trong số đó, ở bò là số 296, là lysine (lizin) [@andruniow2004]. Mạch nhánh của lysine gồm bốn nguyên tử carbon với một $\ce{NH2}$ ở cuối. Một amine bậc một ở gần một aldehyde: bạn nói được điều gì sẽ đến. Retinal và lysine tạo ra một imine, và đó chính là liên kết trong hình mở đầu. Protein cùng với chất màu của nó gọi là rhodopsin.

::: figure fig:imi-pocket {fig=o2-03-retinal-on-lysine width=1 interactive=retinal-on-lysine}
Retinal trong cái túi của rhodopsin ở bò, theo một tinh thể [@pdb1u19]. Liên kết C=N với lysine 296 có màu. Đường gạch đi đến một nguyên tử oxygen của glutamate 113, và nó dài 3,4 Å.
:::

::: example ex:imi-lysine
**Lysine có tự do không?** *Trong nước, mạch nhánh của lysine là một ion ammonium có số gần 10,5. Ở pH 7,4, bao nhiêu phần có một cặp tự do?*

*Lời giải.* Theo @eq:imi-free, $f = 1/(1 + 10^{10{,}5 - 7{,}4}) = 1/(1 + 10^{3{,}1}) = 7{,}9 \times 10^{-4}$, tức là 0,08%. Như thế là một lysine trong 1300.

*Kiểm tra.* pH thấp hơn con số ấy ba đơn vị, nên bạn chờ đợi khoảng một trong một nghìn.

*Điều đó có nghĩa gì.* Trong nước, lysine sẽ là một bạn phản ứng chậm chạp. Nhưng lysine này không ở trong nước. Bên trong một protein, một điện tích không có bạn rất tốn năng lượng, và con số có thể xê dịch vài đơn vị. Vì vậy bạn không được đem số 10,5 vào trong cái túi. Đừng ai nói "0,08%" về opsin.
:::

## Một proton làm màu dời chỗ {#sec:imi-colour}

Một mạch liên kết đôi hấp thụ ánh sáng, và mạch dài hơn thì hấp thụ ánh sáng có bước sóng dài hơn (@sec:cjg-longer). Retinal có sáu liên kết đôi nối tiếp, tính cả C=O. Dung dịch của nó, cũng như imine không có proton, hấp thụ ánh sáng gần 380 nm. Đó là ranh giới giữa màu tím và vùng tử ngoại.

Bây giờ hãy đặt một proton lên nguyên tử nitơ của imine. Dải hấp thụ dời đến 440 nm. Hãy đặt ion này vào cái túi của opsin, và dải lại dời nữa, đến 498 nm ở bò [@hong2023; @andruniow2004].

::: figure fig:imi-three-waves {fig=o2-03-three-wavelengths width=1}
Ba chỗ mà cùng một mạch hấp thụ ánh sáng. Chỉ có vị trí của mỗi đỉnh là đo được. Bề rộng của các dải do chúng tôi tự vẽ, và dải nào cũng rộng như nhau.
:::

Vì sao một proton làm được việc ấy? Nguyên tử nitơ có dấu cộng kéo các cặp electron của cả mạch. Chúng trải đều hơn trên mạch, nên liên kết đơn và liên kết đôi trở nên giống nhau hơn. Khi đó bậc năng lượng phải bước lên nhỏ đi. Muốn thấy sự thay đổi lớn đến đâu, hãy đổi các bước sóng ra năng lượng.

::: example ex:imi-light
**Ba năng lượng.** *Một mol hạt ánh sáng ở 380, 440 và 498 nm có bao nhiêu năng lượng?*

*Lời giải.* Một hạt có $E = hc/\lambda$, và một mol có gấp $N_\mathrm{A}$ lần. Ba hằng số nhân lại cho $N_\mathrm{A} h c = \qty{0.119627}{J m/mol}$. Chia cho bước sóng tính bằng mét:

- 380 nm: $0{,}119627/(380 \times 10^{-9}) = \qty{315}{kJ/mol}$;
- 440 nm: 272 kJ/mol;
- 498 nm: 240 kJ/mol.

Proton đáng giá 43 kJ/mol, và cái túi của protein thêm 32 kJ/mol nữa. Hai hiệu số ấy là hai dấu ngoặc trong @fig:imi-less-energy.

*Kiểm tra.* Bước sóng tăng thì năng lượng phải giảm, với cùng một thừa số. $498/380 = 1{,}31$, và $315/240 = 1{,}31$.
:::

::: figure fig:imi-less-energy {fig=o2-03-less-energy-longer-wave width=1}
Cũng ba chỗ ấy, vẽ thành các bậc năng lượng. Mũi tên ngắn hơn là sóng dài hơn. Hai dấu ngoặc cho thấy phần do proton và phần do cái túi.
:::

Protein không chỉ giữ chất màu. Nó còn chọn màu. Trong chính mắt bạn có thêm ba sắc tố để nhìn màu, và đỉnh của chúng nằm ở khoảng 420, 530 và 560 nm. Cả ba đều có 11-*cis*-retinal gắn trên một lysine [@hong2023]. Phân tử trong tất cả là một, chỉ có cái túi là khác.

::: example ex:imi-keeps-the-proton
**Cái gì giữ proton ở yên chỗ?** *Trong dung dịch, ion của imine là một acid, và một base lấy mất proton của nó. Trong rhodopsin, proton ấy ở lại. Hãy nhìn @fig:imi-pocket và tìm một lí do.*

*Lời giải.* Cạnh nguyên tử nitơ, cách 3,4 Å, có một nguyên tử oxygen của glutamate 113. Nhóm acid của nó đã mất proton và mang dấu trừ. Một dấu cộng và một dấu trừ gần nhau như thế thì giữ lấy nhau. Lấy proton đi nghĩa là bỏ dấu trừ lại mà không có bạn.

*Kiểm tra.* Có một thí nghiệm về điều này. Khi người ta thay glutamate ấy bằng một glutamine, vốn không có điện tích, thì phần lớn sắc tố mất proton ngay. Dải của nó dời về 380 nm, và từ đó nó phụ thuộc pH [@sakmar1989]. Trong chính rhodopsin, con số của proton này lớn hơn 16, nếu không thì nước hoàn toàn không đến được chỗ của nó [@steinberg1993].
:::

## Ánh sáng làm gì {#sec:imi-turn}

Trong bóng tối, C=C không xoay (@sec:eli-e-or-z). Ở ethene, ngọn đồi phải vượt để xoay cao 272 kJ/mol (@fig:alk-why-flat). Một hạt ánh sáng ở 498 nm đem đến 240 kJ/mol, và nó không leo ngọn đồi này. Nó nâng cả dãy liên kết đôi lên một trạng thái có nhiều năng lượng hơn. Trong trạng thái ấy, một trong hai cặp electron giữa nguyên tử 11 và 12 không còn giữ chúng lại với nhau. Liên kết xoay, và khi năng lượng đã đi hết, nó đóng lại ở dạng *trans*.

::: figure fig:imi-retinal-turns {fig=o2-03-retinal-turns width=1 interactive=retinal-turns}
Mạch trước và sau khi có ánh sáng, nhìn từ bên cạnh. Trong cái túi, dạng cong bị vặn 41 độ ở liên kết 11-12. Bạn có thể xoay liên kết từng chút một và theo dõi khoảng cách giữa hai đầu.
:::

Hãy nhìn chỗ của lysine. Nguyên tử nitơ được giữ chặt ở một đầu của chất màu, và cái vòng ngồi chắc ở đầu kia. Khi mạch duỗi ra, một trong hai đầu phải nhường, và nó đẩy vào protein. Cú đẩy ấy là tín hiệu. Nó rất nhỏ: từ nguyên tử carbon ở vòng đến nguyên tử cuối cùng của mạch là 10,0 Å, trong dạng cong của tinh thể. Nếu chỉ một liên kết ấy xoay thành *trans* còn mọi thứ khác vẫn như cũ, khoảng cách thành 11,1 Å (@fig:imi-retinal-turns).

::: misconception mis:imi-light-breaks
"Ánh sáng làm đứt liên kết giữa chất màu và protein." Không, không phải trong giai đoạn này. Ánh sáng xoay liên kết C=C ở nguyên tử 11 và 12, còn C=N với lysine vẫn đóng. Nó mở ra sau đó, trong bóng tối, và thứ mở nó là nước (@sec:imi-round). Hai giai đoạn này có hai chỗ khác nhau trong phân tử và hai nguyên nhân khác nhau.
:::

## Nước mở liên kết {#sec:imi-round}

Sau cú đẩy, phân tử ấy không dùng được cho hạt ánh sáng tiếp theo nữa. Nó phải đi, và một phân tử cong mới phải đến. Bây giờ bạn thấy vì sao imine là liên kết hợp với công việc này.

::: figure fig:imi-cycle {fig=o2-03-cycle-of-the-eye width=1}
Vòng đi của chất màu. Ánh sáng làm một giai đoạn, các giai đoạn khác đều diễn ra trong bóng tối. Hai giai đoạn ở liên kết C=N chính là hai giai đoạn của chương này, chiều đi và chiều về.
:::

Sau khi có ánh sáng, ion của imine mất proton, và dải nhảy về 380 nm. Protein màu đỏ chuyển sang vàng, rồi sau đó không còn màu [@hong2023]. Cái túi hé ra, và nước đi vào. Nước làm việc nó vẫn làm với một imine: nó cộng vào, và amine rời đi. Retinal thẳng đi ra, và lysine được tự do. Trong những protein khác của mắt, retinal lại được bẻ cong, qua vài giai đoạn. Rồi một phân tử cong mới vào túi, và lysine nhận lấy nó. Thế là vòng đi trong @fig:imi-cycle khép lại. Nếu không có nước mở liên kết, mỗi phân tử rhodopsin chỉ làm việc được một lần [@hong2023].

Đây là một liên kết phải giữ chắc trong bóng tối, được phép mở sau khi có ánh sáng, và phải đóng lại lần nữa. Một amide sẽ giữ hàng năm trời. Một liên kết hydrogen thì không giữ nổi một giây. Imine nằm ở giữa hai thứ ấy, và điều quyết định là nước có đến gần được hay không.

::: example ex:imi-cut-bond
**Có cần đến liên kết ấy không?** *Có người làm một opsin trong đó lysine 296 được thay bằng glycine. Glycine không có mạch nhánh. Rồi người ta cho vào một phân tử nhỏ riêng rẽ: imine của retinal cong với một amine mạch ngắn. Bạn chờ đợi sẽ thấy gì?*

*Lời giải.* Nếu chất màu chỉ cần ngồi trong túi với một proton trên C=N, thì nó phải làm việc được, dù không có gì buộc nó vào protein. Nếu chính mối buộc là cần thiết cho cú đẩy, thì sẽ không có gì xảy ra.

*Điều người ta tìm thấy.* Protein nhận lấy phân tử nhỏ và thành một sắc tố. Khi có ánh sáng, nó khởi động được tín hiệu, với 30 đến 40% độ mạnh của sắc tố bình thường [@zhukovsky1991]. Vậy mối buộc là một sự trợ giúp, còn hình dạng mới làm nên việc.

*Bạn tự kiểm tra.* Điều này có trái với câu của chúng tôi về cú đẩy không? Không. Chất màu lấp đầy cái túi, và khi duỗi ra, nó đẩy vào mọi vách túi chứ không chỉ vào lysine.
:::

::: figure fig:imi-check-form {fig=o2-03-check-which-form width=1}
Cho phần tự kiểm tra: ba dải, A, B và C, không có tên.
:::

::: check chk:imi-eye
1. Hãy cho mỗi dải trong @fig:imi-check-form dạng của nó: imine không có proton, imine có proton trong dung dịch, imine có proton trong túi.
2. Ánh sáng thay đổi điều gì ở retinal, và lúc ấy điều gì thay đổi ở C=N?
3. Một dung dịch imine của retinal hấp thụ ánh sáng ở 440 nm. Bạn cho thêm một base, và dải dời về 380 nm. Chuyện gì đã xảy ra? Bạn có đem nó trở lại được không?
4. Giữa 560 nm và 420 nm là bao nhiêu kJ/mol? Bước sóng nào cần nhiều năng lượng hơn?
:::
