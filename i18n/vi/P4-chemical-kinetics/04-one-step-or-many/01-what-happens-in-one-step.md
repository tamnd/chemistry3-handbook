---
title: Điều gì xảy ra trong một giai đoạn
source: content/P4-chemical-kinetics/04-one-step-or-many/01-what-happens-in-one-step.md
source_hash: 0e9bc0aa
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tờ hoá đơn của quán ăn ghi hai bát canh, một đĩa cá, một cốc cà phê. Nó không nói ai ăn món gì, cũng không nói món nào trước. Một phương trình hoá học cũng là một tờ hoá đơn như thế. $\ce{2N2O5 -> 4NO2 + O2}$ nói cái gì đã mất và cái gì đã đến khi mọi chuyện xong xuôi.

Giai đoạn sơ cấp là một loại câu khác. Nó nói điều gì xảy ra trong một sự kiện, với mấy hạt này, ngay lúc này. P2 có định nghĩa (@def:fas-elementary-step). Rắc rối là trên giấy hai thứ trông giống hệt nhau: công thức, dấu cộng, một mũi tên. @fig:ste-three-views cho thấy một giai đoạn và một tổng cùng một lúc, với chất khí của bạn học sinh.

::: figure fig:ste-three-views {fig=p4-04-three-views-step-and-sum width=1}
Một chất khí với ba cách nhìn. Trong bình, màu nâu đậm dần. Giữa các hạt, một $\ce{N2O5}$ vỡ thành hai phần: đó là một giai đoạn. Trên trang giấy là tổng của mọi giai đoạn. Các hạt không vẽ theo tỉ lệ.
:::

Vì thế tập sách này đóng khung mỗi giai đoạn. Một dòng của cơ chế nằm trong một cái hộp, bên cạnh là số thứ tự của giai đoạn. Một tổng thì đứng tự do. Khi không thấy khung, bạn đừng hỏi ai đã gặp ai.

::: figure fig:ste-frame {fig=p4-04-frame-for-a-step width=1}
Cách tập sách này vẽ hai thứ. Một giai đoạn có khung và số thứ tự, và hình của nó vẽ một sự kiện. Một tổng không có khung, cũng không có hình của sự kiện nào.
:::

## Một, hai, và hầu như không bao giờ là ba {#sec:ste-one-two-three}

Bao nhiêu hạt có thể tham gia vào một sự kiện? Hãy đếm những hạt phải đến cùng một chỗ trước khi có điều gì xảy ra.

::: definition def:ste-molecularity (Phân tử số) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phân tử số** của một giai đoạn sơ cấp là số hạt tham gia vào sự kiện của nó, đếm ở vế trái. Giai đoạn có một hạt là giai đoạn *đơn phân tử*, có hai hạt là *lưỡng phân tử*, và có ba hạt là *tam phân tử*.
:::

Một: một phân tử vỡ ra, hoặc uốn sang một dạng khác, và lúc ấy nó không cần ai giúp. Hai: một hạt khác đến, và có cái gì đó đổi chủ. Ba: ba hạt phải ở cùng một chỗ nhỏ vào cùng một lúc.

::: figure fig:ste-partners {fig=p4-04-one-two-three-partners width=1}
Ba sự kiện. Một mình: một phân tử bromine mở ra. Với một hạt khác: một nguyên tử hydrogen lấy một nguyên tử của $\ce{Br2}$. Với hai hạt khác: hai nguyên tử bromine ghép lại, và một hạt thứ ba M mang năng lượng bay đi. Các quả cầu không vẽ theo tỉ lệ.
:::

Từ này chỉ dành cho các giai đoạn. "Phân tử số của $\ce{2N2O5 -> 4NO2 + O2}$" là một câu hỏi không có câu trả lời, cũng như bạn không thể hỏi tờ hoá đơn được ăn vào giây nào. *Bậc* lại là một thứ khác nữa. Nó đến từ thí nghiệm, và phản ứng nào có một định luật đơn giản cũng có bậc.

Loại thứ ba hiếm đến mức nào? Bạn ước lượng được bằng một hình cầu.

::: example ex:ste-three-that-meet (Bao nhiêu lần thì có một phân tử thứ ba ở gần?)
Hai phân tử của một chất khí vừa gặp nhau. Khả năng có một phân tử thứ ba ở đó cùng lúc là bao nhiêu, ở 1 bar và 25 °C?

Ta quy ước "ở đó" nghĩa là gần hơn một đường kính của một phân tử nhỏ. Ta lấy $d = \qty{0.37}{nm}$, con số tròn của chúng tôi cho một phân tử như $\ce{N2}$. Trong mỗi mét khối, chất khí có
$$ n = \frac{p}{\const{k_B}\,T} = \frac{\qty{1.00e5}{Pa}}{\qty{1.381e-23}{J/K} \times \qty{298}{K}} = \qty{2.43e25}{m^{-3}} $$
phân tử. Hình cầu bán kính $d$ có thể tích $\tfrac{4}{3}\pi d^3 = \qty{2.12e-28}{m^3}$. Tích của hai số là 0,0052.

Vậy cứ khoảng 190 lần gặp thì có 1 lần có phân tử thứ ba ở gần. Đây là một con số thô. Nếu lấy $d$ là 0,30 nm thì là 1 trên 360, và với 0,40 nm thì là 1 trên 150. Nhưng nó không phải là một phần hai, cũng không phải là một phần triệu.
:::

Từ đây có hai điều. Một giai đoạn cần ba hạt thì hiếm, nhưng vẫn có thể có. Khi hai nguyên tử ghép lại, chúng cần hạt thứ ba, vì phải có ai đó mang năng lượng đi. Chương 9 nói về việc này. Và con số ấy đi theo áp suất: khi áp suất còn một phần mười thì hạt thứ ba hiếm hơn mười lần. Với bốn hạt, bạn phải nhân thêm một lần nữa với một thừa số như thế. Chúng tôi không biết giai đoạn nào có bốn hạt, và một phương trình có năm phân tử ở vế trái là một tổng.

::: figure fig:ste-three-at-once {fig=p4-04-three-at-once width=0.8}
Khả năng có một phân tử thứ ba ở trong khoảng 0,37 nm khi hai phân tử đã gặp nhau, ở 25 °C, theo áp suất. Cả hai trục đi theo từng bước mười lần. Tính như trong @ex:ste-three-that-meet, cho một khí lí tưởng.
:::

## Định luật của một giai đoạn {#sec:ste-law-of-a-step}

Với một tổng, bạn phải đo mới có định luật. Với một giai đoạn, bạn viết được nó ra, và lí do như sau. Hãy lấy giai đoạn $\ce{A + B -> C}$, và cho vào bình lượng A gấp đôi. Ở từng sự kiện riêng lẻ, không có gì thay đổi. Số cặp gồm một A và một B gấp đôi, nên số sự kiện trong mỗi giây cũng gấp đôi.

::: law law:ste-rate-of-a-step (Tốc độ của một giai đoạn sơ cấp) {evidence=lab:ste-counters lean="none: một phát biểu về tự nhiên, cho một hỗn hợp mà trong đó các hạt phân bố ngẫu nhiên"}
Tốc độ của một giai đoạn sơ cấp là một hằng số nhân với nồng độ của mỗi hạt tham gia, mỗi hạt được tính đúng số lần nó tham gia. Với các giai đoạn có một hạt và hai hạt:
$$ \ce{A -> P}:\; r = k\,[\mathrm{A}], \qquad \ce{A + B -> P}:\; r = k\,[\mathrm{A}][\mathrm{B}], \qquad \ce{2A -> P}:\; r = k\,[\mathrm{A}]^2. $$ {#eq:ste-rate-of-a-step}
Hằng số phụ thuộc vào nhiệt độ, và không phụ thuộc vào các nồng độ.
:::

Gói trong một câu: trong một giai đoạn, các hệ số chính là các bậc. Đây là quy tắc mà học sinh dùng cho mọi phương trình. Quy tắc thì hay, chỉ có chỗ dùng là sai.

::: figure fig:ste-order-of-a-step {fig=p4-04-order-of-a-step width=1}
Ba giai đoạn, định luật của chúng, và tốc độ khi bạn cho thêm A. Mọi con số được so với lúc đầu. A gấp đôi cho tốc độ gấp đôi trong hai giai đoạn đầu, và gấp bốn khi hai A phải gặp nhau.
:::

Có hai nhận xét về dạng cuối. Với $\ce{2A -> P}$, tốc độ $r$ đếm các sự kiện, và mỗi sự kiện dùng hai A. Vậy A giảm với tốc độ $2r = 2k\,[\mathrm{A}]^2$. Có tác giả đưa số 2 vào trong hằng số. Khi bạn chép hằng số của một giai đoạn như thế, hãy xem tác giả đếm theo cách nào (@sec:rat-two-equations).

Nhận xét thứ hai là về điều kiện. Các hạt phải phân bố ngẫu nhiên, và các sự kiện không được làm xáo trộn đám đông. Trong một chất lỏng đặc, nơi các hạt mất nhiều thời gian mới tìm thấy nhau, định luật phải được xem lại (Chương 12). Với một phân tử tự vỡ ra trong một chất khí loãng, $k$ giảm khi áp suất giảm (Chương 9). Với các giai đoạn của chương này thì định luật dùng được.

## Nó có thể là một giai đoạn không? {#sec:ste-can-it-be}

Hãy nhìn một dòng có mũi tên, và hỏi ba câu. Có phải nhiều nhất hai hạt gặp nhau không, hoặc ba hạt khi một hạt chỉ mang năng lượng đi? Biến đổi ấy có xảy ra được trong một sự kiện không, với một hay hai liên kết mở ra hoặc đóng lại? Mỗi sản phẩm có ngay lúc ấy không, hay nó còn phải gặp một hạt khác đã?

$\ce{H + Br2 -> HBr + Br}$ đi qua được. Một liên kết mở và một liên kết đóng. $\ce{2H2 + O2 -> 2H2O}$ trượt ở câu thứ nhất, rồi lại trượt ở câu thứ hai.

::: figure fig:ste-step-judge {fig=p4-04-step-judge width=1 interactive=step-judge}
Tám dòng có mũi tên. Dòng nào có thể là một giai đoạn, và dòng nào chỉ có thể là một tổng? Trong hình động, bạn quyết định trước, rồi hình mới trả lời.
:::

Một dòng đi qua được thì *có thể* là một giai đoạn. Nó không nhất thiết là một giai đoạn. $\ce{H2 + I2 -> 2HI}$ đi qua cả ba câu hỏi, và suốt bảy mươi năm người ta coi nó là một giai đoạn. @sec:what-a-law-cannot-say kể chuyện gì đã xảy ra với nó.

::: check chk:what-happens-in-one-step
1. Phân tử số của mỗi giai đoạn trong bốn giai đoạn ở @fig:ste-check-molecularity là bao nhiêu?
2. Với giai đoạn $\ce{A + B -> C}$, bạn giảm thể tích của bình còn một nửa, và không có gì khác thay đổi. Tốc độ thay đổi theo thừa số nào?
3. Định luật của phản ứng $\ce{2A + B -> C}$ là $r = k\,[\mathrm{A}]^2[\mathrm{B}]$. Điều này có chứng tỏ rằng ba hạt gặp nhau không?
4. Có người nói: "Phản ứng này có bậc một phần hai, vậy phân tử số của nó là một phần hai." Sai ở đâu?
:::

::: figure fig:ste-check-molecularity {fig=p4-04-check-molecularity width=1}
Cho câu hỏi 1 của phần kiểm tra. Bốn giai đoạn của một chất khí.
:::

Một giai đoạn là một câu chuyện ngắn có một hoặc hai nhân vật. Chất khí của bạn học sinh có ba câu chuyện như thế, và gộp lại chúng phải cho ra tờ hoá đơn. Người ta cộng các câu chuyện bằng cách nào?
