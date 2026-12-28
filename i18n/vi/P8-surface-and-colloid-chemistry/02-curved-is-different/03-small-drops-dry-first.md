---
title: Giọt nhỏ khô trước
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/03-small-drops-dry-first.md
source_hash: 17eca7ad
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái ao nằm trong hộp kín, và không khí phía trên nó giữ nhiều nước hết mức có thể. Chúng ta nói độ ẩm tương đối là 100 phần trăm. Bây giờ có thêm một giọt bán kính 10 nm trong cùng cái hộp với ao. Đó là cùng một thứ nước, ở cùng nhiệt độ. Nó có ở lại được không? Bạn đã viết một lời đoán ở đầu chương. Mục này phân xử.

## Ngọn đồi có ít láng giềng {#sec:crv-few-neighbours}

::: figure fig:crv-fewer-neighbours-on-a-hill {fig=p8-02-fewer-neighbours-on-a-hill width=1}
Một phân tử ở bề mặt phẳng, trên một ngọn đồi và trong một chỗ lõm. Các đoạn thẳng chỉ những láng giềng mà nó chạm tới trong hình vẽ phẳng này. Trên đồi nó có ít hơn, trong chỗ lõm nó có nhiều hơn. So với độ cong thì các phân tử được vẽ quá to.
:::

Ở một bề mặt phẳng, một phân tử đã mất các láng giềng ở phía trên. Đó là khởi đầu của Chương 1. Bây giờ hãy nhìn ngọn đồi ở @fig:crv-fewer-neighbours-on-a-hill. Bề mặt dốc xuống ở hai bên, nên một số láng giềng ở bên cạnh cũng thiếu. Phân tử này bị giữ yếu hơn, và nó rời đi dễ hơn. Trong chỗ lõm thì ngược lại. Chất lỏng dâng lên ở hai bên, và phân tử được giữ chắc hơn.

Vậy trên mỗi mét vuông, mỗi giây một giọt phải mất nhiều phân tử hơn một cái ao. Muốn giọt giữ nguyên, không khí phải đem trở lại nhiều phân tử hơn. Giọt cần áp suất hơi cao hơn cái ao. Câu hỏi chỉ còn là: cao hơn bao nhiêu?

## Từ áp suất đến hơi {#sec:crv-from-pressure-to-vapour}

Chúng ta không phải đếm láng giềng, vì chúng ta biết độ cong làm gì. Nó đặt chất lỏng dưới áp suất thêm $\Delta p = 2\gamma/r$. Và P3 Chương 6 đã cho biết áp suất làm gì với năng lượng Gibbs: $\mathrm{d}G = V\,\mathrm{d}p$ ở nhiệt độ cố định.

*Chất lỏng.* Nước rất khó nén, nên thể tích mol $V_\mathrm{m}$ của nó giữ nguyên. Một mol trong giọt có năng lượng Gibbs lớn hơn một mol trong ao

$$ \Delta G = V_\mathrm{m}\,\Delta p = \frac{2\gamma V_\mathrm{m}}{r}. $$ {#eq:crv-extra-g}

*Hơi.* Một chất khí có năng lượng Gibbs cao hơn khi áp suất của nó tăng từ $p_0$ lên $p$. Một mol khí lí tưởng có thêm $RT\ln(p/p_0)$.

*Cân bằng.* Cái ao cân bằng với hơi có áp suất $p_0$, tức áp suất hơi ghi trong các bảng. Giọt cân bằng với hơi có một áp suất khác $p$. Muốn thế, cả hai phải tăng lên cùng một lượng.

::: theorem thm:crv-kelvin (Áp suất hơi của một giọt nhỏ) {lean="none: một cân bằng của hai năng lượng Gibbs; bước đến hàm mũ là một dòng"}
Một giọt bán kính $r$ cân bằng với hơi có áp suất tương đối $x = p/p_0$ cho bởi
$$ \ln\frac{p}{p_0} = \frac{2\gamma V_\mathrm{m}}{rRT}. $$ {#eq:crv-kelvin}
Đây là **phương trình Kelvin**. Ở đây $p_0$ là áp suất hơi của chất lỏng phẳng ở cùng nhiệt độ. Hơi là khí lí tưởng, còn $\gamma$ và $V_\mathrm{m}$ là của chất lỏng phẳng.
:::

Mọi hằng số gộp lại trong một độ dài. Chúng ta viết

$$ l_\mathrm{K} = \frac{2\gamma V_\mathrm{m}}{RT}, \qquad\text{nên}\qquad x = \frac{p}{p_0} = e^{\,l_\mathrm{K}/r}. $$ {#eq:crv-kelvin-length}

Chúng ta gọi $l_\mathrm{K}$ là độ dài Kelvin. Với nước ở 25 °C, nó là 1,05 nm, bằng bề rộng của khoảng ba phân tử. Nó làm cùng một việc như độ dài mao dẫn ở Chương 1. Nó là cây thước cho biết khi nào một giọt là nhỏ. Hãy so $r$ với 1 nm, và bạn biết độ cong có quan trọng hay không.

::: example ex:crv-kelvin (Giọt 10 nm)
Nước ở 25 °C có $\gamma = \qty{0.0720}{N/m}$ và $V_\mathrm{m} = \qty{1.807e-5}{m^3/mol}$. Một giọt bán kính 10 nm cần áp suất tương đối bao nhiêu?

*Độ dài.* $l_\mathrm{K} = 2\times0{,}0720\times1{,}807\times10^{-5}/(8{,}314\times298{,}15) = \qty{1.05e-9}{m}$.

*Áp suất tương đối.* $x = e^{1{,}05/10} = e^{0{,}105} = 1{,}11$. Không khí phải giữ nhiều hơn 11 % so với lượng nước mà một cái ao cho được.

*Cách thứ hai, bằng cách đếm.* Một phân tử nước chiếm $\qty{0.0300}{nm^3}$. Giọt có thể tích $\tfrac43\pi(10)^3 = \qty{4189}{nm^3}$, nên nó chứa $N = 1{,}40\times10^5$ phân tử. Bề mặt của nó tốn $4\pi r^2\gamma = \qty{9.05e-17}{J}$. Thêm một phân tử thì thể tích tăng $1/N$ của chính nó, và diện tích tăng $\tfrac23$ của $1/N$. Vậy phân tử ấy tốn $\tfrac23\times9{,}05\times10^{-17}/(1{,}40\times10^5) = \qty{4.3e-22}{J}$ cho bề mặt mới. Hãy so với $kT = \qty{4.12e-21}{J}$. Tỉ số là 0,105, chính là số mũ lúc nãy.
:::

Bây giờ đến cái hộp. Cái ao giữ không khí ở $x = 1$. Giọt cần $x = 1{,}11$. Với giọt, không khí này quá khô, nên nó mất nước. Mỗi phân tử ra đi thì $r$ nhỏ lại, và giọt lại càng cần nhiều hơi hơn. Không có gì chặn việc này. Giọt biến mất, và nước của nó cuối cùng nằm trong ao. Nếu bạn đã viết rằng cả hai ở lại vì cả hai đều là nước, thì nhiều người cũng nghĩ như bạn. Chỗ sai là nghĩ rằng "100 phần trăm" là tính chất của không khí và nước. Nó thuộc về nước *phẳng*.

::: figure fig:crv-kelvin-curve {fig=p8-02-kelvin-curve width=1 interactive=crv-kelvin-curve}
Áp suất tương đối của nước ở 25 °C theo bán kính. Đường phía trên dành cho giọt, đường phía dưới dành cho mặt lõm. Cả hai tiến gần đến 1 khi mặt trở nên phẳng. Dưới 1 nm các đường là nét đứt, vì ở đó phương trình chỉ là một lời đoán.
:::

| bán kính của giọt, nm | áp suất tương đối $x$ | $\Delta p$ bên trong, bar |
| ------------------ | ------------------ | ------------------ |
| 1000 | 1,001 | 1,44 |
| 100 | 1,011 | 14,4 |
| 10 | 1,11 | 144 |
| 5 | 1,23 | 288 |
| 2 | 1,69 | 720 |
| 1 | 2,86 | 1440 |

Table: Một giọt nước cần gì ở 25 °C. Tính từ @eq:crv-kelvin với sức căng lấy từ [@iapws2014].

@fig:crv-kelvin-curve cho thấy phần dốc. Một giọt cần thêm 1 % ở 105 nm và thêm 10 % ở 11 nm. Lớn hơn một micrômét thì bạn có thể quên độ cong đi.

Chúng ta tin được đến kích thước nhỏ nào? Một giọt 1 nm có 140 phân tử, và hơn một nửa nằm ở rìa. Nó khó mà còn là một quả cầu chất lỏng có lớp ngoài với giá cố định. Vậy hãy coi số 2,86 là dấu hiệu rằng hiệu ứng rất lớn, đừng coi nó là một con số cho bảng tra.

## Dấu ngược lại {#sec:crv-other-sign}

Một mặt cũng có thể lõm. Hãy nghĩ đến nước trong một khe hẹp mà nó làm ướt, hoặc một bọt hơi trong nước. Bây giờ chất lỏng ở phía ngoài của mặt cong, và áp suất của nó *thấp hơn* của khí $2\gamma/r$. Mọi bước giữ nguyên, chỉ có dấu đổi:

$$ \ln\frac{p}{p_0} = -\frac{l_\mathrm{K}}{r}. $$ {#eq:crv-kelvin-hollow}

::: figure fig:crv-hollow-holds-water {fig=p8-02-hollow-holds-water width=1}
Cùng một không khí, ba kiểu mặt. Áp suất tương đối là 0,95. Cái ao khô dần, giọt nước khô nhanh hơn, còn một chỗ lõm bán kính 20 nm thì giữ được nước của mình.
:::

Nước trong chỗ lõm sống yên trong thứ không khí quá khô với một cái ao. Với bán kính 20 nm, công thức cho $e^{-1{,}05/20} = 0{,}95$. Trong không khí có độ ẩm tương đối 95 %, cái ao ở @fig:crv-hollow-holds-water khô cạn, còn chỗ lõm vẫn đầy. Trong một căn phòng 50 %, chỉ những chỗ lõm dưới 1,5 nm mới còn đầy. Vì thế cát mịn, vải và xi măng vẫn giữ một ít nước trong không khí khô. Cũng vì thế một cái lọc đầy lỗ hẹp lấy được hơi ra khỏi không khí. Chương 7 đo các cái lỗ theo cách này.

Ở đây phương trình làm việc tốt hơn chúng ta dám mong. Năm 2020, một nhóm dựng những khe giữa các tinh thể phẳng, hẹp đến mức chỉ vừa một lớp nước. Nước lấp đầy các khe mica ở độ ẩm gần đúng như phương trình Kelvin cho. Các tác giả gọi sự ăn khớp này có phần là may mắn: những bức tường hơi uốn cong đã che đi các bậc mà người ta tưởng sẽ thấy từ từng phân tử một [@yang2020].

## Một cái ống trong hộp {#sec:crv-tube-in-a-box}

::: figure fig:crv-history-kelvin {fig=p8-02-history-kelvin width=1}
Một cái ống mảnh đứng trong nước, và tất cả ở trong một hộp kín. Nước trong ống đã leo lên đến độ cao $h$. Ở độ cao này hơi loãng hơn ở mặt ao. Mặt lõm trên ấy phải cân bằng với thứ hơi loãng hơn này.
:::

William Thomson, về sau là Huân tước Kelvin, viết về "cân bằng của hơi ở một mặt cong của chất lỏng" năm 1871 [@thomson1871]. @fig:crv-history-kelvin cho thấy ta có thể tìm ra định luật ấy bằng một cái ống, không cần một chữ nào về năng lượng Gibbs.

Nước leo lên trong ống cho đến khi trọng lượng của nó bù vào áp suất mà mặt lõm thiếu: $\rho g h = 2\gamma/r$. Bây giờ hãy nhìn hơi ở bên ngoài. Nó cũng có trọng lượng, nên nó loãng dần theo độ cao, như không khí trên núi. Với một chất khí có khối lượng mol $M$ ở một nhiệt độ,

$$ \ln\frac{p(h)}{p_0} = -\frac{Mgh}{RT}. $$ {#eq:crv-vapour-height}

Hãy thay $gh = 2\gamma/(\rho r)$ vào, và nhớ rằng $M/\rho$ là $V_\mathrm{m}$. Cái bạn nhận được là @eq:crv-kelvin-hollow.

Nếu mặt lõm có một áp suất hơi *khác* thế thì sao? Khi ấy nước sẽ bay hơi ở trên kia và ngưng tụ ở dưới này, hoặc ngược lại, rồi lại leo lên trong ống, cứ vòng quanh mãi. Một cái cối xay trong hộp sẽ quay đời đời và lấy công từ hư không. Điều đó không thể có. Vậy phương trình Kelvin phải đúng, nếu không cái hộp sẽ là cỗ máy mà P3 đã cấm.

## Nó quan trọng ở đâu? {#sec:crv-where-it-matters}

::: figure fig:crv-where-kelvin-matters {fig=p8-02-where-kelvin-matters width=1}
Một giọt cần nhiều hơi hơn cái ao bao nhiêu phần trăm, trên một cái thang kích thước. Trục đi theo luỹ thừa của mười. Tính cho nước ở 25 °C.
:::

Hãy đọc @fig:crv-where-kelvin-matters từ bên trái. Một giọt mưa cần nhiều hơn cái ao một phần mười nghìn của một phần trăm. Sẽ không ai đo được điều đó. Một giọt sương cần thêm khoảng một phần trăm của một phần trăm. Ở kích thước của một con virus thì là hai phần trăm, và ở đó nó bắt đầu quan trọng. Một giọt nhỏ hơn thế không sống nổi trong bất cứ thứ không khí nào bạn từng thở.

Và đây là một câu đố. Mỗi giọt mưa đều từng rất nhỏ. Có một khoảnh khắc nó là một giọt 1 nm, và khi ấy nó cần lượng hơi gấp gần ba lần lượng mà không khí giữ được. Trên một cánh đồng không có thứ không khí như thế. Giọt đầu tiên đã qua được bằng cách nào? Chúng ta để dành câu hỏi này cho @sec:crv-hundred-percent.

::: check chk:crv-kelvin
1. Hai giọt 5 nm và 50 nm ở trong một hộp kín, và không có cái ao nào. Không khí ở đâu đó giữa hai mức mà hai giọt cần. Điều gì xảy ra với mỗi giọt?
2. Cồn có sức căng bằng một phần ba của nước và thể tích mol gấp ba lần nước. Độ dài Kelvin của nó có nhỏ hơn của nước nhiều không?
3. Một tấm vải ẩm dù không khí trong phòng chỉ có độ ẩm 80 %. Những chỗ hẹp của nó phải có bán kính bao nhiêu?
4. Phương trình Kelvin có $T$ ở mẫu số, và $\gamma$ giảm khi nóng lên. So với một giọt lạnh cùng bán kính, một giọt ấm cần áp suất tương đối cao hơn hay thấp hơn?
:::
