---
title: Nhiệt trở lớn nhất thắng
source: content/T2-transport-phenomena-and-unit-operations/07-heat-exchangers/02-the-largest-resistance-wins.md
source_hash: fd83fe7e
translator: agent:vi-2026-12
reviewed_by: ""
---

Giữa sữa nóng và sữa lạnh có một tấm thép, mỏng hơn một đồng xu. Vậy mà trên đường đi, nhiệt phải qua ba cái cổng, và thép chỉ là một trong số đó.

## Ba cái cổng {#sec:hxr-gates}

Nhiệt rời dòng nóng và trước hết phải qua lớp chất lưu nóng bám vào vách. Rồi nó đi qua thép. Rồi nó phải qua lớp chất lưu lạnh ở bên kia (@fig:hxr-three-resistances). Cổng nào cũng lấy một phần của độ chênh.

::: figure fig:hxr-three-resistances {fig=t2-07-three-resistances width=1}
Một nhát cắt qua một tấm. Nhiệt độ giảm trong màng ở bên nóng, giảm một chút trong thép, rồi lại giảm trong màng ở bên lạnh. Các màng thật mỏng hơn trong hình. Tính cho 5000 W/(m² K) ở cả hai bên.
:::

Bạn đã làm phép cộng này ở @sec:cdc-series. Mật độ dòng là cả độ chênh chia cho tổng các nhiệt trở. Trong thiết bị trao đổi nhiệt, ta dùng tổng này thường xuyên đến mức nghịch đảo của nó có tên riêng.

::: definition def:hxr-overall-coefficient (Hệ số truyền nhiệt tổng) {lean="none: một định nghĩa"}
Một bức vách có bề dày $d$ và độ dẫn nhiệt $\lambda$ đứng giữa hai chất lưu có các hệ số $h_1$ và $h_2$. **Hệ số truyền nhiệt tổng** $U$ của nó được cho bởi
$$ \frac1U = \frac1{h_1} + \frac d\lambda + \frac1{h_2} , \qquad J_q = U\,\Delta T . $$ {#eq:hxr-overall}
Đơn vị của nó là W/(m² K). Ở đây $\Delta T$ là độ chênh từ chất lưu này sang chất lưu kia, tại cùng một chỗ của vách.
:::

Hãy đọc $U$ như sau. Cứ mỗi độ chênh, có $U$ oát đi qua mỗi mét vuông. Một tấm sạch trong nhà máy sữa có khoảng 5000 W/(m² K) [@tetrapakheat2026]. Cửa sổ hai lớp kính ở @sec:cdc-window có 2,8.

## Tiền giúp được ở đâu {#sec:hxr-money}

::: example ex:hxr-largest (Bạn cải thiện bên nào?)
Một bức vách bằng thép không gỉ dày 1 mm đứng giữa hai chất lưu. Lúc đầu cả hai bên có $h = 5000$ W/(m² K), như với nước chảy nhanh. Sau đó một bên chỉ có 50, như với không khí từ quạt. $U$ là bao nhiêu, và bạn được gì khi tăng gấp đôi một trong các con số?

*Nước và nước.* Ba nhiệt trở là $1/5000 = 0{,}200$; $0{,}001/16 = 0{,}063$ và lại 0,200 m² K/kW. Tổng là 0,463, vậy $U = 1/0{,}463\times1000 = 2160$ W/(m² K).

*Nước và không khí.* Các nhiệt trở là 0,200; 0,063 và $1/50 = 20$ m² K/kW. Tổng là 20,26, và $U = 49{,}4$ W/(m² K).

*Gấp đôi số 5000.* Một cái bơm mạnh hơn biến 0,200 thành 0,100. Tổng là 20,16, và $U = 49{,}6$.

*Gấp đôi số 50.* Một cái quạt mạnh hơn biến 20 thành 10. Tổng là 10,26, và $U = 97$.

*Nhìn lại.* Khi một bên là không khí, $U$ là hệ số của không khí và gần như chẳng còn gì khác. Bỏ công ở phía nước thì được thêm nửa phần trăm. Vẫn công ấy mà bỏ ở phía không khí thì nhiệt tăng gấp đôi. *Hãy tìm nhiệt trở lớn nhất trước khi tiêu bất cứ thứ gì.*
:::

::: figure fig:hxr-largest-wins {fig=t2-07-largest-wins width=1}
Hệ số truyền nhiệt tổng theo màng tốt hơn trong hai màng. Mỗi đường cong có một màng kém khác nhau. Khi màng tốt cứ tốt lên mãi, đường cong chạy ngang ở giá trị của màng kém. Tính với 1 mm thép.
:::

Các đường cong trong @fig:hxr-largest-wins đường nào cuối cùng cũng nằm ngang. Phần nằm ngang là nơi tiền bị mất. Ở đó bạn cải thiện một thứ chẳng quan trọng gì.

Còn thép thì sao? Khi hai bên đều là nước, nó giữ 14 % của toàn bộ nhiệt trở. Nếu bạn làm nó dày gấp đôi, $U$ giảm từ 2160 xuống 1900. Điều đó đáng để nghĩ, và vì thế các tấm được làm mỏng. Khi một bên là không khí, thép giữ 0,3 %. Ở đó bạn có thể lấy thép dày gấp năm lần mà chẳng ai nhận ra.

## Cánh tản nhiệt {#sec:hxr-fins}

Không phải lúc nào bạn cũng làm cho bên kém tốt lên được. Không khí vẫn là không khí. Nhưng bạn có thể cho nó nhiều vách hơn. Mật độ dòng qua một mét vuông vẫn kém, vậy hãy cho nhiệt mười mét vuông để đi qua.

::: figure fig:hxr-fins {fig=t2-07-fins width=1}
Một cái ống, trong là nước và ngoài là không khí. Mỗi cánh là một con đường bằng kim loại dẫn ra giữa không khí. Các lá mỏng cho không khí bề mặt lớn gấp mười lần ống trơn, hoặc hơn.
:::

Các lá mỏng trên két nước của xe hơi là để làm việc này (@fig:hxr-fins). Nước chạy trong ống, và các ống mang hàng trăm cánh. Nhiệt đi từ nước qua vách, dọc theo kim loại của cánh, rồi rời đi trên một bề mặt lớn. Cánh luôn nằm ở phía không khí. Ở phía nước thì chúng giúp nhầm cổng.

Nếu cánh cho diện tích gấp mười lần thì nhiệt trở của không khí, tính cho một mét vuông ống, còn một phần mười. Trong ví dụ trên, $U$ tăng từ 49 lên 442 W/(m² K). Thật ra thì ít hơn một chút, vì đầu cánh nguội hơn chân cánh.

## Cái thang của các hệ số {#sec:hxr-ladder}

Bây giờ bạn có thể đoán $U$ của một cặp chất lưu trước khi mở bảng tra. Chỉ cần hỏi bên nào kém hơn.

::: figure fig:hxr-ladder-of-u {fig=t2-07-ladder-of-u width=1}
Các giá trị đã làm tròn của hệ số truyền nhiệt tổng, trên một thang theo luỹ thừa của mười. Bốn giá trị là cho vách thép thường [@toolboxoverall2026]. Giá trị cho các tấm là khi hai bên là nước hoặc sữa [@tetrapakheat2026]. Máy thật có thể khác đến hai lần và hơn nữa.
:::

Khi hai bên đều là không khí, $U$ vào khoảng 8, và khi một bên là nước thì vẫn chỉ là 11. Khi hai bên đều là nước, nó lên đến vài trăm nếu chảy chậm, và đến hàng nghìn giữa các tấm sít nhau (@fig:hxr-ladder-of-u). Hơi nước hoá thành nước trên vách chỉ để lại một màng mỏng rồi màng ấy chảy đi, nên đó là một bên rất tốt.

::: check chk:the-largest-resistance-wins
1. Một bức vách có 1000 W/(m² K) ở một bên và 1000 ở bên kia, còn thép hầu như không giữ gì lại. $U$ là bao nhiêu? Vì sao nó không phải là 1000 hay 2000?
2. Một chất lỏng nóng chảy qua ống thép, và không khí thổi quanh ống. Có người đề nghị thay thép bằng đồng. Bạn nói gì?
3. Nếu dầu có $h = 100$ chảy ở ngoài và nước có $h = 4000$ chảy ở trong thì bạn gắn cánh ở phía nào của ống?
:::
