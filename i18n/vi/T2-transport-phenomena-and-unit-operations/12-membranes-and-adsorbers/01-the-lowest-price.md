---
title: Cái giá thấp nhất
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/01-the-lowest-price.md
source_hash: a5cbf36c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đổ muối vào nước rồi khuấy. Việc ấy chẳng tốn gì. Bây giờ hãy lấy muối ra trở lại. Phải có ai đó trả tiền, và hoá đơn không cần biết cỗ máy khôn khéo đến đâu.

## Tách ra là trộn lẫn chạy ngược {#sec:mbr-unmixing}

::: figure fig:mbr-unmixing-backwards {fig=t2-12-unmixing-backwards width=1}
Hai khí trộn lẫn khi vách ngăn được bỏ đi. Muốn đưa mỗi khí về lại nửa của mình, bên ngoài phải bỏ ra đúng ngần ấy công. Các hạt chỉ là hình vẽ, không đếm theo số thật.
:::

Khi hai khí trộn lẫn, năng lượng Gibbs giảm: với một mol gồm hai phần bằng nhau, nó giảm $RT\ln 2$. Phần giảm ấy là một món quà. Một cỗ máy khéo có thể lấy nó ra dưới dạng công. Tập P3 đã làm việc này với một ống chữ U và nước muối.

Bây giờ hãy cho cuộn phim chạy ngược (@fig:mbr-unmixing-backwards). Năng lượng Gibbs phải tăng đúng ngần ấy, và khi nhiệt độ và áp suất không đổi thì phải có thứ khác bỏ công ra. Giả sử có cỗ máy làm được với ít công hơn. Bạn chỉ việc ghép nó với phép trộn lẫn, và cả hai cùng nhau sẽ sinh công mãi mãi từ con số không. Định luật thứ hai nói: không được.

::: theorem thm:mbr-minimum-work (Công tối thiểu của một phép tách) {lean="none: dựa trên định luật thứ hai, vốn không phải một mệnh đề của toán học"}
Một hỗn hợp được tách thành nhiều phần ở nhiệt độ không đổi $T$ và áp suất không đổi $p$. Công cần bỏ ra ít nhất bằng độ tăng của năng lượng Gibbs. Với một mol hỗn hợp lí tưởng được tách thành các chất tinh khiết, công ấy là
$$ W_\mathrm{min} = RT\sum_i x_i\ln\frac{1}{x_i} . $$ {#eq:mbr-least-work}
:::

*Vì sao như vậy.* Năng lượng Gibbs của hỗn hợp thấp hơn của các chất tinh khiết một lượng đã tính ở @sec:mix-g-of-mixing. Khi $T$ và $p$ không đổi, công ít nhất phải bằng độ biến thiên của $G$. Dấu bằng chỉ có khi không mất gì dọc đường, mà như thế thì phải chờ mãi mãi.

Đó là **công tách tối thiểu**. Nó chỉ hỏi điểm đầu và điểm cuối. Nó không biết cỗ máy, và cũng không biết bảng giá nào.

::: figure fig:mbr-least-work-curve {fig=t2-12-least-work-curve width=1}
Công tối thiểu cho một mol hỗn hợp lí tưởng của hai chất ở 25 °C, theo phần của chất thứ nhất. Đường trên dành cho sản phẩm tinh khiết. Đường dưới dành cho sản phẩm 95 phần trăm.
:::

Hãy nhìn đường cong ở @fig:mbr-least-work-curve. Nó cao nhất ở giữa, nơi hỗn hợp lẫn vào nhau nhiều nhất. Nếu cho phép sản phẩm còn lại 5 phần trăm chất kia, cả đường cong hạ xuống khá nhiều. Phần trăm cuối cùng thì đắt.

::: example ex:mbr-least-work (Cái tháp phí đi bao nhiêu)
Cái tháp ở Chương 9 có nguyên liệu gồm một nửa benzene và một nửa toluene, và hai sản phẩm đều đạt 95 phần trăm. Nó cần khoảng 42 kJ nhiệt cho mỗi mol nguyên liệu. Mức này cách mức tối thiểu bao xa?

*Sản phẩm tinh khiết.* $RT\ln 2$ = 2,48 × 0,693 = 1,72 kJ.

*Sản phẩm 95 phần trăm.* Mỗi sản phẩm vẫn còn là một hỗn hợp. Phần còn phải trả nếu muốn tách nốt là $2{,}48\times(0{,}95\ln\frac1{0{,}95} + 0{,}05\ln\frac1{0{,}05})$ = 0,49 kJ. Vậy phép tách này tốn ít nhất $1{,}72 - 0{,}49$ = 1,23 kJ.

*Tỉ phần.* $1{,}23/42$ = 0,029, tức 2,9 phần trăm.

*So như thế có công bằng không?* Chỉ công bằng một phần. 42 kJ kia là nhiệt ở khoảng 110 °C, và phần lớn lại đi ra dưới dạng nhiệt ở 80 °C. Nhiệt không đáng giá bằng công. Dù vậy, khoảng cách vẫn lớn: cái tháp dùng gấp 34 lần mức tối thiểu.
:::

## Càng loãng càng đắt {#sec:mbr-thin-is-dear}

Nhiều khi bạn chỉ cần một trong hai chất, chẳng hạn nước ngọt từ biển, hay carbon dioxide từ khí ống khói. Khi ấy hãy hỏi giá của một mol *chất đó*. Hãy lấy giọt đầu tiên từ một cái kho lớn, lớn đến mức kho không thay đổi. Trong hỗn hợp, thế hoá học của một chất lí tưởng thấp hơn khi nó tinh khiết một lượng $RT\ln(1/x)$. Vậy mol đầu tiên tốn
$$ W_\mathrm{min} = RT\ln\frac1x . $$ {#eq:mbr-first-drop}

::: figure fig:mbr-thin-things-cost-more {fig=t2-12-thin-things-cost-more width=1}
Công tối thiểu cho mol đầu tiên của một chất tinh khiết, theo phần của chất ấy trong kho, ở 25 °C. Trục của phần chia theo luỹ thừa của mười, nên đường cong thành một đường thẳng.
:::

::: example ex:mbr-air (Một khí, hai cái kho)
Năm 2025, cứ một triệu phần không khí thì có 425 phần carbon dioxide [@noaaaggi2026]. Khí từ ống khói của một nhà máy nhiệt điện than có khoảng 12 phần trăm [@lizhang2024]. Công tối thiểu cho một mol là bao nhiêu?

*Từ không khí.* $RT\ln(1/0{,}000425)$ = 2,48 × 7,76 = 19,2 kJ.

*Từ ống khói.* $RT\ln(1/0{,}12)$ = 2,48 × 2,12 = 5,3 kJ.

*Còn cho một tấn?* Một tấn có 22 700 mol. Khi lấy đi một nửa lượng khí này trong không khí, cái kho loãng dần, và trung bình là 20,0 kJ cho mỗi mol. Như thế là 126 kWh cho một tấn.

*Nó nói gì?* Trong không khí, khí này loãng hơn trong ống khói 280 lần. Công tối thiểu chỉ lớn gấp 3,7 lần. Logarit thật tử tế.
:::

Nhưng cỗ máy không chỉ trả tiền cho entropy. Muốn lấy một mol carbon dioxide từ không khí, nó phải đẩy 2350 mol không khí. Quạt phải chạy, và các mặt giữ khí phải rộng. Khoản này không tăng theo logarit. Nó tỉ lệ với $1/x$. Vì thế công tối thiểu là cái sàn, chứ không phải lời chào giá.

## Giá của nước ngọt {#sec:mbr-sea-price}

Với nước biển, chính công thức ấy có một dạng tiện dùng hơn. Hãy ép nước ngọt ra khỏi một biển lớn, qua một bức vách mà chỉ nước đi qua được. Bạn cần áp suất thẩm thấu $\Pi$ của biển. Ép một thể tích $V$ đi qua thì tốn công $\Pi V$, và đó chính là công tối thiểu, viết bằng những chữ khác.

::: example ex:mbr-sea (Một mét khối từ biển)
Áp suất thẩm thấu của nước biển vào khoảng 26 bar. Tập P3 tìm ra 25,6 bar từ điểm đông đặc của nó (@ex:osm-sea). Chúng ta dùng số tròn.

*Mét khối đầu tiên.* $W_\mathrm{min} = \qty{2.6e6}{Pa}\times\qty{1}{m^3}$ = 2,6 MJ, tức 0,72 kWh.

*Khi đã lấy đi một nửa nước.* Muối ở lại làm cho phần còn lại mặn thêm. Theo @exr:osm-half-the-water, trung bình bằng $\ln 2/0{,}5$ = 1,39 lần giá đầu tiên: 1,00 kWh.

*Đun sôi.* Một mol nước cần 40,65 kJ để bay hơi, nên một mét khối cần 627 kWh. Đó là 870 lần công tối thiểu. Một nhà máy đun nước dùng đi dùng lại nhiệt của mỗi lượt hơi, vậy mà vẫn tốn hơn dùng màng nhiều.
:::

::: check chk:the-lowest-price
@fig:mbr-check-price cho thấy bốn cái kho, là bốn chấm trên đường của giọt đầu tiên.

1. Kho nào có mol đắt nhất, kho nào rẻ nhất?
2. Mol đầu tiên lấy từ kho B tốn ít nhất bao nhiêu công?
3. Phần của chất trong kho D gấp mười lần trong kho C. Một mol từ kho D rẻ hơn bao nhiêu kJ?
4. Một người bán có cỗ máy mới. Nó lấy oxygen tinh khiết ra khỏi không khí, nơi có 21 phần trăm, với 3 kJ công cho mỗi mol. Điều này có đúng được không?
:::

::: figure fig:mbr-check-price {fig=t2-12-check-price width=1}
Cho @chk:the-lowest-price. Bốn cái kho A đến D với các phần khác nhau, ở 25 °C. Các phần này là bịa ra.
:::
