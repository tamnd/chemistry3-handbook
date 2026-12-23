---
title: Ammonia với khí lí tưởng
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/03-ammonia-with-ideal-gases.md
source_hash: b08a2d69
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta có $K = 4{,}90 \times 10^{-5}$ cho 450 °C. Nó đến từ một bảng số, không dính đến cái ống nào. Bây giờ ta muốn biết phần ammonia ở 100 atmôtphe. Trong Chương 12, một chương trình đã đi tìm điểm thấp nhất. Ở đây ta làm được gọn hơn, vì Larson và Dodge đã chọn khí rất khéo: khoảng ba phần hydrogen với một phần nitơ.

## Một phương trình, một nghiệm {#sec:sqz-one-equation}

Nếu khối khí bắt đầu với một phần $\ce{N2}$ và ba phần $\ce{H2}$ thì hai khí ấy giữ mãi tỉ lệ này. Mỗi bước của phản ứng lấy chúng đi theo tỉ lệ 1 với 3. Vậy chỉ cần một ẩn số. Ta chọn phần mol $y$ của ammonia.

::: derivation der:sqz-one-equation (Phương trình ammonia) {lean="none: đại số với một căn bậc hai; muốn kiểm tra thì đưa nghiệm trở lại phương trình"}
*Dòng 1.* Phần khí còn lại, $1-y$, gồm một phần tư là nitơ và ba phần tư là hydrogen:
$$ x(\ce{N2}) = \tfrac14(1-y), \qquad x(\ce{H2}) = \tfrac34(1-y). $$

*Dòng 2.* Đưa vào $Q_x$ của @eq:sqz-pressure:
$$ Q_x = \frac{y^2}{\tfrac14(1-y)\cdot\left(\tfrac34\right)^3(1-y)^3} = \frac{256}{27}\,\frac{y^2}{(1-y)^4}. $$

*Dòng 3.* Khi cân bằng, hoạt độ của ba chất khí cho ta $K$. Với khí thực, hoạt độ là $\phi_\mathrm{B}\,x_\mathrm{B}\,p/p^\circ$ (Chương 8). Ta mang ba hệ số ấy theo trong một kí hiệu, để khỏi phải làm lại việc này lần nữa:
$$ K = Q_x\left(\frac{p}{p^\circ}\right)^{-2} K_\phi, \qquad K_\phi = \frac{\phi(\ce{NH3})^2}{\phi(\ce{N2})\,\phi(\ce{H2})^3}. $$ {#eq:sqz-k-phi}
Với khí lí tưởng, $K_\phi = 1$.

*Dòng 4.* Cả hai vế đều là bình phương. Lấy căn:
$$ \frac{y}{(1-y)^2} = q, \qquad q = \frac{\sqrt{27}}{16}\,\frac{p}{p^\circ}\sqrt{\frac{K}{K_\phi}}. $$ {#eq:sqz-one-equation}

*Dòng 5.* Đây là một phương trình bậc hai theo $y$, và chỉ một nghiệm của nó nằm giữa 0 và 1:
$$ y = \frac{1 + 2q - \sqrt{1+4q}}{2q}. $$ {#eq:sqz-root}
:::

Mọi điều người ta có thể làm với hỗn hợp này đều nằm trong $q$. Ép nó lại thì $q$ tăng theo cùng nhịp với $p$. Nung nóng nó thì $q$ giảm theo căn của $K$. Vế trái biến $q$ thành một phần của khối khí như thế nào, bạn xem ở @fig:sqz-one-equation-one-root. Nó bắt đầu từ không, leo lên mãi và không bao giờ quay xuống. Vậy với mỗi áp suất có một câu trả lời, và không có câu thứ hai.

::: figure fig:sqz-one-equation-one-root {fig=p3-13-one-equation-one-root width=1}
Hai vế của phương trình ammonia ở 450 °C. Đường cong thuộc về hỗn hợp, mỗi đường nằm ngang thuộc về một áp suất. Chúng cắt nhau một lần.
:::

## Từ ba bảng số đến 16,2 {#sec:sqz-three-tables}

::: example ex:sqz-ideal (Ammonia ở 450 °C và 100 atmôtphe)
Hệ là hỗn hợp nitơ, hydrogen và ammonia, làm từ một phần $\ce{N2}$ và ba phần $\ce{H2}$. Nó đang cân bằng ở 450 °C và 100 atm, tức là 101,325 bar. Ta coi nó là lí tưởng, vậy $K_\phi = 1$. Với $K = 4{,}90 \times 10^{-5}$, căn của $K$ là $7{,}00 \times 10^{-3}$, và
$$ q = \qty{0.3248}{} \times \qty{101.325}{} \times \qty{7.00}{} \times 10^{-3} = \qty{0.230}{}. $$
$$ y = \frac{1 + \qty{0.461}{} - \sqrt{\qty{1.921}{}}}{\qty{0.461}{}} = \frac{\qty{0.0746}{}}{\qty{0.461}{}} = \qty{0.162}{}. $$
Phép tính cho 16,2 phần trăm ammonia. Larson và Dodge đo được 16,35.

*Cách thứ hai.* Đưa nghiệm trở lại. Các phần là 0,162; 0,2095 và 0,6286, vậy các áp suất riêng phần là 16,4 bar cho ammonia, 21,2 cho nitơ và 63,7 cho hydrogen. Khi đó $16{,}40^2/(21{,}23 \times 63{,}70^3) = 4{,}90 \times 10^{-5}$.
:::

Hãy dừng lại đây một lát. Nhiệt đến từ các nhiệt lượng kế, entropy đến từ nhiệt dung và từ ánh sáng của các phân tử. Ai đó đã làm ấm từng chất khí tinh khiết và ghi lại chúng nhận bao nhiêu nhiệt. Lượng nhiệt ta dùng không lấy từ hỗn hợp này. Vậy mà phép tính chỉ lệch khỏi khối khí năm 1923 một phần năm điểm phần trăm. @fig:sqz-road-to-ideal vẽ cả con đường trên một trang.

::: figure fig:sqz-road-to-ideal {fig=p3-13-road-to-ideal width=1}
Năm bước từ các bảng số đến hỗn hợp. Bốn bước đầu không biết gì về nitơ và hydrogen ở 100 atmôtphe.
:::

Đây là lúc đáng tự hào. Cũng là lúc nên thận trọng, vì *một* lần trúng có thể chỉ là may. Ta sẽ hỏi 27 điểm còn lại.

## Một tấm bản đồ {#sec:sqz-map}

Với @eq:sqz-root, bạn vẽ được cả vùng đất (@fig:sqz-map-of-ammonia). Mỗi đường cần một $K$, và mỗi điểm trên đường cần một căn bậc hai.

::: figure fig:sqz-map-of-ammonia {fig=p3-13-map-of-ammonia width=1}
Lượng ammonia khi cân bằng ở sáu nhiệt độ, khí lí tưởng, một phần $\ce{N2}$ với ba phần $\ce{H2}$. Dấu chữ thập là điểm của năm 1923 đã mở đầu chương này.
:::

Có ba điều đáng nhìn.

*Ở áp suất thấp, các đường bắt đầu thẳng.* Ở đó $y$ nhỏ, vế trái của @eq:sqz-one-equation gần như là $y$, vậy $y \approx q$. Áp suất gấp đôi thì ammonia gấp đôi. Ở 10 atmôtphe và 450 °C, $q$ là 0,0230 và $y$ là 0,0220.

*Ở áp suất cao, chúng cong lại.* Từ 200 lên 300 atmôtphe, áp suất tăng thêm một nửa, còn phần ammonia ở 450 °C đi từ 25,5 lên 32,0, tức là chỉ thêm một phần tư. Những atmôtphe đầu tiên là rẻ nhất. Để lên đến 50 phần trăm ở nhiệt độ này, khí lí tưởng cần gần 870 atmôtphe.

*Lạnh thắng áp suất.* Ở 300 °C và 100 atmôtphe, bạn sẽ có 51,6 phần trăm. Ở 450 °C, 300 atmôtphe cũng không đưa bạn đến được đó.

## Hỗn hợp tốt nhất {#sec:sqz-feed}

Khí nạp vào theo tỉ lệ một với ba có phải là tốt nhất không? Hãy giữ $y$ cố định trong đầu. Phần khí còn lại là $1-y$, và ta được phép chia nó cho nitơ và hydrogen. Thương số có $x(\ce{N2})\,x(\ce{H2})^3$ ở mẫu số. Tích này càng lớn thì với cùng một $y$, hằng số cần đến càng nhỏ. Một tích có dạng $x\,z^3$ với tổng không đổi thì lớn nhất khi $z = 3x$. Vậy *với khí lí tưởng, phần ammonia cao nhất ứng với một phần nitơ và ba phần hydrogen*, ở mọi áp suất và mọi nhiệt độ (@fig:sqz-mixture-of-the-feed).

::: figure fig:sqz-mixture-of-the-feed {fig=p3-13-mixture-of-the-feed width=1}
Phần ammonia ở 450 °C và 100 atmôtphe theo lượng hydrogen ứng với một phần nitơ trong khí nạp vào. Đỉnh rất thoải: với hai trên một hay bốn trên một, bạn mất chưa đến một điểm phần trăm.
:::

Ở @sec:sqz-nitrogen, ammonia nhiều nhất khi nitơ và hydrogen bằng nhau. Thế có mâu thuẫn không? Không, vì đó là một câu hỏi khác. Ở đó hydrogen được giữ cố định, và ta đếm *số mol* ammonia. Ở đây ta hỏi *phần* của nó. Khi hydrogen đắt và nitơ rẻ thì câu hỏi thứ nhất hay hơn. Nhưng khi ấy, để có một tấn ammonia phải nén và nung nhiều khí hơn. Trước khi tìm hỗn hợp "tốt nhất", hãy nói rõ là tốt nhất cho việc gì.

## Vì sao không ai làm ở 300 °C {#sec:sqz-cold}

Bản đồ bảo: hãy đi về phía lạnh. Tập P2 đã kể nửa còn lại (@sec:far-warm-fast, @fig:far-haber-loop). Một hỗn hợp chỉ đạt đến cân bằng nếu nó có đủ thời gian, mà ở chỗ lạnh thì mất quá lâu. Chất xúc tác làm phản ứng nhanh lên, nhưng chỉ ở nơi chính nó đủ ấm.

@fig:sqz-cold-would-be-better đặt hai điều ấy cạnh nhau. Đường cân bằng đi xuống theo nhiệt độ. Đường tốc độ đi lên. Đường thứ hai là do chúng tôi đặt ra, theo một quy tắc đơn giản: bớt năm mươi độ thì phản ứng chậm đi mười lần. Lượng ra khỏi ống là tích của hai đường, và tích ấy có một đỉnh. Chất xúc tác tốt hơn dời đỉnh ấy về phía lạnh. Nó không nâng đường cân bằng lên được chút nào, vì chất xúc tác không có chỗ trong $\Delta G^\circ$.

::: figure fig:sqz-cold-would-be-better {fig=p3-13-cold-would-be-better width=1}
Cân bằng và tốc độ ở 100 atmôtphe. Đường cân bằng là tính ra. Phần của cân bằng đạt được trong một khoảng thời gian cho trước thì theo một quy tắc tự đặt. Đường thấp nhất là lượng ra khỏi ống.
:::

Vậy một nhà máy thật phải dàn hoà. Ống lạnh đến mức chất xúc tác còn cho phép, và áp suất bù lại một phần những gì hơi nóng đã làm hỏng. Cơ quan Bảo vệ Môi trường của Mỹ ghi 138 đến 345 bar cho vòng khí của các nhà máy ammonia [@epa1995]. Ở @lab:sqz-ten-factories, bạn có thể làm giám đốc của mười nhà máy như thế, trên giấy.

::: check chk:ammonia-ideal
1. @fig:sqz-check-read-the-map có phần ammonia theo nhiệt độ ở 10, 100 và 300 atmôtphe. Chữ cái nào ứng với áp suất nào?
2. Một nhà máy ở 100 atmôtphe muốn có 25 phần trăm khi cân bằng. Nó cần nhiệt độ nào? Còn ở 300 atmôtphe thì sao?
3. Ở 450 °C, có người đi từ 10 lên 20 atmôtphe và được phần ammonia gần gấp đôi. Người khác đi từ 300 lên 600 và mong được như thế. @eq:sqz-one-equation nói gì?
4. Một chất xúc tác mới làm việc ở nhiệt độ thấp hơn chất cũ 100 độ. Đường nào trong @fig:sqz-cold-would-be-better dời chỗ, và nó làm gì với lượng ammonia khi cân bằng ở 450 °C?
:::

::: figure fig:sqz-check-read-the-map {fig=p3-13-check-read-the-map width=1}
Dùng cho câu 1 và câu 2. Ba áp suất không ghi tên.
:::
