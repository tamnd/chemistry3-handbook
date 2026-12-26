---
title: Cùng một chỗ
source: content/B1-biochemistry/09-inhibitors/02-the-same-seat.md
source_hash: 8d6ecfda
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai vị khách và một cái ghế. Nếu cả hai đều ở trong phòng, ai được ngồi? Điều đó tuỳ vào hai chuyện: mỗi loại có bao nhiêu người, và mỗi người khi đã ngồi thì ngồi bao lâu. Gần như cả lí thuyết chỉ có thế. Phần còn lại là đếm.

## Đếm các chỗ một lần nữa {#sec:inh-count-again}

::: definition def:inh-competitive (Ức chế cạnh tranh) {lean="none: a definition"}
Trong **ức chế cạnh tranh**, enzyme giữ được chất ức chế hoặc cơ chất, và không bao giờ giữ cả hai một lúc. Độ mạnh của chất ức chế được cho bằng *hằng số ức chế* $K_\mathrm{I}$. Đó là nồng độ mà ở đó nó chiếm một nửa số túi khi không có cơ chất.
:::

$K_\mathrm{I}$ nhỏ nghĩa là một vị khách ngồi chắc: chỉ cần một ít là đủ. Đơn vị của nó là đơn vị nồng độ, giống như đơn vị của $K_\mathrm{M}$.

::: derivation der:inh-same-seat (Định luật khi có đối thủ) {lean="none: a count of seats, as in @der:mmk-with-products"}
Một cái túi thì trống, hoặc giữ S, hoặc giữ chất ức chế I. Gọi $e$ là phần các túi trống. Cứ mỗi túi trống thì có $[\mathrm{S}]/K_\mathrm{M}$ túi có S, như trong @der:mmk-law. Và có $[\mathrm{I}]/K_\mathrm{I}$ túi có I, vì ở $[\mathrm{I}] = K_\mathrm{I}$ thì số túi giữ I bằng số túi trống. Tất cả các phần cộng lại thành một:
$$ e\left(1 + \frac{[\mathrm{S}]}{K_\mathrm{M}} + \frac{[\mathrm{I}]}{K_\mathrm{I}}\right) = 1. $$
Chỉ những túi có S mới làm ra sản phẩm. Nhân cả tử và mẫu với $K_\mathrm{M}$:
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{[\mathrm{S}] + K_\mathrm{M}\left(1 + [\mathrm{I}]/K_\mathrm{I}\right)}. $$ {#eq:inh-same-seat}
:::

Hãy so với định luật khi không có phanh, @eq:mmk-law. Chỉ một điều đã đổi. Ở chỗ của $K_\mathrm{M}$, bây giờ có một con số lớn hơn, *hằng số Michaelis biểu kiến*:
$$ K_\mathrm{M,app} = K_\mathrm{M}\left(1 + \frac{[\mathrm{I}]}{K_\mathrm{I}}\right). $$ {#eq:inh-apparent-km}

Tốc độ cao nhất thì không hề đổi. Với các sản phẩm của invertase, ta đã viết $1 + a[\mathrm{P}]$ cho cái ngoặc. Đó là cùng một thứ, và $a$ là tổng của hai số hạng $1/K_\mathrm{I}$, mỗi sản phẩm một số.

::: example ex:inh-fructose (Thử với các ống của năm 1913)
Invertase có $K_\mathrm{M}$ = 16,7 mmol/L, và với fructose thì $K_\mathrm{I}$ = 58,8 mmol/L. Một ống có 83,3 mmol/L sucrose. Nếu trong ống có thêm 83,3 mmol/L fructose thì lúc đầu nó chậm hơn bao nhiêu?

*Lời giải.* Khi không có fructose, tốc độ bằng $83{,}3/(83{,}3 + 16{,}7) = 0{,}833$ của tốc độ cao nhất. Khi có, hằng số biểu kiến là
$$ K_\mathrm{M,app} = \qty{16.7}{} \times \left(1 + \frac{\qty{83.3}{}}{\qty{58.8}{}}\right) = \qty{40.4}{mmol/L}, $$
và phần ấy là $83{,}3/(83{,}3 + 40{,}4) = 0{,}673$. Vậy ống không có fructose bắt đầu nhanh gấp $0{,}833/0{,}673 = 1{,}24$ lần.

*Kiểm tra.* Bằng một cái thước đặt lên các đường cong của mình, hai tác giả tìm ra 1,26. Hằng số 58,8 là trung bình từ vài ống như thế, nên 1,24 và 1,26 gần nhau đến mức ta có thể mong. Cũng phép tính ấy cho glucose, với 91 mmol/L, cho 1,15, và họ tìm ra 1,18.
:::

## Các túi và các đường cong {#sec:inh-pockets-and-curves}

Bây giờ thêm cơ chất thì sao? Trước hết hãy nghĩ đến cái ghế. Ở cửa càng có nhiều khách loại S, thì người ngồi xuống tiếp theo càng hay là một S. Với một trăm S cho mỗi I, cái phanh hầu như chẳng bao giờ đến lượt (@fig:inh-same-or-other).

::: figure fig:inh-same-or-other {fig=b1-09-same-seat-other-seat width=1}
Vẫn mười hai enzyme ấy khi có ít và khi có nhiều cơ chất (các phần được tính ra; vị trí thì rút ngẫu nhiên). *Hàng trên:* cái phanh ngồi cùng chỗ. *Hàng dưới:* cái phanh ngồi chỗ khác, dành cho mục sau. Cạnh mỗi hàng là đường cong của nó cùng hai thời điểm ấy.
:::

Hãy nhìn hàng trên. Khi ít cơ chất, phần lớn các chỗ bị cái phanh chiếm. Khi nhiều cơ chất, cái phanh đã bị đẩy ra, và gần như mọi túi đều làm việc. Vậy ở bên trái, đường cong có phanh nằm thấp hơn hẳn đường kia, còn ở bên phải thì hai đường gặp nhau (@fig:inh-more-wins).

::: figure fig:inh-more-wins {fig=b1-09-more-substrate-wins width=0.97}
Một cái phanh ngồi cùng chỗ, với lượng bằng 0, 2 và 5 lần $K_\mathrm{I}$ của nó. Cả ba đường cong đi đến cùng một tốc độ cao nhất. Các chấm đánh dấu một nửa của nó. Chúng dời sang phải, 3 lần và 6 lần.
:::

Điều này trả lời câu hỏi lúc đầu: khi cơ chất thừa ra rất xa, tốc độ trở lại *gần như trọn vẹn*. Nếu bạn đã chọn "khoảng một nửa", có lẽ bạn nghĩ rằng cái phanh giữ chỗ của nó. Nó không giữ. Mỗi phân tử I rời đi sau một thời gian ngắn, và khi ấy đám đông ở cửa quyết định ai vào tiếp theo.

Phải thừa ra bao nhiêu? Muốn đạt 90 phần trăm, bạn cần chín lần hằng số biểu kiến. Với $[\mathrm{I}] = 5K_\mathrm{I}$, đó là 54 lần $K_\mathrm{M}$. Có thể thắng được cái phanh, nhưng cái giá tăng lên theo từng phân tử của nó.

::: figure fig:inh-slide {fig=b1-09-slide-inhibitor width=0.97 interactive=slide-inhibitor}
Chất ức chế tự đặt ra "I" với hai lượng, ngồi cùng chỗ và ngồi chỗ khác. Đường nét đứt là enzyme khi không có nó. Trên màn hình, bạn thay đổi lượng và loại. Hãy để ý chiều cao ở đầu bên phải và vị trí của điểm một nửa.
:::

Hãy làm một việc với @fig:inh-slide. Đặt cái phanh vào cùng chỗ, rồi lấy càng lúc càng nhiều. Dùng tay che nửa bên phải của hình. Đường cong chìm xuống, cứ như enzyme đang kém đi. Bây giờ hãy bỏ tay ra.

## Một đường thẳng cho hằng số {#sec:inh-line}

Làm sao đo được $K_\mathrm{I}$? Bạn phải làm điều đã làm cho $K_\mathrm{M}$, vài lần liền. Lấy một lượng chất ức chế, đo tốc độ ở năm lượng cơ chất, và tìm $K_\mathrm{M}$ biểu kiến. Làm lại với những lượng chất ức chế khác. @eq:inh-apparent-km nói trước bạn sẽ thấy gì:
$$ K_\mathrm{M,app} = K_\mathrm{M} + \frac{K_\mathrm{M}}{K_\mathrm{I}}\,[\mathrm{I}]. $$
Đây là một đường thẳng. Nó gặp trục đứng ở $K_\mathrm{M}$. $K_\mathrm{I}$ ở đâu? Hãy đi lên đến hai lần $K_\mathrm{M}$ và đọc lượng chất ức chế ở phía dưới (@fig:inh-line). Ở đó cái ngoặc bằng hai, nên $[\mathrm{I}]$ chính là $K_\mathrm{I}$.

::: figure fig:inh-line {fig=b1-09-apparent-km-line width=0.97}
$K_\mathrm{M}$ biểu kiến của invertase theo lượng của một sản phẩm, tính với các hằng số của năm 1913. Mỗi đường cao gấp đôi lúc đầu ở đúng $K_\mathrm{I}$ của sản phẩm ấy. Đường của fructose dốc hơn, nên trong hai chất, nó là cái phanh mạnh hơn.
:::

Nếu các chấm của một phép đo thật nằm trên một đường như thế *và* tốc độ cao nhất vẫn như cũ, thì một chất ức chế cạnh tranh giải thích được cả hai điều. Nếu không, thì đang có chuyện khác.

Có một lối ngắn hơn, và Michaelis cùng Menten đã dùng nó. Đo một tốc độ khi có chất ức chế và một tốc độ khi không có, với cùng lượng cơ chất, rồi tính $K_\mathrm{I}$ từ tỉ số. Lối này tốn hai ống chứ không phải hai mươi lăm. Nhưng nó *giả định* rằng cái phanh là loại cạnh tranh. Làm sao thử điều này bằng ít ống? Hãy dùng cùng lượng phanh với ít cơ chất hơn. Nếu hai bên tranh nhau một chỗ, thì khi ấy cái phanh phải mạnh lên.

::: example ex:inh-less-sugar (Cái phanh khi có ít đường hơn)
Trong những ống khác, hai tác giả chỉ lấy 41,6 mmol/L sucrose, và vẫn khoảng 83 mmol/L fructose. Định luật đoán trước là chậm đi mấy lần? Họ đã tìm ra gì?

*Lời giải.* Khi không có fructose, phần ấy là $41{,}6/(41{,}6 + 16{,}7) = 0{,}714$. Khi có, nó là $41{,}6/(41{,}6 + 40{,}4) = 0{,}507$. Tỉ số là 1,41. Họ tìm ra 1,43 ở một cặp ống và 1,33 ở một cặp khác. Với gấp đôi lượng đường, tỉ số đã là 1,26.

*Kiểm tra.* Cùng một lượng fructose làm enzyme chậm đi nhiều hơn khi có ít đường hơn. Một cái phanh có chỗ riêng thì sẽ chẳng bận tâm, như mục sau cho thấy. Hai giá trị 1,43 và 1,33 còn cho bạn biết cái thước đặt lên đường cong chính xác đến đâu: lệch chừng 0,05 về mỗi phía.
:::

::: figure fig:inh-check-which {fig=b1-09-check-which-brake width=0.97}
Cho câu kiểm tra dưới đây. Một enzyme khi không có phanh và khi có hai cái phanh khác nhau, *A* và *B* (tự đặt ra).
:::

::: check chk:the-same-seat
1. Trong hai cái phanh ở @fig:inh-check-which, cái nào ngồi vào chỗ của cơ chất? Bạn nhận ra điều đó bằng cách nào?
2. Hãy đọc $K_\mathrm{M}$ và $K_\mathrm{M}$ biểu kiến với cái phanh này. Lượng của nó là 1,0 mmol/L. $K_\mathrm{I}$ của nó là bao nhiêu?
3. Hãy viết tiếp câu này: "Ở $[\mathrm{I}] = K_\mathrm{I}$, tôi cần lượng cơ chất gấp \_\_\_\_ lần để có cùng một tốc độ."
4. Một enzyme có một cái phanh cạnh tranh ở mức $3K_\mathrm{I}$. Cơ chất ở mức $K_\mathrm{M}$. Còn lại bao nhiêu phần của tốc độ cao nhất?
:::
