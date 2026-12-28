---
title: Cầu thang phân tử
source: content/P8-surface-and-colloid-chemistry/06-layers-on-layers/02-stairs-of-molecules.md
source_hash: eabc2d1b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã tìm ra chỗ gập, và đã thấy nó tròn. Định luật của Chương 5 không thể cho một đường cong như thế. Nó kết thúc ở một lớp đầy rồi dừng ở đó (@law:sts-langmuir). *Phải đổi câu nào trong định luật ấy để đường cong đi tiếp?*

## Phân tử cũng là một chỗ ngồi {#sec:bet-seat-too}

Hãy lấy lại bảng chỗ ngồi của Chương 5. Các chỗ đều như nhau, và một phân tử không chịu ảnh hưởng của láng giềng ở hai bên. Ta giữ cả hai điều ấy. Nhưng ta gạch bỏ câu "mỗi chỗ một phân tử". Bây giờ một phân tử đang ngồi cũng là chỗ ngồi cho phân tử kế tiếp. Trên phân tử ấy, một phân tử thứ ba có thể ngồi, và cứ thế. Đó là **hấp phụ đa lớp**.

::: figure fig:bet-stairs {fig=p8-06-stairs width=1}
Tám phân tử trên tám chỗ ngồi, vẽ hai lần. Hàng trên, mỗi chỗ có một phân tử. Hàng dưới, vài chỗ có một cái tháp nhỏ và vài chỗ không có gì. Lượng khí thì bằng nhau.
:::

Hãy nhìn hai hàng này một lúc. Một cái cân đặt dưới chất rắn không phân biệt được chúng. Cả hai giữ đúng lượng khí đủ phủ mỗi chỗ một lần. Vậy mà ở hàng dưới, ba trong tám chỗ còn trống. Vì thế ta cần một từ cho *lượng khí*, và từ ấy không được nói các phân tử ở đâu.

::: definition def:bet-monolayer-capacity (Dung lượng đơn lớp) {lean="none: một định nghĩa"}
**Dung lượng đơn lớp** $n_\mathrm{m}$ của một chất rắn là lượng khí sẽ phủ mỗi chỗ ngồi của nó bằng đúng một phân tử. Ta tính nó cho một gam chất rắn, bằng mmol/g.
:::

Chữ "sẽ" được đặt ở đó có chủ ý. Nói chung, không có áp suất nào mà ở đó mỗi chỗ có đúng một phân tử. Lớp thứ nhất chưa đầy thì lớp thứ hai đã bắt đầu.

Bây giờ ta đếm. Gọi $s_0$ là phần chỗ trống, $s_1$ là phần chỗ có một phân tử, $s_2$ là phần chỗ có hai phân tử, và cứ thế. Ở hàng dưới, $s_0 = 3/8$, $s_1 = 3/8$, $s_2 = 1/8$ và $s_3 = 1/8$. Mọi phần cộng lại bằng 1.

## Hai kiểu giữ {#sec:bet-two-holds}

Ở cân bằng, mỗi loại tháp phải được thêm bao nhiêu thì mất bấy nhiêu. Một phân tử đáp xuống chỗ trống biến một $s_0$ thành một $s_1$. Một phân tử rời chỗ như thế làm điều ngược lại. Khi hai việc này bằng nhau, $s_1$ là một số cố định nhân với $p\,s_0$, như trong Chương 5. Cũng vậy, $s_2$ là một số cố định nhân với $p\,s_1$ (@fig:bet-balance).

::: figure fig:bet-balance {fig=p8-06-balance-of-each-layer width=1}
Mỗi mũi tên sang phải có một mũi tên sang trái mạnh đúng như thế. Cặp đầu tiên có con số riêng, vì ở đó chất rắn giữ phân tử. Mọi cặp sau dùng chung một con số.
:::

Có bao nhiêu con số như thế? Nếu mỗi lớp có một số riêng, ta sẽ có một danh sách dài và không có định luật nào. Stephen Brunauer, Paul Emmett và Edward Teller rút ngắn nó bằng một giả thiết táo bạo. *Lớp thứ nhất ngồi trên chất rắn, còn mọi lớp sau ngồi trên đồng loại của mình.* Vậy lớp thứ nhất có hằng số $K_1$. Mọi lớp sau có chung một hằng số $K_\mathrm{L}$, và đó là hằng số của chất lỏng.

Hằng số của chất lỏng là bao nhiêu? Đây là một bước nhỏ rất đẹp. Hãy nghĩ đến chính chất lỏng, với hơi của nó ở phía trên. Ở áp suất hơi $p_0$, hai bên cân bằng: số phân tử đáp xuống chất lỏng bằng số rời khỏi nó. Vậy ở $p_0$ một lớp lớn đúng bằng lớp bên dưới nó, và điều đó nói rằng $K_\mathrm{L}\,p_0 = 1$. Ở một áp suất bất kì,

$$ K_\mathrm{L}\,p = \frac{p}{p_0} = x. $$ {#eq:bet-liquid-hold}

Áp suất tương đối $x$ không chỉ là một thang đo tiện lợi. *Nó là con số cho biết bao nhiêu phần của mỗi lớp đứng trên lớp bên dưới.* Ở $x = 0{,}5$, một nửa số phân tử của lớp thứ hai mang một phân tử ở lớp thứ ba. Ở $x = 1$, lớp nào cũng lớn bằng lớp trước, và không có điểm dừng: hơi biến thành chất lỏng.

Với lớp thứ nhất ta cần thêm một số nữa. Viết $K_1 = C\,K_\mathrm{L}$. Con số $C$ cho biết chất rắn giữ một phân tử tốt gấp mấy lần so với một phân tử giữ một phân tử. Khi đó

$$ s_1 = C\,x\,s_0, \qquad s_2 = x\,s_1, \qquad s_3 = x\,s_2, \qquad \dots $$ {#eq:bet-balances}

## Tổng của cả hàng {#sec:bet-sum-of-the-row}

Ta muốn biết lượng khí $n$. Cách nhanh là đếm phân tử theo từng tầng. Gọi $\theta_1$ là phần chỗ có *ít nhất một* phân tử. Tầng thứ hai bằng $x$ lần tầng ấy, vì mỗi bước trong @eq:bet-balances có thừa số $x$. Tầng thứ ba bằng $x^2$ lần (@fig:bet-wall).

::: figure fig:bet-wall {fig=p8-06-sum-of-the-row width=1}
Các tầng của những cái tháp, tầng nọ trên tầng kia, vẽ cho $x = 0{,}5$. Đặt chúng nối nhau thành một hàng thì hàng ấy có độ dài hữu hạn, dù số tầng là vô tận.
:::

::: derivation der:bet-equation (Phương trình BET) {lean="none: một cấp số nhân, lấy tổng với x giữa 0 và 1"}
*Mọi tầng.* Các tầng làm thành một cấp số nhân, và với $x < 1$ nó có tổng hữu hạn:
$$ \frac{n}{n_\mathrm{m}} = \theta_1\,(1 + x + x^2 + \dots) = \frac{\theta_1}{1-x}. $$ {#eq:bet-floors}

*Tầng thứ nhất.* Nó gồm mọi tháp có một, hai, ba phân tử hoặc nhiều hơn:
$$ \theta_1 = s_1 + s_2 + s_3 + \dots = C x s_0\,(1 + x + x^2 + \dots) = \frac{C x\,s_0}{1-x}. $$

*Các chỗ trống.* Chỗ nào không được phủ thì trống, $s_0 = 1 - \theta_1$. Thay vào rồi giải:
$$ s_0 = \frac{1-x}{1-x+Cx}, \qquad \theta_1 = \frac{C x}{1-x+Cx}. $$ {#eq:bet-empty}

*Ghép lại.* Đây là **đường đẳng nhiệt BET**, mang tên của ba người:
$$ n = \frac{n_\mathrm{m}\,C\,x}{(1-x)\,(1-x+Cx)}. $$ {#eq:bet-equation}
:::

Hãy đọc nó từ ngoài vào trong. Số hạng $1-x+Cx$ thuộc về tầng thứ nhất, và nó là định luật Langmuir trong chiếc áo mới. Chia cả tử và mẫu của $\theta_1$ cho $1-x$, bạn được $Cy/(1+Cy)$ với $y = x/(1-x)$. Thừa số kia, $1/(1-x)$, là tất cả những gì đứng bên trên. Vậy *BET là Langmuir nhân với các tháp.*

::: example ex:bet-towers (Ai đang ngồi trên silica?)
*Câu hỏi.* Với loại silica của mục trước, một phép khớp cho $n_\mathrm{m} = 2{,}22$ mmol/g và $C = 20{,}8$. (Mục sau cho thấy cách làm.) Phương trình dự đoán bao nhiêu khí ở $x = 0{,}20$, và khi ấy còn bao nhiêu chỗ trống?

*Kế hoạch.* Trước hết tính $\theta_1$ từ @eq:bet-empty, rồi tính tổng từ @eq:bet-floors.

*Tính.* $Cx = 4{,}16$, nên $\theta_1 = 4{,}16/(0{,}80 + 4{,}16) = 0{,}839$. Lượng khí là $n = 2{,}22 \times 0{,}839/0{,}80 = 2{,}33$ mmol/g.

*Kiểm tra.* Một điểm đo nằm ở $x = 0{,}198$ và có 2,32 mmol/g.

*Ý nghĩa.* Chất rắn giữ *nhiều hơn* một lớp đầy, bằng 1,05 lần $n_\mathrm{m}$. Vậy mà 16 phần trăm số chỗ của nó vẫn trống. Phần khí còn lại đứng ở tầng thứ hai trở lên.
:::

## *C* cho bạn biết điều gì {#sec:bet-what-c-tells}

Khi nào chất rắn giữ đúng lượng $n_\mathrm{m}$? Đặt $n = n_\mathrm{m}$ trong @eq:bet-floors. Khi đó $\theta_1 = 1-x$, nên phần chỗ trống là $s_0 = x$. Đưa điều này vào @eq:bet-empty rồi tìm $x$:

$$ x_\mathrm{m} = \frac{1}{1+\sqrt{C}}. $$ {#eq:bet-knee}

Đây là một kết quả đẹp. *Tại chỗ gập, đồng hồ đo áp suất tương đối cũng chỉ luôn phần chỗ trống.* Với $C = 100$, cả hai là 9 phần trăm. Với $C = 20{,}8$, cả hai là 18 phần trăm.

::: figure fig:bet-what-c {fig=p8-06-what-c-does interactive=what-c-does width=1}
Cùng một chất rắn với năm loại nền mạnh yếu khác nhau. Cả năm đường cong dùng cùng một $n_\mathrm{m}$. Chấm đánh dấu nơi chất rắn giữ đúng lượng của một lớp đầy. Tính từ @eq:bet-equation.
:::

Hãy xem các đường cong trong @fig:bet-what-c từ dưới lên. Với $C = 1$, chất rắn không tốt hơn một phân tử. Chất khí đáp xuống đâu cũng thế, và đường cong không có chỗ gập nào. Chỗ gập xuất hiện khi $C$ lớn hơn 2. Với $C = 500$, lớp thứ nhất gần như đầy ở 4 phần trăm áp suất hơi. Sau đó là một đoạn dài yên ả, rồi các tháp mới lớn lên. *Vậy $C$ lớn làm chỗ gập sắc, và một chỗ gập sắc là nơi tốt để đếm.*

Cái gì làm $C$ lớn? Một thung lũng sâu. Nếu lớp thứ nhất và chất lỏng chỉ khác nhau ở nhiệt của chúng, thì gần đúng ta có

$$ C \approx \mathrm{e}^{(q_1 - q_\mathrm{L})/(RT)}, $$ {#eq:bet-c-heat}

trong đó $q_1$ là nhiệt của lớp thứ nhất và $q_\mathrm{L}$ là nhiệt chất khí toả ra khi thành chất lỏng. Với nitơ, $q_\mathrm{L}$ là 5,58 kJ/mol ở nhiệt độ sôi của nó, 77,3 K [@rossini1952]. Với $C = 20{,}8$, độ chênh là $RT \ln C = 0{,}643 \times 3{,}03 = 1{,}95$ kJ/mol (@fig:bet-strong-floor). *Chỉ cần ít đến thế.* Trong cái lạnh 77 K, hai kJ/mol bằng ba lần $RT$, và cái nền thắng với tỉ số hai mươi.

::: figure fig:bet-strong-floor {fig=p8-06-strong-floor-weak-stairs width=1}
Một bậc mạnh, rồi nhiều bậc yếu bằng nhau. Giá trị thứ nhất lấy từ $C$ của một phép khớp và chỉ đúng gần đúng. Giá trị thứ hai là nhiệt đo được của nitơ [@rossini1952].
:::

Đây là cái giá của bề mặt trần, nhìn từ phía bên kia. Một chất rắn với những chỗ ngồi để trần sẽ trả ít hơn khi nó khoác một lớp phủ. Lớp thứ nhất có lợi nhất, nên nó đến trước.

Có một điều $C$ không làm được. Nó không thể âm, vì $C$ là thương của hai hằng số đều dương. Hãy giữ câu này lại. Trong @sec:bet-negative-c, một máy tính sẽ đưa cho bạn một $C$ âm với vẻ mặt thân thiện.

## Nơi cầu thang gãy {#sec:bet-stairs-break}

Phương trình có đúng không? Ta hãy hỏi silica. Ta khớp hai con số giữa $x = 0{,}05$ và $x = 0{,}30$ rồi vẽ đường cong đi hết chiều dài.

::: figure fig:bet-equation-and-silica {fig=p8-06-equation-and-silica width=1}
Nitơ trên silica ở 77 K, các điểm từ số liệu mở của pyGAPS [@pygaps2026]. Trong dải tô màu, đường cong và các điểm là một. Ở $x = 0{,}48$, phương trình đòi 4,1 mmol/g mà chất rắn giữ 3,7. Ở $x = 0{,}81$, nó đòi 11,5 mà chất rắn giữ 6,6.
:::

Đến 0,35 đường cong rất tốt. Sau đó phương trình dựng lên những cái tháp mà chất rắn thật không có. Hãy nghĩ xem ta đã bỏ đi điều gì. Trong bức tranh của ta, một cái tháp đơn độc có năm phân tử đứng đó và không cảm thấy gì ở hai bên. Trong một chất lỏng thật, một phân tử có láng giềng ở khắp xung quanh, và chúng giữ nó. Một cái tháp không có láng giềng thì đổ.

Ở đầu kia cũng có những sai lệch nhỏ. Dưới $x = 0{,}05$, các điểm nằm *phía trên* đường cong. Không phải mọi chỗ ngồi của một chất rắn thật đều như nhau, và những chỗ tốt nhất nhận phân tử trước (@sec:sts-strong-first).

Vậy phương trình có một khoảng giữa mà ở đó nó tốt, và hai đầu mà ở đó nó không tốt. Vì thế từ *cửa sổ* quan trọng đến vậy trong hai mục sau.

::: check chk:bet-stairs
1. Tám chỗ ngồi có những cái tháp gồm 2, 0, 0, 1, 4, 0, 1 và 0 phân tử. $n/n_\mathrm{m}$ bằng bao nhiêu? Có bao nhiêu chỗ trống?
2. Vì sao hằng số của lớp thứ hai lại bằng hằng số của lớp thứ bảy? Đó là điều quan sát được hay là một giả thiết?
3. Một chất khí có $C = 100$ trên một chất rắn và $C = 9$ trên một chất rắn khác. Ở $x$ nào thì mỗi chất rắn giữ một lớp đầy? Khi ấy còn bao nhiêu phần chỗ trống?
4. Ở $x = 0{,}5$, bạn bỏ đi mọi tháp trừ những tháp có ít nhất hai phân tử. Trong số chỗ đã có khách, còn lại bao nhiêu phần?
5. Một người bạn nói: "$C$ lớn, vậy chất rắn có diện tích lớn." Bạn trả lời thế nào?
:::
