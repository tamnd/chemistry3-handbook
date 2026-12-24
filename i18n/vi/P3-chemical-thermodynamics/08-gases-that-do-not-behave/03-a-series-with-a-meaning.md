---
title: Một chuỗi có ý nghĩa
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/03-a-series-with-a-meaning.md
source_hash: 70536b24
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tạm quên chất lỏng. Phần lớn các chất khí bạn gặp đều ở xa trạng thái ấy: không khí trong lốp xe, khí thiên nhiên trong đường ống, nitơ trong bình. Chúng gần như lí tưởng, và bạn muốn biết gần đến mức nào.

## Năm chất khí trên một trang {#sec:fug-five-gases}

@fig:fug-five-gases có $pV_\mathrm{m}/(RT)$ của năm chất khí ở 25 °C. Khí lí tưởng thì mãi mãi ở mức 1.

::: figure fig:fug-five-gases {fig=p3-08-z-of-five-gases width=1}
Chỗ mà một chất khí chiếm so với khí lí tưởng, ở 25 °C. Bên trái là đến 100 bar, bên phải là đến 1000 bar. Carbon dioxide hoá lỏng ở 64 bar, chỗ đường của nó tụt xuống [@nistgas2026].
:::

Ở bên phải của hình, tất cả đều đi lên. Ép đủ mạnh thì chất khí nào cũng cần nhiều chỗ hơn phần định luật cho nó, vì phân tử có kích thước. Ở bên trái, mỗi chất khí có một tính nết riêng. Helium và hydrogen đi lên ngay từ bar đầu tiên. Methane chìm xuống 0,82 ở gần 160 bar rồi mới quay lên. Nitơ thì khó mà quyết định.

Nhưng hãy nhìn chỗ khởi đầu của các đường. Tất cả đều rời đi từ 1, và chúng đi *thẳng*. Ở đó, mỗi chất khí chỉ cần một con số: độ dốc.

## Độ dốc đầu tiên {#sec:fug-first-slope}

::: definition def:fug-virial (Các hệ số virial) {concept=virial-coefficient lean="none: tên của các con số trong một chuỗi; mô hình là vật lí"}
Với một chất khí ở một nhiệt độ cho trước, ta có thể viết
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{B}{V_\mathrm{m}} + \frac{C}{V_\mathrm{m}^2} + \dots $$ {#eq:fug-virial}
Các con số $B$, $C$ và tiếp theo là các **hệ số virial** thứ hai, thứ ba và tiếp theo. Chúng phụ thuộc vào chất khí và nhiệt độ, và không phụ thuộc vào áp suất. $B$ có đơn vị của thể tích mol.
:::

Ở áp suất thấp, các số hạng sau $B$ nhỏ đến mức không thấy được. Ở đó $1/V_\mathrm{m}$ gần bằng $p/(RT)$, nên
$$ \frac{pV_\mathrm{m}}{RT} \approx 1 + \frac{Bp}{RT}, \qquad V_\mathrm{m} \approx \frac{RT}{p} + B. $$ {#eq:fug-virial-p}
Dạng thứ hai là dạng nên nhớ. *Một khí thực ở áp suất thấp chiếm phần chỗ lí tưởng cộng thêm $B$.* Nếu $B$ âm thì chất khí nhỏ hơn một chút so với định luật. Và $B$ không phải là con số chỉnh cho khớp với một phỏng đoán, như $a$ và $b$. Nó là một độ dốc mà bạn đo được. @fig:fug-first-slope vẽ cách đo.

::: figure fig:fug-first-slope {fig=p3-08-first-slope-is-b width=1}
40 bar đầu tiên ở 25 °C. Các đường thẳng có độ dốc $B/(RT)$ tại áp suất không. Các điểm là giá trị đo, đã làm trơn. Carbon dioxide rời đường thẳng của nó sớm nhất [@nistgas2026].
:::

Ở 25 °C, $B$ là −123 cm³/mol cho carbon dioxide, −4,7 cho nitơ, +11,8 cho helium và +14,5 cho hydrogen, còn cho ammonia là −259 cm³/mol. Hãy so với 24 800 cm³ mà một mol có ở 1 bar. Với nitơ, định luật sai một phần năm nghìn, và với ammonia là một phần trăm.

Van der Waals nói gì về $B$?

::: derivation der:fug-b-of-waals (B từ kích thước và lực hút) {lean="none: cấp số nhân áp dụng cho một phương trình mô hình; mô hình là vật lí"}
Nhân @eq:gas-van-der-waals với $V_\mathrm{m}/(RT)$:
$$ \frac{pV_\mathrm{m}}{RT} = \frac{V_\mathrm{m}}{V_\mathrm{m}-b} - \frac{a}{RTV_\mathrm{m}} = \frac{1}{1 - b/V_\mathrm{m}} - \frac{a}{RTV_\mathrm{m}}. $$
Ở áp suất thấp, $b/V_\mathrm{m}$ nhỏ. Với $x$ nhỏ, bạn có $1/(1-x) = 1 + x + x^2 + \dots$, vì $(1-x)(1+x+x^2+\dots) = 1$. Vậy
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \left(b - \frac{a}{RT}\right)\frac{1}{V_\mathrm{m}} + \frac{b^2}{V_\mathrm{m}^2} + \dots $$
So từng số hạng với @eq:fug-virial:
$$ B = b - \frac{a}{RT}. $$ {#eq:fug-b-waals}

*Điều nó nói.* Kích thước làm $B$ dương, lực hút làm $B$ âm. Nhiệt độ cao làm lực hút kém quan trọng đi, vì $T$ đứng dưới $a$. Vậy $B$ phải tăng theo nhiệt độ và đổi dấu một lần.

*Một phép thử.* Với nitơ ở 300 K, $a = 1{,}368$ L² bar/mol² và $b = 38{,}6$ cm³/mol cho $38{,}6 - 54{,}8 = -16$ cm³/mol. Giá trị đo được là −4,4. Dấu đúng, còn độ lớn thì không.
:::

## B biết gì về hai phân tử? {#sec:fug-pair}

$B$ đi cùng với $1/V_\mathrm{m}$. Đó là một gợi ý. Xác suất để một phân tử có *một* láng giềng ở sát bên tăng theo mật độ. Xác suất để có hai láng giềng tăng theo bình phương của mật độ, và phần đó thuộc về $C$. Vậy $B$ là chuyện của các cặp, và chỉ của các cặp.

Nếu biết năng lượng $E(r)$ của hai phân tử ở khoảng cách $r$, bạn tính được $B$:
$$ B = 2\pi N_\mathrm{A}\int_0^\infty \left(1 - \mathrm{e}^{-E(r)/(k_\mathrm{B}T)}\right) r^2\,\mathrm{d}r. $$ {#eq:fug-b-pair}
Ta lấy công thức này từ tập P6, nơi nó được dẫn ra. Nhưng bạn đọc được nó. Nơi hai phân tử đẩy nhau, $E$ lớn, dấu ngoặc bằng 1, và mẩu không gian ấy cộng thêm vào $B$. Đó là chỗ không ai dùng được. Nơi chúng hút nhau, $E$ âm, dấu ngoặc nhỏ hơn 0, và mẩu không gian ấy lấy bớt đi. Càng lạnh, nó lấy đi càng nhiều. @fig:fug-pair có cả hai mặt của câu chuyện.

::: figure fig:fug-pair {fig=p3-08-pair-and-virial width=1 interactive=pair-and-virial}
Bên trái là năng lượng của hai phân tử nitơ, theo dạng Lennard-Jones với hai con số mà chúng tôi đã chỉnh cho khớp ($\varepsilon/k_\mathrm{B} = 97$ K, $\sigma = 0{,}372$ nm). Bên phải là $B$: đường cong tính từ năng lượng này bằng @eq:fug-b-pair, và các giá trị đo [@nistgas2026].
:::

Chỉ hai con số cho một cặp, và đường bên phải đi qua các điểm từ 120 K đến 1000 K, lệch không quá 2 cm³/mol. Bạn cân và ép một chất khí trong thép, rồi biết được độ sâu của cái thung lũng giữa hai phân tử mà chưa ai từng thấy chúng gặp nhau. Với một độ dốc thì thế là không tồi.

## Nóng và lạnh {#sec:fug-boyle}

@fig:fug-pull-push kể cùng chuyện ấy bằng những quả cầu. Khi lạnh, một cặp gặp nhau thì ở bên nhau một lúc, nên có ít cú va tự do vào thành hơn. Khi nóng, các phân tử bay vụt qua nhau, và chỉ còn kích thước là đáng kể.

::: figure fig:fug-pull-push {fig=p3-08-pull-or-push width=1}
Cùng một chất khí, lạnh và nóng. Lạnh: vài phân tử ở lại thành cặp một lúc, lực hút thắng, và $B$ âm. Nóng: chúng bật ra khỏi nhau, kích thước thắng, và $B$ dương. Không theo tỉ lệ: chất khí ở 1 bar thưa hơn nhiều.
:::

Giữa hai cảnh ấy có một nhiệt độ mà lực hút và kích thước bù trừ hết cho nhau. Ở đó $B = 0$, và chất khí trông như lí tưởng đến một áp suất khá cao. Nhiệt độ ấy gọi là *nhiệt độ Boyle*.

::: example ex:fug-boyle (Nitơ trông như lí tưởng ở đâu)
Đặt $B = 0$ trong @eq:fug-b-waals. Khi ấy $b = a/(RT)$, nên $T_\mathrm{B} = a/(Rb)$. Với $a = \qty{1.368}{L^2 bar/mol^2}$ và $b = \qty{0.03862}{L/mol}$ của nitơ,
$$ \frac{a}{\const[4]{R} \times b} = \qty{426}{K}. $$
Giá trị đo được là 325 K [@nistgas2026]. Phương trình cho lực hút quá mạnh, như bạn đã thấy ở 300 K.
:::

@fig:fug-boyle-table so sánh bốn chất khí.

::: figure fig:fug-boyle-table {fig=p3-08-boyle-temperatures width=0.95}
Nhiệt độ mà ở đó một chất khí trông như lí tưởng dưới áp suất thấp, theo van der Waals và theo phép đo. Nhiệt độ phòng cao hơn nó rất nhiều với helium và thấp hơn nó rất nhiều với carbon dioxide.
:::

Bây giờ @fig:fug-five-gases trở nên dễ hiểu. Ở 25 °C, helium và hydrogen ở rất xa phía trên nhiệt độ Boyle của chúng, nên các đường của chúng đi lên ngay từ đầu. Nitơ ở dưới một chút. Carbon dioxide ở dưới hàng trăm độ. Vậy "helium ngoan hơn carbon dioxide" không phải là chuyện tính nết. Nó chỉ nóng hơn, nếu đo bằng đơn vị của chính nó.

## Qua một cánh cửa hẹp {#sec:fug-throttle}

Đây là một điều bạn có thể nghe và cảm thấy. Hãy cho một chất khí chảy từ nơi áp suất cao qua một cái van hẹp, và xung quanh không có gì cho hay nhận nhiệt. Phần lớn các chất khí đi ra lạnh hơn, và những nhà máy làm không khí lỏng dùng đến điều này. Vì sao lạnh hơn? Chất khí đâu có nâng pit-tông nào, và một khí lí tưởng sẽ đi ra vẫn ấm như trước.

::: derivation der:fug-throttle (Sự tiết lưu) {lean="none: một cuốn sổ năng lượng và một hệ thức Maxwell; mô hình là vật lí"}
*Ranh giới ở đâu?* Quanh một mol khí, trên đường nó đi từ trước van đến sau van.

*Cuốn sổ.* Chất khí ở phía sau đẩy mol này vào và thực hiện công $p_1V_1$ lên nó. Mol này đẩy chất khí ở phía trước đi và thực hiện công $p_2V_2$. Không có nhiệt đi qua. Vậy $U_2 - U_1 = p_1V_1 - p_2V_2$, và $U_2 + p_2V_2 = U_1 + p_1V_1$. *Enthalpy giữ nguyên.*

*Từ $H$ đến $T$.* $H$ phụ thuộc vào nhiệt độ và áp suất:
$$ \mathrm{d}H = C_p\,\mathrm{d}T + \left(\frac{\partial H}{\partial p}\right)_T\mathrm{d}p = 0, \qquad\text{nên}\qquad \left(\frac{\partial T}{\partial p}\right)_H = -\frac{1}{C_p}\left(\frac{\partial H}{\partial p}\right)_T. $$

*Độ dốc của $H$.* Từ $\mathrm{d}H = T\,\mathrm{d}S + V_\mathrm{m}\,\mathrm{d}p$ ở $T$ không đổi, với $(\partial S/\partial p)_T = -(\partial V_\mathrm{m}/\partial T)_p$ của Chương 6:
$$ \left(\frac{\partial H}{\partial p}\right)_T = V_\mathrm{m} - T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p. $$

*Đặt khí thực vào.* Ở áp suất thấp, $V_\mathrm{m} = RT/p + B$, và độ dốc của nó theo $T$ là $R/p + \mathrm{d}B/\mathrm{d}T$. Phần lí tưởng $RT/p$ biến mất:
$$ \left(\frac{\partial T}{\partial p}\right)_H = \frac{1}{C_p}\left(T\,\frac{\mathrm{d}B}{\mathrm{d}T} - B\right). $$ {#eq:fug-throttle}

*Một phép thử.* Khí lí tưởng có $B = 0$ ở mọi nhiệt độ, và không có gì xảy ra. Nitơ ở 298 K có $B = -4{,}74$ cm³/mol, độ dốc 0,196 cm³/(mol K) và $C_p = 29{,}17$ J/(mol K). Dấu ngoặc là $58{,}4 + 4{,}7 = 63{,}1$ cm³/mol, tức là 6,31 J cho mỗi mol và mỗi bar. Chia cho $C_p$ được 0,216 K/bar. Bảng số ghi 0,215 [@nistgas2026].
:::

Nói bằng lời: khi một chất khí lạnh loãng ra, các phân tử phải trèo ra khỏi lực hút của nhau. Không ai ở ngoài trả cho việc này, nên chúng trả bằng tốc độ của mình. Từ 50 bar xuống 1 bar, nitơ ở nhiệt độ phòng mất khoảng 10 K theo cách ấy.

@fig:fug-throttle vẽ độ lớn của hiệu ứng ở mọi nhiệt độ. Với helium và hydrogen ở 25 °C, nó có dấu ngược lại. Chúng đi ra *ấm hơn*, thêm 0,06 và 0,03 K cho mỗi bar.

::: figure fig:fug-throttle {fig=p3-08-cooling-by-a-throttle width=1}
Một chất khí lạnh đi bao nhiêu sau van cho mỗi bar mà nó mất, ở gần 1 bar. Dưới đường số không, nó ấm lên. Các nhiệt độ được đánh dấu là nơi đổi dấu [@nistgas2026].
:::

Nếu muốn làm hydrogen lỏng bằng một cái van, trước hết phải dùng cách khác để làm lạnh nó xuống dưới 200 K. Với helium, phải xuống dưới 45 K.

::: check chk:fug-b
1. @fig:fug-check-sign có hai chất khí ở cùng nhiệt độ và cùng mật độ. Chất khí nào có $B$ âm?
2. Ở 100 °C, $B$ của một chất khí bằng không. Ở 50 °C nó mang dấu gì?
3. $B$ của một chất khí là −50 cm³/mol. Một mol của nó ở 1 bar nhỏ hơn khí lí tưởng bao nhiêu? Còn ở 2 bar?
4. Đường của một chất khí đi lên ngay từ bar đầu tiên. Sau một cái van, chất khí này lạnh đi hay ấm lên? Điều gì bạn nói chắc được, và điều gì chỉ là một phỏng đoán có cơ sở?
:::

::: figure fig:fug-check-sign {fig=p3-08-check-sign-of-b width=0.9}
Cho @chk:fug-b. Hai chất khí ở cùng nhiệt độ, chụp lại ở một thời điểm.
:::

Bây giờ bạn nói được một chất khí chiếm bao nhiêu chỗ. Nhưng chương trước không hỏi về chỗ. Nó hỏi về $\mu$, và ở đó áp suất đứng trong một logarit.
