---
title: Nhiệt đến muộn
source: content/F2-laboratory-practice-and-safety/06-heat-cold-and-stirring/05-heat-that-comes-late.md
source_hash: 635ded8b
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ nhiệt vẫn đến từ cái bếp, và có một cái nút để tắt. Nhiều phản ứng tự toả nhiệt. Với chúng thì không có nút tắt.

## Cùng một lượng nhiệt, hai lần {#sec:bat-same-heat}

Hãy trở lại hai chiếc bình ở đầu chương này.

::: example ex:bat-ten-kilojoules (Tất cả một lúc, hay trong nửa giờ)
Một phản ứng toả 10 kJ trong 100 g nước ở 20 °C. Ở bình thứ nhất, nó xảy ra trong chốc lát. Ở bình thứ hai, nó trải ra trong 30 phút. Bình thứ nhất nóng đến đâu, và ở bình thứ hai, mỗi giây có bao nhiêu nhiệt thoát ra?

Ở bình thứ nhất, trong thời gian ngắn như thế không có gì kịp thoát đi, nên toàn bộ nhiệt làm nước ấm lên:
$$ \Delta T = \frac{\qty{10000}{J}}{\qty{100}{g} \times \qty{4.18}{J/(g K)}} = \qty{24}{K}. $$
Bình đi từ 20 °C lên 44 °C.

Ở bình thứ hai, cũng 10 kJ ấy đến trong 1800 s, tức là
$$ P = \frac{\qty{10000}{J}}{\qty{1800}{s}} = \qty{5.6}{W}. $$
Chừng ấy còn kém một ngọn đèn nhỏ. Một bể nước đá lấy nó đi dễ dàng, và 30 g đá là đủ cho tất cả.
:::

Nhiệt vẫn bằng nhau, đến tận jun cuối cùng. Cho vào từ từ không làm nhiệt ít đi. Nó cho cái bể thời gian để mang nhiệt đi. Với một chiếc bình nóng thêm 24 K thì không ai bị thương, nhưng hãy lấy dung dịch đặc gấp mười, và phép tính nói 240 K. Nước sẽ sôi từ lâu trước đó, và phần lớn sẽ phụt ra khỏi bình trong một lần.

Vì vậy chất phản ứng toả nhiều nhiệt thì được cho vào chậm, thường là từng giọt một, và có người theo dõi nhiệt kế trong bình. Sau mỗi phần, nhiệt kế nhích lên một chút rồi trở lại. Một lần cho chất đang được kiểm soát thì trông như thế.

## Chất phản ứng đang chờ {#sec:bat-waits}

Bây giờ là một câu chuyện có vẻ kết thúc tốt đẹp. Có người cho vào những giọt đầu tiên, và nhiệt kế không nhúc nhích. Thêm vài giọt nữa, vẫn không có gì. Bể lạnh hơn không độ nhiều, nên có lẽ nó lấy hết nhiệt đi rồi. Hoặc phản ứng không mạnh như sách nói. Vậy thì phần còn lại cho vào nhanh hơn cũng được. Nửa giờ sau, toàn bộ chất phản ứng đã ở trong bình, và nhiệt kế bắt đầu leo lên. Nó không dừng lại.

Sai ở đâu? Nhiệt kế nói đúng: không có nhiệt nào đến. Nhưng có hai lí do có thể có. Hoặc nhiệt đã đến và cái bể lấy đi rồi, hoặc phản ứng *chưa chạy*. Trong trường hợp thứ hai, chất phản ứng vẫn còn đó, còn nguyên, với toàn bộ nhiệt của nó ở bên trong.

::: definition def:bat-accumulation (Sự tích tụ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự tích tụ** là lượng chất phản ứng đã ở trong bình mà chưa phản ứng. Nhiệt của nó chưa thoát ra, và sẽ thoát ra về sau.
:::

Bao nhiêu chất đang chờ thì tuỳ hai tốc độ: chất phản ứng đi vào nhanh đến đâu, và bị dùng hết nhanh đến đâu. Một mô hình đơn giản cho thấy điều đó.

::: example ex:bat-how-much-waits (Lạnh hơn không phải lúc nào cũng an toàn hơn)
Chất phản ứng cho 10 kJ ấy đi vào đều đặn trong 30 phút. Trong bình, nó phản ứng sao cho cứ sau thời gian $t_{1/2}$ thì một nửa lượng đang có bị dùng hết. Cuối lần cho chất, còn bao nhiêu đang chờ, và phần còn lại ấy làm 100 g nước ấm thêm được bao nhiêu?

Mỗi phút, 1/30 lượng chất phản ứng đi vào. Trong phần $w$ đang chờ, mỗi phút có $w \times 0{,}693/t_{1/2}$ phản ứng, như với mọi quá trình có chu kì bán rã. Nếu cứ thế đủ lâu thì hai lượng ấy bằng nhau, và khi đó $w = t_{1/2}/(30 \times 0{,}693)$, thời gian tính bằng phút.

*Bình ấm, chu kì bán rã 1 phút.* Cân bằng đến sớm, với $w = 1/20{,}8 = 0{,}048$, tức 4,8 phần trăm. Phần 4,8 phần trăm này làm nước ấm thêm được 1,2 K.

*Bình lạnh, chu kì bán rã 10 phút.* Cân bằng sẽ ở 0,48, nhưng 30 phút thì quá ngắn để đến đó, và lúc cuối nó là 0,42. Vậy 42 phần trăm chất phản ứng đang chờ, và chúng làm nước ấm thêm được 10 K.

*Lạnh hơn nữa, chu kì bán rã một giờ.* Bây giờ 85 phần trăm đang chờ, mang theo 20 K. Suốt lần cho chất, nhiệt kế hầu như không nhúc nhích.
:::

Hãy nhìn thứ tự của ba bình. Bình lạnh nhất có nhiệt kế yên lặng nhất, và chứa nhiều nhiệt nhất. Cái lạnh làm hai việc cùng một lúc: nó mang nhiệt đi, và nó làm phản ứng chậm lại. Việc thứ nhất thì giúp ta, còn việc thứ hai thì để dành mối nguy hiểm. Trong @fig:bat-how-much-waits bạn thấy nó dồn lên ra sao.

::: figure fig:bat-how-much-waits {fig=f2-06-how-much-waits width=1 interactive=drip-or-pour}
Phần chưa phản ứng, so với toàn bộ chất phản ứng, ở ba bình của ví dụ. Ở bình nào, việc cho chất cũng kéo dài 30 phút.
:::

Đằng sau chuyện này có một cái bẫy. Một chiếc bình có nhiều chất đang chờ ấm lên một chút, vì lí do nào đó, có lẽ vì cuối cùng có người lấy bể đi. Phản ứng nhanh hơn, nên nó toả nhiều nhiệt hơn, nên bình lại ấm hơn, rồi phản ứng lại nhanh hơn nữa. Nhiệt tự nuôi nhiệt. Nếu nó đến nhanh hơn mức cái bể mang đi được thì không gì trên bàn chặn nó lại được nữa. Người ta gọi đó là *phản ứng mất kiểm soát*. @fig:bat-late-heat là một ví dụ tính ra cho một chiếc bình như thế.

::: figure fig:bat-late-heat {fig=f2-06-late-heat width=1}
Hai chiếc bình, mỗi bình 100 g nước. Cùng một chất phản ứng đi vào trong 30 phút và toả 30 kJ, gấp ba lần trong bài. Rồi có người lấy bể đi. Ở bình ấm, gần như tất cả đã phản ứng; ở bình lạnh, 81 phần trăm vẫn đang chờ. Các đường cong là tính ra: bể lấy 1 W cho mỗi kelvin, và chu kì bán rã trong bình lạnh là 60 phút ở 0 °C, cứ thêm 10 K thì còn một nửa.
:::

Cái bảo vệ bạn là một câu hỏi: chất phản ứng đang ở trong bình đã phản ứng chưa? Nếu sau phần đầu tiên có dấu hiệu toả nhiệt thì câu trả lời là rồi. Nếu không có dấu hiệu nào thì không ai cho thêm phần thứ hai. Nhà hoá học chờ, nhìn xem thanh khuấy có quay không, thử một giọt hỗn hợp (Chương 9), và làm bình ấm lên vài độ khi trong đó còn ít chất. "Không có gì xảy ra, vậy tôi cho thêm được" là nghĩ ngược. Hai cái nhiệt kế trong @fig:bat-quiet-is-not-finished không trả lời câu hỏi ấy.

::: figure fig:bat-quiet-is-not-finished {fig=f2-06-quiet-is-not-finished width=1}
Trong hai bình có cùng lượng của cả hai chất, và hai nhiệt kế chỉ như nhau. Ở (a), các cặp đã thành và cái bể đã lấy nhiệt đi. Ở (b), chưa có gì xảy ra. Các hạt không vẽ theo tỉ lệ.
:::

## Lớn gấp mười {#sec:bat-larger}

Một thí nghiệm đã chạy tốt cả chục lần với một chiếc bình nhỏ. Bây giờ cần nhiều sản phẩm hơn, nên có người lấy thứ gì cũng gấp mười, trong một chiếc bình lớn gấp mười, với cùng cái bể và cùng thời gian. Bước này gọi là **tăng quy mô**. Vì sao lại có thể không ổn?

Nhiệt sinh ra trong *toàn bộ* chất lỏng. Nó đi ra qua *bề mặt*. Khi bạn làm một vật lớn lên, hai thứ ấy không tăng như nhau. Hãy lấy một khối lập phương cạnh 1 cm và một khối cạnh 2 cm. Khối lớn chứa gấp 8 lần, mà bề mặt chỉ gấp 4 lần. Cắt khối lớn thành những khối nhỏ, như trong @fig:bat-cube-and-eight-cubes, và bề mặt nhiều gấp đôi.

::: figure fig:bat-cube-and-eight-cubes {fig=f2-06-cube-and-eight-cubes width=1}
Cùng 8 cm³ ấy, khi là một khối và khi là tám khối.
:::

::: law law:bat-surface-and-size (Bề mặt và kích thước) {lean="none: hình học phổ thông, có phần suy ra trong bài"}
Hai chiếc bình có cùng hình dạng, và bình thứ hai chứa gấp $n$ lần. Khi đó bề mặt của nó lớn gấp $n^{2/3}$ lần, và tính cho mỗi lít thì nó có
$$ \frac{n^{2/3}}{n} = \frac{1}{\sqrt[3]{n}} $$ {#eq:bat-surface-and-size}
phần bề mặt so với bình thứ nhất.
:::

::: derivation der:bat-surface-and-size (Vì sao là căn bậc ba) {lean="none: hình học phổ thông"}
Hãy kéo mọi chiều dài của bình thứ nhất dài ra $s$ lần. Mỗi ô vuông nhỏ trên bề mặt dài ra $s$ lần và rộng ra $s$ lần, nên bề mặt tăng $s^2$ lần. Mỗi khối lập phương nhỏ ở bên trong tăng $s^3$ lần. Số lần sau cùng này ta đã gọi là $n$, vậy $s = \sqrt[3]{n}$. Bề mặt tính cho mỗi lít thay đổi $s^2/s^3 = 1/s$ lần, tức là $1/\sqrt[3]{n}$. Hình dạng nào cũng được. Chỉ cần nó giữ nguyên.
:::

::: example ex:bat-larger (Thứ gì cũng gấp mười)
Khi kích cỡ gấp 2, gấp 10 và gấp 100 lần thì bề mặt tính cho mỗi lít còn lại bao nhiêu? Ở cỡ nhỏ, việc cho chất kéo dài 30 phút. Ở cỡ gấp mười thì nên kéo dài bao lâu, nếu bể vẫn thế và chất lỏng không được phép ấm hơn?

Từ @eq:bat-surface-and-size: $1/\sqrt[3]{2} = 0{,}79$, $1/\sqrt[3]{10} = 0{,}46$ và $1/\sqrt[3]{100} = 0{,}22$.

Ở cỡ gấp mười, nhiệt gấp mười, còn bề mặt gấp 4,6. Mỗi xentimét vuông trong một phút chuyển được chừng ấy nhiệt như trước, không hơn. Vậy nhiệt phải đến chậm hơn $10/4{,}6 = 2{,}15$ lần. Thay cho 30 phút, việc cho chất cần 65 phút.
:::

Với một bình phản ứng thật thì đó chưa phải là toàn bộ sự thật, vì việc khuấy khác đi và thành bình dày hơn, và cả hai đều làm mọi chuyện tệ hơn. Phép tính là trường hợp tốt nhất. Bạn cũng biết mặt tốt của chính định luật này: một nồi súp to giữ ấm hàng giờ, còn một bát súp thì nguội trong vài phút. @fig:bat-scale-and-skin có đường cong cho chiếc bình.

::: figure fig:bat-scale-and-skin {fig=f2-06-scale-and-skin width=1}
Bề mặt tính cho mỗi lít, so với bình nhỏ. Thang phía dưới đi theo các bước nhân hai và nhân năm.
:::

## Thêm mười hai phần trăm {#sec:bat-twelve-percent}

Ngày 31 tháng 1 năm 2006, một bình phản ứng phát nổ trong một nhà máy nhỏ ở Morganton, North Carolina. Một công nhân thiệt mạng, và mười bốn người bị thương. Uỷ ban An toàn Hoá chất của Hoa Kỳ đã điều tra và công bố một bản báo cáo [@csb2007]. Mọi điều chương này đã kể đều có trong đó, ở cỡ một ngôi nhà.

Một khách hàng muốn mua nhiều hơn một chút so với lượng nhà máy làm trong một mẻ. Làm hai mẻ nhỏ thì tốn thời gian hơn, nên người ta làm mẻ lớn hơn, thêm 12 phần trăm. Nghe gần như chẳng đáng gì. Nhưng sản phẩm ấy làm theo hai bước, nạp lần đầu rồi cho thêm từ từ, và gần như toàn bộ phần thêm lại vào lần nạp đầu. Cộng với một thay đổi về dung môi, ngay lúc bắt đầu, bình chứa nhiều hơn thường lệ 45 phần trăm chất tham gia phản ứng, và đặc hơn 27 phần trăm. Phản ứng toả nhiệt nhanh gấp ít nhất 2,3 lần so với quy trình thường. @fig:bat-twelve-percent gom các con số ấy lại.

::: figure fig:bat-twelve-percent {fig=f2-06-twelve-percent width=1}
Mẻ cuối cùng ở Morganton, so với một mẻ bình thường [@csb2007]. Về nhiệt, báo cáo ghi là gấp ít nhất 2,3 lần.
:::

Bình ấy toả nhiệt đi bằng cách nào? Bằng hồi lưu. Dung môi sôi, một ống sinh hàn ở phía trên biến hơi trở lại thành chất lỏng, và công nhân theo dõi dòng chảy qua một ô kính. Bạn biết đó là một cách tốt. Nhưng một ống sinh hàn chỉ làm được chừng ấy. Không ai ở nhà máy có con số cho nó, và trong 30 năm, các ống của nó đã đóng một lớp cặn lấy mất ít nhất một phần tư khả năng ngày trước.

Sáng hôm ấy, phản ứng khởi đầu yếu hơn điều mà người công nhân đứng ở bình đã nghĩ. Rồi dòng chảy trong ô kính lớn lên, và trông bình thường. Vài phút sau, hơi rít ra ở nắp bình. Nó gặp một ngọn lửa hay một tia lửa, và toà nhà không còn nữa.

Bản báo cáo không đi tìm một người cẩu thả. Những người đứng ở bình chưa bao giờ được cho biết mẻ bình thường đã sát ranh giới đến đâu. Không có chuông báo động, và không có cách làm lạnh thứ hai. Trước đó không ai từng ngồi xuống với câu hỏi: cái gì có thể sai? Bản báo cáo cũng nêu tên điều mà ở trên gọi là sự tích tụ, trong số những thứ phải đo trước khi làm phản ứng lớn lên, với một mẫu nhỏ trong một dụng cụ đo nhiệt.

::: check chk:heat-that-comes-late
1. Trong một bình lạnh, đã cho một phần năm chất phản ứng mà nhiệt kế không nhúc nhích. Hãy đưa ra hai cách giải thích. Bạn làm gì để phân biệt chúng?
2. Chu kì bán rã trong bình là 1 phút, và việc cho chất kéo dài 30 phút. Đột nhiên việc cho chất dừng lại. Bao lâu thì gần như hết phần chất đang chờ?
3. Một mẻ được làm lớn gấp 8 lần, trong một bình cùng hình dạng. Nhiệt, bề mặt, và bề mặt tính cho mỗi lít thay đổi bao nhiêu lần?
4. Ở Morganton, mẻ lớn hơn 12 phần trăm. Con số nào khác trong báo cáo mới là con số quan trọng, và vì sao nó lớn hơn 12 phần trăm nhiều đến thế?
:::

Nhiệt tự đi từ chỗ ấm sang chỗ lạnh. Nó cần một lối ra có đủ bề mặt, và nó cần thời gian. Khi ấy, một phản ứng toả nhiều nhiệt có thể là một buổi chiều yên tĩnh bên cái phễu nhỏ giọt.
