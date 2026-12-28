---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/exercises.md
source_hash: 5d72015c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Với mỗi cái hộp, hãy hỏi hai điều: phép cân bằng là gì, và cái gì đồng ý với cái gì? Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:eqs-two-balances {level=1 kind=computation}
Nguyên liệu 120 mol có 40 phần trăm A, và $\alpha = 2{,}5$. Trong một bậc, 40 mol của nó thành hơi.

- *(a)* Viết cân bằng của tổng số mol và cân bằng của A.
- *(b)* Tính $x$ và $y$.
- *(c)* Kiểm tra kết quả bằng tỉ số trong hơi và tỉ số trong chất lỏng.
:::

::: exercise exr:eqs-seven-boxes {level=1 kind=context}
Trong bảy trường hợp này, trường hợp nào là một bậc, trường hợp nào không phải? Mỗi trường hợp nêu một lí do.

- *(a)* Một hỗn hợp lỏng được đun sôi trong nồi. Hơi ở trên chất lỏng một lúc lâu rồi đi ra bằng một ống, còn chất lỏng đi ra bằng ống khác.
- *(b)* Nước vòi chảy qua một cái đĩa đầy xà phòng trong một giây.
- *(c)* Một túi trà treo trong tách cho đến khi trà không đậm thêm nữa. Rồi bạn lấy nó ra.
- *(d)* Hai dòng nước, một mặn một ngọt, nhập vào nhau rồi chảy tiếp thành một.
- *(e)* Một cái phễu có dầu và nước được lắc trong một phút, rồi hai lớp được lấy ra lần lượt.
- *(f)* Một cái rây giữ sỏi lại và cho nước đi qua.
- *(g)* Một cái áo đầy xà phòng được bóp trong chậu mười phút rồi vắt kiệt.
:::

::: exercise exr:eqs-lens-to-square {level=1 kind=data views=true}
Đây là năm nhiệt độ trong thấu kính của benzene và toluene ở 1,013 bar.

| $t$, °C | $x$ | $y$ |
| ---: | ---: | ---: |
| 106,1 | 0,100 | 0,209 |
| 98,5 | 0,300 | 0,511 |
| 92,1 | 0,500 | 0,714 |
| 86,8 | 0,700 | 0,856 |
| 82,2 | 0,900 | 0,959 |

- *Đường cong:* vẽ thấu kính, và bên cạnh nó vẽ hình vuông có đường chéo. Nối mỗi cặp điểm trong thấu kính với một điểm của nó trong hình vuông.
- *Kí hiệu:* tính $\alpha$ cho hàng thứ nhất, hàng thứ ba và hàng cuối. Nó thay đổi theo chiều nào?
- *Các hạt:* vẽ mười phân tử của chất lỏng và mười phân tử của hơi cho hàng có 92,1 °C.
:::

::: exercise exr:eqs-order-the-washes {level=1 kind=computation}
Bạn có hai thể tích nước sạch cho mỗi cái áo, và một thể tích ở lại trong vải. Hãy tính xem còn lại bao nhiêu xà phòng, và xếp năm cách theo thứ tự.

- *(a)* một lần với hai thể tích
- *(b)* hai phần, mỗi phần một thể tích
- *(c)* ba phần, mỗi phần hai phần ba thể tích
- *(d)* hai chậu ngược chiều
- *(e)* ba chậu ngược chiều
:::

## Hai ý cùng một lúc

::: exercise exr:eqs-on-a-mountain {level=2 kind=data}
Trên một ngọn núi, không khí có 0,8 bar. Ở đó benzene tinh khiết sôi ở 72,6 °C và toluene tinh khiết sôi ở 102,5 °C. Ở 84,3 °C, các áp suất hơi là 1,151 bar và 0,449 bar.

- *(a)* Chứng tỏ rằng trên núi, hỗn hợp nửa này nửa kia sôi ở 84,3 °C.
- *(b)* Nó cho thứ hơi nào? So với hơi ở ngang mực nước biển.
- *(c)* Điều này nói gì về một cái tháp làm việc ở áp suất thấp hơn? Nêu một điều lợi. Trước khi quyết định, bạn sẽ hỏi câu gì?
:::

::: exercise exr:eqs-alpha-to-the-n {level=2 kind=derivation}
Một chuỗi lần sôi bắt đầu ở phần mol $x_0$, và mỗi lần chỉ có một chút xíu thành hơi.

- *(a)* Chứng tỏ rằng số lần sôi dẫn đến $x_n$ là
$$ n = \frac{\ln\left(\dfrac{x_n}{1 - x_n}\cdot\dfrac{1 - x_0}{x_0}\right)}{\ln\alpha} . $$
- *(b)* Bạn cần bao nhiêu lần để đi từ 5 phần trăm đến 95 phần trăm, với $\alpha$ bằng 2,5; 1,3 và 1,05?
- *(c)* Công thức nói gì khi $\alpha = 1$? Và điều đó có nghĩa là gì?
:::

::: exercise exr:eqs-line-for-four {level=2 kind=computation}
Lấy $x_\mathrm{D} = 0{,}95$ và $\alpha = 2{,}5$ như trong @ex:eqs-reflux-line, nhưng bây giờ với $R = 4$.

- *(a)* Viết đường làm việc, và vẽ nó từ hai đầu của nó.
- *(b)* Tính $x$ trên ba tầng đầu tiên.
- *(c)* So với $R = 2$. Bạn được gì, và cho mỗi mol sản phẩm thì phải đun sôi thêm bao nhiêu hơi?
:::

::: exercise exr:eqs-four-parts-or-five {level=2 kind=computation}
Một cái áo, ba thể tích nước, chia thành nhiều phần.

- *(a)* Còn lại bao nhiêu sau bốn phần, và sau năm phần? Phần thứ năm có đáng công không?
- *(b)* Hãy chia thành những phần nhỏ dần, nhỏ dần. Dùng máy tính bỏ túi để thấy kết quả dừng lại ở gần 5,0 phần trăm. Đó là con số quen thuộc nào?
- *(c)* Ba chậu ngược chiều để lại 2,5 phần trăm. Nếu chia làm ba phần thì bạn cần bao nhiêu nước để được như thế?
:::

::: exercise exr:eqs-lost-label {level=2 kind=data}
Có người đã làm chuỗi trong @ex:eqs-chain và giữ mỗi phần còn lại trong một chai. Một cái nhãn bị mất. Phép đo cho chai này phần mol 0,74.

::: figure fig:eqs-problem-lost-label {fig=t2-08-problem-lost-label width=1}
Mỗi vòng tròn là một nồi của chuỗi: phần còn lại của nó ở phía phải, hơi của nó ở phía trên. Các con số được bỏ trống.
:::

- *(a)* Chai này từ nồi nào ra? Hơi nào đã rời nồi ấy?
- *(b)* Trong chai có bao nhiêu mol?
- *(c)* Bạn sẽ đổ nó vào nồi nào của một chuỗi mới, và vì sao?
:::

::: exercise exr:eqs-which-alpha {level=2 kind=data}
Có người đo ba cặp cho một hỗn hợp. Các con số là bịa ra.

| $x$ | 0,120 | 0,500 | 0,970 |
| --- | ---: | ---: | ---: |
| $y$ | 0,290 | 0,752 | 0,989 |

- *(a)* Tính $\alpha$ cho từng cặp.
- *(b)* Mỗi $y$ có thể sai 0,005. Mỗi $\alpha$ nằm giữa hai giới hạn nào?
- *(c)* Bạn sẽ dùng giá trị nào cho một cái tháp? Có dấu hiệu nào cho thấy $\alpha$ thay đổi theo $x$ không?
:::

## Cho một buổi tối dài

::: exercise exr:eqs-little-water {level=3 kind=derivation}
Hãy xem cách ngược chiều khi nước ít.

- *(a)* Cho $r = 1$, một thể tích nước cho mỗi cái áo. Sau $n$ chậu còn lại bao nhiêu? Giải thích kết quả bằng các độ giảm.
- *(b)* Cho $r$ nhỏ hơn 1. Chứng tỏ rằng càng thêm chậu, phần còn lại càng tiến đến $1 - r$ rồi dừng ở đó.
- *(c)* Giải thích câu (b) bằng một câu về lượng nhiều nhất mà nước có thể mang đi.
:::

::: exercise exr:eqs-equal-parts {level=3 kind=derivation}
Bạn có $r$ thể tích nước cho một cái áo và muốn dùng làm hai phần, $a$ và $r - a$.

- *(a)* Viết ra phần còn lại sau cả hai lần.
- *(b)* Chứng tỏ rằng xà phòng còn lại ít nhất khi hai phần bằng nhau.
- *(c)* Dùng câu (b) để chứng tỏ rằng với bao nhiêu phần thì các phần cũng phải bằng nhau.
:::

::: exercise exr:eqs-plate-and-stage {level=3 kind=context}
Ba thiết bị, với các con số bịa ra. Một tháp có 20 mâm làm được việc của 14 bậc. Một tháp cao 6 m, chứa đầy những vòng nhỏ, làm được việc của 12 bậc. Một cái ống mảnh dài 25 m làm được việc của 90 000 bậc.

- *(a)* Trong thiết bị nào, bạn có thể chỉ tay vào một bậc?
- *(b)* Một mâm làm được bao nhiêu? Ở tháp thứ hai và ở cái ống, đoạn làm được việc của một bậc dài bao nhiêu?
- *(c)* Một người bạn nói: "Vậy cái ống tốt hơn cái tháp hàng nghìn lần." Cái tháp làm được gì mà cái ống không làm được?
- *(d)* Viết một quy tắc dùng ba từ *mâm*, *bậc* và *đĩa*.
:::

::: exercise exr:eqs-one-distillation {level=3 kind=context}
**Điều này có đúng được không?** Một cái nhãn ghi: "Tinh khiết, vì đã chưng cất một lần."

- *(a)* Với nửa benzene và nửa toluene, một lần sôi làm được tốt nhất đến đâu?
- *(b)* $\alpha$ phải lớn bao nhiêu để một lần sôi của hỗn hợp nửa này nửa kia cho 99 phần trăm?
- *(c)* Bây giờ chất lỏng là nước muối, và hơi là sản phẩm. Lúc này cái nhãn có đúng không? Cặp này có $\alpha$ là bao nhiêu?
- *(d)* Viết cho cái nhãn một câu đúng trong cả hai trường hợp.
:::

::: exercise exr:eqs-alpha-changes {level=3 kind=data}
**Làm cho nó gãy.** Lấy bảng của carbon disulfide và acetone trong @lab:eqs-zawidzki.

- *(a)* Tính $\alpha$ từ hàng thứ nhất, và dùng nó như thể nó là hằng số. Nó báo trước $y$ nào cho $x = 0{,}612$? Người ta đo được bao nhiêu?
- *(b)* Lấy $\alpha = 2{,}52$ từ hàng có 35 phần trăm. Nếu mỗi lần chỉ lấy một chút xíu hơi thì bao nhiêu lần sôi đưa từ 35 đến 95 phần trăm?
- *(c)* Vẽ các điểm đo được và dựng cầu thang bằng thước. Sau hai lần sôi bạn ở đâu, và cầu thang kết thúc ở đâu?
- *(d)* Phép tính ở câu (b) sai ở đâu, dù bước nào của nó cũng đúng?
:::
