---
title: Lít, kilôgam và tốc độ
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/02-litres-kilograms-and-speed.md
source_hash: 7e647942
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lít nước nặng một kilôgam, hoặc gần đến mức trong bếp không bao giờ thấy chỗ khác nhau. Đó là một sự thật dễ chịu, và nó làm ta sinh hư. Với dầu, sữa, không khí và hơi nước, lít và kilôgam đi hai đường khác nhau.

## Cây cầu mang tên khối lượng riêng {#sec:ucf-density}

Khối lượng riêng $\rho$ cho biết trong mỗi đơn vị thể tích có bao nhiêu khối lượng. Với một lưu lượng, nó làm đúng việc mà nó làm với một ca nước:
$$ \dot m = \rho\,\dot V . $$ {#eq:ucf-density}

Nhân hay chia? Hãy nhìn đơn vị, bạn không cần quy tắc nào. Kilôgam trên lít nhân với lít trên giờ cho kilôgam trên giờ, vì lít bị triệt tiêu. Nếu lỡ tay chia, bạn được lít bình phương, và chưa ai bán thứ ấy bao giờ.

Có một cái bẫy. Thể tích của cùng một dòng thay đổi khi dòng ấm lên hoặc bị nén. Khối lượng của dòng thì không. Vì thế các bảng về dòng được viết bằng kilôgam hoặc bằng mol, chứ không bằng lít. Máy bơm có thể đếm lít, nhưng phép cân bằng thì đếm kilôgam.

## Khối nước đi qua trong một giây {#sec:ucf-box-in-the-pipe}

Nước trong ống chảy nhanh bao nhiêu? Hãy tưởng tượng bạn tô màu phần nước đi qua một vạch trong đúng một giây. Đó là một khối tròn, rộng bằng lòng ống. Chiều dài của nó là quãng đường nước đi được trong một giây, và đó chính là tốc độ $v$.

::: figure fig:ucf-box-in-the-pipe {fig=t1-02-box-in-the-pipe width=1 interactive=ucf-box-in-the-pipe}
Phần nước đi qua vạch trong một giây. Thể tích của khối nước là lưu lượng, mặt đầu của nó có diện tích bằng lòng ống, và chiều dài của nó là tốc độ. Trong bản chuyển động, bạn xoay ống và thay đổi đường kính ống.
:::

Thể tích của khối nước này bằng diện tích nhân với chiều dài (@fig:ucf-box-in-the-pipe). Vậy
$$ \dot V = A\,v , $$ {#eq:ucf-speed}
trong đó $A$ là diện tích của lòng ống. Với ống tròn có đường kính $d$, ta có $A = \pi d^2/4$.

::: example ex:ucf-speed (Vòi nước trong hai cái ống)
*Câu hỏi.* Vòi nước của @ex:ucf-tap cho 7,5 L mỗi phút. Nước chảy nhanh bao nhiêu trong một ống có đường kính trong 20 mm, và nhanh bao nhiêu trong ống 10 mm?

*Đổi sang đơn vị tiện dùng.* 7,5 L/min là 0,125 L mỗi giây, hay $\qty{1.25e-4}{m^3/s}$.

*Ống rộng.* Lòng ống có diện tích
$$ A = \frac{\pi}{4} \times (\qty{0.020}{m})^2 = \qty{3.14e-4}{m^2} , $$
và tốc độ là
$$ v = \frac{\dot V}{A} = \frac{\qty{1.25e-4}{m^3/s}}{\qty{3.14e-4}{m^2}} = \qty{0.40}{m/s} . $$

*Ống hẹp.* Đường kính còn một nửa thì diện tích còn một phần tư, $\qty{0.785e-4}{m^2}$. Vẫn khối nước ấy phải dài gấp bốn:
$$ v = \frac{\qty{1.25e-4}{m^3/s}}{\qty{0.785e-4}{m^2}} = \qty{1.59}{m/s} . $$

*Nhìn lại.* 0,4 m/s là đi bộ chậm. 1,6 m/s là đi bộ nhanh. Cứ tám giây lại có một lít nước thong thả bước ra khỏi tường nhà bạn.
:::

## Hẹp và rộng {#sec:ucf-narrow-and-wide}

Điều này cũng trả lời câu hỏi ở mục *Dự đoán*. Nhiều người nói "nhanh gấp đôi". Thật ra là gấp bốn. Đường kính giảm một nửa theo cả hai chiều, chiều trái phải *và* chiều trên dưới, nên lòng ống chỉ còn một phần tư diện tích.

::: figure fig:ucf-narrow-and-wide {fig=t1-02-narrow-and-wide width=1}
Cùng một lưu lượng trong hai ống nối với nhau. Khối nước tô màu có thể tích như nhau ở cả hai ống. Trong ống hẹp, với đường kính bằng một nửa, khối ấy dài gấp bốn.
:::

Hãy nhìn lại hai khối nước trong @fig:ucf-narrow-and-wide. Vì sao chúng phải có cùng thể tích? Vì nước không còn chỗ nào khác để đi. Nếu nước ra ở đầu hẹp nhiều hơn nước vào ở đầu rộng thì phần dư phải từ hư không mà ra. Nếu nước ra ít hơn thì ống phải phình lên.

::: theorem thm:ucf-continuity (Qua chỗ này bao nhiêu, qua mọi chỗ bấy nhiêu) {lean="none: suy ra từ định nghĩa của lưu lượng và từ chỗ không có gì tích lại, và bài đọc nêu lí do bằng lời"}
Một chất lỏng chảy trong một ống đầy, không có nhánh rẽ, không rò rỉ, và không có gì tích lại ở giữa. Khi đó lưu lượng thể tích ở mọi chỗ đều bằng nhau:
$$ A_1 v_1 = A_2 v_2 . $$ {#eq:ucf-continuity}
:::

Quy tắc này là của *chất lỏng*, vì chất lỏng giữ nguyên thể tích. Chất khí có thể bị nén lại trên đường đi, và khi đó số lít của nó thay đổi. Với chất khí, lưu lượng *khối lượng* mới bằng nhau ở mọi chỗ, miễn là không có gì tích lại.

Quy tắc có đúng trong một đường ống thật không? Đây là một đường ống dài 1288 km. Nó dẫn dầu xuyên qua Alaska, và có đường kính 1,22 m. Năm 2015, mỗi ngày nó chuyển 80 836 m³ dầu [@wikipediatransalaska2026]. Đó là 0,936 m³ mỗi giây. Lòng ống rộng 1,17 m², nên dầu phải chảy với tốc độ 0,80 m/s, bằng tốc độ của người đi dạo. Đi từ đầu này đến đầu kia, nó cần
$$ \frac{\qty{1288000}{m}}{\qty{0.80}{m/s}} = \qty{1.61e6}{s} , $$
gần 19 ngày. Cũng nguồn ấy cho biết năm 2018, với lưu lượng gần như vậy, một giọt dầu đi mất 18 ngày. Năm 1988, khi đường ống chảy nhiều nhất, thời gian ấy là bốn ngày rưỡi. Bạn có thể kiểm tra con số này bằng lưu lượng của năm đó trong @exr:ucf-hose.

## Chất khí phải kèm theo thời tiết {#sec:ucf-gas-weather}

"Cái quạt này chuyển 100 m³ không khí mỗi giờ." Với chất lỏng, một câu như vậy là đủ. Với chất khí thì còn thiếu. Ngày lạnh, trong một mét khối có nhiều không khí hơn ngày nóng.

::: figure fig:ucf-gas-needs-its-weather {fig=t1-02-gas-needs-its-weather width=1 interactive=ucf-litre-of-gas}
Lần nào cũng mười hai phân tử, mà có ba thể tích. Nhiệt làm khí nở ra, còn áp suất làm khí co lại. Trong bản chuyển động, bạn chọn nhiệt độ và áp suất. Các phân tử được vẽ to hơn thật rất nhiều.
:::

Con số bạn cần là thể tích của một mol, tức *thể tích mol* $V_\mathrm{m}$. Với khí loãng, nó suy ra từ $pV = nRT$:
$$ V_\mathrm{m} = \frac{V}{n} = \frac{RT}{p} . $$ {#eq:ucf-molar-volume}

Ở 1 bar, thể tích ấy là 22,7 L ở 0 °C, 24,8 L ở 25 °C và 31,0 L ở 100 °C. Ở 25 °C và 10 bar, nó chỉ còn 2,48 L. Là khí nào cũng vậy, miễn là khí loãng.

::: example ex:ucf-fan (Một cái quạt mùa hè và mùa đông)
*Câu hỏi.* Một cái quạt chuyển 100 m³ không khí mỗi giờ, mùa hè cũng như mùa đông. Đó là bao nhiêu kilôgam ở 30 °C, và bao nhiêu ở 0 °C? Áp suất là 1,00 bar, và một mol không khí nặng 28,97 g.

*Mùa hè.* Ở 30 °C, một mol chiếm 25,2 L. Trong 100 m³, tức 100 000 L, có
$$ \frac{\qty{100000}{L}}{\qty{25.2}{L/mol}} = \qty{3970}{mol} , $$
và chúng nặng 115 kg.

*Mùa đông.* Ở 0 °C, một mol chiếm 22,7 L:
$$ \frac{\qty{100000}{L}}{\qty{22.7}{L/mol}} = \qty{4405}{mol} , $$
và chúng nặng 128 kg.

*Nhìn lại.* Quạt vẫn quay như cũ, mà mùa đông nó chuyển nhiều không khí hơn 11 phần trăm. Ai trả tiền sưởi không khí thì trả theo kilôgam. Vì vậy, lưu lượng của một chất khí tính bằng mét khối cần có thêm hai con số bên cạnh: nhiệt độ và áp suất. Thiếu chúng, nó giống như một cái giá không ghi loại tiền.
:::

Các kĩ sư có một thói quen vừa giúp ích vừa dễ gây nhầm. Họ đếm khí *như thể* nó đang ở 0 °C và ở một áp suất cố định, rồi gọi đơn vị ấy là mét khối "tiêu chuẩn" (standard) hoặc "normal". Đó là một cách đếm phân tử. Nếu gặp một đơn vị như thế, hãy tìm dòng chữ nhỏ. Mỗi nước, mỗi công ty có một tiêu chuẩn khác nhau.

## Ba thị trấn {#sec:ucf-three-towns}

Bạn đã gặp ba cách để nói bao nhiêu: khối lượng, thể tích và lượng chất. @fig:ucf-three-roads vẽ chúng thành ba thị trấn, và giữa hai thị trấn nào cũng có một con đường. Con đường từ khối lượng sang thể tích là khối lượng riêng. Con đường từ khối lượng sang lượng chất là khối lượng mol $M$. Đơn vị của nó là g/mol, nên phải đổi kilôgam ra gam trước. Con đường từ lượng chất sang thể tích là thể tích mol, và với chất khí, bạn phải xem thời tiết trước khi đi.

::: figure fig:ucf-three-roads {fig=t1-02-three-roads width=1}
Khối lượng, thể tích và lượng chất như ba thị trấn. Mỗi con đường là một con số mà bạn tra trong bảng. Đi chiều này thì nhân, đi chiều kia thì chia.
:::

Đường đi của lượng và của lưu lượng là như nhau. Nếu bạn khởi hành với kilôgam mỗi giờ, bạn đến nơi với mol mỗi giờ. Chữ "giờ" đi cùng bạn như một chiếc túi xách.

::: figure fig:ucf-check-three-roads {fig=t1-02-check-three-roads width=1}
Dành cho câu hỏi 1 dưới đây. Bốn bài, mỗi bài có một điểm đi và một điểm đến. Bạn đi những con đường nào, và mỗi con đường cần con số nào?
:::

::: check chk:ucf-litres-and-speed
1. Với mỗi bài trong @fig:ucf-check-three-roads, hãy nêu các con đường và những con số bạn cần. Bạn không phải tính.
2. Dầu có khối lượng riêng 0,92 kg/L. Một máy bơm chuyển 200 L dầu mỗi giờ. Lưu lượng khối lượng là bao nhiêu?
3. Nước chảy từ một ống 30 mm sang một ống 10 mm. Ở đó nước chảy nhanh gấp mấy lần?
4. Nhãn trên một bình khí ghi "chứa 2 m³". Bạn phải hỏi điều gì?
:::
