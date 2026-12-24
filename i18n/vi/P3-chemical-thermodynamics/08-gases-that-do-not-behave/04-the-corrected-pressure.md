---
title: Áp suất đã sửa
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/04-the-corrected-pressure.md
source_hash: 2ef84b42
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 7, bạn có $\mu = \mu^\circ + RT\ln(p/p^\circ)$, và đó là dòng hữu ích nhất của cả tập. Nó giải thích được chiếc áo khô đi và mùi thơm trong bếp. Nhưng nó cũng là một dòng chỉ dành cho khí lí tưởng. Ở 50 bar thì ta làm thế nào?

## Chỗ mà p không còn đúng {#sec:fug-p-fails}

Hãy lùi lại một bước, về $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$. Hệ thức này đúng với mọi chất, vì nó đến từ $G$ chứ không phải từ một định luật chất khí. Chỉ bước kế tiếp mới dùng định luật chất khí: nó đặt $V_\mathrm{m} = RT/p$ vào, và thế là logarit hiện ra. Khí thực có một $V_\mathrm{m}$ khác. Vì thế, $\mu$ của nó rời khỏi đường thẳng, và @fig:fug-p-fails cho thấy nó đi xa bao nhiêu.

::: figure fig:fug-p-fails {fig=p3-08-where-p-fails width=1}
$\mu$ của carbon dioxide ở 320 K theo áp suất, trên thang luỹ thừa. Đường nét đứt là khí lí tưởng. Ở áp suất thấp, hai đường là một. Ở 50 bar, khí thực nằm thấp hơn 0,56 kJ/mol. Tính từ [@nistgas2026].
:::

Vì sao thấp hơn? Các phân tử hút nhau, nên chất khí cần ít chỗ hơn, và $\mu$ đi lên chậm hơn. Một phản ứng tạo ra chất khí này khi ấy sẽ đi xa hơn một chút so với lời của công thức lí tưởng.

Đến đây bạn có thể vứt logarit đi và viết cho mỗi chất khí một công thức dài. Gilbert Lewis có một ý hay hơn. Hãy giữ công thức, và sửa áp suất.

::: definition def:fug-fugacity (Hoạt áp) {concept=fugacity lean="none: tên của một áp suất đã sửa; mô hình là vật lí"}
**Hoạt áp** $f$ (tiếng Anh là *fugacity*) của một chất khí là con số, mang đơn vị của áp suất, làm cho
$$ \mu = \mu^\circ + RT\ln\frac{f}{p^\circ} $$ {#eq:fug-fugacity}
đúng ở mọi áp suất, với $\mu^\circ$ của khí lí tưởng. Ở áp suất thấp, $f$ và $p$ trở thành bằng nhau. Tỉ số $\phi = f/p$ là *hệ số hoạt áp*.
:::

Đây có phải là một mẹo không? Đây là một cái tên, mà một cái tên thì không giải thích gì cả. Định nghĩa này dồn mọi rắc rối vào $f$. Nó chỉ có ích nếu có người cho bạn biết được $f$ mà không phải đo $\mu$. Và điều đó làm được, với một cái áp kế và một thể tích.

## Một diện tích cho câu trả lời {#sec:fug-area}

::: derivation der:fug-phi-from-z (Hệ số hoạt áp từ thể tích) {lean="none: hiệu của hai tích phân của các đại lượng đo được; mô hình là vật lí"}
Lấy một mol khí thực và một mol khí lí tưởng ở cùng nhiệt độ, và tăng áp suất của cả hai thêm $\mathrm{d}p'$:
$$ \mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p', \qquad \mathrm{d}\mu_\text{lí tưởng} = \frac{RT}{p'}\,\mathrm{d}p'. $$
Lấy hai vế trừ cho nhau, rồi cộng lại từ một áp suất rất bé $p_0$ đến áp suất $p$:
$$ \left[\mu - \mu_\text{lí tưởng}\right]_{p} - \left[\mu - \mu_\text{lí tưởng}\right]_{p_0} = \int_{p_0}^{p}\left(V_\mathrm{m} - \frac{RT}{p'}\right)\mathrm{d}p'. $$
Bây giờ cho $p_0$ tiến đến không. Ở đó, chất khí nào cũng là lí tưởng, nên dấu ngoặc thứ hai tiến đến không. Còn dấu ngoặc thứ nhất? Theo @eq:fug-fugacity và công thức lí tưởng, nó là $RT\ln(f/p^\circ) - RT\ln(p/p^\circ) = RT\ln\phi$. Chia cho $RT$:
$$ \ln\phi = \int_0^p\left(\frac{pV_\mathrm{m}}{RT} - 1\right)\frac{\mathrm{d}p'}{p'}, $$ {#eq:fug-phi}
trong đó $pV_\mathrm{m}/(RT)$ được lấy ở áp suất $p'$.

*Nhưng khoan.* Trong công thức có $1/p'$, mà ta lại bắt đầu từ không. Tích phân có lớn lên vô hạn không? Không. Dấu ngoặc cũng tiến đến không, và @eq:fug-virial-p cho biết tiến thế nào: nó là $Bp'/(RT)$. Vậy hàm dưới dấu tích phân bắt đầu ở $B/(RT)$, một con số bình thường.

*Ở áp suất thấp*, nó ở yên tại đó, và diện tích là một hình chữ nhật:
$$ \ln\phi \approx \frac{Bp}{RT}. $$ {#eq:fug-phi-b}

*Một phép thử.* Với khí lí tưởng, dấu ngoặc bằng không ở mọi nơi, nên $\phi = 1$ và $f = p$.
:::

Nói bằng lời: hãy vẽ xem chất khí lệch khỏi lí tưởng bao nhiêu, chia cho áp suất, rồi lấy diện tích cho đến áp suất của bạn. @fig:fug-area làm việc ấy cho carbon dioxide.

::: figure fig:fug-area {fig=p3-08-fugacity-area width=1 interactive=fugacity-area}
Carbon dioxide ở 320 K. Ở trên: hàm dưới dấu tích phân, và diện tích đến 50 bar. Ở dưới: $\phi$, tức là e luỹ thừa diện tích ấy. Diện tích nằm dưới đường số không, nên $\phi$ nhỏ hơn 1 [@nistgas2026].
:::

::: example ex:fug-phi (Carbon dioxide ở 50 bar, bốn cách)
$T = 320$ K, nên $RT = 26{,}61$ L bar/mol. Ở 50 bar, $\phi$ lớn bao nhiêu?

- *Với các hằng số của van der Waals.* $B = b - a/(RT) = 0{,}0428 - 3{,}66/26{,}61 = -0{,}0947$ L/mol. Khi ấy $\ln\phi = -0{,}0947 \times 50/26{,}61 = -0{,}178$, và $\phi = 0{,}837$. Giá trị $B$ này là do tính ra, không phải đo được.
- *Với độ dốc đo được.* $B = -0{,}1045$ L/mol [@nistgas2026] cho $\ln\phi = -0{,}196$ và $\phi = 0{,}822$.
- *Với diện tích.* Bảng các thể tích và @eq:fug-phi cho $\ln\phi = -0{,}2106$ và $\phi = 0{,}810$. Đây là giá trị nên tin.
- *Với phương trình Peng-Robinson.* Phần dẫn giải kế tiếp cho $\phi = 0{,}794$.

Vậy $f = 0{,}810 \times 50 = 40{,}5$ bar. Áp kế chỉ 50, còn trong $\mu$, chất khí chỉ được tính là 40,5.
:::

Cả bốn cách đều nhất trí ở điều chính: tại 50 bar, một phần năm bị hụt đi. Còn tại 10 bar? Ở đó $\phi$ là 0,96 tại 320 K. Ở 25 °C và 10 bar, nitơ có 0,998, và bạn có thể bỏ qua nó. Quy tắc cho công việc hằng ngày là thế này: *hãy hỏi xem chất khí còn cách lúc hoá lỏng bao xa*, rồi hãy quyết định.

## Từ một phương trình trạng thái {#sec:fug-phi-equation}

Một bảng số có một hàng cho mỗi áp suất. Còn một phương trình như của Peng và Robinson thì cho $p$ ứng với một thể tích, chứ không cho thể tích ứng với một $p$. Vì thế ta lật diện tích ấy nằm nghiêng.

::: derivation der:fug-phi-from-v (Hệ số hoạt áp từ một phương trình trạng thái) {lean="none: đổi biến trong một tích phân và tách phân thức, làm bằng tay"}
Trong @eq:fug-phi, hãy nhân với $RT$. Hai phần dưới dấu tích phân là $V_\mathrm{m}\,\mathrm{d}p$ và $RT\,\mathrm{d}p/p$. Trong các công thức của $\phi$, ta viết $z$ thay cho $pV_\mathrm{m}/(RT)$.

*Phần thứ nhất.* Theo quy tắc đạo hàm của tích, $V_\mathrm{m}\,\mathrm{d}p = \mathrm{d}(pV_\mathrm{m}) - p\,\mathrm{d}V_\mathrm{m}$. Tại áp suất không, $pV_\mathrm{m}$ là $RT$.

*Phần thứ hai.* $p = zRT/V_\mathrm{m}$, nên $\mathrm{d}p/p = \mathrm{d}z/z - \mathrm{d}V_\mathrm{m}/V_\mathrm{m}$. Tại áp suất không, $z = 1$ và thể tích lớn vô hạn.

Ghép hai phần lại:
$$ RT\ln\phi = pV_\mathrm{m} - RT - RT\ln z - \int_\infty^{V_\mathrm{m}}\left(p - \frac{RT}{V}\right)\mathrm{d}V. $$ {#eq:fug-phi-v}
Bây giờ đặt @eq:fug-peng-robinson vào. Phần có $RT$ cho $RT\ln\big((V_\mathrm{m}-b)/V_\mathrm{m}\big)$. Với lực hút, hãy tách mẫu số thành hai thừa số, $V^2 + 2bV - b^2 = \big(V + (1+\sqrt2)b\big)\big(V + (1-\sqrt2)b\big)$. Khi ấy
$$ \frac{1}{V^2+2bV-b^2} = \frac{1}{2\sqrt2\,b}\left[\frac{1}{V+(1-\sqrt2)b} - \frac{1}{V+(1+\sqrt2)b}\right], $$
và mỗi mảnh cho một logarit. Gom mọi số hạng lại rồi chia cho $RT$:
$$ \ln\phi = z - 1 - \ln\frac{p(V_\mathrm{m}-b)}{RT} - \frac{a}{2\sqrt2\,bRT}\,\ln\frac{V_\mathrm{m}+(1+\sqrt2)b}{V_\mathrm{m}+(1-\sqrt2)b}. $$ {#eq:fug-phi-pr}

*Thử bằng số.* Với carbon dioxide ở 320 K và 50 bar, phương trình có $a = 3{,}820$ L² bar/mol², $b = 0{,}02667$ L/mol, $V_\mathrm{m} = 0{,}4013$ L/mol và $z = 0{,}7541$. Ba số hạng là $-0{,}2459$; $+0{,}3510$ và $-1{,}9036 \times 0{,}1767 = -0{,}3364$. Tổng là $-0{,}2313$, nên $\phi = 0{,}794$.
:::

Cũng công thức ấy có sẵn một món quà. Đặt thể tích của chất lỏng vào, bạn được $\phi$ của *chất lỏng*. Chất lỏng cũng có hoạt áp. Trên đoạn nằm ngang của Andrews, chất lỏng và chất khí có cùng $\mu$, nên chúng có cùng $f$. Để tìm áp suất sôi, máy tính không đếm ô. Nó thay đổi $p$ cho đến khi hai $\phi$ khớp nhau.

## Một bản đồ, và bốn chất khí nóng {#sec:fug-hot-gases}

Nhờ định luật các trạng thái tương ứng, bạn không phải tính lại từ đầu cho mỗi chất khí. @fig:fug-phi-map có $\phi$ cho các phân tử tròn, với cả hai trục tính bằng đơn vị tới hạn.

::: figure fig:fug-phi-map {fig=p3-08-phi-map width=1}
$\phi$ của một chất khí có $\omega = 0$, theo phương trình Peng-Robinson. Hãy tìm nhiệt độ và áp suất của bạn theo đơn vị tới hạn. Với argon, methane và nitơ, số bạn đọc được hơi thấp: thấp hơn từ 2 đến 4 phần trăm ở áp suất tới hạn, và từ 5 đến 6 phần trăm ở áp suất gấp ba lần thế.
:::

Hãy đọc nó từ trái sang phải: ở áp suất thấp, $\phi$ là 1. Ở gần nhiệt độ tới hạn, nó tụt nhanh. Trên khoảng ba lần nhiệt độ tới hạn, nó ở sát 1 rồi vượt lên trên 1.

Và bây giờ ta đến lò. @fig:fug-four-gases có bốn chất khí ở 450 °C, nhiệt độ mà các nhà máy làm ra ammonia.

::: figure fig:fug-four-gases {fig=p3-08-phi-of-four-gases width=1}
$\phi$ của bốn chất khí tinh khiết ở 723 K. Nitơ và hydrogen ở trên 1, ammonia ở dưới [@nistgas2026].
:::

Bạn còn nhớ lựa chọn của mình không? Một mol nitơ ở 450 °C và 300 bar có $pV_\mathrm{m}/(RT) = 1{,}133$. Nó cần *nhiều* chỗ hơn phần định luật cho nó, nhiều hơn 13 phần trăm. Ở 723 K, nitơ ở rất xa phía trên nhiệt độ Boyle 325 K của nó. Các phân tử quá nhanh nên không giữ được nhau, và kích thước của chúng là điều đáng kể. Nếu bạn nghĩ đến cái ống của Andrews và viết "ít hơn" thì bạn không lẻ loi đâu, và ở đó $B$ mang dấu ngược lại.

$\phi$ của nó là 1,137. Vậy nitơ ở 300 bar đẩy như một khí lí tưởng ở 341 bar, còn ammonia ở 300 bar chỉ đẩy như ở 276 bar. Cả hai chỗ lệch ấy đều có lợi cho nhà máy. Các chất khí ban đầu đẩy mạnh hơn, và sản phẩm đẩy yếu hơn. Nhờ đó được thêm bao nhiêu ammonia là câu hỏi của Chương 13.

@fig:fug-in-words có cả con đường của mục này trong ba bước.

::: figure fig:fug-in-words {fig=p3-08-corrected-pressure-in-words width=1}
Từ thể tích đến thế hoá học. Thể tích thì đo được, còn $\mu$ thì không.
:::

::: check chk:fug-phi
1. Trong @fig:fug-check-phi, chất khí nào có $\phi > 1$ ở áp suất của đường nét đứt? Chất khí nào có $\phi < 1$? Với chất khí thứ ba, bạn phải nhìn hai lần.
2. Một chất khí có $B = -50$ cm³/mol ở 300 K. Ở 10 bar, $\phi$ là bao nhiêu?
3. Tại một áp suất, $pV_\mathrm{m}/(RT)$ của một chất khí đúng bằng 1. Tại đó $\phi$ có bằng 1 không?
4. Chất lỏng và chất khí nằm cạnh nhau ở 48,6 bar. Chất khí có $f = 35$ bar. $f$ của chất lỏng là bao nhiêu?
:::

::: figure fig:fug-check-phi {fig=p3-08-check-phi width=0.9}
Cho @chk:fug-phi. Ba chất khí ở cùng một nhiệt độ. Diện tích giữa mỗi đường và đường số không, cho đến đường nét đứt, sẽ quyết định.
:::

Trong lò phản ứng, ammonia không bao giờ tinh khiết. Các phân tử của nó bay giữa nitơ và hydrogen, và chịu tác dụng của tất cả. Ở đó, $\phi$ của ammonia có còn như thế không?
