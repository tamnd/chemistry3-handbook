---
title: Lời giải
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/solutions.md
source_hash: 1107283d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nei-count-the-breaks
1. Tất cả sẫm: sáu cặp bằng nhau, $-6$. Ba sẫm và ba nhạt nằm liền nhau: hai chỗ đứt, số cặp bằng nhau nhiều hơn $4 - 2 = 2$, nên $-2$. Xen kẽ: sáu chỗ đứt, $+6$.
2. Không. Mỗi chỗ đứt đổi màu một lần, và khi đi hết vòng bạn phải trở lại màu đầu tiên. Vậy con số ấy là số chẵn.
3. Chọn 2 trong 6 chỗ: 15. Ô đầu tiên có thể sẫm hoặc nhạt, nên có 30 cách.
:::

::: answer chk:nei-which-step
1. P nhạt giữa bốn láng giềng sẫm. Không láng giềng nào cùng màu, nên lật nó thì toả năng lượng: $-8$. Q có ba láng giềng cùng màu, nên 4. R có hai, nên 0. S có bốn, trong đó một láng giềng qua mép nối, nên 8.
2. Với Q và S. Q cần một mặt sáu, còn S cần hai. P và R lật mà không cần gieo.
:::

::: answer chk:nei-row-or-sheet
1. Đường cong cao nhất là tấm: mỗi ô có bốn láng giềng giữ nó. Đường ở giữa là vòng, với hai láng giềng. Đường nằm ngang ở dưới cùng là các ô tự do. Chúng không có cái giá nào, nên nhiệt độ không làm gì cả.
2. Tấm. Ở 1,5 nó nằm dưới bước chuyển, và một tấm lớn hơn giữ được điểm của mình. Một vòng dài hơn có thêm chỗ đứt, và điểm của nó giảm. Các ô tự do cũng lại gần số không hơn.
:::

::: answer chk:nei-bonus-or-price
1. Đường cong dốc nhất là vòng có lực hút, $b = 9$. Đường ở giữa có $b = 1$. Đường có hai bậc là vòng có lực đẩy, $b = 1/9$.
2. Hai chỗ đầy, và chúng nằm đối diện nhau qua vòng. Vậy không chỗ đầy nào có láng giềng đầy. Ở đó, gần ba phần tư số vòng có hai chỗ đầy. Muốn đặt phân tử tiếp theo vào, khí phải trả cho hai lực đẩy, và việc đó cần một áp suất cao hơn nhiều.
:::

::: answer chk:nei-which-power
1. Đường dốc hơn có độ dốc 1/2 và thuộc về láng giềng trung bình. Đường kia có 0,33 và thuộc về cái lưới trong không gian.
2. Với 1/2, nó nhỏ đi $\sqrt{100} = 10$ lần. Với 0,3265, nó nhỏ đi $100^{0{,}3265} = 4{,}5$ lần.
:::

::: answer chk:nei-thread
1. $10 - 4 + 1 = 7$ chỗ. Một đoạn 10 mắt xích có một chỗ, là cả sợi.
2. Sợi 60 mắt xích. Theo quy tắc một đoạn xoắn, nó có 46 %, còn sợi ngắn có 6 %.
3. Không. Nếu lúc bắt đầu không tốn gì, mỗi mắt xích tự quyết định cho mình, và tỉ lệ xoắn của nó là $s/(1+s)$, trong một sợi dài bao nhiêu cũng thế. Điều này giống như vòng có $b = 1$. Ở đây không được dùng quy tắc một đoạn xoắn, vì khi ấy các đoạn xoắn không còn hiếm nữa.
:::

## Những bước đầu tiên

::: solution exr:nei-ring-of-three
*(a)* Viết S cho sẫm và N cho nhạt. SSS và NNN có ba cặp bằng nhau: $-3$. Sáu cách còn lại có một ô khác với hai ô kia: một cặp bằng nhau và hai cặp khác nhau, $+1$.

*(b)* $Q = 2\,\mathrm{e}^{3} + 6\,\mathrm{e}^{-1} = 40{,}17 + 2{,}21 = 42{,}38$. Cả ba cùng màu với tỉ lệ $40{,}17/42{,}38 = 0{,}948$.

*(c)* $(2\cosh1)^3 + (2\sinh1)^3 = 29{,}39 + 12{,}98 = 42{,}38$. Với ba ô, số hạng thứ hai không nhỏ.

*(d)* Muốn xen kẽ thì số ô phải chẵn. Trong một vòng ba, ô thứ ba là láng giềng của ô thứ nhất, và một cặp buộc phải cùng màu. Vậy không thể có $+3$.
:::

::: solution exr:nei-energy-of-a-grid
*(a)* và *(b)* Có 32 cặp, và mỗi chỗ đứt đổi $-1$ thành $+1$. Vậy năng lượng là $-32 + 2\times$ số chỗ đứt. Một ô sẫm: 4 chỗ đứt, $-24$. Khối vuông: 8 chỗ đứt, $-16$. Các cột sẫm, sẫm, nhạt, nhạt: 2 chỗ đứt trong mỗi hàng, 8 cả thảy, $-16$. Các cột xen kẽ: 4 chỗ đứt trong mỗi hàng, 16 cả thảy, 0.

*(c)* Khối vuông có bốn cặp láng giềng cùng đầy. Một hàng đầy cũng có bốn, vì hai đầu của nó nối với nhau. Một hàng bốn bị bẻ góc, chẳng hạn theo hình chữ L, có ba.

*(d)* Bốn ô sẫm. Mỗi ô có hai láng giềng cùng màu và hai láng giềng khác màu. Một ô nhạt nằm cạnh khối chỉ có một láng giềng sẫm, nên lật nó tốn 4.
:::

::: solution exr:nei-other-dice
*(a)* $\mathrm{e}^{-4/(kT)} = 1/8$, nên $kT = 4/\ln8 = 1{,}924$, và cần hai mặt tám cho một cái giá 8, vì $\tfrac1{64} = \left(\tfrac18\right)^2$.

*(b)* Thường xuyên hơn. Cái lưới này lạnh hơn.

*(c)* $\mathrm{e}^{-4/2{,}269} = 0{,}172$, lớn hơn 1/6 một chút. Lật ô khi hai chữ số là từ 00 đến 16. Với một cái giá 8, bạn cần điều này hai lần. (Con số chính xác là $(\sqrt2-1)^2$. Vậy con xúc xắc thường chỉ hơi lạnh một chút so với bước chuyển.)
:::

::: solution exr:nei-half-full
*(a)* Ở $x = 1/b = 1/4$.

*(b)* Các số hạng là 1, $4\times\tfrac14 = 1$, $18\times\tfrac1{16} = 1{,}125$, $4\times16\times\tfrac1{64} = 1$ và $256\times\tfrac1{256} = 1$. Tổng của chúng là 5,125. Các tỉ lệ là 19,5; 19,5; 22; 19,5 và 19,5 %.

*(c)* Ở $x = 1$, các số hạng là 1, 4, 6, 4 và 1, và các tỉ lệ là 6; 25; 37,5; 25 và 6 %. Phần thưởng lấy bớt của phần giữa và đem cho hai đầu. Tính trung bình thì cả hai vòng đều đầy một nửa.

*(d)* $2{,}479\,\ln4 = 3{,}4$ kJ/mol.
:::

## Hai ý cùng một lúc

::: solution exr:nei-open-row
*(a)* Ô đầu tiên có 2 màu. Mỗi cặp trong $N-1$ cặp là bằng nhau, với thừa số $\mathrm{e}^{K}$, hoặc là chỗ đứt, với $\mathrm{e}^{-K}$. Các cặp không ràng buộc nhau, nên tổng là tích của $N-1$ dấu ngoặc giống nhau: $2(\mathrm{e}^{K}+\mathrm{e}^{-K})^{N-1}$.

*(b)* $2\times3{,}086^3 = 58{,}79$. Xếp theo số chỗ đứt: $2(\mathrm{e}^{3} + 3\mathrm{e}^{1} + 3\mathrm{e}^{-1} + \mathrm{e}^{-3})$ cũng bằng 58,79.

*(c)* Vòng có cùng 16 cách ấy và thêm một cặp. Trong phần lớn trường hợp, cặp này bằng nhau, và điều đó hạ năng lượng xuống.

*(d)* Không ai phải trở lại ô đầu tiên. Ô cuối được phép có màu kia.
:::

::: solution exr:nei-heat-of-the-ring
*(a)* Với $U = (-8\,\mathrm{e}^{4K} + 8\,\mathrm{e}^{-4K})/Q$, bạn được $-3{,}736$; $-3{,}602$ và $-3{,}450$.

*(b)* $(3{,}736 - 3{,}450)/0{,}2 = 1{,}43\,k$. (Độ dốc chính xác là 1,444.)

*(c)* Năng lượng đi về 0, vì cả 16 cách trở nên ngang nhau, và các cặp bằng nhau bù trừ với các cặp khác nhau. Khi năng lượng không đổi nữa thì nhiệt dung bằng không.

*(d)* Trong cả hai, mẫu lạnh không trả nổi bậc đầu tiên, còn mẫu nóng không còn gì để nhận thêm. Cái bướu của vòng thì vẫn như thế. Còn đỉnh của tấm thì cao hơn và hẹp hơn khi tấm lớn lên.
:::

::: solution exr:nei-chess
*(a)* Hai bàn cờ: mọi láng giềng đều khác màu nhau.

*(b)* Mỗi cặp có một ô nằm trên ô trắng và một ô nằm trên ô đen của bàn cờ. Đúng một trong hai ô bị lật, nên một cặp bằng nhau trở thành khác nhau, và ngược lại. Mỗi cách của lưới mới ứng với một cách của lưới cũ có cùng năng lượng, và không cách nào bị bỏ sót. Vậy hai tổng có cùng các số hạng.

*(c)* Cũng ở 2,269. Điểm trung bình không phải là tham số trật tự: một bàn cờ có số ô sẫm bằng số ô nhạt, và trung bình bằng không ngay khi trật tự tốt nhất. Hãy lấy điểm sau khi đã lật các ô trên nền trắng. Nó nói có bao nhiêu phần của một bàn cờ ở đó.

*(d)* Một cặp buộc phải cùng màu: $-1-1+1 = -1$. Sáu trong tám cách có năng lượng này. Vòng không làm vừa lòng cả ba cặp được. Mẹo ở câu (b) không dùng được ở đây, vì ba chỗ trong một vòng không chia được thành trắng và đen.
:::

::: solution exr:nei-average-other-grids
*(a)* Với $z$ láng giềng có điểm trung bình $m$, năng lượng là $\mp z\varepsilon_\mathrm{n}m$, nên $m = \tanh(z\varepsilon_\mathrm{n}m/(kT))$. Độ dốc lúc đầu bằng 1 ở $kT = z\varepsilon_\mathrm{n}$.

*(b)* Hàng: 2, còn sự thật là không có bước chuyển nào. Tấm: 4, còn vị trí chính xác là 2,269, tức là 0,57 của nó. Không gian: 6, và không có con số chính xác nào.

*(c)* Gần 0,8. Ước đoán này cao quá, và càng nhiều láng giềng thì càng tốt hơn: 0 với hai láng giềng, 0,57 với bốn. Với sáu, nó phải nằm giữa 0,57 và 1.

*(d)* Tốt. Trung bình trên một số láng giềng khổng lồ hầu như không chao, nên láng giềng nào đã lật cũng không quan trọng.
:::

::: solution exr:nei-two-kinds
*(a)* Một chỗ riêng lẻ có hai cách, trống với 1 và đầy với thừa số $f$ của nó. Vậy nó đầy với tỉ lệ $f/(1+f)$. Một nửa số chỗ có $f = x$, và một nửa có $f = 9x$.

*(b)* Ở $x = 1/3$: hai tỉ lệ là 1/4 và 3/4, và trung bình là 1/2.

*(c)* $4{,}66/0{,}0238 = 196$ lần, không phải 81. Bề mặt này đầy lên chậm hơn.

*(d)* Không. Hai loại khác nhau đầy lên lần lượt, nên một hỗn hợp chỉ làm đường cong trải rộng hơn. Một khoảng hẹp hơn đòi hỏi các chỗ giúp đỡ lẫn nhau.
:::

::: solution exr:nei-boiling-line
*(a)* Hãy lật mọi ô của chất lỏng. Bạn được một hơi có cùng năng lượng, nên lỗ trống của bên này là phân tử của bên kia. Hai tỉ lệ cộng lại bằng 1.

*(b)* Giảm 0,00149; 0,00146 và 0,00144 g/cm³ cho mỗi kelvin. Gần như là một đường thẳng.

*(c)* $0{,}4692 - 0{,}96\times0{,}00144 = 0{,}4678$, cao hơn dữ liệu 0,04 %. Người ta đã dùng đường thẳng này để tìm khối lượng riêng ở đỉnh.

*(d)* Trong một chất lỏng ấm, các phân tử dịch ra xa nhau một chút, ở khắp nơi chứ không chỉ ở các lỗ trống. Các chỗ trên lưới thì đứng yên. Hơn nữa, một phân tử trong hơi không phải là ảnh trong gương của một lỗ trống trong chất lỏng: một lỗ trống có thể có mọi cỡ.
:::

::: solution exr:nei-helix-forty
*(a)* $40 + 39 + \dots + 1 = 820$, và $q = 1 + 0{,}820$.

*(b)* $0{,}820/1{,}820 = 45$ %. Độ dài trung bình là 14 mắt xích, nên $0{,}45\times14/40 = 16$ % số mắt xích đang xoắn.

*(c)* Tổng phải lớn hơn 1: $n(n+1)/2 > 1000$, và điều đó đúng từ $n = 45$ trở đi.

*(d)* Không đoạn nào đi qua chỗ giữa được, nên sợi giống như hai sợi 19 và 20 mắt xích. Mỗi sợi có khoảng 6 % mắt xích xoắn. Một mắt xích ở giữa lấy đi hơn một nửa phần xoắn.
:::

::: solution exr:nei-is-this-a-test
*(a)* Không. Độ dốc đã được đặt vào, và nó đi ra. Hình vẽ chỉ chứng tỏ tác giả không vẽ sai.

*(b)* Đó là một phép thử yếu. Có thể phương trình cũng khớp tốt như thế với số mũ 0,35 hoặc 0,30. Phải khớp lại với những số mũ khác rồi so sánh. Và những điểm quan trọng là vài điểm ở gần đỉnh.

*(c)* "Không phải 1/2" là chắc. Qua cả bảng, hiệu ấy nhỏ đi 8 lần, còn một căn bậc hai cần 20 lần. Không lỗi nhỏ nào của một phương trình gây ra được điều đó. Các chữ số của 0,350 thì phụ thuộc vào dạng của phương trình.

*(d)* Ví dụ: đo cả hai khối lượng riêng ở mười nhiệt độ trong khoảng một phần mười độ dưới đỉnh, tìm đỉnh từ chính các điểm ấy, và khớp số mũ mà không đặt sẵn con số nào. Nếu ra 0,40 với độ không chắc chắn 0,01 thì 0,325 sai với chất lưu này.
:::

## Cho một buổi tối dài

::: hint exr:nei-one-half
Ở câu (b), có thể giản ước một $m$ ở cả hai vế. Bạn mất câu trả lời nào khi làm thế? Ở câu (c), chỉ giữ các số hạng có luỹ thừa thấp nhất của $d$.
:::

::: solution exr:nei-one-half
*(a)* $4\varepsilon_\mathrm{n}m/(kT) = kT_\mathrm{c}m/(kT) = m\,T_\mathrm{c}/T$.

*(b)* Với $r = T_\mathrm{c}/T$, phương trình là $m = rm - r^3m^3/3$. Một câu trả lời là $m = 0$. Với các câu trả lời khác, hãy chia cho $m$: $m^2 = 3(r-1)/r^3$.

*(c)* $r = 1/(1-d) \approx 1 + d$, nên $r - 1 \approx d$, và $r^3 \approx 1$. Còn lại $m^2 \approx 3d$. Với $T > T_\mathrm{c}$, vế phải âm, và chỉ còn $m = 0$.

*(d)* $\sqrt{0{,}03} = 0{,}1732$, cao quá 0,4 %. $\sqrt{0{,}3} = 0{,}548$, cao quá 4 %.
:::

::: hint exr:nei-partner
Với câu (b), hãy đặt hai giá trị của $u$ vào và dùng định nghĩa của $\cosh$ và $\sinh$. Với câu (c), trước hết hãy cộng trên điểm của *một* ô: một lần nó là $+1$ và một lần là $-1$.
:::

::: solution exr:nei-partner
*(a)* Khi không có đường nào, cả $2N$ cặp cùng màu: thừa số là $\mathrm{e}^{2NK}$. Mỗi chỗ đứt đổi $\mathrm{e}^{K}$ thành $\mathrm{e}^{-K}$, nên nó mang theo thừa số $\mathrm{e}^{-2K}$. Mỗi hình vẽ gồm các đường khép kín ứng với hai cách, vì có thể đổi hai màu cho nhau.

*(b)* Với $u = 1$: $\cosh K + \sinh K = \mathrm{e}^{K}$. Với $u = -1$: $\cosh K - \sinh K = \mathrm{e}^{-K}$.

*(c)* Một cặp được chọn mang theo điểm của hai ô của nó. Một ô có số vạch lẻ thì điểm của nó mang số mũ lẻ. Đó là $+1$ khi sẫm và $-1$ khi nhạt, và tổng của hai số bằng không. Với số vạch chẵn thì cả hai đều là $+1$, và tổng là 2. Vậy mỗi hình vẽ còn lại có thừa số $2^N$, và mỗi vạch trong hình có $\tanh K$.

*(d)* Các vạch của tổng ấm nối tâm các ô, còn các đường của tổng lạnh chạy dọc theo mép của chúng. Cả hai làm thành một mạng ô vuông, nên với một tấm lớn, các hình vẽ là như nhau. Với $\mathrm{e}^{-2K} = \sinh K/\cosh K$, bạn được
$$ 1 = \mathrm{e}^{2K}\,\frac{\mathrm{e}^{K}-\mathrm{e}^{-K}}{\mathrm{e}^{K}+\mathrm{e}^{-K}}, \quad\text{nên}\quad \mathrm{e}^{4K} - 2\,\mathrm{e}^{2K} - 1 = 0 \quad\text{và}\quad \mathrm{e}^{2K} = 1+\sqrt2. $$
Khi ấy $K = \tfrac12\ln(1+\sqrt2) = 0{,}4407$ và $kT_\mathrm{c} = 2{,}269\,\varepsilon_\mathrm{n}$. Chữ "giả sử" ở đây là: chỉ có một bước chuyển. Chứng minh đầy đủ cho thấy điều đó.
:::

::: hint exr:nei-alloy
Điều quan trọng không phải là A hay B, mà là nguyên tử có nằm ở *đúng* ô hay không. Với câu (c): khi ngẫu nhiên, 50 % nằm ở các góc, còn khi trật tự hoàn hảo là 100 %.
:::

::: solution exr:nei-alloy
*(a)* Mọi A ở các góc và mọi B ở các tâm, hoặc ngược lại.

*(b)* Hãy gọi một nguyên tử là "sẫm" khi nó là A trên ô trắng hoặc B trên ô đen, và là "nhạt" trong hai trường hợp kia. Hai láng giềng luôn nằm trên hai ô khác màu. Nếu cả hai sẫm hoặc cả hai nhạt, chúng là một A và một B, và cặp này rẻ. Nếu chúng khác nhau, chúng là hai nguyên tử của cùng một kim loại. Vậy đây là cái lưới có cái giá của @def:nei-grid-energy, chỉ khác là có tám láng giềng.

*(c)* Tỉ lệ nguyên tử A ở đúng chỗ đi từ 0,5 đến 1. Vậy hãy lấy $2\times0{,}8 - 1 = 0{,}6$.

*(d)* Ở $8\varepsilon_\mathrm{n}$. Con số này cao quá, như trong tấm, nhưng đỡ hơn, vì tám láng giềng thì nhiều hơn bốn [@deoliveira2025].

*(e)* Khi ấy các nguyên tử giống nhau tụ lại, và hợp kim tách thành một phần giàu A và một phần giàu B. Đó là bức tranh của chất lỏng và hơi, @fig:nei-liquid-vapour.
:::

::: hint exr:nei-island
Trọng số của mọi bờ có $L$ bước vào khoảng (số hình dạng) × (thừa số). Hãy viết nó thành một con số nâng lên luỹ thừa $L$. Khi nào nó lớn lên theo $L$?
:::

::: solution exr:nei-island
*(a)* Nhiều nhất ba lựa chọn cho mỗi bước, nên nhiều nhất là $3^L$.

*(b)* $3^L\,\mathrm{e}^{-2KL} = (3\,\mathrm{e}^{-2K})^L$. Nó giảm theo $L$ khi $3\,\mathrm{e}^{-2K} < 1$, và tăng khi số ấy lớn hơn 1.

*(c)* Ở $2K = \ln3$, nên $kT = 2/\ln3 = 1{,}82\,\varepsilon_\mathrm{n}$. Như thế là thấp hơn 2,269 khoảng 20 %. Chúng ta đã đếm quá nhiều hình dạng. Một cái bờ không được cắt chính nó, và phải trở lại chỗ bắt đầu. Vì vậy các bờ thật chỉ thắng thế ở một nhiệt độ cao hơn. Nhưng ước đoán này cho thấy điều chính: dưới 1,82, các bờ dài rất hiếm.

*(d)* Bờ của một đoạn trong một hàng là hai chỗ đứt, với thừa số $\mathrm{e}^{-4K}$, dù đoạn dài bao nhiêu. Đầu thứ hai có thể nằm ở bất cứ chỗ nào trong $N$ chỗ. Với một hàng dài, $N\,\mathrm{e}^{-4K}$ lớn hơn 1 ở mọi nhiệt độ trên không. Vậy bước chuyển nằm ở $T = 0$, hay nói thẳng ra là không có.
:::

::: hint exr:nei-oxygen
Với bốn chỗ đều chạm nhau, hãy đếm các cặp láng giềng cùng đầy: hai chỗ đầy làm thành một cặp, ba chỗ làm thành ba, và bốn chỗ làm thành sáu.
:::

::: solution exr:nei-oxygen
*(a)* Vòng: giữa 12 và 13, khoảng 12,6. Lực hút là $2{,}579\,\ln12{,}6 = 6{,}5$ kJ/mol. Tất cả chạm nhau: dưới 5 một chút, và $2{,}579\,\ln4{,}9 = 4{,}1$ kJ/mol.

*(b)* $q = 1 + 4x + 6b\,x^2 + 4b^3x^3 + b^6x^4$.

*(c)* Không. Trong mỗi mô hình, một con số được giải thích bằng một con số tự do. Bạn cần thêm, chẳng hạn tỉ lệ các phân tử mang một, hai và ba phân tử oxygen, hoặc hình dạng của cả đường cong.

*(d)* Khó có chuyện đó. Khoảng cách giữa các nguyên tử sắt ít nhất gấp hai mươi lần chiều dài một phân tử oxygen. B1 kể cái gì làm việc ấy: cả protein chuyển từ hình dạng này sang hình dạng khác, và cả bốn chỗ đều cảm thấy. Vậy "láng giềng" có thể có nghĩa là "nối với nhau qua cùng một protein". Phép đếm chỉ cần cái giá. Nó không nói cái giá được trả bằng cách nào.
:::
