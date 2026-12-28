---
title: Một con số cho dung môi
source: content/O3-physical-organic-chemistry/11-solvents-and-ion-pairs/02-a-number-for-a-solvent.md
source_hash: 34beb1f5
translator: agent:vi-2026-12
reviewed_by: ""
---

Ethanol 60 % có "phân cực" không? Nó có phân cực hơn methanol không? (Methanol là chất độc. Uống phải nó, người ta có thể bị mù và chết [@pubchemmethanol2026].) Những từ như thế không giúp được nhiều. Năm 1948 Grunwald và Winstein nghĩ ra một điều đơn giản [@wikipediagrunwaldwinstein2026]. Hãy để một phản ứng làm trọng tài. Nó chạy nhanh đến đâu trong một chất lỏng thì đó là con số của chất lỏng ấy.

## Thang $Y$ {#sec:ipr-scale}

Trọng tài là *tert*-butyl chloride ở 25 °C. Chất lỏng dùng làm mốc để so mọi chất lỏng khác là ethanol 80 %.

::: definition def:ipr-ionizing-power (Khả năng ion hoá của dung môi) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Khả năng ion hoá** của một dung môi là
$$ Y = \lg\frac{k(\text{\textit{tert}-butyl chloride trong dung môi này})}{k(\text{\textit{tert}-butyl chloride trong ethanol 80 \%})}, $$ {#eq:ipr-y}
cả hai ở 25 °C. Thang này không có đơn vị, và ethanol 80 % có $Y = 0$.
:::

Một bậc trên thang này là một thừa số mười trong tốc độ của trọng tài. Chất lỏng có $Y = 2$ tạo ion nhanh gấp một trăm lần ethanol 80 %, còn chất lỏng có $Y = -1$ thì chậm hơn mười lần. Bạn đã quen loại con số này. Ở Chương 7, hằng số của một nhóm thế cũng đến từ một acid được chọn, theo đúng cách ấy.

::: example ex:ipr-y (Tám con số từ tám chiếc đồng hồ)
Hãy tính $Y$ của ethanol tinh khiết và của nước từ bảng ở @sec:ipr-eight-clocks.

*Lời giải.* Với ethanol, đó là $\lg(9{,}70\times 10^{-8}/9{,}24\times 10^{-6}) = \lg 0{,}0105 = -1{,}98$. Với nước, đó là $\lg(3{,}3\times 10^{-2}/9{,}24\times 10^{-6}) = \lg 3571 = 3{,}55$.

*Cả tám.* Từ ethanol 100 % đến nước: −1,98; −0,73; 0; 0,64; 1,14; 1,60; 2,14 và 3,55.

*Nhìn lại.* Các danh sách năm 1956 ghi −2,03; −0,75; 0; 0,60; 1,12; 1,66; 2,20 và 3,49 cho cùng các chất lỏng này [@wikipediagrunwaldwinstein2026]. Hai bộ số lệch nhau nhiều nhất là 0,06. Đó là 15 % trong một hằng số tốc độ, và nó cho bạn biết nên tin chữ số thứ hai sau dấu phẩy đến đâu.
:::

::: figure fig:ipr-y-ladder {fig=o3-11-y-ladder width=1}
Một số dung môi trên cái thang $Y$. Mỗi rung là một thừa số mười trong tốc độ của *tert*-butyl chloride. Các con số năm 1956 [@wikipediagrunwaldwinstein2026].
:::

@fig:ipr-y-ladder có một điều bất ngờ. Acetic acid đứng *cao hơn* ethanol. Trong một danh sách hằng số điện môi thì nó thấp hơn nhiều. Hãy nhớ điều này cho đến @sec:ipr-more-than-field.

## Một chất thứ hai trên đường thẳng {#sec:ipr-line}

Bây giờ hãy lấy một chất khác. Nó có đáp lại các dung môi như trọng tài không?

::: law law:ipr-winstein (Đường thẳng Grunwald-Winstein) {lean="none: một quy tắc tìm ra bằng phép đo"}
Với nhiều chất mở ra thành ion, logarit của hằng số tốc độ là một đường thẳng theo $Y$:
$$ \lg\frac{k}{k_0} = mY. $$ {#eq:ipr-winstein}
$k_0$ là hằng số trong ethanol 80 %. Độ dốc $m$ thuộc về chất và nhiệt độ. Với *tert*-butyl chloride ở 25 °C, nó bằng 1, vì thang được làm ra từ chính chất này.
:::

Độ dốc hỏi ngọn đèo có bao nhiêu điện tích, so với trọng tài. Chất có $m = 1$ đáp lại dung môi mạnh như trọng tài. Chất có $m = 0{,}3$ hầu như chẳng bận tâm. Trong chương này $m$ là một độ dốc, và nó không liên quan gì đến khối lượng.

::: example ex:ipr-m (Hai bromide)
*tert*-Butyl bromide, cũng là một chất lỏng dễ bắt lửa [@pubchemtertbutylbromide2026], có hằng số $0{,}45\times 10^{-5}$ trong ethanol và $37{,}0\times 10^{-5}$ mỗi giây trong ethanol 80 %, ở 25 °C [@cooper1948]. Hãy tìm $m$.

*Lời giải.* Thừa số là $37{,}0/0{,}45 = 82$, và logarit của nó là 1,91. $Y$ đi từ −1,98 đến 0. Vậy $m = 1{,}91/1{,}98 = 0{,}97$.

*Chất thứ hai.* 2-Bromopropane có hai nhóm methyl thay vì ba. Hơi của nó dễ cháy, và nó có thể gây hại cho khả năng sinh sản [@pubchem2bromopropane2026]. Ở 55 °C nó phản ứng với dung môi với các hằng số 0,0173; 0,236 và 0,667, tính theo $10^{-5}$ mỗi giây, trong ethanol 100, 80 và 60 % [@cooper1948]. Từ 100 đến 80 %, độ dốc là $\lg(13{,}6)/1{,}98 = 0{,}57$. Từ 80 đến 60 %, nó là $\lg(2{,}83)/1{,}14 = 0{,}40$.

*Nhìn lại.* Bromide thứ nhất cư xử như trọng tài. Chất thứ hai thì không, và độ dốc của nó còn chẳng giữ nguyên.
:::

::: figure fig:ipr-winstein-line {fig=o3-11-winstein-line width=1 interactive=mix-your-solvent}
*tert*-Butyl chloride trong tám chất lỏng ở 25 °C [@nbs1951] và *tert*-butyl bromide trong hai chất lỏng [@cooper1948], theo $Y$. Các điểm của chloride nằm trên đường thẳng của chúng vì $Y$ được làm ra từ chính các điểm ấy.
:::

@fig:ipr-winstein-line cần kèm hai lời cảnh báo. Tám điểm của chloride không thử được gì cả: chúng nằm trên đường thẳng theo định nghĩa. Còn hai điểm thì lúc nào cũng nằm trên *một* đường thẳng nào đó. Vậy bromide cho ta một độ dốc chứ không cho một phép thử. Phép thử bắt đầu từ điểm thứ ba, và đó là thứ 2-bromopropane mang đến.

## Độ dốc nhỏ hơn một {#sec:ipr-below-one}

::: figure fig:ipr-slope-below-one {fig=o3-11-slope-below-one width=1}
2-Bromopropane phản ứng với dung môi ở 55 °C, bên cạnh *tert*-butyl bromide ở cùng nhiệt độ. Cả hai đều chia cho hằng số của chúng trong ethanol 80 % [@cooper1948].
:::

Vì sao đường của 2-bromopropane ở @fig:ipr-slope-below-one thoải hơn, và vì sao nó cong? Có hai cách đọc.

- *Ít điện tích hơn.* Cation của 2-bromopropane thiếu một nhóm methyl để giúp nó. Ngọn đèo của nó có thể đến khi liên kết còn ngắn hơn, với ít điện tích hơn ở cả hai đầu.
- *Sự giúp đỡ từ phía sau.* Một phân tử dung môi đã đẩy từ phía sau trong lúc liên kết mở ra (@fig:ipr-solvent-helps). Khi đó một phần điện tích đã chuyển sang phân tử này. Giả sử alcohol đẩy giỏi hơn nước. Vậy mỗi lần thay alcohol bằng nước, bạn được thêm sức giữ và mất bớt sức đẩy.

::: figure fig:ipr-solvent-helps {fig=o3-11-solvent-helps-from-behind width=1}
Hai ngọn đèo. Bên trái, liên kết tự mở ra. Bên phải, một phân tử dung môi giúp từ phía sau, và điện tích được chia sẻ.
:::

Cách đọc thứ hai giải thích được cả chỗ cong, còn cách thứ nhất thì không. Vậy nó đúng chứ? Nó *còn lại*, và chỉ thế thôi. Để thử, bạn cần hai chất lỏng có cùng $Y$, một chất đẩy giỏi và một chất đẩy kém.

::: figure fig:ipr-lines-that-split {fig=o3-11-lines-that-split width=1}
Mô hình. Một chất trong hai họ hỗn hợp. Một họ đẩy từ phía sau, họ kia thì không. Cùng một $Y$ cho hai tốc độ.
:::

Trong một phép thử như thế, các điểm rơi vào hai đường thẳng (@fig:ipr-lines-that-split). Nếu chúng rơi vào một đường thì không có sức đẩy nào cả. Bài viết tổng quát về phương trình này nói rằng nó không khớp với mọi loại hỗn hợp [@wikipediagrunwaldwinstein2026]. Đó không phải là điều xấu hổ cho phương trình. *Một đường thẳng bị tách đôi là một đường thẳng vừa đặt ra câu hỏi mới.* Một con số duy nhất không thể vừa cho biết chất lỏng giữ ion giỏi đến đâu, vừa cho biết nó tấn công giỏi đến đâu.

::: check chk:a-number-for-a-solvent
1. Một chất lỏng có $Y = -0{,}30$. *tert*-Butyl chloride phản ứng trong đó nhanh đến đâu, so với ethanol 80 %? Chu kì bán huỷ của nó ở 25 °C là bao nhiêu?
2. Một chất có $m = 0{,}50$. Tốc độ của nó thay đổi theo thừa số nào khi đi từ ethanol 100 % sang 50 %?
3. @fig:ipr-check-m-says có các đường thẳng của ba chất P, Q và R. Hãy xếp chúng theo điện tích trên ngọn đèo. Với chất nào, bạn sẽ tìm sự giúp đỡ từ phía sau trước tiên?
4. Vì sao các điểm của *tert*-butyl chloride không thử được định luật?
:::

::: figure fig:ipr-check-m-says {fig=o3-11-check-m-says width=1}
Dành cho câu tự kiểm tra 3. Ba chất theo $Y$. Mô hình.
:::
