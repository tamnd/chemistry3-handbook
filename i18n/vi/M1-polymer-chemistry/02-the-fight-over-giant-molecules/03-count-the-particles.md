---
title: Đếm các hạt
source: content/M1-polymer-chemistry/02-the-fight-over-giant-molecules/03-count-the-particles.md
source_hash: 335d7059
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một bức vách và một cái ống {#sec:gnt-wall}

Khi mạch dài ra, đầu mạch không còn đủ để đếm. Ta cần một phương pháp đếm chính các mạch và không quan tâm chúng trông ra sao. Bạn đã biết một phương pháp như thế từ Tập P3.

Một bức vách có những lỗ rất nhỏ cho dung môi đi qua và giữ các mạch lại. Dung môi tinh khiết ở một bên, dung dịch ở bên kia. Dung môi đi vào dung dịch, và chất lỏng ở đó dâng lên trong ống cho đến khi sức nặng của nó làm dòng chảy dừng lại (@fig:gnt-membrane). Áp suất của cột này là [[osmotic-pressure|áp suất thẩm thấu]] $\Pi$.

::: figure fig:gnt-membrane {fig=m1-02-count-with-a-membrane width=1}
Một bức vách giữ các mạch lại, và một cái ống cho thấy sức đẩy. Chiều cao chỉ là hình vẽ, không theo tỉ lệ.
:::

Trong một dung dịch loãng, hạt nào cũng được tính như nhau, dù nó là một phân tử đường hay một mạch có một nghìn vòng. Vậy áp suất là một cuộc *điều tra dân số*. Nó cho biết có bao nhiêu hạt và không cho biết chúng nặng bao nhiêu.

::: derivation der:gnt-mass-from-osmosis (Khối lượng mol từ áp suất thẩm thấu) {lean="none: đưa vào một định luật tự nhiên; phần còn lại là một phép chia"}
Trong một dung dịch loãng, $\Pi = cRT$ (@eq:osm-van-t-hoff), và $c$ là lượng *hạt* trong một đơn vị thể tích. Gọi $\rho$ là khối lượng polymer trong cùng thể tích ấy. Nếu mỗi hạt là một mạch có khối lượng mol $M$ thì $c = \rho/M$. Thay vào và giải ra $M$:
$$ \Pi = \frac{\rho R T}{M}, \qquad M = \frac{\rho R T}{\Pi} . $$ {#eq:gnt-osmosis}
Trong một dung dịch thật, các mạch có để ý đến nhau. Vì vậy người ta đo ở vài giá trị của $\rho$, vẽ $\Pi/\rho$ và kéo đường thẳng trở về $\rho = 0$. Ở đó giá trị là $RT/M$.
:::

Khối lượng mol đứng ở *dưới* vạch phân số. Phân tử lớn cho áp suất nhỏ. Gần như ai cũng vấp ở chỗ này, nên ta hãy ở lại với nó một trang.

::: figure fig:gnt-few-many {fig=m1-02-few-large-many-small width=1}
Cùng một khối lượng trong hai cái hộp, bên trái là nhiều hạt nhỏ, bên phải là vài mạch dài. Bức vách nhận một cú đẩy cho mỗi hạt.
:::

## Nó dâng cao đến đâu? {#sec:gnt-how-high}

Đây là phép tính cho điều bạn đã đoán và viết ra lúc đầu.

::: example ex:gnt-pressure-of-chains (Đường so với những phân tử khổng lồ)
Mỗi dung dịch có 10 g trong một lít, ở 25 °C. Đường ăn có 342 g/mol, và các mạch có 225 000 g/mol. Hai cột nước cao bao nhiêu?

Với $\rho = \qty{10}{kg/m^3}$ và $T = \qty{298}{K}$, @eq:gnt-osmosis cho đường ăn
$$ \Pi = \frac{\qty{10}{kg/m^3} \times \qty{8.314}{J/(mol K)} \times \qty{298}{K}}{\qty{0.342}{kg/mol}} = \qty{7.24e4}{Pa}, $$
và cho các mạch 110 Pa. Một cột nước ép xuống 98 Pa cho mỗi xentimét chiều cao. Vậy đường đẩy nước lên 7,4 m, tới tầng ba của một ngôi nhà. Các mạch đẩy lên 1,1 cm.

*Kiểm tra:* $225\,000/342 = 658$, và $\qty{7.4}{m}/658 = \qty{1.1}{cm}$. Với những mạch 22 800 g/mol, ngắn hơn mười lần, cột nước cao gấp mười, 11 cm.
:::

(Phép tính làm như thể các mạch tan trong nước. Các mẫu thật cần một dung môi khác. Chỉ khối lượng riêng của chất lỏng trong ống sẽ thay đổi.)

Bạn có đoán rằng những phân tử khổng lồ đẩy mạnh hơn không? Phần lớn chúng ta đoán thế. Một vật to cho cảm giác mạnh. Nhưng ở đây không ai hỏi một hạt to bao nhiêu, chỉ hỏi có bao nhiêu hạt. Ở chỗ các phân tử khổng lồ có một phân tử thì đường có 658.

::: figure fig:gnt-column {fig=m1-02-height-of-the-column width=1 interactive=height-of-the-column}
Chiều cao của cột nước khi có 10 g trong một lít, theo khối lượng mol. Cả hai trục đi theo từng bước gấp mười. Tính theo @eq:gnt-osmosis. Trên màn hình, bạn chọn mạch và nhìn cái ống.
:::

Bây giờ hãy lật ngược ý này lại, vì chìa khoá của cuộc cãi nhau nằm ở đây. Trong bức tranh của cụm, các hạt chỉ tình cờ mà lớn, và sớm muộn gì một dung môi tốt cũng làm chúng rã ra. Khi ấy hàng trăm phân tử nhỏ được thả ra, và cột nước vọt lên hàng mét. Trong bức tranh của mạch, nó ở thấp trong mọi dung môi. *Một hiệu ứng nhỏ và cứ nhỏ mãi*: nhìn từ ngoài, một phân tử khổng lồ trông như thế.

## Sao không làm đông dung dịch? {#sec:gnt-freezing}

Các nhà hoá học năm 1920 có một cuộc điều tra dân số dễ hơn, và ngày nào họ cũng dùng. Một chất tan làm điểm đông đặc hạ xuống, và cái này cũng đếm hạt (@eq:osm-freezing). Chỉ cần một nhiệt kế tốt và ít nước đá. Họ đã có thể thấy gì?

::: example ex:gnt-freezing-fails (Một nhiệt kế đi tìm phân tử khổng lồ)
10 g đường trong 1 kg nước là $\qty{0.0292}{mol/kg}$. Với $K_\mathrm{f} = \qty{1.86}{K kg/mol}$, nước đông ở nhiệt độ thấp hơn $\qty{0.054}{K}$. Với 10 g mạch 22 800 g/mol thì là bao nhiêu?

Lượng chất là $10/22\,800 = \qty{0.00044}{mol}$, vậy
$$ \Delta T = \qty{1.86}{K kg/mol} \times \qty{0.00044}{mol/kg} = \qty{0.0008}{K} . $$

*Kiểm tra:* 22 800 gấp 67 lần 342, và 0,054 K gấp 67 lần 0,0008 K.
:::

Chưa đến một phần nghìn độ. Một nhiệt kế đọc được đến phần trăm độ sẽ nói rằng *không có gì* đã tan. Một nhiệt kế tốt, đọc được đến phần nghìn, sẽ nhảy qua nhảy lại giữa 0 và 1. Một chút muối từ ngón tay còn làm được nhiều hơn. Vậy nhà hoá học nào làm đông dung dịch của mình thì hoặc không thấy hiệu ứng nào, hoặc thấy hiệu ứng của chất bẩn. Cả hai đều bảo ông rằng phân tử khổng lồ kia có gì đó không ổn.

Áp suất thẩm thấu của cùng dung dịch ấy là 11 cm nước, và thước nào cũng đọc được. Hai hiệu ứng đếm cùng những hạt ấy. Nhưng một cái biến con số nhỏ thành một sợi tóc trên nhiệt kế, còn cái kia thành cả một ngón tay trên thước (@fig:gnt-freezing).

::: figure fig:gnt-freezing {fig=m1-02-freezing-against-osmosis width=1}
Hai tín hiệu của cùng những dung dịch, 10 g trong một lít. Mỗi tín hiệu được chia cho bước nhỏ nhất đọc được: 0,001 K trên một nhiệt kế tốt, 1 mm trên thước. Dưới vạch 1 thì bạn không thấy gì. Kết quả tính.
:::

::: check chk:gnt-which-method
@fig:gnt-check-method có ba mẫu. Với mỗi mẫu, hãy chọn đầu mạch, điểm đông đặc hoặc áp suất thẩm thấu, và nói bạn sẽ đọc được gì.
:::

::: figure fig:gnt-check-method {fig=m1-02-check-which-method width=1}
Cho @chk:gnt-which-method. Ba mẫu do chúng tôi đặt ra.
:::

## Hai phương pháp, một con số {#sec:gnt-one-number}

Bây giờ hãy trở lại cái bảng ở trang mở đầu. Bạn có thể đọc nó với con mắt khác.

Đầu mạch được đếm bằng một phản ứng hoá học. Phản ứng tìm ra từng *phân tử*, dù phân tử ấy bơi một mình hay ngồi giữa đám đông. Áp suất thẩm thấu thì đếm các *hạt*. Nếu một hạt là một cụm mười phân tử, nó đẩy một lần, thế mà nó có mười đầu để tìm. Vậy khối lượng mol tính từ áp suất sẽ gấp mười lần khối lượng mol tính từ đầu mạch.

::: example ex:gnt-two-methods (Có bao nhiêu phân tử trong một hạt?)
Với mẫu dài nhất của bảng, áp suất cho 15 800 g/mol và đầu mạch cho 15 100 g/mol. Có bao nhiêu phân tử trong một hạt?

$$ \frac{\qty{15800}{g/mol}}{\qty{15100}{g/mol}} = \qty{1.05}{} $$

Một. Hai con số lệch nhau chưa đến 5 phần trăm. Với năm mẫu, các tỉ số là 0,97; 1,00; 0,91; 1,06 và 1,05. Trung bình là 1,00.

*Kiểm tra:* một cụm hai phân tử sẽ cho 2. Không tỉ số nào đến gần đó.
:::

::: figure fig:gnt-two-methods {fig=m1-02-two-methods-one-number width=1}
Năm mẫu cellulose acetate (xenlulozơ axetat), áp suất so với đầu mạch. Trên đường liền, hai con số bằng nhau. Đường đứt nét là nơi các điểm sẽ nằm nếu mỗi hạt là một cặp. Số đo, từ Bảng 5 của bài giảng [@staudinger1953, page 405].
:::

Cái quý của bảng này không phải là các con số lớn. Chúng không lớn, 20 đến 55 mắt xích là một mạch ngắn. Cái quý là hai phương pháp khớp nhau, trong khi *mỗi phương pháp sẽ sai theo một kiểu khác*. Chất bẩn nhỏ có nhóm acid làm hỏng phép đếm đầu mạch, còn nó thì lọt qua vách và gần như không đụng đến áp suất. Một bức vách rò làm hỏng áp suất mà không hỏng đầu mạch. Bảo rằng cả hai cùng sai với cùng một thừa số, năm lần liền, thì khó tin.

Và còn suy ra được một điều nữa. Nếu mỗi mạch có đúng một đầu đặc biệt, thì mạch không có nhánh nào mang đầu như thế, và nó không phải là một vòng. Bài giảng nói như vậy: đó là những sợi không phân nhánh [@staudinger1953, page 406].

::: remark rem:gnt-short-chains (Chỗ hở)
Một người phê bình vẫn có thể nói: ông đã chứng minh cho những mạch ngắn. Với những mạch dài, khi không còn đếm được đầu, ông chỉ có áp suất. Người ấy nói đúng. Cây cầu nối từ mạch ngắn sang mạch dài là chủ đề của mục sau, và nó làm bằng mật ong.
:::
