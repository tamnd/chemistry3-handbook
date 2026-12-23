---
title: Đọc một thang đo
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/03-reading-a-scale.md
source_hash: 7c7c2204
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn còn nhớ đồng xu mà bạn đã đặt lên cân nhà bếp bốn mươi lần chứ? Giả sử đó là một đồng một euro mới. Trong một nghiên cứu với 2000 đồng xu như thế, trung bình là 7,52 g [@shkedy2006], và ta lấy một đồng có đúng khối lượng này. Cân chỉ hiện số gam nguyên. Nó hiện 8 g. Bạn lấy đồng xu ra rồi đặt lại, và nó lại hiện 8 g. Sau bốn mươi lần, danh sách của bạn có bốn mươi số bằng nhau (@fig:val-coin-forty-times).

::: figure fig:val-coin-forty-times {fig=f3-01-coin-forty-times width=0.85}
Bốn mươi lần số hiện của một đồng xu đều bằng nhau, và điều mà chúng còn để ngỏ. Mọi khối lượng trong đoạn tô màu đều cho số hiện 8 g.
:::

Bốn mươi nhân chứng nói giống nhau, và tất cả đều sai 0,48 g. Chúng nói giống nhau vì tất cả đều làm cùng một việc. Cân tìm số nguyên gần nhất rồi bỏ phần còn lại. Hỏi nó một nghìn lần thì cả nghìn lần nó bỏ đúng phần ấy.

## Số hiện giấu đi điều gì {#sec:val-what-a-display-hides}

Cân có thể bỏ đi bao nhiêu? @fig:val-scale-through-a-lens nhìn trục khối lượng qua một chiếc kính lúp. Đồng xu 7,52 g và đồng xu 8,48 g hơn kém nhau gần một gam, mà cả hai đều hiện 8 g. Đồng xu 7,48 g và đồng xu 7,52 g gần như bằng nhau, vậy mà cân hiện 7 g và 8 g.

::: figure fig:val-scale-through-a-lens {fig=f3-01-scale-through-a-lens width=1 interactive=scale-through-a-lens}
Ba khối lượng trên một cái cân chỉ hiện số gam nguyên. Số hiện nhảy ở chính giữa hai vạch, còn ở mọi chỗ khác nó đứng yên.
:::

::: definition def:val-resolution (Độ phân giải) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
**Độ phân giải** của một bộ phận hiển thị là hiệu nhỏ nhất giữa hai số hiện mà bạn phân biệt được [@jcgm2012, 4.15]. Khi một cái cân làm tròn đến từng bước cỡ $d$, độ phân giải của nó là $d$.
:::

Vậy hãy đọc số hiện từ phía ngược lại. "8 g" không gọi tên một điểm. Nó gọi tên mọi khối lượng từ 7,5 đến 8,5 g, mỗi bên nửa bước. Số hiện $R$ của một cái cân làm tròn ứng với khoảng từ $R - d/2$ đến $R + d/2$.

## Một con số cho phần bị giấu {#sec:val-one-number-for-the-step}

Một khoảng từ 7,5 đến 8,5 g thì trung thực nhưng cồng kềnh. Ta muốn có một con số cho biết số hiện thường cách khối lượng bao xa. Khoảng cách lớn nhất là nửa bước, và như thế là quá bi quan, vì nó chỉ xảy ra ở mép. Khoảng cách nhỏ nhất là không, và như thế là quá lạc quan. Cái gì nằm ở giữa?

Ta không biết gì về chỗ của khối lượng trong bước ấy. Vì vậy ta coi mọi chỗ như nhau, rồi lấy trung bình trên tất cả. Không thể lấy trung bình của các khoảng cách có dấu, vì cộng và trừ triệt tiêu nhau. Trước hết ta bình phương các khoảng cách, lấy trung bình, rồi cuối cùng quay lại bằng một căn bậc hai. Chương 3 làm đúng như vậy với độ phân tán của các số đọc. @fig:val-ten-digits cho thấy hai bước đầu.

::: figure fig:val-ten-digits {fig=f3-01-ten-digits width=0.85}
Bước từ 7,5 đến 8,5 g, cắt thành mười mảnh. Mỗi thanh là khoảng cách từ một mảnh đến số hiện, và con số ở trên thanh là bình phương của khoảng cách ấy.
:::

::: derivation der:val-step (Điều chưa chắc mà một bước số để lại) {lean="none: phép cộng này là sơ cấp, phần còn lại là việc chọn một mô hình"}
1. Cắt bước từ 7,5 đến 8,5 g thành mười mảnh bằng nhau, như trong @fig:val-ten-digits. Điểm giữa của chúng là 7,55; 7,65 và cứ thế đến 8,45 g. Cả mười mảnh có khả năng như nhau.
2. Khoảng cách của chúng đến 8 g là 0,05; 0,15; 0,25; 0,35 và 0,45 g, mỗi khoảng cách có hai lần.
3. Tổng của năm bình phương là 0,4125 g². Lấy hai lần rồi chia cho mười thì được trung bình của các bình phương, 0,0825 g².
4. Căn bậc hai là 0,287 g.
5. Cắt mười mảnh thì còn thô. Thay mười mảnh bằng $K$ mảnh. Điểm giữa của mảnh thứ $j$ cách số hiện một khoảng $\left(j - \frac{K+1}{2}\right)\frac{d}{K}$. Dùng tổng của các bình phương đầu tiên, $1^2 + 2^2 + \dots + K^2 = \frac{1}{6}K(K+1)(2K+1)$, ta được trung bình của các bình phương là
$$ \left[\frac{(K+1)(2K+1)}{6} - \frac{(K+1)^2}{4}\right]\frac{d^2}{K^2} = \frac{K^2-1}{12}\cdot\frac{d^2}{K^2} = \frac{d^2}{12}\left(1 - \frac{1}{K^2}\right). $$
6. Với $K = 10$ và $d = \qty{1}{g}$, ta lại được 0,0825 g². Cắt càng mịn thì $1/K^2$ càng nhỏ. Cuối cùng còn lại $d^2/12$, và căn bậc hai của nó là
$$ u = \frac{d}{\sqrt{12}} = \qty{0.29}{}\,d. $$ {#eq:val-step}
:::

Vậy một cái cân có bước số 1 g để lại một độ không đảm bảo 0,29 g, và ta viết $\qty{8.00}{g} \pm \qty{0.29}{g}$. Loại con số này có tên riêng.

::: definition def:val-standard-uncertainty (Độ không đảm bảo đo chuẩn) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
**Độ không đảm bảo đo chuẩn** $u$ của một kết quả là khoảng cách điển hình giữa kết quả và giá trị thật, trong chừng mực ta biết được. Điển hình ở đây là căn bậc hai của trung bình các bình phương. Trong sách này, con số đứng sau dấu ± là một độ không đảm bảo đo chuẩn.
:::

Điển hình không phải là lớn nhất. @fig:val-rectangle vẽ bước số thành một khối phẳng, vì mọi chỗ trong đó có khả năng như nhau. Đoạn từ $R - u$ đến $R + u$ chiếm 58 phần trăm của khối. Trong 42 trên 100 trường hợp, khối lượng ở xa hơn $u$, và đồng xu của ta với 0,48 g là một trong số đó. Nhưng nó không bao giờ ở xa hơn nửa bước.

::: figure fig:val-rectangle {fig=f3-01-rectangle width=0.8}
Những chỗ mà khối lượng có thể nằm khi số hiện là 8 g. Một độ không đảm bảo đo chuẩn về mỗi phía bao được 58 phần trăm số chỗ ấy.
:::

## Cây thước của B. G. {#sec:val-step-of-the-ruler}

Nếu chỉ xét các vạch của cây thước, ta tin được bao nhiêu trong con số 0,0775 mm?

::: example ex:val-step (Bước chia của thước, tính cho một tờ giấy)
Các vạch cách nhau 1 mm. Nếu B. G. chỉ ghi vạch gần nhất thì độ không đảm bảo của xấp giấy là
$$ u = \frac{\qty{1}{mm}}{\sqrt{12}} = \qty{0.29}{mm}, \qquad \text{và cho một trong 160 tờ là} \qquad \frac{\qty{0.29}{mm}}{160} = \qty{0.0018}{mm}. $$
Em đã làm tốt hơn thế. Em ghi 12,4 mm, tức là em đã ước lượng phần mười giữa hai vạch. Nếu lần nào ước lượng cũng trúng phần mười thì bước là 0,1 mm, và độ không đảm bảo nhỏ hơn mười lần, \qty{0.00018}{mm} cho một tờ.
:::

Với độ không đảm bảo như thế, bốn kết quả của em phải khớp nhau đến khoảng 0,0002 mm. Nhưng chúng không khớp. Số lớn nhất và số nhỏ nhất hơn kém nhau 0,0025 mm, nhiều gấp mười bốn lần (@fig:val-step-or-scatter). Có lẽ em ước lượng phần mười không được tốt đến vậy. Youden cho rằng đây là lí do quan trọng hơn [@youden1984, page 28]. Chắc chắn em đã không ép các xấp giấy mạnh như nhau, và mỗi lần em mở sách ở một chỗ khác. Dù vì lí do gì, các vạch của thước không phải là vấn đề chính của em.

::: figure fig:val-step-or-scatter {fig=f3-01-step-or-scatter width=0.85}
Bốn kết quả của B. G. và hai độ không đảm bảo do thước, vẽ cùng một tỉ lệ. Bước 0,1 mm quá nhỏ để giải thích vì sao các kết quả khác nhau. Dữ liệu: [@youden1984, Table 1].
:::

Từ đây có một quy tắc mà bạn dùng được ngay. Hãy đo cùng một thứ vài lần rồi nhìn các số đọc.

- Chúng bằng nhau hết, hoặc nhảy qua lại giữa hai số cạnh nhau. Khi đó bước số giấu mọi thứ khác, và $d/\sqrt{12}$ phải có mặt trong kết quả của bạn.
- Chúng trải ra trên nhiều bước. Khi đó có một thứ khác mạnh hơn bước số. Độ phân tán cho biết nó mạnh đến đâu, và Chương 3 chỉ cách biến nó thành một con số.

Một cái cân mới có bước nhỏ hơn chỉ giúp được trong trường hợp thứ nhất.

## Hai cái bẫy {#sec:val-two-traps}

Không phải bộ phận hiển thị nào cũng làm tròn. Hãy hỏi tuổi một cậu bé còn hai tuần nữa là tròn mười hai, cậu sẽ nói mười một. Tuổi thì cắt bỏ phần lẻ, và phần lớn đồng hồ cũng vậy. Đồng hồ hiện 14:07 từ lúc 14:07:00 cho đến khoảnh khắc cuối cùng trước 14:08. Giờ thật không bao giờ sớm hơn số hiện, và điển hình thì muộn hơn nửa phút. Vậy với một số hiện cắt bỏ phần lẻ, chỗ giữa của khoảng là $R + d/2$. Độ không đảm bảo quanh chỗ giữa ấy vẫn là $d/\sqrt{12}$.

Cái bẫy kia là chính mắt bạn. Ở một ống đong thuỷ tinh, các vạch nằm trên mặt trước, còn điểm thấp nhất của mặt cong nằm ở giữa ống, phía sau các vạch. Nếu mắt đặt quá cao, đường nhìn của bạn đi chếch xuống qua mặt trước, và gặp các vạch ở phía trên mặt nước (@fig:val-eye-above). Bạn đọc ra số quá lớn.

::: figure fig:val-eye-above {fig=f3-01-eye-above width=0.8}
Một mặt nước và hai độ cao của mắt. Mắt ở trên nhìn chếch xuống 20° và đọc vạch cao hơn 0,45 cm. Thuỷ tinh làm đường nhìn gãy đi một chút, hình vẽ bỏ qua điều này.
:::

::: example ex:val-eye (Nhìn chếch xuống một ống đong)
Bên trong ống đong rộng 2,5 cm, vậy điểm giữa ở phía sau mặt trước 1,25 cm. Bạn nhìn chếch xuống 20°. Ở mặt trước, đường nhìn cao hơn
$$ \qty{1.25}{cm} \times \tan 20^\circ = \qty{0.45}{cm}. $$
Tiết diện là $\pi \times (\qty{1.25}{cm})^2 = \qty{4.9}{cm^2}$. Vậy bạn đọc dư $\qty{0.45}{cm} \times \qty{4.9}{cm^2} = \qty{2.2}{mL}$. Nếu mỗi mililít có một vạch thì bước chia chỉ để lại độ không đảm bảo 0,29 mL.
:::

Mắt không làm cho số đọc bấp bênh theo cách của bước chia. Nó dời số đọc, và lúc nào cũng dời lên. Nếu bạn ngồi nguyên trên một chiếc ghế mà đọc bốn mươi lần thì cả bốn mươi lần bạn đọc dư đúng 2,2 mL. Ta đã gặp chuyện này với đồng xu rồi: bốn mươi số đọc bằng nhau không chứng minh được gì.

::: check chk:reading-a-scale
1. Một nhiệt kế hiện từng bước 0,5 °C, và nó làm tròn. Bước số để lại độ không đảm bảo đo chuẩn bao nhiêu?
2. Một cái cân có bước số 1 g hiện 250 g cho một túi bột mì. Khối lượng của túi nằm giữa hai giá trị nào? Viết kết quả kèm độ không đảm bảo đo chuẩn.
3. Một đồng hồ bấm giờ cắt bỏ phần lẻ của giây và hiện 42 s. Giá trị tốt nhất của bạn cho thời gian là bao nhiêu, và nó chưa chắc đến đâu?
4. Bạn cân một lá thư mười lần trên cái cân có bước số 0,1 g. Tính bằng gam, bạn được 18,3; 18,9; 18,5; 18,1; 18,8; 18,4; 18,6; 18,2; 18,7 và 18,5. Một cái cân có bước số 0,01 g có giúp được bạn không?
:::

Bây giờ bước chia đã là một con số. Nhưng hãy nhìn vạch đầu tiên của một cây thước đã nằm nhiều năm trong cặp sách. Góc thước đã mòn, và không ai biết số không nằm ở đâu. Điều đó làm gì với các số đọc của bạn?
