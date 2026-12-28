---
title: Bề mặt đông đến mức nào?
source: content/P8-surface-and-colloid-chemistry/04-one-layer-deep/04-how-crowded-is-the-surface.md
source_hash: 7dc59520
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy khuấy một xà phòng vào nước. Một số phân tử của nó ở lại bên trong, và một số lên bề mặt. Bạn cân được lượng đã cho vào. Bạn không thể gỡ lớp trên cùng ra để cân. Vậy mà vẫn tìm được số phân tử ở trên đó, và tất cả những gì cần có là một dãy sức căng.

## Một đám đông ở bề mặt {#sec:lyr-a-crowd-at-the-top}

::: figure fig:lyr-crowd-at-the-top {fig=p8-04-crowd-at-the-top width=0.95}
Một dung dịch loãng của một xà phòng, nhìn từ bên cạnh. Bên trong, các phân tử bơi xa nhau. Ở bề mặt, chúng đứng cạnh nhau, đuôi ở trong không khí. Cả đám đông thì không đổi, nhưng từng phân tử của nó đổi chỗ với những phân tử bên trong. Vẽ tay.
:::

Bên trong nước, một cái đuôi phải tốn một cái giá. Nước quanh nó phải bỏ bớt một phần tự do (@def:wat-hydrophobic-effect). Ở bề mặt, cái đuôi đã ra khỏi nước, và khoản này không còn nữa. Vì thế một phân tử xà phòng tình cờ lên đến bề mặt không vội rời đi. Bề mặt đầy dần. Nó đầy cho đến khi một phân tử mới thấy bên trong và bên trên tốt như nhau. Khi ấy thế hoá học ở hai nơi bằng nhau.

::: definition def:lyr-surface-excess (Lượng dư bề mặt) {lean="none: định nghĩa một đại lượng đo được"}
Hãy cắt một cột dung dịch, từ bề mặt đi xuống. So sánh nó với một cột chứa cùng lượng nước ấy nhưng không có bề mặt. **Lượng dư bề mặt** $\Gamma$ của một chất tan là lượng mà cột thứ nhất có nhiều hơn cột thứ hai, chia cho diện tích mặt trên của nó. Đơn vị là mol/m². Nó có thể âm.
:::

::: figure fig:lyr-excess-counted {fig=p8-04-excess-counted width=0.95}
Hai cột có cùng lượng nước. Cột trái có mặt trên là bề mặt, còn cột phải được cắt ra từ bên trong. Bên trái có chín phân tử xà phòng, bên phải có ba. Lượng dư là sáu.
:::

Khi chất tan chỉ nằm trong một lớp đầy, $\Gamma$ chính là đám đông ấy, và diện tích cho mỗi phân tử là $a = 1/(\Gamma N_\mathrm{A})$. Nhưng định nghĩa này không cần có một lớp. Nó đếm, và nó không hỏi các phân tử đứng ra sao.

## Độ dốc cho biết con số {#sec:lyr-the-slope-tells}

Trong những năm 1870, Josiah Willard Gibbs nhận ra rằng lượng dư ẩn trong độ dốc của sức căng. Muốn thấy điều đó, bạn không cần bức tranh nào về phân tử. Bạn cần hai cách viết cùng một năng lượng.

::: theorem thm:lyr-gibbs (Phương trình Gibbs cho một bề mặt) {lean="none: nhiệt động lực học của một bề mặt ở nhiệt độ không đổi"}
Ở nhiệt độ không đổi, sức căng của một dung dịch loãng thay đổi theo nồng độ $c$ của chất tan như sau:
$$ \Gamma = -\frac{1}{mRT}\,\frac{\mathrm{d}\gamma}{\mathrm{d}\ln c}. $$ {#eq:lyr-gibbs}
Với một chất vẫn nguyên một mảnh, $m=1$. Với một muối tách thành hai ion, khi trong nước không có muối nào khác, $m=2$.
:::

::: proof
Cho bề mặt có diện tích $A$ và giữ lượng dư $n=\Gamma A$ của chất tan có thế hoá học $\mu$. Khi ấy bề mặt có năng lượng Gibbs $G = \gamma A + \mu n$: một cái giá cho diện tích và một cái giá cho các phân tử trên đó.

Bây giờ hãy tạo thêm một chút của chính bề mặt ấy, với cùng $\gamma$ và $\mu$. Việc này tốn $\mathrm{d}G = \gamma\,\mathrm{d}A + \mu\,\mathrm{d}n$. Nhưng quy tắc đạo hàm của một tích, áp dụng vào công thức đầu, cho trong trường hợp tổng quát
$$ \mathrm{d}G = \gamma\,\mathrm{d}A + A\,\mathrm{d}\gamma + \mu\,\mathrm{d}n + n\,\mathrm{d}\mu. $$
Cả hai đều đúng với mọi bước nhỏ. Vậy hai số hạng còn dư phải triệt tiêu nhau, $A\,\mathrm{d}\gamma + n\,\mathrm{d}\mu = 0$, và
$$ \mathrm{d}\gamma = -\Gamma\,\mathrm{d}\mu. $$ {#eq:lyr-gibbs-mu}
Trong một dung dịch loãng, $\mathrm{d}\mu = RT\,\mathrm{d}\ln c$ (@eq:mix-ideal-mu). Đó là trường hợp $m=1$.

Một muối đưa hai ion vào nước. Cả bề mặt thì không mang điện tích, nên hai ion có cùng lượng dư $\Gamma$. Mỗi ion có số hạng $\Gamma RT\,\mathrm{d}\ln c$ của riêng nó, và khi trong nước không có muối nào khác thì cả hai nồng độ đều bằng $c$. Tổng là $2\Gamma RT\,\mathrm{d}\ln c$, và $m=2$.
:::

Hãy nói bằng lời. Nếu một chất tụ ở bề mặt thì thêm chất ấy làm cho bề mặt rẻ đi. Nếu nó tránh bề mặt thì thêm nó làm cho bề mặt đắt lên. Đường cong càng dốc thì đám đông càng lớn. Không có trường hợp thứ ba, và không ai phải hỏi các phân tử trông thế nào.

::: figure fig:lyr-why-factor-two {fig=p8-04-why-factor-two width=0.95}
Trái: với mỗi ion xà phòng ở bề mặt có một ion natri ngay bên dưới. Thêm xà phòng thì đẩy cả hai. Phải: khi trong nước có nhiều muối ăn, lúc nào cũng có đủ natri. Thêm xà phòng chỉ làm thay đổi một trong hai số hạng, và hệ số trở về 1.
:::

## Một con số cho một phân tử {#sec:lyr-a-number-for-one-molecule}

Natri (sodium) dodecyl sulfate là xà phòng được đo kĩ nhất trong những xà phòng loại này. Kho dữ liệu của sách có 30 giá trị sức căng của nó, lấy từ một bảng quốc gia [@mukerjee1971]. Trước chỗ gập của đồ thị, các điểm nằm trên một đường thẳng khi bạn vẽ $\gamma$ theo $\ln c$.

::: figure fig:lyr-tension-against-ln-c {fig=p8-04-tension-against-ln-c width=1 interactive=lyr-tension-against-ln-c}
Sức căng của sodium dodecyl sulfate theo logarit của nồng độ [@mukerjee1971]. Đường thẳng đi qua tám điểm dưới 7,6 mmol/L. Hãy chọn một cửa sổ khác gồm những điểm khác, rồi xem diện tích cho mỗi phân tử thay đổi thế nào.
:::

::: example ex:lyr-gibbs (Từ một độ dốc đến một diện tích)
Đường thẳng qua tám điểm dưới 7,6 mmol/L giảm 16,9 mN/m khi $\ln c$ tăng một đơn vị ($R^2=0{,}9986$). Ở 25 °C, bề mặt đông đến mức nào?

*Lượng dư.* Xà phòng này tách thành hai ion, nên $m=2$ và
$$ \Gamma = \frac{\qty{0.0169}{}}{2\times\qty{8.314}{}\times\qty{298.15}{}} = \qty{3.4e-6}{mol/m^2}. $$

*Diện tích.* $a = \dfrac{1}{\qty{3.4e-6}{mol/m^2}\times\qty{6.02e23}{mol^{-1}}} = \qty{4.9e-19}{m^2} = \qty{0.49}{nm^2}$.

*Nhìn lại.* Với $m=1$, kết quả sẽ là 0,24 nm². Khi ấy các mạch đứng gần sát nhau như trong lớp rắn của stearic acid, dù mỗi cái đầu mang cùng một điện tích và đẩy láng giềng ra xa. Với 0,49 nm², một mạch có mảnh đất rộng hơn hai lần mức nó cần. Đây là một chất lỏng phẳng, như oleic acid trên khay.
:::

Bây giờ hãy nhìn hình dạng của đường cong, vì nó nói một điều làm hầu hết mọi người ngạc nhiên. Các điểm nằm trên một đường *thẳng*. Độ dốc ở 5 mmol/L và ở 7,5 mmol/L như nhau. Vậy $\Gamma$ như nhau. Ở 5 mmol/L bề mặt đã đầy, và mọi phân tử xà phòng đến sau không tìm được chỗ ở đó. Thế mà sức căng vẫn giảm tiếp, từ 49 xuống 41 mN/m.

Làm sao cái giá giảm được khi đám đông không lớn thêm? Hãy nhìn @eq:lyr-gibbs-mu. Bề mặt không chỉ được lợi nhờ nhận thêm phân tử. Nó còn được lợi ở từng phân tử nó đã có, vì trong một dung dịch đặc hơn, một chỗ ở bên trong kém giá trị hơn. Các phân tử từ dưới càng chen lên thì bề mặt càng rẻ.

::: remark
**Làm sao ta biết?** Hệ số 2 trông như một mẹo. Có thử được nó không? Có, bằng hai cách. Hãy cho nhiều muối ăn vào nước. Khi đó $m$ phải trở thành 1, và độ dốc của đường mới phải gấp đôi, nếu bề mặt vẫn đông như trước. Hoặc hãy lấy một xà phòng có cái đầu không mang điện tích. Nó cần $m=1$ ngay từ đầu, và diện tích của nó phải khớp với diện tích trên khay. Một hệ số rút ra từ một chứng minh vẫn phải qua được những phép thử như thế, như mọi điều khẳng định khác.
:::

## Có chất tránh bề mặt {#sec:lyr-some-avoid-the-top}

Hãy hoà muối ăn vào nước, và sức căng *tăng*. Hiệu ứng này nhỏ. Ở 25 °C, nó là 1,6 mN/m cho mỗi mol trong một lít [@levin2000]. Cái dấu nói gì?

Độ dốc theo $c$ dương, nên $\Gamma$ âm. Muối tránh xa bề mặt. Với $\mathrm{d}\ln c = \mathrm{d}c/c$ và hai ion,
$$ \Gamma = -\frac{c}{2RT}\,\frac{\mathrm{d}\gamma}{\mathrm{d}c} = -\frac{\qty{1.6e-3}{N/m}}{2\times\qty{2479}{J/mol}} = \qty{-3.2e-7}{mol/m^2} $$
ở 1 mol/L. Trong dung dịch ấy, lượng muối này nằm trong một lớp dày $3{,}2\times10^{-7}/1000$ m, tức là 0,32 nm. Vậy trông như thể trên cùng có một lớp nước tinh khiết, dày bằng một phân tử.

::: figure fig:lyr-salt-avoids-the-top {fig=p8-04-salt-avoids-the-top width=0.95}
Nước muối nhìn từ bên cạnh. Các ion giữ một khoảng cách nhỏ với bề mặt. Lớp sạch được vẽ với bề dày mà phép tính cho, 0,32 nm.
:::

Vì sao? Một ion giữ các phân tử nước quanh mình ở mọi phía và nhờ thế tiết kiệm được nhiều năng lượng. Ở gần bề mặt, lớp vỏ này thiếu mất một phần. Ion bị đẩy trở lại, như thể ở bên kia bề mặt có một ion thứ hai cùng dấu [@levin2000]. Vậy lượng dư có hai dấu. Một cái đuôi thì đi lên, một ion nhỏ thì ở lại bên dưới, và sức căng cho biết là trường hợp nào.

## Đám đông cần thời gian {#sec:lyr-the-crowd-takes-time}

Trong Chương 1 có một giọt nước treo ở một cây kim. Đó là nước có một ít decyl punicine, 0,3 mmol/L, một phân tử có một cái đầu và một cái đuôi mười nguyên tử carbon. Trong nửa giờ, sức căng của nó giảm từ 48,6 xuống 44,9 mN/m, lúc đầu nhanh rồi chậm dần (@sec:dro-hanging-drops) [@pfeufer2023]. Bây giờ ta nói được cái gì giảm, và hỏi vì sao lâu đến thế.

*Cái gì giảm.* Sức căng giảm trong khi bề mặt nhận thêm phân tử, hoặc trong khi những phân tử đã ở đó tìm được một trật tự tốt hơn. Ngay ở bức ảnh đầu tiên, áp suất màng đã là 23 mN/m. Vậy lúc ấy bề mặt đã đông, và phần đến thêm trong nửa giờ chỉ là một phần dư nhỏ. Giọt nước không khô bớt, vì thể tích của nó giữ nguyên.

*Vì sao chậm thế?* Ý đầu tiên là quãng đường. Các phân tử phải đi từ bên trong lên. Hãy thử ý này bằng một con số. Một lớp đầy có khoảng 3 µmol/m². Trong một dung dịch 0,3 mmol/L, chừng ấy nằm trong 10 µm đầu tiên dưới bề mặt. Để bơi 10 µm, một phân tử cỡ này cần khoảng một phần mười giây. Vậy quãng đường ngắn hơn mười nghìn lần so với mức giải thích được nửa giờ.

Còn lại hai ý khác. Trên một bề mặt gần đầy, kẻ mới đến phải tìm một khe trống, mà khe trống thì hiếm dần. Hoặc có một chất thứ hai, hiếm hơn hẳn chất thứ nhất và ưa bề mặt hơn. Hãy thử ý này cũng bằng phép tính ấy. Nếu nó hiếm hơn một trăm lần thì một lớp đầy của nó phải đến từ độ sâu một milimét. Để đi quãng này, các phân tử cần khoảng nửa giờ. Khớp. Nhưng một giọt chỉ rộng gần ba milimét chứa lượng chất ấy vừa đủ cho nửa lớp. Vậy ý thứ hai có thể đúng, và nó chưa được chứng minh.

Phép đo không cho biết là ý nào trong hai ý. Chúng tôi nói ra vì ý đầu tiên nghe rất hay. Một con số đã loại nó, và chưa có con số nào khác quyết định giữa những ý còn lại.

::: pitfall pit:lyr-most-is-inside (Một bề mặt đầy và một cốc đầy)
Ở 5 mmol/L, bề mặt đã đầy. Có phải phần lớn phân tử xà phòng nằm ở đó không? Hãy chia: $\qty{3.4e-6}{mol/m^2}$ cho $\qty{5}{mol/m^3}$ là 0,7 µm. Cả đám đông ở trên chỉ bằng lượng xà phòng trong 0,7 µm nước đầu tiên bên dưới nó. Trong một cái cốc nước sâu 5 cm, cứ 70 000 phân tử mới có một ở bề mặt. Bề mặt đông vì nó mỏng, không phải vì xà phòng đã bỏ nước mà đi.
:::

::: check chk:how-crowded-is-the-surface
1. Sức căng của một dung dịch không thay đổi chút nào khi thêm một chất. Lượng dư của chất ấy là bao nhiêu?
2. Một xà phòng không mang điện tích có độ dốc −9,9 mN/m theo $\ln c$ ở 25 °C. Hãy tính $\Gamma$ và $a$.
3. Bạn quên hệ số 2 cho một xà phòng là một muối. Bạn sẽ thấy phân tử quá to hay quá nhỏ?
4. Ở bên phải chỗ gập, các điểm của @fig:lyr-tension-against-ln-c nằm trên một đường gần như nằm ngang. Một người bạn đọc từ đó rằng bề mặt trở nên trống. Điều đó sai ở đâu?
:::

Đến đây, lớp nào cũng nằm yên trên mặt nước của nó. Nhưng một lớp có thể rời đi. Người ta có thể mang nó đi trên một tấm kính, và nó có thể khép kín quanh một giọt sự sống.
