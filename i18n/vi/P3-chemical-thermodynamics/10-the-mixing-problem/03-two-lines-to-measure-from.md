---
title: Hai đường để đo từ đó
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/03-two-lines-to-measure-from.md
source_hash: 5cab5897
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngọn núi cao bao nhiêu? Bạn có thể cho độ cao của nó so với mặt biển, hoặc so với ngôi làng ở chân núi. Hai con số khác nhau, cả hai đều đúng, và ngọn núi vẫn là một. Nhưng một độ cao mà không nói "so với đâu" thì chẳng có nghĩa gì.

Một chất trong hỗn hợp cũng gặp chuyện ấy. Với chloroform giữa đám acetone, ta có hai đường thẳng, cả hai đều từ chương này (@fig:mix-two-reference-lines). Một là đường của Raoult, đi đến chloroform tinh khiết. Hai là đường của Henry, đường đúng khi chloroform còn hiếm. Đường cong đo được chạm đường của Raoult ở một đầu và đường của Henry ở đầu kia, còn ở giữa thì không theo đường nào. Ta muốn một con số nói được chloroform mạnh đến đâu trong bất cứ hỗn hợp nào. Vậy trước hết phải nói ta đếm từ đường nào.

::: figure fig:mix-two-reference-lines {fig=p3-10-two-reference-lines width=1 interactive=two-reference-lines}
Một đường cong đo được và hai đường thẳng [@zawidzki1900]. Tại $x = 0{,}4934$, áp suất là 111,6 mmHg. Ở đó đường của Raoult có 144,6 và đường của Henry có 73,0. Vậy cùng một chất lỏng thì yếu hơn điều đường này nói và mạnh hơn điều đường kia nói.
:::

## Giữ phương trình, bỏ phần mol {#sec:mix-keep-the-form}

Hãy nhìn lại @eq:mix-ideal-mu, $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}$. Nó sai với các hỗn hợp thật, nhưng lại tiện đến mức chẳng ai chịu bỏ. Gilbert Lewis tìm ra lối thoát vào năm 1907. Ông viết rằng phần lớn các định luật về hỗn hợp dựa trên ý tưởng là hơi thì hoàn hảo hoặc dung dịch thì hoàn hảo, và có lẽ không định luật nào trong số đó đúng một cách chặt chẽ. Ông đòi những phương trình có cùng dạng với các phương trình đang dùng, nhưng phải hoàn toàn chính xác [@lewis1907]. Ý của ông là giữ nguyên logarit và đặt vào đó con số làm cho phương trình đúng.

::: definition def:mix-activity (Hoạt độ và trạng thái chuẩn) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy chọn một trạng thái của B ở nhiệt độ của hỗn hợp và gọi nó là trạng thái chuẩn. Thế hoá học của B ở đó là $\mu_\mathrm{B}^\circ$. **Hoạt độ** $a_\mathrm{B}$ của B ở bất cứ trạng thái nào khác là con số làm cho
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B} $$ {#eq:mix-activity}
đúng. Ở trạng thái chuẩn, hoạt độ bằng 1.
:::

Hãy đọc nó như Lewis đã đọc: không phải người ta đo hoạt độ rồi đặt nó vào phương trình. Chính phương trình *định nghĩa* nó. Vì thế phương trình không thể sai. Mọi điều chưa biết về hỗn hợp đã dọn sang ở trong $a_\mathrm{B}$, và bây giờ phải đo nó. @eq:mix-mu-from-pressure cho biết cách đo. Ở trạng thái chuẩn, áp suất hơi của B có một giá trị nào đó, $p_\mathrm{B,ref}$, và khi ấy

$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B,ref}}. $$ {#eq:mix-activity-from-pressure}

Hoạt độ là thương của hai áp suất: áp suất ở trên chất lỏng của bạn và áp suất ở trên chất lỏng mà bạn đếm từ đó. Nó là một con số không có đơn vị. Với hơi không lí tưởng, hai áp suất trở thành hai hoạt áp (Chương 8), còn mọi thứ khác giữ nguyên.

## Hai cách chọn cho một chất lỏng {#sec:mix-two-choices}

Trạng thái chuẩn nên ở đâu? Bạn muốn đặt nó ở đâu cũng được. Có hai chỗ đã tỏ ra có ích, và đó là hai đường thẳng của ta.

**Cách chọn thứ nhất: đếm từ đường của Raoult.** Trạng thái chuẩn là B tinh khiết. Khi đó $p_\mathrm{B,ref} = p_\mathrm{B}^*$. Người ta quen dùng cách này cho dung môi, và cho hai chất lỏng trộn được với nhau theo mọi tỉ lệ.

**Cách chọn thứ hai: đếm từ đường của Henry.** Khi đó $p_\mathrm{B,ref} = K_\mathrm{H}$, áp suất mà đường của Henry đạt đến tại $x_\mathrm{B} = 1$. Không chất lỏng thật nào có áp suất ấy. Đó sẽ là B tinh khiết mà mỗi phân tử vẫn chỉ cảm thấy phân tử lạ. Bạn không rót được thứ ấy đầy một cái cốc, nhưng không sao, vì bạn chỉ cần con số của nó. Người ta quen dùng cách này cho chất tan.

Trong một hỗn hợp lí tưởng, hoạt độ theo cách chọn thứ nhất chính là phần mol. Trong hỗn hợp thật thì không, và thừa số giữa hai số ấy có một cái tên.

::: definition def:mix-activity-coefficient (Hệ số hoạt độ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số hoạt độ** $\gamma_\mathrm{B}$ là hoạt độ chia cho phần mol, sao cho
$$ a_\mathrm{B} = \gamma_\mathrm{B}\,x_\mathrm{B}. $$ {#eq:mix-gamma}
Với cách chọn thứ nhất, $\gamma_\mathrm{B}$ tiến đến 1 khi B trở nên tinh khiết. Với cách chọn thứ hai, $\gamma_\mathrm{B}$ tiến đến 1 khi B trở nên hiếm.
:::

Hệ số này cho biết đường cong đo được cách đường thẳng bạn đã chọn bao xa: $\gamma_\mathrm{B}$ là áp suất đo được chia cho áp suất ở trên đường thẳng ấy. Giá trị 1 nghĩa là "nằm đúng trên đường thẳng".

::: example ex:mix-one-liquid-two-numbers (Chloroform, đếm hai lần)
Tại $x_\mathrm{B} = 0{,}4934$ và $T = \qty{308.32}{K}$, chloroform trong acetone có áp suất $p_\mathrm{B} = \qty{111.6}{mmHg}$. Chloroform tinh khiết có $p_\mathrm{B}^* = \qty{293.1}{mmHg}$, còn hằng số Henry là $K_\mathrm{H} = \qty{148}{mmHg}$.

*Từ đường của Raoult:*
$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B}^*} = \frac{\qty{111.6}{}}{\qty{293.1}{}} = \qty{0.381}{}, $$
$$ \gamma_\mathrm{B} = \frac{a_\mathrm{B}}{x_\mathrm{B}} = \frac{\qty{0.381}{}}{\qty{0.4934}{}} = \qty{0.77}{}. $$

*Từ đường của Henry,* với chỉ số H nghĩa là "đếm từ đường của Henry":
$$ a_\mathrm{H} = \frac{p_\mathrm{B}}{K_\mathrm{H}} = \frac{\qty{111.6}{}}{148} = \qty{0.754}{}, $$
$$ \gamma_\mathrm{H} = \frac{a_\mathrm{H}}{x_\mathrm{B}} = \frac{\qty{0.754}{}}{\qty{0.4934}{}} = \qty{1.53}{}. $$

*Số nào đúng?* Cả hai. Hai trạng thái chuẩn cách nhau
$$ RT\ln\frac{p_\mathrm{B}^*}{K_\mathrm{H}} = \const{R}\,T\ln\frac{p_\mathrm{B}^*}{K_\mathrm{H}} = \qty{1.75}{kJ/mol}, $$
và hai số hạng $RT\ln a$ cũng cách nhau đúng chừng ấy, theo chiều ngược lại. Tổng của chúng, tức là $\mu$ của chloroform trong cái cốc này, vẫn chỉ là một (@fig:mix-same-mu-two-zeros).
:::

::: figure fig:mix-same-mu-two-zeros {fig=p3-10-same-mu-two-zeros width=0.9}
Ngọn núi chloroform. Mức của $\mu$ là một sự thật về chất lỏng. Hai số không và hai khoảng cách đến chúng là do ta chọn.
:::

::: misconception mis:mix-activity-is-a-repair (Hoạt độ là nồng độ có kèm một sai số nhỏ)
*"Hoạt độ là nồng độ hiệu dụng. Đó là nồng độ thật với một chút hiệu chỉnh, và thường thì có thể quên nó đi."*

Trong @ex:mix-one-liquid-two-numbers, chất lỏng có một phần mol, 0,4934, và hai hoạt độ, 0,381 và 0,754. Một nồng độ đã hiệu chỉnh thì không thể là hai con số. Hoạt độ cho bạn biết $\mu$ đứng cao bao nhiêu so với mức mà bạn đã chọn. Nó chỉ có một giá trị đơn giản, bằng phần mol, khi ở gần đường thẳng. Và chỗ khác nhau không nhất thiết phải nhỏ: ở @sec:mix-below-above có một chất với hoạt độ lớn gấp sáu lần phần mol. Chúng tôi không tìm được nghiên cứu nào cho biết bao nhiêu người học có ý nghĩ này.
:::

## Bảng các trạng thái quy chiếu {#sec:mix-reference-states}

Bây giờ hãy gom lại những gì các nhà hoá học đã thống nhất với nhau. Mỗi hàng của bảng trả lời một câu hỏi: ta đếm so với cái gì? @fig:mix-reference-states vẽ bốn trong số các câu trả lời.

| B là | Trạng thái chuẩn, nơi $a_\mathrm{B} = 1$ | $a_\mathrm{B}$ nói chung | $a_\mathrm{B}$ trong trường hợp đơn giản |
| --- | --- | --- | --- |
| chất khí | khí lí tưởng ở $p^\circ$ | $f_\mathrm{B}/p^\circ$ | $p_\mathrm{B}/p^\circ$ |
| dung môi, hoặc một chất lỏng trong hỗn hợp | chất lỏng tinh khiết | $\gamma_\mathrm{B}x_\mathrm{B}$ | $x_\mathrm{B}$, khoảng 1 với dung dịch loãng |
| chất tan, theo phần mol | đường của Henry tại $x_\mathrm{B} = 1$ | $\gamma_\mathrm{B}x_\mathrm{B}$ | $x_\mathrm{B}$ |
| chất tan, theo nồng độ molan | đường của Henry tại 1 mol trong 1 kg dung môi | $\gamma_\mathrm{B}b_\mathrm{B}/b^\circ$ | $b_\mathrm{B}/b^\circ$ |
| chất tan, theo nồng độ | đường của Henry tại 1 mol/L | $\gamma_\mathrm{B}c_\mathrm{B}/c^\circ$ | $c_\mathrm{B}/c^\circ$ |
| chất rắn hay chất lỏng tinh khiết | chất tinh khiết ở $p^\circ$ | gần 1 | 1 |

::: figure fig:mix-reference-states {fig=p3-10-reference-states width=1}
Bốn cái cốc, bốn số không. Với mỗi chất, hình cho thấy trạng thái mà hoạt độ của nó được đếm từ đó.
:::

Nồng độ molan $b$ là lượng chất tan ứng với 1 kg dung môi, với $b^\circ = \qty{1}{mol/kg}$, và Chương 11 sẽ dùng nó. Ba hàng của chất tan đều đếm từ cùng một đường, đường của Henry, và dừng ở ba chỗ khác nhau trên đường ấy. Vì thế cùng một chất tan có ba giá trị chuẩn, và bạn có thể đi từ giá trị này sang giá trị kia.

::: example ex:mix-three-scales (Từ thang này sang thang kia)
Một chất tan trong nước ở $T = \qty{298.15}{K}$ hiếm đến mức định luật Henry đúng. Giá trị chuẩn theo phần mol và theo nồng độ molan cách nhau bao xa?

Trong 1 kg nước có 55,51 mol. Một dung dịch có nồng độ molan $b$ thì có $x \approx b/\qty{55.51}{mol/kg}$. Thế hoá học chỉ là một con số, nên
$$ \mu^\circ_x + RT\ln x = \mu^\circ_b + RT\ln\frac{b}{b^\circ}. $$
Đặt $x$ vào. Đại lượng chưa biết $b$ mất đi, vì logarit nào cũng có nó. Với $r = 55{,}51$, còn lại
$$ \mu^\circ_b - \mu^\circ_x = RT\ln\frac{1}{r} = -\const{R}\,T\ln r = \qty{-9.96}{kJ/mol}. $$

*Điều đó nói gì?* Không nói gì về chất tan. Chất tan nào trong nước ở 25 °C cũng cho đúng khoảng cách này, vì nó là khoảng cách giữa hai vạch trên một đường thẳng. Nhưng nếu bạn lẫn hai bảng dùng hai thang khác nhau, bạn sai 10 kJ/mol, và đó là một thừa số 55 trong hằng số cân bằng.
:::

Khi nước không ấm, 1 L dung dịch loãng có khoảng 1 kg nước, nên hai thang cuối của chất tan cho gần như cùng những con số. Vì thế Tập P2 đã có thể viết nồng độ vào $K$, mỗi nồng độ chia cho 1 mol/L. Nó đã chọn đường của Henry và cái vạch ở 1 mol/L, mà không nói ra.

## Vì sao một tinh thể tính là một {#sec:mix-solids}

Tập P2 bỏ chất rắn và dung môi ra khỏi hằng số cân bằng, và nêu lí do bằng tốc độ. Đây là lí do bằng $\mu$. Hãy nghĩ đến một hạt muối dưới đáy cốc nước muối. Thêm một hạt thứ hai, hay thêm một kilôgam. Thế hoá học là giá của *một mol thêm vào*, và giá này với một đống to hay một đống nhỏ đều như nhau (@fig:mix-why-solids-count-one). Vậy lượng chất không có mặt trong đó. Chất ấy tinh khiết, nên cũng không có phần mol nào. Chỉ còn lại nhiệt độ, mà nhiệt độ thì bằng nhiệt độ của trạng thái chuẩn, và áp suất.

::: figure fig:mix-why-solids-count-one {fig=p3-10-why-solids-count-one width=1}
Hai đống của cùng một tinh thể. Một đơn vị thêm vào có các láng giềng như nhau ở cả hai đống, nên có cùng một giá. Một đống thì có lượng chất, và $\mu$ không hỏi đến điều đó.
:::

Áp suất làm được bao nhiêu? Với một chất tinh khiết, $\mu$ tăng theo áp suất đúng như thể tích mol quy định, $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ (Chương 7). Chất rắn hay chất lỏng hầu như không đổi thể tích, nên từ $p^\circ$ đến $p$, nó tăng $V_\mathrm{m}(p - p^\circ)$. Phần này phải bằng $RT\ln a$:

$$ \ln a = \frac{V_\mathrm{m}\,(p - p^\circ)}{RT}. $$ {#eq:mix-solid-activity}

::: example ex:mix-ice-under-load (Nước ở áp suất cao)
Nước lỏng có thể tích mol $V_\mathrm{m} = \qty{18.07}{cm^3/mol}$ ở $T = \qty{298.15}{K}$. Hoạt độ của nó ở 100 bar là bao nhiêu, tức là khi áp suất cao hơn áp suất chuẩn $\Delta p = \qty{99}{bar}$?
$$ \ln a = \frac{V_\mathrm{m}\,\Delta p}{\const{R}\,T} = \qty{0.0722}{}, \qquad a = e^{\qty{0.0722}{}} = \qty{1.07}{}. $$

*Vậy* một trăm atmôtphe làm hoạt độ của nước thay đổi 7 %, còn một atmôtphe làm nó thay đổi 0,07 %. Các chất lỏng của Zawidzki có thể tích mol lớn gấp khoảng bốn lần. Với chúng, một atmôtphe cho 0,3 %, và vài trăm mmHg cho chưa đến 0,2 %. Vì thế ta đã có thể quên áp suất ở trên các chất lỏng của Zawidzki, và vì thế một chất rắn trong cốc có hoạt độ 1.
:::

Quy tắc này đúng với chất rắn tinh khiết. Khi một chất thứ hai đi *vào trong* tinh thể, như vàng đi vào bạc, thì tinh thể là một hỗn hợp. Khi ấy nó có phần mol, có $\gamma$ và có hoạt độ nhỏ hơn 1, như mọi chất lỏng trong chương này. Một tinh thể chỉ rộng vài trăm phân tử là một ngoại lệ nữa, vì rất nhiều phân tử của nó ở bề mặt. Tập P8 nói về nó.

## Tấm bản đồ {#sec:mix-map}

@fig:mix-activity-as-a-map chỉ con đường từ thứ có trong cốc đến sức đẩy. Mỗi bước có một câu hỏi, và câu thứ hai, "từ đường nào?", là câu mà người ta quên nói thành lời.

::: figure fig:mix-activity-as-a-map {fig=p3-10-activity-as-a-map width=1}
Từ cái bạn cân được đến cái làm vật chất dời chỗ. Chỉ ô ở giữa cần một quyết định, và chỉ ô sau nó cần một thí nghiệm.
:::

::: check chk:two-lines
1. Hãy điền bốn chỗ trống của @fig:mix-check-reference: bạn đếm từ trạng thái nào, và hoạt độ khoảng bao nhiêu?
2. Có người nói với bạn rằng một chất có hoạt độ 0,5 trong một dung dịch nào đó. Bạn phải hỏi điều gì trước khi tính được thế hoá học của nó?
3. Với chloroform giữa nhiều acetone, hệ số hoạt độ nào trong hai hệ số gần bằng 1? Cả hai bằng bao nhiêu tại $x_\mathrm{B} = 0{,}0595$, nơi $p_\mathrm{B}$ là 9,3 mmHg?
:::

::: figure fig:mix-check-reference {fig=p3-10-check-reference width=0.9}
Dùng cho các câu hỏi. Bốn chất và bốn chỗ trống.
:::
