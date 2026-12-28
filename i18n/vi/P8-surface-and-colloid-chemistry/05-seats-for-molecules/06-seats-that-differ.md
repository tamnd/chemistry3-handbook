---
title: Những chỗ ngồi khác nhau
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/06-seats-that-differ.md
source_hash: 91ea6da2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn nhân chứng đã nói rằng các chỗ ngồi của than không giống nhau. *Đường cong trông thế nào khi một số chỗ tốt hơn những chỗ khác?*

## Chỗ tốt nhất có khách trước {#sec:sts-strong-first}

Hãy nhìn một bề mặt thật từ bên cạnh (@fig:sts-strong-first). Trên phần phẳng, một phân tử chạm một bức tường. Ở một bậc, nó chạm hai. Trong một lỗ hẹp, quanh nó chỗ nào cũng là tường. Bức tường nào cũng hút. Vì thế sự giữ khác nhau từ chỗ này sang chỗ khác, và các phân tử rất kén chỗ: ở áp suất thấp, gần như mọi phân tử ở lại đều ngồi ở những chỗ tốt nhất.

::: figure fig:sts-strong-first {fig=p8-05-strong-seats-first width=1}
Ba chỗ trên một chất rắn. Một phân tử chạm càng nhiều tường thì được giữ càng mạnh.
:::

Lấy trường hợp đơn giản nhất: hai loại chỗ ngồi. Mỗi loại tuân theo Langmuir với $K$ riêng của nó, và hai lượng giữ được cộng lại (@fig:sts-two-kinds):
$$ n = n_1\,\frac{K_1p}{1+K_1p} + n_2\,\frac{K_2p}{1+K_2p}. $$ {#eq:sts-two-kinds}

::: figure fig:sts-two-kinds {fig=p8-05-two-kinds-of-seats width=1}
Một ít chỗ mạnh và nhiều chỗ yếu, với những con số do chúng tôi đặt ra. Tổng bắt đầu dốc, uốn sớm rồi đi lên trong một quãng dài.
:::

Hãy so tổng này với các điểm của butane trong @fig:sts-butane-points. Dạng của chúng giống nhau: đầu dốc, uốn sớm và lên lâu. Vì vậy, chúng tôi đưa @eq:sts-two-kinds qua 45 điểm ở 298 K. Nụ cười gần như biến mất, và $R^2$ là 0,999. Còn các chỗ ngồi thì sao? Có 7,7 mmol/g chỗ mạnh và 74 mmol/g chỗ yếu. Con số thứ hai là vô lí. Một gam than sẽ phải giữ 4,3 g butane.

Điều này đáng để dừng lại. Chúng ta đã thêm hai con số tự do, và phép khớp tốt lên, như mọi phép khớp. Nhưng các điểm dừng ở 2,2 bar, và ở đó các chỗ yếu còn lâu mới đầy. Trong số liệu không có gì cho biết có bao nhiêu chỗ yếu. *Một phép khớp tốt hơn không phải là một bức tranh đúng hơn.*

## Nhiều loại chỗ ngồi {#sec:sts-power}

Bây giờ hãy nghĩ không phải đến hai loại, mà đến cả một đám đông, từ tốt đến kém. Ở mỗi áp suất, có một loại nào đó vừa đúng đầy một nửa. Khi bạn tăng áp suất, đến lượt loại kế tiếp. Lượng giữ được cứ lên mãi và không bao giờ kết thúc. Trên giấy có hai trục logarit, một đường cong như vậy thường gần với một đường thẳng trong một khoảng rộng.

::: definition def:sts-freundlich (Luật luỹ thừa của Freundlich) {lean="none: một công thức mô tả số liệu"}
**Đường đẳng nhiệt Freundlich** mô tả lượng giữ được bằng một luỹ thừa của áp suất,
$$ n = k_\mathrm{F}\,p^{b}, \qquad 0 < b < 1. $$ {#eq:sts-freundlich}
Ở đây $p$ là số bar. $k_\mathrm{F}$ là lượng giữ được ở 1 bar, và $b$ là độ dốc trên hai trục logarit.
:::

Với butane ở 298 K, nó cho $n = 11{,}6\,p^{0{,}35}$ với $R^2 = 0{,}998$, và cho đến 2 bar, không điểm nào lệch quá 0,33 mmol/g. Bốn điểm cuối cao hơn nó, nhiều nhất là 0,9. Khoảng lệch điển hình là 0,24 mmol/g, còn với Langmuir là 1,0. Vậy luật luỹ thừa khớp tốt gấp bốn lần, với cùng số hằng số tự do (@fig:sts-power).

::: figure fig:sts-power {fig=p8-05-power-law width=1}
Butane ở 298 K trên hai trục logarit, cùng với luật luỹ thừa. Đường thẳng khớp tốt trong một khoảng mà áp suất tăng hơn 40 lần. Dưới 0,03 bar, các điểm rơi khỏi nó.
:::

Vậy luật luỹ thừa có phải là *chính* định luật không? Hãy nhìn hai đầu của nó. Ở áp suất cao, nó tiến ra vô cùng, mà không gam chất rắn nào giữ được một lượng vô hạn. Ở áp suất thấp, độ dốc của nó là $n/p = k_\mathrm{F}\,p^{b-1}$, và số này cũng thành vô hạn. Nhưng một bề mặt gần như trống thì không có đám đông. Ở đó mỗi phân tử tự tìm chỗ cho mình, nên lượng giữ được phải tỉ lệ với $p$, tức là có độ dốc 1 trên hai trục logarit. Ở đầu bên trái, các điểm trong @fig:sts-power đúng là ngả về hướng ấy. (Đó cũng là những điểm có sai số lớn nhất, nên chúng tôi không dựa vào chúng.)

## Một định luật và một phép khớp {#sec:sts-law-or-fit}

Chúng khác nhau ở đâu? Không phải ở $R^2$. Hãy hỏi điều gì xảy ra với các hằng số khi bạn thay đổi một thứ khác.

| Câu hỏi | Một định luật | Một phép khớp |
| ----------------------------- | --------------------------- | --------------------------- |
| Các hằng số có giữ nguyên khi bạn lấy những điểm khác không? | có | không |
| Một hằng số có ứng với một thứ mà ta đếm hay cân được bằng cách khác không? | có, các chỗ ngồi hoặc một nhiệt | không |
| Chúng có thay đổi theo nhiệt độ đúng cách lí thuyết nói không? | $n_\mathrm{m}$ giữ nguyên, và $K$ đi theo nhiệt | tuỳ lúc |
| Bạn có được đi ra ngoài khoảng đã đo không? | có, cho đến khi một giả thiết không còn đúng | không |

Phép khớp không phải là thứ xấu. Với $11{,}6\,p^{0{,}35}$, một kĩ sư tính được lượng giữ ở 0,7 bar, lệch vài phần trăm, và có thể chỉ cần đến thế. Nó trở thành lời nói dối khi người ta in hằng số của nó dưới cái tên "số chỗ ngồi".

## Giữ yếu hay liên kết thật {#sec:sts-weak-or-bond}

Trong @fig:sts-well có hai cái giếng. Chúng khác nhau đến mức mang hai cái tên (@fig:sts-weak-or-bond). Trong *hấp phụ vật lí*, phân tử còn nguyên và được giữ bằng lực giữa các phân tử. Trong *hấp phụ hoá học*, electron được dùng chung, và một liên kết mới nối phân tử, hoặc các mảnh của nó, với chất rắn.

::: figure fig:sts-weak-or-bond {fig=p8-05-weak-hold-or-bond width=1}
Năm câu hỏi để phân biệt hai kiểu. Ở hàng nào cũng có những trường hợp nằm giữa.
:::

Butane của chương này bị giữ yếu. Nó đến rồi đi, nó toả ra nhiệt chỉ hơn sự ngưng tụ một chút, và nó nhận bất kì bức tường nào gặp được. Các nguyên tử hydrogen trên thuỷ tinh của bóng đèn thì được giữ bằng liên kết. Chúng làm đầy một lớp, và ở lại cho đến khi thuỷ tinh nóng.

Hai kiểu này thường là hai bước của một chặng. Trước hết, phân tử nằm trong giếng nông. Rồi nó trèo qua ngọn đồi giữa hai giếng, vỡ ra và rơi xuống giếng sâu. Nếu ngọn đồi cao, một bề mặt lạnh giữ khí yếu, còn một bề mặt nóng giữ khí bằng liên kết. Khi ấy lượng giữ được có thể *tăng* khi nóng lên. Điều đó không trái với quy tắc của @sec:sts-always-warm. Trên bề mặt lạnh, chất khí chưa đến cân bằng.

## Từ chỗ ngồi đến tốc độ {#sec:sts-to-rates}

Bây giờ trở lại với Tập P4. Nhiều phản ứng của công nghiệp chạy trên một chất rắn. Một phân tử ngồi xuống, biến đổi trên chỗ của nó, và sản phẩm rời đi (@fig:sts-to-rates). Nếu bước biến đổi là bước chậm thì chỉ những phân tử đang ngồi mới phản ứng được, và tốc độ là $k\,\theta$.

::: figure fig:sts-to-rates {fig=p8-05-from-seats-to-rates width=1}
Ba bước trên một bề mặt. Bước ở giữa thường là bước chậm.
:::

Vậy định luật của các chỗ ngồi đứng sau những bậc phản ứng lạ trong @sec:hel-tungsten. Trên một bề mặt gần như trống, tốc độ tỉ lệ với $p$. Trên một bề mặt đầy, nó không còn phụ thuộc vào $p$. Khi có hai chất khí, @eq:sts-two-gases vào cuộc. Một chất khí ngồi quá chắc thì chiếm hết chỗ, và càng nhiều khí ấy thì phản ứng càng chậm. Tập P4 kể phần còn lại.

::: check chk:sts-differ
1. Trong @eq:sts-two-kinds, $n_1$ = 2 và $n_2$ = 8 mmol/g, $K_1$ = 50 và $K_2$ = 0,5 trên một bar. Ở 0,02 bar, lượng giữ được là bao nhiêu, và bao nhiêu phần của nó nằm trên các chỗ mạnh?
2. Với $n = 11{,}6\,p^{0{,}35}$, than giữ thêm bao nhiêu khí khi áp suất tăng gấp đôi?
3. Một chất rắn nhận một chất khí ở 200 °C, và trong chân không ở 200 °C nó chỉ trả lại một phần. Phần còn lại ra ở 500 °C. Đó là giữ yếu hay liên kết?
:::
