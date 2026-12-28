---
title: Chất khí tự sưởi ấm
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/04-a-gas-that-warms-itself.md
source_hash: 58db9931
translator: agent:vi-2026-12
reviewed_by: ""
---

"Không có cầu" chưa phải là toàn bộ sự thật. Giữa hai cái thang có một lối mòn, và nó dài. Trong chất khí ấm, hầu như chẳng ai đi lối ấy. Trong chất lỏng lạnh thì có vài phân tử đi, và mỗi phân tử xuống đến nơi lại toả ra nhiệt.

## Một bậc đi xuống {#sec:oph-one-step}

Ở 20 K, các phân tử ortho ngồi ở $J = 1$, còn các phân tử para ngồi ở $J = 0$. Khi một phân tử ortho thành para, nó xuống một bậc.

::: example ex:oph-one-step (Độ cao của bậc)
Bậc ấy là $1\times2\times k\theta_\mathrm{r}$. Cho một mol, nó bằng
$$ 2R\theta_\mathrm{r} = 2\times\qty{8.3145}{J/(K mol)}\times\qty{85.35}{K} = \qty{1419}{J/mol}. $$
Trong ngôn ngữ của ánh sáng, đó là 118,6 cm⁻¹.

*Nhìn lại.* Bài báo năm 1948 ghi 339 cal/mol cho bậc này, và nếu một calo là 4,184 J thì đó là 1418 J/mol. Ở 20 K, bậc này đáng giá 8,5 lần $kT$. Chẳng lạ gì khi gần như mọi phân tử, nếu có đường đi, đều xuống dưới bậc ấy.
:::

::: figure fig:oph-step {fig=p6-06-one-step-down width=1}
Một bậc từ ortho xuống para, theo đơn vị của bốn nghề: cho một phân tử và cho một mol.
:::

::: example ex:oph-heat-of-change (Nhiệt của cả sự chuyển)
Hydrogen lạnh mới làm có ba phần tư là ortho. Nếu tất cả đều bước xuống, một mol hydrogen toả ra
$$ \tfrac34\times\qty{1419}{J/mol} = \qty{1064}{J/mol}. $$

*Nhìn lại.* Thế có nhiều không? Muốn đun sôi hết một mol chất lỏng cần 903 J [@woolley1948]. *Hydrogen có thể toả ra nhiều nhiệt hơn lượng nó cần để tự sôi cạn.*
:::

::: figure fig:oph-boiling {fig=p6-06-heat-against-boiling width=1}
Trái: nhiệt mà một mol hydrogen lỏng mới làm toả ra khi toàn bộ ortho đã thành para. Phải: nhiệt cần để biến một mol chất lỏng thành khí.
:::

Ở những nhiệt độ nào thì điều này đáng kể? @fig:oph-heat-free so hydrogen thường với hydrogen đã nghỉ lâu ở cùng nhiệt độ. Ở 100 K, sự chuyển toả ra 178 J cho mỗi mol, còn ở 200 K chỉ 4 J. Ở nhiệt độ phòng thì chẳng có gì để chuyển.

::: figure fig:oph-heat-free {fig=p6-06-heat-of-the-change width=1}
Nhiệt mà một mol hydrogen thường toả ra khi được để yên ở nhiệt độ $T$. Đường gạch là nhiệt hoá hơi ở 20,4 K.
:::

## Cái bình ở trang đầu {#sec:oph-bottle}

Bây giờ câu đố của @fig:oph-opening chỉ còn là một phép tính nhỏ. Ta cần tốc độ. Bài báo năm 1948 có nó. Trong chất lỏng, một phân tử ortho chỉ thành para khi gặp một phân tử *ortho* khác, vì chỉ ortho mới có nam châm để quấy nhiễu láng giềng. Vậy tốc độ tỉ lệ với bình phương của phần ortho $x$. Mỗi giờ, $x$ giảm 0,0114 $x^2$ [@woolley1948]. Đó là định luật tốc độ bậc hai của P4 (@law:fad-any-order):
$$ \frac1x = \frac1{\qty{0.75}{}} + \qty{0.0114}{}\,t, $$
với thời gian $t$ tính bằng giờ.

Sau 24 giờ, $1/x = 1{,}3333 + 0{,}2736$, nên $x = 0{,}622$. Phần ortho đã giảm 0,128. Sự chuyển đã toả ra $0{,}128\times1419 = 181$ J cho mỗi mol, và nhiệt này làm sôi một phần năm mol. (Phần chất lỏng đã bay đi thì không cần thêm nhiệt nữa. Vì thế câu trả lời chính xác nhỏ hơn một chút, 18 %. @exr:oph-one-percent đi tiếp từ đây.)

Sau mười ngày, $x$ là 0,246, và 55 % chất lỏng đã biến mất. Cuối cùng, khi tất cả đã là para, 69 % đã biến mất. Vách bình tốt đến đâu cũng không chống được thứ nhiệt sinh ra từ bên trong.

Người ta làm gì? Họ để sự chuyển xảy ra *trước khi* rót đầy bình, ở một chỗ mà nhiệt ấy không gây hại. Muốn thế, họ cần một cây cầu nối hai cái thang.

## Ai lật được một spin? {#sec:oph-why-slow}

Vì sao sự chuyển lại chậm như thế? Va chạm xô đẩy cả hai đầu của phân tử. Nó có thể làm phân tử bắt đầu quay hoặc ngừng quay. Nhưng muốn đi từ ortho sang para, một proton phải lật spin của mình, còn proton kia thì không. Va chạm không có gì để nắm lấy một spin (@fig:oph-slow). Muốn nắm được thì phải có từ tính, và phải nắm đầu này của phân tử chặt hơn đầu kia.

::: figure fig:oph-slow {fig=p6-06-why-so-slow width=1}
Va chạm giữa hai phân tử para. Chuyển động quay thay đổi, còn các spin vẫn như cũ.
:::

Một phân tử ortho khác ở gần là một nam châm yếu thuộc loại ấy. Đó là tốc độ trong chất lỏng. Nắm tốt hơn nhiều là một bề mặt có *electron không ghép đôi*. Nam châm của một electron mạnh gấp 658 lần nam châm của một proton [@codata2022]. Phân tử nằm sát đó chịu một từ trường mạnh ở đầu này và một từ trường yếu hơn ở đầu kia (@fig:oph-fast). Hai spin lệch nhịp nhau, và một triplet có thể thành singlet. Than củi và vài oxide của sắt làm được việc này [@wikipediaspinisomers2026]. Một bề mặt như thế là chất xúc tác thuộc loại đơn giản nhất. Không liên kết nào đứt, và chẳng có gì thay đổi ngoài một cái dấu.

::: figure fig:oph-fast {fig=p6-06-what-makes-it-fast width=1}
Phân tử hydrogen bên một bề mặt có electron không ghép đôi. Từ trường ở đầu gần mạnh hơn ở đầu xa. Vì thế hai spin không còn đi cùng nhau.
:::

::: check chk:oph-warm-storage
Hãy lật ngược vấn đề. Hydrogen para bay ra từ chất lỏng lạnh, rồi ấm lên từ từ khi đi qua một bề mặt như thế (@fig:oph-check-warm). Bây giờ sự chuyển đi theo chiều nào? Nó toả nhiệt hay thu nhiệt? Điều đó có thể dùng vào việc gì?
:::

::: figure fig:oph-check-warm {fig=p6-06-check-warm-storage width=1}
Hai dòng hydrogen para lạnh đang ấm lên. Dòng trên gặp một bề mặt có electron không ghép đôi, dòng dưới thì không.
:::
