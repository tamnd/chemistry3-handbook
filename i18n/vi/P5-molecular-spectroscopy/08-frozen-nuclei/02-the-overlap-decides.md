---
title: Phần xen phủ quyết định
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/02-the-overlap-decides.md
source_hash: 3dd3dd2a
translator: agent:vi-2026-12
reviewed_by: ""
---

Mũi tên của mục trước bắt đầu ở một điểm. Nhưng liên kết của một phân tử không có một độ dài duy nhất. Ở trạng thái thấp nhất, các độ dài của nó là một đám mây, và chính đám mây này là lí do khiến có nhiều dải chứ không phải một.

## Hai đám mây và một tích {#sec:fcp-two-clouds}

Một trạng thái của cả phân tử có hai phần. Một hàm nói các electron ở đâu, với một khoảng cách $R$ đã cho giữa các hạt nhân. Hàm thứ hai nói mỗi khoảng cách có xác suất bao nhiêu. Chúng ta viết nó là $\chi(R)$, và bình phương của nó là đám mây của liên kết. Với mức thấp nhất của một lò xo, nó có hình chuông (@der:vib-bell). Với một mức mang số $v$, nó bằng 0 ở $v$ chỗ, và nó cao nhất gần hai đầu của lượt đung đưa.

Chương 2 nói rằng ánh sáng cần một moment lưỡng cực chuyển mức, tức là một tích phân trên trạng thái trên, lưỡng cực và trạng thái dưới. Hãy đặt cả hai phần vào, và tích phân tách ra.

::: derivation der:fcp-split (Tích phân tách ra) {lean="none: tích của hai tích phân, đúng khi phần electron ít thay đổi trên bề rộng của một đám mây"}
Các electron tạo ra lưỡng cực của bước nhảy. Trước hết hãy tính nó với các hạt nhân bị giữ ở khoảng cách $R$. Kết quả là một con số cho mỗi $R$, và chúng ta gọi nó là $\mu(R)$. Khi ấy còn lại các hạt nhân:
$$ \mu_{v'v''} = \int \chi_{v'}(R)\,\mu(R)\,\chi_{v''}(R)\,\mathrm{d}R. $$
Đám mây của trạng thái dưới rộng vài picômét. Trên quãng ngắn này, $\mu(R)$ hầu như không đổi, nên chúng ta đưa nó ra ngoài tích phân:
$$ \mu_{v'v''} \approx \mu \int \chi_{v'}\,\chi_{v''}\,\mathrm{d}R = \mu\,\langle v'|v''\rangle. $$ {#eq:fcp-split}
:::

Thừa số thứ nhất, $\mu$, giống nhau cho mọi dải trong dãy. Nó nói bước nhảy của electron, xét toàn bộ, mạnh đến đâu. Thừa số thứ hai là *phần xen phủ* của hai đám mây thuộc về hai thung lũng khác nhau. Các hạt nhân đứng đợi với đám mây cũ $\chi_{v''}$ của chúng. Thung lũng mới chìa ra những trạng thái $\chi_{v'}$ của nó, và hỏi từng trạng thái: trong ngươi có bao nhiêu phần của đám mây cũ?

::: law law:fcp-overlap (Độ mạnh của một dải) {evidence=xp:fcp-iodine-in-a-cell concept=franck-condon-principle lean="none: một định luật tự nhiên, từ sự xen phủ của hai trạng thái của các hạt nhân"}
Trong một dãy dải thuộc về một bước nhảy của electron, diện tích của dải từ $v''$ đến $v'$ tỉ lệ với bình phương của phần xen phủ, $\lvert\langle v'|v''\rangle\rvert^2$. Con số này là *trọng số* của dải.
:::

Tốc độ chuyển mức có bình phương của một moment lưỡng cực chuyển mức (lí do nằm ở @law:ope-shares), nên phần xen phủ cũng vào với bình phương của nó. Muốn làm chính xác thì mỗi diện tích còn có thêm một thừa số là số sóng. Trong một dãy hẹp, thừa số ấy gần như giống nhau cho mọi dải, và chúng ta bỏ nó ra.

@fig:fcp-clouds cho thấy cái tích ấy làm việc ở iodine. Trạng thái trên với $v' = 0$ nằm tít bên ngoài, ở 302 pm. Đám mây cũ chấm dứt trước 285 pm. Hai cái không bao giờ gặp nhau, nên dải này thiếu. Trạng thái $v' = 5$ vươn vào sâu hơn, và vẫn chưa tới. Trạng thái $v' = 20$ vào đến tận đám mây cũ, và ở đó hai cái xen phủ nhau.

::: figure fig:fcp-clouds {fig=p5-08-clouds-that-overlap width=1}
Đám mây thấp nhất của iodine, màu xanh lục lam, và ba trạng thái của thung lũng trên, bằng 0 ở 0, 5 và 20 chỗ. Tính từ các hằng số trong bảng. Chỉ trạng thái cuối cùng gặp đám mây ấy.
:::

Ở tít bên ngoài, trạng thái $v' = 20$ có nhiều đồi và nhiều thung lũng. Chúng không được tính, vì đám mây cũ không có ở đó. Cái được tính là ngọn đồi cuối cùng của nó ở bên trái, phía trên bức tường trong. Đây lại chính là mũi tên của mục trước: phần xen phủ lớn với những mức mà *bức tường* của chúng đứng ở nơi các hạt nhân đang đợi.

## Các phần của một đám mây {#sec:fcp-sum}

Các trạng thái khác nhau của cùng một thung lũng vuông góc với nhau, và gộp lại thì chúng dựng được bất kì đám mây nào (@sec:ope-angle-counts). Vì vậy đám mây cũ là một tổng của các trạng thái trên, và các trọng số là phần góp của từng trạng thái.

::: law law:fcp-sum-is-one (Các trọng số cộng lại bằng một) {lean="none: độ dài của một mũi tên không phụ thuộc vào các trục; một phát biểu dành cho giai đoạn Lean"}
Tính trên tất cả các trạng thái của thung lũng trên, trọng số của các dải từ một trạng thái dưới cộng lại bằng một:
$$ \sum_{v'} \lvert\langle v'|v''\rangle\rvert^2 = 1. $$ {#eq:fcp-sum}
Các trạng thái nằm trên chỗ chấm dứt của cái thang cũng được tính, nếu thung lũng có chỗ chấm dứt.
:::

Định luật này nói một điều về ánh sáng. Khi thung lũng trên dời chỗ, độ mạnh của bước nhảy không lớn lên và cũng không nhỏ đi. Nó chỉ được *chia ra* theo cách khác. Một dải mạnh trở thành mười dải yếu, và tổng giữ nguyên.

## Ba độ dời {#sec:fcp-three-shifts}

Bây giờ hãy lấy phân tử đơn giản nhất cho thấy điều này. Cả hai thung lũng là những lò xo cứng như nhau. Thung lũng trên bị dời đi $\Delta R$. @fig:fcp-three-shifts có ba trường hợp, và @fig:fcp-slide cho bạn đi qua tất cả các trường hợp.

::: figure fig:fcp-three-shifts {fig=p5-08-three-shifts-three-bands width=1}
Hai lò xo cùng loại và các dải từ trạng thái thấp nhất. Từ trái sang phải, độ dời bằng 0, bằng 2 và bằng 5 lần bề rộng $\sigma$ của đám mây. Tính ra cho một mô hình.
:::

*Không dời.* Hai thung lũng có cùng những trạng thái. Mỗi trạng thái vuông góc với tất cả các trạng thái khác, nên chỉ còn lại một phần xen phủ, 0 với 0. Phổ có một dải mạnh.

*Dời ít.* Các dải đầu tiên chia nhau độ mạnh.

*Dời nhiều.* Dãy dài. Nó bắt đầu yếu, có dải lớn nhất ở đâu đó giữa dãy, và kết thúc yếu.

Điều này trả lời câu hỏi lúc đầu. Khi liên kết dài ra nhiều hơn hẳn bề rộng đám mây của nó, có nhiều dải, và những dải gần giữa dãy mạnh gần như nhau.

::: definition def:fcp-progression (Dãy dao động) {concept=vibrational-progression}
Một **dãy dao động** là một dãy dải thuộc về một bước nhảy của electron và bắt đầu ở cùng một mức dao động. Các dải trong dãy khác nhau ở số bậc dao động của trạng thái cuối. Các khoảng cách trong dãy là các bậc của thung lũng *trên*.
:::

::: figure fig:fcp-slide {fig=p5-08-slide-the-valley width=1 interactive=slide-the-valley}
Hãy dời thung lũng trên và nhìn các trọng số. Bộ đếm cho thấy tổng của chúng. Trong sách in, bạn thấy ba vị trí.
:::

## Trung bình bao nhiêu bậc? {#sec:fcp-mean}

Với hai lò xo như nhau, các trọng số có một dạng đơn giản, và nó phụ thuộc vào một con số, số bậc trung bình $\bar v$.

::: derivation der:fcp-mean (Số bậc trung bình) {lean="none: một năng lượng chia cho một bậc, với hai lò xo như nhau"}
Trước bước nhảy, trung bình thì liên kết ở độ dài nghỉ của nó. Sau bước nhảy, độ dài nghỉ mới cách đó $\Delta R$, và lò xo giữ năng lượng $\tfrac12k_\mathrm{f}\,\Delta R^2$, ngoài nửa bậc đã có sẵn. Một bậc đáng giá $\hbar\omega$. Vậy số bậc trung bình là
$$ \bar v = \frac{\tfrac12k_\mathrm{f}\,\Delta R^2}{\hbar\omega}. $$
Đám mây của trạng thái thấp nhất có bề rộng $\sigma$, là độ lệch chuẩn của nó, với $\sigma^2 = \hbar/(2m_\mathrm{r}\omega)$ (@sec:vib-never-sharp). Với $k_\mathrm{f} = m_\mathrm{r}\omega^2$, điều này cho
$$ \bar v = \left(\frac{\Delta R}{2\sigma}\right)^2. $$ {#eq:fcp-mean}
:::

Chỉ có độ dời *đo bằng bề rộng của đám mây* là đáng kể. Độ dời 7 pm là lớn với iodine, vì đám mây của iodine có $\sigma = 3{,}5$ pm. Nó sẽ là nhỏ với hydrogen, có 8,7 pm. Nhiều cuốn sách viết $S$ cho số trung bình này và gọi nó là thừa số Huang-Rhys.

::: law law:fcp-poisson (Các trọng số của hai lò xo như nhau) {lean="none: sự xen phủ của một hình chuông với các trạng thái của một lò xo bị dời; bài kiểm tra nó bằng tổng và bằng số trung bình"}
Với hai lò xo cứng như nhau, trọng số của dải từ trạng thái thấp nhất đến trạng thái $v$ là
$$ P_v = \mathrm{e}^{-\bar v}\,\frac{\bar v^{\,v}}{v!}. $$ {#eq:fcp-poisson}
:::

Những con số này là bạn cũ của thống kê. Chúng nói một việc hiếm xảy ra $v$ lần với xác suất bao nhiêu, khi trung bình nó xảy ra $\bar v$ lần, và chúng mang tên Poisson. Chúng tôi không dẫn chúng ra ở đây. Bài @exr:fcp-two-gauss làm việc ấy cho hai dải đầu tiên. Nhưng chúng ta kiểm tra được chúng. Tổng trên mọi $v$ là $\mathrm{e}^{-\bar v}\cdot\mathrm{e}^{\bar v} = 1$, đúng như định luật vừa rồi đòi hỏi.

::: example ex:fcp-mean-one (Trung bình một bậc)
Cho $\bar v = 1$. *Năm dải đầu tiên mạnh đến đâu?* Thừa số $\mathrm{e}^{-1}$ là 0,368. Vậy
$$ P_0 = \qty{0.368}{}, \quad P_1 = \qty{0.368}{}, \quad P_2 = \frac{\qty{0.368}{}}{2} = \qty{0.184}{}, \quad P_3 = \frac{\qty{0.368}{}}{6} = \qty{0.061}{}, \quad P_4 = \frac{\qty{0.368}{}}{24} = \qty{0.015}{}. $$

*Nhìn lại.* Năm số cộng lại được 0,996, nên hầu như không còn gì cho phần còn lại. Hai dải đầu tiên bằng nhau. Nói chung, $P_{v+1}/P_v = \bar v/(v+1)$. Các dải lớn dần chừng nào $v + 1$ còn nhỏ hơn số trung bình, rồi chúng nhỏ dần. Vì vậy dải mạnh nhất ở gần $v = \bar v$.
:::

::: figure fig:fcp-weights {fig=p5-08-weights-add-to-one width=1}
Các trọng số khi số bậc trung bình là 0,5; 1; 3 và 8. Cả bốn bộ cột có cùng một tổng độ dài.
:::

## Hãy hỏi electron xem nó đã làm gì {#sec:fcp-what-it-did}

Bây giờ hãy đọc định luật theo chiều ngược lại. Nhà hoá học thấy một dải, chứ không thấy thung lũng. Một dải mạnh và sau đó chẳng còn mấy: liên kết không đổi. Một dãy dài: liên kết đổi nhiều. Vậy hình dạng của một dải nói cho biết electron đã làm gì cho liên kết trước khi nó ra đi (@fig:fcp-bonding-or-not).

::: figure fig:fcp-bonding-or-not {fig=p5-08-bonding-or-not width=1}
Electron đã làm gì, liên kết ra sao khi electron ấy ra đi, và dãy dải trông thế nào. Các ví dụ là những ion của nitơ, với các độ dài trong bảng, và các trọng số tính cho hai lò xo như nhau.
:::

Bảng có ba trạng thái của ion $\ce{N2+}$. Ở mỗi trạng thái, một electron khác đã ra đi. Ở một trạng thái, liên kết dài hơn trong $\ce{N2}$ 7,7 pm, ở một trạng thái nó dài hơn 1,9 pm, và ở một trạng thái nó *ngắn* hơn 2,3 pm [@huberherzberg2026]. Chỉ trạng thái đầu có một dãy thật sự. Quyển P1 đã dùng chính ba độ dài này để hỏi từng electron xem nó đã làm gì (@lab:mag-spectra). Chương 11 của quyển này sẽ xem chính các dải ấy.

Kèm theo là một lời nhắc. @eq:fcp-mean có bình phương của độ dời. Một dãy dải nói *rằng* liên kết đã đổi, và đổi bao nhiêu, nhưng không nói đổi về phía nào. Muốn biết điều đó, cần một thứ khác: bậc của dãy, nhỏ hơn khi liên kết yếu hơn, hoặc các vạch quay (Chương 5).

::: check chk:fcp-which-electron
@fig:fcp-check-which cho thấy ba dải của một phân tử do chúng tôi tự nghĩ ra. Ở mỗi dải, một electron khác ra đi.

1. Electron nào làm ít nhất cho liên kết?
2. Electron nào làm liên kết đổi nhiều nhất?
3. Ở một dải, các bậc *lớn hơn* bậc của phân tử lúc nghỉ. Electron này đã làm gì?
:::

::: figure fig:fcp-check-which {fig=p5-08-check-which-electron width=0.95}
Dành cho câu hỏi. Các dải và các bậc của chúng là do chúng tôi tự nghĩ ra. Phân tử lúc nghỉ có bậc 2000 cm⁻¹.
:::
