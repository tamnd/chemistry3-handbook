---
title: Tấm bản đồ của hai pha
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/02-a-map-of-two-phases.md
source_hash: dde61680
translator: agent:vi-2026-12
reviewed_by: ""
---

Muốn tính một bậc, bạn cần biết chất lỏng và hơi đồng ý với nhau ở đâu. Với hai chất lỏng có phân tử giống nhau, bạn tìm ra điều đó từ hai con số trong bảng. Ta hãy làm với benzene và toluene. Ở đây hai chất này chỉ sôi trên giấy. Benzene dễ cháy, có thể gây ung thư, và về lâu dài nó làm tăng nguy cơ bệnh bạch cầu [@pubchem2026; @ncibenzene2024]. Không ai làm việc với nó ở nhà hay ở trường, và không ai đun sôi một chất lỏng cháy được trong bếp.

## Hai áp suất cộng lại {#sec:eqs-two-pressures}

Mỗi chất lỏng có áp suất hơi riêng, và nó tăng theo nhiệt độ. Ở 92,1 °C, benzene tinh khiết có 1,446 bar và toluene tinh khiết có 0,580 bar. Chúng tôi tính cả hai số từ các hằng số trong một bộ dữ liệu mở cho mọi người [@nistbenzene2026; @nisttoluene2026].

Hãy trộn chúng nửa này nửa kia. Các phân tử giống nhau, nên định luật Raoult là một mô hình tốt (@law:mix-raoult). Mỗi chất lỏng góp một nửa áp suất của nó: 0,723 bar và 0,290 bar. Tổng là 1,013 bar. Đó là áp suất của không khí ở ngang mực nước biển, và vì thế hỗn hợp sôi (@fig:eqs-two-pressures-add).

::: figure fig:eqs-two-pressures-add {fig=t2-08-two-pressures-add width=1}
Áp suất phía trên hỗn hợp benzene và toluene ở 92,1 °C, theo định luật Raoult. Hai đường mảnh cộng lại thành đường đậm. Ở nửa này nửa kia, tổng là 1,013 bar. Do tính ra.
:::

Bây giờ hãy nhìn *hơi*. Trong tổng cộng 1,013 bar, nó có 0,723 bar benzene. Vậy phần mol của benzene là $y = 0{,}723/1{,}013 = 0{,}714$. Chất lỏng thì có 0,500. Đó là toàn bộ bí mật của chưng cất: hơi giàu hơn chất lỏng, vì một trong hai chất hay rời đi hơn.

::: example ex:eqs-real-pair (Một nhiệt độ, một cặp)
Hỗn hợp có $x = 0{,}300$ sôi ở nhiệt độ nào dưới 1,013 bar, và hơi của nó thế nào?

Hãy đoán 98 °C. Khi ấy các áp suất là 1,704 bar và 0,698 bar, và $0{,}300\times1{,}704 + 0{,}700\times0{,}698 = 1{,}000$ bar. Như thế còn thiếu, vậy nhiệt độ phải cao hơn một chút. Ở 98,5 °C chúng là 1,728 bar và 0,709 bar, và tổng là 1,014 bar. Khớp rồi. Hơi có
$$ y = \frac{\qty{0.300}{}\times\qty{1.728}{bar}}{\qty{1.014}{bar}} = \qty{0.511}{} . $$

*Nhìn lại.* Hỗn hợp không sôi ở 80 °C như benzene, cũng không sôi ở 111 °C như toluene. Nó sôi ở giữa hai số ấy. Và trong lúc sôi, nhiệt độ của nó leo dần lên, vì nó mất benzene nhiều hơn mất toluene.
:::

## Thấu kính {#sec:eqs-lens}

Hãy làm như thế với mọi hỗn hợp, từ không có benzene đến benzene tinh khiết. Với mỗi nhiệt độ từ 80,1 đến 110,6 °C, bạn được hai điểm: chất lỏng và hơi của nó. Tất cả hợp lại thành một thấu kính (@fig:eqs-boiling-lens). Tập T1 đã vẽ một thấu kính như vậy với áp suất theo chiều đứng (@sec:fls-lens). Ở đây áp suất cố định và nhiệt độ vẽ theo chiều đứng, vì một cái tháp làm việc ở một áp suất.

::: figure fig:eqs-boiling-lens {fig=t2-08-boiling-lens width=1}
Benzene và toluene ở 1,013 bar. Dưới thấu kính tất cả là chất lỏng, trên nó tất cả là hơi. Ở giữa hai đường thì có cả hai, và một đoạn nằm ngang nối hai bên đồng ý với nhau. Tính từ áp suất hơi của hai chất lỏng tinh khiết.
:::

Hãy đọc nó từ trái sang phải dọc theo một đường nằm ngang. Ở 92,1 °C, đường ấy gặp chất lỏng ở 0,50 và gặp hơi ở 0,71. Không có gì ở giữa tồn tại được như một pha. Nếu bạn đun hỗn hợp 0,60 đến nhiệt độ này, nó tách thành hai thứ ấy.

## Từ thấu kính đến hình vuông {#sec:eqs-square}

Với một chuỗi các bậc, nhiệt độ không phải là điều ta hỏi. Ta hỏi: *nếu chất lỏng là thế này thì hơi của nó là gì?* Vậy hãy lấy từng đoạn nằm ngang của thấu kính và biến nó thành một điểm. Chất lỏng đi sang phải, hơi đi lên trên (@fig:eqs-lens-to-diagram).

::: figure fig:eqs-lens-to-diagram {fig=t2-08-lens-to-diagram width=1 interactive=eqs-lens-to-diagram}
Một đoạn nằm ngang trong thấu kính là một điểm trong hình vuông. Đầu trái của nó là $x$, đầu phải là $y$. Trên màn hình, bạn kéo thanh trượt của nhiệt độ, và điểm chạy dọc theo đường cong.
:::

Hình vuông ấy gọi là **giản đồ hơi-lỏng**. Hai trục của nó chạy từ 0 đến 1. Đường chéo là nơi mà hơi và chất lỏng giống hệt nhau. Đường cong nằm phía trên nó, và khoảng cách giữa hai đường là thứ mà một lần sôi có thể cho bạn. Ở cả hai đầu, khoảng cách ấy bằng 0: chất lỏng tinh khiết có hơi tinh khiết.

Hình vuông đã bỏ mất nhiệt độ. Đó là cố ý, và lúc nào bạn cũng lấy lại được nhiệt độ từ thấu kính.

## Một con số cho cả đường cong {#sec:eqs-one-number}

::: definition def:eqs-relative-volatility (Độ bay hơi tương đối) {lean="none: một định nghĩa"}
**Độ bay hơi tương đối** $\alpha$ của A so với B là phép so hai tỉ số, một ở trong hơi và một ở trong chất lỏng:
$$ \alpha = \frac{y/(1 - y)}{x/(1 - x)} . $$ {#eq:eqs-alpha}
Nó nói hơi giàu A gấp mấy lần chất lỏng, *tính theo tỉ số giữa A và B*.
:::

Nếu định luật Raoult đúng thì tỉ số trong hơi là $x\,p_\mathrm{A}^*$ chia cho $(1 - x)\,p_\mathrm{B}^*$. Các $x$ triệt tiêu, và $\alpha = p_\mathrm{A}^*/p_\mathrm{B}^*$. Vậy hai áp suất hơi cho ta con số. Ở 92,1 °C nó là 1,446/0,580 = 2,49. Sydney Young đã đo cặp này, và năm 1903 ông cho hệ số 2,5 [@young1903, p. 150].

Hãy giải @eq:eqs-alpha theo $y$, và bạn có đường cong:
$$ y = \frac{\alpha\,x}{1 + (\alpha - 1)\,x} . $$ {#eq:eqs-curve}

Một con số, và cả đường cong hiện ra (@fig:eqs-fan-of-alpha). Với $\alpha = 1$ nó là đường chéo, và đun sôi chẳng làm được gì. Với $\alpha = 1{,}05$, bạn khó nhìn ra là nó đã rời đường chéo. Với $\alpha = 10$, một lần sôi của hỗn hợp nửa này nửa kia cho 91 phần trăm.

::: figure fig:eqs-fan-of-alpha {fig=t2-08-fan-of-alpha width=1}
Năm cặp chất lỏng, mỗi cặp chỉ là một con số. $\alpha$ càng lớn thì đường cong càng xa đường chéo. Tính từ @eq:eqs-curve.
:::

*$\alpha$ có phải là hằng số không?* Chỉ gần như thế. Hai áp suất hơi không tăng cùng một nhịp. Với benzene và toluene, tỉ số là 2,60 ở 80 °C và 2,35 ở 111 °C. Với cặp này, chúng tôi lấy 2,5 ở mọi chỗ, và đó là một *mô hình* đúng đến sáu phần trăm. Với những cặp khác thì nó chẳng dùng được. @fig:eqs-alpha-of-real-pairs có hai cặp đã được đo vào năm 1900 [@zawidzki1900]. Với hai chất lỏng gần như sinh đôi, $\alpha$ ở quanh 1,3. Với carbon disulfide và acetone, nó giảm từ 5 xuống dưới 1. Ở chỗ nó bằng 1, hơi và chất lỏng giống nhau, và đun sôi không làm được gì thêm (@sec:mix-azeotrope).

::: figure fig:eqs-alpha-of-real-pairs {fig=t2-08-alpha-of-real-pairs width=1}
Độ bay hơi tương đối của ba cặp. Benzene và toluene ở 1,013 bar là tính từ áp suất của chất tinh khiết. Hai cặp kia lấy từ các bảng của Zawidzki, đo ở một nhiệt độ. Mỗi hàng của bảng cho một điểm, trừ năm phần trăm cuối ở mỗi đầu.
:::

::: figure fig:eqs-check-read-the-map {fig=t2-08-check-read-the-map width=1}
Cho các câu hỏi. Một đường cong với $\alpha = 4$ và ba điểm.
:::

::: check chk:a-map-of-two-phases
1. Mỗi điểm trong @fig:eqs-check-read-the-map là một chất lỏng và một hơi đang chạm nhau. Cặp nào có thể là cặp đi ra khỏi một bậc? Trong hai cặp kia, ở cặp nào thì A đi từ chất lỏng sang hơi?
2. Đọc $y$ ứng với $x = 0{,}2$ trên đường cong, rồi kiểm tra bằng @eq:eqs-curve.
3. Một cặp có $\alpha = 2{,}5$. Trong chất lỏng cứ một phân tử A thì có chín phân tử B. Tỉ số trong hơi là bao nhiêu?
4. Hơi của một chất lỏng *tinh khiết* nằm ở đâu trong hình vuông? Ở đó, đun sôi thêm một lần làm được gì cho bạn?
:::
