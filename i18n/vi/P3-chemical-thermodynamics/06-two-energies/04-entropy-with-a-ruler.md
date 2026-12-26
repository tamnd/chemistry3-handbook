---
title: Đo entropy bằng thước
source: content/P3-chemical-thermodynamics/06-two-energies/04-entropy-with-a-ruler.md
source_hash: ea5020b5
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai thứ tự, một con số {#sec:gib-two-orders}

Nén một cốc nước với áp suất 100 bar và giữ nó ở 25 °C. Entropy của nó tăng hay giảm, và bao nhiêu? Không có dụng cụ nào đọc được entropy. Bạn có thể hứng lấy nhiệt đi ra, nhưng một mol chỉ cho 14 J, mà giữ 100 bar trong một nhiệt lượng kế thì khó. Có một cách hay hơn, và nó không cần đến nhiệt chút nào.

Hãy nghĩ đến một quả đồi. Độ dốc về phía bắc thay đổi khi bạn bước một bước sang phía đông. Độ dốc về phía đông thay đổi khi bạn bước một bước lên phía bắc. Hai độ thay đổi ấy bằng nhau, trên mọi quả đồi trơn nhẵn (@thm:var-schwarz). @fig:gib-two-orders-one-number cho thấy vì sao: cả hai đều làm từ cùng bốn độ cao.

::: figure fig:gib-two-orders-one-number {fig=p3-06-two-orders-one-number width=1}
Bốn góc của một ô nhỏ trên quả đồi. Lấy độ dốc dọc theo một cạnh trừ đi độ dốc dọc theo cạnh đối diện: cả hai cặp cạnh đều cho cùng một tổng của các độ cao.
:::

Bây giờ quả đồi là $G$, với $T$ ở phía đông và $p$ ở phía bắc. Theo @eq:gib-slopes, các độ dốc của nó đều có tên: $-S$ dọc theo $T$ và $V$ dọc theo $p$. Vậy quy tắc ấy nói về entropy và thể tích một điều mà không ai đoán ra được.

::: derivation der:gib-maxwell (Một hệ thức Maxwell)
Độ dốc của $G$ theo $T$ là $-S$. Khi $p$ thay đổi, nó thay đổi $-(\partial S/\partial p)_T$.

Độ dốc của $G$ theo $p$ là $V$. Khi $T$ thay đổi, nó thay đổi $(\partial V/\partial T)_p$.

$G$ là một hàm trạng thái, nên thứ tự không quan trọng, và hai đại lượng ấy bằng nhau:
$$ \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p. $$ {#eq:gib-maxwell-g}
Làm đúng các bước ấy với $A$ thì được
$$ \left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V. $$ {#eq:gib-maxwell-a}
:::

::: lean der:gib-maxwell
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:gib-maxwell-g và @eq:gib-maxwell-a. Nó giả sử rằng $G$ và $A$ là những hàm trạng thái có các độ dốc trong @eq:gib-slopes, và các độ dốc này thay đổi trơn tru tại trạng thái đang xét. Trên đường mà chất sôi, thể tích có bước nhảy, và ở đó hệ thức không nói gì.
:::

Một phương trình như thế gọi là một **hệ thức Maxwell**. Có bốn hệ thức, mỗi năng lượng một cái, và @fig:gib-four-relations liệt kê chúng. Hãy nhìn hai hàng đầu. Vế trái là một entropy, và không ai đo trực tiếp được nó. Vế phải là thứ mà một cái thước, một cái áp kế và một cái nhiệt kế làm được. Nói bằng lời: *cái gì nở ra khi ấm lên thì mất entropy khi bị nén.*

::: figure fig:gib-four-relations {fig=p3-06-four-relations width=1}
Bốn hệ thức và các dụng cụ cho mỗi vế. Hai hàng đầu là hai hàng có ích.
:::

Có cách nào khác để biết điều này không? Lấy một khí lí tưởng. Áp suất của nó là $nRT/V$, nên $(\partial p/\partial T)_V = nR/V$. Theo @eq:gib-maxwell-a, đó cũng là mức tăng của entropy theo thể tích. Cộng dồn từ $V_1$ đến $V_2$ thì được $nR\ln(V_2/V_1)$, chính là kết quả @eq:one-gas-entropy của Chương 4. Ở đó phải có một pit-tông, một cái bể và một con đường chậm. Ở đây chỉ cần định luật chất khí và một dòng.

## Nước dưới áp suất {#sec:gib-water-squeezed}

::: example ex:gib-water-maxwell (Nước bị nén)
**Ranh giới** bao quanh một mol nước lỏng trong bể 25 °C. Áp suất đi từ 1 đến 100 bar.

**Từ thể tích.** Một mol chiếm 18,07 cm³, và cứ mỗi kelvin nó nở thêm một phần bằng $2{,}6\times10^{-4}$ [@nistfluid2026]. Vậy
$$ \left(\frac{\partial V}{\partial T}\right)_p = \qty{18.07}{}\times\qty{2.6e-4}{} = \qty{4.7e-3}{cm^3/K}. $$
Đến 100 bar, độ dốc này hầu như không đổi. Áp suất 1 Pa nhân với 1 m³ là 1 J, nên 1 bar nhân với 1 cm³ là 0,1 J. Với 99 bar,
$$ \Delta S = -\qty{4.7e-3}{}\times99\times\qty{0.1}{} = \qty{-0.047}{J/K}. $$

**Từ bảng.** Bảng hơi nước của NIST ghi luôn entropy. Nó giảm 0,0469 J/K. Các thể tích đã nói thật.

**Nhiệt** đi vào bể là $298{,}15\times0{,}0469 = 14{,}0$ J.
:::

@fig:gib-ruler-for-entropy làm như thế cho mọi nhiệt độ từ 2 đến 60 °C. Nước ấm nở nhanh hơn nước mát, nên dưới áp suất nó cũng mất nhiều entropy hơn.

::: figure fig:gib-ruler-for-entropy {fig=p3-06-ruler-for-entropy width=1 interactive=ruler-for-entropy}
Trái: thể tích của một mol nước ở hai áp suất. Phải: entropy mà nước mất khi đi từ 1 đến 100 bar. Đường liền lấy từ các độ dốc ở bên trái, các chấm là entropy trong bảng.
:::

Có một chỗ đường này cắt mức không. Nước có thể tích nhỏ nhất ở 4 °C. Dưới nhiệt độ ấy, nước co lại khi ấm lên, nên dấu đổi ngược, và nước bị nén lại *được thêm* entropy. Ở 2 °C, từ 1 đến 100 bar, phần được thêm là 0,0028 J/K cho một mol. Con số ấy nhỏ, nhưng nó kể một chuyện ở bên trong. Trong nước lạnh vẫn còn nhiều chỗ mà mỗi phân tử giữ bốn phân tử khác ở bốn đỉnh của một tứ diện, như trong nước đá, và trật tự này chiếm nhiều chỗ. Áp suất phá vỡ một phần của nó. Thể tích giảm, và trật tự cũng giảm theo. @fig:gib-water-below-four có các con số.

::: figure fig:gib-water-below-four {fig=p3-06-water-below-four width=1}
Những độ đầu tiên, phóng to. Cho đến 4 °C, thể tích ở 1 bar giảm khi nhiệt độ tăng. Nước bị nén chỉ được thêm entropy cho đến 3 °C, vì dưới áp suất, nước có thể tích nhỏ nhất ở một nhiệt độ thấp hơn.
:::

::: example ex:gib-heated-shut-bottle (Lại chiếc chai đầy)
Tập F1 đã tìm ra rằng ở 25 °C, nước không nở ra được thì cứ mỗi kelvin áp suất tăng 5,7 bar (@ex:var-bottle). Với @eq:gib-maxwell-a, con số này có thêm một nghĩa thứ hai.

**Ranh giới** bao quanh một mol nước ở 25 °C. Nén nó thật chậm cho thể tích bớt đi một phần nghìn, tức là 0,0181 cm³. Entropy của nó thay đổi một lượng
$$ \Delta S = \qty{5.7}{bar/K}\times\qty{-0.0181}{cm^3}\times\qty{0.1}{J/(bar\,cm^3)} = \qty{-0.0103}{J/K}. $$
**Cách thứ hai.** Muốn nén nước bớt đi một phần nghìn thì cần 22 bar (@sec:var-alpha-kappa). Với độ dốc của ví dụ trước, $-4{,}7\times10^{-3}\times22\times0{,}1 = -0{,}0103$ J/K. Một con số về cái chai nóng và một con số về sự nở gặp nhau trong cùng một entropy.
:::

## Cao su: ngược lại {#sec:gib-rubber}

Bây giờ đến câu hỏi của trang mở đầu. Một miếng cao su có lực kéo $f$ và chiều dài $L$, ở chỗ mà một chất khí có áp suất và thể tích. Lực kéo làm việc theo chiều ngược lại: chất khí đẩy ra, cao su kéo vào. Vậy công đi *vào* cao su là $+f\,\mathrm{d}L$. Thể tích gần như không đổi, và ta bỏ nó đi. Năng lượng giảm khi $T$ và $f$ không đổi là $U - TS - fL$, và hai độ dốc của nó cho

$$ \left(\frac{\partial S}{\partial f}\right)_T = \left(\frac{\partial L}{\partial T}\right)_f. $$ {#eq:gib-maxwell-rubber}

Vế phải là câu hỏi của trang mở đầu: một quả nặng cố định, một miếng cao su ấm lên, và một chiều dài. Vế trái là một câu hỏi về entropy: nó ra sao khi bạn kéo mạnh hơn?

@fig:gib-rubber-chains trả lời cho vế trái. Cao su làm từ những mạch dài. Một mạch cuộn lại có rất nhiều hình dạng, còn một mạch bị kéo căng thì chỉ có ít. Vậy entropy giảm khi lực kéo tăng, và do đó chiều dài phải giảm khi nhiệt độ tăng. Cao su ấm lên thì *ngắn đi*. Quả nặng đi lên, như @fig:gib-rubber-warm-and-cold cho thấy. Nếu bạn đã viết như thế ở trang đầu thì bạn đã đúng. Còn nếu bạn viết "nó đi xuống, vì vật ấm lên thì dài ra" thì bạn quen với dây thép và đường ray. Ở @fig:gib-metal-wire-is-other, một sợi dây thép đứng cạnh miếng cao su.

::: figure fig:gib-rubber-chains {fig=p3-06-rubber-chains width=1}
Các mạch của cao su, đây đó buộc vào nhau. Khi không có lực kéo, chúng cuộn lại theo vô số cách. Khi bị kéo căng, chúng chỉ còn ít cách hơn.
:::

::: figure fig:gib-rubber-warm-and-cold {fig=p3-06-rubber-warm-and-cold width=0.85}
Một hình vẽ, không phải bài thực hành: cao su mang một quả nặng cố định, khi lạnh và khi ấm. Tỉ số giữa hai chiều dài là tỉ số Joule đã tìm ra giữa 1 °C và 50 °C với quả nặng lớn nhất của ông.
:::

James Joule đã đo vào năm 1859 [@joule1884, p. 436]. Một miếng cao su lưu hoá treo trong nước, bên dưới có các quả nặng. Hai cây kim cắm trong đó cách nhau 4 inch khi không có gì kéo. Với lực kéo của 42 pound, chúng cách nhau 8,70 inch ở 1,1 °C và 8,02 inch ở 50 °C. Với 7 pound, miếng cao su cũng ngắn đi, nhưng ít hơn nhiều.

::: figure fig:gib-metal-wire-is-other {fig=p3-06-metal-wire-is-other width=1}
Miếng cao su của Joule dưới sáu lực kéo. Đường nào cũng đi xuống, và kéo càng mạnh thì xuống càng dốc. Trên cùng quãng ấy, một sợi dây thép bị kéo sẽ dài thêm sáu phần vạn, ít hơn bề dày của nét vẽ.
:::

Bài báo của ông còn nhiều hơn thế. Ông cũng kéo nhanh chính miếng cao su ấy, với một cặp nhiệt điện ở bên trong, và nó ấm lên: 0,137 °C với 42 pound [@joule1884, p. 434]. Thí nghiệm thứ nhất có thước mà không có nhiệt. Thí nghiệm thứ hai có nhiệt mà không có thước. Hệ thức nói rằng hai bên phải khớp với nhau.

::: example ex:gib-joule-rubber (Thử một hệ thức Maxwell bằng số đo thật)
**Ranh giới** bao quanh phần cao su giữa hai cây kim. Khối lượng của nó là 31,4 g, và Joule thấy rằng muốn 1 g ấm thêm 1 °C thì cần 1,74 J. Cả miếng là 54,5 J/K.

**Từ cái thước.** Độ dốc của sáu đường, tính bằng phần nghìn inch cho mỗi độ, là $-1{,}3$; $-1{,}7$; $-2{,}6$; $-6{,}5$; $-11{,}0$ và $-13{,}9$ cho 7, 14, 21, 28, 35 và 42 pound. Theo @eq:gib-maxwell-rubber, entropy giảm một lượng bằng diện tích dưới các độ dốc này. Từ 14 đến 42 pound, mỗi bước 7 pound,
$$ -7\times(\qty{0.85}{}+\qty{2.6}{}+\qty{6.5}{}+\qty{11.0}{}+\qty{6.95}{})\times10^{-3} = -\qty{0.195}{}, $$
tính bằng pound nhân inch cho mỗi kelvin. Một pound nhân một inch là 0,113 J, nên $\Delta S = \qty{-0.0220}{J/K}$. Ở 7,8 °C, nếu kéo chậm và trong một cái bể, cao su sẽ cho đi $280{,}95\times0{,}0220 = 6{,}2$ J.

**Từ cái nhiệt kế.** Joule làm nhanh, nên 6,2 J ở lại trong cao su và làm nó ấm lên: $6{,}2/54{,}5 = 0{,}11$ °C. Ông đọc được 0,138 °C giữa 14 và 42 pound.
:::

Cái thước báo trước 0,11 °C, còn cặp nhiệt điện tìm ra 0,14. Dấu đúng, cỡ đúng, và còn thiếu một phần năm. Với thứ cao su cứ dãn từ từ ngay trước mắt mình, kết quả ấy là được. Và khác với bảng hơi nước, đây là hai thí nghiệm riêng biệt. William Thomson, về sau là Huân tước Kelvin, đã nói trước với Joule cái thước sẽ cho thấy gì.

::: example ex:gib-rubber (Cao su lí tưởng)
Có một mô hình chỉ tính đến hình dạng của các mạch và không tính năng lượng nào giữa chúng. Nó cho lực kéo
$$ f = C\,T\left(\lambda - \frac{1}{\lambda^2}\right), $$ {#eq:gib-ideal-rubber}
trong đó $\lambda$ là chiều dài chia cho chiều dài khi không có lực kéo, và $C$ thuộc về miếng cao su. Ta nhận công thức này mà chưa chứng minh; tập P9 sẽ suy ra nó. Lực kéo tỉ lệ với $T$, giống như áp suất của chất khí.

**Phép thử.** Với 42 pound của Joule ở 1,1 °C, $\lambda = 8{,}698/4 = 2{,}175$ và dấu ngoặc bằng $2{,}175 - 0{,}211 = 1{,}964$. Ở 50 °C, dấu ngoặc phải bằng $1{,}964\times274{,}25/323{,}15 = 1{,}667$, và giá trị này ứng với $\lambda$ bằng 1,93. Vậy hai cây kim phải xích lại còn 7,7 inch. Joule đọc được 8,02.
:::

Mô hình nói "ngắn đi 1,0 inch", thiên nhiên nói "0,7 inch". Mô hình nắm đúng lí do, nhưng nó bỏ qua chuyện các mạch thật còn hút nhau, và chuyện một chất rắn ấm lên thì nở ra một chút.

::: check chk:gib-ruler
1. @fig:gib-check-which-relation có ba câu hỏi về entropy. Dụng cụ nào trả lời câu nào?
2. Ở nhiệt độ không đổi, entropy của một chất khí tăng hay giảm khi áp suất tăng? Hãy trả lời bằng @eq:gib-maxwell-g.
3. Ở một nhiệt độ nào đó, một chất không nở ra cũng không co lại. Tăng áp suất thêm một chút thì entropy của nó ở đó ra sao?
4. Miếng cao su đang căng được thả ra thật nhanh. Nó ấm lên hay lạnh đi?
:::

::: figure fig:gib-check-which-relation {fig=p3-06-check-which-relation width=0.85}
Ba câu hỏi và bốn dụng cụ, cho câu tự kiểm tra ở trên.
:::
