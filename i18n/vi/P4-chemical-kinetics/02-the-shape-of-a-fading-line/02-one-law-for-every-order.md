---
title: Một định luật cho mọi bậc
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/02-one-law-for-every-order.md
source_hash: 67d4d293
translator: agent:vi-2026-12
reviewed_by: ""
---

P2 có một tấm thẻ với ba dòng: $c$ giảm theo một đường thẳng với bậc không, $\ln c$ với bậc một, và $1/c$ tăng theo một đường thẳng với bậc hai. Ba bậc, ba công thức, ba chu kì bán huỷ phải học. Bây giờ một lần chạy có bậc một phần hai xuất hiện, rồi một lần chạy có bậc ba phần hai. Bạn có muốn thêm hai dòng nữa vào thẻ không? Rồi thêm hai dòng nữa sau đó?

Hãy nhìn lại cả ba. $c$, $\ln c$, $1/c$. Hai cái là luỹ thừa của $c$: luỹ thừa một, và luỹ thừa trừ một. Cái thứ ba trông như người lạ. Ta hãy đặt một câu hỏi cho tất cả. *Luỹ thừa nào của $c$ giảm hay tăng theo một đường thẳng?*

::: definition def:fad-integrated-rate-law (Định luật tốc độ dạng tích phân) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một phương trình tốc độ phản ứng nói một chất mất đi nhanh đến mức nào ở mỗi nồng độ. **Định luật tốc độ dạng tích phân** của nó nói chất ấy còn lại bao nhiêu ở mỗi thời điểm. Cái thứ nhất nói về độ dốc, cái thứ hai nói về đường cong.
:::

Một đoạn phim quay phản ứng cho bạn thấy đường cong. Vì vậy, dạng tích phân là thứ mà bạn đặt được lên các điểm của mình.

## Luỹ thừa làm nên đường thẳng {#sec:fad-the-power}

::: derivation der:fad-any-order (Luỹ thừa tăng với tốc độ không đổi) {lean="none: quy tắc dây chuyền trong một dòng"}
Cho một chất mất dần với bậc $n$, tức là $\mathrm{d}c/\mathrm{d}t = -kc^n$. Lấy một luỹ thừa nào đó của nó, $c^p$. Theo quy tắc dây chuyền, tốc độ của luỹ thừa ấy là
$$ \frac{\mathrm{d}(c^p)}{\mathrm{d}t} = p\,c^{p-1}\,\frac{\mathrm{d}c}{\mathrm{d}t} = -p\,k\,c^{p-1+n}. $$
Nó không đổi chỉ trong một trường hợp: khi số mũ ở vế phải bằng 0, tức là $p = 1 - n$. Khi đó mọi $c$ đều biến mất,
$$ \frac{\mathrm{d}(c^{1-n})}{\mathrm{d}t} = (n - 1)\,k, $$
và cái gì có tốc độ không đổi thì chạy trên một đường thẳng.
:::

::: law law:fad-any-order (Một định luật cho mọi bậc) {evidence=lab:fad-emptying-bottle lean="none: phép suy ra chỉ có một dòng đạo hàm"}
Một chất mất đi với $r = kc^n$ tuân theo, với mọi bậc $n$ khác một,
$$ c^{1-n} = c_0^{1-n} + (n - 1)\,kt. $$ {#eq:fad-any-order}
Với $n = 1$, định luật là $\ln c = \ln c_0 - kt$.
:::

Hãy thử nó với những gì bạn đã biết. Với $n = 0$, nó nói $c = c_0 - kt$. Với $n = 2$, nó nói $1/c = 1/c_0 + kt$. Và hai cái mới thì được cho không. Với $n = \tfrac{1}{2}$, *căn bậc hai* của $c$ giảm theo một đường thẳng, $\sqrt{c} = \sqrt{c_0} - \tfrac{1}{2}kt$. Với $n = \tfrac{3}{2}$, một chia cho căn bậc hai tăng theo một đường thẳng.

::: figure fig:fad-each-its-own-line {fig=p4-02-each-its-own-line width=1}
Bốn đường cong ở đầu chương, mỗi đường trong cách nhìn của riêng nó. Cách nhìn ấy luôn là luỹ thừa $1 - n$, và với bậc một thì là logarit. Kết quả tính toán.
:::

Còn người lạ? Hãy đặt $n = 1$ vào định luật. Số mũ bằng 0, mỗi vế bằng 1, và định luật nói $1 = 1$. Điều đó đúng và vô dụng. Nhưng hãy đến gần số một. Lấy $n = 1{,}01$ với $c_0 = k = t = 1$. Định luật cho $c = 1{,}01^{-100} = 0{,}3697$. Logarit cho $e^{-1} = 0{,}3679$. Với $n = 1{,}001$, bạn được 0,3681. Vậy bậc một không phải là người lạ. Nó đứng đúng chỗ của nó giữa những người hàng xóm, và đường cong của logarit là thứ mà mọi luỹ thừa biến thành trên đường đi.

Một lời cảnh báo về $k$. Trong chương này, nó luôn thuộc về một phương trình có *một* A ở vế trái. Nếu bạn viết 2 A, bộ đếm quay chậm bằng một nửa, và $k$ của bạn bằng một nửa của chúng tôi (@sec:rat-two-equations).

::: figure fig:fad-order-dial {fig=p4-02-order-dial width=1 interactive=order-dial}
Một chỗ bắt đầu, một chu kì bán huỷ, và một cái núm để chọn bậc. Hãy xoay nó từ 0 đến 3. Nửa đầu của đường cong hầu như không nhúc nhích. Nửa sau đi từ "hết sạch" đến "không bao giờ hết".
:::

## Có những đường cong kết thúc {#sec:fad-some-curves-end}

Hãy xoay núm xuống dưới một, và có điều gì đó xảy ra ở chân đường cong: nó *chạm* đến 0. Khi $n$ nhỏ hơn một, số mũ $1 - n$ dương, và một đường thẳng đi xuống thì đến một lúc nào đó sẽ về 0. Từ @eq:fad-any-order, thời điểm ấy là
$$ t_\mathrm{end} = \frac{c_0^{1-n}}{(1 - n)\,k}. $$ {#eq:fad-end}
Với bậc không, đó là hai chu kì bán huỷ đầu tiên, còn với bậc một phần hai thì là 3,4 lần. Với bậc một và mọi bậc cao hơn thì không có lúc kết thúc.

::: figure fig:fad-some-curves-end {fig=p4-02-some-curves-end width=0.9}
Bao lâu thì còn một phần mười, và bao lâu thì còn một phần trăm, đếm bằng chu kì bán huỷ đầu tiên, cho sáu bậc. Bậc hai cần 99 chu kì để còn một phần trăm. Với bậc ba thì là 3333, xa tít bên ngoài hình.
:::

Có chất nào đi đến một chỗ kết thúc như thế không? Không. @sec:fad-two-zeros đã cho bạn biết vì sao: định luật bậc một phần hai chỉ đúng chừng nào không có gì khác xen vào, mà gần 0 thì lúc nào cũng có cái gì đó xen vào. Nhưng một chai nước thì cạn được. Lát nữa ta sẽ đến với nó.

## Hai nửa cho biết bậc {#sec:fad-half-lives}

P2 bảo bạn nhìn các chu kì bán huỷ. Chúng ngắn dần với bậc không, giữ nguyên với bậc một, và gấp đôi với bậc hai. Một cặp chu kì bán huỷ có cho bạn biết hơn thế không? Hãy đặt $c = c_0/2$ vào định luật.

::: law law:fad-half-lives (Chu kì bán huỷ và lúc bắt đầu) {evidence=lab:fad-three-points lean="none: đặt một nửa vào định luật"}
Với mọi bậc khác một,
$$ t_{1/2} = \frac{2^{n-1} - 1}{(n - 1)\,k\,c_0^{\,n-1}}. $$ {#eq:fad-half-life}
Vì vậy chu kì bán huỷ thứ hai bằng $2^{n-1}$ lần chu kì thứ nhất, với mọi bậc, và từ đó
$$ n = 1 + \log_2\frac{t_\mathrm{second}}{t_\mathrm{first}}. $$ {#eq:fad-order-from-halves}
Ở đây $t_\mathrm{first}$ là chu kì thứ nhất và $t_\mathrm{second}$ là chu kì thứ hai.
:::

Hằng số biến mất khỏi tỉ số, và lượng lúc đầu cũng vậy. Bạn thậm chí không cần biết đơn vị của tín hiệu.

| Bậc $n$ | Cái gì chạy trên một đường thẳng | $k\,c_0^{n-1}\,t_{1/2}$ | Chu kì bán huỷ thứ hai chia cho thứ nhất | Đến khi hết sạch |
| --- | --- | --- | --- | --- |
| 0 | $c$ | 0,500 | 0,5 | 2,0 chu kì đầu |
| ½ | $\sqrt{c}$ | 0,586 | 0,71 | 3,4 chu kì đầu |
| 1 | $\ln c$ | 0,693 | 1 | không bao giờ |
| 3/2 | $1/\sqrt{c}$ | 0,828 | 1,41 | không bao giờ |
| 2 | $1/c$ | 1,000 | 2 | không bao giờ |
| 3 | $1/c^2$ | 1,500 | 4 | không bao giờ |

::: figure fig:fad-half-lives-as-steps {fig=p4-02-half-lives-as-steps width=1}
Bốn cầu thang. Mỗi bậc thang đi xuống lấy đi một nửa phần còn lại, và chiều dài của nó là thời gian nó cần. Các bậc thang ngắn dần, bằng nhau hoặc dài dần, luôn theo cùng một hệ số.
:::

::: example ex:fad-order-from-half-lives (Một bậc không phải số nguyên)
Một tín hiệu giảm từ 80 xuống 40 đơn vị trong 12,0 phút, rồi từ 40 xuống 20 trong 17,2 phút tiếp theo. Bậc là bao nhiêu?

Tỉ số là $17{,}2/12{,}0 = 1{,}43$. Logarit cơ số hai của nó là $\ln 1{,}43/\ln 2 = 0{,}52$, nên $n = 1{,}52$. Con số này gần 3/2.

*Điều này chắc chắn đến đâu?* Giả sử bạn đọc được mỗi thời gian đúng đến 3 phần trăm. Khi đó tỉ số đúng đến $\sqrt{2} \times 3 = 4{,}2$ phần trăm, và bậc đúng đến $0{,}042/\ln 2 = 0{,}06$. Vậy bậc là $1{,}52 \pm 0{,}06$. Bậc một nằm xa bên ngoài, và bậc hai cũng vậy.
:::

Hãy giữ lấy quy tắc nhỏ của ví dụ này. *Mỗi phần trăm sai số ở các chu kì bán huỷ làm bậc sai 0,02.* Với những thời gian đúng đến 10 phần trăm, bạn biết bậc đến 0,2. Như thế đủ để phân biệt một với hai, và không đủ để yên tâm phân biệt một với ba phần hai.

::: figure fig:fad-ratio-against-order {fig=p4-02-ratio-against-order width=0.92}
Từ tỉ số của hai chu kì bán huỷ đến bậc. Dải màu cho thấy sai số 3 phần trăm ở mỗi chu kì gây ra điều gì. Ba chấm là những bậc mà người ta hay gặp.
:::

Chất khí của năm 1921 có thể dùng làm phép thử. Trong lần chạy 26 của Chương 1, ba chu kì bán huỷ đầu tiên của phần còn lại là 7,5; 7,6 và 7,8 phút. Hai tỉ số cho các bậc 1,02 và 1,04. Bậc một, như các tác giả đã nói.

::: pitfall pit:fad-second-half-of-what (Chu kì bán huỷ thứ hai bắt đầu từ một nửa)
Chu kì bán huỷ thứ hai là thời gian từ 50 đến 25 phần trăm, không phải thời gian từ lúc đầu đến 25. Ai chia 29,2 cho 12,0 trong ví dụ của ta sẽ được bậc 2,3. Và tín hiệu phải về 0 khi chất đã hết. Nếu một cuvet bẩn để lại 5 đơn vị ở lúc cuối, hãy trừ chúng đi trước (@sec:rat-end).
:::

## Đơn vị biết bậc {#sec:fad-unit-of-k}

Tốc độ có đơn vị mol/(L s), dù phương trình tốc độ phản ứng là gì. Vì vậy $k = r/c^n$ phải mang phần còn lại, và phần còn lại là $(\mathrm{mol/L})^{1-n}/\mathrm{s}$. Với bậc một thì trong đó không còn mol nào, chỉ có 1/s. Với bậc hai thì là L/(mol s). Khi bạn gặp trong một bảng một hằng số với đơn vị $\mathrm{L^{1/2}\,mol^{-1/2}\,s^{-1}}$, bạn biết bậc mà không cần nhìn phương trình: $1 - n = -\tfrac{1}{2}$, nên $n = \tfrac{3}{2}$.

::: figure fig:fad-unit-of-k {fig=p4-02-unit-of-k width=1}
Đơn vị của $k$ cho năm bậc. Mỗi nửa bước của bậc lấy ra khỏi đơn vị một căn bậc hai của nồng độ.
:::

Điều này cũng có nghĩa là bạn không được so sánh hai hằng số khác bậc. "0,5 trên giây lớn hơn 0,2 L/(mol s)" không nói gì cả, cũng như "5 mét nhiều hơn 3 giờ" không nói gì cả. Hãy so các chu kì bán huỷ ở cùng một lượng lúc đầu, hoặc các tốc độ ở cùng một nồng độ.

## Một cái chai có bậc một phần hai {#sec:fad-bottle}

Bây giờ đến nước. Bạn đã viết điều bạn đoán ra chưa?

Vì sao lúc đầu nước chảy nhanh rồi chậm dần? Nước ở trên đẩy nước ở chỗ cái lỗ. Hãy nghĩ đến một phần nước nhỏ đi từ mặt nước, ở độ cao $h$ phía trên lỗ, đến chính cái lỗ. Lúc cuối nó có cùng năng lượng như một giọt nước đã rơi từ độ cao $h$: $\tfrac{1}{2}mv^2 = mgh$. Vậy nó ra ngoài với $v = \sqrt{2gh}$. Tốc độ đi theo *căn bậc hai* của độ cao.

::: derivation der:fad-bottle (Độ cao trong một cái chai có lỗ) {lean="none: một phép cân bằng thể tích và một luỹ thừa của độ cao"}
Cái lỗ có diện tích $a$. Tia nước hẹp lại khi ra ngoài, nên chỉ một phần $f$ của diện tích được tính, với một lỗ có mép sắc thì khoảng 0,6. Trong một thời gian ngắn $\mathrm{d}t$, thể tích $f\,a\sqrt{2gh}\,\mathrm{d}t$ chảy ra. Trong chai, có diện tích ngang $A$, mặt nước hạ xuống $\mathrm{d}h$, và hai thể tích ấy bằng nhau:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = -\frac{f\,a}{A}\sqrt{2g}\;h^{1/2} = -k\,h^{1/2}. $$ {#eq:fad-bottle}
Đây là @eq:fad-any-order với $n = \tfrac{1}{2}$, nên $\sqrt{h} = \sqrt{h_0} - \tfrac{1}{2}kt$.
:::

Căn bậc hai giảm theo một đường thẳng và về 0 ở thời điểm $T$. Sau một nửa thời gian ấy, căn bậc hai bằng một nửa của lúc đầu. Còn chính độ cao? Nó bằng *một phần tư*. Đó là câu trả lời cho phần dự đoán. Nếu bạn nói một nửa thì bạn đã nghĩ đến bậc không.

::: figure fig:fad-three-views-tank-and-gas {fig=p4-02-three-views-tank-and-gas width=1}
Phía trên là cái chai ở năm bước thời gian bằng nhau: mức nước hạ ngày càng ít, và phần cuối chảy chậm. Phía dưới là độ cao và căn bậc hai của nó. Sau một nửa thời gian, còn lại một phần tư độ cao. Tính cho một cái chai lí tưởng.
:::

Đây có phải là hoá học không? Ở đây không phân tử nào vỡ ra, và chẳng ai đi tìm nửa phân tử trong cái chai. Đó chính là điều cần nói. Một bậc nói tốc độ phụ thuộc vào một lượng như thế nào. Nó không nói *vì sao*. Cái chai có một phần hai của nó nhờ nước rơi. Một chất khí mà phân tử tách đôi trên một kim loại có thể có cùng một phần hai ấy từ một nguyên nhân khác, và trong Chương 10, một chuỗi giai đoạn sẽ cho ta ba phần hai. Chỉ nhìn đường cong, bạn không phân biệt được cái chai với chất khí.

::: check chk:one-law-for-every-order
1. Với bậc ba, luỹ thừa nào của $c$ chạy trên một đường thẳng, và nó đi lên hay đi xuống?
2. Một chất giảm một nửa trong 40 s, rồi giảm một nửa nữa trong 28 s. Bậc là bao nhiêu? Chu kì bán huỷ thứ ba sẽ là bao nhiêu?
3. Một hằng số có đơn vị $\mathrm{L^2\,mol^{-2}\,s^{-1}}$. Bậc là bao nhiêu?
4. @fig:fad-check-two-half-lives có ba lần chạy với hai chu kì bán huỷ đầu tiên. Hãy xếp chúng theo thứ tự của $n$, và cho biết từng $n$.
5. Một cái chai cần 10 phút để cạn từ lúc đầy. Nó cần bao lâu khi bạn chỉ đổ nước đến một phần tư độ cao?
:::

::: figure fig:fad-check-two-half-lives {fig=p4-02-check-two-half-lives width=1}
Cho câu hỏi 4 của phần kiểm tra. Ba lần chạy, mỗi lần có dấu ở một nửa và ở một phần tư.
:::

Tất cả những điều này nói về *một* chất mất dần. Nhưng phần lớn phản ứng cần hai chất tham gia, và khi đó có hai thứ cùng giảm. Làm sao giữ cho một trong hai đứng yên?
