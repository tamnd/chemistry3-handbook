---
title: Khuấy là gấp
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/05-stirring-folds.md
source_hash: a30bb315
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cầm thìa, xoay năm vòng, và trà ngọt. Trong năm giây, cái thìa làm xong việc mà đồng xu phải làm nhiều tuần. Bằng cách nào?

## Cái thìa không trộn {#sec:stw-fold}

Nhỏ một giọt si-rô sẫm màu vào si-rô trong, rồi kéo một chiếc que qua đó một lần. Giọt ấy không biến mất. Nó thành một dải dài. Kéo que lần nữa, và dải ấy bị kéo dài ra rồi gập lại lên chính nó. Bây giờ có hai dải mảnh hơn, ở giữa là si-rô trong, rồi bốn, rồi tám (@fig:stw-spoon-folds).

::: figure fig:stw-spoon-folds {fig=t2-01-spoon-folds width=1}
Một giọt sẫm được kéo dài gấp đôi rồi gập lại, năm lần. Phần diện tích sẫm ở hình nào cũng bằng nhau. Chỉ có đường từ chỗ sẫm đến chỗ trong là ngắn lại.
:::

Cái thìa đưa đi từng khối chất lỏng. Trong mỗi khối, phần sẫm vẫn ở với phần sẫm, phần trong vẫn ở với phần trong. Cái thìa không làm cho phân tử đường nào có những phân tử bên cạnh khác trước. Thứ đã thay đổi là *khoảng cách* từ một chỗ ngọt đến một chỗ không ngọt. Phần việc cuối cùng do đồng xu làm, và với đồng xu, đường ngắn là đường rẻ.

Mỗi lần gấp làm quãng đường ngắn đi một nửa. Vì thế thời gian của đồng hồ khuếch tán ngắn đi bốn lần:
$$ t = \frac{(H/2^n)^2}{2D} = \frac{t_H}{4^n} $$ {#eq:stw-folds}
sau $n$ lần gấp một chiều sâu $H$. Con số này giảm nhanh đến mức chẳng ai cần gấp nhiều lần.

::: example ex:stw-folds (Mười lần gấp)
*Câu hỏi.* Trà trong cốc sâu $H = \qty{0.080}{m}$, và cái thìa gấp nó mười lần. Còn phải đợi bao lâu? Khi ấy bề dày của các lớp là
$$ \frac{\qty{0.080}{m}}{2^{10}} = \qty{7.8e-5}{m} $$
tức là khoảng 0,08 mm, mỏng như một tờ giấy. Đồng hồ khuếch tán cho
$$ \frac{(\qty{7.8e-5}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{5.9}{s} . $$
Thêm hai lần gấp nữa thì còn 0,4 s.

*Nhìn lại.* Từ 71 ngày xuống 6 giây là nhanh hơn một triệu lần, $4^{10}$. Cái thìa đã trả cho việc ấy mười lần gấp. Không cái bếp nào làm được như thế.
:::

::: figure fig:stw-folds-and-time {fig=t2-01-folds-and-time width=1 interactive=stw-folds-and-time}
Bề dày của một lớp và thời gian của nó sau mỗi lần gấp, cho một cốc nước đường sâu 8 cm. Trục thời gian chia theo luỹ thừa của mười. Trên màn hình, một thanh trượt đếm số lần gấp.
:::

Cái thìa thật không gấp gọn như người thợ làm bánh gấp bột. Nó tạo ra các xoáy, có chỗ được gấp hai mươi lần, có chỗ ba lần, và một góc chết thì vẫn ngọt. Vì thế thời gian trộn thật do những chỗ ít được gấp nhất quyết định. Chương 5 có con số cho các bình có cánh khuấy.

## Dòng chảy đấu với đồng xu {#sec:stw-peclet}

::: definition def:stw-advection (Sự mang đi theo dòng chảy) {lean="none: một định nghĩa, không có gì để chứng minh"}
Khi một chất lỏng hay chất khí đang chảy mang theo một chất, ta gọi đó là **sự mang đi theo dòng chảy**. Nhiều cuốn sách gọi là đối lưu, tiếng Anh là *advection*. Mọi phân tử cùng đi về một phía với tốc độ $u$, và các bước sang trái, sang phải của chúng cộng thêm vào đó.
:::

Khi nào thì dòng chảy thắng, khi nào thì đồng xu thắng? Hãy so hai thời gian cho cùng một quãng đường $L$. Dòng chảy cần $L/u$. Đồng xu cần $L^2/2D$. Lấy số thứ hai chia cho số thứ nhất, và bỏ số 2 đi, như mọi người vẫn làm.

::: definition def:stw-peclet (Số Péclet) {lean="none: một định nghĩa, không có gì để chứng minh"}
Con số thuần
$$ \mathrm{Pe} = \frac{uL}{D} $$ {#eq:stw-peclet}
cho biết một dòng chảy với tốc độ $u$ mang một chất đi hết độ dài $L$ nhanh hơn sự khuếch tán bao nhiêu lần. Lớn hơn 1 nhiều thì dòng chảy thắng. Nhỏ hơn 1 nhiều thì đồng xu thắng.
:::

::: example ex:stw-peclet (Cốc trà xoay chậm)
*Câu hỏi.* Trà chỉ xoay với 1 cm/s. Với chiều sâu của cốc, ai thắng?
$$ \mathrm{Pe} = \frac{\qty{0.010}{m/s}\times\qty{0.080}{m}}{\qty{5.2e-10}{m^2/s}} = \qty{1.5e6}{} . $$
Dòng chảy đi trước hơn một triệu lần.

*Nhìn lại.* Kể cả một dòng chảy chỉ một phần trăm milimét mỗi giây cũng vẫn đi trước hơn một nghìn lần. Vì thế giữ cho một cốc nước đứng yên đủ để làm bài thực hành của chúng ta mới khó như vậy.
:::

::: figure fig:stw-flow-against-diffusion {fig=t2-01-flow-against-diffusion width=1}
Hai thời gian cho mỗi quãng đường: với một dòng chảy 1 mm/s, và khi chỉ có đồng xu. Dưới chỗ cắt nhau ở 1 µm, đồng xu nhanh hơn. Trên đó, dòng chảy nhanh hơn. Đường trong nước.
:::

@fig:stw-flow-against-diffusion vẽ hai thời gian ấy. Đường của đồng xu dốc hơn, nên hai đường phải cắt nhau. Chỗ cắt nhau là ở độ dài $2D/u$. Với đường và một dòng chảy 1 mm/s, đó là một micrômét. Vậy ở cỡ nhỏ nhất, sự khuếch tán luôn thắng, dù dòng chảy có làm gì, còn ở cỡ lớn thì dòng chảy luôn thắng. Máy nào trong tập này cũng sống với cả hai: *dòng chảy cho quãng đường dài, khuếch tán cho đoạn ngắn cuối cùng.*

## Khi khuấy cũng như không {#sec:stw-useless}

Cái thìa chỉ làm ngắn được quãng đường đi qua thứ mà nó đẩy được. Một hạt cà phê xay có những lỗ xốp rất nhỏ nằm trong dòng nước. Bên ngoài là cả một cơn bão. Bên trong các lỗ, nước đứng yên, và vị cà phê phải đi ra bằng đồng xu (@fig:stw-when-stirring-is-useless).

::: figure fig:stw-when-stirring-is-useless {fig=t2-01-when-stirring-is-useless width=1}
Một hạt có lỗ xốp trong một dòng chảy nhanh. Bên ngoài, dòng chảy mang đi tất cả. Bên trong chỉ có đồng xu làm việc, và không cái thìa nào với tới.
:::

::: example ex:stw-grain (Đường ra khỏi một hạt)
*Câu hỏi.* Giả sử một hạt có bán kính 1,0 mm, và một phân tử trong nước của nó đi như phân tử đường. Từ giữa hạt ra ngoài mất bao lâu?
$$ \frac{(\qty{1.0e-3}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{960}{s} , $$
tức là 16 phút. Nếu bạn xay hạt nhỏ hơn mười lần, nó mất 10 s. Nếu bạn khuấy nhanh hơn mười lần, nó vẫn mất 16 phút.

*Nhìn lại.* Các lỗ xốp thì ngoằn ngoèo, và một phần của hạt là chất rắn, nên thời gian thật còn dài hơn. Lời khuyên thì không đổi: hãy xay, đừng khuấy. Chúng tôi không biết vị cà phê đi nhanh đến đâu, nên đã lấy đường thay vào.
:::

Vậy trước khi khuấy, hãy hỏi hai câu. *Chất ấy phải đi quãng đường nào? Cái thìa của mình có làm quãng đường ấy ngắn lại được không?* Nếu câu thứ hai trả lời là không thì khuấy cũng như không. Với muối ngấm vào một miếng thịt, với nước rời khỏi gỗ ướt, và với oxygen trong một chiếc lá cũng vậy. Ở Chương 11 và 12, có những cỗ máy lớn xây quanh các hạt mà không ai khuấy được.

::: check chk:stirring-folds
1. Một lớp dày 4 mm được gấp ba lần. Các lớp dày bao nhiêu, và thời gian ngắn đi mấy lần?
2. Cái thìa thay đổi thứ nào: $D$, $L$, đồng xu, hay số phân tử đường?
3. Một vi khuẩn 1 µm bơi 10 µm/s đến chỗ thức ăn, và thức ăn khuếch tán với $D = 5\times10^{-10}$ m²/s. $\mathrm{Pe}$ bằng bao nhiêu? Nó bơi thì có thêm thức ăn đến vỏ nó không?
4. Hãy kể một việc trong bếp mà khuấy có ích, và một việc mà khuấy không giúp gì.
:::
