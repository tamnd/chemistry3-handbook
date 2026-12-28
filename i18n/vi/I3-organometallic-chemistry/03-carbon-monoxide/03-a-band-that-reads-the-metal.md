---
title: Một dải biết đọc kim loại
source: content/I3-organometallic-chemistry/03-carbon-monoxide/03-a-band-that-reads-the-metal.md
source_hash: f2bc90a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một khoảng cách thay đổi 2 pm thì khó đo. Bạn cần một tinh thể tốt, và một tuần. Cũng thay đổi ấy làm dải của carbon monoxide dịch đi một trăm đơn vị, và để thấy điều này bạn cần một phút. Vì vậy các nhà hoá học nhìn vào dải. Đó là thứ đầu tiên họ đo ở một carbonyl mới, và bây giờ bạn học cách đọc nó.

## Từ một dải đến một lò xo {#sec:cbo-spring}

::: figure fig:cbo-spring {fig=i3-03-spring-between-two-atoms width=1}
Carbon và oxygen là hai quả cầu có một lò xo ở giữa. Kim loại không kéo lò xo nào. Nó làm thay đổi độ cứng.
:::

Với hai quả cầu trên một lò xo, từ dải ta suy ra độ cứng (@sec:shk-stiffness):

$$k = 4\pi^2 c^2 \mu\, \tilde\nu^2, \qquad \mu = \frac{m_\mathrm{C}\, m_\mathrm{O}}{m_\mathrm{C} + m_\mathrm{O}}$$ {#eq:cbo-stiffness}

Ở đây $\tilde\nu$ là con số của dải, $c$ là tốc độ ánh sáng, và $\mu$ là khối lượng chung của hai quả cầu khi chúng dao động ngược chiều nhau. Với carbon và oxygen, $\mu$ là 6,857 u. Khi $\tilde\nu$ tính bằng cm⁻¹, mọi hằng số gộp lại thành một con số, và $k = (\tilde\nu/49{,}75)^2$ theo N/m.

::: example ex:cbo-from-band-to-stiffness (Một lò xo mềm hơn trong chromium hexacarbonyl)
Dải của phân tử tự do ở 2143 cm⁻¹, còn dải của $\ce{Cr(CO)6}$ ở 2000 cm⁻¹. Lò xo mềm hơn bao nhiêu?

*Tính ra.* Với phân tử tự do, $k = (2143/49{,}75)^2 = 1855$ N/m. Với phức, $k = (2000/49{,}75)^2 = 1616$ N/m. Tỉ số là $1616/1855 = 0{,}871$.

*Một lối tắt.* Các khối lượng giống nhau, nên chúng biến mất khỏi tỉ số: $(2000/2143)^2 = 0{,}871$.

*Nhìn lại.* Dải giảm 7 phần trăm còn lò xo giảm 13. Tức là khoảng gấp đôi, vì có bình phương. Và 13 phần trăm là nhiều. Ở I2, liên kết dài thêm 1,2 pm trên 113 (@ex:mlo-carbon-monoxide-grows). Đó là một phần trăm, và nếu chỉ có khoảng cách thì chẳng ai tin.
:::

Số $k$ này là một con số để so sánh. Nó coi một nguyên tử carbon và một nguyên tử oxygen như thể chúng tự dao động với nhau. Trong một phức thì không phải thế: nguyên tử carbon kéo kim loại một chút, và sáu carbon monoxide quanh một kim loại cảm thấy nhau (@sec:cbo-six). Vì vậy đừng dùng nó như một hằng số đo được của liên kết. Hãy dùng nó để hỏi "cứng hơn hay mềm hơn, và bao nhiêu".

::: figure fig:cbo-ruler {fig=i3-03-ruler-of-stiffness width=1}
Độ cứng của lò xo so với phân tử tự do, cho các hình bát diện, các hình tứ diện, và carbon monoxide trên hai và trên ba kim loại. Tính từ từng dải riêng bằng @eq:cbo-stiffness [@eliasmetalcarbonyls; @berg2025; @schmitt2021].
:::

## Năm điện tích, một đường thẳng {#sec:cbo-line}

Bây giờ hãy quay lại năm phức ở trang đầu. Phức nào cũng có sáu carbon monoxide và 18 electron. Chỉ có một thứ thay đổi là điện tích ở giữa: từ titanium có 22 proton đến sắt có 26.

::: figure fig:cbo-line {fig=i3-03-line-of-the-charge width=1}
Dải của năm hình bát diện theo điện tích của cả phức. Đường thẳng đi gần cả năm điểm hết mức có thể. Bên dưới là độ lệch của từng điểm khỏi đường thẳng.
:::

::: law law:cbo-charge-line (Đường thẳng của điện tích) {evidence=lab:cbo-line-of-charges lean="none: một đường thẳng qua năm dải đo được"}
Với các kim loại của hàng thứ nhất có sáu carbon monoxide, cứ thêm một điện tích dương thì dải trong vùng hồng ngoại tăng khoảng 115 cm⁻¹:

$$\tilde\nu \approx 1982\ \mathrm{cm^{-1}} + 115\ \mathrm{cm^{-1}} \cdot q$$

*Nó dừng ở đâu.* Đây là một đường thẳng qua năm điểm, từ $q = -2$ đến $q = 2$, và các điểm nằm cách nó đến 18 cm⁻¹. Nó chỉ đúng khi kim loại có sáu carbon monoxide và không có gì khác. Với các hình dạng khác và các láng giềng khác, các con số cũng khác.
:::

Vì sao lại tăng? Kim loại càng dương thì càng giữ chặt các electron d của nó. Mức của chúng đi xuống, xa dần các đám mây trống của carbon monoxide. Việc nhận yếu đi, ít electron hơn đi vào đám mây có dấu sao, và lò xo cứng lên. Với titanium có 2− thì ngược lại: kim loại có nhiều electron hơn mức nó giữ được tốt, và sáu láng giềng nhận lấy chúng. Lò xo chỉ còn hai phần ba độ cứng trước kia, 0,67.

::: figure fig:cbo-slide {fig=i3-03-slide-the-charge width=1 interactive=slide-the-charge}
Ba thứ trên một con trượt: các electron trong đám mây trống, hai liên kết, và dải. Ở dạng chuyển động, bạn đặt điện tích từ 2− đến 2+. Các dải là các dải đo được. Các độ dài và các đám mây được vẽ để cho thấy chiều thay đổi.
:::

::: example ex:cbo-place-on-the-line (Sắt có nằm trên đường thẳng không?)
Với $\ce{[Fe(CO)6]^2+}$, đường thẳng cho $1982 + 2 \times 115 = 2212$ cm⁻¹. Đo được là 2204 [@berg2025]. Điều đó nói gì?

*Tính ra.* Điểm nằm dưới đường thẳng 8 cm⁻¹. Các điểm khác lệch đến 18. Vậy sắt nằm trên đường thẳng, trong mức mà đường thẳng này có thể phân biệt.

*Nhìn vào độ lớn.* Phân tử tự do có 2143. Ở đây dải *cao hơn* thế. Nếu không nhận gì cả thì ta chỉ quay về 2143 chứ không vượt qua nó. Vậy phải có một thứ khác làm lò xo cứng lên.

*Nhìn lại.* Người ta đã tính xem điều đó từ đâu ra. Điện tích dương ở giữa kéo các electron và các hạt nhân của carbon monoxide, và tính gộp lại thì nó làm liên kết giữa carbon và oxygen ngắn đi một chút. Lực kéo này có trong cả năm phức. Việc nhận chống lại nó. Trong ion titanium, việc nhận thắng xa, còn trong ion sắt thì lực kéo thắng [@vanderlubbe2020].
:::

Vậy số không của cái thước không nằm ở chỗ ta tưởng. Một dải ở 2143 không có nghĩa là "không nhận gì". Nó có nghĩa là hai hiệu ứng bằng nhau. Với cái thước nào cũng nên biết điều này: số không của nó ở đâu, và ai đã đặt nó ở đó?

Đường thẳng còn biết một điều nữa. $\ce{V(CO)6}$ có 17 electron và không có điện tích. Dải của nó ở 1976 [@eliasmetalcarbonyls], thấp hơn đường thẳng 6. Chromium có 17 electron và điện tích 1+ thì có 2094 [@bohnenberger2019], thấp hơn 3. Chúng tôi không dùng hai phức này để vẽ đường thẳng. Thế mà chúng vẫn nằm trên đó. Vậy dải hỏi về điện tích, và nó không mấy bận tâm tổng là 17 hay 18.

::: figure fig:cbo-check-place {fig=i3-03-check-place-a-complex width=1}
Dùng cho @chk:cbo-place. Đường thẳng của @fig:cbo-line không có các điểm, và ba dải không có tên.
:::

::: check chk:cbo-place
Mỗi dải trong ba dải ở @fig:cbo-check-place thuộc về một kim loại của hàng thứ nhất có sáu carbon monoxide.

1. Đọc điện tích của từng phức từ đường thẳng.
2. Với mỗi điện tích, kim loại nào cho 18 electron?
3. Dải A không phải của manganese. Nó có thể là của kim loại nào khác, và khi đó kim loại ấy đếm được bao nhiêu electron?
4. Dải C ở 1747. Nó cách đường thẳng bao xa? Bạn có lo không?
:::

## Hình dạng khác, đường khác {#sec:cbo-tetrahedra}

::: figure fig:cbo-tetrahedra {fig=i3-03-tetrahedra-have-their-own-line width=1}
Ba hình tứ diện có 18 electron bên cạnh các hình bát diện. Bước thứ nhất là 167, và bước thứ hai là 75 [@schmitt2021; @eliasmetalcarbonyls].
:::

Có ba phức mang bốn carbon monoxide: $\ce{Ni(CO)4}$ với 2057, $\ce{[Co(CO)4]^-}$ với 1890 và $\ce{[Fe(CO)4]^2-}$ với 1815. Chúng cũng giảm theo điện tích. Nhưng bước thứ nhất lớn hơn hai lần bước thứ hai. Bạn có thể đặt một cái thước qua ba điểm như thế này, và bạn sẽ lệch 30. Vậy đây không phải là một đường thẳng. Chúng tôi không biết lí do, và với ba điểm thì không ai nên làm ra vẻ biết.

Hãy nhìn ion có sắt. Ở Chương 2, phép đếm ion cho nguyên tử sắt này mười electron d và số oxi hoá −2, và ta đã hỏi các electron ấy được dùng chung đến đâu. Đây là câu trả lời bằng con số. Từ nickel đến sắt, dải đã giảm 242 cm⁻¹, và lò xo giảm từ 0,92 xuống 0,72 của phân tử tự do. Hai electron thêm vào không ở lại trên kim loại. Một phần đáng kể của chúng nằm ở bốn láng giềng, trong những đám mây có dấu sao.

## Có đúng là carbon và oxygen không? {#sec:cbo-heavy}

Một phổ có nhiều dải. Làm sao bạn biết dải ở 2000 là của carbon và oxygen chứ không phải của một thứ khác trong bình? Có một phép thử gọn gàng. Thay đổi khối lượng của một nguyên tử và để nguyên mọi thứ khác.

::: figure fig:cbo-heavy {fig=i3-03-heavy-carbon-shift width=1}
Nguyên tử carbon nặng hơn làm gì. Bên trái là phân tử tự do, bên phải là chromium hexacarbonyl có carbon-13 ở cả sáu chỗ. Các dải với carbon-13 được tính với một lò xo. Bề rộng là do vẽ chứ không phải do đo.
:::

::: example ex:cbo-heavy-carbon (Vẫn lò xo ấy, quả cầu nặng hơn)
Dải của carbon monoxide đi đâu khi thay carbon-12 bằng carbon-13?

*Tính ra.* Lò xo vẫn thế, vì hai loại carbon có cùng số electron. Chỉ $\mu$ thay đổi: từ 6,857 thành 7,173 u. Trong @eq:cbo-stiffness, $k$ giữ nguyên, nên dải đi theo $1/\sqrt{\mu}$:

$$\frac{\tilde\nu_{13}}{\tilde\nu_{12}} = \sqrt{\frac{\qty{6.857}{}}{\qty{7.173}{}}} = \qty{0.978}{}$$

2143 thành 2095, và 2000 thành 1955.

*Nhìn lại.* Một dải dịch đi theo hệ số 0,978 thì thuộc về chuyển động của carbon ngược chiều với oxygen và gần như không của gì khác. Một dải không dịch đi thì không có carbon ở trong, hoặc nguyên tử carbon của nó đứng yên.
:::

Trong tự nhiên, cứ một trăm nguyên tử carbon thì có khoảng một nguyên tử nặng, nên một ít phân tử có *một* carbon monoxide nặng giữa những phân tử nhẹ. Dải của chúng nằm gần hơn. Trong một ion chromium có năm carbon monoxide và một nitrogen monoxide, các tác giả tìm thấy nó thấp hơn dải ở 2108 từ 33 đến 36 cm⁻¹ [@bohnenberger2019], chứ không phải 47 như một lò xo riêng sẽ cho. Đó không phải là định luật thất bại. Các carbon monoxide của một kim loại không dao động từng phân tử một. Chúng dao động cùng nhau, và đó là chủ đề của mục cuối.
