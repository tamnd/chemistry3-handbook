---
title: Những con số thuần tuý
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/03-pure-numbers.md
source_hash: 7b38f747
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu cái ống, ba chất lưu, bảy mươi bốn phép đo. Mỗi điểm là lực ma sát mà một dòng chảy gây ra ở thành ống. Bạn có thấy quy luật nào không?

## Một đám mây và một đường {#sec:cnv-cloud-and-line}

::: figure fig:cnv-six-pipes-many-curves {fig=t2-05-six-pipes-many-curves width=1}
Ma sát ở thành ống theo tốc độ trung bình, đo trong những ống nhẵn từ 3,6 mm đến 126 mm [@stantonpannell1914]. Cả hai trục chia theo luỹ thừa của mười. Mỗi màu là một chất lưu, mỗi hình dạng là một cái ống.
:::

Các điểm này được đo ở Phòng Thí nghiệm Vật lí Quốc gia của Anh trước năm 1914. Nước, không khí và một loại dầu đặc chạy qua những ống nhẵn, ống nhỏ nhất như ống hút, ống lớn nhất như ống khói lò sưởi. Ma sát đi từ 0,04 Pa đến 6200 Pa. Trong @fig:cnv-six-pipes-many-curves, chúng là một đám mây. Gặp một cái ống mới, bạn lại phải đo từ đầu.

Bây giờ với mỗi điểm hãy làm hai phép chia. Chia ma sát $\tau_\mathrm s$ cho $\tfrac18\rho\bar u^2$. Ta được *hệ số ma sát* $f$ của ống, một con số không có đơn vị. Rồi lấy số Reynolds thay cho tốc độ.

::: figure fig:cnv-six-pipes-one-curve {fig=t2-05-six-pipes-one-curve width=1}
Vẫn 74 điểm ấy, vẽ bằng những con số thuần tuý. Đường cho dòng chảy êm được tính bằng $f = 64/\mathrm{Re}$ (Chương 2). Đường cho dòng chảy rối là một công thức thực nghiệm, $f = 0{,}316\,\mathrm{Re}^{-1/4}$.
:::

Đám mây đã thành một đường. Dầu, không khí và nước nối đuôi nhau nằm trên đó (@fig:cnv-six-pipes-one-curve). Giữa 2000 và 4000, bạn thấy bước nhảy từ dòng chảy êm sang dòng chảy rối, và thấy ống nhỏ nhất nhảy muộn. Để kéo các điểm lại với nhau, không ai phải khớp thứ gì. Chúng ta chỉ chia.

Đằng sau chuyện này là gì? Tự nhiên không biết đến mét và giây. Một quy luật đúng thì cũng phải đúng với một sinh vật nào đó có cây thước khác và chiếc đồng hồ khác. Vậy phải viết được nó bằng những con số không đổi khi đơn vị đổi. Đó là các **chuẩn số không thứ nguyên**, hay những con số thuần tuý. Và chúng ít hơn số đại lượng.

## Đếm và chia {#sec:cnv-count}

Ma sát $\tau_\mathrm s$ phụ thuộc vào bốn thứ: $\rho$, $\bar u$, $d$ và $\eta$. Kể cả $\tau_\mathrm s$ là năm đại lượng. Đơn vị của chúng được ghép từ ba đơn vị: kg, m và s. Năm trừ ba là hai. Vậy có hai con số thuần tuý, và quy luật là một đường cong chứ không phải một ngọn núi trong năm chiều.

::: theorem thm:cnv-counting (Số đại lượng trừ số thứ nguyên) {lean="none: một mệnh đề về đơn vị; phần đại số tuyến tính của nó có ở F1"}
Một quy luật giữa $n$ đại lượng, có đơn vị ghép từ $r$ đơn vị cơ bản độc lập, viết được thành một quy luật giữa $n - r$ con số thuần tuý.
:::

*Vì sao như thế.* Hãy thử một tích các luỹ thừa của $n$ đại lượng. Đơn vị của nó là một tích các luỹ thừa của những đơn vị cơ bản, và số mũ nào trong đó cũng phải bằng không. Mỗi đơn vị cơ bản cho một phương trình, vậy có $r$ phương trình cho $n$ số mũ chưa biết. Tập F1 đã đếm xem còn lại gì khi $r$ phương trình độc lập ràng buộc $n$ ẩn: còn $n - r$ hướng tự do (@eq:bal-free). Mỗi hướng tự do là một con số thuần tuý. Còn vì sao *mọi* quy luật đúng đều viết được chỉ bằng những số ấy thì suy ra từ sinh vật có cây thước khác: cái gì thay đổi theo thước thì không thể đứng một mình trong quy luật.

Xin dặn một điều. Chữ "độc lập" là cần thiết. Nếu hai đơn vị cơ bản luôn đi thành cặp thì chúng chỉ tính là một.

Bây giờ đến nhiệt. Hệ số $h$ phụ thuộc vào sáu thứ: $\bar u$, $\rho$, $\eta$ và $d$ như trước, cùng với $c_p$ và $\lambda$ của chất lưu. Kể cả $h$ là bảy đại lượng, và các đơn vị cơ bản là kg, m, s và K. Bảy trừ bốn là ba (@fig:cnv-count-and-divide).

::: figure fig:cnv-count-and-divide {fig=t2-05-count-and-divide width=1}
Bảy đại lượng, bốn đơn vị cơ bản, ba con số thuần tuý. Mỗi hàng ghi số mũ của các đơn vị, và ba tích ở dưới cùng chỉ có số không.
:::

Ba con số thuần tuý thay cho bảy đại lượng: nhờ thế bạn khỏi phải đo cả đời. Nếu lấy mười giá trị cho mỗi đại lượng trong sáu đại lượng, bạn cần một triệu lần đo. Lấy mười giá trị cho mỗi số trong hai con số thì cần một trăm.

## Mỗi con số là một cuộc đua {#sec:cnv-races}

Có nhiều cách chọn ba con số ấy. Chọn khéo thì số nào cũng có ý nghĩa.

Số thứ nhất là $\mathrm{Re}$. Số thứ hai thuộc về chất lưu. Nó so xem động lượng lan nhanh bằng mấy lần nhiệt, tức là so $\eta/\rho$ với $a = \lambda/(\rho c_p)$. Với phân tử, $D$ đứng vào chỗ của $a$:
$$ \mathrm{Pr} = \frac{\eta/\rho}{a} = \frac{\eta c_p}{\lambda} , \qquad \mathrm{Sc} = \frac{\eta/\rho}{D} . $$ {#eq:cnv-prandtl}
Đó là *số Prandtl* và *số Schmidt*. Số thứ ba chứa câu trả lời.

::: definition def:cnv-nusselt-sherwood (Số Nusselt và số Sherwood) {lean="none: một định nghĩa"}
*Số Nusselt* của một bức vách có độ dài $L$ và người anh em của nó cho phân tử, *số Sherwood*, là
$$ \mathrm{Nu} = \frac{hL}{\lambda} = \frac{L}{\delta} , \qquad \mathrm{Sh} = \frac{kL}{D} = \frac{L}{\delta} , $$ {#eq:cnv-nusselt}
mỗi số có màng $\delta$ của riêng nó, và dùng độ dẫn nhiệt hoặc hệ số khuếch tán *của chất lưu*. Với ống, $L$ là $d$.
:::

Nói bằng một câu: $\mathrm{Nu}$ cho biết màng mỏng hơn bề ngang của ống bao nhiêu lần. Cũng có thể nói là nhiệt đi nhanh hơn bao nhiêu lần so với khi đi qua chất lưu đứng yên dày $d$. Giá trị 1 nghĩa là "như thể không có gì chuyển động".

::: figure fig:cnv-ratios-as-races {fig=t2-05-ratios-as-races width=1}
Mỗi con số là một cuộc đua tay đôi. Các thanh cho biết ai chậm hơn. Các giá trị ứng với nước chảy 0,8 m/s trong ống 25 mm, và với đường trong nước ấy.
:::

$\mathrm{Pr}$ là 7,0 với nước 20 °C và 0,71 với không khí. Trong không khí, nhiệt nhanh hơn động lượng một chút, trong nước nó chậm hơn bảy lần. Vì thế ở một bức vách ấm trong nước, nhiệt độ thay đổi trong một lớp mỏng hơn lớp mà tốc độ thay đổi. Trong dầu đặc, nó còn mỏng hơn nhiều (@fig:cnv-pr-and-sc). Với đường trong nước, $\mathrm{Sc}$ là 1900. Ở vài phần trăm milimét cuối cùng, phân tử đường phải tự đi lấy, theo đồng xu của Chương 1.

::: figure fig:cnv-pr-and-sc {fig=t2-05-pr-and-sc width=1}
Lớp mà tốc độ thay đổi và lớp mà nhiệt độ thay đổi, trên một bức vách phẳng trong dòng chảy êm. Lớp thứ hai mỏng hơn, vào khoảng căn bậc ba của số Prandtl. Giá trị 1000 cho dầu là số tròn của chúng tôi.
:::

## Đường cong cho nhiệt {#sec:cnv-correlation}

Người ta đã đo $h$ trong nhiều ống và với nhiều chất lưu. Với dòng chảy rối trong ống nhẵn, các điểm nằm gần đường này:

$$ \mathrm{Nu} = \qty{0.023}{}\,\mathrm{Re}^{\qty{0.8}{}}\,\mathrm{Pr}^{1/3} \qquad \text{với } \mathrm{Re} > 10^4 . $$ {#eq:cnv-pipe}

Đây là một *công thức thực nghiệm*. Nó là một đường kẻ qua các điểm đo, có phạm vi và có độ tản. Không lí thuyết nào cho ra số 0,023. Cuốn sách giáo khoa mà chúng tôi dùng nói rằng những công thức kiểu cũ này có thể lệch giá trị đo 25 phần trăm về một phía và 40 phần trăm về phía kia, còn phần lớn các lần thì tốt hơn thế nhiều [@lienhard2024]. Vì vậy hãy ghi $h$ với hai chữ số, và tin chữ số đầu.

::: figure fig:cnv-cloud-around-the-line {fig=t2-05-cloud-around-the-line width=1}
Công thức thực nghiệm của mục này cho nước, với một dải rộng một phần tư lên trên và xuống dưới. Đường nét đứt là một công thức mới hơn trong cùng cuốn sách, sai khoảng 10 phần trăm. Ở số Reynolds cao, nó ra khỏi dải.
:::

::: example ex:cnv-one-pipe (Một cái ống, từ tốc độ đến cái màng)
Nước 20 °C chảy 0,80 m/s qua một ống nhẵn 25 mm. Thành ống truyền nhiệt tốt đến đâu?

Trước hết là kiểu dòng chảy: $\mathrm{Re} = 998\times0{,}80\times0{,}025/0{,}00100$ = 20 000. Nó rối. Rồi đến đường cong:
$$ \mathrm{Nu} = \qty{0.023}{}\times20000^{\qty{0.8}{}}\times\qty{7.0}{}^{1/3} = 121 , $$
$$ h = \frac{\mathrm{Nu}\,\lambda}{d} = \frac{121\times\qty{0.60}{W/(m.K)}}{\qty{0.025}{m}} = \qty{2900}{W/(m^2 K)} . $$
Màng là 25 mm chia cho 121, tức là 0,21 mm.

*Nhìn lại.* Công thức mới hơn cho 3500, nhiều hơn 21 phần trăm. Trong phạm vi độ tản của mình, cả hai đều đúng. Nếu một cỗ máy chỉ chạy được với 2900 mà không chạy được với 2300 thì dựng nó là không an toàn.
:::

::: example ex:cnv-water-and-air (Cùng một con số, chất lưu khác)
Bây giờ hãy thổi không khí qua chính cái ống ấy với cùng $\mathrm{Re}$ = 20 000. Muốn thế, không khí phải chạy 12 m/s. Dòng chảy có những cái xoáy như trước ở những chỗ như trước. Chỉ $\mathrm{Pr}$ là khác, 0,71:
$$ \mathrm{Nu} = \qty{0.023}{}\times20000^{\qty{0.8}{}}\times\qty{0.71}{}^{1/3} = 57 , \qquad h = \frac{57\times\qty{0.0257}{}}{\qty{0.025}{}} = \qty{58}{W/(m^2 K)} . $$

*Nhìn lại.* Màng trong không khí dày 0,44 mm, chỉ gấp đôi trong nước. Nhưng $h$ nhỏ hơn 50 lần. Phần lớn là do độ dẫn nhiệt, vì của không khí nhỏ hơn 23 lần. Đó là lí do bộ tản nhiệt của ô tô có những lá mỏng ở phía không khí và không có lá nào ở phía nước.
:::

::: figure fig:cnv-card-of-numbers {fig=t2-05-card-of-numbers width=1}
Sáu con số và sáu câu. Các giá trị ứng với cái ống trong ví dụ.
:::

::: figure fig:cnv-check-same-number {fig=t2-05-check-same-number width=1}
Hai cái ống và một đường cong. Ống P có nước, ống Q có không khí.
:::

::: check chk:pure-numbers
1. Hai cái ống trong @fig:cnv-check-same-number nằm ở cùng một điểm trên đường cong của $f$. Chúng có cùng ma sát tính bằng Pa không? Chúng có cùng $h$ không?
2. Có người viết $\mathrm{Nu} = 121$ W. Sai ở đâu?
3. Thời gian rơi của một giọt qua một chất lỏng phụ thuộc vào các đại lượng khác; tất cả là năm đại lượng, với các đơn vị cơ bản kg, m và s. Cần bao nhiêu con số thuần tuý để viết quy luật ấy?
4. Trong nước đứng yên quanh một quả cầu ấm, $\mathrm{Nu}$ bằng 2, với độ dài là đường kính. So với quả cầu, màng dày bao nhiêu?
:::
