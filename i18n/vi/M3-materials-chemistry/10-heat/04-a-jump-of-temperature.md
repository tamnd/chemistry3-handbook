---
title: Một bước nhảy nhiệt độ
source: content/M3-materials-chemistry/10-heat/04-a-jump-of-temperature.md
source_hash: 7e416e3f
translator: agent:vi-2026-12
reviewed_by: ""
---
Một khay thuỷ tinh vừa ra khỏi lò, và có người đặt nó vào chậu rửa dưới vòi nước lạnh. Nó nổ vỡ. Cũng cái khay ấy trước đó đã đi từ lạnh đến nóng cả trăm lần mà không sao. Các nhiệt độ thì như nhau. Cái gì đã khác?

## Một lớp da muốn co lại {#sec:xpn-skin}

*Thời gian* đã khác. Trong lò, cả cái khay ấm lên từ từ, và mọi phần của nó cùng nở. Trong nước, mặt ngoài lạnh đi chỉ trong chốc lát, còn bên trong vẫn nóng. Lớp da lạnh muốn nhỏ lại. Phần thân nóng không cho.

::: figure fig:xpn-skin {fig=m3-10-skin-that-wants-to-shrink width=1}
Một thành nóng với một lớp da vừa bị làm lạnh trong chốc lát. Lớp da bị kéo giãn đúng bằng phần mà nó không được co lại. Một vết xước trong lớp da mở ra.
:::

Vậy lớp da bị kéo. Thuỷ tinh không nhường, và lực kéo mở các vết nứt nhỏ mà mọi thứ thuỷ tinh đã dùng đều có trên mặt (@sec:tou-griffiths-threads). Một vết chạy đi, thế là hỏng cả cái khay.

Điều này cũng cho bạn biết vì sao làm lạnh thì tệ hơn làm nóng. Khi thuỷ tinh lạnh gặp nước nóng, lớp da muốn *nở ra* và phần thân giữ nó lại. Khi ấy lớp da bị ép, và lực ép làm vết nứt khép lại. Lực kéo nằm sâu hơn bên trong, nơi không bàn tay nào làm xước, và nó yếu hơn.

::: definition def:xpn-shock (Sốc nhiệt) {concept=thermal-shock lean="none: định nghĩa của một sự việc và của một ước lượng đầu tiên"}
**Sốc nhiệt** là ứng suất trong một chất rắn mà các phần của nó có nhiệt độ khác nhau, vì nhiệt độ đã thay đổi nhanh hơn nhiệt kịp chảy. *Bước nhảy mà một chất rắn chịu được* là lần làm lạnh đột ngột lớn nhất mà ứng suất trong lớp da của nó vẫn ở dưới độ bền.
:::

## Bước nhảy lớn bao nhiêu? {#sec:xpn-jump}

Hãy lấy trường hợp xấu nhất. Lớp da nhận nhiệt độ mới ngay lập tức, còn phần thân chưa hay biết gì. Lớp da bị giữ lại với biến dạng $\alpha_\mathrm{L}\Delta T$. Trong một thanh mảnh, ứng suất sẽ là $E\alpha_\mathrm{L}\Delta T$ @eq:xpn-walls. Nhưng một lớp da bị giữ theo hai hướng cùng lúc. Một chất rắn bị kéo theo một hướng thì hẹp lại theo hướng kia, và ở đây nó cũng không được làm thế. Vì vậy, với cùng biến dạng, nó cần ứng suất lớn hơn, gấp $1/(1-\nu)$ lần, với $\nu$ là hệ số Poisson (Chương 4). Hãy cho ứng suất này bằng độ bền $\sigma_\mathrm{m}$ rồi giải ra bước nhảy:

$$ \Delta T = \frac{\sigma_\mathrm{m}\,(1-\nu)}{E\,\alpha_\mathrm{L}} . $$ {#eq:xpn-shock}

Một chất rắn bền thì chịu được nhiều hơn. Một chất rắn *cứng vững* thì chịu được ít hơn, vì với cùng biến dạng nó đáp lại bằng ứng suất lớn hơn. Và một chất rắn hầu như không nở thì chịu được nhiều nhất.

::: example ex:xpn-shock (Ba loại thuỷ tinh có cùng độ bền)
*Cho biết.* Ta lấy 45 MPa cho cả ba. Đó là giá trị mà một tiêu chuẩn châu Âu đưa ra cho kính cửa sổ, theo trích dẫn trong [@schwind2021]. Cho hai loại kia cùng độ bền là do chúng tôi tự chọn, vì ở đây các vết xước quyết định nhiều hơn công thức của thuỷ tinh.

| Thuỷ tinh | $E$ (GPa) | $\nu$ | $\alpha_\mathrm{L}$ (10⁻⁶/K) | Bước nhảy |
| --- | ---: | ---: | ---: | ---: |
| thuỷ tinh soda-vôi | 72 | 0,22 | 9,0 | 54 K |
| thuỷ tinh borosilicate | 63 | 0,20 | 3,3 | 173 K |
| thuỷ tinh silica | 73 | 0,16 | 0,52 | khoảng 1000 K |

*Tính loại đầu tiên.* $45 \times 0{,}78/(72\,000 \times 9{,}0 \times 10^{-6}) = \qty{54}{K}$.

*Nhìn lại.* Độ bền thì như nhau, và môđun thì gần như nhau. Các bước nhảy chênh nhau mười tám lần. Chính độ nở làm ra điều đó, không phải thứ gì khác.
:::

::: figure fig:xpn-jump {fig=m3-10-jump-that-a-glass-lives-through width=1}
Bước nhảy mà bốn chất rắn chịu được, theo @eq:xpn-shock. Mô hình lấy trường hợp xấu nhất: lớp da thay đổi ngay lập tức.
:::

Chất rắn thứ tư trong @fig:xpn-jump là alumina. Nó bền gấp sáu lần các loại thuỷ tinh, 267 MPa trong phòng thí nghiệm [@munro1997]. Vậy mà nó chỉ chịu được 107 K. Môđun của nó là 416 GPa, nên mỗi kelvin làm nó tốn 2,5 MPa. Một chất rắn bền không phải là một chất rắn chịu được sốc.

::: figure fig:xpn-why-silica {fig=m3-10-why-fused-silica-wins width=1}
Độ bền, môđun và độ nở của bốn chất rắn, mỗi chất so với thuỷ tinh soda-vôi. Chỉ một trong ba cột giải thích được thứ tự.
:::

Vậy vì sao không phải khay nào cũng làm bằng thuỷ tinh silica? Nó chỉ mềm ra ở gần 1585 °C [@corning2015], cao hơn kính cửa sổ hàng trăm độ. Vì thế khó nấu chảy và khó tạo hình. Một cái khay phải chịu một bước nhảy có lẽ 150 K, chứ không phải một nghìn. Thuỷ tinh borosilicate gần đáp ứng được việc này, và nó rẻ hơn.

## Thuỷ tinh mỏng, nước chậm {#sec:xpn-thin}

Ước lượng này bỏ qua thời gian, mà thời gian thì đứng về phía bạn. Mặt ngoài không lạnh đi *ngay lập tức*. Nước cần một lúc để lấy nhiệt đi, và trong lúc ấy nhiệt từ bên trong chảy ra. Nếu thành mỏng, bên trong lạnh đi gần như cùng lúc với mặt ngoài. Khi ấy hầu như không có chênh lệch, và hầu như không có ứng suất.

Một thành cần bao lâu để nhiệt độ đều lại? Khoảng $d^2/D_\mathrm{th}$, với bề dày $d$ và một con số
$$ D_\mathrm{th} = \frac{\lambda_\mathrm{th}}{\rho\,c} . $$ {#eq:xpn-diffusivity}
Ở đây $\rho$ là khối lượng riêng và $c$ là nhiệt dung của một gam. Con số này có tên là *hệ số khuếch tán nhiệt*, và nó so một chất rắn dẫn nhiệt tốt đến đâu với việc nó chứa bao nhiêu nhiệt. Công thức có dạng giống công thức cho quãng đường của một nguyên tử ở Chương 3, với nhiệt thay cho nguyên tử.

Với thuỷ tinh silica, các giá trị của [@corning2015] cho $D_\mathrm{th} = 1{,}38/(2{,}20 \times 10^{6} \times 0{,}770) = \qty{8.1e-7}{m^2/s}$. Một thành 1 mm đều lại sau khoảng một giây. Một thành 5 mm cần nửa phút, vì bề dày được tính theo *bình phương*. Vì thế một cốc trà mỏng có thể sống sót qua trà nóng, còn một cốc dày cùng loại thuỷ tinh có thể nổ vỡ. Cầm trên tay, thuỷ tinh dày cho cảm giác chắc chắn. Với một bước nhảy nhiệt độ, nó lại kém hơn (@mis:xpn-thick-glass).

Kim loại không gặp nguy hiểm ở đây vì thêm hai lí do. Chúng dẫn nhiệt tốt, nên chênh lệch lớn không kéo dài. Và chúng nhường trước khi gãy.

## Điều này nghĩa là gì với nhà bếp {#sec:xpn-kitchen}

Các con số là ước lượng đầu tiên cho thuỷ tinh mới. Một cái khay có vết xước thì chịu được ít hơn, và nhìn từ ngoài không ai biết ít hơn bao nhiêu. Vì vậy đừng thử một cái khay nào cả. Các quy tắc ở nhà rất đơn giản. Không đổ nước lạnh lên thuỷ tinh nóng, và không đặt thuỷ tinh nóng lên bàn ướt hay lạnh. Không đưa khay thuỷ tinh từ ngăn đá thẳng vào lò, trừ khi nhà sản xuất nói rằng nó chịu được. Và không đặt khay thuỷ tinh hay đồ đất nung nào lên ngọn lửa chỉ vì chữ in trên nó nghe hay. Chữ "chịu lửa" không nói nó chịu được bước nhảy nào. Khi một cái khay đã nổ vỡ, hãy để nó nguội, và để một người lớn có đi giày nhặt các mảnh.

::: figure fig:xpn-check-dish {fig=m3-10-check-oven-or-freezer width=1}
Ba cái khay và ba lần thay đổi. Các bước nhảy là của @eq:xpn-shock, còn khay thép thì không có con số vì nó nhường.
:::

::: check chk:xpn-dish
Hãy dùng @fig:xpn-check-dish. Đây là câu hỏi về các con số, không phải một quy tắc cho bếp của bạn.

1. Với những lần thay đổi nào thì con số ước lượng của khay soda-vôi là quá nhỏ?
2. Với lần thay đổi nào thì ngay cả khay borosilicate cũng quá yếu?
3. Khay nào không gặp khó khăn với cả ba lần, và vì sao công thức không áp dụng cho nó?
4. Một loại thuỷ tinh mới có cùng độ bền và môđun như thuỷ tinh soda-vôi, nhưng độ nở chỉ bằng một nửa. Nó chịu được bước nhảy nào?
:::
