---
title: Một phân tử cũng là một nồng độ
source: content/B3-molecular-biology-for-chemists/10-switches/02-one-molecule-is-a-concentration.md
source_hash: 05c5bce6
translator: agent:vi-2026-12
reviewed_by: ""
---

Với một cốc nước, người ta nói về nồng độ, và chẳng ai đếm cả. Một mililít với 1 nmol/L chứa 600 tỉ phân tử. Trong một tế bào, có thể đếm số protein ức chế trên hai bàn tay. Nói về nồng độ của *một* phân tử thì có nghĩa gì không? Có, và nó cho ta con số đầu tiên của chương này.

## Một thì đông đến mức nào? {#sec:swi-how-crowded}

Một con vi khuẩn như của chúng ta có thể tích khoảng 1 fL. Đó là một khối lập phương có cạnh một phần nghìn milimét. Hãy đặt một phân tử vào đó:

$$ c = \frac{1}{\qty{6.022e23}{mol^{-1}} \times \qty{1e-15}{L}} = \qty{1.66e-9}{mol/L} . $$

*Một phân tử trong một tế bào là 1,7 nmol/L.* Với nhà hoá học, đây là một con số nhỏ, nhưng protein ức chế giữ chỗ của nó tốt đến mức vài nmol/L là quá đủ.

::: figure fig:swi-one-in-a-cell {fig=b3-10-one-in-a-cell width=1}
Một phân tử trong một tế bào và một phân tử trong một giọt có thể tích một phần mười mililít. Số phân tử thì bằng nhau, nồng độ thì không.
:::

Chỗ ấy bị chiếm trong bao lâu? Hãy nhìn một chỗ và các protein ức chế tự do quanh nó. Khi chỗ ấy trống, các protein ức chế đến với tốc độ tỉ lệ với nồng độ $c$ của chúng. Khi nó bị chiếm, phân tử đang ở đó rời đi với tốc độ không phụ thuộc vào $c$. Về lâu dài, số lần đến bằng số lần đi. Vậy các tỉ lệ là

$$ \text{bị chiếm} = \frac{c}{c + K_\mathrm{R}}, \qquad \text{trống} = \frac{K_\mathrm{R}}{c + K_\mathrm{R}} , $$ {#eq:swi-taken}

với hằng số phân li $K_\mathrm{R}$ của protein ức chế và chỗ của nó. Đây là đường cong của mọi protein có một cái túi (@sec:hbn-half-full). Lần này cái túi là một đoạn DNA.

Bạn có khựng lại ở chữ $c$ không? Nên thế. Khi protein ức chế duy nhất của tế bào nằm ở chỗ của nó, không còn protein ức chế nào bơi nữa. Vậy có phải trừ nó ra không? Không, vì $c$ đại diện cho các lần đến, và một protein ức chế chỉ đến khi chỗ ấy *trống*. Vào lúc đó mọi phân tử đều đang bơi. Vậy hãy đếm mọi phân tử của tế bào, và bạn sẽ đúng ngay cả khi chỉ có một.

::: example ex:swi-one-molecule (Một protein ức chế cho cả tế bào)
Tế bào có 1 fL, một protein ức chế và một chỗ dành cho nó, với $K_\mathrm{R} = \qty{1}{nmol/L}$. Chỗ ấy bị chiếm trong bao nhiêu phần thời gian?

$$ \text{bị chiếm} = \frac{\qty{1.66}{}}{\qty{1.66}{} + 1} = \qty{0.62}{} . $$

*Nó bị chiếm 62 phần trăm thời gian và trống 38 phần trăm.* Trong phần dự đoán, đây là đáp án thứ ba. Một phân tử giữ cho gen đóng trong hơn nửa ngày, dù nó có cả tế bào để bơi.

*Tính ngược lại.* Bây giờ hãy để nó gắn kém đi mười lần, với 10 nmol/L. Khi đó $1{,}66/11{,}66 = 14$ phần trăm. Một phân tử không còn ra dáng một công tắc nữa, và tế bào cần nhiều phân tử hơn.
:::

## Mười và một trăm {#sec:swi-ten}

::: example ex:swi-ten-and-a-hundred (Thêm nhiều phân tử thì được gì)
Vẫn chỗ ấy, với 10 phân tử và với 100. Nó trống bao lâu?

Mười phân tử là 16,6 nmol/L, và chỗ ấy trống $1/(1 + 16{,}6) = 5{,}7$ phần trăm thời gian. Một trăm phân tử là 166 nmol/L và để nó trống $1/167 = 0{,}60$ phần trăm.

*Số phân tử tăng mười lần thì tỉ lệ trống giảm khoảng mười lần.* Nó không về không, và chẳng có số phân tử nào làm nó về không được. Một gen "đã tắt" thỉnh thoảng vẫn được đọc.
:::

::: figure fig:swi-free-against-copies {fig=b3-10-free-against-copies width=1}
Tỉ lệ trống theo số phân tử trong một tế bào 1 fL, cho một chỗ có hằng số 1 nmol/L. Cả hai thang đều đi theo từng bậc mười lần. Đường cong được tính bằng @eq:swi-taken.
:::

Từ khoảng năm phân tử trở đi, đường cong trong @fig:swi-free-against-copies gần như là một đường thẳng. Ở đó chỗ ấy hầu như luôn bị chiếm, và chỉ những khoảnh khắc trống hiếm hoi mới đáng kể. Tăng số phân tử lên gấp đôi thì các khoảnh khắc trống giảm một nửa. *Vì vậy tế bào có 10 phân tử là một tế bào khác hẳn tế bào có 100, dù cả hai đều "tắt".*

Một tế bào thật có bao nhiêu phân tử? Với protein ức chế của chúng ta, người ta đếm được khoảng mười phân tử nguyên vẹn, và phần lớn thời gian chín phần mười trong số đó bám trên những đoạn DNA khác [@bionumberstf2026; @elf2007]. Mục sau sẽ phải giải quyết chuyện này.

## Các tỉ lệ ấy trông thế nào theo thời gian {#sec:swi-in-time}

Tỉ lệ 38 phần trăm là một trung bình dài hạn. Bạn sẽ thấy gì nếu có thể theo dõi chính cái chỗ ấy?

::: figure fig:swi-share-of-the-time {fig=b3-10-share-of-the-time width=1}
Một chỗ trong 100 phút, với một protein ức chế trong tế bào (trên) và với mười (dưới). Đây là mô phỏng có yếu tố ngẫu nhiên: một protein ức chế ở lại trung bình 5 phút, và $K_\mathrm{R}$ là 1 nmol/L.
:::

Một protein ức chế ở lại chỗ của nó khoảng năm phút [@hammar2014]. Chúng tôi dùng con số này cho @fig:swi-share-of-the-time, và phần còn lại suy ra từ đó. Với một protein ức chế, chỗ ấy trống 38 phần trăm thời gian, vậy một quãng trống kéo dài trung bình $5 \times 38/62 = 3$ phút. Với mười protein ức chế, phân tử tiếp theo đến sớm hơn mười lần, sau 18 giây. Phân tử đang nằm ở đó chẳng quan tâm có bao nhiêu phân tử khác. Nó vẫn ở lại năm phút như trước.

Có thể bạn đã nghe câu này: *một công tắc hoặc bật hoặc tắt.* Hãy tìm chữ "tắt" trong hình. Bản thân cái chỗ thì bị chiếm hoặc trống, điều đó đúng. Nhưng tế bào cảm nhận tỉ lệ, và một tỉ lệ có thể nhận mọi giá trị giữa 0 và 1. Trong mỗi quãng trống, một polymerase có cơ hội. Một lần bắt đầu cho một lời nhắn, và một lời nhắn cho vài enzyme. Vậy ngay cả tế bào không có đường sữa cũng có vài enzyme ấy. **Một công tắc làm từ phân tử là một tỉ lệ thời gian.**

Trong tế bào, các quãng trống đến một cách ngẫu nhiên. Trong hai tế bào chị em có cùng các gen, có thể giờ vừa rồi tế bào này có ba lần bắt đầu còn tế bào kia không có lần nào. Với mười phân tử thì không thể mong mọi thứ đều đặn.

::: check chk:swi-copies
::: figure fig:swi-check-copies {fig=b3-10-check-copies width=1}
Tỉ lệ trống của một chỗ, cho hai protein ức chế P và Q, trong một tế bào 1 fL. Các đường này được tự đặt ra cho trang này.
:::

1. Bao nhiêu phân tử P để chỗ ấy trống trong một nửa thời gian? $K_\mathrm{R}$ của P là bao nhiêu?
2. Q giữ yếu hơn bao nhiêu lần?
3. Một tế bào có 3 phân tử P. Nó lớn lên gấp đôi thể tích và không làm thêm P. Bây giờ tỉ lệ trống là bao nhiêu?
:::
