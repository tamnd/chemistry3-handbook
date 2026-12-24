---
title: Những chữ số bị mất
source: content/F1-mathematics-for-chemists/12-approximation/04-digits-that-die.md
source_hash: 57b19af1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một acid có độ mạnh trung bình, $K_\mathrm{a} = 0{,}012$. Trong nước chỉ có rất ít acid ấy, $c = 1{,}0\times10^{-6}$ mol/L. Còn bao nhiêu acid *chưa* phân li?

Acid loãng phân li gần hết, nên bạn đoán một con số nhỏ. Lần này không dùng công thức gần đúng. Bạn lấy nghiệm chính xác của @eq:apx-quadratic và một máy tính bỏ túi có tám chữ số:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ h = \frac{-K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}{2}. $$ {#eq:apx-bad-form}
Máy cho $h = 0{,}0000010000000$. Vậy $c - h$ là phần acid còn nguyên. Màn hình hiện 0.

Không còn một phân tử nào ư? Giá trị đúng là $8{,}3\times10^{-11}$ mol/L. Đó là năm mươi triệu triệu phân tử trong mỗi lít. Công thức thì chính xác, bước nào cũng bấm đúng, mà đáp số để mất tất cả chúng.

## Một cái chén nung trên cân {#sec:apx-lost}

Trên cân cũng xảy ra đúng chuyện ấy. Một nhà hoá học cần tìm khối lượng của một chút chất rắn màu trắng đã sấy khô trong chén nung. Chị cân chén khi rỗng, rồi cân cả chén lẫn chất rắn:
$$ \qty{18.2573}{g} - \qty{18.2406}{g} = \qty{0.0167}{g}. $$
Cả hai số chỉ đều có sáu chữ số. Hiệu của chúng có ba. Ba chữ số đầu giống nhau, 18,2, và chúng chỉ nói về cái chén. Chúng mất đi trong phép trừ, như ở @fig:apx-crucible. Màn hình của cân hiện dấu chấm ở chỗ ta viết dấu phẩy, và nhiều máy tính bỏ túi cũng vậy.

::: figure fig:apx-crucible {fig=f1-12-crucible width=1}
Hai lần cân và hiệu của chúng. Mỗi số chỉ có độ không đảm bảo 0,0001 g, còn hiệu thì có đến gấp đôi. Bên cạnh 18 g, chừng ấy chẳng là gì, nhưng bên cạnh 0,0167 g thì đáng kể.
:::

Không có gì sai được *thêm vào*. Chữ số cuối vẫn lệch một hai đơn vị như trước. Nhưng lúc đầu độ lệch ấy đứng cạnh 18 g, còn bây giờ nó đứng cạnh 0,0167 g. Lại là câu hỏi của @sec:apx-compare: nhỏ so với cái gì?

::: derivation der:apx-lost (Một hiệu làm mất bao nhiêu) {lean="none: một ước lượng về độ lớn, trong đó hai độ không đảm bảo cộng vào nhau ở trường hợp xấu nhất"}
Cho $a$ và $b$ là hai số gần bằng nhau, mỗi số có độ không đảm bảo bằng một phần nhỏ $\delta$ của chính nó. Khi đó mỗi số có thể lệch khoảng $a\delta$. Trong trường hợp xấu nhất, một số quá cao và số kia quá thấp, và $a - b$ lệch $2a\delta$. Tính theo phần của hiệu, đó là
$$ \frac{2a\,\delta}{a - b} = 2\delta \times \frac{a}{a - b}. $$ {#eq:apx-lost}
:::

Thừa số $a/(a-b)$ cho biết mất bao nhiêu. Với cái chén, nó là $18{,}26/0{,}0167 = 1090$. Mỗi số chỉ tốt đến 0,00055 phần trăm, còn hiệu thì tốt đến 1,2 phần trăm. Mỗi luỹ thừa của mười trong thừa số này làm bạn mất một chữ số. Đó gọi là sự [mất chữ số]{.idx} do [triệt tiêu]{.idx}.

Bây giờ hãy nhìn vào trong máy tính bỏ túi, ở @fig:apx-bad-difference. Căn bậc hai là 0,012002000 với tám chữ số. Khi trừ đi 0,012000000, nó mất bốn chữ số. Bốn chữ số còn lại vẫn đủ tốt cho một pH. Nhưng rồi đến phép trừ thứ hai, $c - h$. Nó cần đúng những chữ số đã mất ở dòng trước.

::: figure fig:apx-bad-difference {fig=f1-12-bad-difference width=1}
Hai phép trừ với tám chữ số. Các chữ số màu xám giống nhau ở hai hàng, và chúng biến mất. Sau phép trừ thứ hai thì không còn gì. Các chữ số đúng ghi ở bên phải.
:::

## Cùng một công thức, bộ áo khác {#sec:apx-other-form}

Bạn có phải mua máy tốt hơn không? Với mười hai chữ số, nó cho $8{,}33\times10^{-11}$, đúng đến ba chữ số. Với lượng acid ít hơn mười lần, nó cho $8{,}5\times10^{-13}$ chứ không phải $8{,}33\times10^{-13}$, và rắc rối trở lại. Tốt hơn là bỏ hẳn phép trừ.

::: derivation der:apx-conjugate (Công thức nghiệm không có phép trừ)
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
Gọi căn ấy là $R = \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}$. Phần nguy hiểm là $R - K_\mathrm{a}$. Nhân nó với $R + K_\mathrm{a}$, nơi không có gì triệt tiêu được:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ (R - K_\mathrm{a})(R + K_\mathrm{a}) = R^2 - K_\mathrm{a}^2 = 4K_\mathrm{a}c. $$
Trên giấy, hai bình phương $K_\mathrm{a}^2$ triệt tiêu nhau một cách chính xác, trước khi có chữ số nào bị làm tròn. Chia cho $2(R + K_\mathrm{a})$:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ h = \frac{R - K_\mathrm{a}}{2} = \frac{2K_\mathrm{a}c}{K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}. $$ {#eq:apx-good-form}
:::

::: lean der:apx-conjugate
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng hai dạng bằng nhau khi $K_\mathrm{a}$ lớn hơn không và $c$ không âm. Nó cũng đã kiểm tra rằng $h$ này là nghiệm của @eq:apx-quadratic, và ngoài nó không còn nghiệm không âm nào khác. Ở đây Lean làm việc với những con số chính xác. Vì thế chứng minh không nói gì về các chữ số mà máy tính bỏ túi làm mất.
:::

@eq:apx-bad-form và @eq:apx-good-form bằng nhau với mọi $K_\mathrm{a}$ và $c$. Trong đại số, chúng là một công thức. Trong máy tính bỏ túi, chúng là hai. Dạng mới chỉ có một phép cộng, mà tổng của hai số dương thì không làm mất gì.

Còn phần acid còn nguyên? Định luật tác dụng khối lượng cho nó mà không cần phép trừ nào. Từ $K_\mathrm{a} = h^2/(c - h)$ ta có $c - h = h^2/K_\mathrm{a}$.

::: example ex:apx-digits (Tám chữ số, hai cách)
Lấy $K_\mathrm{a} = 0{,}012$ và ở mỗi bước chỉ dùng tám chữ số. Cách thứ nhất là @eq:apx-bad-form rồi $c - h$. Cách thứ hai là @eq:apx-good-form rồi $h^2/K_\mathrm{a}$. Cột cuối tính với bốn mươi chữ số. Mọi con số đều tính bằng mol/L.

| $c$ | Acid còn nguyên, cách thứ nhất | Cách thứ hai | Giá trị đúng |
| --- | --- | --- | --- |
| $10^{-2}$ | $3{,}510004\times10^{-3}$ | $3{,}510004\times10^{-3}$ | $3{,}510004\times10^{-3}$ |
| $10^{-4}$ | $8{,}195\times10^{-7}$ | $8{,}1972718\times10^{-7}$ | $8{,}1972718\times10^{-7}$ |
| $10^{-5}$ | $8{,}5\times10^{-9}$ | $8{,}3194736\times10^{-9}$ | $8{,}3194736\times10^{-9}$ |
| $10^{-6}$ | 0 | $8{,}3319446\times10^{-11}$ | $8{,}3319447\times10^{-11}$ |

Cách thứ nhất kém dần qua từng hàng. Cách thứ hai giữ được bảy chữ số trở lên cho đến hàng cuối, trên cùng một cái máy. @fig:apx-two-forms đếm chúng. (Trong cả hai cách, chúng tôi bỏ qua oxonium của nước. Ở hàng cuối, nó làm giá trị đúng thay đổi khoảng một phần trăm.)
:::

::: figure fig:apx-two-forms {fig=f1-12-two-forms width=1}
Số chữ số còn sống sót trong lượng acid còn nguyên, với hai dạng công thức, trên máy tính bỏ túi có tám chữ số. Số chữ số tốt được đếm bằng cách so với giá trị đúng.
:::

Hình này cũng cho thấy khi nào bạn không cần bận tâm: ở $10^{-2}$ mol/L, cả hai dạng đều tốt, vì $R$ và $K_\mathrm{a}$ cách xa nhau.

## Chuỗi cứu được các chữ số {#sec:apx-save}

Trong một giây, bao nhiêu nguyên tử của miligam polonium phân rã? Theo @sec:slo-exp, phần còn lại sau một giây là $\mathrm{e}^{-u}$ với $u = kt = 5{,}798\times10^{-8}$. Vậy phần đã mất là $1 - \mathrm{e}^{-u}$. Với tám chữ số,
$$ 1 - \qty{0.99999994}{} = \qty{0.00000006}{} = 6\times10^{-8}. $$
Chỉ còn một chữ số, và đáp số quá cao 3,5 phần trăm.

Ở đây tiếp tuyến lại tốt hơn công thức chính xác! @sec:one-more-term cho $1 - \mathrm{e}^{-u} \approx u - u^2/2$. Số hạng thứ hai là $1{,}7\times10^{-15}$, nên phần đã mất là $5{,}798\times10^{-8}$, có đủ mọi chữ số mà bạn muốn. Số 1 đã đi mất, và không còn gì để triệt tiêu. Trong $2{,}87\times10^{18}$ nguyên tử, khoảng $1{,}66\times10^{11}$ phân rã trong giây này.

Vậy phép tính gần đúng không phải lúc nào cũng kém công thức chính xác. Khi $u$ nhỏ, công thức chính xác để mất trong máy nhiều hơn chuỗi để mất trên giấy. Người lập trình biết điều này. Hầu hết các ngôn ngữ có riêng một hàm cho $\mathrm{e}^x - 1$, thường gọi là `expm1`, và khi $x$ nhỏ thì hàm ấy dùng một chuỗi.

## Bước cũng có thể quá nhỏ {#sec:apx-valley}

Ở @sec:slo-zoom, ta tìm độ dốc từ hai điểm nằm gần nhau, và càng gần càng tốt. Lúc nào cũng thế sao? Hãy lấy một máy tính giữ 16 chữ số. Độ dốc của $\mathrm{e}^x$ tại $x = 1$ là chính $\mathrm{e}$, nên bạn kiểm tra được. Tính
$$ \frac{\mathrm{e}^{1+s} - \mathrm{e}^{1}}{s} $$
với bước $s$ nhỏ dần. @fig:apx-valley cho thấy sai số.

::: figure fig:apx-valley {fig=f1-12-difference-quotient width=1}
Sai số của độ dốc tìm từ hai điểm, tính theo phần của độ dốc đúng, vẽ theo bước. Cả hai trục đều là trục logarit. Chương trình vẽ hình này đã tính từng chấm với 16 chữ số của một máy tính thông thường.
:::

Ở bên phải, sai số giảm theo bước, bước nhỏ đi mười lần thì sai số cũng nhỏ đi mười lần. Đó là độ cong của đường cong, phần $s/2$ của số hạng tiếp theo. Ở bên trái, sai số lại lớn lên. Hai độ cao gần bằng nhau, hiệu của chúng có ít chữ số tốt, mà lại đem chia cho một con số bé tí. Tại $s = 10^{-16}$, máy không phân biệt được hai độ cao nữa. Nó nói rằng $\mathrm{e}^x$ nằm ngang.

Bước tốt nhất nằm trong thung lũng, gần $10^{-8}$, và nó cho khoảng tám chữ số tốt trong số mười sáu. Theo cách này thì không thể có nhiều hơn. Trong phòng thí nghiệm bạn cũng gặp đúng thung lũng ấy. Nếu bạn đọc tốc độ từ hai điểm của một đường cong có nhiễu, hai điểm xa nhau bỏ sót độ cong, còn hai điểm gần nhau chỉ cho thấy nhiễu.

## Bao nhiêu chữ số thì đáng giữ? {#sec:apx-worth}

Hãy tính lại pH của ethanoic acid 0,10 mol/L. Máy tính bỏ túi hiện 2,88286254. Trong đó những chữ số nào đúng? Có ba thứ làm chúng sai, và @fig:apx-three-errors đặt cả ba lên một thang.

- *Dữ liệu.* $\mathrm{p}K_\mathrm{a}$ cho là 4,76. Nó có thể là 4,755 hoặc 4,765. Điều này làm $h$ thay đổi 0,6 phần trăm.
- *Công thức.* Công thức gần đúng quá cao 0,66 phần trăm. Phương trình bậc hai không có sai số ấy, nhưng nó bỏ qua nước, và nó coi như các ion không chịu lực gì từ nhau.
- *Phép tính.* Mười chữ số, ở dạng không có gì triệt tiêu: dưới 0,0000001 phần trăm.

::: figure fig:apx-three-errors {fig=f1-12-three-errors width=1}
Ba sai số của $h$ với ethanoic acid 0,10 mol/L, trên một thang các luỹ thừa của mười. Sai số lớn nhất quyết định bạn được viết bao nhiêu chữ số.
:::

Sai số lớn nhất là thứ quyết định. pH là 2,88, còn sáu chữ số kia trên màn hình chỉ là số học. Hãy nhìn cả hai sai số đầu: chúng gần bằng nhau. Công thức gần đúng không làm mất nhiều hơn cái mà hằng số đã làm tròn đằng nào cũng làm mất. Với acid này ở nồng độ này, phương trình bậc hai chẳng bõ công viết ra.

Đó là công dụng của cả chương. Đừng hỏi công thức có chính xác không. Hãy hỏi sai số của nó lớn bao nhiêu, và đặt sai số ấy cạnh sai số của dữ liệu. Rồi chọn cách đơn giản nhất mà vẫn nằm dưới mức đó.

::: check chk:digits-that-die
1. Một bình đầy khí có khối lượng 152,418 g, còn bình rỗng là 152,231 g. Mỗi số chỉ có thể sai 0,001 g. Bạn biết khối lượng của khí tốt đến đâu?
2. Tính $\sqrt{1{,}0002} - 1$ với sáu chữ số sau dấu phẩy. Sau đó nhân và chia với $\sqrt{1{,}0002} + 1$ rồi tính lại.
3. Với những acid nào thì @eq:apx-bad-form vô hại: những acid có $K_\mathrm{a}$ nhỏ hơn $c$ rất nhiều, hay có $K_\mathrm{a}$ lớn hơn $c$ rất nhiều?
4. Một chương trình tính độ dốc với bước $10^{-15}$, "để càng chính xác càng tốt". Bạn sẽ nói gì với người viết nó?
5. Có người cho biết pH của một loại giấm là 2,4172. Nồng độ thì biết đến 2 phần trăm. Bạn tin những chữ số nào?
:::
