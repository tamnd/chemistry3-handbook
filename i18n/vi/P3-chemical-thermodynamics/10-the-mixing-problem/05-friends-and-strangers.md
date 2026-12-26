---
title: Người quen và kẻ lạ
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/05-friends-and-strangers.md
source_hash: dd15e480
translator: agent:vi-2026-12
reviewed_by: ""
---

Cồn và nước trộn được với nhau theo mọi tỉ lệ. Dầu và nước thì không hề trộn, bạn có lắc bao lâu cũng vậy. Và ở giữa hai trường hợp ấy có những cặp làm được cả hai điều. Aniline và hexane chẳng hạn: khi ấm, chúng thành một chất lỏng trong suốt. Hãy để chúng nguội xuống dưới khoảng 60 °C, cốc trở nên đục rồi tách thành hai lớp [@ict1928, page 397]. Ở 65 °C và ở 50 °C, các phân tử vẫn là một. Cái gì quyết định?

Năng lượng Gibbs quyết định. Ở nhiệt độ và áp suất không đổi, nó đi xuống cho đến khi không xuống được nữa. Vậy ta cần $G$ của hỗn hợp, so với $G$ của hai chất lỏng trong hai cái chai riêng.

## Trộn thì được gì {#sec:mix-g-of-mixing}

::: derivation der:mix-g-of-mixing (Năng lượng Gibbs của sự trộn) {lean="none: một tổng các thế hoá học, không cần gì ngoài các định nghĩa của chương"}
Ta lấy $x_\mathrm{A}$ mol A và $x_\mathrm{B}$ mol B, cả thảy là 1 mol, rồi rót chúng vào nhau ở $T$ và $p$ không đổi.

*Bước 1. Trước khi trộn.* Mỗi chất đều tinh khiết, và giá một mol của nó là $\mu^*$. Vậy $G$ lúc trước là $x_\mathrm{A}\mu_\mathrm{A}^* + x_\mathrm{B}\mu_\mathrm{B}^*$.

*Bước 2. Sau khi trộn.* Chương 7 cho thấy $G$ của một hỗn hợp là tổng của lượng nhân với giá, với các giá ở trong hỗn hợp: $x_\mathrm{A}\mu_\mathrm{A} + x_\mathrm{B}\mu_\mathrm{B}$.

*Bước 3. Trừ đi, rồi đặt các hoạt độ vào,* đếm từ chất lỏng tinh khiết, $\mu - \mu^* = RT\ln a$:
$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln a_\mathrm{A} + x_\mathrm{B}\ln a_\mathrm{B}). $$ {#eq:mix-delta-g}

*Bước 4. Tách mỗi logarit* bằng $a = \gamma x$:
$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}) + RT\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}). $$ {#eq:mix-two-parts}

Ngoặc thứ nhất như nhau với mọi hỗn hợp. Ngoặc thứ hai chứa mọi điều riêng của từng hỗn hợp, và nó chính là $g$ trong @eq:mix-g-reduced.
:::

Hãy nhìn phần thứ nhất. Với dung dịch lí tưởng, nó là toàn bộ câu trả lời, và nó luôn âm, vì logarit của một số nhỏ hơn 1 là số âm. Khi mỗi thứ một nửa ở 35 °C, nó là $-RT\ln 2 = -1{,}78$ kJ/mol. Nó thay đổi thế nào theo nhiệt độ? Độ dốc của $G$ theo $T$ là entropy với dấu trừ (Chương 6), nên

$$ \Delta_\mathrm{mix}S_\mathrm{m} = -R\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}), \qquad \Delta_\mathrm{mix}H_\mathrm{m} = \Delta_\mathrm{mix}G_\mathrm{m} + T\Delta_\mathrm{mix}S_\mathrm{m} = 0. $$ {#eq:mix-ideal-entropy}

Một hỗn hợp lí tưởng hình thành mà không có chút nhiệt nào. Nó hình thành chỉ vì có nhiều cách xếp hai loại phân tử hơn là xếp một loại (@fig:mix-g-of-mixing). Đây cũng là entropy của hai chất khí ở Chương 7, và đằng sau nó là phép đếm số cách ở @sec:why-gas-expands.

::: figure fig:mix-g-of-mixing {fig=p3-10-g-of-mixing width=1}
Trộn 1 mol của một cặp lí tưởng ở 35 °C. Nhiệt bằng không, và toàn bộ phần đi xuống là do entropy. Ở cả hai đầu, đường cong lao thẳng xuống: giọt lạ đầu tiên bao giờ cũng làm $G$ giảm.
:::

Phần thứ hai có tên riêng, [năng lượng Gibbs dư]{.idx}:

$$ G_\mathrm{m}^\mathrm{E} = RT\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}). $$ {#eq:mix-excess}

::: example ex:mix-excess (Chloroform và acetone được lợi bao nhiêu?)
Trong bảng năm 1900, hỗn hợp có $x_\mathrm{A} = 0{,}5812$ có hai phần 139,9 và 108,5 mmHg, ở $T = \qty{308.32}{K}$. Các hệ số là $\gamma_\mathrm{A} = 139{,}9/(293{,}1\,x_\mathrm{A}) = 0{,}821$ và $\gamma_\mathrm{B} = 108{,}5/(344{,}5\,(1 - x_\mathrm{A})) = 0{,}752$. Phần dư là

$$ G_\mathrm{m}^\mathrm{E} = \const{R}\,T\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + (1 - x_\mathrm{A})\ln\gamma_\mathrm{B}) = \qty{-0.60}{kJ/mol}. $$

*So sánh.* Phần lí tưởng ở thành phần này là $\const{R}\,T\,(x_\mathrm{A}\ln x_\mathrm{A} + (1 - x_\mathrm{A})\ln(1 - x_\mathrm{A})) = \qty{-1.74}{kJ/mol}$. Vậy sức hút giữa những kẻ lạ góp thêm một phần ba vào phần mà entropy đã cho. Năng lượng của một liên kết hydrogen lớn hơn thế nhiều lần, nhưng không phải phân tử nào cũng có một liên kết, và liên kết thì phải trả bằng entropy.
:::

Mỗi hỗn hợp đã đo cho một con số như vậy, và chúng làm thành @fig:mix-excess-of-g. Ở đó có cả ba cặp của năm 1900.

::: figure fig:mix-excess-of-g {fig=p3-10-excess-of-g width=1}
Năng lượng Gibbs dư của ba hỗn hợp, tính từ các áp suất năm 1900 [@zawidzki1900]. Dưới không: kẻ lạ giữ nhau chặt hơn người quen. Trên không: giữ lỏng hơn.
:::

## Một con số cho mỗi cặp {#sec:mix-regular}

Ba đường cong trong @fig:mix-excess-of-g trông như những vòm cầu thấp. Cái vòm đơn giản nhất bằng không ở cả hai đầu là $x_\mathrm{A}x_\mathrm{B}$ nhân với một hằng số. Có nói được vì sao phần dư lại có dạng ấy không?

::: model mod:mix-regular (Dung dịch chính quy) {lean="none: một mô hình với các giả thiết mà bài đem thử với số liệu"}
Các phân tử A và B to bằng nhau và nằm lẫn vào nhau một cách ngẫu nhiên. Chỉ những phân tử cạnh nhau mới hút nhau, và một cặp AB có thể giữ nhau chặt hơn hay lỏng hơn các cặp AA và BB. Khi đó
$$ G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}, $$ {#eq:mix-regular}
với một hằng số $\Omega$ duy nhất, tính bằng kJ/mol, cho mỗi cặp chất lỏng.
:::

Lí do là thế này. Hãy nhặt ra hai phân tử cạnh nhau. Nếu các phân tử nằm lẫn ngẫu nhiên thì phân tử thứ nhất là A với xác suất $x_\mathrm{A}$ và phân tử thứ hai là B với xác suất $x_\mathrm{B}$, hoặc ngược lại. Vậy phần các cặp khác loại là $2x_\mathrm{A}x_\mathrm{B}$. Muốn làm ra một mol cặp khác loại, bạn tách nửa mol cặp AA và nửa mol cặp BB, và lần nào năng lượng của việc đổi này cũng như nhau. Mọi hằng số, kể cả số láng giềng, gom cả vào $\Omega$. Nó âm khi các cặp khác loại giữ nhau chặt hơn trung bình của các cặp cùng loại. Nó dương khi chúng giữ lỏng hơn, và bằng không với dung dịch lí tưởng.

Chỗ yếu của mô hình nằm ngay trong câu đầu tiên. Nếu các cặp khác loại giữ nhau chặt hơn hẳn thì các phân tử không còn nằm lẫn ngẫu nhiên nữa. Vậy ta mong nó tốt khi $\Omega$ nhỏ và thô khi $\Omega$ lớn. Với carbon disulfide và acetone, phần dư tại $x = 0{,}4933$ là +1,022 kJ/mol, nên $\Omega = 1{,}022/(0{,}4933 \times 0{,}5067) = 4{,}09$ kJ/mol. Tại $x = 0{,}0624$, cũng phép tính ấy cho 4,5, và tại $x = 0{,}9692$ cho 5,6. Trên cả khoảng, một con số duy nhất đúng đến chừng một phần ba.

## Cái bướu {#sec:mix-hump}

Bây giờ hai phần đánh nhau. Entropy kéo đường cong của $G$ xuống, kéo dốc nhất ở hai đầu. Một $\Omega$ dương thì đẩy phần giữa lên:

$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}) + \Omega\,x_\mathrm{A}x_\mathrm{B}. $$ {#eq:mix-regular-g}

Khi $\Omega$ đủ lớn, đường cong có một cái bướu (@fig:mix-two-valleys-two-liquids). Hãy nghĩ đến một hỗn hợp ở trên đỉnh bướu. Nó có thể tách thành hai hỗn hợp, mỗi bên một cái. $G$ của hai cái cộng lại nằm trên đoạn thẳng nối hai điểm của chúng, và đoạn thẳng này chạy *bên dưới* cái bướu. Vậy hỗn hợp tự tách ra. Nó cứ tách cho đến khi đoạn thẳng nằm thấp nhất có thể, và khi đó đường thẳng chạm đường cong ở hai điểm: một tiếp tuyến chung. Hai thành phần ấy là hai lớp trong cốc.

::: figure fig:mix-two-valleys-two-liquids {fig=p3-10-two-valleys-two-liquids width=1}
Đường cong của $G$ với một cặp có $\Omega = 2{,}5\,RT$. Hỗn hợp ở M nằm cao hơn đoạn thẳng bên dưới nó. Nó tách thành hai thành phần ở nơi tiếp tuyến chạm vào, 0,145 và 0,855.
:::

Vì sao phải là tiếp tuyến, và vì sao chung một tiếp tuyến? Hai đầu của một tiếp tuyến với đường cong này là hai giá trị $\mu - \mu^*$, đếm từ chất lỏng tinh khiết (Chương 7 đã làm thế với thể tích, và hình vẽ ấy dùng được cả ở đây). Hai lớp có chung một tiếp tuyến nghĩa là A có cùng một $\mu$ ở hai lớp, và B cũng vậy. Đó là điều kiện để xét chung không có gì thay đổi. Nếu bạn chỉ nếm được $\mu$ mà không nếm được gì khác thì bạn không phân biệt nổi hai lớp.

::: derivation der:mix-parting (Khi nào cái bướu xuất hiện?)
Ta tìm $\Omega$ nhỏ nhất làm ra hai lớp. Ta viết $x$ thay cho $x_\mathrm{A}$ và $1 - x$ thay cho $x_\mathrm{B}$.

*Bước 1. Một đường cong có bướu thì có chỗ cong xuống.* Đường không có bướu thì ở đâu cũng cong lên. Vậy hãy xem dấu của đạo hàm bậc hai.

*Bước 2. Đạo hàm bậc nhất.* Số hạng $x\ln x$ có độ dốc $\ln x + 1$, và $(1-x)\ln(1-x)$ có độ dốc $-\ln(1-x) - 1$. Tích $x(1-x)$ có độ dốc $1 - 2x$. Cộng lại
$$ \frac{\mathrm{d}\,\Delta_\mathrm{mix}G_\mathrm{m}}{\mathrm{d}x} = RT\ln\frac{x}{1-x} + \Omega\,(1 - 2x). $$ {#eq:mix-first-slope}

*Bước 3. Đạo hàm bậc hai.* Logarit $\ln x - \ln(1-x)$ có độ dốc $1/x + 1/(1-x) = 1/(x(1-x))$, nên
$$ \frac{\mathrm{d}^2\Delta_\mathrm{mix}G_\mathrm{m}}{\mathrm{d}x^2} = \frac{RT}{x(1-x)} - 2\Omega. $$

*Bước 4. Tìm chỗ cong xuống đầu tiên.* Tích $x(1-x)$ lớn nhất ở chính giữa, nơi nó bằng 1/4. Ở đó số hạng thứ nhất nhỏ nhất, $4RT$. Đường cong cong xuống ở đó ngay khi $4RT < 2\Omega$, tức là
$$ \Omega > 2RT. $$ {#eq:mix-hump}

*Bước 5. Xoay lại.* Với một cặp có $\Omega$ dương cho trước, có một nhiệt độ mà ở trên nó cặp này trộn được theo mọi tỉ lệ:
$$ T_\mathrm{c} = \frac{\Omega}{2R}. $$ {#eq:mix-critical}

*Kiểm tra dấu.* Một $\Omega$ âm không bao giờ lớn hơn $2RT$ được. Những chất lỏng hút nhau mạnh hơn hút chính mình thì luôn trộn được, và một cặp lí tưởng cũng thế.
:::

::: lean der:mix-parting
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra ranh giới từ cả hai phía. Với $\Omega \leq 2RT$, đường cong cong lên suốt từ đầu này đến đầu kia. Với $\Omega > 2RT$ thì không, dù chênh lệch nhỏ đến đâu. Cũng chứng minh ấy cho @eq:mix-critical. Hai chất lỏng thật có theo mô hình dung dịch chính quy hay không, chỉ thí nghiệm mới nói được.
:::

Đường cong giống nhau ở hai bên điểm giữa, nên tiếp tuyến chung nằm ngang, và hai lớp ở đáy của hai thung lũng. Ở đó độ dốc trong @eq:mix-first-slope bằng không. @fig:mix-parting-with-temperature cho kết quả ở mọi nhiệt độ: một vùng mà trong đó một chất lỏng thành hai. Ở trong vùng này, cuối cùng cốc nào cũng tách, và hai lớp có thành phần ở hai mép của vùng. Gần mép, một giọt đầu tiên của lớp mới phải hình thành thì mới có chuyện xảy ra, và có khi phải chờ lâu. Muốn biết "mỗi lớp có bao nhiêu" thì dùng quy tắc đòn bẩy, và Tập P18 dùng nó ở mọi trang.

::: figure fig:mix-parting-with-temperature {fig=p3-10-parting-with-temperature width=1}
Trái: vùng hai lớp trong mô hình, với nhiệt độ chia cho $T_\mathrm{c}$. Phải: aniline và hexane, đo được [@ict1928, page 397], tính theo khối lượng chứ không theo phần mol. Ấm hơn đường cong: một chất lỏng. Dưới nó: hai chất lỏng.
:::

::: example ex:mix-parting-temperature (Một dự đoán từ các áp suất)
Với carbon disulfide và acetone, các áp suất ở 35 °C cho $\Omega = \qty{4.09}{kJ/mol}$. Ở nhiệt độ nào hai chất lỏng này sẽ tách ra?
$$ T_\mathrm{c} = \frac{\Omega}{2\,\const{R}} = \qty{246}{K}, $$
tức là −27 °C.

*So sánh.* *International Critical Tables* cho −39,5 °C, tức là 234 K [@ict1928, page 397]. Dự đoán cao quá 12 K. Đó là sai số 5 %, với một con số lấy từ một cái áp kế ở cách đấy hơn 70 K và từ một mô hình chỉ có một hằng số. Ta đã giả thiết rằng $\Omega$ không đổi theo nhiệt độ và cái vòm không nghiêng, và cả hai điều chỉ gần đúng.
:::

Còn dầu và nước? Ở đó, tại mọi nhiệt độ có trong bếp, $\Omega$ lớn hơn $2RT$ rất nhiều, nên hai mép của vùng nằm sát hai chất lỏng tinh khiết. Với $\Omega = 10\,RT$, trong 100 000 phân tử chỉ có 5 kẻ lạ. @fig:mix-oil-and-water cho thấy một phần của lí do: các phân tử nước giữ nhau bằng liên kết hydrogen, còn phân tử dầu thì không có liên kết nào để đưa ra. Nhưng ở đây đừng tin mô hình đơn giản. Các phân tử to nhỏ khác nhau, và nước ở quanh một phân tử dầu tự sắp xếp theo kiểu riêng. Với cặp này, $\Omega$ là một cái tên cho câu trả lời chứ không phải là lời giải thích. Lời giải thích tốt hơn có ở P6.

::: figure fig:mix-oil-and-water {fig=p3-10-oil-and-water width=1}
Nước giữa nước, và nước bên cạnh dầu. Mỗi phân tử giữa đám đông bên trái giữ được đến bốn phân tử khác. Ở sát dầu, một số chỗ của nó bỏ trống.
:::

## Hỗn hợp sôi như một chất {#sec:mix-azeotrope}

Trong các áp suất còn giấu một điều nữa. Hãy trở lại @fig:mix-raoult-and-real. Với carbon disulfide và acetone, áp suất chung leo lên, đạt 655 mmHg ở gần $x = 0{,}67$, rồi lại xuống. Ở hàng $x = 0{,}6713$, hơi có $y = 0{,}669$ và 0,668 trong hai lần đo. Chất lỏng và hơi có cùng một thành phần. Đun sôi hỗn hợp này, hơi lấy đi cả hai chất theo đúng tỉ lệ chúng có trong cốc. Không bên nào giàu thêm. Nó sôi cạn ở một nhiệt độ, đến giọt cuối cùng, như một chất tinh khiết (@fig:mix-same-vapour-same-liquid). Một hỗn hợp như thế gọi là [hỗn hợp đẳng phí]{.idx}: khi sôi, thành phần của nó giữ nguyên.

::: figure fig:mix-same-vapour-same-liquid {fig=p3-10-same-vapour-same-liquid width=1}
Hơi theo chất lỏng, với hai hỗn hợp của năm 1900 [@zawidzki1900]. Ở nơi đường cong cắt đường chéo, hơi và chất lỏng giống hệt nhau. Điều này xảy ra tại áp suất cao nhất hoặc thấp nhất.
:::

Vì sao nó lại ở đỉnh của đường áp suất? Ở bên trái đỉnh, thêm một giọt carbon disulfide thì áp suất tăng. Chất làm áp suất tăng là chất có nhiều trong hơi hơn trong chất lỏng. Ở bên phải đỉnh, chất ấy là acetone. Ngay tại đỉnh thì không chất nào cả, nên $x = y$. @exr:mix-azeotrope biến điều này thành một chứng minh. Với chloroform và acetone, áp suất có một điểm thấp nhất, 248 mmHg, đâu đó giữa $x = 0{,}58$ và $0{,}66$, và ở đấy cũng xảy ra đúng chuyện này.

Vì vậy, tách các chất lỏng bằng cách đun sôi thì có giới hạn. Trong @fig:mix-richer-vapour, mỗi bậc đưa bạn đến gần một chất lỏng tinh khiết hơn. Ở đây, các bậc dừng lại tại hỗn hợp đẳng phí và không vượt qua được.

::: check chk:friends-and-strangers
1. Trong @fig:mix-check-hump, ở nhiệt độ nào trong ba nhiệt độ thì cặp này có thể đứng thành hai lớp? Nhiệt độ nào cao nhất, nếu cặp này theo @mod:mix-regular?
2. Một cặp có $\Omega = \qty{6.0}{kJ/mol}$. Ở 25 °C, nó có trộn được theo mọi tỉ lệ không? Câu trả lời thay đổi ở nhiệt độ nào?
3. Một hỗn hợp hai chất lỏng sôi ở một nhiệt độ không đổi, từ giọt đầu đến giọt cuối. Hãy kể hai thứ khác nhau mà nó có thể là, và một phép đo phân biệt được hai thứ ấy.
:::

::: figure fig:mix-check-hump {fig=p3-10-check-hump width=0.8}
Dùng cho các câu hỏi. $\Delta_\mathrm{mix}G_\mathrm{m}$ theo phần mol, của một cặp chất lỏng ở ba nhiệt độ 1, 2 và 3.
:::
