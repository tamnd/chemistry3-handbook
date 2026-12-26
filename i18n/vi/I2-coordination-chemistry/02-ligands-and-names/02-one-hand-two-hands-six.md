---
title: Một tay, hai tay, sáu tay
source: content/I2-coordination-chemistry/02-ligands-and-names/02-one-hand-two-hands-six.md
source_hash: 0d2aa512
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những phân tử mà nhiều hơn một nguyên tử qua được ba câu hỏi. Nếu hai trong số đó giữ được *cùng một* kim loại cùng lúc thì chuyện mới bắt đầu: phối tử khép lại thành vòng.

## Những cái răng {#sec:lig-teeth}

F4 đã kể các hình ảnh cho chuyện này, răng và càng (@sec:cpx-teeth). Bây giờ ta cần con số.

::: definition def:lig-denticity (Dung lượng phối trí) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Dung lượng phối trí** của một phối tử là số nguyên tử cho của nó đang liên kết với cùng một nguyên tử kim loại. Tiếng Anh gọi là *denticity*, từ một chữ Latin nghĩa là cái răng. Phối tử có từ hai nguyên tử như thế trở lên trên cùng một kim loại là phối tử *chelate*.
:::

Hãy đọc lại định nghĩa và tìm chữ *đang*. Ở đó không viết "có thể". Dung lượng phối trí là của một phối tử *trong một phức chất*. Carbonate giữ cobalt bằng hai nguyên tử oxygen trong $\ce{[Co(CO3)(NH3)4]+}$, và chỉ bằng một trong $\ce{[Co(CO3)(NH3)5]+}$. Vẫn là ion ấy. Ở phức thứ nhất, bốn ammonia để trống hai chỗ, và carbonate chiếm cả hai. Ở phức thứ hai, năm ammonia chỉ để trống một chỗ, và tay kia của carbonate đành để không. Vậy khi có ai hỏi "carbonate có mấy răng", câu trả lời thành thật là một câu hỏi: ở đâu?

::: figure fig:lig-hands {fig=i2-02-hands-of-ligands width=1}
Các phối tử có một, hai, ba, bốn và sáu tay. Phối tử nào có tên tắt thì ghi kèm. Con số là số tay lớn nhất thường gặp ở *một* kim loại; phối tử cũng có thể dùng ít hơn.
:::

::: remark rem:lig-count-donors (Hãy đếm nguyên tử cho)
Số phối trí của một kim loại là tổng số nguyên tử cho chạm vào nó. Với mỗi loại phối tử, nhân số phối tử với dung lượng phối trí, rồi cộng lại:
$$
\text{số phối trí} = n_1 d_1 + n_2 d_2 + \cdots
$$ {#eq:lig-count}
Đừng đếm phối tử, và đừng đếm những cặp electron mà phối tử có ở chỗ khác.
:::

::: example ex:lig-count-en (Ba phối tử, sáu láng giềng)
*Câu hỏi.* Nickel trong $\ce{[Ni(en)3]^2+}$ có bao nhiêu láng giềng? Kí hiệu tắt en là ethane-1,2-diamine, $\ce{H2N-CH2-CH2-NH2}$.

*Các nguyên tử cho.* Mỗi en có hai nguyên tử nitơ, mỗi nguyên tử một cặp electron riêng. Các nguyên tử carbon không có cặp nào. Vậy dung lượng phối trí nhiều nhất là 2.

*Phép tính.* Ba phối tử, mỗi phối tử hai nguyên tử cho: $3 \times 2 = 6$.

*Tinh thể có đồng ý không?* Trong bản ghi 2300357 có sáu nguyên tử nitơ quanh nickel, nguyên tử nào cũng cách 213,2 pm [@cod2300357]. Gần tiếp theo là các nguyên tử carbon của chính những phối tử ấy, ở 294 pm, và chúng không giữ gì cả. Đúng là sáu.
:::

## Một phân tử biết cắn {#sec:lig-bite}

Cho đến giờ, en chỉ là một chữ có hai tay. Bây giờ hãy nhìn nó.

::: figure fig:lig-en-bites {fig=i2-02-en-bites-nickel width=1 interactive=en-bites-nickel}
Ion $\ce{[Ni(en)3]^2+}$ lấy từ một tinh thể ở 293 K. Một trong ba phối tử được tô màu. Trên màn hình, bạn có thể xoay ion và đo: từ nickel đến một nitơ, từ nitơ đến nitơ, và góc giữa chúng. Hình không vẽ các nguyên tử hydrogen. Crystallography Open Database, bản ghi 2300357 [@cod2300357].
:::

Năm nguyên tử làm thành một vòng: nickel, nitơ, carbon, carbon, nitơ. Góc ở nickel trong vòng này gọi là *góc cắn*. Nếu sáu láng giềng đứng ở các đỉnh của một hình bát diện hoàn hảo thì hai láng giềng cạnh nhau luôn làm thành góc 90°. Góc cắn của en trên nickel là 81,9°. Phân tử hơi ngắn so với chỗ của nó. Nó kéo hai nguyên tử nitơ lại gần nhau, và hình bát diện bị xô lệch.

::: example ex:lig-bite-of-en (Hai tay cách nhau bao xa?)
*Câu hỏi.* Các nguyên tử nitơ cách nickel 213,2 pm, và góc ở nickel là 81,9°. Hai nguyên tử nitơ cách nhau bao xa?

*Hình vẽ.* Nickel và hai nguyên tử nitơ làm thành một tam giác cân. Cắt nó ở giữa. Mỗi nửa có một góc vuông, cạnh dài 213,2 pm, và góc $81{,}9°/2 = 41{,}0°$ ở nickel.

*Phép tính.* $2 \times 213{,}2 \times \sin 41{,}0° = 2 \times 213{,}2 \times 0{,}656 = 280$ pm.

*So sánh.* Tinh thể nói 279,6 pm. Muốn có góc cắn 90° thì chúng phải cách nhau $2 \times 213{,}2 \times \sin 45° = 302$ pm. Vậy còn thiếu 22 pm, và phối tử không nhả thêm được nữa.
:::

Không nhả thêm được nữa sao? Có một điều đã làm chúng tôi ngạc nhiên. Khi ở một mình, trong tinh thể lạnh của chính nó, phân tử en duỗi thẳng ra. Hai nguyên tử nitơ của nó cách nhau 384,5 pm [@cod2100664]. Chúng quay lưng vào nhau. Muốn cắn, trước hết phân tử phải *gập* lại: nó xoay quanh liên kết ở giữa cho đến khi hai tay ở cùng một phía. Lúc ấy khoảng cách còn chừng 280 pm. Có thể nói en tự nó không có góc cắn nào. Có thứ để cắn thì mới có góc cắn.

Bây giờ hãy đưa cùng phân tử ấy cho năm kim loại.

::: figure fig:lig-bite-graph {fig=i2-02-bite-against-chain width=1}
Cùng một phối tử trên năm kim loại. Trục ngang là khoảng cách từ kim loại đến một nitơ, trục đứng là góc cắn. Đường vẽ là điều một mạch có chiều dài cố định sẽ làm. Các điểm đi xuống chậm hơn đường ấy, vì mạch có nhả ra một chút. Mỗi điểm là giá trị trung bình của một tinh thể.
:::

| Kim loại | Từ kim loại đến N, pm | Góc cắn | Từ N đến N, pm | Bản ghi |
| --- | --- | --- | --- | --- |
| cobalt(III) | 196,8 | 85,2° | 266,4 | [@cod2200710], 123 K |
| chromium(III) | 207,5 | 82,6° | 274,0 | [@cod7052006], 90 K |
| nickel(II) | 213,2 | 81,9° | 279,6 | [@cod2300357], 293 K |
| zinc(II) | 218,3 | 80,4° | 281,9 | [@cod2104880], 140 K |
| manganese(II) | 227,0 | 78,2° | 286,3 | [@cod7710003], 150 K |

Hãy đọc bảng từ trên xuống. Kim loại to dần, và các nguyên tử nitơ lùi ra 30 pm, tức 15 phần trăm. Khoảng cách giữa hai tay cũng tăng, nhưng chỉ 20 pm, tức 7 phần trăm. Mạch có nhả ra, nhưng không đủ. Vì thế góc phải khép lại, từ 85° xuống 78°.

(Năm tinh thể được đo ở năm nhiệt độ, và các ion có những láng giềng khác nhau. Ở đây chênh nhau nửa độ thì chẳng nói lên gì. Bảy độ thì có.)

Hãy nghĩ đến một cái compa. Kim loại là khớp, hai chân là hai liên kết, và một sợi chỉ ngắn nối hai mũi. Làm hai chân dài ra mà giữ nguyên sợi chỉ. Góc sẽ thế nào?

## Vòng bốn, vòng năm, vòng sáu và vòng bảy {#sec:lig-rings}

Chiều dài sợi chỉ là số nguyên tử nằm giữa hai tay. Hãy đếm vòng, tính cả kim loại.

::: figure fig:lig-rings {fig=i2-02-rings-of-four-to-seven width=1}
Mỗi cỡ vòng có một kim loại và một phối tử. Carbonate có một nguyên tử nằm giữa hai nguyên tử cho và làm thành vòng bốn. Rồi đến vòng năm, vòng sáu và vòng bảy. Ba vòng đầu vẽ theo góc lấy từ tinh thể. Vòng cuối là điều hình vẽ trên giấy mong muốn, kèm một dấu hỏi.
:::

| Số nguyên tử trong vòng | Phối tử | Kim loại | Góc cắn | Bản ghi |
| --- | --- | --- | --- | --- |
| 4 | carbonate | cobalt(III) | 67,2° | [@cod1541970] |
| 5 | ethane-1,2-diamine | cobalt(III) | 84,7° đến 85,4° | [@cod2200710] |
| 5 | oxalate | iron(III) | 79,4° đến 81,1° | [@cod7704756], 100 K |
| 6 | acetylacetonate | cobalt(III) | 96,6° đến 96,8° | [@cod2016055], 110 K |
| 6 | propane-1,3-diamine | nickel(II) | 86,6° đến 88,7° | [@cod2201443], 298 K |

Vòng bốn thì chật. Ở carbonate, hai nguyên tử oxygen cùng thuộc về một carbon, chúng cách nhau 212 pm, và không làm gì khác được. Hình bát diện phải hạ từ 90° xuống 67°. Vòng ấy có tồn tại, và người ta cất được một muối như thế trong lọ, nhưng cái góc cho thấy đó là một sự nhân nhượng.

Vòng năm và vòng sáu đến gần 90°, vòng năm từ phía dưới, vòng sáu từ cả hai phía. Chẳng lạ gì khi chúng là những vòng thường gặp. Ở vòng năm, mạch hơi ngắn; ở vòng sáu thì mạch vừa, hoặc hơi dài.

::: figure fig:lig-oxalate-acac {fig=i2-02-oxalate-and-acac width=1}
Hai phối tử giữ bằng hai nguyên tử oxygen và làm thành vòng phẳng. Oxalate cứng: vòng của nó có năm nguyên tử. Acetylacetonate, viết tắt acac, làm thành vòng sáu. Điện tích của nó trải đều trên cả hai nguyên tử oxygen, nên hai liên kết với kim loại giống nhau.
:::

Còn vòng bảy? Thêm một carbon vào mạch, và bạn có butane-1,4-diamine. Trên giấy, nó khép thành vòng bảy nguyên tử chẳng khó khăn gì. Trong một tinh thể với bạc, nó không làm thế. Ở đó mỗi ion bạc có hai láng giềng nitơ, cách 213,4 và 213,8 pm, và chúng thuộc về *hai phân tử khác nhau* [@cod2203000]. Phân tử nào cũng nắm một ion bạc bằng tay trái và ion bạc kế tiếp bằng tay phải, cứ thế suốt cả tinh thể. Một mạch dài có nhiều cách nằm đến nỗi tay thứ hai ít khi tự quay về được với kim loại đầu tiên. Nhưng ta cũng nên công bằng với vòng bảy. Bạc có hai láng giềng thì hai láng giềng ấy ở hai phía đối diện, và không mạch ngắn nào với xa đến thế. Tinh thể này cho thấy phối tử *có thể* làm điều khác. Nó không chứng tỏ rằng vòng bảy là không thể, và với những phối tử khác thì vòng như vậy có thật.

::: remark rem:lig-ring-size (Cỡ của vòng)
Vòng năm và vòng sáu nguyên tử, tính cả kim loại, vừa với hai chỗ cạnh nhau của hình bát diện mà ít bị căng. Vòng bốn thì không vừa lắm nhưng vẫn có. Từ vòng bảy trở lên, tay thứ hai thường nắm một kim loại khác.
:::

Một vòng mang lại bao nhiêu năng lượng, và vì sao nó mang lại được gì, là chuyện của Chương 11. Ở đây ta mới chỉ đo góc.

## Sáu tay trong một phân tử {#sec:lig-edta}

Trở lại cái chai trong phòng tắm. EDTA là một phân tử có *hai* nguyên tử nitơ ở giữa và bốn cánh tay tận cùng bằng nhóm acid (@def:edt-edta).

::: figure fig:lig-edta {fig=i2-02-edta-six-hands width=1}
Ion $\ce{edta^4-}$ với sáu tay được đánh dấu: hai nguyên tử nitơ, và mỗi nhóm trong bốn nhóm acid một nguyên tử oxygen. Bốn nguyên tử oxygen còn lại cũng có cặp electron riêng, nhưng nếu một nhóm dùng thêm tay thứ hai thì sẽ phải có vòng bốn. Phân tử này trông ra sao khi khép quanh kim loại, bạn xem ở F4 (@sec:cpx-six) và, cùng với năng lượng của nó, ở Chương 11.
:::

Hãy đếm những vòng khép lại. Một vòng đi qua cầu nối giữa hai nguyên tử nitơ, và mỗi cánh tay cho một vòng. Thế là năm vòng, và vòng nào cũng có năm nguyên tử. Hoặc là người nghĩ ra phân tử này đã nhớ @rem:lig-ring-size, hoặc là ông gặp may.

Nhưng hãy cẩn thận với con số "sáu". EDTA có mười nguyên tử mang cặp electron riêng, và nó dùng sáu. Còn một kim loại đủ to thì có thể nhận thêm láng giềng khác bên cạnh. Iron(III) với edta giữ thêm một phân tử nước, và khi ấy nó có bảy [@wikipediaedta2026]. Số tay của phối tử và số chỗ của kim loại là hai con số riêng, và chúng không cần bằng nhau.

## Hai tay không gặp được nhau {#sec:lig-cannot-reach}

Phân tử có hai nguyên tử cho thì bao giờ cũng làm thành vòng sao? Hãy xem pyrazine.

::: figure fig:lig-cannot-reach {fig=i2-02-cannot-reach width=1}
Phía trên, en trên một kim loại: hai cặp electron hướng về cùng một điểm. Phía dưới, pyrazine: một vòng sáu có nitơ ở mỗi đầu. Hai nguyên tử nitơ cách nhau gần bằng hai nitơ của en, nhưng các cặp của chúng hướng ra hai phía ngược nhau. Pyrazine giữ hai kim loại, và không bao giờ giữ một kim loại bằng cả hai tay.
:::

Đây là một cái bẫy đẹp. Vòng của pyrazine gần như là một hình lục giác đều, với cạnh gần bằng 139 pm của benzene. Hai nguyên tử nitơ ngồi ở hai đỉnh đối diện, mà trong lục giác đều thì hai đỉnh đối diện cách nhau hai lần cạnh: khoảng $2 \times 139 = 278$ pm. Ở en trên nickel là 279,6 pm. Coi như bằng nhau! Nếu chỉ khoảng cách là đáng kể thì pyrazine đã cắn giỏi như en. Nó không cắn được, vì câu hỏi thứ ba của @sec:lig-three-things. Các cặp quay sai hướng. Khoảng cách là một con số, còn bàn tay là một mũi tên.

Vậy một phối tử có thể có hai tay và giữ hai kim loại. Cánh cửa này mở ra một chuyện mới.

::: figure fig:lig-check-count {fig=i2-02-check-count-neighbours width=1}
Dùng cho @chk:lig-count. Năm công thức, và mỗi phối tử có một tấm thẻ nhỏ ghi các nguyên tử cho của nó.
:::

::: check chk:lig-count
Dùng năm công thức và các tấm thẻ của @fig:lig-check-count.

1. Trong mỗi công thức, kim loại có bao nhiêu láng giềng, nếu phối tử nào cũng dùng hết số tay ghi trên thẻ?
2. Hai công thức nào có cùng số phối tử mà khác số láng giềng?
3. Có một công thức viết nước sau dấu chấm. Nước ấy có được tính không?
4. Glycinate, $\ce{H2N-CH2-COO-}$, giữ copper(II) bằng nitơ và một oxygen. Vòng có bao nhiêu nguyên tử?
:::
