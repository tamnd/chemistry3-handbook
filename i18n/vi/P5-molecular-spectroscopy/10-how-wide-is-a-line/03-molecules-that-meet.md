---
title: Những phân tử gặp nhau
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/03-molecules-that-meet.md
source_hash: 86e6f083
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đám đông là ngón tay {#sec:wid-crowd-as-finger}

Trở lại với cái cốc. Ngón tay không đổi nốt của nó. Ngón tay làm cho tiếng ngân ngắn đi, và điều đó làm cho nốt rộng ra.

Trong một chất khí, ngón tay là một phân tử khác. Trong lúc một phân tử lấy ánh sáng, điện tích của nó đung đưa cùng nhịp với sóng. Rồi có ai đó bay ngang qua, đủ gần để xô nó. Sau cú xô, phân tử vẫn dao động. Nhưng cú xô đã làm sự đung đưa *lạc nhịp*, nên nó tiếp tục từ một chỗ khác trong vòng của mình, hoặc cú xô đã đổi chuyển động quay của phân tử (@fig:wid-meeting). Cách nào thì sóng cũ cũng đã chấm dứt. Với ánh sáng, điều này cũng tệ như một lần dừng hẳn. Sóng trước cú xô và sóng sau cú xô không khớp với nhau, nên mỗi đoạn được tính như một sóng ngắn riêng. Và một sóng ngắn thì rộng.

::: figure fig:wid-meeting {fig=p5-10-meeting-cuts-the-wave width=1}
Một phân tử trong một chất khí, và ở dưới là sự đung đưa của điện tích của nó. Mỗi cuộc gặp làm sự đung đưa lạc nhịp. Các đoạn giữa những cuộc gặp là những sóng ngắn. Hình vẽ phỏng, với các thời gian tự nghĩ ra.
:::

Các đoạn ngắn đến đâu? Điều đó tuỳ các phân tử gặp nhau thường xuyên ra sao, và việc này đi theo số phân tử. Với lượng khí gấp đôi, trong cùng một thời gian một phân tử gặp số phân tử khác gấp đôi, các đoạn ngắn đi một nửa, và vạch rộng gấp đôi.

::: law law:wid-pressure (Bề rộng và áp suất) {evidence=xp:wid-fourteen-lines lean="none: một quy tắc từ phép đo; lí do là một phép đếm các cuộc gặp"}
Ở một nhiệt độ, bề rộng do các cuộc gặp lớn lên cùng nhịp với áp suất:
$$ \Gamma_\text{gặp} = \gamma_1 p_1 + \gamma_2 p_2 + \dots $$ {#eq:wid-pressure}
Mỗi loại khí trong ống có áp suất riêng $p_i$ và con số riêng $\gamma_i$, tức bề rộng cho mỗi đơn vị áp suất. Đó là **sự mở rộng vạch do áp suất**.
:::

Quy tắc đúng khi một cuộc gặp ngắn so với thời gian giữa hai cuộc gặp. Trong một chất khí thì đúng là như vậy. Trong một chất lỏng, một phân tử lúc nào cũng có láng giềng, và ở đó hình ảnh về từng cuộc gặp riêng lẻ không còn dùng được.

## Mười bốn vạch đã đo {#sec:wid-fourteen-lines}

Phép đo năm 2002 được làm chính vì điều này.

::: experiment xp:wid-fourteen-lines (Mười bốn vạch và một tia laser hẹp)
Hai người ở phòng thí nghiệm quốc gia của Hoa Kỳ gửi ánh sáng của một tia laser qua carbon monoxide. Tia laser hẹp hơn các vạch rất nhiều. Họ theo dõi từng vạch trong mười bốn vạch từ khoảng một phần mười áp suất thường đến hơn áp suất thường một chút, và các bề rộng tăng theo một đường thẳng [@swann2002].
:::

Với vạch ở đầu chương, họ tìm được 0,315 pm cho mỗi kilôpascal. Theo đơn vị của chúng ta, đó là 0,00128 cm⁻¹, và ở áp suất thường thì thành 0,130 cm⁻¹.

::: figure fig:wid-against-pressure {fig=p5-10-width-against-pressure width=1}
Bề rộng của vạch ở 6377,4 cm⁻¹ theo áp suất, trên các thang logarit. Đường đi lên là mức tăng đo được, 0,00128 cm⁻¹ cho mỗi kilôpascal. Đường nằm ngang là bề rộng do chuyển động, tính từ khối lượng. Đường cong là cả hai gộp lại.
:::

@fig:wid-against-pressure cho thấy hai thế giới. Ở bên trái, khí loãng, và bề rộng chẳng bận tâm gì đến áp suất, vì chuyển động thắng. Ở bên phải, các cuộc gặp thắng, và bề rộng leo lên. Ở giữa là một chỗ rẽ.

::: example ex:wid-where-they-cross (Chỗ rẽ)
Ở áp suất nào hai bề rộng bằng nhau, với vạch ở 6377,4 cm⁻¹? Còn với một vạch ở 2143 cm⁻¹?

**Lời giải.** Bề rộng do chuyển động là 0,0148 cm⁻¹. Hãy chia nó cho mức tăng:
$$ p = \frac{\qty{0.0148}{}\ \mathrm{cm^{-1}}}{\qty{0.00128}{}\ \mathrm{cm^{-1}/kPa}} = \qty{11.6}{}\ \mathrm{kPa}, $$
hơn một phần mười áp suất thường một chút. Với vạch ở 2143 cm⁻¹, chuyển động tạo ra 0,0050 cm⁻¹. *Nếu* một cuộc gặp làm phiền vạch này nhiều như vạch kia, chỗ rẽ nằm ở 3,9 kPa. Chữ "nếu" này là giả định của chúng tôi, và ở đây chúng tôi không có phép đo nào cho nó. Nhưng hãy nhìn điều không thay đổi: một vạch đứng càng thấp trên thang thì các cuộc gặp thắng càng sớm. Với các vạch quay ở vùng sóng vô tuyến, chúng gần như luôn luôn thắng.
:::

::: example ex:wid-one-atmosphere (Một phân tử giữ nhịp được bao lâu?)
Vạch có bề rộng 0,130 cm⁻¹ ở áp suất thường. Một đoạn sóng dài bao lâu?

**Lời giải.** Các cuộc gặp chấm dứt *sự đung đưa*, và phần lớn trong số đó để yên năng lượng dao động. Vậy chúng ta lấy thời gian sống của sự đung đưa từ @eq:wid-life:
$$ \tau_\mathrm{s} = \frac{1}{\pi c\,\Gamma} = \frac{1}{\pi\times\qty{2.998e10}{}\ \mathrm{cm/s}\times\qty{0.130}{}\ \mathrm{cm^{-1}}} = 82\ \mathrm{ps}. $$
Trong 82 ps, phân tử quay khoảng bảy mươi vòng và dao động hơn năm nghìn lượt. Rồi nó lạc nhịp.

*Hãy so với một phép đếm.* Nếu các phân tử là những viên bi cứng, chỉ làm phiền nhau khi chạm nhau, bạn có thể đếm các cuộc gặp như P4 làm trong Chương 7. Với kích thước của nitơ, gần bằng kích thước của carbon monoxide, cứ khoảng 140 ps lại có một cuộc gặp. Vạch thì nói 82 ps. Vậy các phân tử đã làm phiền nhau ngay khi đi ngang qua nhau ở một khoảng cách nào đó, trước khi chúng chạm nhau.
:::

Mười bốn vạch còn kể thêm một điều, và đó là một bất ngờ nhỏ. Chúng không tăng cùng một tốc độ (@fig:wid-by-line).

::: figure fig:wid-by-line {fig=p5-10-measured-width-by-line width=1}
Mỗi vạch được bao nhiêu bề rộng ở áp suất thường, theo số $J$ của chuyển động quay mà nó xuất phát. Đo được, từ Bảng 1 của [@swann2002]. Các thanh cho thấy hai độ lệch chuẩn.
:::

Một phân tử quay chậm có mức kế tiếp ở ngay gần, và một kẻ qua đường dễ dàng xô nó sang đó. Một phân tử quay nhanh phải bước một bậc lớn, và điều đó hiếm khi xảy ra. Vì vậy các vạch ở gần giữa dải là những vạch rộng nhất. Khi bạn đọc ở đâu đó "bề rộng do áp suất của carbon monoxide", hãy hỏi: *của vạch nào?*

## Chỗ giữa ở yên {#sec:wid-middle-stays}

Bây giờ đến dự đoán của bạn. Lượng khí gấp năm lần, vẫn cùng một chất khí: ở giữa vạch, ánh sáng có thiếu nhiều hơn không?

Hãy nghĩ đến hai con số. *Diện tích* của vạch, đo theo độ hấp thụ, đếm các phân tử. Mỗi phân tử trong chùm sáng góp phần của mình, và phần ấy chất thành một đống hẹp hay trải thành một đống dẹt thì cũng như nhau. Vậy diện tích lớn gấp năm lần. *Bề rộng* cũng lớn gấp năm lần. Còn độ cao là diện tích chia cho bề rộng, chỉ sai khác một thừa số cố định. Năm chia cho năm là một.

*Chỗ giữa của vạch ở yên.* Mọi phân tử mới đều đi vào hai bên (@fig:wid-more-same).

::: figure fig:wid-more-same {fig=p5-10-more-of-the-same-gas width=1 interactive=more-of-the-same-gas}
Thêm nữa vẫn chất khí ấy trên cùng quãng đường: vạch ở 6377,4 cm⁻¹. Lúc đầu nó sâu thêm, rồi về sau chỉ rộng ra. Tính từ mức tăng đo được của bề rộng và diện tích cho một phân tử.
:::

Điều này đúng khi các cuộc gặp đã thắng. Trong chất khí loãng ở phía trái của chỗ rẽ, bề rộng do chuyển động quyết định, và ở đó thêm khí thì vạch sâu thêm, như ai cũng nghĩ. Trong dự đoán của chúng ta, áp suất đi từ 27 đến 133 kPa, và phần ánh sáng bị thiếu đi từ 16,4 đến 18,0 phần trăm. Nếu bạn viết "vẫn thế", bạn đúng trong phạm vi bề dày của nét vẽ trong hình. Nếu bạn viết "gấp năm lần", bạn có nhiều bạn đồng hành, và @sec:wid-misconceptions có một trang dành cho bạn.

::: example ex:wid-eighteen-percent (Có thật không?)
Chúng ta có một con số mà không ai bảo chúng ta phải tin. Với khí tinh khiết ở 133 kPa và quãng đường 80 cm, phép tính của chúng tôi nói rằng ở giữa vạch thiếu 18,0 phần trăm ánh sáng. Phòng thí nghiệm đã thấy gì?

**Lời giải.** Bài công bố cho biết các vạch của khí này sâu từ "vài phần trăm đến 18 %", đo với ánh sáng hẹp hơn các vạch rất nhiều [@gilbert2002, page 1]. Vạch của chúng ta là một trong những vạch mạnh nhất, nên nó phải ở gần đầu trên, và đúng là như thế.

*Những gì đã đi vào con số của chúng tôi?* Diện tích cho một phân tử từ một danh sách các vạch [@exomolco], bề rộng đo được, và số phân tử từ @eq:gas-ideal-count. Độ sâu không đi vào đâu cả. Vì vậy sự trùng khớp này mới đáng giá.
:::

Còn với một chất khí khác? Nếu nitơ đi vào mà carbon monoxide vẫn giữ nguyên lượng, thì diện tích ở yên, vì trong chùm sáng vẫn là chính các phân tử ấy. Bề rộng thì tăng. Vậy vạch lún xuống (@fig:wid-more-other). Đó là thêm một lí do để đừng tin một độ cao.

::: figure fig:wid-more-other {fig=p5-10-more-of-another-gas width=1}
Ba lần cùng một lượng carbon monoxide, tinh khiết và với nitơ. Ba diện tích bằng nhau. Tính cho 5 kPa carbon monoxide; chúng tôi giả định rằng một cuộc gặp với nitơ làm phiền nhiều như một cuộc gặp với carbon monoxide.
:::

## Hai hình dạng {#sec:wid-two-shapes}

Chuyển động và các cuộc gặp có thể tạo ra cùng một bề rộng. Bạn còn thấy được cái nào đã làm việc ở đó không? Được, nếu bạn nhìn vào chân của vạch.

::: definition def:wid-lorentz-and-gauss (Hai hình dạng)
Gọi $u$ là khoảng cách tới điểm giữa, đếm theo đơn vị là toàn bộ bề rộng $\Gamma$. Một vạch có độ cao 1 có dạng
$$ \text{do chuyển động (Gauss):}\quad 2^{-(2u)^2}, \qquad \text{do sóng bị cắt (Lorentz):}\quad \frac{1}{1+(2u)^2}. $$ {#eq:wid-shapes}
:::

Cả hai bằng $\tfrac12$ tại $u = \tfrac12$, và phải như thế. Ra xa hơn, chúng chia tay nhau. Ở cách điểm giữa hai bề rộng rưỡi, dạng Gauss đã hạ xuống còn 3 phần 100 triệu. Dạng Lorentz ở đó vẫn còn 4 phần trăm (@fig:wid-two-shapes). Người ta gọi những cái chân dài này là *cánh* của vạch.

::: figure fig:wid-two-shapes {fig=p5-10-two-shapes width=1}
Hình dạng do chuyển động và hình dạng của một sóng bị cắt, có cùng độ cao và cùng bề rộng. Bên phải là chính hai đường cong ấy trên một thang logarit. Tính ra.
:::

Các cánh trông chẳng đáng gì, vậy mà chúng mang nhiều thứ. Trong phạm vi toàn bộ bề rộng quanh điểm giữa có 76 phần trăm diện tích của một vạch dạng Gauss, và chỉ 50 phần trăm của một vạch dạng Lorentz. Nửa kia nằm ở ngoài. Trong Chương 13, các cánh của carbon dioxide sẽ lấy ánh sáng mà không điểm giữa nào còn lấy được nữa.

Một vạch thật có cả hai hình dạng trong nó. Chuyển động trải các phân tử ra trên nhiều màu, rồi mỗi phân tử lại có sóng bị cắt riêng của mình. Hình dạng trộn lẫn này mang tên Voigt. Làm khớp nó với các điểm là một nghề riêng, và A9 dạy nghề ấy. Ở đây, một ước lượng tốt cho bề rộng của hình dạng trộn là đủ:

$$ \Gamma \approx \qty{0.53}{}\,\Gamma_\text{gặp} + \sqrt{\qty{0.22}{}\,\Gamma_\text{gặp}^2 + \Gamma_\mathrm{D}^2}. $$ {#eq:wid-both}

Đặt số 0 cho một trong hai, và cái kia hiện ra, gần như đến chữ số cuối cùng. Chúng tôi đã thử quy tắc này với phép tính của chính mình, và nó đúng trong khoảng một phần trăm.

::: check chk:wid-area-or-height
Hai ống chứa cùng một loại khí, và một trong hai ống còn có thêm một khí khác. Trong ống nào có nhiều phân tử của loại khí lấy ánh sáng hơn (@fig:wid-check-area)?
:::

::: figure fig:wid-check-area {fig=p5-10-check-area-or-height width=0.85}
Hai vạch ở cùng một chỗ. Các ô có kích thước như nhau, nên bạn đếm được. Các con số là do chúng tôi tự nghĩ ra.
:::
