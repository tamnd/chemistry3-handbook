---
title: Ba hình dạng từ một con số
source: content/P8-surface-and-colloid-chemistry/09-shape-from-packing/01-three-shapes-from-one-number.md
source_hash: 6257a1ce
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cuộn một tờ giấy thành một hình nón nhọn. Đặt cạnh nó cái thứ hai, cái thứ ba, cái thứ mười, mũi nhọn của cái nào cũng hướng vào giữa. Chúng đi thành vòng, và cái vòng khép lại. Bây giờ hãy lấy những cái ống thẳng, hai đầu rộng như nhau. Đặt chúng cạnh nhau, bạn được một bức tường không bao giờ rẽ. Các hình nón không biết vòng tròn là gì, các ống cũng chẳng biết gì về bức tường. *Hình dạng của từng miếng đã thành hình dạng của cả đám đông.* Khi các mảnh tìm ra trật tự của mình mà không có bản vẽ và không có thợ xây, các nhà hoá học gọi đó là **sự tự sắp xếp**.

## Một con số cho hình nón {#sec:pck-number}

Một phân tử nhọn đến đâu? Hãy so nó với một cái ống thẳng. Ống có đáy $a$ và chiều dài $l$ thì có thể tích $a\,l$. Các đuôi của phân tử chỉ có thể tích $v$. Thương số cho biết cái ống đầy đến đâu.

::: definition def:pck-packing-number (Số xếp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất hoạt động bề mặt có các đuôi với thể tích $v$, với xa nhiều nhất là $l$, và ở mặt chung giữa dầu và nước cái đầu của nó chiếm diện tích $a$. *Số xếp* của nó là
$$ p = \frac{v}{a\,l} . $$ {#eq:pck-number}
Số này không có đơn vị.
:::

Có thể bạn đã biết con số này từ các lipid của Tập B1, nơi nó phân loại quả cầu và tấm phẳng (@law:lip-packing). Ở đó, giới hạn cho quả cầu được suy ra, còn hai giới hạn kia chỉ được nêu tên. Ở đây chúng ta muốn có cả ba. Chúng ta cũng hỏi cái gì làm con số này thay đổi.

Với một cái đuôi có $n$ carbon trong một mạch thẳng, hai đại lượng về đuôi trong hình vẽ đã được biết khá rõ:
$$ v = (\qty{0.0274}{} + \qty{0.0269}{}\,n)\ \text{nm}^3, \qquad l = (\qty{0.15}{} + \qty{0.1265}{}\,n)\ \text{nm} $$ {#eq:pck-tail}
[@nagy2022]. Với mười hai carbon thì đó là 0,350 nm³ và 1,67 nm, cái đuôi của *người dẫn đường của chúng ta*, natri dodecyl sulfate. Đại lượng thứ ba là chuyện khác. Diện tích $a$ không có trong bảng nào. Nó là chỗ mà một cuộc mặc cả dừng lại: các phần giống dầu muốn chạm vào nước càng ít càng tốt, nên chúng kéo các đầu lại gần, còn các đầu thì đẩy nhau ra. *Muối, nhiệt và một láng giềng có điện tích khác làm thay đổi cuộc mặc cả này, và vì thế làm thay đổi $a$.*

::: figure fig:pck-three-solids {fig=p8-09-three-solids width=1}
Một hình nón, một hình nón bẹt hơn và một cái ống, cùng những gì mà nhiều miếng như thế tạo thành: quả cầu, que và tấm phẳng. Cả ba được cắt ra cho thấy bên trong. Ở vật thật, các đuôi cong và chuyển động, và chúng là một chất lỏng.
:::

## Ba giới hạn {#sec:pck-three-limits}

::: theorem thm:pck-three-limits (Quả cầu, que, tấm phẳng) {lean="none: hình học không gian cùng một điều kiện vật lí, là không đuôi nào dài hơn l"}
Cho bên trong của một đám đông được các đuôi lấp đầy, không có lỗ và không có nước, và không chỗ nào trong đó cách mặt ngoài xa hơn $l$. Khi ấy
$$ \text{quả cầu cần } p \le \tfrac13, \qquad \text{que dài } p \le \tfrac12, \qquad \text{tấm phẳng } p \le 1 . $$ {#eq:pck-limits}
:::

::: derivation der:pck-three-limits (Thể tích chia diện tích, ba lần) {lean="none: thể tích và diện tích của ba hình khối"}
Lấy một đám gồm $N$ phân tử. Phần bên trong có thể tích $Nv$, còn mặt ngoài của nó có diện tích $Na$. Vậy với mỗi hình dạng
$$ \frac{v}{a} = \frac{\text{thể tích}}{\text{diện tích}} . $$

- *Quả cầu* bán kính $r$: $\dfrac{\tfrac43\pi r^3}{4\pi r^2} = \dfrac r3$.
- *Que* bán kính $r$ và chiều dài $L$, không kể hai đầu: $\dfrac{\pi r^2 L}{2\pi r L} = \dfrac r2$.
- *Tấm phẳng* gồm hai lớp, dày $2r$, mỗi mặt có diện tích $S$: $\dfrac{2r\,S}{2S} = r$.

Chính giữa phải được các đuôi lấp đầy, và không đuôi nào với xa hơn $l$. Vậy $r \le l$ trong cả ba trường hợp. Chia cho $l$. Khi ấy $p = v/(al)$ nhiều nhất là $\tfrac13$, $\tfrac12$ và $1$.
:::

::: figure fig:pck-limits-derived {fig=p8-09-three-limits-derived width=1}
Phép suy ra trong một hàng. Với mỗi hình khối, thể tích ở phía sau một nanômét vuông mặt ngoài là một phần ba, một nửa hay cả bán kính.
:::

Hãy đọc định lí này cho cẩn thận. Nó nói những hình dạng nào *được phép*, không nói hình dạng nào sẽ đến. Với $p = 0{,}2$ thì cả ba đều được phép. Thế thì vì sao xà phòng lại chọn quả cầu? Vì các đám nhỏ chia nhau khoảng không tốt hơn. Với cùng diện tích của đầu và cùng lượng xà phòng, có nhiều đám nhỏ hơn thì có nhiều vật tự do bơi lội hơn, và sự mất trật tự này có giá trị. *Vậy trong mọi hình dạng mà các đuôi cho phép, hình nhỏ nhất thắng.* Với $p$ đến một phần ba thì đó là quả cầu, từ một phần ba đến một nửa là que, và từ một nửa đến một là tấm phẳng. Nếu $p$ lớn hơn một thì sao? Khi ấy các đuôi rộng hơn cái đầu, và tấm phẳng muốn cong theo chiều ngược lại, với nước ở bên trong.

::: figure fig:pck-ball-limit {fig=p8-09-ball-limit width=1}
Vì sao bán kính dừng ở $l$. Bên trái: các đuôi với tới giữa. Bên phải: quả cầu quá to, và một cái lỗ mở ra trong nó. Không gì lấp được cái lỗ ấy, nên quả cầu này không tồn tại.
:::

::: example ex:pck-c12 (Một cái đầu phải chiếm bao nhiêu chỗ?)
*Câu hỏi.* Một cái đuôi có mười hai carbon, $v = \qty{0.350}{nm^3}$ và $l = \qty{1.67}{nm}$. Diện tích của đầu phải bằng bao nhiêu thì quả cầu, que, tấm phẳng được phép?

*Cách làm.* Giải @eq:pck-number để tìm $a$, ta được $a = v/(p\,l)$, và $v/l = \qty{0.210}{nm^2}$.

- quả cầu: $a \ge 3 \times 0{,}210 = \qty{0.63}{nm^2}$
- que: $a \ge 2 \times 0{,}210 = \qty{0.42}{nm^2}$
- tấm phẳng: $a \ge \qty{0.21}{nm^2}$

*Nhìn lại.* Một hình vuông có diện tích 0,63 nm² thì có cạnh 0,8 nm, còn hình vuông 0,21 nm² có cạnh 0,46. *Từ quả cầu đến tấm phẳng, khoảng cách giữa hai cái đầu chỉ khác nhau ba phần mười nanômét.* Vì thế chỉ cần rất ít là hình dạng đã thay đổi.
:::

::: figure fig:pck-ruler {fig=p8-09-ruler-of-p interactive=pck-ruler-of-p width=1}
Số xếp dưới dạng một cái thước, cho cái đuôi có mười hai carbon. Trên trang web, bạn kéo diện tích của đầu và xem hình dạng nào là hình nhỏ nhất được phép.
:::

::: example ex:pck-how-many (Sáu mươi trong một quả cầu dành cho 56)
*Câu hỏi.* Một quả cầu tròn có bán kính 1,67 nm có chỗ cho $\tfrac43\pi\,(1{,}67)^3/0{,}350 = 56$ cái đuôi. Quả cầu thật có khoảng sáu mươi và nhiều hơn. Trông nó thế nào?

*Cách làm.* Ta hãy làm một cái que ngắn có hai đầu tròn, bán kính chỗ nào cũng là $l$. Hai đầu que gộp lại là một quả cầu và chứa 56 cái. Bốn cái còn lại cần $4{,}3 \times 0{,}350 = \qty{1.5}{nm^3}$, mà một cái que có bán kính này thì cứ mỗi nanômét chiều dài có $\pi\,(1{,}67)^2 = \qty{8.76}{nm^3}$. Vậy phần giữa dài 0,17 nm. Với 84 thành viên, nó dài 1,1 nm.

*Nhìn lại.* Một quả cầu dài thêm một hai phần mười nanômét thì trước mắt ta vẫn là quả cầu. Với 84 thành viên, nó là một hạt đậu nhỏ. Số đo bằng neutron khớp với một quả cầu bẹt hơn là với một quả cầu kéo dài, với hai bán trục 1,4 và 2,1 nm ở một phần trăm xà phòng và 40 °C [@hammouda2013]. Phép đếm của chúng ta chỉ cho biết là *tròn* đã hết, không cho biết hình dạng đi theo hướng nào. *Mỗi cái đầu có bao nhiêu chỗ?* $4\pi\,(1{,}67)^2/60$ và thêm một chút, tức 0,61 nm², còn với 84 thành viên thì chỉ 0,56. *Đám đông lớn hơn thì mỗi cái đầu có ít chỗ hơn.*
:::

## Cái đuôi không quyết định gì {#sec:pck-tail}

Một cái đuôi dài hơn thì trông mảnh hơn, nên nó phải tạo ra hình nón nhọn hơn. Có phải thế không? Hãy đưa 8, 12 và 16 carbon vào @eq:pck-tail.

::: example ex:pck-chain-does-not-matter (Tám carbon hay mười sáu)
| Số carbon | $v$, nm³ | $l$, nm | quả cầu cần $a \ge 3v/l$, nm² | chỗ trong một quả cầu tròn |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0,243 | 1,16 | 0,63 | 27 |
| 12 | 0,350 | 1,67 | 0,63 | 56 |
| 16 | 0,458 | 2,17 | 0,63 | 94 |

*Nhìn lại.* Cột có diện tích của đầu không nhúc nhích. Mỗi nhóm CH₂ mới đem đến cùng một thể tích và cùng một chiều dài, nên thương số $v/l$ là bề dày của một mạch, 0,21 nm², và ở cuối mạch cũng dày như ở đầu mạch. *Cái đuôi định kích thước. Cái đầu định hình dạng.*
:::

::: figure fig:pck-chain-cancels {fig=p8-09-chain-cancels width=1}
Diện tích nhỏ nhất của đầu cho quả cầu, que và tấm phẳng theo chiều dài của đuôi. Đó là ba đường nằm ngang. Số phân tử trong một quả cầu đầy, ở bên phải, thì tăng rất dốc.
:::

Nhờ vậy số xếp rất dễ dùng. Với các đuôi thẳng dài bao nhiêu cũng được
$$ p \approx \frac{\qty{0.21}{}\ \text{nm}^2 \times \text{số đuôi}}{a} . $$ {#eq:pck-short}

## Cái đuôi thứ hai {#sec:pck-second-tail}

Bây giờ đến dự đoán của bạn. Phân tử có thêm cái đuôi thứ hai, còn cái đầu giữ nguyên diện tích, cứ cho là 0,60 nm². Thể tích gấp đôi, mà chiều dài thì không. Vậy $p$ gấp đôi, từ 0,35 lên 0,70. *Nó nhảy qua các que và rơi vào giữa những tấm phẳng* (@fig:pck-second-tail). Nó không tạo thành quả cầu to hơn, cũng không tạo thành quả cầu nhỏ hơn.

::: figure fig:pck-second-tail {fig=p8-09-second-tail width=1}
Một đuôi, hai đuôi, và hai đuôi mà một cái có chỗ gập. Cái đầu giống nhau ở cả ba. Dưới mỗi phân tử là số xếp của nó khi đầu chiếm 0,60 nm².
:::

Thiên nhiên dùng điều này. Các phân tử của màng tế bào có hai đuôi, và chúng tạo thành tấm phẳng. Xà phòng rửa tay của bạn có một đuôi. Phân tử thứ ba trong hình có một đuôi bị gập, như ở nhiều loại dầu. Nó ngắn hơn một chút và rộng hơn một chút, nên con số của nó còn cao hơn.

Con số đơn giản này dùng tốt đến đâu? Nó là một quy tắc để phân loại. Nó coi các đuôi là một chất dầu không có lỗ, coi cái đầu là một diện tích có bờ rõ ràng, và nó không cho biết $a$ bằng bao nhiêu. Bạn phải lấy $a$ từ một phép đo hoặc phải đoán, và khi ấy chữ số thập phân thứ ba không có nghĩa gì. Điều nó cho biết tốt là *hướng đi*: thứ gì làm cái đầu nhỏ lại thì đẩy một đám đông từ quả cầu đến que rồi đến tấm phẳng, và không bao giờ theo hướng ngược lại.

::: figure fig:pck-check-shapes {fig=p8-09-check-guess-the-shape width=1}
Dành cho phần tự kiểm tra: bốn phân tử cùng diện tích của đầu. Đuôi nào cũng có mười hai carbon.
:::

::: check chk:pck-shapes
1. Bạn nghĩ mỗi phân tử trong @fig:pck-check-shapes cho hình dạng nào?
2. Phân tử A có một cái đuôi 18 carbon thay cho 12. Hình dạng có thay đổi không? Cái gì thay đổi?
3. Giới hạn cho que cần một cái que không có hai đầu. Ở hai đầu que thì cần gì, và diện tích nào của đầu phân tử hợp với chỗ đó?
4. Một người bạn viết: "$p = 0{,}30$, nên không thể có tấm phẳng." Câu này sai ở đâu?
:::
