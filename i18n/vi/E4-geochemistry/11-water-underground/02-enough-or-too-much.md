---
title: Đủ hay quá nhiều
source: content/E4-geochemistry/11-water-underground/02-enough-or-too-much.md
source_hash: 28e3b4b6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một con số cho một thứ nước và một thứ đá {#sec:gwt-one-number}

Thứ nước này đã bão hoà chưa? Câu hỏi ấy còn thiếu. Nước có thể đã bão hoà calcite mà vẫn còn đói thạch cao. Lúc nào bạn cũng cần cả một cặp: một thứ nước *và* một khoáng vật.

Có một cặp như thế rồi thì bạn đã biết cách làm từ Tập P2. Hãy nhân hoạt độ của các ion mà khoáng vật cho ra, ion nào xuất hiện bao nhiêu lần trong phương trình thì nhân bấy nhiêu lần. Đó là $Q$, tích số ion. Rồi so nó với hằng số $K_\mathrm{sp}$. Trong lòng một ngọn đồi, hai số này có thể lệch nhau cả nghìn lần, theo chiều nào cũng được. Vì thế những người làm việc với mạch nước viết tỉ số ấy dưới dạng logarit.

::: definition def:gwt-saturation-index (Chỉ số bão hoà) {concept=saturation-index lean="none: một định nghĩa, không có gì để chứng minh"}
**Chỉ số bão hoà** của một thứ nước đối với một khoáng vật là logarit của tích số ion chia cho tích số tan: $\mathrm{SI} = \log\,(Q/K_\mathrm{sp})$. Chỉ số bằng không khi nước bão hoà, nhỏ hơn không khi nước còn hoà tan được khoáng vật ấy, và lớn hơn không khi nước chứa nhiều hơn mức nó giữ nổi.
:::

Với calcite, $\ce{CaCO3 <=> Ca^2+ + CO3^2-}$, ta có
$$ \mathrm{SI} = \log \frac{a_{\ce{Ca^2+}}\, a_{\ce{CO3^2-}}}{K_\mathrm{sp}} . $$ {#eq:gwt-si}

Mỗi bậc trên thang này là một hệ số mười của tích. Chỉ số −0,3 nghĩa là bằng một nửa của nước bão hoà, còn +0,3 nghĩa là gấp đôi.

Có một cái bẫy nhỏ. Không phòng thí nghiệm nào ghi ion carbonate lên giấy. Ở pH của một mạch nước thì có quá ít ion này. Bạn tính nó từ hydrogencarbonate và pH, với $K_2 = 10^{-10{,}33}$. Với một thứ nước loãng ở 25 °C, lấy nồng độ tính bằng mol/L thay cho hoạt độ, @eq:gwt-si trở thành
$$ \mathrm{SI} = \log\,([\ce{Ca^2+}][\ce{HCO3-}]) + \mathrm{pH} - \qty{10.33}{} + \qty{8.48}{} . $$ {#eq:gwt-si-short}
Hãy nhìn pH ở trong đó. Nó đứng riêng, với hệ số 1. pH đổi một đơn vị thì chỉ số đổi trọn một bậc. Hãy nhớ điều này cho đến @sec:gwt-weak-inputs.

## Ba dấu {#sec:gwt-three-signs}

::: example ex:gwt-three-signs (Một bản phân tích, ba giá trị pH)
Một thứ nước có 80 mg calcium và 244 mg hydrogencarbonate trong mỗi lít. Chỉ số của nó đối với calcite là bao nhiêu ở pH 6,5, ở 6,95 và ở 7,5?

*Số mol.* $80/40{,}08 = \qty{2.00}{mmol/L}$ $\ce{Ca^2+}$ và $244/61{,}02 = \qty{4.00}{mmol/L}$ $\ce{HCO3-}$.

*Tích của chúng.* $2{,}00 \times 10^{-3} \times 4{,}00 \times 10^{-3} = 8{,}0 \times 10^{-6}$, có logarit là −5,10.

*Chỉ số.* @eq:gwt-si-short cho $-5{,}10 + \mathrm{pH} - 1{,}85$, tức là $\mathrm{pH} - 6{,}95$.

| pH | carbonate, mol/L | $Q$ | chỉ số | nước này |
|:--|--:|--:|--:|:--|
| 6,50 | $5{,}9 \times 10^{-7}$ | $1{,}2 \times 10^{-9}$ | −0,45 | còn hoà tan được calcite |
| 6,95 | $1{,}7 \times 10^{-6}$ | $3{,}3 \times 10^{-9}$ | 0,00 | bão hoà |
| 7,50 | $5{,}9 \times 10^{-6}$ | $1{,}2 \times 10^{-8}$ | +0,55 | chứa quá nhiều |

Table: Cùng một lượng calcium và cùng một lượng hydrogencarbonate, ba lần.

*Điều này có nghĩa là:* giữa các hàng, không có gì được thêm vào hay lấy đi ngoài ion hydrogen. Calcium thì cả ba lần như nhau. Hỏi "có bao nhiêu calcium?" không cho bạn biết đá có tách ra hay không.
:::

::: figure fig:gwt-three-signs {fig=e4-11-three-signs width=1}
Chỉ số dưới dạng một cái thang. Bên trái, nước của ví dụ còn hoà tan được calcite. Ở giữa nó bão hoà, và bên phải nó chứa quá nhiều.
:::

::: figure fig:gwt-index-ph {fig=e4-11-index-against-ph width=1 interactive=index-against-ph}
Chỉ số của cùng thứ nước ấy từ pH 6,5 đến 8,5. Đường thẳng có độ dốc 1. Nó cắt số không ở pH 6,95. Ở pH 8,18, nó lên đến +1,23.
:::

+1,23 trông thế nào? Bạn sẽ thấy nước trong. Tích số ion của nó gấp 17 lần tích số ion của nước bão hoà, và nhìn vào cốc thì chẳng thấy gì.

## Số không không hứa điều gì {#sec:gwt-zero}

Chỉ số cho biết phản ứng *có thể* đi theo chiều nào. Nó không nói phản ứng có đi hay không.

Hãy lấy một vũng nước trong hang Carlsbad ở New Mexico, nơi calcite tách ra khỏi nước. Đối với dolomite, $\ce{CaMg(CO3)2}$, chính thứ nước ấy có chỉ số +1,58. Nó quá mức bão hoà chừng bốn mươi lần. Thế mà ở một nơi như vậy, dolomite vẫn không dễ tách ra [@hem1985]. Tinh thể của nó phải xếp calcium và magnesium vào những lớp riêng, và ở nhiệt độ của một cái hang thì hầu như không bao giờ xếp được. Thạch anh cũng chậm như thế, nên một thứ nước có thể chứa quá nhiều silica qua hàng bao đời.

Calcite thuộc loại nhanh. Nhưng nó cũng cần một chỗ để bắt đầu. Một bề mặt đã có sẵn calcite giúp nó rất nhiều [@hem1985].

::: figure fig:gwt-zero {fig=e4-11-zero-is-no-promise width=1}
Bốn cách mà một thứ nước với chỉ số đẹp có thể đánh lừa bạn.
:::

Còn ở phía bên kia số không thì sao? Một hạt calcite có lớp áo bằng gỉ hoặc đất sét không hề biết nước bên ngoài đang đói. Vậy chỉ số có hai cách dùng chắc chắn. Khi nó nằm hẳn *dưới* số không, khoáng vật ấy không thể đang lớn lên ở đây. Khi nó nằm hẳn *trên* số không, khoáng vật ấy không thể đang tan. Trong khoảng từ −0,3 đến +0,3, ta nói "gần bão hoà" và không nói gì hơn. Mục sau cho thấy vì sao.

::: check chk:gwt-will-it-fall
@fig:gwt-check-fall cho logarit của tích số ion của thạch cao, $\ce{CaSO4 * 2H2O}$, trong ba thứ nước. Logarit của tích số tan là −4,58 [@ball1991].

1. Hãy tính ba chỉ số.
2. Thứ nước nào hoà tan được một mẩu thạch cao?
3. Trong thứ nước nào thạch cao có thể tách ra? Nó có bắt buộc phải tách ra không?
:::

::: figure fig:gwt-check-fall {fig=e4-11-check-will-it-fall width=1}
Cho câu tự kiểm tra ở trên. Nước biển là ví dụ trong sách hướng dẫn của chương trình [@parkhurst2013]. Mạch nước được tính ở mục sau. Vịnh nước thì do chúng tôi tự nghĩ ra.
:::
