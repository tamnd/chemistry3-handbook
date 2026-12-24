---
title: Đi theo tiếp tuyến
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/02-follow-the-tangent.md
source_hash: 24fea0c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đoán nồng độ oxonium là 3 mmol/L cho ethanoic acid của ta. Phép thử nói: thừa điện tích dương, thừa khá nhiều. Cách chia đôi chỉ ghi "quá cao" rồi đi vào chính giữa. Nhưng bạn còn có thể hỏi ở chỗ này hiệu của hai vế thay đổi *dốc* đến đâu. Nếu biết mình lệch bao nhiêu, và chỗ lệch ấy co lại nhanh chừng nào khi bạn đi, thì bạn nói được phải đi bao xa.

Đó là phép tính của người đi bộ. Thung lũng nằm thấp hơn tôi 200 mét, và con đường cứ mỗi kilômét xuống 100 mét. Vậy tôi đi hai kilômét. Tính thế là đúng nếu con đường giữ nguyên độ dốc. Nếu không, tôi sẽ đứng ở đâu đó gần thung lũng, và từ đấy tôi tính lại.

## Hình tam giác {#sec:num-triangle}

Muốn xem phương pháp có dùng được không, hãy lấy một phương trình mà bạn còn tìm được đáp số bằng cách khác. Trong ethanoic acid 0,10 mol/L gần như không có hydroxide. Bỏ nó đi, cân bằng điện tích trở thành phương trình bậc hai ở @sec:pro-by-hand. Viết $x$ cho oxonium tính bằng mmol/L, để khỏi phải mang theo các luỹ thừa của mười. Khi đó
$$ F(x) = x^2 + \qty{0.01738}{}\,x - \qty{1.738}{} $$ {#eq:num-quadratic}
phải bằng không. Độ dốc của nó là $F'(x) = 2x + 0{,}01738$. Dấu phẩy nhỏ ở trên là một cách viết khác của đạo hàm ở @sec:the-slope-at-a-point.

::: derivation der:num-newton (Một bước nhảy dọc theo tiếp tuyến) {lean="none: một dòng đại số từ độ dốc của tiếp tuyến"}
Bạn đứng ở $x_n$, nơi đường cong có độ cao $F(x_n)$. Hãy đặt tiếp tuyến ở đó. Cứ đi 1 đơn vị sang trái thì nó xuống $F'(x_n)$, nên nó về đến không sau quãng đường $F(x_n)/F'(x_n)$. Đó là giá trị đoán tiếp theo:
$$ x_{n+1} = x_n - \frac{F(x_n)}{F'(x_n)}. $$ {#eq:num-newton}
Dấu trừ lo phần hướng đi. Nếu độ cao âm, hoặc độ dốc âm, thì cũng quy tắc ấy đưa bạn sang phải.
:::

Đây là [phương pháp Newton]{.idx}. @fig:num-tangent-jump cho thấy hai bước nhảy.

::: figure fig:num-tangent-jump {fig=f1-13-tangent-jump width=1}
Hai tiếp tuyến cho ethanoic acid 0,10 mol/L, xuất phát từ 3 mmol/L. Mỗi tam giác có độ cao $F$ và độ dốc $F'$. Chân của tam giác thứ nhất là điểm xuất phát của tam giác thứ hai.
:::

::: example ex:num-tangent (Ba bước nhảy tính tay)
Xuất phát từ $x = 3$. Độ cao là $9 + 0{,}052 - 1{,}738 = 7{,}314$ và độ dốc là $6{,}017$. Quãng đường là $7{,}314/6{,}017 = 1{,}216$, và bạn đáp xuống ở $3 - 1{,}216 = 1{,}784$.

Giờ đến lượt bạn, với máy tính bỏ túi. Từ 1,784, hai chỗ đáp tiếp theo là 1,372 và 1,311. Thêm một bước nhảy nữa được 1,3097, và từ đó bốn chữ số thập phân này không đổi nữa. Vậy $h = 1{,}3097\times10^{-3}$ và pH là 2,88.

Công thức của phương trình bậc hai cũng nói thế: $\tfrac{1}{2}\left(-0{,}01738 + \sqrt{0{,}01738^2 + 4 \times 1{,}738}\right) = 1{,}3097$.
:::

## Số chữ số tăng gấp đôi {#sec:num-digits-double}

Hãy xếp sai số của bốn chỗ đáp thành một hàng: 0,47; 0,063; 0,0014; 0,000 000 8. Trông chẳng giống chia đôi. @fig:num-digits-double so sánh hai cách.

::: figure fig:num-digits-double {fig=f1-13-digits-double width=1}
Giá trị đoán sai bao nhiêu sau mỗi bước, tính bằng mmol/L. Bên trái là điều cách chia đôi hứa, từ khoảng từ 1 đến 4. Bên phải là điều các tiếp tuyến đã làm được, xuất phát từ 3. Độ dài của thanh là số chữ số đúng.
:::

Mỗi bước, cách chia đôi thêm vào thanh cùng một mẩu nhỏ. Hơn ba bước một chút mới được một chữ số. Tiếp tuyến thì làm thanh *dài gấp đôi*. Với phương trình của ta, bạn còn chứng minh được điều đó.

::: derivation der:num-double (Sai số bị bình phương) {lean="none: vài dòng đại số trên một phương trình bậc hai"}
Viết $r$ cho nghiệm, $e = x - r$ cho sai số của giá trị đoán $x$, và $K$ cho con số 0,01738 trong @eq:num-quadratic. Tại nghiệm, $r^2 + Kr = 1{,}738$. Vậy
$$ F(x) = x^2 + Kx - r^2 - Kr = (x - r)(x + r + K) = e\,(2x + K - e). $$
Ở bước cuối, $r$ được viết thành $x - e$. Chia cho độ dốc $2x + K$:
$$ \frac{F(x)}{F'(x)} = e - \frac{e^2}{2x + K}. $$
Bước nhảy lấy lượng này khỏi $x$. Chữ $e$ đầu tiên sẽ đưa bạn về đến nơi, và cái còn thừa là sai số mới:
$$ e_\mathrm{new} = \frac{e^2}{2x + K}. $$ {#eq:num-double}
:::

Hãy thử. Chỗ đáp thứ hai sai 0,063 tại $x = 1{,}372$. Bình phương là 0,0040, chia cho 2,76 được 0,0014. Đó đúng là sai số của chỗ đáp thứ ba.

Sai số một phần nghìn trở thành khoảng một phần triệu, rồi khoảng một phần triệu triệu. Ở gần nghiệm, mọi đường cong trơn tru và không nằm ngang đều cư xử như thế, vì một mẩu nhỏ của nó trông như một mẩu parabol. Công thức cũng chứa một lời cảnh báo. Bình phương của một sai số *lớn* còn lớn hơn nữa. Việc tăng gấp đôi chỉ bắt đầu khi bạn đã ở gần.

Vì thế một điểm xuất phát tốt rất đáng giá. Công thức gần đúng ở @sec:pro-short cho bạn một điểm như vậy mà chẳng tốn gì: $\sqrt{1{,}738} = 1{,}3183$. Từ đó một bước nhảy là đáp xuống 1,3097. Với nhiều acid, "công thức gần đúng cộng một tiếp tuyến" là tất cả những gì bạn sẽ cần.

## Một bước nhảy vào chỗ vô định {#sec:num-jump-to-nowhere}

Khi có cả hydroxide và nhân tất cả ra, cân bằng điện tích là một phương trình bậc ba, @eq:pro-cubic. Tính bằng mmol/L, nó là
$$ F(x) = x^3 + \qty{0.01738}{}\,x^2 - \qty{1.738}{}\,x - \qty{0.000}{}\,000\,000\,17. $$ {#eq:num-cubic}
Số cuối nhỏ đến mức lúc này bạn có thể quên nó đi. Độ dốc là $3x^2 + 0{,}03476\,x - 1{,}738$. Nghiệm ta muốn vẫn là 1,3097. Nhưng một phương trình bậc ba có thể có ba nghiệm, và @fig:num-tangent-fails cho thấy phương trình này có đủ ba.

::: figure fig:num-tangent-fails {fig=f1-13-tangent-fails width=1 interactive=tangent-start}
Đường cong bậc ba của ethanoic acid, với tiếp tuyến đầu tiên từ 0,5, từ 0,7 và từ 1,0 mmol/L. Hai điểm rỗng là hai nghiệm kia. Một nghiệm âm, và nghiệm còn lại nằm sát dưới không đến mức bạn không thấy được khe hở.
:::

::: example ex:num-bad-start (Ba điểm gần nhau, ba kết cục)
Xuất phát từ 0,5 mmol/L. Đó không phải là một giá trị đoán ngớ ngẩn, vì nó ứng với pH 3,3. Độ cao là $0{,}125 + 0{,}0043 - 0{,}869 = -0{,}740$ và độ dốc là $0{,}75 + 0{,}0174 - 1{,}738 = -0{,}971$. Quãng đường là $0{,}740/0{,}971 = 0{,}762$, và với hai dấu trừ thì bạn đi sang *trái*, đến $0{,}5 - 0{,}762 = -0{,}262$. Các chỗ đáp tiếp theo là 0,023 và $-0{,}000\,02$, rồi nó đứng yên ngay sát dưới không.

Xuất phát từ 0,7. Ở đó đường cong gần như nằm ngang, nên tiếp tuyến dài. Bạn đáp xuống $-2{,}85$, và các bước nhảy dừng ở $-1{,}327$.

Xuất phát từ 1,0. Bạn đáp xuống 1,56, rồi 1,36; 1,312 và 1,3097.
:::

Cả ba lần tính đều dừng lại. Lần nào con số cuối cũng thoả mãn @eq:num-cubic đến mọi chữ số của máy tính. Nhưng chỉ một trong ba là nồng độ. Một chương trình in ra $-1{,}327$ không tính sai gì cả. Nó đã giải phương trình, chỉ là không ai bảo nó rằng nồng độ không thể âm.

Cái gì quyết định? Hãy nhìn lại hình. Đường cong có điểm thấp nhất ở 0,755. Ở bên trái điểm ấy, đường cong đi xuống, nên tiếp tuyến từ đó dẫn ra xa nghiệm của ta. Sát điểm thấp nhất, tiếp tuyến gần như nằm ngang và có thể ném bạn đi bao xa cũng được. Ở bên phải điểm ấy, mọi chuyện đều ổn. Ở đó đường cong đi lên và uốn lên, mà tiếp tuyến của một đường cong như thế thì nằm phía dưới nó. Vậy mỗi lần bạn đều đáp đúng nghiệm hoặc bên phải nghiệm, rồi đi dần xuống nghiệm như người xuống cầu thang.

Từ đó có một quy tắc cho nồng độ: *hãy bắt đầu từ phía cao.* Với phương trình bậc ba này, hàng rào $c + \sqrt{K_\mathrm{w}}$ của @thm:num-one-root luôn là điểm xuất phát an toàn. Nó có thể chậm. Từ 100 mmol/L, mỗi bước nhảy đầu chỉ bớt đi một phần ba giá trị, và phải mười mấy bước mới đến gần. Nhưng nó không bị lạc.

## Lấy điều hay của cả hai {#sec:num-both}

Chia đôi thì chậm mà không bao giờ hỏng. Tiếp tuyến thì nhanh mà đôi khi nhảy qua cửa sổ. Không ai bắt bạn phải chọn. Hãy giữ một khoảng có nghiệm ở trong, và thử tiếp tuyến trước. Nó có đáp vào trong khoảng không? Có thì lấy điểm ấy. Không thì lấy chính giữa. Trường hợp nào cũng thử dấu, rồi bỏ phần không chứa nghiệm. @fig:num-both-together cho thấy một vòng.

::: figure fig:num-both-together {fig=f1-13-both-together width=1}
Một tiếp tuyến an toàn. Điều tệ nhất có thể xảy ra là một bước chia đôi.
:::

Các chương trình trong thư viện làm việc theo nguyên tắc này. Một chương trình mà nhiều nhà hoá học dùng, `brentq` trong thư viện SciPy của Python, đòi bạn đưa hai con số mà giữa chúng có sự đổi dấu, và không chịu bắt đầu nếu thiếu [@scipybrentq2026]. Giờ thì bạn biết vì sao nó hỏi. Nó cũng không cần công thức cho độ dốc. Nó lấy độ dốc từ những điểm đã thử, như bạn làm với cây thước.

## Carbon dioxide ở 50 bar {#sec:num-gas}

Phương pháp này không chỉ dành cho acid. Một mol carbon dioxide bị nén đến 50 bar ở 300 K. Nó chiếm thể tích bao nhiêu? Phương trình van der Waals, @eq:gas-van-der-waals, cho áp suất ứng với mỗi thể tích. Ở đây bạn có áp suất mà muốn biết thể tích, và đó là chiều khó. @fig:num-gas-jump chỉ đường đi.

::: figure fig:num-gas-jump {fig=f1-13-gas-jump width=1}
Áp suất của một mol carbon dioxide ở 300 K. Điểm xuất phát là thể tích theo định luật đơn giản. Tiếp tuyến thứ nhất đi hơi quá xa, và tiếp tuyến thứ hai quay lại.
:::

::: example ex:num-vdw (Thể tích của một khí thực)
Lấy $a = 3{,}66$ L² bar/mol² và $b = 0{,}0428$ L/mol, như trong @ex:gas-real, và $RT = 24{,}943$ L bar/mol. Định luật đơn giản nói $V = 24{,}943/50 = 0{,}4989$ L. Hãy lấy đó làm điểm xuất phát. Áp suất thực ở đó là
$$ \frac{\qty{24.943}{}}{\qty{0.4561}{}} - \frac{\qty{3.66}{}}{\qty{0.4989}{}^2} = \qty{54.69}{} - \qty{14.71}{} = \qty{39.98}{}\ \mathrm{bar}, $$
nên còn thiếu 10,02 bar. Độ dốc là
$$ -\frac{\qty{24.943}{}}{\qty{0.4561}{}^2} + \frac{2 \times \qty{3.66}{}}{\qty{0.4989}{}^3} = -\qty{119.9}{} + \qty{58.9}{} = -\qty{61.0}{}\ \mathrm{bar/L}. $$
Bạn phải nén mạnh hơn, và thể tích phải giảm $10{,}02/61{,}0 = 0{,}164$ L. Được 0,335 L. Làm lại phép tính ấy ở đó được 0,363 L, rồi lần sau được 0,3644 L, và nó đứng yên ở đấy.
:::

Khí thực chiếm 0,36 L, ít hơn con số của định luật đơn giản hơn một phần tư, vì các phân tử của nó kéo lẫn nhau. Ba bước nhảy là đủ, mà điểm xuất phát lại đến từ một định luật bạn biết là sai. Một định luật sai thường là giá trị đoán đầu tiên rất tốt.

Kèm theo là một lời dặn. Với acid, bạn có chứng minh rằng chỉ có một nghiệm. Với khí này thì không. Ở 300 K và 70 bar, cũng phương trình ấy có *ba* thể tích, vào khoảng 0,100; 0,146 và 0,153 L. Tiếp tuyến sẽ tìm ra một trong ba và chẳng nhắc gì đến hai số kia. Thể tích nào thuộc về chất khí và thể tích nào thuộc về chất lỏng là câu hỏi của tập P3. Có ba thể tích hay không là câu hỏi của bạn, trước khi bắt đầu.

::: check chk:follow-the-tangent
1. Dùng @eq:num-newton cho $F(x) = x^2 - 2$, xuất phát từ $x = 1{,}5$. Hãy nhảy hai bước và so với $\sqrt{2} = 1{,}414\,213\,6$.
2. Một giá trị đoán đúng đến ba chữ số. Sau một bước nhảy thì khoảng bao nhiêu chữ số đúng, và sau hai bước? Cách chia đôi cần thêm bao nhiêu lần đoán để được như thế?
3. Trong @fig:num-tangent-fails, tiếp tuyến đầu tiên đáp xuống đâu khi điểm xuất phát nằm đúng ở điểm thấp nhất?
4. Vì sao với carbon dioxide, thể tích theo định luật đơn giản là điểm xuất phát tốt hơn ở 5 bar so với ở 50 bar?
5. Một chương trình cho $-0{,}0013$ mol/L oxonium trong ethanoic acid 0,10 mol/L. Nó đã làm gì, và bạn thay đổi điều gì?
:::

Cả hai phương pháp đều tìm một con số. Phản ứng thì không đứng yên, và câu trả lời của nó là cả một đường cong. Ở @sec:a-rule-for-the-slope, bạn đã đi theo một đường cong như thế bằng thước, từng đoạn ngắn nối tiếp nhau. Ở đó tiếp tuyến cũng cho bạn biết đi đâu tiếp. Ta có làm được điều ấy bằng các con số không, và sẽ sai bao nhiêu?
