---
title: Một nhúm muối không tham gia
source: content/P4-chemical-kinetics/12-in-a-crowd/05-a-pinch-of-salt.md
source_hash: 3001d070
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai ion phản ứng trong nước. Bạn thêm một ít kali nitrat. Không ion nào của nó tham gia, và cuối cùng tất cả vẫn còn đó. Tốc độ có thay đổi không?

Có, và theo một chiều mà bạn đoán trước được. Đây là một trong số ít chỗ mà một thìa muối cho bạn biết điều gì đó về một con đèo.

## Một đám mây làm thay đổi cặp ion {#sec:cro-cloud}

A1 có lí do (@def:act-ionic-atmosphere). Trong một dung dịch muối, quanh mỗi ion có hơi nhiều ion trái dấu hơn là ion cùng dấu với nó. Đám mây này mỏng và không bao giờ đứng yên, nhưng tính trung bình thì nó có đó (@fig:cro-cloud). Nhìn từ xa, đám mây che đi một phần của điện tích.

::: figure fig:cro-cloud {fig=p4-12-cloud-round-an-ion width=1}
Một ion dương trong một dung dịch muối, và cùng ion ấy với một trăm khoảnh khắc chồng lên nhau. Trong một khoảnh khắc bạn hầu như không thấy trật tự nào. Trong tổng thì có nhiều dấu trừ hơn ở gần giữa. Mô phỏng bằng lí thuyết đơn giản cho 0,1 mol/L.
:::

Bây giờ hãy nghĩ đến hai ion *cùng* dấu. Chúng đẩy nhau ra. Khi có muối, mỗi ion có một đám mây trái dấu, và lực đẩy yếu hơn. Chúng đến với nhau thường xuyên hơn, và tốc độ *tăng*. Hai ion *trái* dấu hút nhau. Các đám mây làm lực hút yếu đi, và tốc độ *giảm*. Còn nếu một bạn phản ứng không mang điện, thì không có lực đẩy hay lực hút nào để một đám mây làm yếu đi. Khi ấy muối phải không gây ra gì.

Có bao nhiêu muối? Thước đo là *lực ion* $I$ (@def:act-ionic-strength), bằng một nửa tổng của mỗi nồng độ nhân với bình phương điện tích của nó. Với kali nitrat, nó bằng nồng độ.

## Định luật {#sec:cro-salt-law}

Có một lối ngắn đi đến con số, và nó đi qua con đèo. Theo @law:pas-eyring, tốc độ đi theo số cặp ở trên đèo, và các cặp này cân bằng với các bạn phản ứng. Một cân bằng trong dung dịch muối tính theo hoạt độ chứ không theo nồng độ. Với A, với B và với cặp ở trên đèo, các hệ số hoạt độ là $\gamma_\mathrm{A}$, $\gamma_\mathrm{B}$ và $\gamma_\ddagger$. Vậy
$$ k = k_0\,\frac{\gamma_\mathrm{A}\gamma_\mathrm{B}}{\gamma_\ddagger}, $$ {#eq:cro-gammas}
trong đó $k_0$ là hằng số khi không có muối. Điện tích của cặp ở trên đèo là bao nhiêu? Cả hai bạn đều ở trong nó, nên nó là $z_\mathrm{A} + z_\mathrm{B}$. Ta không cần biết gì thêm về con đèo. Bây giờ hãy dùng định luật Debye và Hückel ở dạng có mẫu số, $\lg\gamma = -0{,}509\,z^2 s$ với $s = \sqrt I/(1 + \sqrt I)$, ba lần:
$$ \lg\frac{k}{k_0} = -\qty{0.509}{}\,s\left[z_\mathrm{A}^2 + z_\mathrm{B}^2 - (z_\mathrm{A} + z_\mathrm{B})^2\right] = +\qty{0.509}{}\,s \cdot 2z_\mathrm{A}z_\mathrm{B}. $$
Các bình phương đã mất, và tích của các điện tích còn lại.

::: law law:cro-salt (Hiệu ứng muối động học) {lean="none: một định luật của tự nhiên cho dung dịch loãng"}
Trong nước ở 25 °C, hằng số tốc độ của một giai đoạn giữa hai ion thay đổi theo lực ion $I$ tính bằng mol/L như sau:
$$ \lg k = \lg k_0 + \qty{1.02}{}\,z_\mathrm{A}z_\mathrm{B}\,\frac{\sqrt I}{1 + \sqrt I}, $$ {#eq:cro-salt}
cho đến khoảng 0,1 mol/L. Đây là **hiệu ứng muối động học**. Dưới 0,001 mol/L thì mẫu số gần bằng 1, và chỉ riêng $\sqrt I$ là đủ.
:::

Trong @fig:cro-salt-lines bạn thấy năm đường xuất phát từ một điểm. Cùng dấu thì đi lên, trái dấu thì đi xuống, và với một bạn trung hoà thì đường nằm ngang. Độ dốc là một số nguyên nhân 1,02. *Vậy bạn có thể đọc tích các điện tích từ một đồ thị.* Johannes Brønsted và Niels Bjerrum đã cho định luật này tên của mình, và các bảng hằng số tốc độ vẫn dùng nó để loại phần của muối ra khỏi một phép đo [@buxton1988, trang 521].

::: figure fig:cro-salt-lines {fig=p4-12-salt-lines width=1}
Logarit của $k/k_0$ theo lượng muối ở dạng của @eq:cro-salt, cho năm tích điện tích. Trục trên có lực ion. Kết quả tính toán cho nước ở 25 °C.
:::

::: example ex:cro-salt (Hai và hai)
Hai ion phản ứng, một ion có hai điện tích và một ion có một điện tích, cả hai cùng dấu. Tích là +2. Hằng số thay đổi theo hệ số nào ở $I$ = 0,001; 0,01; 0,02 và 0,05 mol/L? Còn với −2 thì sao?

*Lời giải.* Ở 0,01, $\sqrt I = 0{,}1$ và $s = 0{,}1/1{,}1 = 0{,}0909$. Vậy $\lg(k/k_0) = 1{,}02 \times 2 \times 0{,}0909 = 0{,}185$, và hệ số là 1,53. Làm như thế với các giá trị kia:

| $I$, mol/L | 0,001 | 0,01 | 0,02 | 0,05 |
| ------------ | ----- | ----- | ----- | ----- |
| tích +2 | 1,15 | 1,53 | 1,79 | 2,36 |
| tích −2 | 0,87 | 0,65 | 0,56 | 0,42 |
| +2 với $\sqrt I$, không có mẫu số | 1,16 | 1,60 | 1,94 | 2,86 |

*Hãy nhìn cột đầu tiên.* Một milimol muối trong một lít là một nhúm, khoảng một phần mười gam. Nó làm tốc độ thay đổi 15 phần trăm. Ai đo tốc độ của các ion mà không biết lực ion thì có một sai số ẩn trong mỗi con số.
:::

Người ta làm gì với chuyện này? Người ta thêm *nhiều* muối hơn. Nghe thì lạ, nhưng cách ấy có hiệu quả. Nếu một dung dịch có 0,1 mol/L một muối không tham gia, thì vài ion phản ứng rồi biến mất không làm thay đổi tổng. Khi ấy hằng số thuộc về dung dịch muối này, và nó giữ nguyên trong suốt lần chạy. Trong @fig:cro-add-salt bạn chọn điện tích và lượng muối.

::: figure fig:cro-add-salt {fig=p4-12-add-the-salt width=1 interactive=add-the-salt}
Ba tích điện tích, mỗi tích không có muối và với $I$ = 0,05 mol/L. Các cột là $k/k_0$. Các bạn cùng dấu được lợi, các bạn trái dấu bị thiệt. Tính từ @eq:cro-salt. Trong bản đọc trên máy, bạn chọn cả hai.
:::

## Chỗ định luật kết thúc {#sec:cro-law-ends}

Đây là định luật cho những dung dịch *loãng*. Loãng đến đâu? Hãy so sánh nó với những dạng mang nhiều thứ hơn. @fig:cro-law-ends có ba dạng cho tích +2: căn bậc hai đơn thuần, căn bậc hai với mẫu số, và quy tắc Davies từ A1 (@eq:act-davies). Ở 0,001 mol/L chúng khớp nhau đến một phần trăm. Ở 0,01 chúng cho 1,60; 1,53 và 1,51. Ở 0,1 chúng cho 4,4; 3,1 và 2,7, và từ lí thuyết không ai nói được cái nào đúng.

::: figure fig:cro-law-ends {fig=p4-12-where-the-law-ends width=0.95}
Ba dạng của định luật cho tích +2, đến 0,1 mol/L. Ở bên trái chúng là một đường. Ở bên phải, chỗ khác nhau lớn hơn phần lớn các sai số của một phép đo. Kết quả tính toán cho nước ở 25 °C.
:::

Lí do nằm ở đám mây. Ở 0,1 mol/L nó dày khoảng 1 nm, và như thế là lớn bằng chính cặp ion (@eq:act-thickness). Khi ấy điều quan trọng là *những* ion nào ở trong nó, chúng lớn đến đâu, và có ion nào đứng giữa hai bạn phản ứng không. Với hai ion cùng dấu, chỉ một ion trái dấu đã có thể làm một cây cầu. Berta Perlmutter-Hayman và Gabriel Stein xem xét các phản ứng giữa hai ion âm, và họ thấy rằng lực ion không còn là thước đo đúng nữa [@perlmutter1964]. Chúng tôi chỉ biết phần tóm tắt của bài báo ấy.

Và có một cái bẫy thứ hai. Một loạt điểm ở rất xa ngoài phạm vi của định luật vẫn có thể nằm trên một đường thẳng. @fig:cro-salt-1979 cho thấy tám điểm ở 0,2 đến 1,05 mol/L, cho hai ion âm có 2 và 1 điện tích. Đường ấy thẳng, nhưng độ dốc của nó là 1,2 chứ không phải 2. Nếu bạn dùng nó để đếm điện tích, bạn sẽ tìm được tích +1,2. Bài thực hành với dữ liệu của chương này mổ xẻ các điểm ấy (@sec:the-salt-of-1979).

::: figure fig:cro-salt-1979 {fig=p4-12-salt-data-1979 width=1}
Các điểm của năm 1979 cho persulfate và iodide trong nước có kali chloride ở 25 °C. Nét liền: đường thẳng khớp nhất với chúng. Nét đứt: một đường có độ dốc của định luật đơn giản, 2,04, đi qua điểm đầu tiên. Dữ liệu: [@ahmed1979].
:::

::: check chk:a-pinch-of-salt
1. Ba đường trong @fig:cro-check-salt là của ba phản ứng giữa các ion. Hãy đọc tích các điện tích từ mỗi đường.
2. $\ce{Fe^3+}$ phản ứng với $\ce{SCN-}$, và ai đó thêm natri perchlorate, chất không tham gia. Hằng số của giai đoạn này tăng hay giảm?
3. Một ester không mang điện phản ứng với $\ce{OH-}$. Định luật nói gì về muối?
4. Một người bạn thấy $\lg k$ theo $\sqrt I$ là một đường thẳng từ 0,5 đến 1 mol/L và nói: "Định luật đúng cho đến 1 mol/L." Bạn trả lời thế nào?
:::

::: figure fig:cro-check-salt {fig=p4-12-check-salt width=1}
Dùng cho câu 1 của phần tự kiểm tra. Ba phản ứng tự đặt ra giữa các ion trong nước ở 25 °C.
:::
