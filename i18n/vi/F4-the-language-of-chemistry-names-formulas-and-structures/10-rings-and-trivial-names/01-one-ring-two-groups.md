---
title: Một vòng, hai nhóm
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/10-rings-and-trivial-names/01-one-ring-two-groups.md
source_hash: e8e1d559
translator: agent:vi-2026-12
reviewed_by: ""
---

Mạch có hai đầu, và ta đánh số từ một trong hai đầu ấy. Vòng thì không có đầu nào. Vậy đếm bắt đầu từ đâu, và ai quyết định?

## Vòng không có vị trí thứ nhất {#sec:rin-first}

Hãy gắn một nguyên tử chlorine vào benzene rồi vẽ phân tử. Có sáu đỉnh để chọn, và @fig:rin-no-start vẽ đủ cả sáu. Sáu hình vẽ, nhưng mấy phân tử? Xoay trang giấy đi một phần sáu vòng, hình này sẽ thành hình kế bên.

::: figure fig:rin-no-start {fig=f4-10-hexagon-has-no-start width=1}
Một phân tử chlorobenzene, vẽ sáu lần. Dấu chấm đánh dấu đỉnh trên cùng của tờ giấy. Nó đứng yên trong khi vòng xoay.
:::

Tờ giấy có đỉnh trên cùng. Phân tử thì không. Nó lộn nhào trong chất lỏng, và chẳng có carbon nào là carbon phía trên. Vì vậy chỉ có một chlorobenzene và một methylbenzene, và cả hai tên không cần số. "1-methylbenzene" không nói thêm gì so với "methylbenzene", vì bắt đầu đếm từ đỉnh nào thì đỉnh ấy thành số 1.

Đây là chỗ hình lục giác trên giấy hay làm người ta lạc hướng. Họ cho đỉnh trên cùng số 1 vì nó ở trên, rồi đi một vòng, và mỗi hình vẽ lại ra một tên khác. Hãy bắt đầu từ một nhóm. Khi trên vòng có nhóm thứ hai, các con số mới bắt đầu nói lên điều gì đó.

::: definition def:rin-lowest-in-a-ring (Các con số trong một vòng) {lean="none: một quy tắc đặt tên; phần chứng minh được là phép đếm các dạng ở dưới"}
Các vị trí của một vòng được đánh số lần lượt theo vòng. Có thể bắt đầu đếm từ bất cứ đỉnh nào, và đi theo chiều nào cũng được. Nếu tên có một nhóm ở đuôi thì nhóm ấy mang số 1. Sau đó chọn cách đếm cho các nhóm còn lại bộ số nhỏ nhất. Nếu hai cách vẫn ngang nhau, số nhỏ hơn thuộc về nhóm đứng trước theo thứ tự chữ cái.
:::

Một vòng sáu có $6 \times 2 = 12$ cách đánh số, vì có sáu đỉnh để bắt đầu và hai chiều để đi. Bạn không phải thử hết. Hãy bắt đầu từ một nhóm và đi về phía nhóm gần nhất.

## Ba cách cho hai nhóm {#sec:rin-two}

Bây giờ là hai nhóm methyl trên một vòng. Đó là xylene, và @fig:rin-three-of-two vẽ chất lỏng trong ba cái chai của cửa hàng.

::: figure fig:rin-three-of-two {fig=f4-10-three-of-two width=1}
Ba xylene. Hãy đếm số bước từ nhóm methyl này đến nhóm methyl kia dọc theo vòng, theo phía ngắn hơn: một, hai hoặc ba.
:::

::: definition def:rin-ortho-meta-para (Ortho, meta và para) {lean="none: ba từ cho ba khoảng cách trên một vòng"}
Ba từ **ortho, meta và para** cho biết khoảng cách giữa hai nhóm trên một vòng benzene. *Ortho*: hai nhóm ở hai carbon cạnh nhau, vị trí 1 và 2. *Meta*: giữa chúng có một carbon, vị trí 1 và 3. *Para*: chúng đối diện nhau, vị trí 1 và 4. Trong tên, ba từ này viết tắt là *o-*, *m-* và *p-*.
:::

Vậy *o*-xylene là 1,2-dimethylbenzene, *m*-xylene là 1,3-dimethylbenzene và *p*-xylene là 1,4-dimethylbenzene. Nhiệt độ sôi của ba chất chênh nhau chưa đến bảy độ. Nhưng nhiệt độ đông đặc thì cách nhau rất xa, như bạn thấy trong bảng [@pubchem2026]. Phân tử *p*-xylene dài và thẳng nên xếp rất khít trong tinh thể. Phần lớn các vòng có hai nhóm đều như thế: dạng para nóng chảy ở nhiệt độ cao nhất [@wikipediaarene2026].

| Chai | Tên hệ thống | Nóng chảy (°C) | Sôi (°C) |
| :------- | :------------------ | --------: | --------: |
| *o*-xylene | 1,2-dimethylbenzene | −25 | 144 |
| *m*-xylene | 1,3-dimethylbenzene | −48 | 139 |
| *p*-xylene | 1,4-dimethylbenzene | 13 | 138 |

Nhưng có đúng là chỉ có ba? Và biết đâu hai trong ba chất ấy chỉ là một phân tử vẽ hai kiểu? Đi qua hết các cặp đỉnh thì trả lời được cả hai câu, và kết quả nằm ở @fig:rin-fifteen-pairs.

::: figure fig:rin-fifteen-pairs {fig=f4-10-fifteen-pairs width=1}
Cả 15 cách đặt hai nhóm giống nhau lên một hình lục giác, xếp thành ba chồng. Trong một chồng, xoay hoặc lật tờ giấy thì hình nào cũng thành được hình khác.
:::

::: derivation der:rin-three (Ba dạng, không hơn không kém)
Hãy xoay vòng cho đến khi một trong hai nhóm nằm ở đỉnh 1. Nhóm kia khi ấy ở 2, 3, 4, 5 hoặc 6. Bây giờ lật vòng qua trục đi qua đỉnh 1 và đỉnh 4. Đỉnh 1 đứng yên, 2 đổi chỗ với 6, và 3 đổi chỗ với 5. Vậy 6 cho cùng phân tử với 2, và 5 cho cùng phân tử với 3. Còn lại 2, 3 và 4. *Có nhiều nhất ba dạng.*

Tiếp theo, hãy đếm số bước giữa hai nhóm dọc theo vòng, theo phía ngắn hơn. Với 2 là một bước, với 3 là hai và với 4 là ba. Khi xoay hoặc lật vòng, số bước không đổi. Vậy trong ba dạng, không dạng nào thành dạng khác được, và *có ít nhất ba dạng*.

Trong lập luận này, không chỗ nào cần đến việc hai nhóm giống nhau. Nếu đỉnh 1 là chlorine và nhóm methyl ở một chỗ khác, ta cũng đếm được ba.
:::

::: lean der:rin-three
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng hai hình vẽ cho cùng một phân tử khi và chỉ khi hai nhóm cách nhau cùng một số bước, tính theo phía ngắn hơn. Lean cũng kiểm tra rằng hai nhóm có thể đổi chỗ cho nhau mà không sinh ra phân tử mới. Trên sáu đỉnh có ba dạng. Chứng minh được viết cho một vòng có số đỉnh tuỳ ý, các đỉnh như nhau. Còn việc sáu đỉnh của benzene như nhau thì được đưa vào làm giả thiết, và đó là chuyện của hoá học.
:::

Nếu bạn dự đoán là sáu, có lẽ bạn đã đếm các chỗ trên tờ giấy. Nếu bạn dự đoán là hai, có lẽ bạn đã nghĩ đến hai đỉnh cạnh nhau và hai đỉnh đối diện, vì *meta* rất dễ bị bỏ sót.

::: example ex:rin-three-xylenes (Mười lăm hình vẽ, ba cái chai)
Có $6 \times 5 / 2 = 15$ cách đặt hai nhóm methyl lên sáu đỉnh: sáu cách chọn cho nhóm này, năm cho nhóm kia, rồi lấy một nửa vì hai nhóm giống nhau. 15 hình vẽ ấy chia cho ba cái chai thế nào?

*Ortho.* Hai đỉnh cạnh nhau là một cạnh của hình lục giác, và có 6 cạnh.

*Meta.* Từ mỗi đỉnh, đi hai bước theo chiều kim đồng hồ. Ta được 6 cặp, không cặp nào hai lần.

*Para.* Từ mỗi đỉnh, đi ba bước. Ta được 6 cặp, nhưng mỗi cặp hai lần, vì đi thêm ba bước nữa là về chỗ cũ. Vậy có 3 cặp.

*Kiểm tra.* $6 + 6 + 3 = 15$. Không thiếu hình nào. Ba chồng ở @fig:rin-fifteen-pairs có số hình như thế.
:::

Số hình trong mỗi chồng còn có ích trong phòng thí nghiệm. Hãy tưởng tượng một cái máy gắn nhóm thứ hai vào vòng một cách mù quáng. Nó trúng vị trí *ortho* nhiều gấp đôi vị trí *para*, vì có hai chỗ loại trước và một chỗ loại sau. Phản ứng thật thì không mù quáng, và Tập O2 cho thấy chúng ưa vị trí nào.

Trước khi đi tiếp, hãy thử mắt mình với @fig:rin-turn. Ở đó có một vòng *meta* ở nhiều tư thế, và tư thế nào cũng phải cho bạn cùng một tên.

::: figure fig:rin-turn {fig=f4-10-turn-the-ring width=1 interactive=turn-the-ring}
Hãy xoay vòng, và sau mỗi bước hãy đọc lại tên. Chỗ trên tờ giấy thì đổi, còn tên thì không.
:::

Bạn sẽ gặp các chữ cái này trên chai, trên nhãn và trong lời nói, nên bạn phải đọc được chúng. Khi viết thì dùng số an toàn hơn. Các chữ cái có một quá khứ rắc rối. Năm 1867, Wilhelm Körner đem ba từ này vào vòng benzene, và *ortho* của ông là 1,4 của chúng ta, còn *meta* của ông là 1,2 của chúng ta. Các nhà hoá học khác lại dùng kiểu khác. Mãi đến năm 1879, Hội Hoá học ở London mới định ra cách dùng như ngày nay [@wikipediaarene2026]. Vì vậy, chữ *o-* trong một bài báo năm 1868 có thể là chất mà ta gọi là *para*. Một cặp số thì không trôi dạt như thế được.

## Viên băng phiến {#sec:rin-mothball}

Hai nguyên tử chlorine ở vị trí 1 và 4 cho 1,4-dichlorobenzene, hay *p*-dichlorobenzene. Đó là một chất rắn màu trắng. Ở nhiệt độ phòng nó thành hơi mà không nóng chảy trước, và hơi ấy xua con nhậy, loài bướm nhỏ có ấu trùng ăn quần áo len. @fig:rin-mothball đi theo nó từ tủ quần áo đến hình lục giác.

::: figure fig:rin-mothball {fig=f4-10-three-views-mothball width=1}
Viên băng phiến, các phân tử của nó và công thức của chúng. Phân tử nào cũng phẳng, và trong chất rắn các phân tử phẳng nằm sát nhau.
:::

Hơi ấy không chỉ hại con nhậy. Từ năm 2008, Liên minh châu Âu đã cấm dùng chất này trong băng phiến, vì nó có thể gây ung thư [@wikipediadcb2026]. Dòng chữ nhỏ trên gói cho biết bên trong là chất nào: chất này, hoặc naphthalene (Mục 10.4), hoặc camphor, cũng ở mục ấy. Khi đọc nhãn thì để gói đóng kín, và chỗ của gói là nơi không đứa trẻ nào với tới. Băng phiến là chất độc khi nuốt phải, và trẻ nhỏ tưởng nó là kẹo. Chỉ một viên cũng có thể gây hại nặng cho một đứa trẻ nhỏ [@npicmothballs].

Hai dạng kia cũng có thật. 1,2- và 1,3-dichlorobenzene là chất lỏng ở nhiệt độ phòng. Chúng nóng chảy ở −17 °C và −25 °C, còn dạng 1,4 nóng chảy ở 53 °C [@pubchem2026]. Từ hai chất ấy không ai vo thành viên được. Một bước trên vòng quyết định đó là chất rắn hay chất lỏng.

## Ba nhóm và nhiều hơn {#sec:rin-more}

Với ba nhóm thì các chữ cái chịu thua. *Ortho* so với nhóm nào trong hai nhóm kia? Các con số thì vẫn dùng được, chỉ cần chọn giữa các cách đếm. @fig:rin-number có một phân tử với bốn trong mười hai cách đếm của nó.

::: figure fig:rin-number {fig=f4-10-number-to-lowest width=1}
Một vòng có chlorine, bromine và một nhóm methyl, đánh số theo bốn cách. Bộ thứ nhất, 1,2,4, là nhỏ nhất, và tên là 2-bromo-1-chloro-4-methylbenzene.
:::

Hãy so sánh các bộ số từ trái sang. Bộ nào cũng bắt đầu bằng 1. Hai bộ có số tiếp theo là 2, vậy hai bộ kia bị loại. Trong hai bộ còn lại, một bộ kết thúc bằng 4 và một bộ bằng 5, nên 4 thắng. Ở đây chưa cần đến thứ tự chữ cái. Nó xếp *bromo* trước *chloro* trong tên, nhưng nó không chọn số.

::: example ex:rin-more-groups (Ba nhóm cho bao nhiêu dạng?)
Lấy ba nhóm gắn lên benzene. Có thể có bao nhiêu phân tử nếu cả ba nhóm khác nhau, nếu hai nhóm giống nhau, và nếu cả ba giống nhau?

*Khác nhau cả, X, Y và Z.* Xoay vòng cho X về đỉnh 1. Y còn năm đỉnh để chọn và Z còn bốn, vậy có $5 \times 4 = 20$ hình vẽ. Phép lật qua trục đi qua 1 và 4 ghép chúng thành từng đôi. Có hình nào tự ghép đôi với chính nó không? Chỉ khi cả Y và Z đều đứng yên, mà ngoài đỉnh 1 ra, phép lật chỉ để yên đỉnh 4. Một đỉnh không chứa được cả hai. Vậy 20 hình là 10 đôi, *và có 10 phân tử*.

*Hai nhóm giống nhau, X, Y và Y.* X lại ở đỉnh 1. Hai nhóm Y chiếm hai trong năm đỉnh còn lại, và có 10 cặp như thế. Phép lật để yên hai cặp, 2,6 và 3,5. Tám cặp kia thành 4 đôi. Vậy có $2 + 4 = 6$ phân tử.

*Giống nhau cả.* Có thể viết hết các bộ số ra: 1,2,3 khi ba nhóm đứng liền nhau, 1,2,4, và 1,3,5 khi cứ cách một đỉnh lại có một nhóm. Mọi cách chọn ba đỉnh khác đều xoay hoặc lật được thành một trong ba cách ấy. *Có 3 phân tử.*

*Trong chai.* Với ba nhóm methyl, các chất là 1,2,3-, 1,2,4- và 1,3,5-trimethylbenzene, và cả ba đều có bản ghi [@pubchem2026].
:::

Càng nhiều nhóm thì số phân tử càng tăng nhanh, như @fig:rin-counts cho thấy.

::: figure fig:rin-counts {fig=f4-10-counts-of-a-ring width=0.8}
Một vòng benzene cho bao nhiêu phân tử, tuỳ theo các nhóm trên nó. X, Y và Z là những nhóm khác nhau.
:::

Bạn cũng có thể để các hình vẽ tự xếp loại. Trong @fig:rin-builder, mỗi hình vẽ mới được xoay và lật cho đến khi rơi vào chồng của phân tử mình, hoặc mở một chồng mới. Bài thực hành trên giấy ở cuối chương làm đúng việc ấy bằng kéo.

::: figure fig:rin-builder {fig=f4-10-two-groups-builder width=1 interactive=two-groups-builder}
Các hình vẽ của cùng một phân tử rơi vào cùng một chồng. Khi một nhóm ở đỉnh 1, có ba hình mỗi hình mở một chồng, còn hai hình kia chỉ cần lật là rơi vào chồng đã có.
:::

## Vòng không có vạch đôi {#sec:rin-cyclohexane}

Quy tắc về số đúng cho mọi vòng. Menthol (mentol), chất làm bạc hà có vị mát, là một vòng sáu chỉ có liên kết đơn. Một vòng trơn mang tên của mạch cùng số carbon, thêm *cyclo* ở trước, vậy đây là một cyclohexane. Nó có một nhóm OH, một nhóm methyl và một nhóm propan-2-yl. @fig:rin-menthol là cách đếm.

::: figure fig:rin-menthol {fig=f4-10-cyclohexane-names width=1}
Menthol, đánh số theo chiều đúng và theo chiều sai. Nhóm OH có đuôi *-ol*, nên ở cả hai hình carbon của nó mang số 1.
:::

OH đứng trên hai nhóm kia, nên ta đếm từ đó. Đi theo chiều này, các nhánh ở 2 và 5. Đi theo chiều kia, chúng ở 3 và 6. Bộ thứ nhất nhỏ hơn ngay ở chỗ đầu tiên hai bộ khác nhau, và tên là 5-methyl-2-(propan-2-yl)cyclohexan-1-ol. Cặp ngoặc tách số 2 bên trong propan-2-yl khỏi số 2 của vòng.

Ở đây có hai điều phải cẩn thận. Các từ *ortho*, *meta* và *para* là của những vòng như benzene, nên đừng dùng cho vòng của menthol. Và khi vòng chỉ có liên kết đơn, phép đếm kiểu "ba dạng" cho kết quả quá nhỏ, vì một nhóm trên vòng ấy có thể đứng phía trên hoặc phía dưới vòng. Chương 11 đếm những dạng này.

## Vòng là phần chính hay là nhánh? {#sec:rin-parent}

Nhiều phân tử có cả vòng lẫn mạch. Phần nào cho cái tên? @fig:rin-parent có ba trường hợp.

::: figure fig:rin-parent {fig=f4-10-ring-or-chain-parent width=1}
Vòng hay mạch? Nhóm được ở đuôi quyết định. Nếu không có nhóm nào như thế thì vòng thắng.
:::

Trước hết hãy tìm nhóm được ở đuôi. Nếu nó gắn vào vòng thì vòng là phần chính. Nếu nó gắn vào mạch thì mạch là phần chính và vòng là nhánh. Vòng benzene làm nhánh có tên là *phenyl*. Vậy $\ce{C6H5CH2CH2OH}$ là 2-phenylethan-1-ol, một trong những chất làm nên mùi hoa hồng [@wikipediaphenethyl2026]. Khi không có nhóm nào ở đuôi, vòng thắng mạch, dù mạch dài bao nhiêu [@wikipediaorganicnames2026]. Vì thế một vòng mang bảy carbon nối thành hàng là heptylbenzene.

Bên cạnh *phenyl* còn có một từ thứ hai trông rất giống, mà lại nhiều hơn phenyl một carbon. @fig:rin-phenyl vẽ cả hai.

::: figure fig:rin-phenyl {fig=f4-10-phenyl-or-benzyl width=1}
Phenyl là vòng, ngoài ra không có gì. Benzyl có thêm một $\ce{CH2}$ giữa vòng và phần còn lại.
:::

[Phenyl]{.idx} là $\ce{C6H5}$, tức là vòng bớt đi một hydrogen. [Benzyl]{.idx} là $\ce{C6H5CH2}$. Người ta hay tưởng ngược lại, vì "benzyl" nghe giống "benzene", và lỗi này phổ biến đến mức bách khoa toàn thư phải nhắc [@wikipediabenzyl2026]. Hãy so sánh hai ester của acetic acid: phenyl acetate là $\ce{CH3COOC6H5}$, còn benzyl acetate, một trong những chất có trong hoa nhài, là $\ce{CH3COOCH2C6H5}$ [@wikipediabenzylacetate2026].

::: pitfall
"Hai nhóm ở bên trái và bên phải, vậy chắc là para." Hãy nhìn các đỉnh, đừng nhìn hai bên tờ giấy. Khi vòng đứng trên một đỉnh và ta đếm từ đỉnh trên cùng, trái và phải có thể là 3 và 5, hoặc 2 và 6, hoặc 2 và 5. Chỉ cặp cuối cùng là đối diện nhau. Hãy đi dọc theo vòng và đếm số bước.
:::

::: check chk:rin-one
1. Viết tên hệ thống của *m*-dichlorobenzene và *p*-xylene.
2. Có người viết "1,5-dimethylbenzene". Sai ở đâu, và người ấy muốn nói phân tử nào?
3. Có bao nhiêu phân tử khác nhau với một chlorine và một bromine trên benzene?
4. Một vòng có bromine và hai nhóm methyl đứng liền nhau. Đếm thế nào là đúng, 1,2,3 hay 1,2,6?
5. Nhóm benzyl có bao nhiêu carbon, và nhóm phenyl có bao nhiêu?
:::
