---
title: Một ester, cả hai chiều
source: content/O2-organic-chemistry-ii/05-acyl-substitution/04-an-ester-both-ways.md
source_hash: 03144c2c
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên cùng một con đường, bạn có thể đi đến một ester và cũng có thể đi khỏi nó. Mục này đi cả hai chiều, lúc đầu có một acid giúp, sau đó có một base. Hai kẻ giúp việc này trông như anh em sinh đôi, mà lại kết thúc ở hai nơi khác nhau.

## Khi có acid giúp {#sec:acy-with-acid}

Acetic acid và ethanol đều kiên nhẫn. Trên cái thang, acid và ester đứng cùng một bậc, nên không có gì kéo về phía nào. Ethanol lại là một bạn phản ứng nghèo nàn: nó có một cặp riêng, nhưng không đẩy mạnh. Nếu cứ để mặc, hai chất này cần đến nhiều năm.

Một chút acid mạnh làm mọi chuyện khác đi. Proton của nó đến đâu? Đến nguyên tử oxygen của C=O, nơi có cặp electron dễ với tới nhất. Bây giờ nguyên tử carbon nghèo hơn trước nhiều, và ngay cả ethanol cũng đủ sức.

Hãy đi qua @fig:acy-fischer từng khung một. Trước mỗi khung, bạn che nó lại và hỏi: động tác tiếp theo là gì, A hay L? Hay chỉ là sự đi lại?

::: figure fig:acy-fischer {fig=o2-05-fischer-frames width=1}
Acetic acid trở thành ethyl acetate, có một acid giúp. Màu lam đi vào, màu nâu đi ra, còn các proton màu xám là sự đi lại. Không khung nào có dấu trừ ở phân tử, vì trong một acid mạnh, chỗ ấy sẽ nhận ngay một proton.
:::

Hãy đếm xem chuyện gì đã xảy ra với kẻ giúp việc. Một proton gắn vào ở khung đầu, và một proton rời ra ở khung cuối. Lúc cuối, acid vẫn còn đó y như lúc đầu. Đó là một [[catalyst|chất xúc tác]], và nó chỉ có thể rút ngắn quãng đường. Nó không đổi được nơi con đường kết thúc (@sec:cat-one-side).

Bây giờ hãy đọc các khung từ cuối về đầu. Nước đi vào, ethanol đi ra, và bạn có phản ứng thuỷ phân ester với acid. Không có hình mới nào phải học. Con đường vẫn là con đường ấy, và từng ngọn đèo cũng vậy.

Emil Fischer và Arthur Speier mô tả cách tạo ester này vào năm 1895 [@wikipediafischer2026]. Đến nay người ta vẫn dùng nó, vì nó không cần gì ngoài hai bạn phản ứng và một chút acid. Nó có một khuyết điểm. Nó dừng lại giữa đường.

## Được bao nhiêu ester? {#sec:acy-share}

Bạn đã gặp hỗn hợp này rồi. Ở @sec:far-two-thirds của Tập P2, người ta để acetic acid và ethanol bên nhau cho đến khi không còn gì thay đổi. Từ mỗi chất một phần, họ thu được hai phần ba phần ester. Hãy lấy hằng số ở đó, $K = 4$, và hỏi xem thêm alcohol thì được gì.

::: derivation der:acy-ester-share (Từ hằng số ra phần ester)
*Lúc đầu.* Một phần acid, $n$ phần alcohol, không có ester và không có nước. Một phần có thể là một mol, và thể tích sẽ tự triệt tiêu.

*Lúc cuối.* Gọi $x$ là phần acid đã trở thành ester. Khi đó có $x$ phần ester, $x$ phần nước, $1 - x$ phần acid và $n - x$ phần alcohol.

*Thay vào.* Trên tử có hai chất và dưới mẫu có hai chất, nên thể tích triệt tiêu:

$$ K = \frac{[\text{ester}][\text{nước}]}{[\text{acid}][\text{alcohol}]} = \frac{x^2}{(1-x)(n-x)} $$ {#eq:acy-share}

*Trường hợp các phần bằng nhau.* Với $n = 1$, vế phải là bình phương của $x/(1-x)$. Vậy $x/(1-x) = \sqrt K$, và

$$ x = \frac{\sqrt K}{1 + \sqrt K} $$

Với $K = 4$, kết quả là $2/3$, đúng như số đo.

*Trường hợp chung.* Nhân ra và xếp theo luỹ thừa của $x$:

$$ (K-1)\,x^2 - K(n+1)\,x + Kn = 0 $$

Đây là một phương trình bậc hai. Hãy lấy nghiệm không lớn hơn 1, vì không ai thu được nhiều ester hơn số acid đã có.
:::

::: example ex:acy-more-alcohol (Hai, năm và mười phần alcohol)
*Bao nhiêu acid trở thành ester khi có 1, 2, 5 và 10 phần ethanol?*

*Đoán trước đã.* Với hai phần, có được 100% không? Với mười phần thì sao?

*Hai phần, $K = 4$.* Phương trình là $3x^2 - 12x + 8 = 0$. Các nghiệm là $x = 0{,}845$ và $x = 3{,}15$. Nghiệm thứ hai không thể xảy ra.

*Cả bốn trường hợp.*

| Số phần alcohol | 1 | 2 | 5 | 10 |
| ---------------- | ---: | ---: | ---: | ---: |
| phần ester với $K = 4$, % | 67 | 85 | 94 | 97 |
| phần ester với $K = 1$, % | 50 | 67 | 83 | 91 |

*Điều đó có nghĩa gì.* Phần alcohol thêm đầu tiên cho thêm 18 điểm phần trăm. Năm phần cuối cùng, tất cả gộp lại, cho 3. Bạn trả ngày càng nhiều để được ngày càng ít.

*Kiểm tra.* Thay $x = 0{,}845$ vào @eq:acy-share: $0{,}714/(0{,}155 \times 1{,}155) = 3{,}99$. Tốt.
:::

::: figure fig:acy-share-of-ester {fig=o2-05-share-of-ester width=1}
Phần acid trở thành ester, theo số phần alcohol cho một phần acid. Hai đường cong là tính toán. Các chấm được đo vào thế kỉ mười chín, và Nernst đã in chúng năm 1904 [@nernst1904, p. 449].
:::

Các chấm trong @fig:acy-share-of-ester là những phép đo cũ của Tập P2. Chúng nằm sát đường ứng với 4, và đường ấy được vẽ mà không dùng đến chấm nào.

## Hai cách đẩy {#sec:acy-push}

Một thừa số bốn không phải là ý kiến mạnh mẽ gì. Vậy chỉ cần đẩy nhẹ là cân bằng này dời đi, và có hai cách đẩy.

Cách thứ nhất bạn đã làm rồi: *thêm một trong hai bạn phản ứng*. Người ta chọn bạn rẻ hơn. Cách thứ hai tốt hơn, và hoàn toàn không cần thêm bạn phản ứng nào: *lấy bớt một sản phẩm*. Khi nước rời đi, hỗn hợp không còn ở trạng thái nghỉ nữa, và thêm ester hình thành để bù lại. Khi gần hết nước thì gần hết acid đã trở thành ester.

::: figure fig:acy-water-leaves {fig=o2-05-why-the-flask-loses-water width=1}
Hai hỗn hợp bắt đầu giống nhau. Ở hỗn hợp bên trái, mọi thứ ở lại với nhau, và phản ứng nghỉ ở hai phần ba. Ở hỗn hợp bên phải, nước đi ra ngoài, và ester tăng lên cho đến khi acid gần hết. Các khối được tính với K = 4.
:::

Còn nếu bạn muốn ester đi chứ không phải đến? Khi đó hãy làm ngược lại, và cho nó thật nhiều nước. Vẫn hằng số ấy và vẫn acid ấy, bây giờ lại dẫn về acid và alcohol. Một chiếc bình, một chất xúc tác, hai chiều: bạn quyết định bằng lượng chất.

Hãy kéo hai con trượt trong @fig:acy-push. Con trượt nào có ích hơn khi $K$ nhỏ, và con trượt nào khi $K$ lớn?

::: figure fig:acy-push {fig=o2-05-push-the-ester width=1 interactive=push-the-ester}
Phần ester khi có từ 0,5 đến 20 phần alcohol, với hằng số từ 0,1 đến 10. Bốn khối cho thấy trong hỗn hợp lúc cuối có gì.
:::

## Có base thì không có đường về {#sec:acy-with-base}

Bây giờ đến người anh em sinh đôi kia. Hydroxide không phải là một chất xúc tác gắn vào rồi lại rời ra. Nó là một bạn phản ứng, nó đi vào, và ở lại trong sản phẩm.

::: figure fig:acy-base-ends-it {fig=o2-05-base-ends-it width=1}
Ethyl acetate và hydroxide. Hai giai đoạn đầu đi được cả hai chiều. Giai đoạn thứ ba chỉ đi một chiều, vì acid trao proton của nó cho một base mạnh. Không khung nào có dấu cộng ở nguyên tử oxygen, vì trong môi trường base không có gì giữ lại một proton thừa.
:::

Hai khung đầu của @fig:acy-base-ends-it là con đường bạn đã biết, A rồi L. Thứ đi ra từ động tác L là acetic acid, và đứng cạnh nó là một ion ethoxide, một base mạnh. Bạn không cần hỏi hai chất ấy sẽ làm gì. Proton chuyển sang, và không quay lại.

"Không quay lại" chắc đến đâu? Hãy lấy các con số. Acetic acid có 4,76 và ethanol có 15,9, nên hằng số của giai đoạn thứ ba là $10^{11{,}1}$, một trăm nghìn triệu. Còn lại là một ion acetate. Nó đứng ở bậc thấp nhất của cái thang, và ethanol không có cơ hội nào với nó.

Hãy nhớ lại câu hỏi còn bỏ ngỏ ở @sec:acy-two-hills. Trong phân tử ở giữa, hydroxide là nhóm rời tốt hơn, nên nhiều phân tử ở giữa quay lại. Việc đó tốn thời gian, ngoài ra không mất gì. Phân tử nào đi qua được đến acid thì bị giữ lại ngay và không bao giờ trở về. Sau một thời gian đủ dài, tất cả đều đã bị giữ lại.

::: example ex:acy-how-far-with-base (Với base thì phản ứng đi xa đến đâu?)
*Hằng số của phản ứng ester + hydroxide cho acetate + ethanol là bao nhiêu? Hãy dùng $K = 4$ cho phản ứng tạo ester, và bảng các acid.*

*Đi qua hai giai đoạn.* Trước hết ester nhận nước. Đó là phản ứng tạo ester đi ngược, nên hằng số của nó là $1/4$. Với 55 mol/L cho nước,

$$ \frac{[\text{acid}][\text{alcohol}]}{[\text{ester}]} = \frac{55}{4}\ \text{mol/L} \approx \qty{14}{mol/L} $$

Rồi acid trao proton cho hydroxide. Hằng số của giai đoạn này là $K_\mathrm{a}/K_\mathrm{w} = 10^{14{,}00 - 4{,}76} = 10^{9{,}24}$, tính bằng L/mol.

*Nhân lại.* $14 \times 1{,}7 \times 10^{9} = 2{,}4 \times 10^{10}$.

*Điều đó có nghĩa gì.* Lấy ester và hydroxide bằng nhau trong nước. Khi phản ứng nghỉ, tỉ số giữa phần đã tạo ra và phần còn lại là căn bậc hai của con số này, 150 000. Vậy cứ 150 000 phân tử ester thì còn lại một.

*Con số này chắc đến đâu?* Số 4 được đo trong một hỗn hợp có ít nước, còn chúng ta dùng nó khi có nhiều nước. Câu trả lời có thể sai vài lần. Trong tay đã có mười luỹ thừa của mười thì điều đó không quan trọng.
:::

Vậy acid và base khác nhau ở chỗ này. Acid cho bạn một cân bằng, và bạn lấy lại được kẻ giúp việc. Base cho bạn tất cả, và bạn trả một hydroxide cho mỗi liên kết ester. Vì thế chúng ta nói "với acid làm chất xúc tác", nhưng chỉ nói "với base".

## Xà phòng {#sec:acy-soap}

Chất béo cũng là ester. Một phân tử chất béo có một phần glycerol với ba cánh tay, và ở mỗi cánh tay có một liên kết ester, phía sau là một mạch dài. Ba liên kết, ba ion hydroxide, ba nhát cắt (@fig:acy-soap).

::: figure fig:acy-soap {fig=o2-05-soap-is-an-ester-cut width=1}
Một chất béo bị cắt ở ba liên kết ester. Glycerol rời đi, và còn lại ba ion carboxylate có mạch dài. Các ion ấy là xà phòng. Hình vẽ cho thấy liên kết nào mở ra, chứ không phải là công thức nấu xà phòng.
:::

Mỗi mảnh tách ra là một ion carboxylate có cái đuôi dài. Đầu của nó hợp với nước, còn đuôi thì không hợp. Đó là xà phòng, và Tập E1 kể nó làm gì với một chiếc áo bẩn. Phản ứng thuỷ phân ester bằng base có cái tên cũ từ đây, *phản ứng xà phòng hoá (saponification)*, từ chữ Latin chỉ xà phòng [@wikipediasaponification2026].

Đây là một hình vẽ, và không ai đọc xong trang này rồi tự nấu xà phòng ở nhà từ chất béo và một base mạnh. Một base mạnh cắt ester ở bất cứ nơi nào nó gặp. Lớp da ngoài và mặt trước của con mắt không có nhãn nào ghi "ở đây thì đừng".

Trong nhà bếp, ester được tiếng tốt hơn. Hãy nhìn @fig:acy-fruit, và nghĩ đến mùi thơm.

::: figure fig:acy-fruit {fig=o2-05-pear-and-pineapple width=1}
Trái cây có mùi của các ester, cùng với những chất khác. Ethyl acetate và 3-methylbutyl acetate góp vào mùi quả lê, còn ethyl butanoate góp vào mùi quả dứa [@wikipediaester2026]. Ảnh: xem danh sách hình.
:::

Một quả chín là hỗn hợp của hàng chục phân tử như thế. Tất cả đều có cùng nhóm C=O với cùng láng giềng, và cái mũi phân biệt chúng nhờ hai mạch. Trang @lab:acy-fruit-smell nói thêm về điều này.

::: check chk:acy-which-way
1. @fig:acy-check-way có bốn mục đích. Với mỗi mục đích, hãy chọn acid hay base, và nói bạn còn làm gì khác với hỗn hợp.
2. Từ các phần bằng nhau, bạn thu được bao nhiêu ester khi $K = 9$? Hãy làm mà không dùng phương trình bậc hai.
3. Một người bạn cho thêm *chất xúc tác acid* để thu được nhiều ester hơn. Bạn ấy được gì?
4. Khung nào của @fig:acy-fischer sẽ sai trong một dung dịch base, và vì sao?
:::

::: figure fig:acy-check-way {fig=o2-05-check-which-way width=1}
Dùng cho câu 1. Bốn mục đích, mỗi mục đích kèm những gì có trong bình lúc đầu.
:::
