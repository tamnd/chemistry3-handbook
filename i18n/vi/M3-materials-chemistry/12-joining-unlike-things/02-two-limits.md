---
title: Hai giới hạn
source: content/M3-materials-chemistry/12-joining-unlike-things/02-two-limits.md
source_hash: 880aff9e
translator: agent:vi-2026-12
reviewed_by: ""
---
Bạn có hai chất rắn và biết môđun của từng chất. Cặp ấy cứng vững đến đâu? Không có bản vẽ thì không ai nói được. Nhưng có hai cách sắp xếp đơn giản đến mức ta tính được, và mọi cách khác nằm giữa hai cách ấy.

## Cùng một độ dãn {#sec:ply-same-stretch}

::: figure fig:ply-side-or-row {fig=m3-12-side-by-side-or-in-a-row width=1 interactive=ply-side-or-row}
Cùng hai chất rắn, mỗi thứ một nửa, và cùng một lực kéo. Bên trái chúng xếp cạnh nhau và phải dãn như nhau. Bên phải chúng xếp nối tiếp và chịu cùng một ứng suất. Trên trang web, bạn chọn thành phần màu xám cứng vững hơn bao nhiêu lần.
:::

*Xếp cạnh nhau.* Cả hai thành phần đều đi từ đầu này sang đầu kia. Chúng gắn với nhau, nên phải dài thêm cùng một đoạn. Để được thế, chất cứng vững cần ứng suất lớn, chất mềm cần ứng suất nhỏ. Vậy chất cứng vững gánh gần như tất cả.

*Xếp nối tiếp.* Lực kéo đi qua thành phần này rồi qua thành phần kia. Bây giờ *ứng suất* ở cả hai bằng nhau. Chất mềm dãn ra nhiều, chất cứng vững hầu như không dãn, và cả chiều dài thay đổi theo chất mềm.

*Đọc các con số.* Khi một thành phần cứng vững hơn mười lần, cặp xếp cạnh nhau có môđun gấp 5,5 lần chất mềm. Xếp nối tiếp thì gấp 1,8 lần. Hãy cho thành phần ấy cứng vững hơn một trăm lần, rồi cả một triệu lần. Xếp nối tiếp, cặp ấy không bao giờ vượt quá hệ số 2. Một nửa chiều dài vẫn mềm, và chính nửa ấy dãn ra.

::: law law:ply-mixtures (Quy tắc trộn) {lean="none: một mô hình của hai chất rắn gắn với nhau, suy ra ở dưới"}
Theo **quy tắc trộn**, hai chất rắn gắn với nhau có các môđun $E_\mathrm{f}$ và $E_\mathrm{m}$, chất thứ nhất chiếm tỉ lệ thể tích $V_\mathrm{f}$, thì có
$$ E_\parallel = V_\mathrm{f}E_\mathrm{f} + (1 - V_\mathrm{f})E_\mathrm{m} $$ {#eq:ply-along}
khi cả hai có cùng biến dạng tương đối, và
$$ \frac{1}{E_\perp} = \frac{V_\mathrm{f}}{E_\mathrm{f}} + \frac{1 - V_\mathrm{f}}{E_\mathrm{m}} $$ {#eq:ply-across}
khi cả hai chịu cùng ứng suất. Giá trị thứ nhất là giới hạn trên của môđun, giá trị thứ hai là giới hạn dưới.
:::

::: derivation der:ply-mixtures (Hai hình phác là đủ)
*Xếp cạnh nhau.* Lấy một thanh có diện tích $A$. Cốt chiếm phần $V_\mathrm{f}A$. Cả hai có biến dạng tương đối $\varepsilon$, nên các ứng suất là $E_\mathrm{f}\varepsilon$ và $E_\mathrm{m}\varepsilon$. Các lực cộng lại:
$$ F = V_\mathrm{f}A\,E_\mathrm{f}\varepsilon + (1 - V_\mathrm{f})A\,E_\mathrm{m}\varepsilon . $$
Chia cho $A\varepsilon$, và bạn có $E_\parallel$.

*Xếp nối tiếp.* Lần này chúng chia nhau chiều dài, và ứng suất $\sigma$ ở mọi chỗ như nhau. Thứ cộng lại là độ dãn. Phần suy ra này dành cho bạn: @exr:ply-equal-pull.
:::

Cuốn sách có định luật này gọi hai giá trị ấy là "cận trên và cận dưới" [@wikipediaruleofmixtures2026]. Hai hình phác của ta không chứng minh rằng không có gì nằm ngoài. Nhưng hãy nhìn điều chúng nói. Không cách sắp xếp nào làm tốt hơn việc cho chất cứng vững đi thẳng suốt, và không cách nào tệ hơn việc đặt chất mềm chắn ngang cả đường.

Còn một điều bị bỏ ra ngoài. Khi bị kéo, một thanh cũng thon lại, và hai thành phần không thon như nhau. Khi xếp cạnh nhau, điều này đổi kết quả nhiều lắm là vài phần trăm. Khi xếp nối tiếp, nó có thể làm nhiều hơn: chất cứng vững không cho chất mềm thon lại, và vì thế cặp ấy cứng vững hơn hình phác nói. Vì vậy các giá trị đo được thường nằm cao hơn giới hạn dưới một chút.

## Mọi sợi cùng một hướng {#sec:ply-one-direction}

Cả hai cách sắp xếp có trong cùng một miếng. Lấy những sợi trong nhựa, tất cả nằm theo một hướng. *Dọc* theo sợi, các thành phần xếp cạnh nhau. *Ngang* sợi, lực kéo đi qua sợi, nhựa, sợi, nhựa. Như thế gần là nối tiếp.

::: example ex:ply-glass (Sợi thuỷ tinh trong nhựa)
*Câu hỏi.* Một chi tiết có 60 phần trăm thể tích là sợi thuỷ tinh với 68,2 GPa [@rodricks2022]. Với nhựa, chúng tôi chọn 3,0 GPa. Dọc và ngang sợi, nó cứng vững đến đâu?

*Dọc.* $0{,}60 \times 68{,}2 + 0{,}40 \times 3{,}0 = 40{,}9 + 1{,}2 = \qty{42.1}{GPa}$.

*Ngang.* $0{,}60/68{,}2 + 0{,}40/3{,}0 = 0{,}0088 + 0{,}1333 = \qty{0.1421}{GPa^{-1}}$, và một chia cho số này là 7,0 GPa.

*Nhìn lại.* Một bảng các chi tiết đo được, với 60 phần trăm sợi thuỷ tinh, cho 40 theo chiều dọc và 8 theo chiều ngang [@wikipediacompositematerial2026]. Số thứ nhất thấp hơn giới hạn của ta năm phần trăm, số thứ hai cao hơn giới hạn kia một chút. Hai phép tính trên một tờ giấy, và cả hai con số gần như trúng. Hãy nhìn thêm hai số hạng theo chiều dọc. Các sợi nhận $40{,}9/42{,}1$, tức 97 phần trăm tải.
:::

::: example ex:ply-two-limits (Đi ngược về sợi)
*Câu hỏi.* Một chi tiết với 70 phần trăm sợi carbon có 181 GPa dọc theo sợi [@wikipediaspecificmodulus2026]. Bản thân sợi cứng vững đến đâu, và chi tiết ấy theo chiều ngang thì sao?

*Sợi.* Giải @eq:ply-along theo sợi, nhựa vẫn là 3,0 GPa: $E_\mathrm{f} = (181 - 0{,}30 \times 3{,}0)/0{,}70 = \qty{257}{GPa}$.

*Ngang.* $0{,}70/257 + 0{,}30/3{,}0 = \qty{0.1027}{GPa^{-1}}$, tức 9,7 GPa.

*Nhìn lại.* Sợi cứng vững hơn thép, còn theo chiều ngang chi tiết ấy chỉ bằng một tấm ván gỗ theo chiều dọc thớ. Bây giờ hãy cho sợi cứng vững gấp đôi. Theo chiều dọc bạn được gần gấp đôi. Theo chiều ngang nó đổi từ 9,7 thành 9,9. *Ở đó chất mềm quyết định.* Có một điều trong phép tính này quá đơn giản. Ta đã cho sợi cùng một môđun theo mọi hướng, mà một sợi carbon thì mềm hơn theo chiều ngang.
:::

## Giữa hai đường {#sec:ply-real-ones}

::: figure fig:ply-between {fig=m3-12-between-two-lines width=1 interactive=ply-between-two-lines}
Cả hai giới hạn theo tỉ lệ sợi, cho sợi thuỷ tinh trong nhựa. Các chấm là giá trị đo được của @ex:ply-glass. Trên trang web, bạn đổi tỉ lệ sợi và môđun của sợi.
:::

*Đọc nó.* Đường trên là đường thẳng. Đường dưới võng như sợi dây thừng và ở thấp rất lâu. Ở quãng giữa, hai đường cách nhau xa nhất. Chính ở đó, một con số môđun "của vật liệu" nói được ít nhất.

Phần lớn các cặp thật không xếp cạnh nhau, cũng không xếp nối tiếp. Khúc xương, tấm ván dăm, tấm vải trong nhựa: các thành phần của chúng trộn lẫn, dệt vào nhau hoặc bị cắt ngắn. Khi ấy giá trị đo được nằm đâu đó ở giữa, và *vị trí của nó kể rằng các thành phần nằm thế nào*.

::: figure fig:ply-real-ones {fig=m3-12-real-ones-between width=1}
Năm cặp. Mỗi thanh đi từ giới hạn dưới đến giới hạn trên, và chấm là giá trị đo được. Trục có các luỹ thừa của mười. Dữ liệu: [@wikipediacompositematerial2026; @wikipediayoungsmodulus2026; @sui2018; @wikipediaspecificmodulus2026].
:::

::: example ex:ply-bone (Xương nằm ở đâu?)
*Câu hỏi.* Khoáng vật chiếm 40 phần trăm chỗ (@ex:ply-share). Ta lấy môđun của men răng cho nó, 83 GPa [@wikipediaspecificmodulus2026]. Sợi collagen có khoảng 0,3 GPa [@sui2018]. Một khúc xương có 14 GPa [@wikipediayoungsmodulus2026]. Điều này nói gì?

*Giới hạn trên.* $0{,}40 \times 83 + 0{,}60 \times 0{,}3 = \qty{33.4}{GPa}$.

*Giới hạn dưới.* $1/(0{,}40/83 + 0{,}60/0{,}3) = \qty{0.50}{GPa}$.

*Nhìn lại.* Hai giá trị cách nhau 67 lần, và trên trục của ta xương nằm ở nửa trên của khoảng ấy. Vậy trong xương, khoáng vật không nằm như những viên sỏi trong miếng thạch. Nó phải vươn xa theo hướng kéo, phiến nối tiếp phiến, chỉ có những đoạn ngắn đi qua chất mềm. Một con số nói được điều đó, không cần kính hiển vi. Các số đưa vào thì thô: men răng không phải khoáng vật nguyên chất, và chúng tôi đã tính mọi thứ không phải khoáng vật là protein.
:::

*Còn độ bền?* Với nó không có một định luật như thế. Môđun hỏi giá trị trung bình của mọi sợi. Độ bền hỏi sợi nào đứt trước, và khi ấy các sợi bên cạnh làm gì. Muốn biết điều đó, ta cần mặt tiếp giáp giữa các thành phần, và cần vết nứt.

::: figure fig:ply-check-place {fig=m3-12-check-place-the-point width=1}
Ba điểm đo được giữa hai giới hạn của một cặp, cho câu hỏi bên dưới.
:::

::: check chk:ply-two-limits
1. @fig:ply-check-place cho thấy ba chi tiết A, B và C, làm từ cùng hai chất rắn với cùng tỉ lệ. Một chi tiết có sợi dài dọc theo lực kéo, một chi tiết có sợi nằm ngang, và một chi tiết có sợi ngắn theo mọi hướng. Chi tiết nào là chi tiết nào?
2. Xếp nối tiếp, mỗi thứ một nửa, cặp ấy có môđun nhiều nhất gấp đôi chất mềm. Hệ số ấy là bao nhiêu khi chất mềm chỉ chiếm một phần mười chiều dài?
3. Có người trộn các hạt cứng vững vào một thứ cao su mềm và mong được đường thẳng phía trên. Vì sao không được?
:::
