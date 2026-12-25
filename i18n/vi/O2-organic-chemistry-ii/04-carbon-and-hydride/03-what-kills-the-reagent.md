---
title: Điều gì phá huỷ tác nhân
source: content/O2-organic-chemistry-ii/04-carbon-and-hydride/03-what-kills-the-reagent.md
source_hash: 26b1e840
translator: agent:vi-2026-12
reviewed_by: ""
---

Một giọt nước rơi vào bình. Tác nhân có chờ aldehyde của nó không?

Không. Một nguyên tử carbon mang theo một cặp electron là một tác nhân nucleophile, nhưng nó cũng là một base, và là một base mạnh. Với một base, một proton của nước là cái đích gần hơn nhiều so với nguyên tử carbon của một aldehyde. Sản phẩm là methane, một khí cháy được.

$$ \ce{CH3MgBr + H2O -> CH4 + HOMgBr} $$ {#eq:gri-with-water}

## Nó đi xa đến đâu? {#sec:gri-dry}

Bạn có thể tính độ lớn của việc này bằng một dòng. Tập O1 có một khung cho nó: một proton đi từ acid mạnh hơn đến base của acid yếu hơn, và hằng số là mười mũ hiệu của hai giá trị p$K_\mathrm{a}$ (@der:whe-k-from-two-pka).

::: derivation der:gri-dry-glass {lean="none: hiệu của hai con số lấy từ bảng"}
**Vì sao bình phải khô.** Hãy coi như nguyên tử carbon của tác nhân là một carbanion $\ce{R-}$. Acid là nước, và acid ở phía bên kia là alkane R−H. Phản ứng là $\ce{H2O + R- <=> HO- + RH}$, và hằng số của nó là

$$ K = \frac{K_\mathrm{a}(\ce{H2O})}{K_\mathrm{a}(\ce{RH})} = 10^{\,\mathrm{p}K_\mathrm{a}(\ce{RH}) - \mathrm{p}K_\mathrm{a}(\ce{H2O})}. $$ {#eq:gri-dry-glass}

*Giới hạn của nó.* Tác nhân không phải là một carbanion tự do. Kim loại giữ một phần cặp electron, nên hằng số thật nhỏ hơn. Muốn làm câu trả lời thay đổi, nó phải nhỏ hơn khoảng bốn mươi luỹ thừa của mười.
:::

::: example ex:gri-water
**Một con số có 42 chữ số không.** *Nước có p$K_\mathrm{a}$ là 14,00, và methane có khoảng 56 [@wikipediacarbanion2026]. Hằng số của nhóm methyl với nước lớn bao nhiêu?*

*Lời giải.* Theo @eq:gri-dry-glass, đó là $K = 10^{56 - 14} = 10^{42}$.

*Con số này chắc đến đâu?* Số 56 là một ước lượng, vì không ai đo được một acid yếu như thế trong nước. Giả sử nó sai 4 đơn vị và đúng ra phải là 60. Khi đó hằng số là $10^{46}$. Hai số ấy khác nhau 10 000 lần, và câu trả lời vẫn thế: cuối cùng không còn tác nhân nào, chừng nào còn nước.

*Kiểm tra.* Một mol có $6 \times 10^{23}$ phân tử. Khi tác nhân và nước có lượng bằng nhau, khoảng 600 phân tử của cả một mol còn lại. Khi nước dư một mol, không còn lấy một phân tử. Một con số như thế có nghĩa là "tất cả", và không nói gì chi tiết hơn.
:::

Vậy câu trả lời cho câu hỏi ở trang đầu là ý thứ ba. Tác nhân đã mất trước khi aldehyde đến.

::: figure fig:gri-carbon-acids {fig=o2-04-ladder-of-carbon-acids width=1}
Năm acid trên một cái thang. Acid đứng càng cao thì giữ proton của mình càng chặt. Base của một bậc cao lấy proton của mọi acid ở dưới nó. Methane đứng trên cùng, nên base của nó lấy proton của tất cả các acid kia.
:::

@fig:gri-carbon-acids còn nói nhiều hơn thế. Base của methane lấy một proton từ *mỗi* bậc ở dưới. Vậy nước chỉ là một trong nhiều kẻ thù. Một alcohol là kẻ thù, một amine có N−H cũng thế, và acid nào cũng thế.

## Nhưng vì sao proton đến trước? {#sec:gri-proton-first}

Ở đây hãy cẩn thận. Hằng số cho bạn biết một phản ứng đi xa đến đâu, nó không cho biết phản ứng đi nhanh đến đâu. Biết đâu con đường đến aldehyde còn nhanh hơn? Chúng tôi đã tính cả hai con đường cho một tác nhân ở thể khí, không có dung môi.

::: figure fig:gri-water-wins {fig=o2-04-water-wins width=1}
Hai bạn phản ứng cho một tác nhân methyl, là nước và acetone. Độ sâu của hai thung lũng là tính được. Hai ngọn đèo được vẽ không kèm con số, và điều duy nhất chúng ta biết về chúng là đèo nào thấp hơn.
:::

@fig:gri-water-wins có một điều bất ngờ. Con đường đến alcohol cũng đi xuống, khoảng 170 kJ/mol, còn con đường đến methane đi xuống khoảng 140. Cả hai đều sâu, nên độ sâu không thể là lí do. Lí do là độ cao của ngọn đèo. Một proton trên nguyên tử oxygen nằm ở phía ngoài và dễ với tới. Nó đi từ nguyên tử này sang nguyên tử khác mà gần như không phải vượt ngọn đồi nào. Nguyên tử carbon của C=O có hai nhóm ở hai bên, và ở đó ba nguyên tử phải đổi chỗ của mình. Vậy proton nhanh hơn [@wikipediagrignardreagent2026].

Đó là ý của @sec:hil-far-and-fast: xa và nhanh là hai câu hỏi. Trong trường hợp này, proton thắng ở câu hỏi thứ hai.

## Những nhóm nó không gặp được {#sec:gri-cannot-meet}

Bây giờ bạn có thể đọc hình vẽ của một phân tử và nói xem tác nhân có sống được bên cạnh nó không. @fig:gri-cannot-meet có danh sách ấy.

::: figure fig:gri-cannot-meet {fig=o2-04-groups-it-cannot-meet width=1}
Những gì cản đường một nguyên tử carbon giàu. Hàng trên đưa cho nó một proton. Hàng dưới nhận cặp electron ở một nhóm C=O. Các nhóm ở bên phải để nó yên.
:::

Danh sách có hai loại nhóm, và chúng làm những việc khác nhau.

- *Các nhóm có một proton trên O hoặc N.* OH, NH và COOH đưa proton đi, và tác nhân trở thành một alkane.
- *Các nhóm có C=O của riêng mình.* Chúng là bạn phản ứng. Tác nhân nối vào chúng, dù bạn có muốn hay không.

Một ether không có cả hai thứ ấy, và vì thế một ether có thể là chất lỏng mà tác nhân sống trong đó. Một liên kết C=C cũng không có cả hai. Còn một nhóm nữa cũng yên lặng: một acetal. Nó có hai nguyên tử oxygen, nhưng không có proton nào trên chúng và không có C=O. Đó là chiếc áo khoác của Chương 2. Nếu một phân tử có một nhóm C=O không được tham gia, thì nó mặc áo khoác trong lúc tác nhân có mặt.

Đây là trường hợp khó nhất. Giả sử nhóm có proton nằm *trong cùng một phân tử* với kim loại. Khi đó tác nhân chẳng cần kẻ lạ nào đến kết thúc nó. Phân tử $\ce{HO-CH2CH2-MgBr}$ rất dễ vẽ. Nó không thể tồn tại, vì một đầu của nó đưa một proton cho đầu kia của phân tử láng giềng.

Không khí cũng là kẻ thù. Oxygen phản ứng với liên kết giữa carbon và kim loại, còn carbon dioxide là một bạn phản ứng, như bạn đã thấy ở @sec:gri-co2. Vì vậy người ta giữ tác nhân dưới một khí không làm gì với nó.

::: misconception mis:gri-one-reagent-one-job
"Tác nhân Grignard là để tạo alcohol từ các nhóm C=O, vậy nó sẽ tìm đến nhóm C=O trong phân tử này." Một danh sách phản ứng xếp theo tác nhân dễ gợi ra ý nghĩ này. Chúng tôi không biết nghiên cứu nào đã hỏi người học về nó. Một tác nhân không đọc bản kế hoạch. Nó gặp mọi nhóm của phân tử, và giai đoạn nhanh nhất thắng. Vậy trước hết hãy tìm một proton trên O hoặc N, rồi tìm một nhóm C=O thứ hai, và chỉ sau đó mới đến bạn phản ứng mà bạn đang nhắm tới (@sec:gri-cannot-meet).
:::

## Lyon, năm 1900 {#sec:gri-story}

::: figure fig:gri-story {fig=o2-04-victor-grignard-1900 width=1}
Ba bước trên đường đến tác nhân này: kẽm, rồi magnesium với mọi thứ cùng một lúc, rồi magnesium trước và bạn phản ứng đến sau. Bước thứ ba cho một tác nhân dùng được hết lần này đến lần khác.
:::

Các hợp chất của carbon với một kim loại có từ trước tác nhân của chương này. Năm 1849, Edward Frankland nối carbon với kẽm. Những chất như thế tự bốc cháy trong không khí. Ở Lyon, Philippe Barbier thử magnesium vào năm 1898. Ông cho ketone, haloalkane và kim loại vào cùng nhau. Có lần thí nghiệm thành công, nhưng kết quả thất thường, và ông giao vấn đề này cho một học trò [@grignard1912].

Người học trò ấy là Victor Grignard, con trai một người thợ may buồm [@wikipediagrignard2026]. Ý của ông nghe thật nhỏ: làm từng việc một. Trước hết để kim loại phản ứng với haloalkane. Sau đó mới cho bạn phản ứng vào. Nhờ vậy, tác nhân là một chất riêng, có thể tạo ra từ trước. Năm 1900 ông công bố điều đó. Năm 1912 ông cùng nhận giải Nobel Hoá học với một người khác, và trong bài diễn giảng của mình, ông nói rằng nước phân huỷ hợp chất này "một cách dữ dội" [@grignard1912].

Hãy để ý thay đổi ấy đã làm được gì. Trong công trình của Barbier, kim loại phải phản ứng trong lúc ketone đã có mặt. Grignard tách hai giai đoạn ra theo thời gian. Trong chương này, mỗi lần viết "rồi đến nước" là bạn cũng làm như thế.

Đến năm 1935, khi ông mất, các nhà hoá học đã viết khoảng 6000 bài báo có dùng tác nhân của ông [@wikipediagrignard2026].

::: check chk:gri-will-it-live
1. @fig:gri-check-live có bốn bromide. Ở mỗi chất, một nhà hoá học muốn đặt magnesium vào giữa carbon và bromine. Tác nhân nào trong bốn tác nhân ấy sống được?
2. Với mỗi chất không sống được, hãy nói điều gì xảy ra: nó nhận một proton, hay nó nối vào một nhóm C=O?
3. Một trong hai chất hỏng vì có C=O có thể được cứu bằng một chiếc áo khoác. Đó là chất nào, và chiếc áo ấy là gì?
4. Ammonia có p$K_\mathrm{a}$ là 35. Hãy tính hằng số của nhóm methyl với ammonia.
:::

::: figure fig:gri-check-live {fig=o2-04-check-will-it-live width=1}
Bốn bromide phải mang kim loại.
:::
