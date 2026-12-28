---
title: Một đám mây bắt đầu thế nào
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/05-how-a-cloud-begins.md
source_hash: a448281f
translator: agent:vi-2026-12
reviewed_by: ""
---

Không khí bốc lên trên một cánh đồng và nguội đi. Ở một độ cao nào đó, trời đủ lạnh để hơi của nó đạt áp suất $p_0$ của nước lỏng. Bản tin thời tiết gọi đó là 100 phần trăm. Bây giờ các giọt phải xuất hiện. Nhưng một giọt phải bắt đầu từ lúc còn nhỏ, và chúng ta biết một giọt nhỏ cần gì. Vậy nó bắt đầu được bằng cách nào?

## Không phải ở 100 phần trăm {#sec:crv-hundred-percent}

Hãy lấy không khí sạch, không có hạt bụi nào, và làm nguội nó thật chậm với lượng hơi mà nó có. Ở 100 phần trăm không có gì xảy ra. Ở 150 phần trăm không có gì xảy ra. Ở 20 °C bạn phải đi đến khoảng 400 phần trăm thì các giọt mới tự xuất hiện [@sagan2026]. Không khí như thế giữ lượng nước gấp bốn lần lượng mà một cái ao cho nó, thế mà nó vẫn trong suốt.

Trong mây thật, không khí không bao giờ đến mức đó. Một bảng số liệu từ nhiều nơi ghi từ 0,2 đến 0,8 phần trăm *cao hơn* 100 cho mây, và cao hơn chưa đến 0,05 phần trăm cho sương mù ở đồng bằng sông Po [@hammer2014]. Vậy có hai câu hỏi. Vì sao không khí sạch đợi lâu đến thế? Và vì sao không khí thật thì không đợi?

## Ngọn đồi {#sec:crv-the-hill}

Hãy dựng một giọt từ hơi và đếm năng lượng Gibbs của nó. Hơi có áp suất tương đối $x$, và $x$ lớn hơn 1.

*Phần được.* Một mol hơi trở thành chất lỏng phẳng thì xuống $RT\ln x$. Một giọt bán kính $r$ chứa $\tfrac43\pi r^3/V_\mathrm{m}$ mol. Vậy phần được là $\tfrac43\pi r^3\,RT\ln x/V_\mathrm{m}$, và nó tăng theo luỹ thừa ba của $r$.

*Cái giá.* Giọt cần một bề mặt, và bề mặt này tốn $4\pi r^2\gamma$. Cái giá tăng theo luỹ thừa hai của $r$.

$$ \Delta G(r) = 4\pi r^2\gamma - \frac{4\pi r^3}{3}\,\frac{RT\ln x}{V_\mathrm{m}}. $$ {#eq:crv-hill}

::: figure fig:crv-hill-of-a-drop {fig=p8-02-hill-of-a-drop width=1 interactive=crv-hill-of-a-drop}
Năng lượng Gibbs của một giọt nước ở 20 °C trong hơi có $x = 4$, theo bán kính của nó. Đường phía trên là giá của bề mặt, đường phía dưới là phần được của bên trong. Đường đậm là tổng của chúng. Nó có một ngọn đồi.
:::

Khi $r$ nhỏ, bình phương lớn hơn lập phương, nên cái giá thắng. Khi $r$ lớn, lập phương thắng. Ở giữa, tổng trong @fig:crv-hill-of-a-drop đi qua một ngọn đồi. Đó là toàn bộ lí do khiến không khí sạch phải đợi. Giọt nào cũng phải leo trước, và chỉ khi qua đỉnh nó mới tự lăn xuống.

Đỉnh ở đâu? Ở đó độ dốc bằng 0:

$$ \frac{\mathrm{d}\Delta G}{\mathrm{d}r} = 8\pi r\gamma - 4\pi r^2\,\frac{RT\ln x}{V_\mathrm{m}} = 0. $$ {#eq:crv-hill-slope}

::: theorem thm:crv-critical-nucleus (Mầm tới hạn) {lean="none: một tổng của hai luỹ thừa có một điểm cao nhất; kế hoạch cho một chứng minh nằm trong kế hoạch của tập này"}
Trong hơi có áp suất tương đối $x > 1$, ngọn đồi có đỉnh ở bán kính
$$ r^* = \frac{2\gamma V_\mathrm{m}}{RT\ln x} = \frac{l_\mathrm{K}}{\ln x}, $$ {#eq:crv-critical-radius}
và chiều cao của nó bằng một phần ba giá của bề mặt ở đó:
$$ \Delta G^* = \frac{4\pi r^{*2}\gamma}{3} = \frac{16\pi\gamma^3V_\mathrm{m}^2}{3\,(RT\ln x)^2}. $$ {#eq:crv-barrier}
Một giọt bán kính $r^*$ gọi là **mầm tới hạn**. Giọt nhỏ hơn thường co lại, giọt lớn hơn thường lớn lên.
:::

*Một phần ba từ đâu ra.* Hãy thay $RT\ln x/V_\mathrm{m} = 2\gamma/r^*$ vào @eq:crv-hill. Phần được ở đỉnh là $\tfrac43\pi r^{*3}\times2\gamma/r^* = \tfrac83\pi r^{*2}\gamma$. Cái giá là $4\pi r^{*2}\gamma$. Hiệu là $\tfrac43\pi r^{*2}\gamma$.

*Cách thứ hai.* @eq:crv-critical-radius là một người bạn cũ. Hãy xoay nó lại, và nó nói $\ln x = l_\mathrm{K}/r^*$. Đó là phương trình Kelvin. Phải như vậy thôi: ở đỉnh, giọt cân bằng với hơi. Nhưng đó là thứ cân bằng của một viên bi trên đỉnh đồi. Thêm một phân tử, và nó tiếp tục lớn. Bớt một phân tử, và nó quay lại.

Sự ra đời của một pha mới qua một ngọn đồi như thế gọi là **sự tạo mầm**. Không cứ phải là giọt nước. Bọt trong một chất lỏng nóng, tinh thể trong một dung dịch và nước đá trong một đám mây đều phải leo. T2 Chương 11 kể cùng câu chuyện ấy cho tinh thể.

## Sáu mươi sáu phân tử {#sec:crv-sixty-six}

::: example ex:crv-cloud (Mầm ở $x = 4$)
Không khí sạch ở 20 °C giữ lượng hơi gấp bốn lần của nước phẳng. Mầm tới hạn lớn bao nhiêu, nó có bao nhiêu phân tử, và ngọn đồi cao bao nhiêu? Dùng $\gamma = \qty{72.7}{mN/m}$ và $V_\mathrm{m} = \qty{18.05}{cm^3/mol}$.

*Bán kính.* $l_\mathrm{K} = 2\times0{,}0727\times1{,}805\times10^{-5}/(8{,}314\times293{,}15) = \qty{1.077e-9}{m}$. Với $\ln4 = 1{,}386$ ta được $r^* = \qty{0.777}{nm}$.

*Các phân tử.* Một phân tử chiếm $\qty{0.02997}{nm^3}$. Mầm có $\tfrac43\pi(0{,}777)^3 = \qty{1.96}{nm^3}$, nên nó có 66 phân tử.

*Ngọn đồi.* $\Delta G^* = \tfrac43\pi(0{,}777\times10^{-9})^2\times0{,}0727 = \qty{1.84e-19}{J}$. Với $kT = \qty{4.05e-21}{J}$, đó là $45\,kT$.

*Cách thứ hai.* Mỗi phân tử được $kT\ln4 = 1{,}386\,kT$, nên 65,6 phân tử được $90{,}9\,kT$. Bề mặt có $\qty{7.59}{nm^2}$ và tốn $\qty{5.52e-19}{J} = 136{,}4\,kT$. Hiệu là $45{,}5\,kT$.
:::

::: figure fig:crv-nucleus-in-molecules {fig=p8-02-nucleus-in-molecules width=1}
Sáu mươi sáu phân tử nước thành một quả cầu. Thêm một phân tử thì nó thường lớn lên, bớt một phân tử thì nó thường tan rã. Các phân tử được vẽ thành những quả cầu nhỏ trong một cụm ngẫu nhiên.
:::

| $x$ | $r^*$, nm | số phân tử | ngọn đồi, $kT$ |
| ---------- | ---------- | ---------- | ---------- |
| 1,1 | 11,3 | 200 000 | 9600 |
| 2 | 1,55 | 525 | 182 |
| 3 | 0,98 | 132 | 72 |
| 4 | 0,78 | 66 | 45 |
| 5 | 0,67 | 42 | 34 |
| 6 | 0,60 | 30 | 27 |

Table: Mầm tới hạn của nước ở 20 °C. Tính với sức căng của [@iapws2014] và khối lượng riêng của [@iapws1992].

Hãy nhìn @fig:crv-nucleus-in-molecules, và bạn thấy lí thuyết đòi chúng ta tin nhiều đến mức nào. Một cụm 66 phân tử có 50 phân tử nằm ở rìa. Nói về "sức căng bề mặt" của nó là táo bạo. Lí thuyết vẫn là người dẫn đường tốt, miễn là bạn hỏi nó về cỡ lớn nhỏ của một thứ, chứ không hỏi chữ số cuối cùng.

## Một vách đá {#sec:crv-a-cliff}

::: figure fig:crv-hill-against-pressure {fig=p8-02-hill-against-pressure width=1}
Chiều cao của ngọn đồi ở 20 °C theo áp suất tương đối. Gần $x = 1$ nó cao vô hạn. Các đường nét đứt chỉ phần $e^{-\Delta G^*/kT}$ ứng với mỗi chiều cao.
:::

Ai mang giọt nước qua đồi? Các phân tử va vào nhau và dính nhau trong chốc lát, từng hai ba phân tử một. Một cách ngẫu nhiên, một cụm có thể lớn dần lên. P4 Chương 6 đã cho chúng ta giá của sự ngẫu nhiên: phần các cụm đạt đến chiều cao $\Delta G^*$ tỉ lệ với $e^{-\Delta G^*/kT}$. Đó là một con số nhỏ mà tính khí rất mạnh. Ở $x = 4$, ngọn đồi là $45\,kT$, và $e^{-45} = 3\times10^{-20}$. Ở $x = 2$, nó là $182\,kT$, và $e^{-182}$ là $10^{-79}$.

Muốn có tốc độ, hãy nhân phần này với số phân tử có thể bắt đầu và với số lần va chạm. Chúng tôi lấy công thức của Becker và Döring, như một nhóm nhà hoá lí đã viết nó cho nước. Họ cũng cho một thừa số để chỉnh nó theo những gì đo được [@kim2004nuclei].

::: figure fig:crv-why-a-cliff {fig=p8-02-why-a-cliff width=1}
Trong một giây, bao nhiêu giọt ra đời trong một xentimét khối không khí sạch ở 20 °C. Mỗi bậc trên trục đứng là một thừa số $10^{10}$. Phần chỉnh đến từ các phép đo trong hơi lạnh hơn, nên ở 20 °C nó là lời đoán.
:::

@fig:crv-why-a-cliff không phải là một con dốc, nó là một vách đá. Sau khi chỉnh, ta được $2\times10^{4}$ giọt mới cho mỗi xentimét khối và mỗi giây ở $x = 4$. Ở $x = 3$ là $2\times10^{-8}$, tức một giọt trong hai năm. Ở $x = 2$ bạn sẽ phải đợi lâu hơn tuổi của vũ trụ rất nhiều. Vậy gần như có một ranh giới rõ nét. Dưới ranh giới không có gì xảy ra, vượt qua nó thì mọi thứ xảy ra cùng một lúc. Vì thế người ta nói được về "cái" áp suất tương đối mà ở đó không khí sạch thành sương, dù trong lí thuyết không có ranh giới nào.

## Bụi cho một khởi đầu {#sec:crv-dust}

::: figure fig:crv-dust-gives-a-start {fig=p8-02-dust-gives-a-start width=1}
Hai con đường để trở thành một giọt. Bên trái: từ không có gì, qua ngọn đồi. Bên phải: nước phủ một hạt bụi, và giọt mới đã lớn ngay từ khoảnh khắc đầu tiên.
:::

Bây giờ đến câu hỏi thứ hai. Vì sao không khí thật không đợi? Vì nó bẩn. Nó luôn có những hạt mịn của bụi, muối và khói. Một hạt mà nước làm ướt nhận một lớp nước, và khi ấy nhìn từ ngoài nó giống một giọt nước. Không ai phải dựng giọt này từ từng phân tử. Nó bắt đầu ở phía bên kia đỉnh đồi.

Hạt phải lớn bao nhiêu? Hãy xoay phương trình Kelvin lại. Trong một đám mây cao hơn 100 là 0,5 phần trăm, bán kính vừa khớp là $r^* = l_\mathrm{K}/\ln1{,}005$. Với 1,077 nm ở 20 °C, nó là 0,22 µm. Một hạt ướt lớn hơn thế sẽ lớn thành giọt mây. Nếu hạt chứa muối thì hạt nhỏ hơn nữa cũng được, vì muối hạ áp suất hơi của nước trong giọt (@exr:crv-salt-in-a-drop). Vậy số giọt trong một đám mây gần bằng số hạt tốt, và không phải nước quyết định con số ấy.

::: figure fig:crv-glass-of-sparkling-water {fig=p8-02-glass-of-sparkling-water width=1}
Một cốc nước có ga. Bọt không bắt đầu ở chỗ nào cũng được. Chúng ra đời lần lượt từ cùng vài chỗ, nơi có một túi khí nhỏ nằm trong một vết xước hay trong một sợi vải.
:::

Bạn có thể thấy cùng một chuyện trong một cái cốc. Ở @fig:crv-glass-of-sparkling-water, bọt đi lên thành chuỗi, và mỗi chuỗi có chỗ cố định của nó ở thành cốc. Khí muốn rời khỏi nước ở mọi nơi, nhưng một cái bọt mới cũng có ngọn đồi của nó. Trong một cốc bia, cái bọt nhỏ nhất lớn lên được có bán kính khoảng 0,7 µm [@ligerbelair2021]. Với sức căng của nước, ngọn đồi của nó sẽ là $\tfrac43\pi r^{*2}\gamma = \tfrac43\pi(0{,}7\times10^{-6})^2\times0{,}072 = \qty{1.5e-13}{J}$, tức 36 triệu $kT$. Không sự ngẫu nhiên nào mang được một cái bọt qua đó. Mọi cái bọt bạn thấy đều đến từ những túi khí đã có sẵn, trong các vết xước của thuỷ tinh và trong những sợi giấy hay sợi vải nhỏ. Khi một cái bọt rời đi, một ít khí ở lại trong túi và bắt đầu cái tiếp theo.

Vậy quy tắc là một cho mây, đồ uống và tinh thể. Một pha mới bắt đầu ở nơi có thứ gì đó giúp nó khỏi phải đi những bước đầu. Khi bạn thấy nó luôn bắt đầu ở cùng một chỗ, hãy tìm một hạt, một vết xước hay một sợi vải.

::: check chk:crv-cloud
1. Áp suất tương đối tăng từ 2 lên 4 ở 20 °C. Bán kính tới hạn thay đổi với thừa số bao nhiêu? Còn ngọn đồi?
2. Vì sao một cụm 30 phân tử ở $x = 4$ dễ tan rã hơn là lớn lên, dù việc hơi thành chất lỏng giải phóng năng lượng?
3. Không khí trên biển có ít hạt bụi, không khí trên một thành phố có nhiều. Cả hai có cùng lượng nước. Đám mây nào có giọt to hơn?
4. Một cái cốc được rửa rồi lau khô bằng khăn. Cái thứ hai được rửa rồi để khô trong không khí, không dùng khăn. Cái nào sẽ cho nhiều chuỗi bọt hơn?
:::
