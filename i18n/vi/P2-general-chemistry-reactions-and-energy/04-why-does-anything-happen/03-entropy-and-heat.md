---
title: Entropy và nhiệt
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/03-entropy-and-heat.md
source_hash: 6b0c7f53
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mol nước, tức là một ngụm 18 gam, có bao nhiêu cách sắp xếp? Con số ấy có khoảng $2{,}2\times10^{24}$ chữ số. Chúng tôi không nói rằng con số ấy là $10^{24}$. Chúng tôi nói rằng phải có $10^{24}$ chữ số mới viết được nó ra. @sec:why-from-zero cho thấy một nhiệt kế tìm ra nó như thế nào. Không ai làm việc được với những con số như vậy, nên ta lấy logarit của chúng.

## Một logarit cho phép đếm {#sec:why-log-of-ways}

@sec:why-packets đã để lại một gợi ý. Khi hai vật rắn đứng cạnh nhau, mỗi cách của A đi với mỗi cách của B, và số cách được nhân với nhau: $W = W_\mathrm{A} W_\mathrm{B}$. Logarit biến tích ấy thành tổng, $\ln W = \ln W_\mathrm{A} + \ln W_\mathrm{B}$. Vậy $\ln W$ giống như khối lượng hay năng lượng: hai vật cùng nhau có tổng những gì mỗi vật có. Đại lượng này, tính theo đơn vị của nhiệt và nhiệt độ, là **entropy** $S$.

::: model mod:why-boltzmann (Entropy đếm số cách)
Một hệ có $W$ cách sắp xếp, tất cả đều có khả năng như nhau, có entropy
<!-- chb:allow U003 the entropy of a whole body is in J/K, and the registry has S for one mole -->
$$ S = k_\mathrm{B} \ln W, \qquad k_\mathrm{B} = \const[4]{k_B}. $$ {#eq:why-boltzmann}
:::

Hằng số Boltzmann $k_\mathrm{B}$ là hằng số khí tính cho một hạt: $R = N_\mathrm{A} k_\mathrm{B}$. Nó có mặt ở đó vì đơn vị. Nhờ nó, entropy của một phép đếm và entropy mà bạn đo bằng nhiệt kế cho ra cùng một con số. Entropy của một vật có đơn vị J/K. Với một mol chất, ta viết J/(mol K) và vẫn giữ chữ $S$, cũng như với $H$.

::: example ex:why-two-flasks (Một chất khí có chỗ rộng gấp đôi)
Một mol khí loãng chiếm đầy một bình. Bạn mở van sang một bình rỗng cùng cỡ. Trước kia mỗi hạt có một bình, bây giờ có hai, nên mỗi hạt làm số cách tăng gấp đôi. Với $N$ hạt thì số cách tăng $2^N$ lần, và entropy tăng thêm $k_\mathrm{B} \ln 2^N = N k_\mathrm{B} \ln 2$. Trong một mol, $N$ là số Avogadro, nên với hằng số khí $R = \const[4]{R}$, entropy tăng thêm
$$ \Delta S = R \ln 2 = \qty{5.76}{J/(mol K)}. $$
Số lần tăng là một con số có $1{,}8\times10^{23}$ chữ số. Entropy là một con số viết vừa trên một cái nhãn.
:::

Con số $2^N$ đếm mọi cách sắp xếp, kể cả những cách mà gần như toàn bộ khí nằm trong một bình. Vậy nó có còn là entropy của một chất khí chiếm đều cả hai bình không? Hãy chỉ đếm cách chia đều. Có $N + 1$ cách chia, từ không có hạt nào trong bình bên trái cho đến cả $N$ hạt, và không cách chia nào có nhiều cách sắp xếp hơn cách chia đều. Vậy riêng cách chia đều đã chiếm ít nhất một phần $N + 1$ của tất cả các cách sắp xếp. Logarit biến phép chia này thành phép trừ, và $\ln W$ chỉ nhỏ đi nhiều nhất là $\ln (N + 1)$. Với một mol, số ấy là 55, còn $\ln 2^N$ là $4{,}2\times10^{23}$. Không phép đo nào nhận ra được sự khác nhau. Cách chia có nhiều cách sắp xếp nhất quyết định entropy, và tất cả các cách chia khác cộng lại cũng không thêm được gì đáng để ý.

::: lean mod:why-boltzmann
**Máy tính đã kiểm tra điều này.** Lean đã đếm các cách sắp xếp một số chẵn $N$ hạt vào hai nửa bằng nhau. Nó đã kiểm tra rằng không cách chia nào có nhiều cách sắp xếp hơn cách chia đều, và entropy của riêng cách chia đều chỉ kém entropy của tất cả các cách sắp xếp nhiều nhất là $k_\mathrm{B}\ln(N + 1)$. Quy tắc $S = k_\mathrm{B}\ln W$ được đưa vào nguyên như đã có. Chứng minh này không nói rằng quy tắc ấy cho đúng entropy mà ta tìm được bằng nhiệt kế.
:::

Ở @sec:why-narrow-peak, một hệ đi từ ít cách sang nhiều cách, và khi có rất nhiều hạt thì nó không quay lại. Nói bằng từ mới, đó là một định luật.

::: law law:why-second-law (Định luật thứ hai của nhiệt động lực học) {lean="none: một định luật của thiên nhiên"}
Khi không có gì đi vào hay đi ra khỏi một hệ, entropy của nó tăng lên hoặc giữ nguyên. Nó không giảm.
:::

"Không" ở đây có cùng nghĩa như với các đồng xu. Hai vật rắn có 50 gói thì có lúc quay lại, còn khí trong một cái bình thì không. Dưới đây ta sẽ tính xác suất cho một tách cà phê.

## Phép đếm không phải là sự bừa bộn {#sec:why-not-disorder}

Nhiều cuốn sách gọi entropy là "độ hỗn loạn", và rồi một cái bàn giấy tờ vương vãi đại diện cho entropy lớn. Hãy đặt vài con số lên cái bàn ấy. Giả sử trên bàn có 20 món đồ, mỗi món ở một trong một triệu chỗ mà bạn phân biệt được. Như thế có $10^{120}$ cách bày bừa, và entropy là
$$ k_\mathrm{B} \ln 10^{120} = \qty{3.8e-21}{J/K}. $$

Bây giờ hãy hà hơi lên bàn, để nó nhận một phần triệu jun. Mấy trang sau cho thấy entropy của nó tăng thêm \qty{3.4e-9}{J/K}. Con số này lớn gấp cả nghìn tỉ lần, mà bạn chẳng nhìn thấy gì cả. @fig:why-spread-not-disorder có cả hai trường hợp.

::: figure fig:why-spread-not-disorder {fig=p2-04-spread-not-disorder width=1}
(a) Một cái bàn gọn gàng và một cái bàn bừa bộn. Entropy của chúng gần như không khác nhau. (b) Sáu nguyên tử của một chất rắn, với hai gói năng lượng và với ba gói. Trường hợp sau có nhiều cách hơn, 56 thay vì 21. Entropy của một vật nằm ở (b).
:::

Entropy không hỏi một vật trông có gọn không. Nó hỏi các hạt và năng lượng của chúng có thể được sắp xếp theo bao nhiêu cách, trong khi mọi thứ bạn nhìn thấy và đo được vẫn giữ nguyên. Cái bàn gọn và cái bàn bừa có cùng những nguyên tử ấy ở cùng nhiệt độ, nên entropy của chúng gần như bằng nhau.

## Trong cái lạnh, một gói đáng giá hơn {#sec:why-cold-counts-more}

Nhiệt làm thay đổi số cách như thế nào? Hãy trở lại với hai vật rắn 25 chỗ, có 40 gói ở A và 10 gói ở B. Cho một gói chuyển từ A sang B.

- Vật rắn A đi từ 40 gói xuống 39. Số cách của nó còn 0,625 lần so với trước.
- Vật rắn B đi từ 10 gói lên 11. Số cách của nó tăng 3,18 lần.
- Gộp lại, số cách tăng $0{,}625 \times 3{,}18 = 1{,}99$ lần.

Một gói đã chuyển đi, và số cách tăng gần gấp đôi. Với cả hai vật, đó vẫn là gói ấy. Nhưng vật lạnh có ít gói, và thêm một gói mở ra nhiều cách chia mới. Vật nóng có thừa gói, và bớt một gói chẳng khác đi bao nhiêu. @fig:why-entropy-adds cho thấy điều này trên thang logarit.

::: figure fig:why-entropy-adds {fig=p2-04-entropy-adds width=1}
Entropy của hai vật rắn 25 chỗ chia nhau 50 gói, với mỗi cách chia. Các đoạn thẳng ngắn chỉ độ dốc. Khi A có 40 gói, đường cong của nó thoải hơn nhiều so với đường cong của B. Ở 25, hai độ dốc bằng nhau, và tổng đạt đỉnh.
:::

Độ dốc của một đường cong như thế cho biết một vật được thêm bao nhiêu entropy với mỗi jun mà nó nhận vào. Vật lạnh có độ dốc lớn, vật nóng có độ dốc nhỏ. Thang của nhiệt kế được chọn sao cho độ dốc này bằng 1 chia cho nhiệt độ tính theo kelvin. Hai vật có cùng nhiệt độ khi độ dốc của chúng bằng nhau. Điều này cũng đúng với hai chất khác nhau có các gói khác cỡ, vì độ dốc đếm jun chứ không đếm gói. Nó chính là thước đo tốt hơn mà @sec:why-equal-temperature đã đòi hỏi.

Vậy một vật ở nhiệt độ $T$ nhận vào một chút nhiệt $q$ thì được thêm entropy

<!-- chb:allow U003 the entropy of a whole body is in J/K, and the registry has S for one mole -->
$$ \Delta S = \frac{q}{T}. $$ {#eq:why-heat-over-t}

Nhiệt phải ít đến mức $T$ gần như không đổi, hoặc vật phải thật lớn. Và cùng lúc ấy vật không được làm việc gì khác, chẳng hạn tràn sang một bình thứ hai. Nếu một vật cho nhiệt đi thì $q$ âm, và nó mất entropy.

::: example ex:why-coffee-odds (Xác suất của tách cà phê tự nóng lên)
Cà phê của @sec:why-energy-forbids-nothing ở \qty{60}{°C}, căn phòng ở \qty{20}{°C}. Cà phê cho căn phòng \qty{836}{J} và nguội đi một kelvin, nên trên đường đi nhiệt độ trung bình của nó là \qty{332.65}{K}. Căn phòng được thêm còn cà phê mất đi:
$$ \frac{\qty{836}{J}}{\qty{293.15}{K}} - \frac{\qty{836}{J}}{\qty{332.65}{K}} = \qty{2.852}{J/K} - \qty{2.513}{J/K} = \qty{0.339}{J/K}. $$
Đoạn phim giả phải làm mất lại phần entropy này. Theo @eq:why-boltzmann, số cách giảm đi
$$ e^{(\qty{0.339}{J/K})/k_\mathrm{B}} = e^{\qty{2.5e22}{}}, $$
tức là nhỏ đi chừng ấy lần, và con số này có $10^{22}$ chữ số. Để có 100 mặt ngửa, bạn chỉ phải đợi một trường hợp trong một con số có 31 chữ số.
:::

Năng lượng ở hai đoạn phim như nhau. Entropy thì không, và chính điều đó khiến một trong hai là phim giả.

## Phải tính cả môi trường {#sec:why-surroundings}

Định luật thứ hai nói về một hệ mà không có gì đi vào hay đi ra. Một viên đá không phải là hệ như thế, vì có nhiệt đi vào. Nhưng viên đá và căn phòng gộp lại thì phải. Tổng của chúng phải tăng:

$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{sys} + \Delta S_\mathrm{surr} > 0. $$ {#eq:why-total}

Ở đây sys là hệ, surr là môi trường, và total là tổng của cả hai. Hệ có thể mất entropy, nếu môi trường của nó được thêm nhiều hơn. Nước trong tủ đông làm thế mỗi lần nó thành nước đá.

::: derivation der:why-surroundings (Entropy của môi trường) {lean="none: một phép chia"}
Một biến đổi xảy ra ở áp suất không đổi và nhận vào nhiệt $\Delta H$. Nhiệt này đến từ môi trường, nên với mỗi mol, môi trường nhận vào $-\Delta H$. Căn phòng thì lớn, và nhiệt độ $T$ của nó giữ nguyên. Theo @eq:why-heat-over-t,
$$ \Delta S_\mathrm{surr} = -\frac{\Delta H}{T}. $$ {#eq:why-surroundings}
Một biến đổi toả nhiệt có $\Delta H < 0$, và entropy của môi trường quanh nó tăng lên.
:::

Nhiệt độ đứng ở mẫu số. Cùng một lượng nhiệt đem lại cho căn phòng lạnh nhiều entropy hơn cho căn phòng ấm, như @fig:why-entropy-of-surroundings cho thấy.

::: figure fig:why-entropy-of-surroundings {fig=p2-04-entropy-of-surroundings width=1}
Một mol nước đông lại và nhường cho môi trường 6007 J. Diện tích là nhiệt này, chiều cao là nhiệt độ, còn chiều rộng là entropy mà môi trường được thêm. Đường đứt nét là phần nước mất đi, 21,99 J/K. Trong tủ đông, phần được thêm rộng hơn phần mất đi, còn trong phòng thì hẹp hơn.
:::

Bây giờ ta giải quyết được vụ viên đá.

::: example ex:why-ice (Vì sao nước đá tan trong phòng mà không tan trong tủ đông)
Một mol nước đá nhận \qty{6007}{J} khi tan [@feistel2006, table 19]. Ở \qty{0}{°C} bạn có thể làm nó tan chậm bằng một căn phòng chỉ ấm hơn một chút, nên @eq:why-heat-over-t cũng đúng cho nước đá:
$$ \Delta S_\mathrm{sys} = \frac{\qty{6007}{J/mol}}{\qty{273.15}{K}} = \qty{21.99}{J/(mol K)}. $$
Ta dùng lại hai con số ấy cho \qty{25}{°C} và \qty{-10}{°C}. Trong phòng
$$ \Delta S_\mathrm{surr} = -\frac{\qty{6007}{J/mol}}{\qty{298.15}{K}} = \qty{-20.15}{J/(mol K)}, $$
và tổng là $+1{,}84$. Nước đá tan. Trong tủ đông
$$ \Delta S_\mathrm{surr} = -\frac{\qty{6007}{J/mol}}{\qty{263.15}{K}} = \qty{-22.83}{J/(mol K)}, $$
và tổng là $-0{,}84$. Nước đá không tan. Chiều kia có các dấu ngược lại, nên ở đó nước đông lại.
:::

@fig:why-ice-balance đặt ba nhiệt độ cạnh nhau.

::: figure fig:why-ice-balance {fig=p2-04-ice-balance width=1}
Cân đối entropy của một mol nước đá khi tan, tính bằng J/K, ở ba nhiệt độ. Lần nào nước đá cũng được thêm từng ấy. Phần môi trường mất đi thì tuỳ vào nhiệt độ của nó. Ở 0 °C tổng bằng không.
:::

Ở 0 °C hai bên bù trừ hết cho nhau, và nước đá với nước ở cạnh nhau bao lâu tuỳ bạn. Nhiệt độ nóng chảy là như thế.

Có một điều trong ví dụ không chính xác hẳn. Nước đá và nước có nhiệt dung khác nhau, nên 6007 J và 21,99 J/K thay đổi chút ít theo nhiệt độ. Nếu tính cả điều này, với các nhiệt dung của [@feistel2006, table 13] và [@wagman1968], tổng ở −10 °C là −0,81 thay vì −0,84. Các dấu vẫn như cũ.

Ba phỏng đoán ở đầu chương bây giờ có câu trả lời. Phỏng đoán thứ nhất sai: mỗi mol nước có nhiều hơn nước đá 6007 J, vậy mà trong phòng nước đá vẫn tan. Phỏng đoán thứ hai so 0 °C với tia lửa của que diêm. Nhưng một tia lửa chỉ khởi động một biến đổi rồi biến đổi ấy tự đi tiếp, và không tia lửa nào làm nước đá tan ở −10 °C. 0 °C không phải là hiệu lệnh xuất phát. Nó là chỗ mà tổng đổi dấu. Phỏng đoán thứ ba đúng: ngoài năng lượng còn có một thứ khác góp phần quyết định, và nhiệt độ định xem phần của nó nặng đến đâu. Năng lượng không biến mất khỏi câu chuyện. Nó có mặt dưới dạng nhiệt mà môi trường mất đi, chia cho nhiệt độ của môi trường.

::: check chk:entropy-and-heat
1. Một cách chia có 184 756 cách. $\ln W$ bằng bao nhiêu, và $S$ bằng bao nhiêu J/K?
2. Bạn để 100 J nhiệt chảy từ một mặt bếp ở 400 K sang một căn phòng ở 300 K. Entropy tổng cộng tăng bao nhiêu?
3. Một bạn nói: "Nước đông lại thì trật tự hơn, nên định luật thứ hai cấm nước đá." Sai ở chỗ nào?
4. Ở −20 °C, tổng của việc nước đá tan nằm trên hay dưới giá trị −0,84 J/(mol K) của −10 °C? Hãy trả lời bằng @fig:why-entropy-of-surroundings trước, rồi tính.
:::
