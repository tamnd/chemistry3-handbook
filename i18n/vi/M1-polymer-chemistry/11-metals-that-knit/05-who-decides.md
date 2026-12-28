---
title: Ai quyết định?
source: content/M1-polymer-chemistry/11-metals-that-knit/05-who-decides.md
source_hash: 272bfe75
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi đã kể một câu chuyện: một bức tường, một góc, một mặt. Đó là một câu chuyện hay. Nhưng làm sao biết nó đúng? Chưa ai từng thấy bức tường đẩy.

Có một câu chuyện khác, cũng hay không kém. Biết đâu kim loại chẳng có tiếng nói gì. Biết đâu *đơn vị cuối của mạch* mới quyết định: nhóm methyl (metyl) của chính nó đứng vướng ở đó, nên đơn vị tiếp theo vừa hơn khi ở cùng phía.

Cả hai câu chuyện đều cho một mạch có hầu hết các nhóm ở một phía. Chỉ từ chất dẻo đã xong, làm sao bạn phân biệt được chúng? Hãy nghĩ về điều đó trước khi đọc tiếp. Sự giúp đỡ đến từ một nơi không ngờ: từ chính các *lỗi*.

## Sau một lỗi thì chuyện gì xảy ra? {#sec:tac-after-error}

::: figure fig:tac-signatures {fig=m1-11-one-error-two-signatures width=1}
Một lỗi, và cái đến sau nó. Bên trên tâm quyết định, bên dưới đơn vị cuối quyết định.
:::

Giả sử kim loại quyết định, tức là *tâm* quyết định. Nó có một góc, và một đơn vị đã lọt vào sai cách. Đơn vị tiếp theo làm gì? Góc vẫn như trước. Vậy đơn vị tiếp theo vào đúng, như thể chẳng có chuyện gì. Chỉ một chiếc răng của lược đứng sai phía, và nó có một chữ $r$ ở bên trái *và* một chữ $r$ ở bên phải (@fig:tac-signatures, bên trên).

Bây giờ giả sử đơn vị cuối quyết định, và nó nói "hãy làm như tôi". Một đơn vị đã lọt vào sai cách. Đơn vị tiếp theo nhìn nó và làm theo. Đơn vị sau nữa cũng thế. Cả phần còn lại của mạch đứng ở phía bên kia, và chỉ có *một* chữ $r$.

Vậy hãy đếm những lỗi đi từng cặp. Ý tưởng chỉ có thế, phần còn lại là tính toán.

::: figure fig:tac-coin-or-pattern {fig=m1-11-coin-or-pattern width=1 interactive=coin-or-pattern}
Ba quy tắc, và cùng hai mươi lần bốc thăm cho mỗi quy tắc. Hãy để mạch lớn lên từng đơn vị và đếm các chữ. Do một chương trình vẽ, không phải số đo.
:::

Hãy để các mạch lớn lên trong @fig:tac-coin-or-pattern. Theo quy tắc của tâm, các chữ $r$ đến từng đôi. Theo quy tắc của đầu mạch, chúng đến lẻ từng chữ.

## Hai định luật {#sec:tac-two-laws}

Để thử bằng con số, ta cần phần của các khúc ba: $mm$, $mr$ và $rr$.

::: law law:tac-site (Nếu tâm quyết định) {lean="none: một mô hình cho những phần đo được"}
Mỗi đơn vị chọn phía đúng với xác suất $\sigma$, dù đơn vị trước nó đã làm gì. Khi đó
$$ mm = 1 - 3\sigma(1-\sigma) , \qquad mr = 2\sigma(1-\sigma) , \qquad rr = \sigma(1-\sigma) , $$ {#eq:tac-site}
và vì thế
$$ \frac{2\,rr}{mr} = 1 . $$ {#eq:tac-site-test}
:::

::: law law:tac-coin (Nếu đơn vị cuối quyết định) {lean="none: một mô hình cho những phần đo được"}
Mỗi đơn vị chọn cùng phía với đơn vị trước nó với xác suất $P$. Khi đó
$$ mm = P^2 , \qquad mr = 2P(1-P) , \qquad rr = (1-P)^2 , $$ {#eq:tac-end}
và vì thế
$$ \frac{4\,mm\,rr}{mr^2} = 1 . $$ {#eq:tac-end-test}
:::

Định luật thứ hai là một đồng xu cho *các chữ*. Mỗi chữ được tung riêng, với xác suất $P$ cho $m$. Vì thế $mm$ chỉ đơn giản là $P$ nhân $P$. Định luật thứ nhất là một đồng xu cho *các đơn vị*, và khi đó các chữ không còn độc lập với nhau.

::: derivation der:tac-site-pentad (Từ một phần đến ba, và đến năm) {lean="none: các tích và tổng của các phần, viết ra đầy đủ"}
*Ta giả sử gì.* Tâm chọn phía đúng với xác suất $\sigma$ và phía sai với xác suất $1 - \sigma$. Nó không có trí nhớ.

*Ba nhóm ở một phía.* Cả ba đúng, hoặc cả ba sai:
$$ mm = \sigma^3 + (1-\sigma)^3 = 1 - 3\sigma(1-\sigma) . $$

*Luân phiên.* Đúng, sai, đúng, hoặc sai, đúng, sai:
$$ rr = \sigma^2(1-\sigma) + \sigma(1-\sigma)^2 = \sigma(1-\sigma) . $$
Ở bước cuối ta đưa $\sigma(1-\sigma)$ ra ngoài, và cái còn lại trong ngoặc là $\sigma + (1 - \sigma) = 1$.

*Phần còn lại.* Ba phần cộng lại bằng 1, nên $mr = 2\sigma(1-\sigma)$. Đó là hai lần $rr$, với mọi $\sigma$.

*Năm nhóm ở một phía.* Lại như thế với năm:
$$ mmmm = \sigma^5 + (1-\sigma)^5 . $$ {#eq:tac-pentad}

*Đi ngược lại.* Một bài báo cho $mm$, và ta hỏi $\sigma$. Từ @eq:tac-site, $\sigma(1-\sigma) = (1 - mm)/3$. Đó là một phương trình bậc hai, và nghiệm lớn hơn của nó là
$$ \sigma = \frac{1 + \sqrt{1 - \tfrac43(1 - mm)}}{2} . $$ {#eq:tac-sigma}
:::

*Đồng xu* của phần mở đầu ở đâu? Hãy đặt $\sigma = 1/2$ hoặc $P = 1/2$. Cả hai định luật đều cho 25, 50 và 25 phần trăm, và cả hai phép thử đều cho 1. Một đồng xu qua được cả hai, vì với đồng xu thì không ai quyết định gì.

## Các con số từ đâu ra {#sec:tac-where-from}

Làm sao đếm được các khúc ba trong một chất dẻo? Bằng một nam châm. Nguyên tử carbon (cacbon) của một nhóm methyl phát ra một tín hiệu trong phổ cộng hưởng từ (Tập A2), và vị trí vạch của nó phụ thuộc một chút vào các láng giềng. Một nhóm methyl ở giữa $mm$ đứng gần 21,5 ppm, ở giữa $rr$ thì gần 20 ppm [@wang2023].

::: figure fig:tac-spectrum {fig=m1-11-triads-in-a-spectrum width=1}
Ba nhóm vạch của nguyên tử carbon methyl. Bên trên là một mạch của đồng xu, bên dưới là một mẫu có 87 % $mm$. Vị trí lấy từ một bài báo [@wang2023], độ cao theo các phần, còn hình dạng là hình vẽ.
:::

Diện tích dưới ba nhóm vạch chính là ba phần (@law:shi-area-counts ở Tập A2). Vậy bốn con số mà chương này hứa với bạn là ba diện tích và thêm một diện tích nữa, của vạch ứng với $mmmm$.

::: example ex:tac-test (Trong chiếc hộp, ai quyết định?)
Một bài báo năm 2023 có một polypropylene (polipropilen) làm ở một loại tâm kim loại [@barranco2023]. Nó cho $mm = 87{,}0\,\%$, $mr = 8{,}5\,\%$ và $rr = 4{,}4\,\%$.

*Phép thử của tâm.* $2 \times 4{,}4 / 8{,}5 = 1{,}04$.

*Phép thử của đầu mạch.* $4 \times 87{,}0 \times 4{,}4 / 8{,}5^2 = 21$.

Con số thứ nhất gần 1, con số thứ hai thì xa. Tâm quyết định. Nếu đơn vị cuối đã quyết định thì với cùng phần $mm$ ấy sẽ hầu như không có $rr$: 0,5 % chứ không phải 4,4 %.
:::

Ba diện tích, hai phép chia, và câu chuyện thứ hai bị loại. Thế là câu chuyện thứ nhất đã được chứng minh? Chưa. Nó chỉ mới qua được một phép thử mà nó có thể đã trượt. Vậy hãy cho nó một phép thử khó hơn.

## Một con số mà không ai cho ta biết {#sec:tac-foretell}

Ta đã lấy $mm$, $mr$ và $rr$ từ bài báo. Chỉ từ $mm$, ta được $\sigma$, và từ $\sigma$ định luật dự báo phần của *năm* nhóm ở một phía. Bài báo cũng đã đo con số này.

::: example ex:tac-foretell-mmmm (Dự báo năm từ ba)
*Mẫu thứ nhất.* $mm = 0{,}870$. Vậy $\sigma = \tfrac12\left(1 + \sqrt{1 - \tfrac43 \times 0{,}130}\right) = 0{,}955$.

Khi đó $mmmm = 0{,}955^5 + 0{,}045^5 = 0{,}793$. Bài báo đo được 0,786.
:::

::: example ex:tac-second-sample (Cũng thế với một chất xúc tác khác)
Bài báo có một chất xúc tác thứ hai, và các mạch của nó dài hơn nhiều. Ở đây $mm = 0{,}895$, nên $\sigma = 0{,}964$ và $mmmm = 0{,}831$. Bài báo đo được 0,827.
:::

::: figure fig:tac-pentads {fig=m1-11-pentads-foretold width=1}
Cả chín mẫu của bài báo: phần $mmmm$ dự báo chỉ từ $mm$, so với phần đo được.
:::

Cả chín đều khớp (@fig:tac-pentads). Khoảng cách lớn nhất là 1,8 điểm phần trăm. Nhưng hãy nhìn kĩ: *mọi* điểm đều nằm cao hơn đường thẳng một chút, không điểm nào thấp hơn. Sự tình cờ khó mà làm thế chín lần liền. Vậy có một điều nhỏ nào đó mà định luật đơn giản không biết. Đó có thể là cách đọc các diện tích, hoặc vài đơn vị thuộc loại khác trong mạch. Đó không phải là một hỗn hợp của những tâm tốt và tâm kém: điều này sẽ đẩy các điểm xuống *dưới* đường thẳng, như một bài tập cho thấy (@exr:tac-two-sites). Bài báo không cho sai số của các phần, nên ta không nói được.

::: figure fig:tac-two-models {fig=m1-11-test-of-two-models width=1}
Chín mẫu giữa hai định luật. Đường thẳng là tâm, đường cong là đầu mạch.
:::

@fig:tac-two-models đặt cả chín mẫu vào mặt phẳng của hai định luật. Phép thử chắc đến đâu? Các phần được in với một chữ số sau dấu phẩy, và ba phần cộng lại được từ 99,2 đến 100,0. Nếu mỗi phần sai nửa điểm thì phép thử của tâm ở mẫu thứ nhất có thể cho bất cứ số nào từ 0,87 đến 1,23. Thế là rộng. Mà phép thử kia vẫn cho ít nhất là mười lăm. Vậy con số 1,04 là nhờ may, nhưng *lời phán quyết* thì không.

::: example ex:tac-how-many-errors (Bao nhiêu lỗi trong một nghìn?)
Phần của phía sai là $1 - \sigma$. Với mẫu thứ nhất, đó là $1 - 0{,}955 = 0{,}045$: 45 trong 1000 đơn vị. Với mẫu thứ hai là 36.

Hãy so con số này với 21 % và 17 % các khúc năm không phải $mmmm$. Một đơn vị sai nằm trong năm khúc năm, nên nó làm hỏng cả năm khúc ấy. Vì thế các phần $mmmm$ trông tệ hơn các mạch thật nhiều đến vậy.
:::

## Một loại tâm hay nhiều? {#sec:tac-one-kind}

Có một cách thứ hai để nhìn kim loại, và bạn đã biết nó. Nếu mọi tâm đều như nhau, và mạch nào cũng rời ra một cách ngẫu nhiên, thì định luật Flory đúng, và độ đa phân tán bằng 2 (Chương 5). Nếu có nhiều loại tâm, và mỗi loại có độ dài trung bình riêng, thì hỗn hợp phân tán rộng hơn.

::: figure fig:tac-dispersity {fig=m1-11-dispersity-of-one-site width=1}
Độ đa phân tán của các mẫu từ ba bài báo. Vạch đứt là một loại tâm và không có gì ngoài ngẫu nhiên.
:::

Trong @fig:tac-dispersity, các chất xúc tác có một loại tâm nằm giữa 1,8 và 2,9, quanh vạch ấy [@barranco2023; @xu2019]. Phần lớn các chất xúc tác rắn nằm xa về bên phải, một chất ở 16 [@wang2023]. Ba điểm rỗng là các chất xúc tác một loại tâm đặt trên một chất độn, một thứ bột silica trong chất dẻo. Chúng có từ 4,4 đến 4,9. Vậy trên chất độn, các tâm không còn như nhau nữa.

Nhưng đừng đọc ngược lại. Một chất xúc tác rắn có 2,4, và trong hình này nó trông như chỉ có một loại tâm. Một con số gần 2 *cho phép* nghĩ đến một loại tâm. Nó không chứng tỏ điều đó.

Và một lời cảnh báo cho phép thử của tâm. Nó không nhìn thấy một hỗn hợp. Ở mỗi loại tâm, $mr$ bằng hai lần $rr$, nên trong hỗn hợp cũng bằng hai lần $rr$, và phép thử cho 1. Chỉ có phần của năm nhóm ở một phía là lớn hơn số mà định luật dự báo.

::: check chk:tac-decides (Ai quyết định?)
::: figure fig:tac-check-decides {fig=m1-11-check-who-decides width=1}
Ba mẫu với các phần của chúng. Do chúng tôi đặt ra cho phần tự kiểm tra này.
:::

1. Hãy làm cả hai phép thử cho A, B và C.
2. Ai quyết định trong A? Còn trong B?
3. Bạn nói gì về C?
4. Trong mẫu nào của ba mẫu, bạn sẽ tìm thấy một chữ $r$ đơn độc với nhiều chữ $m$ ở cả hai bên?
:::
