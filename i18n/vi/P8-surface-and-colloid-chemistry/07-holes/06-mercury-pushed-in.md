---
title: Thuỷ ngân bị đẩy vào
source: content/P8-surface-and-colloid-chemistry/07-holes/06-mercury-pushed-in.md
source_hash: c66fd1d8
translator: agent:vi-2026-12
reviewed_by: ""
---

Nitơ tìm ra các lỗ cho đến khoảng 50 nm. Rộng hơn nữa thì mọi bậc chen chúc gần $x = 1$. Một viên gạch lại có những lỗ một micrômét và hơn thế. *Với chúng, người ta lấy một chất lỏng không muốn đi vào.*

## Một chất lỏng trước cửa {#sec:por-at-the-door}

Mục này không có bài thực hành nào để làm ở nhà, và có lí do. Thuỷ ngân toả ra một thứ hơi độc. Ở đây nó chỉ được dùng trong máy kín, bởi những người đã được đào tạo, trong một phòng thí nghiệm có hệ thống thông khí riêng. Bạn làm việc với các con số của họ.

Thuỷ ngân không thấm ướt viên gạch. Góc của nó là 128° trên một loại xi măng và 155° trên một loại carbon, và nếu chưa ai đo thì người ta lấy 140° [@klobes2006]. Trong một cái lỗ, mặt của nó không lõm mà phồng ra. Độ cong ấy đẩy nó trở lại. Vì thế thuỷ ngân đứng trước cửa và ở yên đó, cho đến khi có ai đẩy.

::: figure fig:por-does-not-wet {fig=p8-07-does-not-wet width=1}
Thuỷ ngân trước ba cái cửa ở cùng một áp suất. Độ cong cần có để qua cửa rộng thì đủ thoải. Ở các cửa hẹp, sức đẩy quá yếu.
:::

::: theorem thm:por-washburn-pressure (Áp suất mở một cái cửa) {lean="none: đó là áp suất Laplace kèm góc tiếp xúc"}
Một chất lỏng có sức căng $\gamma$ và góc tiếp xúc $\theta_\mathrm{c}$ lớn hơn 90° đi vào một cửa tròn rộng $d$ khi áp suất của nó cao hơn áp suất trong cái lỗ trống một lượng
$$ p = -\frac{4\,\gamma\cos\theta_\mathrm{c}}{d}. $$ {#eq:por-washburn-pressure}
:::

::: proof
*Cách thứ nhất.* Trong ống, cái mặt là một phần của quả cầu có bán kính $R = d/(2\,|\cos\theta_\mathrm{c}|)$ (@sec:crv-other-sign). Theo @thm:crv-laplace, áp suất ở phía sau nó phải là $2\gamma/R$.

*Cách thứ hai, bằng một hoá đơn.* Hãy đẩy thuỷ ngân vào thêm một đoạn $L$. Công của lực đẩy là $p\,\tfrac{\pi}{4}d^2L$. Đổi lại, phần thành $\pi dL$ chuyển từ "trần" sang "bị thuỷ ngân phủ". Mỗi mét vuông như thế tốn $-\gamma\cos\theta_\mathrm{c}$ (@eq:wtn-young). Cho hai bên bằng nhau thì $L$ mất đi.
:::

Với thuỷ ngân, người ta lấy $\gamma = \qty{0.484}{N/m}$ và 140° [@klobes2006]. Khi ấy mọi hằng số gộp thành một, và dễ nhớ:

$$ d = \frac{\qty{1.48}{\micro m\,MPa}}{p}. $$ {#eq:por-mercury-rule}

::: example ex:por-mercury (Từ một bar đến hai nghìn)
*Câu hỏi.* Ở 1 bar thuỷ ngân mở được những cửa nào, và ở 2000 bar thì sao?

*Tính.* 1 bar là 0,10 MPa, nên $d = 1{,}48/0{,}10 = \qty{14.8}{\micro m}$. 2000 bar là 200 MPa, nên $d = 1{,}48/200 = \qty{0.0074}{\micro m}$, tức 7,4 nm.

*Kiểm tra.* Máy đo lên đến khoảng 400 MPa [@klobes2006]. Áp suất ấy cho 3,7 nm.

*Ý nghĩa.* Áp suất của không khí đủ cho mọi khe nứt trống rộng hơn 15 µm, bằng một phần năm sợi tóc. Một cái lỗ 7 nm cần đến trọng lượng của một chiếc ô tô nặng đè lên một móng tay.
:::

Phương pháp này kết thúc ở nơi phương pháp kia bắt đầu. Từ 4 nm đến 50 nm, cả hai đều dùng được, và ở đó ta có thể so sánh chúng.

## Hai bậc trên một đường cong {#sec:por-two-steps-in-one-curve}

Đây là một phép đo có số liệu mở [@bazaikin2026]. Hồ sơ không ghi tên chất rắn. Hãy xem đường cong kể cho ta được bao nhiêu về một người lạ.

::: figure fig:por-porogram {fig=p8-07-porogram width=1}
Thể tích thuỷ ngân trong một gam của một chất rắn xốp, khi áp suất tăng dần. Phía trên là cùng trục ấy đổi thành bề rộng, theo @eq:por-mercury-rule. Số liệu: Bazaikin và những người khác [@bazaikin2026], CC BY 4.0. Các bề rộng do chúng tôi tính.
:::

Một phép đo như thế gọi là **phép đo mao quản bằng thuỷ ngân**. Hãy đọc nó từ trái sang phải.

::: example ex:por-porogram (Một người lạ có hai bậc)
*Bậc thứ nhất.* Giữa 0,11 và 0,27 MPa, chất rắn nhận khoảng 0,42 mL/g. Giữa bậc nằm ở gần 0,14 đến 0,17 MPa, nên các cửa rộng khoảng 10 µm.

*Nằm ngang.* Từ 1 đến 40 MPa, gần như không có gì đi vào. Hầu như không có cửa nào nằm giữa 1,5 µm và 40 nm.

*Bậc thứ hai.* Giữa 73 và 172 MPa có thêm 0,44 mL/g đi vào, giữa bậc ở 106 MPa. Như vậy là $1{,}48/106 = \qty{0.014}{\micro m}$, tức 14 nm.

*Một bức tranh phù hợp.* Chất rắn có thể là một thứ bột gồm nhiều hạt. Khe giữa các hạt rộng 10 µm, và hạt nào cũng đầy những lỗ 14 nm. Chúng tôi nói "có thể", vì đường cong không chứng tỏ được điều đó.

*Bao nhiêu thành?* Các lỗ hẹp có $4\times0{,}44\times10^{-6}/(14\times10^{-9}) \approx \qty{130}{m^2/g}$. Các khe rộng có chỗ chứa ngang thế và 0,2 m²/g.
:::

Con số nào cũng kèm một lời cảnh báo. Người ta chỉ biết cái góc với sai số vài độ. Nếu lấy 130° thay cho 140° thì mọi bề rộng nhỏ đi một phần sáu. Và áp suất 400 MPa có thể nghiền nát một chất rắn mềm. Khi ấy đường cong cho thấy sự nghiền nát chứ không cho thấy các lỗ.

## Cái cửa chứ không phải căn phòng {#sec:por-door-not-room}

Hãy nghĩ lại lần nữa về một cái hang ở sau một cái cổ. Thuỷ ngân đến từ bên ngoài. Chưa qua được cổ thì nó chưa vào được hang. Khi áp suất đủ cao cho cổ, nó tràn ngay vào hang, vì hang đáng lẽ đã mở ở một áp suất thấp hơn nhiều.

::: figure fig:por-ink-bottle {fig=p8-07-ink-bottle width=1}
Một cái hang rộng ở sau một cái cổ hẹp. Máy ghi toàn bộ thể tích của hang vào bề rộng của cổ.
:::

Vậy trên đường cong, thể tích của *căn phòng* nằm ở bề rộng của *cái cửa*. Một miếng xốp có phòng 1 µm và cửa 14 nm cũng sẽ cho bậc của @fig:por-porogram. Đó là cùng một rắc rối như trên lượt xuống với nitơ, và cùng một lí do: bên ngoài phải đi qua cổ mới đến được bên trong.

## Cái gì ở lại bên trong {#sec:por-what-stays}

Khi lực đẩy yếu dần trở lại thì điều gì xảy ra?

::: figure fig:por-mercury-stays {fig=p8-07-mercury-stays width=1}
Vào và ra. Lượt ra chạy cao hơn lượt vào rất nhiều. Ở 0,115 MPa, nơi tệp số liệu kết thúc, khoảng một nửa số thuỷ ngân vẫn còn trong chất rắn. Số liệu: [@bazaikin2026], CC BY 4.0.
:::

Thuỷ ngân trong các lỗ hẹp ở lại đến khi áp suất xuống còn 35 MPa, bằng một phần ba áp suất đã cần để đẩy nó vào. Rồi nó đi ra, gần như toàn bộ. Phần còn lại, 0,55 mL/g, vẫn ở đó khi tệp kết thúc.

Có hai câu chuyện giải thích được lượt ra muộn. *Cái góc.* Một chất lỏng đang rút lui thường có góc nhỏ hơn lúc nó tiến tới (@def:wtn-hysteresis). Muốn giải thích được tỉ số ba lần, góc phải giảm từ 140° xuống 104°. Thế là nhiều. *Cái cổ.* Khi thuỷ ngân rút lui, sợi thuỷ ngân đứt ở các cổ, và phần nằm trong hang bị cắt rời. Những người đo đường cong này đã xét cả hai [@bazaikin2026].

Còn một nửa ở lại? Đừng vội gọi nó là "mắc kẹt mãi mãi". Các khe rộng đã nhận nó giữa 0,11 và 0,27 MPa. Nếu chúng cũng buông ra ở một phần ba áp suất ấy thì chúng sẽ cạn ở 0,04 đến 0,09 MPa. Tệp số liệu dừng ở 0,115. *Không ai hỏi chúng cả.* Điều nói được là: ở áp suất của không khí, một nửa còn ở lại. Dù thế nào thì sau phép đo mẩu vật cũng đầy thuỷ ngân, nên phương pháp này phá huỷ mẫu [@klobes2006].

::: check chk:por-mercury
1. Áp suất nào mở một cái cửa 1,0 µm?
2. Nước có góc 110° trên một loại sáp. Áp suất nào đẩy được nó vào một cái lỗ 10 µm? ($\gamma = \qty{0.072}{N/m}$.)
3. Vì sao phương pháp này không cho bề rộng của một cái hang?
4. Với cùng một chất rắn, nitơ cho 14 nm trên lượt lên, còn thuỷ ngân cho 6 nm. Các lỗ của nó có thể trông ra sao?
:::
