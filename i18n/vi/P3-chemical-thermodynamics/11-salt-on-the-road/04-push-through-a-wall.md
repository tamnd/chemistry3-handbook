---
title: Đẩy qua một bức vách
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/04-push-through-a-wall.md
source_hash: e1f85108
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên con đường, nước đá là chỗ mà muối không vào được. Bây giờ hãy bỏ nước đá đi và đặt vào đó một bức vách. Nước đi qua nó, còn đường thì không. Một bên là nước tinh khiết, bên kia là nước đường. Chuyện gì sẽ xảy ra?

## Bức vách mà đường không qua được {#sec:osm-wall}

Có những bức vách như thế. Màng của tế bào là một, và các nhà máy làm ra những tấm nhựa cũng làm được như vậy. Một bức vách cho dung môi đi qua và giữ chất tan lại thì gọi là [bán thấm]{.idx}. Nó đóng vai mà lúc trước nước đá đóng: chỉ có nước sang được bên kia.

@fig:osm-tube cho thấy phép thử. Một cái ống được uốn thành hình chữ U, và bức vách nằm ở đáy. Lúc đầu, hai mức nước cao bằng nhau. Sau vài giờ, bên có đường đứng cao hơn. Nước đã đi qua vách để *vào* nước đường. Việc dung môi đi qua một bức vách như thế gọi là [sự thẩm thấu]{.idx}.

::: figure fig:osm-tube {fig=p3-11-wall-with-holes width=0.95}
Nước ở bên trái, nước đường ở bên phải, và ở giữa là một bức vách chỉ cho nước đi qua. Hình trái: lúc đầu. Hình phải: lúc cuối.
:::

Bạn đã biết lí do. Theo @eq:osm-activity-of-water, nước ở bên có đường có $\mu$ thấp hơn. Nước đi từ nơi $\mu$ cao đến nơi $\mu$ thấp (@sec:pot-downhill). Đường cũng có một con dốc, và dốc ấy nghiêng về bên trái. Nhưng bức vách không cho đường đi qua.

Ở @fig:osm-box, bạn nhìn chuyện này từ gần hơn. Hãy nhìn bức vách. Nước đi qua theo *cả hai* chiều, suốt mọi lúc. Ở bên có đường, trong số các hạt va vào vách có ít phân tử nước hơn, nên ít phân tử quay về hơn. Phần chênh lệch là dòng nước mà bạn thấy trong ống.

::: figure fig:osm-box {fig=p3-11-osmosis-in-box-3d width=0.9 interactive=p3-osmosis-in-box}
Một cái hộp có bức vách ở giữa. Các phân tử nước đi qua khe, còn phân tử đường thì quá to. Trong hình động, hãy xoay cái hộp và đếm những gì đi qua. Kích thước không đúng tỉ lệ.
:::

*Khoan đã.* Đừng coi hình vẽ này là toàn bộ sự thật về các bức vách có thật. Trong một số vách, nước chảy qua những kênh hẹp. Trong những vách khác, nước hoà tan vào vách rồi lần qua đó. Kết cục của dòng nước không phụ thuộc vào điều này. Với kết cục, ta chỉ cần hai điều: nước qua được, và đường thì không. Các mức nước dời đi *nhanh* đến đâu thì có phụ thuộc vào bức vách, và nhiệt động lực học không nói được điều ấy.

## Vì sao nó dừng lại? {#sec:osm-stop}

Đường không rời được bên của nó. Vậy bên trái vẫn tinh khiết, còn bên phải thì không bao giờ. Dù bạn đợi bao lâu, hai nồng độ cũng không thể bằng nhau. Thế mà dòng nước trong ống vẫn có lúc hết. Còn cái gì khác đã thay đổi?

Mức nước bên phải đã dâng lên. Nước ở đó bây giờ chịu một áp suất cao hơn, mà áp suất thì nâng $\mu$ lên. Theo @eq:pot-dmu-dp, một mol được thêm $V_\mathrm{m}\,\Delta p$. Vậy đường kéo $\mu$ của nước xuống, còn áp suất đẩy nó lên lại. Khi hai phần lớn bằng nhau, nước có cùng một $\mu$ ở hai bên (@fig:osm-level). Chính sự cân bằng làm dòng nước hết, chứ không phải lượng bằng nhau.

::: figure fig:osm-level {fig=p3-11-why-the-level-rises width=1}
Thế hoá học của nước ở hai bên, lúc đầu và lúc cuối. Đường làm nó giảm, và áp suất của cột nước cao hơn đưa nó trở lại.
:::

Bạn cũng có thể ép ngay từ đầu. Hãy đặt một pit-tông lên bên có đường và đẩy vừa đủ mạnh để nước không đi đâu cả. Lực đẩy này có tên.

::: definition def:osm-osmotic-pressure (Áp suất thẩm thấu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Áp suất thẩm thấu** $\Pi$ của một dung dịch là áp suất thêm phải đặt lên dung dịch để có cân bằng. Khi cân bằng, dung môi trong dung dịch có cùng $\mu$ với dung môi tinh khiết ở cùng nhiệt độ.
:::

Hãy cẩn thận với cái tên. Một chai nước đường không ép lên thành chai bằng áp suất này. $\Pi$ không phải là một áp suất ở *trong* dung dịch. Nó là áp suất bạn sẽ phải thêm vào ở một bức vách mà phía sau có nước tinh khiết.

## Nó lớn bao nhiêu? {#sec:osm-how-large}

::: derivation der:osm-van-t-hoff (Áp suất thẩm thấu) {lean="none: sự cân bằng của hai thế hoá học, rồi hai phép gần đúng"}
*Ta tìm gì:* áp suất thêm $\Pi$ lên dung dịch để nước ở hai bên có cùng một $\mu$.

*Bước 1. Hai bên.* Bên trái là nước tinh khiết ở áp suất $p$, có $\mu_\mathrm{w}^*(p)$. Bên phải là dung dịch ở áp suất $p + \Pi$. Nước của nó có $\mu_\mathrm{w}^*(p + \Pi) + RT\ln a_\mathrm{w}$.

*Bước 2. Cân bằng.* Khi cân bằng, hai bên bằng nhau:
$$ \mu_\mathrm{w}^*(p) = \mu_\mathrm{w}^*(p + \Pi) + RT\ln a_\mathrm{w}. $$

*Bước 3. Áp suất làm gì.* Từ $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ (@eq:pot-dmu-dp), với $V_\mathrm{m}$ không đổi vì nước hầu như không chịu co lại dưới áp suất:
$$ \mu_\mathrm{w}^*(p + \Pi) - \mu_\mathrm{w}^*(p) = V_\mathrm{m}\,\Pi. $$

*Bước 4. Đưa vào bước 2.*
$$ V_\mathrm{m}\,\Pi = -RT\ln a_\mathrm{w}. $$ {#eq:osm-pi-exact}

*Bước 5. Cho loãng đi.* Trong một dung dịch loãng, $-\ln a_\mathrm{w} \approx x \approx n_\mathrm{B}/n_\mathrm{w}$, trong đó $n_\mathrm{B}$ đếm tất cả các hạt hoà tan. Và $n_\mathrm{w} V_\mathrm{m}$ gần bằng thể tích $V$ của dung dịch. Vậy
$$ \Pi V = n_\mathrm{B} R T, \qquad \text{hay} \qquad \Pi = c\,R\,T, $$ {#eq:osm-van-t-hoff}
với $c = n_\mathrm{B}/V$.
:::

Bước 4 cần nước không co lại, và cho đến 100 bar thì điều này gần như không làm lệch gì. Bước 5 cần một dung dịch loãng. @fig:osm-pressure-mu vẽ bước 4: một đường thẳng đi lên và lấp được khoảng chênh mà đường đã tạo ra.

::: figure fig:osm-pressure-mu {fig=p3-11-pressure-raises-mu width=0.95}
Thế hoá học của nước trong nước đường theo áp suất thêm vào. Đường này lên 1,8 J/mol cho mỗi bar. Ở chỗ nó cao bằng nước tinh khiết, áp suất là $\Pi$.
:::

Hãy cho vào những con số nhỏ. Lấy 10 g đường trong 1 L nước ở 20 °C. Đó là 0,029 mol/L, và $\Pi = cRT = \qty{0.71}{bar}$. Một cột nước có áp suất ấy ở chân thì cao 7,3 m! Cái ống của @fig:osm-tube sẽ phải cao bằng một ngôi nhà. Một phần trăm đường làm điểm đông đặc hạ 0,05 K, và chẳng ai nhận ra. Còn ở một bức vách, nó làm được như thế. Trong bốn tính chất tập hợp, áp suất thẩm thấu là ảnh hưởng lớn nhất, hơn hẳn các tính chất kia, nên nó cân được cả những phân tử quá nặng đối với nước đá.

## Đường có phải là một chất khí? {#sec:osm-like-a-gas}

Hãy nhìn lại @eq:osm-van-t-hoff. Đó là định luật của chất khí, đúng từng chữ. Jacobus van 't Hoff nhận ra điều này vào những năm 1880. Ông lấy các áp suất mà nhà thực vật học Wilhelm Pfeffer đã đo năm 1877 với đường mía trong những bình đất sét nhỏ. Dung dịch 1 phần trăm cho 0,664 atm ở 6,8 °C và 0,716 atm ở 32 °C. Chừng ấy phân tử của một chất khí trong cùng thể tích sẽ có 0,665 và 0,725 atm [@vanthoff1887].

::: figure fig:osm-gas-rule {fig=p3-11-rule-that-looks-like-a-gas width=1}
Cùng một phương trình, hai lần. Cái gì giống, và cái gì không.
:::

Vậy đường trong nước có phải là một chất khí? @fig:osm-gas-rule đặt hai thứ cạnh nhau. Công thức giống nhau vì một lí do: cả hai đến từ $RT\ln$ của vật chất loãng. Trong chất khí, giữa hai lần va chạm, một phân tử không gặp gì cả. Trong nước, một phân tử đường bị nước va vào không ngừng. Và bức vách không cảm thấy áp suất nào như thế khi hai bên có cùng một dung dịch. Chúng giống nhau ở cách đếm, và sự giống nhau ấy hết khi dung dịch đặc lên.

## Chỗ quy tắc không còn đúng {#sec:osm-morse-test}

Đặc đến đâu là quá đặc? Harmon Northrop Morse và các cộng sự ở Baltimore đã đo áp suất thẩm thấu của đường mía trong nhiều năm. Bảng của họ năm 1914 có mười nồng độ, từ 0,1 đến 1,0 mol trong 1 kg nước, và mười hai nhiệt độ từ 0 đến 80 °C [@morse1914].

::: example ex:osm-morse (Một mol đường trong một kilôgam nước)
Morse đọc được 27,05 atm ở 25 °C. Các công thức của ta nói gì?

*Quy tắc cho dung dịch loãng.* Dung dịch có thể tích 1,207 L, nên $c = 0{,}829$ mol/L, và $cRT = \qty{20.3}{atm}$. Số này nhỏ hơn số đo được một phần tư.

*Phần mol.* Hãy lùi một bước về @eq:osm-pi-exact và lấy $a_\mathrm{w} = 1 - x$. Với $x = 1/(1 + 55{,}51) = 0{,}0177$:
$$ \Pi = -\frac{RT}{V_\mathrm{m}}\ln(1 - x) = \qty{1354}{atm} \times \qty{0.01786}{} = \qty{24.2}{atm}. $$
Tốt hơn, mà vẫn nhỏ hơn 11 phần trăm.

*Điểm đông đặc.* Cũng những người ấy đã làm đông một dung dịch như thế và thấy độ hạ 2,066 K. Nước đá cho biết hoạt độ, $\ln a_\mathrm{w} = -0{,}02003$ (@eq:osm-freezing-exact, với nhiệt nóng chảy ở nhiệt độ này). Khi đó
$$ \Pi = \qty{1354}{atm} \times \qty{0.02003}{} = \qty{27.1}{atm}. $$

*Điều này cho bạn biết gì?* Một cái nhiệt kế trong nước đá và một bình đất sét có áp kế là hai cỗ máy khác nhau. Chúng khớp nhau đến 0,3 phần trăm, nếu bạn bỏ hết các quy tắc cho dung dịch loãng và dùng $\mu$. (Chúng tôi đã dùng hoạt độ ở −2 °C cho 25 °C. Với đường, điều này thay đổi rất ít.)
:::

@fig:osm-morse có cả mười nồng độ ở 25 °C. Ở 0,1 mol/kg, quy tắc $cRT$ thấp hơn 9 phần trăm, ở 1 mol/kg là 25 phần trăm. Đường giữ nước, và trong một dung dịch đặc, phần nước còn tự do ít hơn. Trong @lab:osm-morse, bạn làm việc với cả bảng. Ở 80 °C nó còn có một điều bất ngờ.

::: figure fig:osm-morse {fig=p3-11-morse-points width=0.95}
Áp suất thẩm thấu của đường mía ở 25 °C. Chấm: số đo được [@morse1914]. Các đường là quy tắc cho dung dịch loãng, công thức với phần mol, và các áp suất tính từ điểm đông đặc.
:::

::: check chk:osm-which-way
@fig:osm-check-which-way có ba cái ống. Trong mỗi ống, một bức vách chỉ cho nước đi qua ngăn hai chất lỏng. Lúc đầu các mức bằng nhau.

1. Ở ống nào mức bên phải dâng lên, ở ống nào nó hạ xuống, và ở ống nào nó đứng yên?
2. Trong ống A, bên phải có một pit-tông. Ở 20 °C, bạn phải ép bằng áp suất bao nhiêu để không có gì chuyển động?
3. Đường trong ống B được thay bằng cùng *khối lượng* của một thứ đường có phân tử nhẹ bằng một nửa. Có gì thay đổi?
:::

::: figure fig:osm-check-which-way {fig=p3-11-check-which-way width=1}
Dùng cho @chk:osm-which-way. Các nồng độ tính bằng mol trong một lít.
:::
