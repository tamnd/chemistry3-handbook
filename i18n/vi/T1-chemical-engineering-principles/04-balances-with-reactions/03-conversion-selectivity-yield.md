---
title: Độ chuyển hoá, độ chọn lọc, hiệu suất
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/03-conversion-selectivity-yield.md
source_hash: 20b83698
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người điều hành hai nhà máy. "Chín phần mười nguyên liệu của chúng tôi phản ứng", người thứ nhất nói. "Cứ hai mươi phân tử phản ứng thì mười chín phân tử thành thứ chúng tôi muốn", người thứ hai nói. Nhà máy của ai tốt hơn? Bạn chưa thể nói được, vì mỗi người đã trả lời một câu hỏi *khác nhau*.

## Ba câu hỏi {#sec:rxb-three-questions}

::: figure fig:rxb-three-questions {fig=t1-04-three-questions width=1}
Ba câu hỏi về một dòng vào. Bao nhiêu đã phản ứng? Trong *phần ấy*, bao nhiêu thành sản phẩm của ta? Trong *cả lượng đưa vào*, bao nhiêu thành sản phẩm của ta?
:::

Ở phần lớn nhà máy có nhiều phản ứng cùng chạy. Nguyên liệu có thể thành thứ bạn muốn, có thể thành thứ khác, hoặc đi ra y như lúc đi vào. Vì thế có ba câu hỏi (@fig:rxb-three-questions), và mỗi câu có một cái tên riêng. Hãy chọn một chất phản ứng A, và chỉ đếm xem A trở thành gì.

::: definition def:rxb-conversion (Độ chuyển hoá) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ chuyển hoá** $X$ của chất phản ứng A là phần A đã phản ứng:
$$ X = \frac{\dot n_\mathrm{A,in} - \dot n_\mathrm{A,out}}{\dot n_\mathrm{A,in}} . $$ {#eq:rxb-conversion}
:::

::: definition def:rxb-selectivity (Độ chọn lọc) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ chọn lọc** $S$ đối với sản phẩm P là phần đã thành P trong lượng A *đã phản ứng*:
$$ S = \frac{\text{A đã thành P}}{\text{A đã phản ứng}} . $$ {#eq:rxb-selectivity}
:::

Tên thứ ba là *hiệu suất* $Y$: phần đã thành P trong lượng A *đã đưa vào*. Bạn đã biết nó từ Tập P1 (@def:lim-yield), ở đó nó là khối lượng thu được, chia cho khối lượng mà chất phản ứng hết trước có thể cho. Với chất phản ứng hết trước, hai con số ấy là một.

::: figure fig:rxb-hundred-propanes {fig=t1-04-hundred-propanes width=1}
Một trăm phân tử propane đã đi vào, mỗi chấm là một phân tử. 60 phân tử đi ra không thay đổi, 36 phân tử thành propene, và 4 phân tử thành thứ khác.
:::

Hãy đếm trong @fig:rxb-hundred-propanes. Trong một trăm phân tử, bốn mươi đã phản ứng: độ chuyển hoá là 40 phần trăm. Trong *bốn mươi* phân tử này, ba mươi sáu đã thành propene: độ chọn lọc là 36 trên 40, tức là 90 phần trăm. Trong cả *một trăm* phân tử, ba mươi sáu đã thành propene: hiệu suất là 36 phần trăm. Ba con số khác nhau vì số ở dưới vạch phân số khác nhau. Nghe thấy một trong ba từ ấy, hãy hỏi ngay: "phần trăm của cái gì?"

::: example ex:rxb-propane (Một nhà máy làm propene)
*Câu hỏi.* 100 mol propane $\ce{C3H8}$ đi vào một cái hộp. Có hai phản ứng:
$$ \ce{C3H8 -> C3H6 + H2} , \qquad \ce{C3H8 -> C2H4 + CH4} . $$
Phía sau hộp (@fig:rxb-propane-sheet) có 60 mol propane, 36 mol propene $\ce{C3H6}$, 36 mol hydrogen, 4 mol ethene $\ce{C2H4}$ và 4 mol methane. Hãy tìm ba con số, và kiểm tra phép cân bằng. Các con số do chúng tôi tự nghĩ ra.

*Ba con số.* $100 - 60 = 40$ mol đã phản ứng, và 36 mol trong đó thành propene.
$$ X = \frac{40}{100} = \qty{0.40}{} , \qquad S = \frac{36}{40} = \qty{0.90}{} , \qquad Y = \frac{36}{100} = \qty{0.36}{} . $$

*Kiểm tra bằng nguyên tử.* Carbon vào: $3 \times 100 = 300$. Carbon ra: $3 \times 60 + 3 \times 36 + 2 \times 4 + 4 = 300$. Hydrogen vào: 800. Hydrogen ra: $8 \times 60 + 6 \times 36 + 2 \times 36 + 4 \times 4 + 4 \times 4 = 800$. Cả hai đều khớp.

*Nhìn lại.* 100 mol đã đi vào, và 140 mol đã đi ra. Bên nào cũng nặng 4,41 kg.
:::

::: figure fig:rxb-propane-sheet {fig=t1-04-propane-sheet width=1}
Cái hộp của ví dụ với các dòng, tính bằng mol. Có sáu dòng cắt qua đường nét chấm, và các nguyên tử đều khớp.
:::

## Một hình vuông và một diện tích {#sec:rxb-square}

Hãy nhân hai con số đầu của ví dụ: $0{,}40 \times 0{,}90 = 0{,}36$. Đó chính là con số thứ ba, và đây không phải là tình cờ.

::: theorem thm:rxb-yield (Hiệu suất bằng độ chuyển hoá nhân độ chọn lọc) {lean="none: phần của một phần, một dòng đại số từ ba định nghĩa"}
Nếu $X$, $S$ và $Y$ thuộc về cùng một chất phản ứng và cùng một sản phẩm, thì
$$ Y = X\,S . $$ {#eq:rxb-yield}
Khi $\nu_\mathrm{P}$ phân tử P sinh ra từ $\nu_\mathrm{A}$ phân tử A (ở đây cả hai được lấy là số dương), "A đã thành P" bằng $\dfrac{\nu_\mathrm{A}}{\nu_\mathrm{P}}$ lần lượng P được tạo ra.
:::

Lí do rất ngắn. Lượng A đã phản ứng nằm dưới vạch phân số trong $S$ và trên vạch phân số trong $X$, nên nó bị giản ước:
$$ \frac{\text{A đã phản ứng}}{\text{A đã đưa vào}} \times \frac{\text{A đã thành P}}{\text{A đã phản ứng}} = \frac{\text{A đã thành P}}{\text{A đã đưa vào}} . $$

::: figure fig:rxb-x-s-y-square {fig=t1-04-x-s-y-square width=1 interactive=rxb-x-s-y-slider}
Một hình vuông cạnh 1. Chiều ngang được cắt ở độ chuyển hoá, chiều cao được cắt ở độ chọn lọc. Diện tích ở góc là hiệu suất. Trong bản chuyển động, bạn dời hai đường cắt, và thử làm cho hiệu suất lớn hơn độ chuyển hoá xem sao.
:::

@fig:rxb-x-s-y-square vẽ điều đó thành hình. Cả hình vuông là lượng đưa vào. Phần đã phản ứng là một dải ở bên trái. Phần dưới của dải là sản phẩm tốt, phần trên bị mất, và tất cả những gì nằm bên phải đã đi qua mà không thay đổi. Một phần diện tích không bao giờ lớn hơn dải chứa nó. Vậy hiệu suất không bao giờ lớn hơn độ chuyển hoá, cũng không bao giờ lớn hơn độ chọn lọc.

Hãy cẩn thận với các hệ số. Nếu một phân tử A cho *hai* phân tử P, thì 100 mol A có thể cho 200 mol P. Nhà máy làm ra 120 mol P đã dùng 60 mol A cho việc đó, và hiệu suất là 60 phần trăm chứ không phải 120. Phân số $\nu_\mathrm{A}/\nu_\mathrm{P}$ trong định lí lo việc này.

Trong những cuốn sách khác bạn sẽ gặp những thói quen khác. Có sách chia sản phẩm tốt cho sản phẩm *xấu* và gọi đó là độ chọn lọc, khi ấy nó có thể là 9 hay 20. Có sách đếm bằng kilôgam, có sách đếm bằng nguyên tử carbon. Như thế không sai, miễn là sách nói rõ.

## Nhà máy nào tốt hơn? {#sec:rxb-two-plants}

::: figure fig:rxb-high-conversion-low-yield {fig=t1-04-high-conversion-low-yield width=1}
Hai nhà máy có cùng một dòng vào. Ở nhà máy thứ nhất, phản ứng nhiều, và một nửa phần ấy bị mất. Ở nhà máy thứ hai, phản ứng ít, và gần như không mất gì.
:::

Trở lại với hai người kia. Nhà máy thứ nhất có độ chuyển hoá 90 phần trăm, và độ chọn lọc là 50 phần trăm. Trong 100 mol A, 45 mol thành sản phẩm, 45 mol thành chất thải, và 10 mol đi ra không thay đổi. Nhà máy thứ hai có độ chuyển hoá 30 phần trăm và độ chọn lọc 95 phần trăm: 28,5 mol thành sản phẩm, 1,5 mol thành chất thải, và 70 mol đi ra không thay đổi (@fig:rxb-high-conversion-low-yield).

Nhìn vào hiệu suất thì nhà máy thứ nhất thắng, 45 so với 28,5. Nhưng hãy nhìn vào phần bị *mất*. Cứ 100 mol sản phẩm, nhà máy thứ nhất làm hỏng 100 mol A, còn nhà máy thứ hai làm hỏng 5 mol. Còn 70 mol đi qua kia thì không hỏng. Đó vẫn là A, tốt như trước. Đưa chúng trở lại từ đầu có được không?

Được, và phần lớn nhà máy lớn làm thế. Khi ấy các con số thay đổi nhiều đến mức lần nào bạn cũng phải nói rõ mình muốn nói gì: độ chuyển hoá trong *một lần đi qua* hộp, hay độ chuyển hoá *của cả nhà máy*. Chương 5 nói về chuyện này. Từ đây đến đó, mỗi thứ chỉ đi qua hộp một lần, và mọi con số của chương này đều hiểu như vậy.

Khi ép độ chuyển hoá lên đến cùng, ta thường phải trả bằng độ chọn lọc, vì sản phẩm tốt ở lại lâu hơn trong hộp nóng và phản ứng tiếp. Phép cân bằng không cho bạn biết vì sao. Nó chỉ cho biết cái giá.

::: figure fig:rxb-check-three-words {fig=t1-04-check-three-words width=1}
Câu hỏi tự kiểm tra. Một bảng, và ba phân số lấy từ bảng ấy. Phân số nào là độ chuyển hoá, phân số nào là độ chọn lọc, và phân số nào là hiệu suất?
:::

::: check chk:rxb-three-words
1. Trả lời câu hỏi của @fig:rxb-check-three-words.
2. Một nhà máy có độ chuyển hoá 80 phần trăm và hiệu suất 60 phần trăm. Độ chọn lọc của nó là bao nhiêu?
3. Ở một nhà máy, tất cả A đều phản ứng, và không chút nào thành P. $X$, $S$ và $Y$ là bao nhiêu?
4. "Độ chọn lọc của chúng tôi là 95 phần trăm, vậy 95 phần trăm nguyên liệu thành sản phẩm." Câu này sai ở đâu?
:::
