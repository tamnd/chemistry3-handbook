---
title: Nước đi trong giấy
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/06-water-walks-in-paper.md
source_hash: 6e318ca7
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhúng góc của một tờ khăn giấy vào nước trà. Vệt nâu chạy lên ngay trước mắt bạn. Sau một phút, nó chậm lại, và sau mười phút bạn không chắc nó còn đi không. Trong giấy và trong nước trà chẳng có gì thay đổi. Vì sao nó hụt hơi?

## Lực kéo giữ nguyên, đường đi dài ra {#sec:wtn-a-way-that-grows}

::: figure fig:wtn-paper-from-near {fig=p8-03-paper-from-near width=1}
Nhìn từ gần, giấy là một tấm nỉ gồm những sợi dẹt. Nước đi trong các khe giữa các sợi, và đường đi của nó quanh co. Để ước lượng lần đầu, chúng ta lấy những ống thẳng thay vào.
:::

Hãy coi tờ giấy là nhiều ống mảnh xếp cạnh nhau, và đặt chúng nằm ngang để khỏi phải tính trọng lượng. Ở đầu vệt nước, mặt nước lõm. Nó kéo bằng áp suất $2\gamma\cos\theta_\mathrm{c}/r$, và lực kéo này lúc đầu và lúc cuối như nhau.

Cái thay đổi là quãng đường phía sau đầu vệt. Toàn bộ nước trong ống phải bị kéo lê dọc thành ống, và nó cọ xát. Trong một ống tròn, tốc độ trung bình là $v = r^2\Delta p/(8\eta L)$ (@eq:vsc-pipe-flow). Ở đây $\eta$ là độ nhớt và $L$ là đoạn ống đã đầy. *Một lực kéo cố định phải thắng một ma sát lớn dần.* Đi xa gấp đôi thì chậm còn một nửa.

::: theorem thm:wtn-washburn (Washburn: quãng đường trong ống hẹp) {lean="none: dựa trên các định luật đo được về dòng chảy trong ống hẹp"}
Một chất lỏng thấm ướt một ống hẹp đi vào ống được đoạn $L$ trong thời gian $t$, với
$$ L^2 = \frac{\gamma\,r\cos\theta_\mathrm{c}}{2\eta}\;t. $$ {#eq:wtn-washburn}
Quãng đường tăng theo căn bậc hai của thời gian.
:::

::: proof
Đầu vệt nước có tốc độ $\mathrm{d}L/\mathrm{d}t = \dfrac{r^2}{8\eta L}\cdot\dfrac{2\gamma\cos\theta_\mathrm{c}}{r} = \dfrac{\gamma r\cos\theta_\mathrm{c}}{4\eta L}$. Chuyển $L$ sang trái: $L\,\mathrm{d}L = \dfrac{\gamma r\cos\theta_\mathrm{c}}{4\eta}\,\mathrm{d}t$. Tổng mọi bước từ 0 đến $L$ là $\tfrac12L^2$, còn bên phải là cùng hệ số ấy nhân với $t$.
:::

Định luật này có từ năm 1921 [@washburn1921], và để dùng nó bạn chẳng cần hằng số nào cả. *Thời gian gấp bốn cho quãng đường gấp hai. Thời gian gấp một trăm cho quãng đường gấp mười.* Biết một điểm là biết tất cả.

::: example ex:wtn-paper (Nước trong những rãnh thẳng)
Một rãnh có bán kính 2,0 µm, và nước ở 20 °C thấm ướt nó hoàn toàn. Nước đi được bao xa sau 1, 10 và 60 phút?

*Hệ số.* $\gamma r/(2\eta) = 0{,}0727\times2{,}0\times10^{-6}/(2\times1{,}00\times10^{-3}) = \qty{7.3e-5}{m^2/s}$.

*Một phút.* $L = \sqrt{7{,}3\times10^{-5}\times60} = \qty{0.066}{m}$. Đó là 66 mm.

*Mười phút và một giờ.* $66\times\sqrt{10} = \qty{209}{mm}$ và $66\times\sqrt{60} = \qty{511}{mm}$.

*Nhìn lại.* Rãnh rộng hơn thì *nhanh* hơn, vì $r$ đứng ở tử số. Rãnh hẹp hơn thì cuối cùng leo cao hơn. Độ cao và tốc độ đòi hai loại ống ngược nhau.
:::

## So với một dải giấy thật {#sec:wtn-a-real-strip}

::: figure fig:wtn-front-in-paper {fig=p8-03-front-in-paper width=1 interactive=wtn-front-in-paper}
Đầu vệt nước trong một dải giấy lọc rộng 20 mm. Bên trái theo thời gian, bên phải theo căn bậc hai của thời gian. Các điểm được đọc từ một đồ thị trong [@patari2020], và đường vẽ là định luật căn bậc hai đi qua điểm ở một phút.
:::

Hai nhà nghiên cứu treo những dải giấy lọc, nhúng một đầu vào nước, và ghi lại độ cao của đầu vệt nước [@patari2020]. Dưới đây là vài điểm của họ cho một dải rộng 20 mm.

| thời gian | 30 s | 1 min | 2 min | 4 min | 8 min | 10 min |
| ------------- | ------- | ------- | ------- | ------- | ------- | ------- |
| độ cao, mm | 25 | 34 | 46 | 63 | 84 | 92 |
| định luật, tính từ điểm ở 1 min | 24 | 34 | 48 | 68 | 96 | 107 |

Table: Độ cao đo được và định luật căn bậc hai. Các độ cao được đọc từ hình, chính xác đến khoảng nửa milimét.

Định luật nói đúng điều chính. Quãng đường trước kia chỉ mất vài giây thì về sau mất cả mấy phút. Từ phút 1 đến phút 10, đầu vệt đi xa gấp 2,7 lần, còn định luật nói 3,2 lần. Nhưng các điểm tụt lại phía sau, và càng về sau càng tụt nhiều. Nếu khớp một luỹ thừa vào số liệu, bạn được $t^{0{,}44}$ chứ không phải $t^{0{,}50}$.

Vì sao? Chúng ta có thể kể ra những kẻ tình nghi. Nước bay hơi từ dải giấy ướt trên suốt chiều dài của nó. Dải giấy treo thẳng, nên trọng lượng kéo xuống một chút. Các sợi uống nước và trương lên, và các khe hẹp lại. Các tác giả đã thử định luật đơn giản và một định luật có tính sự bay hơi, và không định luật nào trong hai cái đi trúng các điểm. Chỉ một phép tính dài hơn mới khá hơn [@patari2020].

Còn một con số nữa đáng chú ý. Hãy đặt phút đầu tiên vào @eq:wtn-washburn và hỏi bán kính. Bạn được nửa micrômét. Các khe giữa những sợi giấy mà bạn thấy trong kính hiển vi rộng hơn thế nhiều. Đó là cái giá của sự quanh co. Con đường thật dài hơn vẻ ngoài của nó, nó đi qua cả chỗ hẹp lẫn chỗ rộng, và chỗ hẹp quyết định tốc độ. Vậy giá trị $r$ mà bạn lấy được từ một dải giấy là một con số của *dải giấy*. Nó dùng tốt để so sánh hai loại giấy. Nó không phải là bề rộng của một khe nào cả.

::: figure fig:wtn-check-second-hour {fig=p8-03-check-second-hour width=0.85}
Một dải của loại giấy khác. Ba điểm đã được vẽ. Sau 36 phút, đầu vệt nước sẽ ở đâu?
:::

::: check chk:water-walks-in-paper
1. Trong @fig:wtn-check-second-hour, đầu vệt ở 30 mm sau 4 phút và ở 45 mm sau 9 phút. Theo định luật, sau 36 phút nó ở đâu?
2. Dải giấy được cắt còn một nửa bề rộng. Định luật nói gì về đầu vệt?
3. Nước ấm ở 50 °C có 94 % sức căng và 55 % độ nhớt của nước ở 20 °C. Xentimét đầu tiên nhanh hơn bao nhiêu?
4. Vì sao một nhà hoá học làm việc với các bản mỏng không bao giờ làm bản dài 1 m?
:::
