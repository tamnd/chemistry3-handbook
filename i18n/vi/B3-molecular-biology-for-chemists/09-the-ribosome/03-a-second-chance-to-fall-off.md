---
title: Một cơ hội thứ hai để rơi ra
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/03-a-second-chance-to-fall-off.md
source_hash: f9bb55df
translator: agent:vi-2026-12
reviewed_by: ""
---

Hàng chục loại RNA vận chuyển đã nạp trôi trong tế bào, và gần như tất cả đều sai đối với từ ở vị trí A. Ribosome không có mắt và không có danh sách. Nó chỉ có các cặp chữ, và các cặp chữ giữ yếu. Làm sao một người phán xét tồi như thế lại đúng 999 lần trong 1000, hay còn hơn thế?

## Gần đúng {#sec:rbs-nearly-right}

Phần lớn những cái sai không phải là vấn đề. Nếu hai trong ba chữ không khớp thì gần như không có gì giữ RNA vận chuyển lại, và nó đi mất. Mối nguy đến từ một vài cái *gần* đúng.

::: figure fig:rbs-nearly {fig=b3-09-right-wrong-nearly width=1}
Từ UUC và ba RNA vận chuyển. Các chữ ở phía trên đứng từ 3′ đến 5′. Phía dưới là cặp thứ nhất với các nguyên tử, như nó sẽ đứng trong một vòng xoắn tự do. Các vạch đứt đánh dấu chỗ của các phân tử đường trong một cặp thông thường.
:::

Hãy nhìn hình ở giữa của @fig:rbs-nearly. Từ là UUC và nó có nghĩa là phenylalanine. RNA vận chuyển này mang leucine. Hai chữ của nó ghép đôi tốt. Ở chữ thứ nhất G gặp U, và cặp này cũng có hai liên kết hydrogen. Đó chính là cặp được phép ở chữ thứ ba của một từ (@sec:cdn-wobble). Ở đây, tại chữ thứ nhất, nó sẽ là một lỗi.

Ribosome không đếm liên kết. Nó cảm xem ba cặp có hình dạng thông thường hay không, với các phân tử đường ở chỗ thông thường. Một cặp bị lệch thì khớp kém hơn, nên RNA vận chuyển này được giữ kém hơn, và nó rơi ra sớm hơn. *Sớm hơn, nhưng không phải ngay lập tức.* Tất cả rắc rối là ở đó.

## Một phép thử {#sec:rbs-one-test}

Chúng ta làm cho nó đơn giản hết mức. Một ứng viên ngồi ở vị trí A. Có hai điều có thể xảy ra với nó. Nó rơi ra, hoặc nó đi tiếp vào chuỗi. Điều nào đến trước là chuyện ngẫu nhiên, và điều nhanh hơn thì đến trước thường xuyên hơn.

::: figure fig:rbs-in-and-out {fig=b3-09-in-and-out width=1}
Một phép thử với các tốc độ tự đặt ra. Ứng viên gần đúng vào dễ như ứng viên đúng, và nó đi tiếp cũng dễ như thế. Nó chỉ rơi ra nhanh gấp 100 lần.
:::

Hãy nhìn hai ô cuối của @fig:rbs-in-and-out. Trong 11 ứng viên đúng, một đi tiếp, và mười rơi ra trước. Trong 1001 ứng viên gần đúng, một đi tiếp. Vậy ribosome ưu tiên ứng viên đúng với thừa số $1001/11 = 91$. Thừa số trong việc rơi ra là 100, nên gần như toàn bộ thừa số ấy đã được dùng.

Bây giờ hãy làm cho ribosome vội vàng. Cho cả hai đi tiếp với tốc độ 1000 trong một giây thay vì 1. Trong các ứng viên đúng, 99 % đi tiếp. Trong các ứng viên gần đúng thì là một nửa. Thừa số bây giờ là 2, và sự cẩn thận đã mất. *Một phép thử cần thời gian, vì chỉ thời gian mới cho thấy ai rơi ra.*

Còn nếu nó cứ lấy hết thời gian trên đời? Khi đó thừa số thành 100 và không hơn. Giới hạn này không liên quan gì đến việc cỗ máy khôn đến đâu. Nó đến từ năng lượng. Nếu một ứng viên gần đúng được giữ kém hơn $\Delta\Delta G$, và không có gì khác nhau nữa, thì tỉ lệ lỗi tốt nhất là
$$ f = \mathrm{e}^{-\Delta\Delta G / RT} $$ {#eq:rbs-one-test}
khi hai loại có số lượng bằng nhau (@eq:dhm-share-of-errors). Ở 37 °C, tỉ lệ 1 trên 100 cần 12 kJ/mol, và tỉ lệ 1 trên 10 000 cần 24 kJ/mol. Một cặp bị lệch không cho được nhiều đến thế.

## Nhìn lại lần nữa {#sec:rbs-look-again}

Năm 1974, John Hopfield thấy một lối đi vòng qua giới hạn này. Nó không cần một phép thử tốt hơn. Nó cần chính phép thử tồi ấy *hai lần* [@hopfield1974].

::: figure fig:rbs-second-chance {fig=b3-09-second-chance interactive=second-chance width=1}
Hai phép thử với một khoản trả ở giữa. Trong mỗi phép thử, một nửa số ứng viên đúng rơi ra, và các ứng viên gần đúng rơi ra nhanh gấp 100 lần. Trên màn hình bạn đi qua từng bước, và bạn có thể đổi mức kiên nhẫn của cỗ máy.
:::

Hãy đi theo @fig:rbs-second-chance. Lúc đầu mỗi loại có 10 000.

1. **Phép thử thứ nhất.** Một nửa số ứng viên đúng rơi ra, và còn lại 5000. Trong số gần đúng còn lại 99, vì chúng rơi ra nhanh gấp 100 lần.
2. **Trả tiền.** Mỗi ứng viên còn ở đó tốn một GTP. GTP bị cắt, và không còn lối về. Cỗ máy bây giờ ở một trạng thái mới.
3. **Phép thử thứ hai.** Ứng viên vẫn được giữ bằng chính ba cặp ấy, và nó có thể rơi ra một lần nữa. Trong 5000 ứng viên đúng còn lại 2500. Trong 99 ứng viên gần đúng còn lại 1.

Phép thử thứ nhất cho khoảng 1 lỗi trên 50. Cả hai cùng nhau cho 1 trên 2550. Hai tỉ lệ nhân với nhau, như trong định luật ở @sec:rpl-product. Nếu kiên nhẫn hơn, đó sẽ là 1 trên 100 và 1 trên 10 000.

::: definition def:rbs-kinetic-proofreading (Sự đọc sửa động học) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự đọc sửa động học** là một cách dùng một chênh lệch năng lượng nhiều hơn một lần. Giữa hai phép thử có một bước tốn năng lượng và không chạy ngược. Sau bước ấy, một ứng viên sai có thêm một cơ hội mới để rơi ra.
:::

Jacques Ninio tự mình tìm ra cùng ý này và viết về nó năm 1975. Ông đặt trọng tâm vào sự chậm trễ: một bước tốn thời gian làm cho chênh lệch lớn hơn [@ninio1975].

::: law law:rbs-two-chances (Hai cơ hội nhân với nhau) {lean="none: một phát biểu về tốc độ, được suy ra ở dưới từ hai giả thiết"}
Giả sử một ứng viên sai được giữ kém hơn ứng viên đúng $\Delta\Delta G$, và không có gì khác nhau nữa. Một phép thử để lọt tốt nhất là tỉ lệ $\mathrm{e}^{-\Delta\Delta G/RT}$ của các lỗi. Hai phép thử, với một bước không chạy ngược ở giữa, để lọt tốt nhất là bình phương của tỉ lệ ấy:
$$ f = \mathrm{e}^{-2\,\Delta\Delta G / RT} . $$ {#eq:rbs-two-tests}
Phần lợi này phải được trả tiền, vì một bước không chạy ngược thì dùng năng lượng.
:::

::: derivation der:rbs-two-chances (Vì sao là bình phương) {lean="none: một thương của các tốc độ và giới hạn của nó, quá ngắn cho một chứng minh hình thức"}
Giả sử một ứng viên đúng rơi ra với tốc độ $k$ và một ứng viên sai với tốc độ $D\,k$, trong đó $D = \mathrm{e}^{\Delta\Delta G/RT}$. Cả hai đi tiếp với tốc độ $m$.

*Một phép thử.* Tỉ lệ đi tiếp trước khi rơi ra là
$$ p = \frac{m}{m + k} \quad \text{cho ứng viên đúng,} \qquad q = \frac{m}{m + D k} \quad \text{cho ứng viên sai.} $$
Nếu cả hai đến thường xuyên như nhau, tỉ lệ lỗi là
$$ \frac{q}{p} = \frac{m + k}{m + D k} . $$
Với một cỗ máy kiên nhẫn, $m$ nhỏ hơn $k$ nhiều, và cái còn lại là $1/D$.

*Hai phép thử.* Những ứng viên vào phép thử thứ hai đã qua phép thử thứ nhất, và không cái nào quay lại được. Vậy $p^2$ của số đúng và $q^2$ của số sai qua được cả hai. Tỉ lệ lỗi là $(q/p)^2$, và với một cỗ máy kiên nhẫn thì đó là $1/D^2$.

*Điều đã giả thiết.* Không ai vào phòng thứ hai mà không qua phòng thứ nhất. Nếu điều này hỏng thì bình phương cũng hỏng. Bây giờ chúng ta xem xét nó.
:::

::: example ex:rbs-one-test-two-tests (Một phép thử và hai phép thử)
Một ứng viên gần đúng được giữ kém hơn 12 kJ/mol. Tỉ lệ lỗi tốt nhất ở 37 °C là bao nhiêu, với một phép thử và với hai? Ở đây $RT = 2{,}579\ \text{kJ/mol}$, nên
$$ f_1 = \mathrm{e}^{-12/\qty{2.579}{}} = \qty{0.0095}{} = \qty{0.95}{}\ \% . $$

Với hai phép thử thì đó là bình phương:
$$ f_2 = \qty{0.0095}{}^2 = \qty{9.1}{} \times 10^{-5} = \qty{0.009}{}\ \% . $$

*Tính ngược lại.* Một trên 105 và một trên 11 000. Để có con số thứ hai, một phép thử riêng lẻ sẽ cần 24 kJ/mol. Cỗ máy có được nó mà không cần thêm một liên kết hydrogen nào.
:::

## GTP mua được gì {#sec:rbs-what-gtp-buys}

Vì sao phải trả tiền? Không thể xây hai phép thử nối tiếp nhau và tiết kiệm GTP sao? Hãy thử xây nó.

::: figure fig:rbs-without-paying {fig=b3-09-without-paying width=1}
Cùng hai căn phòng ấy, có trả tiền và không trả tiền. Các con số là tỉ lệ ứng viên gần đúng, cho một cỗ máy kiên nhẫn và $D = 100$.
:::

Một cánh cửa giữa các phân tử không có người gác. Nếu ra được bằng cửa ấy thì cũng vào được. Ở nửa bên phải của @fig:rbs-without-paying không ai trả tiền, nên mọi cửa đều đi được hai chiều. Bây giờ các ứng viên sai vào phòng 2 bằng cửa sau, không qua phép thử thứ nhất nào. Khi mọi thứ đã yên, tỉ lệ trong phòng 2 chỉ phụ thuộc vào việc một ứng viên được giữ tốt đến đâu *ở đó*. Lại là 1 trên 100. Phòng thứ nhất hoá ra vô ích.

GTP thay đổi điều này. Có nó, một ứng viên được đưa vào phòng 2 sao cho lối về coi như đã đóng. Năng lượng ấy không đi vào liên kết, và nó không phân biệt đúng với sai. Mọi ứng viên trả như nhau. *Nó mua một chiều đi.* Và chỉ khi có một chiều đi thì phép thử thứ hai mới là một phép thử mới.

Bạn đã thấy điều này trước đây. Enzyme nạp isoleucine nhìn hai lần, và nó trả bằng ATP (@sec:cdn-two-looks). Enzyme sao chép DNA lùi lại và cắt bỏ một chữ, và việc đó tốn một chữ đã được trả tiền (@sec:rpl-product). Đó là một ý trong ba cỗ máy.

Giá nào là đúng? Một cỗ máy kiên nhẫn mắc ít lỗi. Nhưng nó cũng mất nhiều ứng viên đúng sau khi chúng đã trả tiền.

::: figure fig:rbs-errors-against-price {fig=b3-09-errors-against-price width=1}
Lỗi theo cái giá, với $D = 100$. Ở đây phép thử thứ nhất có đủ thời gian nó cần, và chỉ các phép thử sau là vội. Tại dấu chấm, một nửa số ứng viên đúng rơi ra ở phép thử thứ hai.
:::

Trong @fig:rbs-errors-against-price, mỗi đường cong rơi dốc rồi đi ngang. Phần cẩn thận đầu tiên thì rẻ. Phần cuối cùng tốn càng lúc càng nhiều, và một bức tường đứng ở $1/D^2$. Muốn có một tỉ lệ lỗi thật nhỏ, một phép thử thứ ba tốt hơn là kiên nhẫn thêm với hai phép thử.

## Ribosome có làm như thế không? {#sec:rbs-is-it-so}

Một ý trên giấy không phải là bằng chứng. Ribosome có thật sự vứt bỏ các ứng viên đã trả tiền không? Năm 1977, Robert Thompson và Peter Stone đã nhìn. Họ cho ribosome một lời nhắn chỉ gồm toàn U và thử các RNA vận chuyển đã nạp thuộc vài loại. Với phần lớn loại sai, không có gì phải trả: chúng rời đi trước khi GTP bị cắt. Nhưng RNA vận chuyển của leucine và isoleucine, vốn khớp ở hai chữ, làm một điều lạ. *GTP bị cắt, thế mà RNA vận chuyển không ở lại* [@thompson1977]. Đó là một ứng viên qua phép thử thứ nhất và trượt ở phép thử thứ hai.

Về sau, từng bước riêng lẻ được đo thời gian, và bức tranh trở nên phong phú hơn. Trong một nghiên cứu năm 2004, hai phép thử góp phần xấp xỉ bằng nhau. Nhưng phép thử thứ nhất không chạy như trong mô hình của chúng ta. Một ứng viên gần đúng được giữ kém hơn 350 lần, và ribosome không dùng đến điều đó. Nó không có thời gian cho việc này, vì với ứng viên đúng nó cắt GTP quá nhanh. Nó dùng một điều khác: với ứng viên đúng, GTP bị cắt nhanh hơn 650 lần [@gromadski2004]. Ứng viên đúng không chỉ được giữ tốt hơn. Nó còn được cho đi tiếp nhanh hơn.

Vậy hãy coi mô hình của chúng ta đúng như nó vốn là. Nó cho thấy vì sao hai phép thử với một khoản trả thắng một phép thử, và phần này đã được tìm thấy. Các tốc độ trong hình của chúng tôi là tự đặt ra, và ribosome thật còn có thêm một mẹo.

::: note {for=teachers}
Một lớp học có thể diễn lại điều này. Hai cánh cửa, ở mỗi cửa một người giúp với một con xúc xắc, và một chồng đồng tiền giấy ở giữa hai cửa. Bài thực hành trên giấy ở cuối chương này có luật chơi và các con số.
:::

::: check chk:rbs-gtp
::: figure fig:rbs-check-gtp {fig=b3-09-check-take-gtp-away width=1}
Ba cỗ máy bị thay đổi. Các quả cầu xám là chuỗi.
:::

1. Ở A của @fig:rbs-check-gtp, GTP không cắt được. Điều gì xảy ra với protein?
2. Ở B, không ai rời được phòng 2. Bạn chờ đợi bao nhiêu lỗi, so với cỗ máy không bị thay đổi?
3. Ở C, một ứng viên đi từ phòng 2 vào chuỗi mà không mất thời gian nào. Cỗ máy này nhanh hơn. Nó mất gì?
:::
