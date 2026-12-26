---
title: Ai được đi qua
source: content/B1-biochemistry/11-lipids-and-membranes/04-who-may-pass.md
source_hash: 84c294a3
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần như dầu của tấm màng dày 3 nm. Muốn đi qua đó, một phân tử phải rời nước, đi xuyên lớp dầu rồi trở ra nước ở phía bên kia. Với một số phân tử, việc ấy chẳng có gì khó. Với những phân tử khác, nó mất hàng năm trời. Chênh lệch lớn đến đâu? Hãy đo, và bạn sẽ có một trong những cái thang dài nhất của cuốn sách này.

## Mười luỹ thừa của mười {#sec:lip-ladder}

Hãy lấy một tấm màng, hai bên đều là nước. Ở một bên có nhiều phân tử của một chất hơn bên kia. Số phân tử đi qua trong một giây tăng theo diện tích và theo hiệu của hai nồng độ. Phần còn lại là một tính chất của phân tử và của tấm màng.

::: definition def:lip-permeability (Tính thấm) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tính thấm** $P$ của một tấm màng đối với một chất là thừa số trong
$$ \text{lượng đi qua trong một giây} = P \times \text{diện tích} \times (c_\text{ngoài} - c_\text{trong}) . $$
Đơn vị của nó là đơn vị của tốc độ, và các bảng cho nó theo cm/s.
:::

Sao lại là tốc độ? Hãy nghĩ đến nước ở một bên như một cái cột. Mỗi giây, tấm màng lấy hết chất ấy khỏi một lát của cột, và $P$ là bề dày của lát ấy. Với glucose, lát rất mỏng: $3 \times 10^{-11}$ cm. Một nguyên tử dày gấp mấy trăm lần như thế.

::: figure fig:lip-ladder {fig=b1-11-ladder-of-permeability width=1}
Tính thấm của một tấm chỉ có lipid đối với mười chất. Mỗi vạch trên thang là một lần mười. Các giá trị đo được lấy từ [@bionumberspermeability2026], [@walter1986], [@brunner1980] và [@vorobyov2014], cho những tấm làm từ các lipid khác nhau ở 25 °C, và ở 36 °C đối với các ion.
:::

Hãy đọc @fig:lip-ladder từ trên xuống. Carbon dioxide đi qua dễ nhất. Nước đi nhanh. Glycerol và urea chậm hơn nước gần một nghìn lần, còn glucose chậm hơn một trăm triệu lần. Dưới cùng là các ion. Giữa nước và ion sodium là $2 \times 10^{10}$ lần. Đó là câu trả lời cho câu hỏi ở đầu chương: *nước, rồi glucose, rồi ion sodium*, và chênh lệch lớn hơn một triệu lần rất nhiều.

Bạn có đoán ion sodium đứng thứ hai, vì nó nhỏ xíu không? Đoán như vậy là có lí, nhưng sai. Ta sẽ trở lại chuyện này ở @sec:lip-ions.

*Ở đây có thể sai ở chỗ nào?* Các con số không chắc như vẻ ngoài của chúng. Một chút chất lạ trong tấm màng, một cái lỗ nhỏ, một loại lipid khác: mỗi thứ ấy có thể làm giá trị thay đổi mười lần hay hơn, và với ion thì hơn nhiều. Hãy đọc luỹ thừa của mười, và quên chữ số thứ hai đi.

## Dầu quyết định trước {#sec:lip-oil}

Điều gì quyết định vị trí trên thang? Hãy chia chuyến đi làm hai phần. Trước hết, phân tử phải vào được trong dầu. Số $K$ cho biết trong dầu có bao nhiêu chất ấy khi trong nước có một phần. Với hexanoic acid, $K$ là 0,14, còn với urea nó là 0,0000003. Sau đó, các phân tử trong dầu đi lang thang sang phía bên kia, và ở đây bề dày $l$ cùng hệ số khuếch tán $D$ có vai trò. Hai phần gộp lại cho

$$ P = \frac{K D}{l} . $$ {#eq:lip-overton}

Giữa các phân tử nhỏ, $D$ chỉ chênh nhau vài lần. Còn $K$ của hai chất vừa nêu thì chênh nhau nửa triệu lần. Vậy $K$ là số quyết định. *Cái gì tan trong dầu thì đi qua được.* Ernest Overton tìm ra quy tắc này, và nó mang tên ông [@bionumberspermeability2026]. Ở @lab:lip-ladder, bạn sẽ tự tìm lại nó từ một bảng số.

Thế còn kích thước? Nó là phần nhỏ hơn của câu chuyện, nhưng vẫn có mặt. Hãy so sánh nước với acetic acid ở dạng không mang điện. Nước tan trong dầu kém hơn mười hai lần, vậy mà nó chỉ chậm hơn hai lần. Một phân tử nhỏ như nước lách qua được khe giữa các đuôi.

## Bao lâu thì đầy? {#sec:lip-filling}

Một tính thấm theo cm/s khó hình dung. Một khoảng thời gian thì dễ hơn. Hãy lấy một quả cầu nhỏ khép kín bán kính $r$, bên trong là nước tinh khiết, và thả nó vào một dung dịch. Bao lâu thì bên trong giống như bên ngoài?

Quả cầu có bề mặt $4\pi r^2$ và thể tích $\tfrac{4}{3}\pi r^3$. Thể tích ứng với mỗi phần bề mặt là $r/3$. Nồng độ bên trong tăng theo

$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{3P}{r}\,(c_\text{ngoài} - c) . $$

Đây là một định luật bậc nhất, giống như định luật của một tách trà đang nguội. Trong mỗi giây, khoảng cách giữa bên trong và bên ngoài giảm đi cùng một tỉ lệ.

::: law law:lip-filling (Thời gian để đầy) {lean="none: nghiệm của một định luật bậc nhất; phép tính là một bài tập của chương này"}
Một quả cầu bán kính $r$, có tấm màng với tính thấm $P$, đầy dần với hằng số thời gian
$$ \tau = \frac{r}{3P} . $$ {#eq:lip-filling-time}
Sau thời gian $\tau$, bên trong đạt 63 % nồng độ bên ngoài, sau $3\tau$ là 95 %, và sau $5\tau$ là hơn 99 %.
:::

Nói bằng lời: quả cầu to gấp mười thì cần thời gian gấp mười, và tấm màng cho qua ít hơn mười lần thì cũng cần thời gian gấp mười.

::: example ex:lip-filling (Ba quả cầu)
**Một quả cầu bán kính 1 µm cần bao lâu với một chất có $P = 10^{-3}$, $10^{-8}$ và $10^{-12}$ cm/s?**

*Trước hết hãy đưa về cùng đơn vị.* 1 µm là $10^{-4}$ cm.

*Rồi tính.*
$$ \tau = \frac{10^{-4}}{3 \times 10^{-3}} = \qty{0.033}{s} . $$
Với $10^{-8}$ cm/s, thời gian dài gấp $10^5$ lần, tức 3300 s, chưa đến một giờ. Với $10^{-12}$ cm/s, nó lại dài thêm $10^4$ lần nữa, tức $3{,}3 \times 10^7$ s. Đó là một năm.

*Giờ đến các phân tử thật.* Nước có $3{,}4 \times 10^{-3}$ cm/s và cần 0,01 s. Urea cần 8 s, glucose 13 ngày, còn ion sodium hơn sáu năm. Hãy so với một tế bào: một vi khuẩn nhanh phân chia trong chưa đến một giờ. Nước tự vào được. Glucose thì không, hoặc vào quá muộn.
:::

::: figure fig:lip-filling {fig=b1-11-filling-a-ball interactive=filling-a-ball width=1}
Một quả cầu bán kính 1 µm đầy dần như thế nào. Bản in cho đường cong ứng với một tính thấm, theo thời gian tính bằng đơn vị $\tau$. Chất nào cũng cho cùng một đường cong ấy, chỉ thang thời gian là khác. Trên màn hình, bạn chọn $P$ và đọc thời gian theo giây, ngày hoặc năm.
:::

Cái thang này còn cho biết một điều nữa. Nước nhanh và đường chậm. Vậy tấm màng là bức vách đối với đường mà không phải là bức vách đối với nước, và nó làm đúng việc mà bức vách ở @sec:osm-wall đã làm. Đặt một tế bào vào nước tinh khiết thì nước đi vào. Đặt nó vào nước đường đặc thì nước đi ra. Một tế bào không có bức tường chắc bao quanh phải giữ hai bên cân bằng, nếu không nó sẽ vỡ (@sec:osm-red-cells).

## Vì sao một ion nhỏ phải ở ngoài {#sec:lip-ions}

Một ion potassium nhỏ hơn một phân tử glucose, vậy mà nó đi qua còn chậm hơn. Cái gì giữ nó lại?

Trong nước, một ion không bao giờ ở một mình. Các phân tử nước quay đầu trái dấu về phía nó, và điều đó làm năng lượng của nó giảm nhiều. Trong dầu chẳng có gì quay về phía nó cả. Muốn vào dầu, nó phải trả lại toàn bộ phần năng lượng ấy (@fig:lip-ion-out).

::: figure fig:lip-ion-out {fig=b1-11-why-ions-stay-out width=1}
Bên trái: một ion cùng lớp nước của nó ở mép tấm màng, và một phân tử như dầu đang đi vào. Bên phải: một ion ở giữa tấm màng trông ra sao trong các mô hình tính bằng máy. Các đầu và nước đi theo nó, và tấm màng bị lõm. Hình vẽ không đúng tỉ lệ.
:::

Cái giá ấy lớn bao nhiêu? Một phép tính đơn giản coi ion là một quả cầu mang điện có bán kính $R$, và coi dầu với nước là hai môi trường trơn đều. Chúng làm yếu trường của một điện tích đi 2 và 78 lần. Năng lượng của điện tích $z$ trong một môi trường có hệ số $\varepsilon$ là $69{,}5\, z^2/(\varepsilon R)$ theo kJ/mol, với $R$ theo nanômét. Hãy lấy số tròn $R = 0{,}2$ nm. Đi từ nước vào dầu tốn

$$ \frac{\qty{69.5}{}}{\qty{0.2}{}} \left( \frac{1}{2} - \frac{1}{78} \right) \approx \qty{170}{kJ/mol} . $$

Đó là 68 lần $RT$, và $\mathrm{e}^{-68}$ vào khoảng $10^{-30}$. Quả cầu nhỏ của ta sẽ phải chờ ion đầu tiên hàng triệu năm.

Vậy mà vẫn có ion đi qua, dù chậm. Giá trị $P$ đo được của K⁺ là $9 \times 10^{-13}$ cm/s [@vorobyov2014]. Vậy phép tính đơn giản sai, và nên hỏi xem nó sai ở đâu. Nó coi ion là trần trụi, và coi tấm màng là một phiến cứng. Cả hai đều không đúng. Tấm màng mềm. Ion nào đi vào cũng kéo theo một ít nước và vài cái đầu, nên nó không bao giờ đứng trần trụi trong dầu. Các tác giả của phép đo gọi đó là một chỗ hỏng của tấm màng do chính ion gây ra. Trong mô hình tính bằng máy của họ, đường đi qua tốn 100 đến 110 kJ/mol. Như vậy vẫn là nhiều, nhưng ít hơn 170 đáng kể. Con số ấy cũng gần như bằng nhau với mọi ion mà họ so sánh, lớn và nhỏ, dương và âm.

Phép tính còn nói thêm một điều. Năng lượng tăng theo $z^2$. Thêm một điện tích thứ hai không làm cái giá tăng gấp đôi. Nó làm cái giá tăng gấp bốn.

Một phân tử có thể nhận hay nhả một proton thì có hai dạng, và mỗi dạng có một chỗ trên thang. Acetic acid đi nhanh. Ion của nó, acetate, đi chậm. Trong nước ở pH 7,4, vào mỗi thời điểm chỉ khoảng 1 trong 400 phân tử không mang điện, và chính phần nhỏ ấy đi qua được.

::: check chk:lip-order-of-three
@fig:lip-order-of-three có đường cong của ba chất X, Y và Z đi vào cùng một quả cầu. Đó là propionic acid ở dạng không mang điện, urea và glucose.

1. Đường cong nào của chất nào?
2. Giờ quả cầu to gấp mười. Trên thang này, ba đường cong thay đổi ra sao?
3. Chất thứ tư là ion chloride. Đường cong của nó ở đâu?
:::

::: figure fig:lip-order-of-three {fig=b1-11-check-order-of-three width=1}
Cho @chk:lip-order-of-three. Ba chất đi vào một quả cầu bán kính 1 µm. Thang thời gian theo luỹ thừa của mười. Các đường cong được tính từ những tính thấm đo được.
:::
