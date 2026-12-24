---
title: Đường của nước đi xuống
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/01-the-line-goes-down.md
source_hash: 1d6b680f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn lại con đường ướt. Trên đó có ba thứ: băng, muối, và một lớp nước muối mỏng. Hai trong ba thứ có chứa nước: băng và lớp nước. Muối làm thay đổi thứ nào?

## Muối đứng ở phía nào? {#sec:osm-which-side}

Tinh thể nước đá là một bộ khung làm bằng các phân tử nước, trong đó mỗi phân tử giữ bốn phân tử khác ở những chỗ cố định. Ion sodium không vừa với một chỗ như thế, ion chloride cũng không (@fig:osm-pure-ice). Vì vậy, khi nước muối đông lại từ từ, nước đá lớn lên mà chỉ lấy nước. Các ion ở lại trong chất lỏng.

::: figure fig:osm-pure-ice {fig=p3-11-why-ice-is-pure width=0.9}
Nước đá lớn lên trong nước muối, hình vẽ phẳng và không đúng tỉ lệ. Trong bộ khung, mỗi chỗ nhận một phân tử nước. Các ion không tìm được chỗ và ở lại trong chất lỏng.
:::

Mọi chuyện đều do sự thật này quyết định. Nước đá trong nước muối cũng là thứ nước đá tinh khiết như trong tủ đông, và nó có cùng $\mu$. Còn nước trong chất lỏng thì không tinh khiết nữa. Theo @eq:osm-activity-of-water, $\mu$ của nó thấp hơn trước, một khoảng là $RT\ln a_\mathrm{w}$.

Bây giờ hãy vẽ hai đường của Chương 9 ở gần 0 °C. @fig:osm-two-mu có hai đường ấy, nhìn từ đường của nước đá. Với nước tinh khiết, chỗ cắt nhau ở 0 °C. Dưới đó, nước lỏng nằm cao hơn, 22 J/mol cho mỗi độ. Muối đẩy đường của nước lỏng xuống. Nước đá ở yên chỗ cũ, nên chỗ cắt nhau dời sang trái.

::: figure fig:osm-two-mu {fig=p3-11-mu-of-ice-and-brine width=0.95}
Thế hoá học của nước ở ba nơi, đếm từ thế hoá học của nước đá. Nước tinh khiết gặp nước đá ở 0 °C. Nước muối nằm thấp hơn và gặp nước đá ở −5 °C. Giữa −5 và 0 °C, nước đá là bên cao hơn, và nó tan.
:::

Hãy đến −3 °C trên hình. Ở đó nước tinh khiết nằm trên nước đá, nên nó sẽ đông lại. Nước muối thì nằm *dưới* nước đá. Vậy nước đá đi vào nước muối, từng phân tử một, và bạn gọi việc đó là tan. Không ai sưởi ấm nó cả. Ở −3 °C, chất lỏng chỉ là chỗ không tốt cho nước chừng nào nó còn tinh khiết.

Ở −5 °C cần bao nhiêu muối? Đường phải hạ xuống 108 J/mol. Muốn vậy, mỗi kilôgam nước phải chứa 86 g muối. Các trang sau suy ra những con số như thế.

## Dung dịch đặc đến đâu? {#sec:osm-strength}

Một lít nước muối co lại khi lạnh đi, và nồng độ tính bằng mol trong một lít thay đổi theo. Khối lượng thì không đổi. Vì vậy, với điểm đông đặc, ta đếm theo khối lượng.

::: definition def:osm-molality (Nồng độ molan) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nồng độ molan** $b_\mathrm{B}$ của một chất tan B là lượng chất của nó chia cho khối lượng của *dung môi*:
$$ b_\mathrm{B} = \frac{n_\mathrm{B}}{m_\text{dung môi}}. $$ {#eq:osm-molality}
Đơn vị của nó là mol/kg.
:::

Hãy để ý chữ *dung môi*. Để pha nước đường 1 mol/kg, bạn lấy 342 g đường và 1000 g nước, và được 1342 g dung dịch. Trong một dung dịch loãng, con số này gần bằng số mol trong một lít. Trong một dung dịch đặc thì không: thứ nước đường ấy chỉ có 0,83 mol trong một lít.

## Điểm đông đặc hạ xuống bao nhiêu? {#sec:osm-how-far}

::: derivation der:osm-freezing (Độ hạ điểm đông đặc) {lean="none: sự cân bằng của hai thế hoá học, rồi một chuỗi được cắt ngắn"}
*Ta tìm gì:* nhiệt độ $T$ mà ở đó nước đá tinh khiết cân bằng với một dung dịch. Ta gọi điểm đông đặc của nước tinh khiết là $T_\mathrm{f}$ và độ hạ là $\Delta T = T_\mathrm{f} - T$.

*Bước 1. Cân bằng.* Thế hoá học của nước trong nước đá và trong dung dịch bằng nhau (@eq:ice-equal):
$$ \mu_\text{nước đá}(T) = \mu_\mathrm{w}^*(T) + RT\ln a_\mathrm{w}. $$ {#eq:osm-balance}

*Bước 2. Khoảng chênh giữa nước tinh khiết và nước đá.* Một mol nước đá tan ở $T$ thì được thêm $\mu_\mathrm{w}^* - \mu_\text{nước đá} = \Delta_\mathrm{fus}H - T\,\Delta_\mathrm{fus}S$. Ở $T_\mathrm{f}$, khoảng chênh này bằng không, nên $\Delta_\mathrm{fus}S = \Delta_\mathrm{fus}H/T_\mathrm{f}$. Ta coi cả hai là không đổi. Khi đó
$$ \mu_\mathrm{w}^*(T) - \mu_\text{nước đá}(T) = \Delta_\mathrm{fus}H\left(1 - \frac{T}{T_\mathrm{f}}\right) = \Delta_\mathrm{fus}H\,\frac{\Delta T}{T_\mathrm{f}}. $$

*Bước 3. Đưa vào bước 1.*
$$ -\ln a_\mathrm{w} = \frac{\Delta_\mathrm{fus}H\,\Delta T}{R\,T\,T_\mathrm{f}}. $$ {#eq:osm-freezing-exact}

*Bước 4. Cho loãng đi.* Trong một dung dịch loãng, $a_\mathrm{w}$ là phần mol của nước, $1 - x$. Với $x$ nhỏ thì $-\ln(1 - x) \approx x$, và $x$ là lượng các hạt hoà tan chia cho lượng nước. Trong 1 kg nước có $1/M_\mathrm{w}$ mol, nên $x \approx M_\mathrm{w}\,b$, trong đó $b$ đếm *tất cả* các hạt hoà tan. Nhiệt độ hầu như không dời đi, nên $T \approx T_\mathrm{f}$. Ta được
$$ \Delta T = K_\mathrm{f}\,b, \qquad K_\mathrm{f} = \frac{R\,T_\mathrm{f}^2\,M_\mathrm{w}}{\Delta_\mathrm{fus}H}. $$ {#eq:osm-freezing}
:::

Ta đã dùng đến những gì? Bước 1 là chính xác, và nó đúng chừng nào nước đá còn tinh khiết. Bước 2 coi nhiệt nóng chảy là không đổi. Việc này làm lệch chưa đến 2 phần trăm ở −5 °C và 7 phần trăm ở −20 °C, vì để nóng lên một độ, nước lỏng cần nhiều nhiệt hơn nước đá. Bước 4 cần một dung dịch loãng, trong đó các hạt không để ý đến nhau. Đó là bước yếu, và @sec:osm-not-quite-two nói về nó.

::: example ex:osm-one-point-eight-six (Một con số nhớ được)
Nước đông đặc ở \qty{273.15}{K}, và một mol nước đá cần 6,01 kJ để tan [@osborne1939]. Một mol hạt trong một kilôgam nước làm điểm đông đặc hạ xuống bao nhiêu?

$$ K_\mathrm{f} = \frac{\const[4]{R} \times (\qty{273.15}{K})^2 \times \qty{0.018015}{kg/mol}}{\qty{6010}{J/mol}} = \qty{1.86}{K.kg/mol}. $$

Một mol trong một kilôgam: 1,86 K. *Có đúng không?* Trong các bảng, glucose, glycerol và urea ở dung dịch loãng cho 1,86; 1,86 và 1,85 [@hall1928]. Ba chất ấy chẳng có gì chung, ngoài việc mỗi phân tử vẫn nguyên một mảnh. Và trong công thức không có gì biết đến chúng: $K_\mathrm{f}$ chỉ gồm những con số của nước.
:::

Vậy tên của chất tan không quan trọng, chỉ số hạt của nó mới đáng kể. Một tính chất như thế có tên riêng. **Tính chất tập hợp** của một dung dịch là tính chất phụ thuộc vào số hạt hoà tan trong nó chứ không phụ thuộc vào việc chúng là gì. Trong dung dịch loãng có bốn tính chất như thế, và cả bốn đến từ cùng một $\mu$ thấp hơn: áp suất hơi thấp hơn (@eq:mix-lowering), điểm đông đặc thấp hơn, điểm sôi cao hơn, và áp suất thẩm thấu ở @sec:osm-wall.

@fig:osm-freeze gom cả mục này vào một hình. Trong hình động, bạn đổ muối vào và thấy các đường cắt nhau ở đâu.

::: figure fig:osm-freeze {fig=p3-11-freeze-the-brine width=1 interactive=p3-freeze-the-brine}
Nước đá và nước muối ở ba nồng độ. Mỗi đường của nước có chỗ cắt riêng với đường của nước đá, và chỗ cắt ấy là điểm đông đặc. Các đường được tính từ những điểm đông đặc đo được [@hall1928].
:::

*Khoan đã.* Không khí cũng là một chất tan. Nước để ngoài trời giữ một ít nitơ và oxygen, và nó đông đặc thấp hơn nước không có không khí 0,0024 K [@ioc2010]. Áp suất của không khí làm điểm nóng chảy hạ thêm 0,0075 K nữa (@sec:ice-which-way). Cộng lại là 0,01 K. Đó là bước nhỏ giữa điểm nước đá ở 0 °C và điểm ba ở 0,01 °C.

## Còn hơi nước? {#sec:osm-boiling}

Muối cũng không đi vào hơi nước. Vậy đường của hơi nước không dời, còn đường của nước lỏng thì hạ xuống. @fig:osm-boil cho thấy kết quả: ở đầu nóng, chỗ cắt nhau dời sang *phải*. Nước muối sôi ở nhiệt độ cao hơn.

::: figure fig:osm-boil {fig=p3-11-boiling-goes-up width=1}
Một đường hạ xuống, hai chỗ cắt nhau. Đường của nước đá và của hơi nước ở yên. Đường của nước lỏng hạ xuống, nên chất lỏng lấn thêm đất ở cả hai phía. Độ dời của đường được vẽ lớn hơn thật rất nhiều.
:::

Vẫn bốn bước ấy cho $\Delta T = K_\mathrm{b}\,b$, với điểm sôi và nhiệt hoá hơi thay cho hai đại lượng kia. Với nước, $K_\mathrm{b} = 0{,}51$ K kg/mol, chưa bằng một phần ba của $K_\mathrm{f}$ (@fig:osm-two-shifts). Đường của hơi nước dốc đến mức nó cắt hai đường của nước lỏng ở gần như cùng một chỗ. @exr:osm-why-less nhờ bạn làm điều đó bằng công thức.

::: figure fig:osm-two-shifts {fig=p3-11-small-and-large-shift width=0.8}
1 mol hạt trong 1 kg nước làm gì với hai đầu của khoảng nước lỏng.
:::

Người nấu ăn cho muối vào nước luộc mì, khoảng 10 g cho một lít. Đó là 0,17 mol muối, tức là 0,34 mol ion, và nước sôi cao hơn 0,17 K. Muối ở đó là để cho vừa miệng.

## Vì sao cốc có muối lạnh hơn? {#sec:osm-cold-cup}

Bây giờ đến hai cái cốc. Trong cả hai đều có nước đá với bề mặt ướt, ở trong một căn phòng ấm.

Trong cốc không có muối, nước đá và nước lỏng có $\mu$ bằng nhau ở 0 °C. Nhiệt từ căn phòng đi vào, làm tan một ít nước đá, và nhiệt độ đứng yên.

Trong cốc có muối, nước đá và nước muối lúc đầu cũng ở 0 °C, trong chốc lát. Nhưng ở đó nước muối nằm thấp hơn. Vậy nước đá tan, và nó không đợi nhiệt từ căn phòng. Mỗi gam tan ra cần 334 J, lấy từ đâu cũng được. Ở đây nó lấy từ chính cái cốc, từ nước đá và nước muối. Chúng lạnh đi. Việc này tiếp diễn cho đến khi hai đường gặp nhau, mà chúng gặp nhau ở dưới 0 °C rất xa (@fig:osm-cold).

::: figure fig:osm-cold {fig=p3-11-cold-while-it-melts width=1}
Vì sao cái cốc đang tan lại là cốc lạnh hơn. Ở 0 °C, nước đá đứng cao hơn nước muối đặc, và nó tan. Nhiệt cho việc này lấy từ cái cốc. Cốc lạnh dần cho đến khi hai bên cao bằng nhau.
:::

Nó có thể lạnh đến đâu? Giả sử 100 g nước đá ở 0 °C, trong đó 10 g tan ra, và không có nhiệt nào đi vào. Việc này cần 3,3 kJ. Để làm phần còn lại lạnh đi một độ, phải lấy ra khoảng 0,2 kJ, nên cốc giảm khoảng 15 K. Một phần mười số nước đá là đủ cho cái lạnh cắt da. Muối đã làm được điều mà không vật ấm nào làm được: nó cho nước đá tan *và* làm nó lạnh đi.

Con đường cũng thế. Lớp nước dưới các hạt muối lạnh xuống dưới −5 °C, rồi mặt đất và không khí mang nhiệt đến, và băng tan thêm. Muối quyết định rằng băng tan. Còn nhiệt thì vẫn phải đến từ đâu đó.

::: check chk:osm-crossing
@fig:osm-check-crossing cho thế hoá học của nước đá và của ba chất lỏng A, B và C. Cả ba đều là nước, có hoặc không có thứ gì tan trong đó.

1. Chất lỏng nào là nước tinh khiết?
2. B và C đông đặc ở nhiệt độ nào?
3. Một cục đá rơi vào chất lỏng C đang ở −4 °C. Cục đá sẽ ra sao? Ở cùng nhiệt độ ấy, trong chất lỏng B thì sao?
4. B chứa 1 mol hạt trong 1 kg. Trong C có bao nhiêu?
:::

::: figure fig:osm-check-crossing {fig=p3-11-check-crossing width=0.85}
Dùng cho @chk:osm-crossing. Đường của nước đá là đường số không.
:::
