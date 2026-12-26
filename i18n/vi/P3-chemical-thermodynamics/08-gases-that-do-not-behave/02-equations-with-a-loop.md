---
title: Phương trình có khúc lượn
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/02-equations-with-a-loop.md
source_hash: a869f4ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Van der Waals có một công thức với hai chỗ sửa: các phân tử cần có chỗ, và chúng hút nhau. Bạn đã biết công thức ấy từ tập P1. Ở đó, nó chỉ phải cho một áp suất ứng với một thể tích. Bây giờ ta đòi hỏi nhiều hơn hẳn. Ta muốn có cả mái vòm.

## Một lít, bốn câu trả lời {#sec:fug-one-litre}

::: example ex:fug-one-mole-one-litre (Một mol carbon dioxide trong một lít)
Ở $T = \qty{298}{K}$, một mol carbon dioxide có $V_\mathrm{m} = \qty{1.000}{L/mol}$. Áp kế chỉ bao nhiêu? Khí lí tưởng cho
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m}} = \qty{24.78}{bar}. $$
Van der Waals, với $a = \qty{3.66}{L^2 bar/mol^2}$ và $b = \qty{0.0428}{L/mol}$, cho
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} = \qty{22.2}{bar}. $$
Kích thước nâng áp suất lên 1,1 bar, còn lực hút lấy đi 3,7 bar. Các bảng số ghi 21,9 bar [@nistgas2026]. Phương trình mới sai một phần trăm, phương trình cũ sai mười ba phần trăm.
:::

Câu trả lời thứ tư đến muộn hơn trong mục này, từ một phương trình năm 1976. Nó là 21,6 bar.

Vậy ở một lít thì mọi chuyện đều ổn. Bây giờ hãy cho thể tích nhỏ đi và làm chất khí lạnh xuống.

## Làm lạnh phương trình {#sec:fug-loops}

@fig:fug-loops vẽ những gì @eq:gas-van-der-waals cho ra ở năm nhiệt độ. Các đường nóng trông giống các đường của Andrews ở 48 °C. Các đường lạnh thì làm một việc mà chưa chất khí nào trong ống làm bao giờ. Chúng đi xuống, đi lên, rồi lại đi xuống.

::: figure fig:fug-loops {fig=p3-08-van-der-waals-loops width=1}
Phương trình van der Waals với các hằng số của carbon dioxide. Dưới nhiệt độ tới hạn, mỗi đường có một khúc lượn. Trên các đoạn nét đứt, chất khí có thêm chỗ thì áp suất lại tăng.
:::

Phương trình hỏng rồi sao? Hãy nhìn phần tốt trước. Khúc lượn chỉ có ở dưới một nhiệt độ nào đó. Trên nhiệt độ ấy, các đường đi xuống từ đầu đến cuối. Vậy phương trình biết rằng có một điểm tới hạn, dù chẳng ai nói cho nó.

Và ở đây có đại số. Nhân @eq:gas-van-der-waals với $(V_\mathrm{m} - b)V_\mathrm{m}^2$ rồi xếp theo luỹ thừa. Bạn được một phương trình bậc ba theo thể tích:
$$ pV_\mathrm{m}^3 - (pb + RT)\,V_\mathrm{m}^2 + aV_\mathrm{m} - ab = 0. $$ {#eq:fug-cubic}
Một phương trình bậc ba có một nghiệm thực hoặc ba nghiệm thực. @fig:fug-roots vẽ cả hai trường hợp. Nơi nào một mức áp suất cắt khúc lượn, ở đó có ba thể tích cho cùng một áp suất. Thể tích nhỏ nhất gần với chất lỏng, thể tích lớn nhất là chất khí. Còn thể tích ở giữa?

::: figure fig:fug-roots {fig=p3-08-three-roots width=1}
Một áp suất và các thể tích của nó. Mức 0,60 lần áp suất tới hạn cắt đường lạnh ba lần và cắt đường nóng một lần.
:::

## Nơi khúc lượn khép lại {#sec:fug-critical-constants}

Mái vòm chấm dứt ở nơi khúc lượn co lại thành không còn gì. Ta có tính được điểm ấy không?

::: derivation der:fug-critical-constants (Điểm tới hạn của van der Waals)
Một khúc lượn có một điểm thấp nhất và một điểm cao nhất, và ở cả hai điểm ấy đường cong nằm ngang. Khi nhiệt độ tăng, hai điểm tiến lại gần nhau. Ở $T_\mathrm{c}$, chúng gặp nhau. Tại đó đường cong nằm ngang, và nó cũng không cong về phía nào, vì ngay trước đấy nó còn cong về một phía ở điểm thấp và về phía kia ở điểm cao. Vậy ta đòi hai điều cùng một lúc:
$$ \left(\frac{\partial p}{\partial V_\mathrm{m}}\right)_T = -\frac{RT}{(V_\mathrm{m}-b)^2} + \frac{2a}{V_\mathrm{m}^3} = 0, \qquad \left(\frac{\partial^2 p}{\partial V_\mathrm{m}^2}\right)_T = \frac{2RT}{(V_\mathrm{m}-b)^3} - \frac{6a}{V_\mathrm{m}^4} = 0. $$
Chuyển các số hạng có $a$ sang vế kia và chia phương trình thứ hai cho 2:
$$ \frac{RT}{(V_\mathrm{m}-b)^2} = \frac{2a}{V_\mathrm{m}^3}, \qquad \frac{RT}{(V_\mathrm{m}-b)^3} = \frac{3a}{V_\mathrm{m}^4}. $$
Bây giờ chia phương trình thứ nhất cho phương trình thứ hai. $RT$ và $a$ biến mất:
$$ V_\mathrm{m} - b = \tfrac{2}{3}V_\mathrm{m}, \qquad\text{nên}\qquad V_\mathrm{c} = 3b. $$
Đặt kết quả này vào phương trình thứ nhất. Bên trái là $RT_\mathrm{c}/(4b^2)$ và bên phải là $2a/(27b^3)$, nên
$$ RT_\mathrm{c} = \frac{8a}{27b}. $$
Còn áp suất thì suy ra từ phương trình trạng thái:
$$ p_\mathrm{c} = \frac{8a}{27b \times 2b} - \frac{a}{9b^2} = \frac{4a - 3a}{27b^2} = \frac{a}{27b^2}. $$ {#eq:fug-critical}

*Thử bằng số.* Với carbon dioxide, các hằng số 3,66 và 0,0428 cho 304,7 K và 74,0 bar. Các giá trị thật là 304,1 K và 73,8 bar. Chẳng có gì lạ, vì $a$ và $b$ được tính ra từ chính chúng. Nhưng giá trị thứ ba là một phép thử thật sự. $3b$ là 0,128 L/mol, còn thể tích tới hạn đo được là 0,094.
:::

Phép thử ấy có một dạng gọn. Hãy lấy con số $pV_\mathrm{m}/(RT)$ tại điểm tới hạn. Các hằng số triệt tiêu nhau:
$$ \frac{p_\mathrm{c}V_\mathrm{c}}{RT_\mathrm{c}} = \frac{a}{27b^2} \times 3b \times \frac{27b}{8a} = \frac{3}{8} = \qty{0.375}{}. $$ {#eq:fug-three-eighths}
Vậy phương trình đưa ra một lời hứa về *mọi* chất khí, dù $a$ và $b$ của chúng là bao nhiêu. @fig:fug-eighths có câu trả lời của tám chất khí.

::: figure fig:fug-eighths {fig=p3-08-three-eighths width=1}
$pV_\mathrm{m}/(RT)$ tại điểm tới hạn: đo được cho tám chất khí [@nistgas2026], và do hai phương trình đoán trước. Không chất khí nào lên đến 0,375.
:::

Tất cả đều nằm dưới con số ấy, giữa 0,23 và 0,30. Và chúng nằm sát nhau. Đó mới là phần thú vị. Phương trình sai một phần ba, nhưng nó đúng ở chỗ con số này hầu như không phụ thuộc vào chất khí. Vì sao ammonia và nước tụt lại phía sau? Các phân tử của chúng giữ nhau bằng một thứ mạnh hơn lực hút thông thường, và bạn đã gặp điều ấy ở tập P1.

## Đoạn nằm ngang nằm ở đâu? {#sec:fug-equal-areas}

Cái ống của Andrews có một đoạn nằm ngang, còn phương trình có một khúc lượn. Khúc lượn có nghĩa là gì? @fig:fug-loop-means đi dọc theo nó.

::: figure fig:fug-loop-means {fig=p3-08-what-the-loop-means width=1}
Các đoạn của một đường lạnh. Hai đoạn ngoài cùng là những trạng thái thật. Hai đoạn kế tiếp thì có thật trong một lúc: một chất lỏng đáng ra phải sôi mà chưa sôi, và một chất khí đáng ra phải có giọt mà chưa có giọt nào. Đoạn ở giữa không thể tồn tại.
:::

Trên đoạn giữa, ép vào thì áp suất lại *giảm*. Hãy nghĩ đến một cái ống chứa đầy một chất như thế. Tình cờ, một nửa trở nên đặc hơn một chút. Áp suất của nó giảm, nên nửa kia lại ép nó thêm. Chỉ một thoáng là bạn có một nửa đặc và một nửa thưa: hai pha. Vì thế, thiên nhiên bỏ qua đoạn giữa. Nó đi thẳng một mạch từ lỏng sang khí, ở một áp suất. Nhưng là áp suất nào? Giữa điểm thấp nhất và điểm cao nhất của khúc lượn, mỗi áp suất đều cho ba thể tích, và trong các áp suất ấy phải có một cái đúng.

Ở đây, thế hoá học giúp ta. Chất lỏng và chất khí chỉ ở yên cạnh nhau nếu $\mu$ ở hai bên bằng nhau. Nếu không, vật chất sẽ chuyển sang bên thấp hơn.

::: derivation der:fug-equal-areas (Hai diện tích bằng nhau)
Ở nhiệt độ không đổi, $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$. Hãy đi dọc theo đường cong từ đầu lỏng $\mathrm{l}$ đến đầu khí $\mathrm{g}$ và cộng lại:
$$ \mu_\mathrm{g} - \mu_\mathrm{l} = \int_\mathrm{l}^\mathrm{g} V_\mathrm{m}\,\mathrm{d}p. $$
Hai đầu có cùng áp suất $p_\mathrm{s}$, là áp suất sôi. Ta biết $p$ như một hàm của $V_\mathrm{m}$, chứ không biết chiều ngược lại. Vậy hãy xoay tích phân bằng quy tắc đạo hàm của tích, $\mathrm{d}(pV_\mathrm{m}) = p\,\mathrm{d}V_\mathrm{m} + V_\mathrm{m}\,\mathrm{d}p$:
$$ \mu_\mathrm{g} - \mu_\mathrm{l} = p_\mathrm{s}(V_\mathrm{g} - V_\mathrm{l}) - \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m}. $$
Để có cân bằng, hiệu này phải bằng không:
$$ p_\mathrm{s}(V_\mathrm{g} - V_\mathrm{l}) = \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m}. $$ {#eq:fug-equal-areas}
Bên trái là một hình chữ nhật nằm dưới đoạn nằm ngang. Bên phải là diện tích nằm dưới đường cong. Chúng bằng nhau khi mảnh mà khúc lượn khoét vào *dưới* đường ngang lớn bằng mảnh nhô ra *trên* đường ngang.

*Nhưng khoan.* Ta đã đi qua đoạn giữa, nơi không có trạng thái thật nào. Có được phép không? $\mu$ là một hàm trạng thái, và hiệu của nó không hỏi ta đi đường nào. Có một con đường chỉ gồm những trạng thái thật: làm nóng chất lỏng, đi vòng qua đỉnh mái vòm, rồi làm nguội trở lại. Phương trình trạng thái là một hàm trơn duy nhất, và nó cho cùng một hiệu trên cả hai con đường. Vậy ta được chọn con đường dễ tính hơn.

*Một phép thử.* Ở gần điểm tới hạn, cả hai mảnh co lại thành không, và đường ngang nằm ngay trên chỗ uốn, đúng như phải thế.
:::

::: lean der:fug-equal-areas
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra cả hai phần dẫn giải của mục này, với mọi $a$ và $b$ dương và với các thể tích lớn hơn $b$. Hai điều kiện có đúng một nghiệm: $V_\mathrm{c} = 3b$ và $RT_\mathrm{c} = 8a/(27b)$. Áp suất ở đó là áp suất trong @eq:fug-critical, và $p_\mathrm{c}V_\mathrm{c}/(RT_\mathrm{c})$ bằng $\frac{3}{8}$. Ở mọi nhiệt độ cao hơn, đường cong đi xuống suốt, nên nó không có khúc lượn. Và cân bằng của hai đầu cũng chính là @eq:fug-equal-areas, với mọi đường cong trơn $p(V_\mathrm{m})$. Để có điều này, Lean coi là đã cho rằng $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ đúng dọc theo cả đường cong, kể cả trong khúc lượn. Phương trình hợp với một khí thật đến đâu là câu hỏi dành cho phòng thí nghiệm.
:::

Quy tắc này gọi là phép dựng Maxwell. Trong @fig:fug-equal-areas, bạn có thể tìm áp suất ấy bằng mắt.

::: figure fig:fug-equal-areas {fig=p3-08-equal-areas width=1 interactive=equal-areas}
Một đường của van der Waals ở 0,9 lần nhiệt độ tới hạn. Mức 0,647 cắt ra hai diện tích bằng nhau. Nếu nó nằm cao hơn thì diện tích ở dưới lớn hơn, và $\mu$ của chất khí cao hơn của chất lỏng.
:::

::: example ex:fug-equal-areas (Hai diện tích ở 0,9 lần nhiệt độ tới hạn)
Hãy đo thể tích, áp suất và nhiệt độ bằng đơn vị là các giá trị tới hạn, tức là $v = V_\mathrm{m}/V_\mathrm{c}$ và tương tự. Với @eq:fug-critical, phương trình trạng thái trở thành
$$ p/p_\mathrm{c} = \frac{8\,T/T_\mathrm{c}}{3v - 1} - \frac{3}{v^2}. $$ {#eq:fug-reduced}
Thử $p/p_\mathrm{c} = 0{,}647$ ở $T/T_\mathrm{c} = 0{,}9$. Phương trình bậc ba có các nghiệm $v = 0{,}6034$; 1,0905 và 2,3488. Hình chữ nhật là $0{,}647 \times (2{,}3488 - 0{,}6034) = 1{,}129$. Diện tích dưới đường cong là
$$ \frac{8 \times \qty{0.9}{}}{3}\,\ln\frac{3 \times \qty{2.3488}{} - 1}{3 \times \qty{0.6034}{} - 1} + \frac{3}{\qty{2.3488}{}} - \frac{3}{\qty{0.6034}{}} = \qty{4.824}{} - \qty{3.695}{} = \qty{1.129}{}. $$
Chúng bằng nhau, nên đây là áp suất sôi. Trong @lab:fug-equal-areas, bạn tìm nó bằng một cái thước và bằng cách đếm ô.
:::

::: example ex:fug-andrews-pressure (Phương trình đối mặt với Andrews)
Ở 13,1 °C, carbon dioxide ở $286{,}25/304{,}13 = 0{,}9412$ lần nhiệt độ tới hạn của nó. Một chương trình nhỏ tìm hai diện tích bằng nhau: $p/p_\mathrm{c} = 0{,}781$. Với $p_\mathrm{c} = 73{,}77$ bar, đó là 57,6 bar.

Andrews thấy chất lỏng đầu tiên ở 48,9 atm trên áp kế của ông, tức là 49,5 bar. Các bảng ngày nay ghi 48,6 bar [@nistgas2026]. Vậy phương trình có bức tranh đúng và con số sai. Nó lệch 9 bar.
:::

## Một đường cong cho nhiều chất khí {#sec:fug-one-curve}

Hãy nhìn lại @eq:fug-reduced. Trong đó không có $a$ và không có $b$. Nếu van der Waals đúng, mọi chất khí đều theo cùng một tấm bản đồ, miễn là mỗi chất được đo bằng các đơn vị tới hạn của chính nó. Đó là một ý tưởng táo bạo, và nó không cần đến dạng chính xác của phương trình. @fig:fug-one-curve thử ý tưởng ấy với sáu chất khí.

::: figure fig:fug-one-curve {fig=p3-08-one-curve-for-many width=1}
$pV_\mathrm{m}/(RT)$ của sáu chất khí ở 1,1; 1,2 và 1,5 lần nhiệt độ tới hạn của chúng. Mỗi chất khí được đo bằng các đơn vị tới hạn của chính nó [@nistgas2026]. Các đường cong nét đứt là @eq:fug-reduced.
:::

Argon, methane và nitơ nằm gần như khít trên một đường cong. Carbon dioxide ở sát bên. Ammonia và nước đi riêng một quãng ngắn. Các đường nét đứt có dạng đúng. Với argon, chúng lệch nhiều nhất là 0,11, và với nước là 0,22. Đây là *định luật các trạng thái tương ứng*. Biết hai con số của một chất khí, $T_\mathrm{c}$ và $p_\mathrm{c}$, là bạn biết đại khái cả tấm bản đồ của nó.

Các kĩ sư muốn tốt hơn mức đại khái. Họ thêm con số thứ ba, *hệ số lệch tâm* $\omega$. Nó cho biết ở $0{,}7\,T_\mathrm{c}$, áp suất sôi thấp hơn của argon bao nhiêu bậc mười:
$$ \omega = -1 - \log_{10}\frac{p_\mathrm{s}(\qty{0.7}{}\,T_\mathrm{c})}{p_\mathrm{c}}. $$
Với argon và methane, nó vào khoảng 0, với carbon dioxide là 0,224, và với ammonia là 0,256. Năm 1976, Peng và Robinson đưa nó vào một phương trình vẫn có khúc lượn [@peng1976]. Chúng tôi không dẫn ra phương trình này, và cũng không ai dẫn ra được. Nó là một dạng được chọn khéo [@xiao2025]:
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2 + 2bV_\mathrm{m} - b^2}. $$ {#eq:fug-peng-robinson}
Ở đây $b = 0{,}0778\,RT_\mathrm{c}/p_\mathrm{c}$. Hằng số của lực hút thay đổi theo nhiệt độ:
$$ a = \qty{0.45724}{}\,\frac{R^2T_\mathrm{c}^2}{p_\mathrm{c}}\left[1 + \kappa\left(1 - \sqrt{T/T_\mathrm{c}}\right)\right]^2, \qquad \kappa = \qty{0.37464}{} + \qty{1.54226}{}\,\omega - \qty{0.26992}{}\,\omega^2. $$ {#eq:fug-pr-a}
Chất khí nóng thì hút nhau yếu hơn, và $\kappa$ cho biết yếu hơn bao nhiêu. Hai diện tích bằng nhau vẫn dùng được như trước, và ở 13,1 °C chúng cho 48,7 bar. Con số ấy đúng đến 0,1 bar. Với chất lỏng, phương trình cho 0,0558 L/mol thay vì 0,0526, nên nó không hoàn hảo. Con số của nó tại điểm tới hạn là 0,307, và @fig:fug-eighths cho bạn thấy con số này so ra thế nào.

::: check chk:fug-areas
1. Trong @fig:fug-check-areas, một mức nằm quá cao hoặc quá thấp. Là cao hay thấp? Ở áp suất này, pha nào có $\mu$ thấp hơn, và trong ống sẽ xảy ra điều gì?
2. Ở 48 °C, @eq:fug-cubic có một nghiệm thực hay ba?
3. Một chất khí có $T_\mathrm{c} = 150$ K. Nó phải ấm đến đâu để ở cùng một chỗ trên bản đồ với carbon dioxide ở 335 K?
4. Vì sao không ai giữ được một chất ở đoạn giữa của khúc lượn, dù chỉ một giây?
:::

::: figure fig:fug-check-areas {fig=p3-08-check-areas width=0.9}
Cho @chk:fug-areas. Một đường lạnh và một mức mà ai đó đã vẽ bằng mắt.
:::

Một phương trình có khúc lượn vẽ được cả tấm bản đồ chỉ với hai hay ba con số. Nhưng nó là một lời phỏng đoán về dạng của phương trình. Có cách nào không cần phỏng đoán không? Có, nếu bạn không đòi hỏi quá nhiều và ở lại vùng áp suất thấp.
