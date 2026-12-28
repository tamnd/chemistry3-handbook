---
title: Những đầu gặp nhau
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/02-ends-that-meet.md
source_hash: 2d2dba70
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một trình soạn thảo, bạn cắt một câu, và nó nằm trong bộ nhớ cho đến khi bạn dán. Nó đi đến nơi bạn trỏ. Một mảnh DNA thì không nằm yên, và không ai trỏ chỗ cho nó. Vậy một đầu tìm ra một đầu khác bằng cách nào, và cái gì giữ hai đầu lại với nhau?

## Một nhát cắt để lại gì {#sec:gtl-three-ends}

Enzyme cắt cả hai mạch, nhưng không phải lúc nào cũng đối diện nhau.

::: figure fig:gtl-three-kinds {fig=b3-11-three-kinds-of-ends width=1}
Ba từ và ba loại đầu. Bên trên: mạch có đầu 5′ dài hơn. Ở giữa: mạch có đầu 3′ dài hơn. Bên dưới: hai mạch kết thúc cùng một chỗ.
:::

Trong GAATTC, mỗi mạch bị cắt ngay sau chữ G. Hai nhát cắt cách nhau bốn cặp, nên mỗi mảnh giữ lại bốn chữ không có chữ ghép đôi: AATT, ở đầu 5′ của nó. Có enzyme để lại một đầu 3′ dài hơn, và có enzyme cắt thẳng một nhát, để lại một *đầu bằng* [@wikipediastickyends2026].

Người ta gọi hai loại đầu tiên là đầu *dính*. Từ này vừa hay vừa dở. Đúng là bốn chữ ấy sẵn sàng ghép đôi. Nhưng trên chúng không có keo, như bạn sẽ thấy ngay sau đây.

## Đầu nào khớp với đầu nào {#sec:gtl-which-fit}

Hãy đọc bốn chữ tự do của mảnh bên trái, từ 5′ đến 3′: AATT. Làm như vậy với mảnh bên phải: lại là AATT. Điều này đến từ chỗ từ ấy đọc hai lần vẫn thế. *Đầu nào mà enzyme này để lại cũng khớp với mọi đầu khác mà nó để lại*, và DNA đến từ virus, vi khuẩn hay cây đậu đều không quan trọng. Một đầu nhớ enzyme chứ không nhớ chủ của nó. Hai nhóm nghiên cứu nhìn ra điều này vào năm 1972 [@mertz1972; @hedgpeth1972].

::: figure fig:gtl-ends-that-fit {fig=b3-11-ends-that-fit width=1}
Sáu đầu và các cặp khớp nhau. Một đầu khớp khi các chữ tự do của nó, đọc từ 5′ đến 3′, ghép đôi được với các chữ của đầu kia, đọc từ 3′ đến 5′, và khi cả hai cùng dài hơn ở một phía.
:::

Trong @fig:gtl-ends-that-fit có một cái bẫy nhỏ. Hai từ GAATTC và CAATTG bị hai enzyme khác nhau cắt [@pingoud2001]. Cả hai đều để lại AATT. Vậy các đầu này cũng khớp nhau. Nhưng hãy nhìn mối nối: nó đọc là GAATTG. Đó không phải từ này, cũng không phải từ kia. *Hai mảnh có thể được nối lại, và sẽ không bao giờ có enzyme nào trong hai enzyme ấy mở được mối nối này nữa.*

::: check chk:gtl-which-close
::: figure fig:gtl-check-close {fig=b3-11-check-which-close width=1}
Bốn cặp đầu. Tự đặt ra cho trang này.
:::

1. Cặp nào trong bốn cặp có thể khép lại?
2. Có một cặp khớp nhau về chữ mà vẫn không khép được. Nó thiếu gì?
3. Ở đâu hai đầu có thể khép lại và để lại một mối nối không còn từ ấy nữa?
:::

## Chỉ trong khoảnh khắc {#sec:gtl-moment}

Bây giờ hai đầu đã tìm thấy nhau. Chúng ở bên nhau bao lâu?

::: example ex:gtl-four-letters-hold (Bốn chữ giữ được bao nhiêu)
**AATT giữ AATT chặt đến mức nào ở 37 °C?** *Cộng các bậc, như ở* @sec:dhm-ten-steps [@santalucia1998]. Chúng ứng với 1 mol/L muối.

*Như một vòng xoắn nhỏ tự do.* Ba bậc AA, AT và TT cho $-4{,}25 - 3{,}65 - 4{,}25 = -12{,}15$ kJ/mol. Hai đầu, mỗi đầu là một cặp A với T, tốn 8,6, và một từ ghép với bản chép của chính nó tốn thêm 1,8. Tổng là −1,7 kJ/mol. Số này nhỏ hơn một $RT$, tức 2,6. Nhiệt lắc một vòng xoắn như thế rời ra nhanh như lúc nó hình thành.

*Ở đầu của hai mảnh dài.* Cách tính trên bỏ sót một điều. Bốn cặp ấy còn nằm lên cặp cuối của mỗi vòng xoắn dài, và hai chồng này cũng giữ. Khi đó có năm bậc, GA, AA, AT, TT và TC: $-5{,}5 - 4{,}25 - 3{,}65 - 4{,}25 - 5{,}5 = -23{,}2$ kJ/mol. Chỗ bắt đầu vòng xoắn tốn 8,1. Độ giữ là khoảng −15 kJ/mol.

*Thế có nhiều không?* Hằng số là $\mathrm{e}^{15/2{,}58} = 340$ L/mol. Trong một dung dịch có 1 µmol/L các đầu, vào một lúc cho trước, cứ 3000 đầu thì một đầu đang được nối. Những đầu khác bơi tự do.
:::

Nhà hoá học còn muốn biết một điều nữa. Hãy lấy *một* sợi DNA có một đầu như thế ở cả hai phía. Nó có thể khép thành một cái vòng. Hai đầu không thể rời xa nhau, vì sợi giữ chúng. Đầu này thấy đầu kia đông đến mức nào?

::: example ex:gtl-two-ends-of-a-thread (Hai đầu của một sợi)
**Một sợi có số cặp bằng của ΦX174, 5386. Nồng độ của đầu này quanh đầu kia là bao nhiêu, và vòng khép kín trong bao nhiêu phần thời gian?**

*Quả cầu.* Sợi dài $5386 \times 0{,}34 = 1830$ nm. Theo @eq:dhm-coil, hai đầu của nó cách nhau $\sqrt{2 \times 50 \times 1830} = 430$ nm. Một quả cầu có bán kính này có thể tích $\qty{3.3e-16}{L}$, khoảng một phần ba con vi khuẩn.

*Nồng độ.* Một phân tử trong quả cầu này là $1/(6{,}02 \times 10^{23} \times 3{,}3 \times 10^{-16}) = 5 \times 10^{-9}$ mol/L, hay 5 nmol/L. Đây là mẹo của @sec:swi-how-crowded.

*Tỉ lệ thời gian.* $340 \times 5 \times 10^{-9} = 1{,}7 \times 10^{-6}$. Vòng khép kín trong *hai phần triệu* thời gian.

*Tính ngược lại.* Đây là một ước lượng. Ta đã coi mọi chỗ trong quả cầu có xác suất như nhau, và các năng lượng được đo trên những vòng xoắn ngắn. Sai ba lần về phía nào cũng không có gì lạ. Nó sẽ không thay đổi điều ta rút ra.
:::

::: figure fig:gtl-for-a-moment {fig=b3-11-four-letters-hold-for-a-moment interactive=four-letters-hold-for-a-moment width=1}
Phần thời gian mà một sợi 5386 cặp là một cái vòng, theo số chữ tự do ở hai đầu. Tính ở 37 °C với một bậc trung bình là −5,9 kJ/mol. Vòng tròn rỗng là AATT. Các bậc của nó yếu hơn trung bình, nên nó nằm dưới đường. Trên màn hình bạn thay đổi số chữ và độ dài của sợi.
:::

Mỗi chữ thêm vào đáng giá mười lần. Với bốn chữ, cái vòng là một vị khách hiếm, và với mười hai chữ thì nó gần như luôn khép kín. Trong tự nhiên có một thí dụ. Virus lambda có 48 502 cặp và ở mỗi đầu mười hai chữ tự do. Khi DNA của nó vào một tế bào, nó tự khép thành vòng [@wikipedialambdaphage2026].

Vậy hình ảnh trình soạn thảo sai ở điểm chính. *Các đầu gặp nhau rồi rời nhau, hết lần này đến lần khác, một triệu lần, và vẫn chưa có gì được dán.*

## Ligase khép lại {#sec:gtl-ligase-closes}

Hãy nhìn kĩ hơn vào lúc bốn cặp đã hình thành. Giữa G và A, khung chuỗi có một khe hở trên mỗi mạch. Một bên là nhóm OH 3′, bên kia là một phosphate 5′, và chúng là láng giềng. Đây là mối nối của Chương 4.

::: definition def:gtl-dna-ligase (DNA ligase) {lean="none: một định nghĩa, không có gì để chứng minh"}
**DNA ligase** là một enzyme nối một nhóm OH 3′ và một phosphate 5′ nằm cạnh nhau trong DNA mạch kép. Nó làm ra liên kết của khung chuỗi và trả giá cho việc ấy bằng ATP, còn ở vi khuẩn thì bằng một chất họ hàng của ATP.
:::

::: figure fig:gtl-ligase-closes {fig=b3-11-ligase-closes width=1}
Ba bước của ligase. AMP đi từ ATP sang enzyme, rồi đến phosphate ở mối nối. Sau đó nhóm OH tấn công phosphate này, và AMP rời đi.
:::

Vì sao cần ba bước? Phosphate ở mối nối là một nơi khó tấn công: nó có hai điện tích âm và không mang nhóm nào muốn rời đi. Enzyme treo AMP lên nó. Bây giờ có một liên kết giữa hai phosphate, như trong ATP, và AMP rời đi dễ dàng. Bạn đã thấy cùng mẹo này với chính các chữ, chúng đến mang theo ba phosphate (@sec:rpl-three-phosphates), và với các amino acid (@sec:cdn-loading). Hoá đơn là một ATP cho mỗi mối nối, tách thành AMP và hai phosphate [@lehman1974].

Và bây giờ các khoảng thời gian khớp với nhau. Hai đầu nằm cạnh nhau trong hai phần triệu thời gian. Một ligase chỉ cần bắt được *một* trong những khoảnh khắc ấy. Khi đó liên kết có mặt, và nó không mở ra nữa khi bốn cặp buông nhau. Để mở lại, cần một phân tử nước và, nếu không có enzyme, cần lâu hơn nhiều so với đời của một tế bào. Rồi cái vòng tiếp theo bị bắt, và cái tiếp theo nữa.

Đây là một kiểu mẫu cho toàn bộ hoá học. Một cân bằng nằm rất xa về phía sai vẫn có thể nuôi một phản ứng đi một chiều. *Các chữ chọn, và liên kết giữ.* Không có chữ, ligase sẽ nối bất cứ thứ gì. Không có ligase, các chữ chẳng nối được gì.

Các đầu bằng cho thấy điều đó. Chúng không có chữ nào để chọn, và không có gì giữ chúng lại trong khoảnh khắc. Ligase vẫn nối được chúng, dù kém hơn nhiều [@wikipediastickyends2026]. Và khi ấy đầu nào cũng khớp với đầu nào.
