---
title: Một lối khác
source: content/P4-chemical-kinetics/11-helpers/01-another-way.md
source_hash: 9adc4b8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con sông chảy chậm qua một cái cửa hẹp. Có người mở cái cửa thứ hai bên cạnh. Cái cửa thứ nhất sẽ thế nào? Không sao cả. Nó vẫn cho qua đúng lượng nước như trước. *Hai dòng cộng lại.*

Một chất giúp việc là cái cửa thứ hai. Nó không đụng đến lối cũ, và nó không đẩy ai. Nó ở đó, và một số phân tử đi qua nó. @fig:hel-more-hills có cả hai lối trên một trang.

::: figure fig:hel-more-hills {fig=p4-11-another-way-with-more-hills width=1}
Hai lối từ cùng một điểm đầu đến cùng một điểm cuối. Lối cũ có một ngọn đồi cao, và nó vẫn mở. Lối mới có ba ngọn đồi thấp với hai thung lũng, và trong mỗi thung lũng chất giúp việc đang giữ lấy một cái gì đó. Các độ cao là tự đặt ra.
:::

Hãy nhìn ngọn đồi cũ trong @fig:hel-more-hills. Nó không hề lún xuống. Người ta nói "chất xúc tác hạ thấp năng lượng hoạt hoá", rồi họ hình dung một ngọn đồi hạ xuống. Nhưng ngọn đồi thuộc về các phân tử và liên kết của chúng, mà những thứ ấy vẫn như cũ. Lối mới là một lối khác: *nhiều* giai đoạn hơn, nhiều đồi hơn, và ngọn nào cũng thấp. Nếu bạn lấy chất giúp việc ra thì lối mới biến mất và lối cũ vẫn còn đó.

Bạn cũng có thể xem cùng một điều ấy theo ba cách nhìn, trong cốc, trong một cái túi và trên đồ thị (@fig:hel-three-views). Chương này đi từ cách nhìn này sang cách nhìn kia suốt từ đầu đến cuối.

::: figure fig:hel-three-views {fig=p4-11-three-views-helper width=1}
Một chất giúp việc, ba cách nhìn. Bên trái là bọt. Ở giữa là một phân tử peroxide trong cái túi của một enzyme, vẽ phác và không theo tỉ lệ. Bên phải là lượng oxygen theo thời gian, khi có men và khi không có men.
:::

## Hai tốc độ, một tổng {#sec:hel-one-sum}

Cho A biến thành B trong nước, tự nó, với hằng số $k_0$. Ở đó còn có một chất giúp việc C. Lối mới cần một lần gặp của A với C, nên tốc độ của nó là $k_\mathrm{c}[\mathrm{C}][\mathrm{A}]$. Mỗi phân tử A đi theo lối này hoặc theo lối kia. Vậy các tốc độ cộng lại.

::: law law:hel-ways-add (Các lối cộng lại) {lean="none: một tổng các tốc độ của những giai đoạn không đụng đến nhau"}
Nếu A có thể phản ứng tự nó và phản ứng nhờ một chất giúp việc C, và hai lối không làm phiền nhau, thì
$$ r = k'[\mathrm{A}], \qquad k' = k_0 + k_\mathrm{c}[\mathrm{C}]. $$ {#eq:hel-ways-add}
Phần của phản ứng đi theo lối mới là
$$ w = \frac{k_\mathrm{c}[\mathrm{C}]}{k_0 + k_\mathrm{c}[\mathrm{C}]}. $$ {#eq:hel-share}
:::

@fig:hel-ways-add vẽ tổng ấy bằng nước: một cái bể, hai cái ống. Chất giúp việc trở về sau mỗi vòng, nên $[\mathrm{C}]$ giữ nguyên trong cả lần chạy. Vì thế $k'$ là một hằng số, và phản ứng có bậc một theo A, như thể không có ai giúp.

::: figure fig:hel-ways-add {fig=p4-11-ways-add width=1}
Một cái bể có hai ống. Ống mảnh lúc nào cũng mở. Ống thứ hai rộng ra theo lượng chất giúp việc. Lượng nước chảy ra trong một phút là tổng của cả hai.
:::

::: example ex:hel-share (Bao nhiêu chất giúp việc thì lối mới thắng?)
Một chất A tự đặt ra có $k_0 = \qty{1.0e-5}{s^{-1}}$, và một chất giúp việc tự đặt ra có $k_\mathrm{c} = \qty{0.050}{L/(mol.s)}$. Bạn cần bao nhiêu chất giúp việc để phần lớn A đi theo lối mới?

*Không có chất giúp việc,* chu kì bán huỷ là $\ln 2/(1{,}0 \times 10^{-5})$ = 69 000 s, tức là 19 giờ.

*Hai lối bằng nhau* khi $k_\mathrm{c}[\mathrm{C}] = k_0$, tức là ở $[\mathrm{C}] = 1{,}0 \times 10^{-5}/0{,}050 = \qty{2.0e-4}{mol/L}$. Bây giờ $k'$ lớn gấp đôi, và chu kì bán huỷ là 9,6 giờ.

*Với lượng gấp mười,* $\qty{2.0e-3}{mol/L}$, lối mới có phần $10/11$ = 0,91, và chu kì bán huỷ là 1,8 giờ.

*Với một phần trăm lượng ấy,* $\qty{2.0e-6}{mol/L}$, chỉ có 1 phần trăm đi theo lối mới. Bạn khó mà nhận ra.
:::

Vậy câu "chất xúc tác làm phản ứng nhanh" chỉ là một nửa câu. Còn tuỳ ở đó có bao nhiêu chất ấy, và lối cũ vốn nhanh đến đâu. @fig:hel-share-curve có phần của lối mới cho mọi lượng. Lượng $k_0/k_\mathrm{c}$ là điểm giữa của nó.

::: figure fig:hel-share-curve {fig=p4-11-share-of-the-new-way width=0.8}
Phần của lối mới theo lượng chất giúp việc, với các con số của @ex:hel-share. Trục đi theo luỹ thừa của mười. Khi lượng chất giúp việc thay đổi một trăm lần, phần ấy đi từ một phần mười đến hơn chín phần mười một chút.
:::

Hãy biến @eq:hel-ways-add thành một kế hoạch đo. Bạn làm vài lần chạy với những lượng chất giúp việc khác nhau, rồi vẽ $k'$ theo $[\mathrm{C}]$. Bạn được một đường thẳng. Độ dốc của nó là $k_\mathrm{c}$. Còn chỗ nó bắt đầu, nơi không có chất giúp việc nào, là $k_0$. *Bạn đọc được lối cũ chậm chạp mà không phải chờ nó.* Nếu chân của đường thẳng không ở số 0, nó nói rằng có một lối không cần chất giúp việc của bạn. Hoặc có một chất giúp việc mà bạn không biết: một chút kim loại, bụi, thành cốc.

Còn nếu cả hai lối đều có rào thì sao? Khi đó, lối có rào cao được lợi nhiều hơn từ nhiệt. @law:war-two-ways có độ dốc của một tổng như thế, và ở cuối chương có một bài về nó (@exr:hel-two-barriers).

## Điều không chất giúp việc nào thay đổi được {#sec:hel-the-end}

Bây giờ đến lời hứa ở trang đầu. Hãy lấy một phản ứng không đi đến cùng, $\ce{A <=> B}$. Nó dừng ở chỗ số phân tử đi về bằng số phân tử đi tới. Khi có một chất giúp việc thì nó dừng ở đâu?

::: law law:hel-same-equilibrium (Cùng một điểm cuối) {lean="none: một hệ quả của hai định luật đầu tiên của nhiệt động lực học, đã thử trong P2"}
Một chất giúp việc trước và sau phản ứng vẫn như nhau thì làm tốc độ chiều thuận và tốc độ chiều nghịch thay đổi cùng một số lần. Cân bằng ở nguyên chỗ cũ:
$$ \frac{k'_\mathrm{f}}{k'_\mathrm{b}} = \frac{k_\mathrm{f}}{k_\mathrm{b}} = K. $$ {#eq:hel-same-k}
:::

P2 có lí do đầy đủ (@der:cat-same-k). Đây là lí do ngắn, nói bằng những ngọn đồi. Ở cùng một nhiệt độ, cân bằng chỉ tuỳ vào điểm đầu và điểm cuối, không tuỳ vào gì ở giữa. Lối mới có cùng điểm đầu và cùng điểm cuối (@fig:hel-both-ways-back). Nếu nó ưu ái một chiều thì bạn có thể đi tới bằng lối có chất giúp việc và quay về bằng lối không có nó, hết vòng này đến vòng khác, và lấy ra năng lượng mà không mất gì.

::: figure fig:hel-both-ways-back {fig=p4-11-both-ways-back width=0.8}
Đi tới và quay về theo lối mới. Cả hai đoạn leo đều thấp hơn cùng một khoảng, và bậc thềm giữa A và B vẫn như cũ. Các độ cao là tự đặt ra.
:::

Vậy một chất giúp việc tốt cho chiều thuận thì lúc nào cũng tốt cho chiều nghịch. Điều này có ích. Ai tìm một chất xúc tác để *tạo ra* ammonia có thể thử các kim loại bằng phản ứng dễ đo hơn, trong đó ammonia *rời ra*. (Ta sẽ trở lại với sợi dây nóng ấy ở @sec:hel-tungsten.)

Nó cũng có một mặt nghiệt ngã. Chất giúp việc có thể đưa bạn đến điểm cuối sớm hơn, mà nó không dời được điểm cuối. Không enzyme nào, không kim loại nào và không thứ bột bí mật nào làm cho một hỗn hợp cho ra nhiều hơn cân bằng của nó. Trong @fig:hel-helper-meter, bạn thêm bao nhiêu tuỳ ý.

::: figure fig:hel-helper-meter {fig=p4-11-helper-meter width=1 interactive=helper-meter}
B theo thời gian trong phản ứng $\ce{A <=> B}$ với $K$ = 4, cho ba lượng chất giúp việc. Mọi đường cong đều đi đến 80 phần trăm. Trên trang web, bạn đổi lượng chất giúp việc, và nhìn thấy tốc độ, phần của lối mới và điểm cuối.
:::

::: check chk:another-way
1. A chạy với chất giúp việc của @ex:hel-share ở $\qty{4.0e-4}{mol/L}$. $k'$ bằng bao nhiêu, và bao nhiêu phần đi theo lối mới?
2. Bạn vẽ $k'$ theo lượng chất giúp việc và được một đường thẳng bắt đầu ở phía trên số 0. Chỗ bắt đầu ấy cho bạn biết gì?
3. Một thứ bột được bán với dòng chữ "cho thêm 20 phần trăm sản phẩm, và ra khỏi phản ứng vẫn nguyên vẹn". Khi không có nó, phản ứng đã ở cân bằng rồi. Bạn nói gì?
4. Chất giúp việc có thể thay đổi những dòng nào trong @fig:hel-check-helper?
:::

::: figure fig:hel-check-helper {fig=p4-11-check-helper width=1}
Dành cho câu hỏi 4 của phần tự kiểm tra. Sáu điều thuộc về một phản ứng.
:::
