---
title: Ai trả tiền cho độ cong?
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/01-who-pays-for-the-curve.md
source_hash: e2df8ccf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bong bóng xà phòng trôi qua căn phòng. Màng của nó muốn nhỏ lại, và bên ngoài không có gì giữ nó. Vì sao bong bóng không co lại đến hết? Bên trong hẳn phải có cái gì đẩy ngược lại. Lực đẩy ấy mạnh bao nhiêu, và nó liên quan gì đến kích thước?

## Lớn thêm một bước {#sec:crv-one-step-larger}

Chúng ta bắt đầu với một quả cầu chất lỏng trong không khí, vì nó chỉ có một mặt. Khoan hỏi áp suất từ đâu mà có. Hãy hỏi nó trả được cho cái gì.

::: figure fig:crv-look-here-first {fig=p8-02-look-here-first width=1}
Một quả cầu chất lỏng bán kính $r$ lớn thêm một lớp vỏ mỏng dày $\mathrm{d}r$. Hãy nhìn lớp vỏ trước. Nó là thể tích mới, và mặt ngoài của nó rộng hơn mặt cũ một chút.
:::

Hãy cho quả cầu ở @fig:crv-look-here-first nhận thêm một ít chất lỏng qua một ống mảnh, chậm đến mức lúc nào mọi thứ cũng cân bằng. Bán kính của nó tăng từ $r$ lên $r + \mathrm{d}r$. Có hai điều xảy ra, và điều nào cũng có giá của nó.

Thể tích tăng thêm lớp vỏ. Lớp vỏ có diện tích $4\pi r^2$ và bề dày $\mathrm{d}r$, nên $\mathrm{d}V = 4\pi r^2\,\mathrm{d}r$. Bên trong quả cầu là áp suất $p_\text{in}$. Nó đẩy bề mặt ra ngoài. Bên ngoài là áp suất $p_\text{out}$, và nó đẩy ngược lại. Phần còn lại dành cho bề mặt là công $(p_\text{in} - p_\text{out})\,\mathrm{d}V$. (Chỉ số in là bên trong, out là bên ngoài.)

Diện tích cũng tăng. Trước đó nó là $4\pi r^2$. Độ dốc của biểu thức này là $8\pi r$, nên $\mathrm{d}A = 8\pi r\,\mathrm{d}r$. Mỗi mét vuông tốn $\gamma$ (Chương 1), nên phần diện tích mới tốn $8\pi\gamma r\,\mathrm{d}r$.

::: figure fig:crv-work-in-area-out {fig=p8-02-work-in-area-out width=1}
Hoá đơn cho một bước nhỏ. Bên trái là công mà áp suất thêm sinh ra. Bên phải là giá của phần diện tích mới. Khi cân bằng, hai thanh dài bằng nhau.
:::

Không có ai khác trả tiền. Vậy hai bên của @fig:crv-work-in-area-out bằng nhau:

$$ (p_\text{in} - p_\text{out})\,4\pi r^2\,\mathrm{d}r = 8\pi\gamma r\,\mathrm{d}r. $$ {#eq:crv-bill}

Hãy chia cho $4\pi r^2\,\mathrm{d}r$. Phần còn lại thật ngắn.

::: theorem thm:crv-laplace (Áp suất trong một quả cầu) {lean="none: một cân bằng công trong vật lí; bước từ thể tích và diện tích đến bán kính là một dòng giải tích"}
Bên trong một quả cầu chất lỏng bán kính $r$, áp suất cao hơn bên ngoài
$$ \Delta p = p_\text{in} - p_\text{out} = \frac{2\gamma}{r}. $$ {#eq:crv-laplace}
Nó được gọi là **áp suất Laplace**. Trong tập này, $\Delta p$ luôn là bên trong trừ bên ngoài, và bên trong là phía mà mặt cong lõm về phía ấy.
:::

Thomas Young đưa ra các lí lẽ năm 1804, không dùng kí hiệu toán học, và Pierre-Simon Laplace đưa ra phép tính năm 1806 [@maxwell1911]. Cả hai đều hỏi vì sao nước leo lên trong ống mảnh. Chúng ta sẽ đến với những cái ống của họ ở Chương 3.

*Cách thứ hai.* Hãy cắt quả cầu làm đôi trong đầu, và hỏi cái gì giữ nửa trên với nửa dưới. Áp suất thêm đẩy hai nửa rời nhau. Nó tác dụng lên mặt cắt, một hình tròn có diện tích $\pi r^2$, nên lực đẩy là $\Delta p\,\pi r^2$. Bề mặt giữ hai nửa lại. Nó bị cắt dọc theo một đường dài $2\pi r$, nên lực kéo của nó là $2\pi r\gamma$. Khi cân bằng, $\Delta p\,\pi r^2 = 2\pi r\gamma$, và ta lại được $\Delta p = 2\gamma/r$. Cách thứ nhất dùng năng lượng, cách thứ hai dùng lực. Chúng phải khớp nhau, vì $\gamma$ là cả hai.

Hãy nhìn lại cách thứ hai một lần nữa. Lực đẩy tỉ lệ với $r^2$, còn lực kéo tỉ lệ với $r$. Một quả cầu nhỏ có nhiều đường viền quanh một mặt cắt nhỏ. Vì thế nó cần áp suất cao để giữ hai nửa cách nhau. Độ cong không có sức mạnh nào của riêng nó. Nó chỉ định tỉ số giữa đường viền và mặt cắt.

## Hãy đếm các mặt {#sec:crv-count-the-faces}

::: figure fig:crv-two-faces-or-one {fig=p8-02-two-faces-or-one width=1}
Ba quả cầu. Một giọt có nước bên trong và một mặt. Một bọt khí trong nước có khí bên trong và một mặt. Một bong bóng xà phòng trong không khí có khí ở trong và khí ở ngoài, và ở giữa là một cái màng có hai mặt.
:::

Phép tính không hỏi trong quả cầu có gì. Một bọt không khí trong cốc nước có một mặt, giống như một giọt, và @eq:crv-laplace đúng cho nó mà không cần sửa gì. Bây giờ chỗ có áp suất cao là khí.

Một bong bóng xà phòng có hai mặt, như @fig:crv-two-faces-or-one cho thấy. Hãy đi từ không khí bên ngoài, qua màng, vào không khí bên trong. Ở mặt ngoài, áp suất tăng $2\gamma/r$. Ở mặt trong, nó lại tăng $2\gamma/r$ nữa. Màng mỏng, nên hai mặt có bán kính gần như nhau:

$$ \Delta p_\text{bubble} = \frac{4\gamma}{r}. $$ {#eq:crv-soap-bubble}

(Chỉ số bubble là bong bóng.)

::: example ex:crv-drop-pressure (Áp suất trong một giọt nhỏ)
Ở 25 °C, áp suất trong một giọt nước cao hơn không khí quanh nó bao nhiêu, nếu giọt có bán kính 1,0 mm, 1,0 µm và 10 nm?

*Giọt thứ nhất.* $\Delta p = 2\gamma/r = 2\times\qty{0.0720}{N/m}/(\qty{1.0e-3}{m}) = \qty{144}{Pa}$. Như thế là ít. Một lớp nước sâu 15 mm cũng ép chừng ấy.

*Các giọt kia.* Bán kính nhỏ đi một nghìn lần, nên áp suất cao gấp một nghìn lần: $\qty{1.44e5}{Pa}$, tức 1,4 bar. Với 10 nm ta được $2\times0{,}0720/(1{,}0\times10^{-8}) = \qty{1.44e7}{Pa}$, tức 144 bar.

*Như thế có nhiều không?* Một thợ lặn chịu thêm 1,4 bar ở độ sâu 15 m, và thêm 144 bar ở 1,5 km. Nước trong một giọt 10 nm chịu ép như nước ở biển sâu, mà không có gì ép lên nó ngoài chính bề mặt của nó.

*Cách thứ hai.* Lấy giọt 1,0 µm và đếm năng lượng. Nó có diện tích $4\pi r^2 = \qty{1.26e-11}{m^2}$, và diện tích này tốn $\gamma A = \qty{9.05e-13}{J}$. Thể tích của nó là $\qty{4.19e-18}{m^3}$. Giá cho mỗi mét khối là $\gamma A/V = 3\gamma/r = \qty{2.16e5}{J/m^3}$, và một jun trên mỗi mét khối là một pascal. Áp suất bằng hai phần ba của số này, 1,44 bar. (Hai phần ba, vì diện tích tăng theo thể tích như $A\propto V^{2/3}$.)
:::

::: figure fig:crv-pressure-against-radius {fig=p8-02-pressure-against-radius width=1 interactive=crv-pressure-against-radius}
Áp suất thêm trong một quả cầu theo bán kính của nó. Cả hai trục đi theo luỹ thừa của mười. Một đường dành cho giọt nước hoặc bọt khí trong nước ở 25 °C, đường kia dành cho bong bóng xà phòng với 25,0 mN/m. Đường nét đứt là áp suất của không khí.
:::

Ở @fig:crv-pressure-against-radius, cứ sang phải một bậc thì các đường xuống một bậc. Chỗ chúng cắt áp suất của không khí là chỗ độ cong bắt đầu quan trọng với những vật thường ngày. Với nước, chỗ ấy ở 1,4 µm. Vậy một giọt mưa chẳng biết gì nhiều về áp suất của mình, còn một giọt sương vừa ra đời thì sống chung với nó.

## Ai thắng ở cái khoá? {#sec:crv-who-wins}

Bây giờ chúng ta trả lời được câu hỏi mở đầu. Một bong bóng nhỏ và một bong bóng lớn nằm ở hai đầu một cái ống, và cái khoá giữa chúng mở ra.

::: example ex:crv-bubbles (Hai bong bóng và một cái khoá)
Dung dịch xà phòng có sức căng 25,0 mN/m [@maxwell1911]. Một bong bóng có bán kính 1,0 cm và cái kia 3,0 cm. Không khí đi theo chiều nào?

*Bong bóng nhỏ.* $\Delta p = 4\gamma/r = 4\times\qty{0.0250}{N/m}/(\qty{0.010}{m}) = \qty{10}{Pa}$.

*Bong bóng lớn.* $\Delta p = 4\times0{,}0250/0{,}030 = \qty{3.3}{Pa}$.

*Chiều đi.* Không khí đi từ chỗ áp suất cao đến chỗ áp suất thấp, nên nó đi từ bong bóng nhỏ sang bong bóng lớn. Chênh lệch chỉ có 6,7 Pa. Nó bằng sức ép của một lớp nước 0,7 mm. Nhưng không có gì cản nó, và bong bóng nhỏ càng nhỏ thì càng thổi mạnh.

*Cách thứ hai.* Hãy đếm diện tích. Cho bong bóng nhỏ nhập hết vào bong bóng lớn. Áp suất nhỏ như thế hầu như không nén được không khí, nên các thể tích cộng lại: $r^3 = 1^3 + 3^3 = 28$, và $r = \qty{3.04}{cm}$. Diện tích lúc trước tỉ lệ với $1^2+3^2 = 10$, và lúc sau với $3{,}04^2 = 9{,}2$. Bề mặt nhỏ lại, nên đây là đường xuống dốc.
:::

Năm 1890, C. V. Boys cho những người nghe ở London xem điều này. Ông nói: "Bong bóng nhỏ khép lại và thổi phồng bong bóng lớn" [@boyscv1890]. Ông còn đo áp suất trong một bong bóng bằng một ống mảnh uốn cong có nước bên trong. Khi bong bóng rộng gấp đôi, mức nước chênh chỉ còn một nửa.

Chuyện kết thúc thế nào? Bong bóng nhỏ không mất hẳn. Khi nó nhỏ hơn nửa quả cầu ở đầu ống, nó lại dẹt dần, và bán kính của nó *tăng*. Dòng khí dừng lại khi cái chỏm còn lại có cùng bán kính với bong bóng lớn. Hai bán kính bằng nhau, hai áp suất bằng nhau: đó là cân bằng. Còn kích thước thì khác nhau hết mức có thể.

::: figure fig:crv-wall-between-two {fig=p8-02-wall-between-two width=1}
Hai bong bóng xà phòng bán kính 1 cm và 2 cm chạm nhau, cắt qua chính giữa. Vách giữa chúng phồng vào bong bóng lớn.
:::

Cũng định luật ấy vẽ ra cái vách ở @fig:crv-wall-between-two. Áp suất trong bong bóng nhỏ cao hơn, nên nó đẩy vách vào bong bóng lớn. Vách cũng là một cái màng có hai mặt, và nó giữ phần chênh lệch:

$$ \frac{4\gamma}{r_\text{wall}} = \frac{4\gamma}{r_1} - \frac{4\gamma}{r_2} \qquad\text{nên}\qquad \frac1{r_\text{wall}} = \frac1{r_1} - \frac1{r_2}. $$ {#eq:crv-wall}

(Chỉ số wall là cái vách.) Với 1 cm và 2 cm, công thức cho $1/r_\text{wall} = 1 - \tfrac12 = \tfrac12$ trên mỗi xentimét, tức bán kính 2,0 cm. Nếu hai bong bóng bằng nhau thì vế phải bằng 0. Khi ấy bán kính lớn vô hạn, và vách phẳng. Bạn có thể nhìn thấy tất cả những điều này trong bọt trên nước rửa bát mà không cần chạm vào: bong bóng lớn có những cái vách mà bong bóng nhỏ đã đẩy lõm vào.

## Ba cách nhìn một mặt cong {#sec:crv-three-views}

::: figure fig:crv-three-views-curve {fig=p8-02-three-views-curve width=1}
Ba cách nhìn cùng một sự thật. Bên trái là điều mắt thấy, ở giữa là một hàng cong các phân tử kéo nhau, bên phải là định luật. Các phân tử vẽ to hơn thật rất nhiều.
:::

Ở giữa @fig:crv-three-views-curve, mỗi phân tử của bề mặt kéo hai láng giềng của nó. Trong một hàng thẳng, hai lực kéo nằm trên một đường và triệt tiêu nhau. Trong một hàng cong, chúng không nằm trên một đường. Một phần nhỏ của cả hai hướng vào trong. Hàng càng cong thì phần này càng lớn. Tất cả những phần nhỏ ấy cùng ép lên chất lỏng, và đó là $\Delta p$. Đây là con đường thứ ba đến cùng một định luật, nhìn từ các phân tử.

::: check chk:crv-three-bubbles
1. @fig:crv-check-three-bubbles vẽ ba quả cầu. Hãy xếp áp suất thêm của chúng từ thấp đến cao. Nước có 72 mN/m và dung dịch xà phòng 25 mN/m.
2. Một bọt khí nổi lên trong cốc và rộng ra. Áp suất Laplace của nó thay đổi thế nào?
3. Có người nói: "Bong bóng to có nhiều không khí, nên áp suất của nó cao." Trong câu này điều gì đúng, điều gì sai?
4. Hai bong bóng bằng nhau nằm ở hai đầu một cái ống có khoá đóng. Khoá mở ra. Vì sao chúng *không* ở yên như thế được lâu?
:::

::: figure fig:crv-check-three-bubbles {fig=p8-02-check-three-bubbles width=0.85}
Ba quả cầu cho câu 1: một giọt nước và hai bong bóng xà phòng.
:::
