---
title: Khi ít đi mà chẳng sao
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/01-when-less-does-not-matter.md
source_hash: 57431f20
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc phà nhỏ chở hai mươi người qua sông, và mỗi giờ nó chạy bốn chuyến. Buổi sáng có năm trăm người đợi. Trong giờ tới có bao nhiêu người qua sông? Tám mươi. Đến chiều còn hai trăm người, và mỗi giờ vẫn có tám mươi người qua sông. Hàng người dài bao nhiêu không quan trọng, vì chuyến nào phà cũng đầy.

Tối muộn, có bảy người đợi. Phà chạy với bảy người.

Bậc không chỉ có thế. Nó không phải là một phản ứng kì lạ. Nó là một chiếc phà đầy khách, và nó chấm dứt khi phà không còn đầy.

## Chỗ nào cũng đầy {#sec:fad-full-places}

Trong hoá học, phà ở đâu? Phà là những cái chỗ. Trên tấm lưới kim loại của một nhà máy, một phân tử phải đậu trên kim loại rồi mới phản ứng được. Trong cơ thể, nó phải nằm trong túi của một enzyme. Số chỗ là cố định. Nếu phân tử nhiều hơn chỗ rất nhiều thì chỗ nào cũng có khách, và thêm một phân tử trong khí thì nó cũng phải đợi như những phân tử khác.

::: figure fig:fad-full-surface {fig=p4-02-full-surface width=1}
Một bề mặt có tám chỗ. Bên trái, có ít phân tử trong khí: hai chỗ có khách. Ở giữa và bên phải, chỗ nào cũng có khách. Khí nhiều gấp đôi chẳng thay đổi gì, vì không còn phân tử nào đậu xuống được nữa.
:::

P2 có tốc độ cho enzyme (@eq:cat-saturation). Một bề mặt chỉ có một loại khách cho cùng một dạng:
$$ r = r_\mathrm{max}\,\frac{c}{K_\mathrm{M} + c}. $$ {#eq:fad-busy-rate}
Phân số là tỉ lệ các chỗ đã có khách. Hằng số $K_\mathrm{M}$ là nồng độ mà ở đó một nửa số chỗ có khách. (Chương 11 suy ra định luật này một cách cẩn thận, và hỏi khi nào thì dùng nó là hợp lí.) Điều ta muốn biết ở đây là điều P2 đã không hỏi. Chất ấy mất dần theo *thời gian* như thế nào?

::: derivation der:fad-busy-time (Một cái chỗ dần dần ít việc) {lean="none: tách biến với tích phân của 1 chia cho c"}
Trong mỗi giây, $\mathrm{d}c/\mathrm{d}t = -r_\mathrm{max}\,c/(K_\mathrm{M} + c)$. Đưa $c$ sang trái và thời gian sang phải:
$$ \frac{K_\mathrm{M} + c}{c}\,\mathrm{d}c = \left(\frac{K_\mathrm{M}}{c} + 1\right)\mathrm{d}c = -r_\mathrm{max}\,\mathrm{d}t. $$
Cộng dồn cả hai vế từ lúc bắt đầu đến thời điểm $t$. Số hạng thứ nhất cho một logarit, còn số hạng thứ hai cho chính hiệu số:
$$ (c_0 - c) + K_\mathrm{M}\ln\frac{c_0}{c} = r_\mathrm{max}\,t. $$ {#eq:fad-busy-time}
:::

Hai người bạn cũ đứng cạnh nhau trong dòng này. Phần $c_0 - c$ là đường thẳng của bậc không, và logarit là bậc một. Lúc đầu, $c_0 - c$ tăng nhanh còn logarit hầu như không nhúc nhích. Lúc cuối thì ngược lại.

::: example ex:fad-line-breaks (Còn lại gì khi đường thẳng bảo là hết?)
Một chất bắt đầu ở $c_0 = 100$ đơn vị, và một enzyme có $K_\mathrm{M} = 5$ đơn vị lấy đi được $r_\mathrm{max} = 5$ đơn vị trong một phút. Nửa đầu mất bao lâu? Và sau 20 phút còn lại gì?

*Một phản ứng bậc không thuần tuý* cần 10 phút cho một nửa, và sau 20 phút không còn gì.

*Nửa đầu* theo @eq:fad-busy-time: $(50 + 5\ln 2)/5 = 53{,}5/5 = 10{,}7$ phút. Như vậy chỉ nhiều hơn đường thẳng 7 phần trăm.

*Sau 20 phút*, vế phải là 100, nên $c = 5\ln(100/c)$. Thử $c = 10$: vế phải là 11,5. Thử 11: được 11,04. Vậy $c = 11$ đơn vị. Khi đường thẳng bảo "hết", 11 phần trăm của chất vẫn còn đó. Từ đây, thời gian để còn một nửa ngày càng ngắn: 1,8 phút, rồi 1,2, rồi 1,0. Nó tiến gần đến $5\ln 2/5 = 0{,}7$ phút, và đó là bậc một.
:::

::: figure fig:fad-line-that-must-break {fig=p4-02-line-that-must-break width=1}
Chất trong @ex:fad-line-breaks. Đường thẳng là bậc không. Đường cong từ từ rời khỏi nó rồi uốn, và không bao giờ chạm đến 0. Hình nhỏ vẽ cùng đường cong ấy trên một trục logarit: ở đó thì *phần cuối* thẳng. Tính với các số tự đặt ra.
:::

Vì sao một đường thẳng bậc không phải gãy? Hãy hỏi định luật ở chỗ cuối. Nó nói rằng chất ấy mất đi với tốc độ lớn nhất chừng nào còn chút gì, rồi dừng khựng lại khi không còn gì. Khi đó một phân tử duy nhất phải làm cho mọi chỗ đều bận. Không phân tử nào làm được.

## Bậc là tỉ lệ các chỗ trống {#sec:fad-empty-places}

Trên đường đi, khi phà đầy một nửa, bậc là bao nhiêu? P2 đã biến bậc thành một độ dốc: trên hai trục logarit, bậc là độ dốc của tốc độ theo nồng độ (@sec:fas-order-is-a-slope). Điều này dùng được ở mỗi điểm của một đường cong, cả khi độ dốc thay đổi từ điểm này sang điểm khác.

::: derivation der:fad-empty-places (Bậc tại một nồng độ) {lean="none: đạo hàm của một logarit"}
Logarit của @eq:fad-busy-rate là $\ln r = \ln r_\mathrm{max} + \ln c - \ln(K_\mathrm{M} + c)$. Ta muốn độ dốc của nó theo $\ln c$. Khi $\ln c$ tăng một bước nhỏ $\mathrm{d}c/c$, số hạng cuối tăng $\mathrm{d}c/(K_\mathrm{M} + c)$. Vậy
$$ n = \frac{\mathrm{d}\ln r}{\mathrm{d}\ln c} = 1 - \frac{c}{K_\mathrm{M} + c} = \frac{K_\mathrm{M}}{K_\mathrm{M} + c}. $$ {#eq:fad-empty-places}
:::

Hãy đọc lại kết quả lần nữa. Tỉ lệ các chỗ có khách là $c/(K_\mathrm{M} + c)$. Phần còn lại, $K_\mathrm{M}/(K_\mathrm{M} + c)$, là tỉ lệ các chỗ *trống*. Vậy trên một bề mặt đầy thì bậc là không, trên một bề mặt trống thì bậc là một, và khi một nửa số chỗ có khách thì bậc là một phần hai. Bậc không phải là một tính chất của chất ấy. Nó cho bạn biết còn bao nhiêu chỗ trống.

::: figure fig:fad-order-is-room {fig=p4-02-order-is-room width=0.9}
Bậc theo nồng độ, với đơn vị là $K_\mathrm{M}$. Ở nồng độ $K_\mathrm{M}$, bậc là một phần hai. Phải đến 19 lần $K_\mathrm{M}$ thì bậc mới xuống đến 0,05.
:::

Một loại thuốc ở liều cao có thể cư xử như vậy: lượng gấp đôi thì ở lại lâu hơn gấp đôi. Đó là một lí do chính đáng để đọc tờ giấy trong hộp thuốc và hỏi bác sĩ hay dược sĩ, và không bao giờ tự tính liều thuốc từ một định luật. Mọi con số nghe như thuốc men trong chương này đều là số tự đặt ra.

::: figure fig:fad-busy-enzyme {fig=p4-02-busy-enzyme width=1}
Một chất trong máu với một enzyme đã đầy (bên trái), và một chất với một enzyme còn nhiều chỗ (bên phải), mỗi chất với một lượng lúc đầu và với lượng gấp đôi. Bên trái, lượng gấp đôi cần hơn gấp đôi thời gian một chút. Bên phải, nó cần thêm một chu kì bán huỷ. Các số tự đặt ra.
:::

## Hai lí do cho một số không {#sec:fad-two-zeros}

Còn một cách khác để có bậc không, và bạn đã thấy nó rồi. Trong đồng hồ iodine, vitamin C giảm theo một đường thẳng (@sec:what-the-clock-measures). Ở đó không có chỗ nào đầy. Vitamin C đợi iodine, và iodine đến từ một giai đoạn chậm mà vitamin C không tham gia. Một đường thẳng như thế không uốn ở chỗ cuối. Nó đứt ngang, và cả cốc chuyển sang màu xanh ngay lập tức.

Vậy hãy nhìn phần mười cuối cùng của một đường thẳng. Nếu nó uốn, có cái gì đó đã đầy và đang trống dần. Nếu nó kết thúc như một sợi chỉ bị cắt, chất ấy không tham gia vào giai đoạn chậm. Cả hai đều có bậc không ở giữa lần chạy. Chỗ cuối phân biệt chúng, và trong chương này đây không phải là lần cuối cùng mà chỗ cuối làm được như vậy.

::: check chk:when-less-does-not-matter
1. Với bậc không thuần tuý, một phần tư cuối cùng của chất cần bao nhiêu phần của toàn bộ thời gian?
2. Một enzyme có $K_\mathrm{M}$ = 2 mmol/L, và chất có nồng độ 8 mmol/L. Bao nhiêu phần các túi đang bận? Bậc lúc này là bao nhiêu?
3. @fig:fad-check-order-zero có ba lần chạy đều bắt đầu trên cùng một đường thẳng. Lần nào có một bề mặt đầy, lần nào đợi một giai đoạn khác, và lần nào chưa bao giờ có bậc không?
4. Có người thấy một đường thẳng xuống đến 60 phần trăm và báo cáo là bậc không. Bạn sẽ hỏi gì?
:::

::: figure fig:fad-check-order-zero {fig=p4-02-check-order-zero width=0.9}
Cho câu hỏi 3 của phần kiểm tra. Ba lần chạy bắt đầu giống nhau.
:::

Một bậc bằng một phần hai, ở đâu đó giữa trống và đầy. Có phản ứng nào *giữ* một bậc như thế từ đầu đến cuối không? Và nếu có, đường cong của chúng trông thế nào?
