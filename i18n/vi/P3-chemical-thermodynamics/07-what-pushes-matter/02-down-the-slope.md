---
title: Đi xuống dốc
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/02-down-the-slope.md
source_hash: e535d802
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở trường, ai cũng học một quy tắc về vật chất: nó đi từ nơi nhiều đến nơi ít. Một giọt mực lan ra trong cốc nước. Mùi cà phê toả khắp căn hộ. Quy tắc này đúng thường xuyên đến mức người ta tưởng nó là một định luật của tự nhiên.

Bây giờ hãy nhìn ra biển. Biển đầy muối, 35 g trong mỗi lít, còn không khí ở trên thì gần như không có. Nếu đi từ nơi nhiều đến nơi ít, muối phải bay lên không khí. Gió có thể hất những giọt nước biển lên, nhưng tự nó thì muối ở lại trong nước. Nó không bay hơi. Hoặc hãy nhìn bãi cỏ vào một buổi sáng trời trong. Một lít không khí lạnh chứa khoảng 0,01 g hơi nước, còn một lít sương chứa gần một kilôgam nước. Vậy mà nước đã đi *vào* giọt sương. Bên giàu lại giàu thêm.

Vậy "nhiều" và "ít" không phải là những từ đúng. @sec:pot-same-price-in-u đã gợi cho ta những từ có thể đúng.

## Hai căn phòng và một cánh cửa {#sec:pot-downhill}

::: derivation der:pot-downhill (Vật chất đi đến nơi có thế hoá học thấp hơn) {lean="none: vật lí, định luật thứ hai áp dụng cho một bước giữa hai phần"}
Hệ có hai phần, trái và phải, ở cùng nhiệt độ $T$ và cùng áp suất $p$. Hai phần ấy có thể là hai dung dịch, hoặc một chất lỏng và không khí, hoặc một tinh thể và chất nóng chảy của nó. Một cánh cửa nối chúng với nhau. Cửa cho chất B đi qua và không cho gì khác. Ranh giới bao quanh cả hai phần, và không có vật chất nào đi qua nó. Không có công nào từ bên ngoài, trừ việc không khí đẩy vào các thành bình.

Một lượng nhỏ $\mathrm{d}n$ của B đi từ trái sang phải. Phần bên trái mất nó và phần bên phải nhận nó:
$$ \mathrm{d}n_\mathrm{left} = -\mathrm{d}n, \qquad \mathrm{d}n_\mathrm{right} = +\mathrm{d}n. $$
Viết @eq:pot-dg cho từng phần. Nhiệt độ và áp suất không thay đổi, nên chỉ còn các số hạng có $\mu$. Năng lượng Gibbs của cả hệ là tổng của hai phần, và độ biến thiên của nó là
$$ \mathrm{d}G = \mu_\mathrm{left}\,(-\mathrm{d}n) + \mu_\mathrm{right}\,\mathrm{d}n = (\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n. $$ {#eq:pot-two-rooms}
Từ định luật thứ hai, Chương 6 đã dẫn ra rằng $G$ của một hệ kín ở $T$ và $p$ không đổi thì chỉ có thể giảm. Vậy với một bước tự xảy ra
$$ (\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n < 0. $$
Nếu B đi sang phải thì $\mathrm{d}n$ dương, và khi ấy $\mu_\mathrm{right}$ phải nhỏ hơn $\mu_\mathrm{left}$. Nếu B đi sang trái thì $\mathrm{d}n$ âm, và $\mu_\mathrm{left}$ phải là số nhỏ hơn. Khi hai số bằng nhau, không bước nào theo chiều nào làm $G$ giảm được. Hai phần cân bằng với nhau.
:::

::: experiment xp:pot-air-over-salt (Không khí ở trên nước muối)
Trong một chiếc hộp kín có nước tinh khiết, không khí nhận hơi nước cho đến độ ẩm 100 phần trăm. Nếu nước chứa nhiều muối ăn hết mức có thể, và còn dư một ít muối rắn, thì độ ẩm dừng ở 75,3 phần trăm tại 25 °C. Lewis Greenspan đã so sánh 21 công trình riêng rẽ với 1106 phép đo trên 28 dung dịch như vậy, từ khoảng 3 đến 98 phần trăm [@greenspan1977]. Nếu hộp có một chỗ hở nhỏ làm nước lọt vào hoặc thoát ra, dung dịch sẽ nhận nước hoặc nhả nước, và độ ẩm vẫn giữ nguyên. Vậy nước đi vào dung dịch khi không khí ẩm hơn giá trị này, và đi ra khi không khí khô hơn. Các phòng thí nghiệm kiểm tra dụng cụ của mình bằng những chiếc hộp như thế.
:::

Mỗi lít không khí ẩm chứa ít nước hơn mỗi lít dung dịch rất nhiều, vậy mà nước vẫn đi từ không khí vào dung dịch.

::: law law:pot-downhill (Vật chất đi về phía nào) {lean="none: một định luật của tự nhiên; phép dẫn bắt đầu từ định luật thứ hai" evidence=xp:pot-air-over-salt}
Ở nhiệt độ và áp suất không đổi và không có công từ bên ngoài, một chất đi từ nơi có thế hoá học của nó cao hơn đến nơi có thế hoá học của nó thấp hơn. Nó cứ đi như vậy cho đến khi thế hoá học bằng nhau ở mọi nơi mà nó đến được.
:::

Đây là quy tắc cho cặp thứ ba của @fig:pot-three-pushes. Hãy so nó với câu nói về nhiệt: nhiệt đi từ nơi có nhiệt độ cao hơn đến nơi có nhiệt độ thấp hơn, cho đến khi hai nhiệt độ bằng nhau. Hai câu có cùng một hình dạng, vì chúng có cùng một lí do.

Hãy xem lại những điều định luật này *không* nói. Nó không nói gì về thời gian. Ở nhiệt độ phòng, kim cương có $\mu$ cao hơn than chì, và nó vẫn là kim cương. Nó cũng không nói rằng cuối cùng chẳng còn gì chuyển động. Các phân tử vẫn đi qua theo cả hai chiều, chiều này bao nhiêu thì chiều kia bấy nhiêu. Và nó chỉ nói về từng chất một. Trong một hỗn hợp, mỗi chất có $\mu$ riêng và chiều đi riêng, và hai chất có thể đi ngược chiều nhau.

Mấy chữ "tự xảy ra" có nghĩa là "không có công từ bên ngoài". Một cái bơm có thể đẩy một chất lên dốc, và ở @sec:pot-ions có một cái bơm làm việc đó trong cơ thể bạn suốt ngày.

@fig:pot-downhill-to-equal cho thấy một trường hợp mà con cá nào cũng sống nhờ nó.

::: figure fig:pot-downhill-to-equal {fig=p3-07-downhill-to-equal width=1 interactive=downhill-to-equal}
Oxygen trong một lít không khí ở trên một lít nước gần như không có oxygen, ở 25 °C, tính từ các năng lượng Gibbs của bảng [@wagman1968]. Bên trái là các nồng độ. Bên phải là các thế hoá học, với một mũi tên chỉ chiều đi. Cuối cùng, các vạch ở bên phải ngang nhau, còn trong mỗi lít không khí vẫn có nhiều oxygen gấp 30 lần.
:::

Một lít không khí có 8,5 mmol oxygen. Một lít nước đã để lâu ngoài trời chứa 0,28 mmol, rồi nó không nhận thêm nữa. (Hình vẽ chỉ có một lít không khí đóng kín. Nó mất một ít oxygen vào nước, nên ở đó cả hai con số cuối cùng đều thấp hơn.) Theo quy tắc ở trường, oxygen phải tiếp tục đi cho đến khi hai bên có như nhau. Nó dừng lại sớm hơn nhiều. Ở cùng nồng độ, một mol oxygen trong nước có giá cao hơn trong không khí. Vì vậy nước phải chứa ít oxygen hơn thì hai cái giá mới bằng nhau.

## Bốn lần sai chiều {#sec:pot-four-times}

@fig:pot-much-to-little-fails gom lại bốn trường hợp mà vật chất đi từ nơi ít đến nơi nhiều, hoặc đứng yên dù trước mặt nó có một khoảng chênh lớn.

::: figure fig:pot-much-to-little-fails {fig=p3-07-much-to-little-fails width=1}
Ở mỗi hàng, quy tắc thứ nhất chỉ sai chiều. Thế hoá học chỉ đúng chiều ở cả bốn hàng.
:::

Hãy lấy mật ong để lâu, ở hàng thứ hai. Mỗi lít nước mật quanh tinh thể có ít đường hơn mỗi lít tinh thể, vậy mà đường vẫn rời nước mật để nhập vào tinh thể. Tinh thể lớn lên cho đến khi đường trong nước mật có cùng $\mu$ với đường trong tinh thể. Khi ấy các nồng độ vẫn khác nhau như trước, và không còn gì xảy ra nữa.

Vậy tại sao quy tắc ở trường lại dùng được? Vì với một chất trong một loại môi trường, $\mu$ tăng theo nồng độ. Đó chính là hình dạng của @fig:pot-price-of-one-more. Mực trong cốc có nước ở mọi phía, nên nhiều mực hơn nghĩa là giá cao hơn, và "từ nơi nhiều đến nơi ít" cũng là "từ $\mu$ cao đến $\mu$ thấp". Quy tắc ấy là con của định luật, và nó đúng chừng nào môi trường ở mọi nơi đều như nhau. Gặp một bức tường, một bề mặt hay một chất lỏng thứ hai thì nó hết đúng.

## Một giọt nước, một tinh thể, một vũng nước đóng băng {#sec:pot-three-doors}

Bây giờ hãy dùng định luật cho những thứ bạn nhìn thấy được.

*Một giọt nước trong không khí.* Hệ là một giọt nhỏ cùng với không khí xung quanh ở 25 °C, và ranh giới nằm tít ngoài xa trong không khí. Chất cần theo dõi là nước, và cánh cửa là bề mặt của giọt. $\mu$ của nước trong giọt là của nước tinh khiết, và đó là một con số cố định. $\mu$ của nước trong không khí phụ thuộc vào việc ở đó có bao nhiêu hơi. Trong không khí khô, nó thấp, và giọt nước nhỏ lại. Trong không khí đã đầy, với độ ẩm 100 phần trăm, nó bằng của giọt, và giọt giữ nguyên. (Với một giọt cực nhỏ thì điều này không còn đúng, như @exr:pot-curved-drop cho thấy.) Trên 100 phần trăm, nó cao hơn, và giọt lớn lên (@fig:pot-drop-in-the-air). Bạn đã gặp ba trường hợp này với chiếc khăn ướt ở tập P2 (@sec:far-towel). Ở đó, nó là một con số cho một phản ứng. Bây giờ, nó là một phép so sánh giữa hai nơi.

::: figure fig:pot-drop-in-the-air {fig=p3-07-drop-in-the-air width=1}
Một giọt nước trong không khí khô, trong không khí đã đầy và trong không khí có nhiều hơi hơn mức nó giữ được. Chỉ vẽ nước. Mũi tên chỉ chiều tổng cộng; từng phân tử thì lúc nào cũng đi qua theo cả hai chiều.
:::

*Một tinh thể đường trong tách trà.* Giá của một phân tử đường trong tinh thể là cố định, vì mọi tinh thể đều là đường tinh khiết. Trong trà, giá tăng theo từng thìa. Khi nó còn thấp hơn trong tinh thể thì đường tan. Khi hai giá bằng nhau thì trà đã bão hoà, và thìa tiếp theo nằm lại ở đáy (@fig:pot-sugar-dissolves). Vậy "bão hoà" nghĩa là $\mu$ trong tinh thể và trong dung dịch bằng nhau. Hãy để ý rằng kích thước của tinh thể không có mặt ở đây. Một kilôgam đường ở đáy không làm trà ngọt hơn so với một thìa.

::: figure fig:pot-sugar-dissolves {fig=p3-07-sugar-dissolves width=1}
Đường trong nước, ngay sau lúc đầu và ở lúc cuối. Bên trái, số phân tử rời tinh thể nhiều hơn số quay lại. Bên phải, bao nhiêu rời đi thì bấy nhiêu quay lại, và hai vạch ngang nhau.
:::

*Một vũng nước trong giá rét.* Ở −10 °C, $\mu$ của nước đá thấp hơn của nước lỏng 0,22 kJ/mol (@sec:pot-plain-sum). Vậy nước đi vào nước đá. Ở 0 °C hai giá trị bằng nhau, và nước đá với nước lỏng có thể nằm cạnh nhau. Trên 0 °C thì thứ tự đảo lại. Chương 9 vẽ các đường của nước đá, nước lỏng và hơi nước trên cả dải nhiệt độ rồi làm thành một tấm bản đồ.

::: example ex:pot-how-far-down (Được bao nhiêu)
Một vũng nước 1,0 L đóng băng ở −10 °C. Hệ là nước, và nhiệt đi qua ranh giới của nó ra không khí lạnh. Năng lượng Gibbs của nó giảm bao nhiêu?

Một lít nước là khoảng $\qty{1000}{g}/(\qty{18.015}{g/mol}) = \qty{55.5}{mol}$. Mỗi mol đi xuống 0,22 kJ:
$$ \Delta G = \qty{55.5}{mol} \times (\qty{-0.22}{kJ/mol}) = \qty{-12}{kJ}. $$
Ở đây chỉ cần nhân là đúng, dù cả một lít di chuyển, vì trên đường đi không cái giá nào thay đổi. Nước đá tinh khiết từ gam đầu đến gam cuối, và nước cũng vậy. Với đường trong trà thì phép nhân ấy sẽ sai, vì mỗi gam làm thay đổi giá của gam tiếp theo.
:::

::: check chk:down-the-slope
1. Ba vạch trong @fig:pot-check-direction là thế hoá học của nước ở ba nơi trong cùng một đám mây. Nước di chuyển giữa những nơi nào, và theo chiều nào? Trong ba nơi ấy, nơi nào có thể biến mất?
2. Muối nằm ở đáy một cốc nước muối, và mấy ngày liền dường như không có gì thay đổi. Bạn biết gì về $\mu$ của muối ở hai nơi? Có ion nào đang chuyển động không?
3. Một lít nước hồ có ít oxygen hơn một lít không khí. Có người nói: "Vậy là oxygen đang đi vào hồ." Đó có phải là một lí do tốt không? Bạn phải so sánh cái gì?
:::

::: figure fig:pot-check-direction {fig=p3-07-check-direction width=0.8}
Cho câu 1. Thế hoá học của nước trong một đám mây ở −5 °C: trong một giọt chưa đóng băng, trong không khí và trong một tinh thể tuyết.
:::
