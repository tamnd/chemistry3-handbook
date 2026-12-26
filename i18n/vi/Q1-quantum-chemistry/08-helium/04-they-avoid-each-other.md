---
title: Chúng tránh nhau
source: content/Q1-quantum-chemistry/08-helium/04-they-avoid-each-other.md
source_hash: 836cdfc9
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã vặn cái núm duy nhất có ở đó, và vẫn còn thiếu 1,52 eV. Chương 7 cho biết điều này có nghĩa gì. Họ hàm ấy quá nhỏ. Không kích thước nào của đám mây làm được. Vậy trong hàm còn thiếu ý tưởng nào?

## Điều mà một tích không nói được {#sec:hli-correlation}

Hãy nhìn lại $\Phi = \mathrm{e}^{-\zeta r_1}\mathrm{e}^{-\zeta r_2}$. Đó là một tích. Giả sử bạn tìm thấy electron 1 ở bên trái hạt nhân, cách 30 pm. Bạn sẽ tìm thấy electron 2 ở đâu? Hàm trả lời: ở bên trái cũng thường xuyên như ở bên phải. Nó chỉ cảm thấy đám mây trung bình của bạn cặp, chứ không cảm thấy bạn cặp.

Trong một nguyên tử thật, hai điện tích đẩy nhau vào mỗi lúc, và vì thế chúng giữ cho khỏi vướng đường nhau.

::: definition def:hli-correlation (Tương quan) {lean="none: một cái tên cho một phép so sánh"}
Hai electron *có tương quan* khi xác suất tìm thấy một electron ở một chỗ tuỳ thuộc vào chỗ tìm thấy electron kia trong cùng một lần nhìn. Một tích đơn của hai orbital cùng với một singlet của spin không có sự tuỳ thuộc ấy. Năng lượng mà tích tốt nhất thuộc loại này còn thiếu là năng lượng tương quan.
:::

Với helium, nó là bao nhiêu? Có một tích tốt hơn tích của ta, vì một đám mây có thể có dạng tốt hơn $\mathrm{e}^{-\zeta r}$. Dạng tốt nhất trong mọi dạng cho −2,8617 hartree (chúng tôi đã tính nó bằng nhiều hàm, và Chương 13 chỉ ra con đường). Lời giải đầy đủ có −2,9037. Vậy trong 1,52 eV của ta, khoảng 0,38 eV là do dạng còn kém của đám mây, và 1,14 eV là tương quan.

Đó là 1,4 phần trăm năng lượng của nguyên tử. Đừng vứt nó đi. Nó bằng một phần tư năng lượng của một liên kết mạnh, và liên kết được làm nên từ những hiệu số cỡ này.

Các electron có thể tránh nhau bằng hai cách (@fig:hli-in-and-out và @fig:hli-left-and-right). Khi một electron ở gần hạt nhân, electron kia có thể ở xa hơn: *trong và ngoài*. Hoặc cả hai ở xa như nhau và đứng ở hai phía khác nhau: *trái và phải*. Ta xét lần lượt từng cách.

## Trong và ngoài {#sec:hli-in-and-out}

Hãy cho hai electron hai kích thước khác nhau. Một electron nhận đám mây chặt có kích thước $a$, electron kia nhận đám mây lỏng có kích thước $b$. Nhưng electron nào nhận cái nào? Không ai phân biệt được hai electron (Chương 6), nên hàm phải nói cả hai cách:
$$ \Phi = \mathrm{e}^{-ar_1 - br_2} + \mathrm{e}^{-br_1 - ar_2} . $$ {#eq:hli-split}

::: figure fig:hli-in-and-out {fig=q1-08-in-and-out width=0.95}
Trong và ngoài. Một electron ở trong đám mây chặt và một electron ở trong đám mây lỏng, rồi cũng như thế với hai electron đổi chỗ. Hàm là tổng của cả hai. Các nhãn 1 và 2 chỉ để cho mắt ta.
:::

Đây không còn là một tích nữa. Nếu bạn tìm thấy một electron ở sát hạt nhân, thì số hạng thứ nhất là số hạng lớn, và nó nói rằng electron kia ở trong đám mây lỏng.

::: example ex:hli-split (Bước thứ ba)
Ba hoá đơn của hàm này vẫn tính tay được, với các tích phân của @sec:hli-cloud, nhưng chúng chiếm hết một trang. Chúng tôi chỉ cho kết quả. Với helium, cặp tốt nhất là $a = 2{,}183$ và $b = 1{,}189$, và
$$ E = -\qty{2.8757}{}\ E_\mathrm{h} = -\qty{78.25}{eV}. $$
Trong 1,52 eV, ta đã tìm được một nửa, và còn lại 0,75 eV.

Hai kích thước nằm xa nhau, một cái lớn hơn điện tích của hạt nhân và một cái ở gần 1. Hãy đọc chúng cẩn thận. Đây là một trạng thái của hai electron, chứ không phải một electron ở trong với một electron ở ngoài.
:::

Hãy tự tách cặp ấy trong @fig:hli-split-the-pair. Lúc đầu năng lượng giảm, dù bạn kéo về phía nào. Tách quá xa thì lại tốn thêm.

::: figure fig:hli-split-the-pair {fig=q1-08-split-the-pair width=0.97 interactive=split-the-pair}
Năng lượng theo độ tách $(a - b)/(a + b)$ của hai kích thước, bên trái cho helium và bên phải cho H⁻. Mỗi độ tách có kích thước trung bình tốt nhất của nó. Đường nét đứt ở bên phải là một nguyên tử hydrogen với electron thứ hai ở rất xa. Trên trang web, bạn kéo hai kích thước ra xa nhau. Tính ra.
:::

Với bất cứ hàm nào chỉ phụ thuộc vào hai khoảng cách $r_1$ và $r_2$, dù khéo đến đâu, helium dừng lại ở −2,8790 hartree. Đó là 0,67 eV ở trên đích. Trong và ngoài chưa được một nửa câu chuyện.

## Chính khoảng cách ấy {#sec:hli-distance}

Để có trái và phải, hàm phải biết góc, hoặc tốt hơn, biết khoảng cách giữa hai electron. Sao không đưa thẳng nó vào?

::: figure fig:hli-left-and-right {fig=q1-08-left-and-right width=0.95}
Trái và phải. Cả hai electron ở cách hạt nhân xa như nhau. Trong một tích, hai bức hình có khả năng như nhau. Trong nguyên tử, bức bên phải có khả năng gấp khoảng hai lần.
:::

::: definition def:hli-hylleraas (Một hàm biết khoảng cách) {lean="none: một họ hàm thử"}
Một hàm có dạng
$$ \Phi = \mathrm{e}^{-\zeta(r_1 + r_2)}\,(1 + b\,r_{12}) $$ {#eq:hli-hylleraas}
là một *hàm Hylleraas* có một số hạng. Con số $b$ cho biết hàm tăng nhanh đến mức nào khi hai electron rời xa nhau. Với nhiều số hạng hơn ở trong ngoặc, nó có thể đến gần lời giải bao nhiêu tuỳ bạn.
:::

::: example ex:hli-with-the-distance (Bước thứ tư)
*Hai cái núm: kích thước $\zeta$ và con số $b$.* Các giá trị tốt nhất cho helium là $\zeta = 1{,}850$ và $b = 0{,}366$, và
$$ E = -\qty{2.8911}{}\ E_\mathrm{h} = -\qty{78.67}{eV}. $$
Chỉ còn lại 0,33 eV. Electron thứ nhất tốn 24,25 eV, còn bảng nói 24,59 eV.

*$b$ có lớn không?* Hãy đặt cả hai electron cách hạt nhân 0,593 bohr, nơi đám mây của @ex:hli-second-step có đỉnh đồi. Nếu chúng đứng ở cùng một chỗ thì $r_{12} = 0$, và cái ngoặc bằng 1. Nếu chúng đứng ở hai phía đối diện thì $r_{12} = 1{,}19$, và cái ngoặc bằng 1,43. Xác suất đi theo bình phương. Vậy chỗ ngay cạnh electron thứ nhất có xác suất bằng 0,49 lần chỗ đối diện với nó.

*Hãy nhìn cả $\zeta$.* Nó đã tăng từ 1,69 lên 1,85. Các electron biết tránh nhau thì cả hai có thể ngồi gần hạt nhân hơn.
:::

Đây là vết lõm mà một electron tạo ra trong đám mây của electron kia (@fig:hli-dent-around-the-other). Đó là một vết lõm rộng và nông. Không ở đâu xác suất bằng 0, kể cả ở chỗ hai electron gặp nhau.

::: figure fig:hli-dent-around-the-other {fig=q1-08-dent-around-the-other width=0.9}
Electron thứ nhất đứng ở 0 độ, và electron thứ hai đi vòng quanh hạt nhân ở cùng khoảng cách. Đường nằm ngang: một tích. Đường cong: hàm của @ex:hli-with-the-distance. Tính ra.
:::

::: remark
**Sao không phải là một cái hố sâu đến 0?** Ở chỗ hai electron chạm nhau, lực đẩy $1/r_{12}$ của chúng không có giới hạn. Thế nhưng một hàm có xác suất bằng 0 ở đó sẽ phải uốn rất gắt, và việc ấy tốn chuyển động. Hàm chính xác chọn một chỗ thoả thuận. Ở điểm gặp nhau, nó có một độ cao hữu hạn và một *chỗ gãy*: bắt đầu từ đó, cứ mỗi bohr khoảng cách, hàm tăng thêm một phần bằng $\tfrac12$. Chỗ gãy này làm năng lượng chuyển động giảm nhanh đúng bằng lực đẩy tăng. Số $b = 0{,}366$ của ta là một sự dung hoà cho cả nguyên tử. Những hàm không có $r_{12}$ không bao giờ tạo được chỗ gãy, và vì thế chúng chỉ đến gần đích một cách chậm chạp. Việc này sẽ làm các máy tính của Q2 tốn nhiều thời gian.
:::

## Với một cây bút chì {#sec:hli-two-knobs}

Bài thực hành trên giấy của Chương 7 có thể chơi lại, bây giờ với hai con số để vặn. Các tích phân của @eq:hli-hylleraas đã được tính xong, và phần còn lại là số học. Hãy chọn một số $t$, tức là $b/\zeta$. Hãy tính
$$ \begin{aligned} N &= 1 + \tfrac{35}8t + 6t^2, \\ A &= 1 + \tfrac{25}8t + 4t^2, \\ B &= Z\left(2 + \tfrac{15}2t + 9t^2\right) - \left(\tfrac58 + 2t + \tfrac{35}{16}t^2\right). \end{aligned} $$ {#eq:hli-two-knobs}
Khi ấy năng lượng là $E = (A\zeta^2 - B\zeta)/N$, và với mỗi $t$, kích thước tốt nhất là $\zeta = B/2A$ với $E = -B^2/(4AN)$. Hãy tìm ba khoản ở trong đó: $A$ là chuyển động, còn $B$ có lực hút và lực đẩy.

Hãy bắt đầu với $t = 0$. Bạn được $N = A = 1$ và $B = 2Z - \tfrac58$, và đó là bước thứ hai. Bây giờ hãy lấy helium và $t = 0{,}2$. Khi ấy $N = 2{,}115$, $A = 1{,}785$ và $B = 6{,}6075$, vậy $\zeta = 1{,}851$ và $E = -2{,}8911$. Trong lớp, mỗi người lấy một $t$ khác. Ai được năng lượng thấp nhất? Không ai xuống được dưới −2,9037.

## Cái thang {#sec:hli-ladder}

@fig:hli-ladder-of-answers-2 cho thấy hai ý tưởng đầu đã đi được bao xa, và @fig:hli-ladder-complete có mọi bước, phóng to lên nhiều.

::: figure fig:hli-ladder-of-answers-2 {fig=q1-08-ladder-of-answers-2 width=0.9}
Ba đáp án đầu và giá trị đo được. Không có lực đẩy thì năng lượng thấp hơn đích rất xa. Từ đó trở đi, đáp án nào cũng quá cao, và đáp án sau tốt hơn đáp án trước.
:::

::: figure fig:hli-ladder-complete {fig=q1-08-ladder-complete width=0.97}
Các bước từ lực đẩy trung bình đến lời giải đầy đủ của @eq:hli-energy, tính bằng eV. Giá trị đo được nằm ở đường nét đứt. Tính ra, và giá trị đo được lấy từ bảng [@kramida2024].
:::

::: figure fig:hli-what-each-step-wins {fig=q1-08-what-each-step-wins width=1}
Mỗi bước một hàng: hàm biết điều gì, năng lượng, và còn thiếu gì. Mọi năng lượng là do chúng tôi tự tính.
:::

Một hàng trong @fig:hli-what-each-step-wins cần thêm một lời. Với số hạng thứ ba ở trong ngoặc, $c\,(r_1 - r_2)^2$, hàm biết cả hai cách tránh nhau, và còn lại 0,026 eV. Lời giải đầy đủ thậm chí nằm *dưới* giá trị đo được 0,009 eV. Đó không phải là lỗi của nguyên lí. @eq:hli-energy bỏ qua việc hạt nhân có chuyển động một chút, và nó không biết gì về thuyết tương đối. Với helium, đó là tất cả những gì ngăn cách nó với tự nhiên.

## Một ion đáng lẽ không tồn tại {#sec:hli-hydride}

Hãy cho một nguyên tử hydrogen electron thứ hai. Ion H⁻ có cùng công thức với helium, chỉ khác là $Z = 1$. Nó có giữ được với nhau không? Phép thử thì dễ nói: năng lượng của nó phải ở dưới −0,5 hartree. Đó là năng lượng của một nguyên tử hydrogen khi electron thứ hai ở rất xa.

::: example ex:hli-hydride (Bốn hàm cho H⁻)
*Một kích thước.* Theo @eq:hli-best, $\zeta = 1 - 0{,}3125 = 0{,}6875$ và $E = -0{,}4727$ hartree. Số này nằm *trên* −0,5, cao hơn 0,74 eV. Theo hàm này thì ion tan rã.

*Hai kích thước.* Cặp tốt nhất là $a = 1{,}039$ và $b = 0{,}283$, và $E = -0{,}5133$. Số này nằm dưới, thấp hơn 0,36 eV. Ion giữ được.

*Một kích thước và khoảng cách.* Với $t = 0{,}6$ trong @eq:hli-two-knobs, bạn được $E = -0{,}5088$. Nó cũng giữ được, nhờ 0,24 eV.

*Năm mươi số hạng.* $E = -0{,}5277$ hartree, và electron thứ hai được giữ với 0,755 eV. Giá trị đo được là 0,754 eV [@milosevic2016].
:::

::: figure fig:hli-hydride-on-the-edge {fig=q1-08-hydride-on-the-edge width=0.95}
Ion H⁻ với bốn hàm. Đường ở giữa là một nguyên tử hydrogen với một electron tự do. Chỉ cái gì nằm dưới đường ấy mới là một ion. Tính ra.
:::

Với helium, tương quan là một số hiệu chỉnh nhỏ. Với H⁻, nó quyết định có hay không. Lí do nằm ở các kích thước. Một proton không giữ nổi hai electron trong một đám mây chặt. Trong đám mây có một kích thước, lực hút cho mỗi electron 0,688 hartree. Một electron rời đi thì mang theo lực đẩy, 0,430 hartree, vậy lực đẩy ăn mất năm phần tám của lực hút. Ở helium, nó ăn chưa đến một phần ba. Phần còn lại cho H⁻, 0,258 hartree, chỉ vừa đủ trả cho chuyển động của electron ấy, 0,236. Nhưng proton có thể giữ chặt một electron, gần như trong nguyên tử hydrogen (1,039), và giữ electron kia lỏng lẻo ở xa bên ngoài (0,283). Electron lỏng ở ngoài ấy, và nó thấy một nguyên tử trung hoà. Vậy cái gì giữ nó? Hai điều. Đám mây của nó vươn vào trong đám mây bên trong, và ở đó nó cảm thấy lực hút của proton. Với hàm có hai kích thước, thế là đủ. Và nguyên tử nghiêng đi một chút khi có một điện tích ở gần, nên đám mây bên trong nhường chỗ ở phía có electron bên ngoài. Chương 9 tính xem một nguyên tử mềm đến mức nào.

Ion này có một trạng thái liên kết và không có trạng thái nào khác [@milosevic2016]. Chỉ cần một cú đẩy, hoặc ánh sáng có năng lượng hơn 0,75 eV một chút, nó lại là một nguyên tử hydrogen.

::: check chk:hli-hydride
1. Trong @fig:hli-check-hydride, người ta đã thử bốn hàm từ A đến D cho một ion có hai electron. Những hàm nào nói rằng ion giữ được?
2. @eq:hli-split mô tả cách tránh nhau nào, và bỏ qua cách nào?
3. Một tích và một hàm có $r_{12}$ đều đã được chuẩn hoá. Với hàm nào thì nhìn electron 1 cho bạn biết điều gì đó về electron 2?
4. Một người bạn thêm số hạng thứ tư vào hàm của helium và được một năng lượng *cao hơn* trước, dù mọi con số đã được vặn đến giá trị tốt nhất. Bạn nói gì với bạn ấy?
:::

::: figure fig:hli-check-hydride {fig=q1-08-check-hydride width=0.9}
Cho câu 1 của phần tự kiểm tra. Năng lượng của bốn hàm, và đường của nguyên tử còn lại khi một electron đi mất. Các con số tự đặt ra.
:::
