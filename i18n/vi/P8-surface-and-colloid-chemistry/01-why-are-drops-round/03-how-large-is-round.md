---
title: Tròn thì lớn đến đâu?
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/03-how-large-is-round.md
source_hash: 8495e93c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một giọt nhỏ trên cái bàn đánh sáp là một quả cầu. Một vũng nước trên chính cái bàn ấy thì dẹt. Không ai thay nước, cũng không ai thay bàn. Cái đã thay đổi là kích thước. Ở đâu đó giữa hai trường hợp phải có một độ dài mà tại đó tròn chuyển thành dẹt. Chúng ta tính được nó.

## Ít bề mặt nhất với một thể tích cho trước {#sec:dro-least-edge}

Hãy lấy một thể tích nước và tưởng tượng cho nó sáu hình dạng. Cả sáu đều chứa cùng một lượng. Mỗi hình có bao nhiêu bề mặt?

::: figure fig:dro-same-volume-six-shapes {fig=p8-01-same-volume-six-shapes width=1}
Bề mặt của sáu vật có cùng thể tích. Quả cầu có giá trị 1. Tính toán.
:::

Trong @fig:dro-same-volume-six-shapes, quả cầu thắng. Nửa quả cầu cần thêm 19 phần trăm, khối lập phương 24 phần trăm, cái que dài 73 phần trăm. Một cái đĩa có bề ngang gấp mười lần bề dày cần nhiều hơn gấp đôi. Chứng minh rằng *không* hình nào thắng được quả cầu là việc khó, dù ai nghe câu ấy cũng tin ngay. Chúng ta nhận nó từ các nhà toán học.

::: figure fig:dro-cube-costs-24-percent {fig=p8-01-cube-costs-24-percent width=1}
Một khối lập phương và một quả cầu có cùng thể tích. Các góc của khối lập phương nhô ra khỏi quả cầu, còn phần giữa các mặt của nó nằm bên trong quả cầu.
:::

@fig:dro-cube-costs-24-percent cho thấy khối lập phương thua ở đâu. Các góc của nó vươn ra xa mà chỉ chứa được ít thể tích. Hãy ấn các góc vào và đẩy các mặt phồng ra, mỗi bước như thế bạn tiết kiệm được một ít bề mặt. Nước tự làm việc ấy, và làm rất nhanh, vì nó chảy được.

Hai giọt chạm nhau cũng thế. Hai giọt bằng nhau có bán kính $r$ thì có bề mặt $2\times4\pi r^2$. Một giọt do chúng nhập lại có thể tích gấp đôi, nên bán kính chỉ gấp $2^{1/3}=1{,}26$ lần. Bề mặt của nó là $1{,}59\times4\pi r^2$. Một phần năm bề mặt đã mất đi. Đó là lí do các giọt chạm nhau thì nhập làm một, và là lí do việc ngược lại cần công.

## Một lít nước chia thành giọt {#sec:dro-a-litre-in-drops}

Cần bao nhiêu công? Đây là lời đáp cho câu hỏi ở đầu chương.

Một quả cầu đường kính $d$ có bề mặt $\pi d^2$ và thể tích $\tfrac16\pi d^3$. Bề mặt ứng với mỗi đơn vị thể tích là

$$ \frac{A}{V} = \frac{\pi d^2}{\tfrac16\pi d^3} = \frac6d. $$ {#eq:dro-area-per-volume}

$d$ nhỏ thì bề mặt nhiều. Ta không cần đến số giọt.

::: example ex:dro-litre (Một lít nước thành sương)
Bề mặt của 1,00 L nước chia thành những giọt 1 mm, 10 µm và 1 µm là bao nhiêu, và nó tốn bao nhiêu ở 25 °C?

*Giọt 1 µm.* $A = 6V/d = 6\times\qty{1.00e-3}{m^3}/(\qty{1e-6}{m}) = \qty{6.0e3}{m^2}$. Đó là một thửa ruộng vuông có cạnh 77 m. Cái giá là $\gamma A = \qty{0.0720}{J/m^2}\times\qty{6.0e3}{m^2} = \qty{4.3e2}{J}$.

*Các cỡ khác.* Bề mặt đi theo $1/d$. Những giọt 10 µm có 600 m² và tốn 43 J. Những giọt 1 mm có 6 m² và tốn 0,43 J.

*Cách thứ hai, cho giọt 1 µm.* Một giọt có thể tích $\qty{5.24e-19}{m^3}$, nên có $1{,}91\times10^{15}$ giọt. Mỗi giọt có bề mặt $\qty{3.14e-12}{m^2}$. Tích của hai số lại là $\qty{6.0e3}{m^2}$.

*So sánh.* Cả lít nước gom thành một quả cầu chỉ có $\qty{0.048}{m^2}$. Chừng ấy tốn 3,5 mJ, và ta có thể bỏ qua.
:::

Một lít nước nặng 9,8 N. Với 430 J, bạn nâng được nó lên 44 m. Chữ cái đúng là D. Nếu bạn chọn một chữ cái ứng với độ cao nhỏ hơn thì cũng không phải chỉ mình bạn, vì mỗi mét vuông tốn ít đến thế. Mấu chốt là 6000 mét vuông.

Hãy đặt cạnh đó một phép so sánh thứ hai. Cũng 430 J ấy chỉ làm lít nước ấm lên 0,10 °C. So với nhiệt của một ấm nước thì ngay cả đám sương này cũng rẻ. Bề mặt là chuyện lớn trong cơ học và là chuyện nhỏ khi nói về nhiệt. Cả hai câu đều đúng, và trong tập này chúng ta cần cả hai.

## Trọng lượng muốn nó dẹt {#sec:dro-weight-wants-it-flat}

Bây giờ hãy đặt giọt nước lên bàn. Cái bàn này thuộc loại mà nước không hề làm ướt. Giọt nước có hai mong muốn. Bề mặt của nó muốn một quả cầu. Trọng lượng của nó muốn nằm thấp hết mức có thể, và như thế là một tấm rộng và mỏng.

Mong muốn nào mạnh hơn? Gọi bán kính quả cầu là $r$. Trọng lượng vào khoảng $\rho g r^3$, và giọt có thể hạ thấp xuống chừng $r$. Vậy trọng lượng có thể thu về một năng lượng khoảng $\rho g r^4$. Để có hình mới, bề mặt phải trả khoảng $\gamma r^2$. Đem chia hai số cho nhau:

$$ \frac{\text{trọng lượng}}{\text{bề mặt}} \approx \frac{\rho g r^4}{\gamma r^2} = \frac{\rho g r^2}{\gamma} = \left(\frac{r}{l_\mathrm{c}}\right)^2 \qquad\text{với}\qquad l_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}}. $$ {#eq:dro-weight-against-edge}

Độ dài $l_\mathrm{c}$ là **độ dài mao dẫn**. Mọi điều về chất lỏng đều nằm trong nó. Một giọt nhỏ hơn $l_\mathrm{c}$ nhiều thì tròn. Một giọt lớn hơn nhiều thì dẹt. Với nước ở 25 °C, ta được

$$ l_\mathrm{c} = \sqrt{\frac{\qty{0.0720}{N/m}}{\qty{997}{kg/m^3}\times\qty{9.81}{m/s^2}}} = \qty{2.71e-3}{m} = \qty{2.71}{mm}. $$

Đó là độ dài mà chúng ta đi tìm. Nó nằm giữa giọt nước và vũng nước, và không ai phải thử mới biết.

::: example ex:dro-bond (Bốn giọt trên bàn)
Hãy tính $(r/l_\mathrm{c})^2$ cho những giọt nước đường kính 1, 2, 5 và 10 mm ở 25 °C. Bán kính là một nửa đường kính.

*Với 1 mm:* $(0{,}50/2{,}71)^2 = 0{,}034$. Trọng lượng không làm được gì mà mắt bạn thấy.

*Với 2 mm:* $(1{,}00/2{,}71)^2 = 0{,}14$. Giọt là một quả cầu có cái chân nhỏ và phẳng.

*Với 5 mm:* $(2{,}50/2{,}71)^2 = 0{,}85$. Trọng lượng và bề mặt mạnh ngang nhau. Giọt trông như cái bánh bao.

*Với 10 mm:* $(5{,}00/2{,}71)^2 = 3{,}4$. Trọng lượng đã thắng.
:::

::: figure fig:dro-round-to-flat {fig=p8-01-round-to-flat width=1 interactive=dro-round-to-flat}
Những giọt nước trên một cái bàn mà nước không hề làm ướt, nhìn từ bên cạnh. Con số là đường kính của giọt nếu nó là một quả cầu. Tính cho 25 °C.
:::

Trong @fig:dro-round-to-flat, bạn thấy sự chuyển đổi ấy diễn ra. (Trên màn hình, bạn hãy tự kéo kích thước.) Từ 1 đến 5 mm, giọt vừa cao lên vừa rộng ra. Sau đó nó ngày càng chỉ lan sang ngang. Giọt 5 mm cao 3,7 mm, giọt 10 mm cao 5,3 mm, còn giọt 20 mm chỉ cao 5,7 mm. Một vũng nước lớn hơn thì rộng hơn chứ không cao hơn. Vì sao lại là chiều cao này?

## Chiều cao của một vũng nước {#sec:dro-height-of-a-puddle}

Một vũng nước rộng là một tấm phẳng dày $h$. Chúng ta hỏi nó tốn bao nhiêu, rồi để nó tự chọn. Thể tích $V$ đã cho sẵn, nên tấm nước phủ lên bàn một diện tích $V/h$. Trên một cái bàn mà nước không hề làm ướt, mặt dưới tốn bằng mặt trên. Vậy bề mặt tốn $2\gamma V/h$. Với một vũng rộng thì phần viền rất nhỏ, và chúng ta bỏ qua nó. Điểm giữa của tấm nước nằm ở độ cao $h/2$, nên trọng lượng của nó ứng với năng lượng $\rho g V\,h/2$. Tính cho mỗi đơn vị thể tích, ta được

$$ \frac{G}{V} = \frac{2\gamma}{h} + \frac{\rho g h}{2}. $$ {#eq:dro-puddle-cost}

Phần thứ nhất muốn một tấm cao với ít diện tích. Phần thứ hai muốn một tấm thấp. Tổng nhỏ nhất ở chỗ độ dốc bằng 0:

$$ -\frac{2\gamma}{h^2} + \frac{\rho g}{2} = 0 \qquad\text{nên}\qquad h = 2\sqrt{\frac{\gamma}{\rho g}} = 2\,l_\mathrm{c}. $$

::: theorem thm:dro-capillary-length (Tròn hay dẹt) {lean="none: so sánh hai kích thước, với một tấm phẳng thay cho hình dạng thật"}
Với một giọt bán kính $r$, tỉ số giữa trọng lượng và bề mặt vào khoảng $(r/l_\mathrm{c})^2$, với độ dài mao dẫn
$$ l_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}}. $$ {#eq:dro-capillary-length}
Một giọt có $r\ll l_\mathrm{c}$ là một quả cầu. Một vũng rộng trên cái bàn mà chất lỏng không hề làm ướt có chiều cao $2l_\mathrm{c}$, dù thể tích của nó là bao nhiêu.
:::

Với nước, $2l_\mathrm{c}$ là 5,4 mm. Các giọt trong @fig:dro-round-to-flat dừng ở 5,7 mm. Hình ấy tính từ phương trình đầy đủ của hình dạng và không biết gì về tấm nước của chúng ta, nên nó là cách thứ hai để đến con số này. Tấm nước thấp hơn 5 phần trăm, vì chúng ta đã bỏ phần viền ra ngoài. Viền giữ vũng nước lại chặt thêm một chút, và vũng càng rộng thì càng ít chịu ảnh hưởng của viền. Trên một cái bàn thật, vũng nước thấp hơn thế, vì nước có làm ướt bàn phần nào. Chương 3 đưa góc vào công thức.

::: figure fig:dro-capillary-length-ladder {fig=p8-01-capillary-length-ladder width=1}
Độ dài mao dẫn của sáu chất lỏng trên Trái Đất và của nước trên Mặt Trăng. Tính từ sức căng và khối lượng riêng. Số liệu từ [@webbook2026], [@jasper1972] và [@maxwell1911], riêng cho Mặt Trăng từ [@nssdcmoon2026].
:::

Đây có phải một độ dài riêng của nước không? @fig:dro-capillary-length-ladder nói là không. Nitơ có 1,1 mm, các chất lỏng cháy được có chừng 1,7, thuỷ ngân có 1,9. Sức căng của thuỷ ngân gấp bảy lần của nước, nhưng khối lượng riêng của nó gấp hơn mười ba lần. Hai điều gần như bù trừ nhau, và căn bậc hai còn làm phần chênh lệch nhỏ hơn nữa. *Chất lỏng nào cũng tròn khi giọt nhỏ hơn một milimét và dẹt khi nó lớn hơn một xentimét.* Trên Mặt Trăng, trọng lượng chỉ còn một phần sáu, và nước có 6,7 mm. Ở đó một giọt to bằng hạt dẻ vẫn còn gần như tròn.

Bây giờ thì quả cầu của Plateau trở nên dễ hiểu. Trong chất lỏng bao quanh, dầu không còn trọng lượng nào đáng kể. Trong @eq:dro-capillary-length, khối lượng riêng $\rho$ thật ra là *hiệu* giữa bên trong và bên ngoài. Với một giọt trong không khí, bạn có thể quên không khí đi. Với dầu trong bể của nó, hiệu ấy tiến về 0, và $l_\mathrm{c}$ dài ra bao nhiêu tuỳ bạn. Khi ấy, một quả cầu đầy cả bàn tay bạn cũng vẫn là quả cầu nhỏ.

## Một giọt đang rơi trông thế nào {#sec:dro-falling-drop}

Trong truyện tranh, giọt nước có cái đầu nhọn ở trên. Máy ảnh thì thấy gì?

::: figure fig:dro-drop-in-free-fall {fig=p8-01-drop-in-free-fall width=1}
Những giọt mưa 1, 3 và 6 mm đang rơi, vẽ cùng một tỉ lệ. Đường nét đứt là quả cầu có cùng thể tích. Tỉ số chiều cao và chiều rộng tính từ các phép đo mưa ở Hàn Quốc [@kim2016]. Cái đáy phẳng vẽ theo lời mô tả.
:::

Một giọt mưa nhỏ là một quả cầu. Giọt lớn thì dẹt ở đáy, như cái bánh bao, và dù ở cỡ nào nó cũng không có đuôi [@wikipediarain2026]. Trong mưa ở Hàn Quốc, một máy ảnh cho thấy tỉ số chiều cao và chiều rộng là 0,97 với giọt 1 mm, 0,86 với giọt 3 mm và 0,65 với giọt 6 mm [@kim2016].

Vì sao một giọt đang rơi lại dẹt? Nó có nằm trên bàn đâu. Nhưng nó đã thôi nhanh dần từ lâu, nên phải có cái gì đỡ trọng lượng của nó. Đó là không khí thổi vào mặt dưới của nó. Đối với giọt nước, điều này gần giống như một cái bàn, nên vẫn độ dài ấy quyết định. Giọt 1 mm nhỏ hơn $l_\mathrm{c}$ nhiều, còn giọt 6 mm thì lớn hơn.

Bây giờ bạn cũng nói được chuyện gì xảy ra với cái đuôi của một giọt khi nó đứt khỏi vòi nước. Cái đuôi là một mẩu mảnh, có nhiều bề mặt mà chứa ít nước. Nó quá đắt, và bề mặt kéo nó vào. Nhanh đến mức nào? Từ khối lượng riêng, kích thước và sức căng chỉ ghép được một thời gian duy nhất, $\sqrt{\rho r^3/\gamma}$, và với $r=2$ mm thì đó là một phần trăm giây.

::: figure fig:dro-check-rain-tear {fig=p8-01-check-rain-tear width=0.85}
Giọt mưa trên bản đồ thời tiết. Dùng cho câu hỏi dưới đây.
:::

::: check chk:round-or-flat
1. Giọt nước trong @fig:dro-check-rain-tear sai ở đâu? Hãy trả lời với chữ "bề mặt".
2. Một lít nước được chia thành những giọt 1 mm. Bạn cắt mỗi giọt thành những giọt nhỏ hơn, cỡ 0,1 mm. Bề mặt tăng lên bao nhiêu lần?
3. Giọt P có đường kính 0,5 mm, giọt Q có 30 mm. Cả hai nằm trên một cái bàn mà chúng không làm ướt. Giọt nào cao hơn 5 mm? Giọt nào tròn?
4. Một chất lỏng có sức căng của hexane và khối lượng riêng của thuỷ ngân. (Chúng tôi không biết chất lỏng nào như thế.) Độ dài mao dẫn của nó dài hơn hay ngắn hơn của hexane?
:::
