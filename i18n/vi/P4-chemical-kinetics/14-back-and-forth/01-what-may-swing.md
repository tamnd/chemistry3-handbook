---
title: Cái gì có thể dao động
source: content/P4-chemical-kinetics/14-back-and-forth/01-what-may-swing.md
source_hash: 4bcd276b
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu với định luật của cô giáo. Trong bình kín, ở nhiệt độ và áp suất không đổi, năng lượng Gibbs của hỗn hợp giảm khi còn có gì đó phản ứng, và ở điểm thấp nhất thì phản ứng dừng (@der:ext-one-minimum). Đó là nguyên lí thứ hai của nhiệt động lực học, nói bằng ngôn ngữ của một chiếc bình. Chưa ai tìm thấy ngoại lệ nào, và chương này cũng không có.

## Con lắc là chuyện khác {#sec:osc-pendulum}

Nghe "tới rồi lui", ta nghĩ ngay đến con lắc. Nó ở trên cao một bên, rơi xuống, chạy qua chỗ thấp nhất rồi leo lên bên kia. Vì sao nó không dừng ở dưới đáy? Vì ở đó nó đang chạy nhanh. Nó có khối lượng, và tốc độ đưa nó đi tiếp.

Phản ứng không có gì giống thế. Tốc độ của phản ứng tuỳ vào hỗn hợp lúc này, không tuỳ vào việc một giây trước nó nhanh đến đâu. Ở điểm thấp nhất, chiều thuận và chiều nghịch nhanh như nhau, và không có gì đưa hỗn hợp đi tiếp.

::: figure fig:osc-pendulum {fig=p4-14-pendulum-is-another-thing width=1}
Con lắc nhanh nhất ở chỗ thấp nhất và chạy qua đó. Hỗn hợp trong thung lũng thì ở chỗ thấp nhất không còn gì đẩy nữa, và nó ở lại đó.
:::

::: law law:osc-no-crossing (Trong bình kín không có đường lui) {lean="none: hệ quả của nguyên lí thứ hai của nhiệt động lực học"}
Trong bình kín ở nhiệt độ và áp suất không đổi, năng lượng Gibbs giảm chừng nào còn có gì đó phản ứng:
$$ \frac{\mathrm{d}G}{\mathrm{d}t} < 0. $$ {#eq:osc-only-down}
Vì vậy thành phần nào hỗn hợp đã rời bỏ thì không bao giờ trở lại, và hỗn hợp không bao giờ dao động qua trạng thái nghỉ của nó.
:::

Câu thứ hai suy ra từ câu thứ nhất chỉ trong một bước. Năng lượng Gibbs đi liền với thành phần: cùng những lượng ấy, ở cùng nhiệt độ và áp suất, thì có cùng $G$. Nếu một thành phần trở lại, giá trị $G$ cũ cũng phải trở lại. Nhưng từ đó đến nay $G$ đã giảm.

Vậy cô giáo đúng ở một điều. Không hỗn hợp kín nào có thể đi từ trạng thái 1 sang trạng thái 2 rồi trở về trạng thái 1.

## Đọc lại định luật một lần nữa {#sec:osc-read-again}

*Một thành phần không bao giờ trở lại.* Thành phần là danh sách của **tất cả** các lượng. Định luật nói rằng cả danh sách không bao giờ lặp lại. Nó có nói rằng không con số riêng lẻ nào trong danh sách được lên xuống không?

Không. Hãy nghĩ đến một ngày đi bộ từ một căn nhà trên núi xuống. Độ cao của bạn so với mặt biển chỉ giảm. Khoảng lệch của bạn sang trái hay sang phải thì có thể đổi qua đổi lại cả trăm lần. Không định luật nào về độ cao cấm điều đó.

Trong hỗn hợp cũng vậy. Năng lượng Gibbs là độ cao. Một chất ẩn, chỉ có rất ít, là khoảng lệch trái phải. Trong khi rất nhiều nhiên liệu cháy chậm, một chút của chất khác có thể tăng rồi giảm, miễn là tổng cộng thì đi xuống.

Đây có phải chỉ là một hình ảnh đẹp không? Ta nên dựng một trường hợp và kiểm tra. Dưới đây là ba giai đoạn, giai đoạn nào cũng có chiều nghịch, nên có một trạng thái nghỉ thật sự:
<!-- chb:allow Q002 a scheme with letters: the last step turns one substance into another -->
$$ \ce{A + X <=> 2X}, \qquad \ce{X + Y <=> 2Y}, \qquad \ce{Y <=> P}. $$

X làm ra thêm X từ nhiên liệu A. Y làm ra thêm Y từ X. Và Y biến thành sản phẩm P. @sec:two-equations-of-lotka sẽ xem kĩ bộ ba này. Bây giờ ta để một chương trình đưa nó đi tới bằng những bước thời gian nhỏ. Lúc đầu có 0,96 A, 0,02 X và 0,02 Y, và giai đoạn nào cũng có hằng số cân bằng 1000.

::: figure fig:osc-down-the-hill {fig=p4-14-down-the-hill-with-waves width=1}
Một bình kín trong mô hình. Đồ thị trên có hai chất ẩn, tính bằng phần của toàn bộ. Chúng dao động mười lần trước mắt bạn. Đồ thị dưới có năng lượng Gibbs của chính hỗn hợp ấy, tính từ A nguyên chất. Nó giảm ở từng bước trong 3000 bước mà chúng tôi giữ lại, từ −0,6 đến −17,3 $RT$.
:::

Đấy. Hai chất lên xuống mười lần, còn năng lượng Gibbs thì không biết gì về chuyện đó. Nó giảm suốt. Không định luật nào bị phạm, và cũng chưa từng có định luật nào lâm nguy.

::: definition def:osc-oscillating-reaction (Phản ứng dao động) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một **phản ứng dao động**, lượng của một số chất nằm giữa chất đầu và chất cuối tăng rồi giảm, lặp đi lặp lại, trong khi cả phản ứng chạy theo một chiều.
:::

## Nhiên liệu thì làm gì {#sec:osc-fuel}

Còn điều bạn đã dự đoán? @fig:osc-fuel có nhiên liệu của chính lần chạy ấy.

::: figure fig:osc-fuel {fig=p4-14-starting-stuff-goes-down width=1}
Nhiên liệu A trong cùng chiếc bình. Các dấu chỉ những lúc X ở đỉnh. Đường cong là một cầu thang có bậc đã mòn: dốc hơn một chút ở mỗi đỉnh, thoải hơn một chút ở giữa, và không bao giờ đi lên.
:::

Ở mười đỉnh, A còn 0,95; 0,83; 0,73; 0,63; 0,54; 0,46; 0,38; 0,32; 0,26 và 0,20. Nhiên liệu giảm trong mỗi lượt và không bao giờ tăng. Nếu bạn đã vẽ một làn sóng leo trở lại độ cao cũ thì bạn đã vẽ một hỗn hợp tự làm lại nhiên liệu của mình. Trong bình không có gì trả nổi cái giá ấy.

Hãy xem cả thời gian. Các đỉnh đứng ở 0,7; 9,4; 18,8; 28,8 và cứ thế tiếp, đỉnh thứ mười đứng ở 112. Khoảng cách tăng từ 8,7 lên 17,7. Lượt sau chậm hơn lượt trước, vì nó có ít nhiên liệu hơn. Dao động trong bình kín thì già đi.

Vậy ta có ba quy tắc, và bạn sẽ cần chúng trong suốt phần còn lại của chương.

1. *Không bao giờ quanh cân bằng.* Không hỗn hợp nào dao động quanh trạng thái nghỉ của nó.
2. *Luôn là những chất ẩn.* Các chất nằm giữa chất đầu và chất cuối thì có thể dao động. Nhiên liệu chỉ giảm và sản phẩm cuối chỉ tăng, nếu bạn tính mỗi thứ cùng với mọi chất ẩn đã sinh ra từ nó hoặc sẽ biến thành nó.
3. *Chỉ khi còn xa trạng thái nghỉ.* Khi còn nhiều nhiên liệu, trên sườn đồi có chỗ để bước sang ngang. Gần điểm thấp nhất thì không còn chỗ.

::: derivation der:osc-near-rest (Vì sao gần trạng thái nghỉ không có gì dao động) {lean="none: một phác thảo cho một cặp chất ẩn, với nguyên lí cân bằng chi tiết làm giả thiết"}
Hãy xét hai chất ẩn ở gần trạng thái nghỉ, và gọi khoảng cách của chúng đến trạng thái nghỉ là $u$ và $v$. Gần điểm thấp nhất, ngọn đồi là một cái bát, $G - G_\mathrm{min} \approx \tfrac12(\alpha u^2 + \beta v^2)$ với $\alpha$ và $\beta$ dương, khi ta chọn hai khoảng cách cho thích hợp.

*Bước 1.* Dao động quanh trạng thái nghỉ là một con đường đi vòng quanh nó: $u$ lớn nhất khi $v$ đi qua số không, và cứ thế tiếp. Con đường như thế cần một phần xoay trong các phương trình, phần đẩy $v$ lên khi $u$ dương và đẩy $u$ xuống khi $v$ dương.

*Bước 2.* Ở trạng thái nghỉ, giai đoạn nào cũng chạy theo chiều thuận nhanh bằng theo chiều nghịch. Các nhà hoá học gọi đó là nguyên lí cân bằng chi tiết. Nó làm cho sức đẩy của $u$ lên $v$ và sức đẩy của $v$ lên $u$ bằng nhau, khi ta đo cả hai bằng đơn vị của cái bát.

*Bước 3.* Hai sức đẩy bằng nhau thì cùng dấu, còn phần xoay thì cần hai dấu trái nhau. Vậy không có gì xoay cả. Mỗi khoảng cách là một tổng của những hàm mũ giảm dần. Nó có thể đi qua số không một lần, nhưng nó không dao động.
:::

Đây là một phác thảo, không phải một chứng minh đầy đủ. Zhabotinsky, người bạn sẽ gặp ở @sec:in-a-dish-and-in-history, nói gọn kết quả trong một câu: cân bằng chi tiết cấm dao động ở gần cân bằng, nên dao động cần một hệ ở xa cân bằng [@zhabotinsky2007].

## Bình kín và bể được nạp {#sec:osc-closed-and-open}

Trong bình kín, màn diễn phải kết thúc. Muốn nó chạy tiếp thì phải nạp cho nó: để nhiên liệu mới chảy vào và chất lỏng cũ chảy ra, với cùng một nhịp. Khi ấy hỗn hợp ở xa trạng thái nghỉ chừng nào bạn còn trả tiền nhiên liệu. Một bể có cánh khuấy như thế là dụng cụ thường dùng cho loại công việc này [@field2007], và P17 xem xét những mạng lưới giai đoạn trong các bể như vậy.

::: figure fig:osc-closed-open {fig=p4-14-closed-and-open width=1}
Hai mô hình. Bên trái là bình kín của @fig:osc-down-the-hill, được theo dõi đến khi sóng tắt. Bên phải là một bể được nạp, với một dao động không có hồi kết. Cái bể là một mô hình của @sec:a-loop-that-all-ways-reach, trong đó nhiên liệu được giữ không đổi.
:::

Chính bạn là một cái bể như thế. Tim bạn đã đập từ trước khi bạn ra đời, và nó không nằm trong bình kín. Sáng nay bạn đã ăn sáng.

::: check chk:what-may-swing
1. @fig:osc-check-may-swing có bốn đường cong. Có người nói rằng cả bốn đều đến từ một bình kín. Những đường nào có thể là thật?
2. "Sau mỗi lượt, hỗn hợp trở về điểm xuất phát, vì màu trở lại như cũ." Mấy chữ *điểm xuất phát* sai ở đâu?
3. Trong bình kín của mô hình, khoảng cách giữa hai đỉnh tăng từ 8,7 lên 17,7. Bạn sẽ thấy gì trong một bể được nạp?
:::

::: figure fig:osc-check-may-swing {fig=p4-14-check-may-it-swing width=1}
Cho câu 1. Bốn đường cong của một bình kín, theo thời gian. Tất cả đều do chúng tôi đặt ra.
:::
