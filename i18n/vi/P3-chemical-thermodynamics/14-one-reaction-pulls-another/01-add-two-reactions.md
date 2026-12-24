---
title: Cộng hai phản ứng
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/01-add-two-reactions.md
source_hash: 58a5ee8f
translator: agent:vi-2026-12
reviewed_by: ""
---

Quặng thiếc là một thứ đá màu nâu, $\ce{SnO2}$. Thiếc nóng chảy ở 505 K, thấp hơn nhiều so với lúc nóng đỏ, nhưng ngay cả nung đến nóng đỏ cũng không lấy được nó ra khỏi hòn đá này. Hãy hỏi các bảng số ở 1000 K, khi mọi vật nóng đỏ rực [@robie1995]:

$$ \ce{SnO2(s) -> Sn(l) + O2(g)} \qquad \Delta G^\circ = \qty{+367.3}{kJ/mol}. $$ {#eq:cou-tin}

Như thế hằng số là $K = 6{,}5 \times 10^{-20}$. Hòn đá không tách ra. Bây giờ hãy nhìn than củi trong cùng đống lửa ấy:

$$ \ce{2C(s) + O2(g) -> 2CO(g)} \qquad \Delta G^\circ = \qty{-399.8}{kJ/mol}. $$ {#eq:cou-coal}

Phản ứng này thì chạy. Hằng số của nó là $7{,}6 \times 10^{20}$. Khí sinh ra là carbon monoxide. Nó không có mùi, và nó làm chết người [@epaco2026]. Vì vậy không bao giờ được đốt than củi trong nhà, trong nhà để xe hay trong lều, và ở đây than chỉ cháy trên giấy.

Một phản ứng tạo ra $\ce{O2}$, và phản ứng kia dùng hết nó. Hãy viết phản ứng này dưới phản ứng kia rồi cộng lại. Oxygen đứng ở cả hai vế và mất đi:

$$ \ce{SnO2(s) + 2C(s) -> Sn(l) + 2CO(g)} \qquad \Delta G^\circ = \qty{367.3}{} - \qty{399.8}{} = \qty{-32.5}{kJ/mol}. $$ {#eq:cou-sum}

Tổng là số âm. Vậy khi có carbon, và với carbon monoxide ở 1 bar, quặng thiếc *có thể* thành thiếc ở 1000 K. @fig:cou-add-two-steps vẽ hai bước ấy, một bước dài đi lên và một bước dài hơn một chút đi xuống.

::: figure fig:cou-add-two-steps {fig=p3-14-add-two-steps width=0.9}
Một phản ứng đi lên, một phản ứng đi xuống, và tổng. Hai mũi tên dài gần bằng nhau, và mũi tên ngắn quyết định.
:::

Ta vừa làm gì? Ta cộng hai phương trình hoá học như thể chúng là những con số, và cộng luôn hai năng lượng đi kèm. Làm thế có được phép không? Và thiếc thì việc gì phải bận tâm đến chuyện của carbon?

## Vì sao cộng được các năng lượng {#sec:cou-why-add}

::: derivation der:cou-add (Năng lượng thì cộng, hằng số thì nhân) {lean="none: một tổng của các thế hoá học và một quy tắc của logarit"}
Phản ứng 3 là phản ứng 1 cộng với phản ứng 2, ở cùng một nhiệt độ. Ta tìm $\Delta G_3$ và $K_3$.

*Bước 1. Viết mỗi năng lượng thành một tổng của các giá.* Năng lượng của một phản ứng là giá của những gì nó tạo ra trừ đi giá của những gì nó lấy vào. Gọi $\nu_\mathrm{B}$ là số của chất B trong phương trình, dương với sản phẩm và âm với chất phản ứng, ta có
$$ \Delta G_1 = \sum_\mathrm{B}\nu_{\mathrm{B},1}\,\mu_\mathrm{B}, \qquad \Delta G_2 = \sum_\mathrm{B}\nu_{\mathrm{B},2}\,\mu_\mathrm{B}. $$

*Bước 2. Cộng các số của từng chất.* Các phương trình đã được cộng lại, nên $\nu_{\mathrm{B},3} = \nu_{\mathrm{B},1} + \nu_{\mathrm{B},2}$ với mọi chất B. Với oxygen ở trên, đó là $+1 - 1 = 0$, và nó mất đi.

*Bước 3. Cộng các năng lượng.* Nếu mỗi chất có *một* giá $\mu_\mathrm{B}$ trong cả hai phản ứng thì ta gộp được các số lại:
$$ \Delta G_1 + \Delta G_2 = \sum_\mathrm{B}(\nu_{\mathrm{B},1} + \nu_{\mathrm{B},2})\,\mu_\mathrm{B} = \Delta G_3. $$ {#eq:cou-add}

*Bước 4. Làm y như thế với các giá trị chuẩn.* Đặt $\mu_\mathrm{B}^\circ$ vào chỗ của $\mu_\mathrm{B}$. Ở mỗi nhiệt độ, bảng số có một giá trị chuẩn cho mỗi chất, nên điều kiện của bước 3 lúc nào cũng thoả mãn:
$$ \Delta G_3^\circ = \Delta G_1^\circ + \Delta G_2^\circ. $$ {#eq:cou-add-standard}

*Bước 5. Chuyển sang các hằng số.* Đặt $\Delta G^\circ = -RT\ln K$ vào bước 4 rồi chia cho $-RT$. Khi đó $\ln K_3 = \ln K_1 + \ln K_2$. Tổng của các logarit là logarit của một tích, nên
$$ K_3 = K_1\,K_2. $$ {#eq:cou-multiply}

*Kiểm tra.* $6{,}5 \times 10^{-20} \times 7{,}6 \times 10^{20} = 50$, và từ tổng thì $e^{32{,}5/(0{,}008314 \times 1000)} = 50$.
:::

Nếu bạn lật ngược một phản ứng, $\Delta G^\circ$ của nó đổi dấu và $K$ của nó thành $1/K$. Nếu bạn lấy phản ứng hai lần, $\Delta G^\circ$ gấp đôi và $K$ được bình phương. Cả hai điều đều suy ra từ năm bước trên. @fig:cou-constants-multiply có ba cặp trên một thang các luỹ thừa của mười, ở đó một tích là tổng của các độ dài.

::: figure fig:cou-constants-multiply {fig=p3-14-constants-multiply width=1}
Ba cặp ở 1000 K. Mỗi thanh dài bằng $\log K$, sang trái nếu hằng số nhỏ và sang phải nếu hằng số lớn. Đặt hai thanh nối nhau thì đầu cuối là $\log K$ của tổng.
:::

## Điều kiện {#sec:cou-condition}

Bước 4 và bước 5 là số học, và chúng đúng với bất kì hai phản ứng nào trên đời. Bạn có thể cộng quặng thiếc ở Peru với than củi ở Phần Lan, và tổng vẫn là −32,5 kJ/mol. Nhưng hòn đá ở Peru vẫn là đá. Vậy số học không làm cho hai phản ứng ghép với nhau.

Hãy nhìn lại bước 3. Nó cần oxygen có một giá trong cả hai phản ứng, và như thế nghĩa là cùng một chỗ, hoặc hai chỗ mà oxygen đi lại được. Hãy đậy kín quặng thiếc trong một bình của riêng nó ở 1000 K. Nó tách ra cho đến khi áp suất của $\ce{O2}$ là $6{,}5 \times 10^{-20}$ bar, rồi không có gì xảy ra nữa. Trong một bình 1 L, đó là khoảng 470 phân tử. Trong bình thứ hai, với $\ce{CO}$ ở 1 bar bên trên, than ăn oxygen cho đến khi chỉ còn $1{,}3 \times 10^{-21}$ bar. Mỗi bình đã đến chỗ nằm yên của riêng nó, và không bình nào giúp bình nào (@fig:cou-two-flasks-no-coupling).

::: figure fig:cou-two-flasks-no-coupling {fig=p3-14-two-flasks-no-coupling width=1}
Bên trái: hai bình kín ở 1000 K, mỗi bình nằm yên với áp suất oxygen của riêng nó, bình có than ở dưới 1 bar $\ce{CO}$. Bên phải: một bình, cũng với 1 bar $\ce{CO}$. Bây giờ oxygen của quặng có áp suất cao gấp 50 lần mức mà carbon chịu để yên, và mọi thứ không bao giờ nằm yên cho đến khi một trong hai chất rắn hết.
:::

Hãy cho cả hai vào *một* bình. Quặng nhả oxygen ra cho đến khi áp suất là $6{,}5 \times 10^{-20}$ bar. Với carbon ở dưới 1 bar $\ce{CO}$, thế là nhiều gấp 50 lần, nên nó lấy oxygen đi. Bây giờ với quặng thì oxygen lại quá ít, và nó nhả thêm. Cứ thế tiếp diễn, chừng nào cả hai chất rắn còn đó và $\ce{CO}$ thoát đi được. Carbon không đẩy quặng. Nó giữ cho oxygen hiếm đến mức quặng phải tiếp tục tách ra. Con số 50 ấy chính là $K$ của @eq:cou-sum, tìm được lần thứ hai.

::: definition def:cou-coupled (Các phản ứng ghép) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai phản ứng là **các phản ứng ghép** khi chúng có chung một chất mà phản ứng này tạo ra và phản ứng kia dùng đến, và chất ấy đi được từ phản ứng này sang phản ứng kia. Khi đó chúng cùng nhau là một phản ứng mới, với $\Delta G_3 = \Delta G_1 + \Delta G_2$, và dấu của tổng nói nó đi theo chiều nào.
:::

Bảng của điều kiện này rất ngắn (@fig:cou-shared-substance). Trong một cái lò, vật chung là oxygen. Trong một tế bào, nó là một nhóm nguyên tử có phosphorus. Trong một cái pin, nó là electron, và ở đó hai phản ứng thậm chí có thể nằm trong hai bình, vì một sợi dây mang đi cái mà chúng có chung. Không có vật chung thì có hai phản ứng và không có sự ghép nào, dù một phản ứng toả ra bao nhiêu năng lượng đi nữa.

::: figure fig:cou-shared-substance {fig=p3-14-shared-substance width=1}
Điều gì biến hai phản ứng thành một. Ở mỗi hàng, ô ở giữa là thứ mà phản ứng này tạo ra và phản ứng kia lấy vào.
:::

::: example ex:cou-tin-and-carbon (Khí nào sẽ bay ra?)
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
Hệ là quặng thiếc, carbon và khí ở quanh chúng, ở 1000 K. Khí thoát ra được. Carbon cũng có thể cháy thành $\ce{CO2}$, với $\Delta G^\circ = \qty{-395.9}{kJ/mol}$ cho 1 mol $\ce{O2}$. Tổng nào thấp hơn, tổng có $\ce{CO}$ hay tổng có $\ce{CO2}$?

Với $\ce{CO2}$, tổng là $\ce{SnO2 + C -> Sn + CO2}$ và
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta G^\circ = \qty{367.3}{} - \qty{395.9}{} = \qty{-28.6}{kJ/mol}, \qquad K = 31. $$
Với $\ce{CO}$, ta đã có −32,5 kJ/mol và 50. Tính cho 1 mol oxygen, hai tổng gần nhau, và cả hai đều dưới 0. Vậy sẽ có mặt cả hai chất khí.

*Chắc chắn đến đâu?* Bản báo cáo cho độ không đảm bảo của $\Delta G^\circ$ ở 298 K, từ 0,1 đến 1,3 kJ/mol cho 1 mol oxide. Ở 1000 K, một kilôjun là 1,13 lần trong $K$. Vậy các dấu thì chắc chắn, còn chữ số thứ ba của một hằng số thì không.
:::

Trong một đống lửa thật, oxygen không bay qua khối khí ở dạng $\ce{O2}$. Hầu như chẳng có chút nào, 470 phân tử trong một lít. Một phân tử $\ce{CO}$ lấy một nguyên tử oxygen ở mặt hòn quặng rồi bay đi thành $\ce{CO2}$. Ở mặt hòn than, $\ce{CO2}$ nhặt một nguyên tử carbon và thành hai $\ce{CO}$. Các năng lượng không nhìn thấy đoạn đi vòng này, vì $G$ quên con đường (@fig:cou-three-views-reduction). Tốc độ thì có nhìn thấy.

::: figure fig:cou-three-views-reduction {fig=p3-14-three-views-reduction width=1}
Một lần ghép dưới ba góc nhìn: điều bạn sẽ thấy trong đống lửa, cách một nguyên tử oxygen đi từ quặng sang than, và cách các năng lượng cộng lại.
:::

@fig:cou-add-two-lines có cùng tổng ấy cho mọi nhiệt độ. Đường của quặng đi xuống, đường của carbon cũng đi xuống, và cái đáng kể là tổng của chúng. Với thiếc, khi carbon cháy thành $\ce{CO}$, tổng đi qua 0 ở 916 K. Dưới nhiệt độ này tổng đi lên dốc, còn trên nó thì kim loại ra được. Carbon còn có thể cháy thành $\ce{CO2}$, và khi đó giao điểm thấp hơn một chút (@sec:cou-who-first).

::: figure fig:cou-add-two-lines {fig=p3-14-add-two-lines width=1 interactive=add-two-lines}
$\Delta G^\circ$ theo nhiệt độ, cho 1 mol $\ce{O2}$. Tách quặng, đốt carbon thành $\ce{CO}$, và tổng của cả hai, với thiếc. Theo lối này, đến $\ce{CO}$ ở 1 bar, tổng bằng 0 ở 916 K.
:::

@fig:cou-check-coupled có bốn cặp phản ứng, và câu hỏi thứ hai hỏi về chúng.

::: figure fig:cou-check-coupled {fig=p3-14-check-coupled width=1}
Dùng cho các câu hỏi. Bốn cặp phản ứng, mỗi cặp kèm những bình mà chúng xảy ra trong đó.
:::

::: check chk:add-two-reactions
1. Ở cùng một nhiệt độ, phản ứng 1 có $K_1 = 0{,}02$ và phản ứng 2 có $K_2 = 300$. $K$ của tổng bằng bao nhiêu? $K$ của phản ứng 1 lật ngược cộng với phản ứng 2 bằng bao nhiêu?
2. Hãy nhìn bốn cặp ở @fig:cou-check-coupled. Những cặp nào kéo được nhau? Gọi tên chất chung.
3. Một người bạn nung quặng thiếc trong một cái đĩa hở trên lửa than củi, và cái đĩa ngăn hai thứ với nhau. Bạn ấy nói: "Lửa cho 400 kJ mà quặng cần 367, vậy thì phải được." Sai ở đâu?
:::
