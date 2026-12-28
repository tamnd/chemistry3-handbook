---
title: Một phân số có hàng chữ nhỏ
source: content/P9-photochemistry/05-counting-the-photons/01-a-fraction-with-small-print.md
source_hash: 4e5a213e
translator: agent:vi-2026-12
reviewed_by: ""
---

"Hiệu suất lượng tử là 0,55." Đó là một câu bạn có thể đọc thấy trong các bài báo, và nó có ích cỡ như câu "giá là 12". Mười hai gì? Cho bao nhiêu hàng, và vào lúc nào?

## Một photon, bốn hiệu suất {#sec:qyd-four-yields}

::: figure fig:qyd-three-views {fig=p9-05-three-views-a-yield width=1}
Ba góc nhìn một hiệu suất. Điều bạn thấy: ánh sáng đi vào một cái bình, và một phần đi ra ở phía sau. Thứ có ở đó: vài phân tử đã nhận một photon, và vài phân tử trong số ấy đã biến đổi. Cách chúng ta viết: một phân số. Photon đã đi qua thì không nằm trong số đếm nào.
:::

Ta hãy đếm với acetone ở phần mở đầu. Ta cho ánh sáng 248 nm vào chất khí loãng, và để cho đúng 100 photon bị hấp thụ. Bấy nhiêu phân tử bị kích thích. Sau đó ta có gì?

Câu trả lời thứ nhất nói về *các phân tử đã vỡ*. Một nhóm đếm gộp mọi gốc tự do, so chúng với một chất chuẩn và tìm được 0,98 ± 0,10 cho mỗi photon [@khamaganov2009]. Vậy gần như phân tử kích thích nào cũng vỡ. Trong một trăm phân tử thì khoảng 98 vỡ, và rất có thể là tất cả.

Câu trả lời thứ hai nói về *các gốc methyl*. Trong khí loãng, chính phòng thí nghiệm ấy tìm được 1,42 ± 0,15 cho mỗi photon [@khamaganov2007]. Nhiều hơn một! Có phải một photon đã làm vỡ nhiều hơn một phân tử không?

Không phải. Hãy nhìn xem chuyện gì xảy ra với mảnh lớn hơn:

$$\ce{CH3CO -> CH3 + CO}$$

Gốc acetyl vừa sinh ra đã nóng. Photon mang đến 482 kJ/mol, nhiều hơn mức mà lần vỡ thứ nhất cần. Một phần các mảnh nóng vỡ tiếp và cho một gốc methyl thứ hai. Vậy một photon có thể cho một gốc methyl hoặc hai, và 1,42 nằm giữa hai số ấy.

Câu trả lời thứ ba nói về *carbon monoxide*, thứ chỉ sinh ra từ lần vỡ thứ hai. Trong khí loãng, nó vào khoảng 0,45 đến 0,5 cho mỗi photon [@somnitz2005; @somnitz2009]. Câu trả lời thứ tư nói về *các gốc acetyl còn nguyên*. Đây chính là điều mà ba phòng thí nghiệm ở phần mở đầu không thống nhất với nhau.

::: example ex:qyd-books-balance (Sổ sách có khớp không?)
*Câu hỏi.* Mỗi photon làm vỡ một phân tử acetone. Phần $x$ của các gốc acetyl vỡ tiếp. Cứ mỗi photon thì có bao nhiêu mảnh mỗi loại, và các số đo nói gì về $x$?

*Đếm.* Lần vỡ thứ nhất cho một methyl và một acetyl. Lần vỡ thứ hai lấy đi $x$ acetyl, cho $x$ methyl và $x$ carbon monoxide. Vậy cứ mỗi photon có

$$ \ce{CH3}: 1 + x, \qquad \ce{CO}: x, \qquad \ce{CH3CO}: 1 - x . $$

*Đặt các con số vào.* Từ methyl, $x = 1{,}42 - 1 = 0{,}42$. Vậy còn lại $1 - 0{,}42 = 0{,}58$ gốc acetyl nguyên. Từ carbon monoxide, $x$ bằng 0,45 đến 0,5, và 0,5 đến 0,55 còn nguyên.

*Nhìn lại.* Hai cách đếm khác nhau kể một câu chuyện giống nhau, và điều đó làm ta yên lòng. Giá trị 0,37 cho acetyl nguyên sẽ cần $x = 0{,}63$ và 1,63 gốc methyl. Con số ấy nằm ngoài 1,42 ± 0,15 của phòng thí nghiệm này, dù không xa lắm. Hãy nhớ điều đó cho Mục 4.
:::

Vậy một cái bình với một loại ánh sáng có ít nhất bốn hiệu suất: 0,98; 1,42; khoảng 0,45; và con số đang tranh cãi. Cả bốn đều là câu trả lời cho câu "hiệu suất lượng tử của acetone ở 248 nm là bao nhiêu?". Không câu nào sai, và cũng không câu nào là câu trả lời cho đến khi bạn nói rõ hiệu suất *của cái gì*.

## Bốn từ {#sec:qyd-four-words}

::: figure fig:qyd-four-words {fig=p9-05-four-words-of-a-yield width=1}
Những gì đứng trong hàng chữ nhỏ. Một hiệu suất thiếu một trong bốn từ này thì không ai khác dùng được.
:::

A3 đã định nghĩa hiệu suất lượng tử cho sự phát sáng, và ở đó sự kiện là một photon đi ra (@def:glw-quantum-yield). Trong ý ấy không có gì đòi phải có ánh sáng ở lối ra. Ta viết nó cho một sự kiện $x$ bất kì:

$$ \Phi_x = \frac{\text{số sự kiện } x}{\text{số photon bị hấp thụ}} . $$ {#eq:qyd-yield}

Sự kiện có thể là một lần phát sáng, một sự lật spin, một phân tử vỡ, một phân tử sản phẩm, hay một phân tử chất đầu đã mất đi. Trên và dưới vạch là những số cùng loại, số phân tử và số photon. Vậy bạn có thể đếm cả hai bằng mol, và hiệu suất không có đơn vị. (Một tên cũ của một mol photon là "einstein". Bạn sẽ gặp nó trong các bài báo cũ, còn chúng tôi không dùng.)

Mỗi hiệu suất cần có bốn từ đi kèm.

*Sự kiện.* Người ta đã đếm cái gì? Bạn đã thấy vì sao từ này đứng đầu.

*Bước sóng.* Một photon 320 nm mang ít năng lượng hơn một photon 248 nm, và với nó acetone vỡ hiếm hơn nhiều. Mục 4 có các con số. Trong chất lỏng, nhiều phân tử mất phần năng lượng dư nhanh đến nỗi hiệu suất như nhau trên cả một dải, nhưng phải kiểm tra điều này cho từng phân tử.

*Các photon.* Đó là những photon bị hấp thụ, chứ không phải những photon ra khỏi đèn. Hai số ấy khác nhau đúng bằng phần ánh sáng đi qua, và ở một mẫu loãng thì đó là phần lớn ánh sáng.

*Chất chuẩn.* Người ta đã đếm photon bằng cách nào? Phần nhiều là so với một thứ khác. Khi đó tên và hiệu suất của thứ ấy thuộc về kết quả, vì thiếu chúng thì về sau không ai sửa được kết quả.

Có một từ thứ năm, hiển nhiên đến nỗi người ta hay quên: độ không đảm bảo lớn đến đâu?

## Cùng một cái bình, ba phân số {#sec:qyd-three-fractions}

Bây giờ đến từ gây nhiều rắc rối nhất, "bị hấp thụ".

::: figure fig:qyd-three-fractions {fig=p9-05-three-fractions width=1 interactive=three-fractions}
Một cái bình và ba phân số. Bề rộng của mỗi dòng chảy cho biết nó có bao nhiêu photon. Trên trang web, bạn thay đổi mức hấp thụ của dung dịch. Trong số các photon *bị hấp thụ*, phần cho ra sản phẩm không đổi. Trong số các photon *chiếu tới*, phần ấy thay đổi.
:::

::: example ex:qyd-one-flask-three-numbers (Một cái bình, ba con số)
*Câu hỏi.* Một ngọn đèn chiếu 2,0 mmol photon 450 nm vào một dung dịch có độ hấp thụ 0,50. Sau đó có 0,40 mmol sản phẩm, và mỗi mol sản phẩm giữ nhiều hơn chất đầu 120 kJ. Kết quả ấy tốt đến đâu? (Các con số là tự nghĩ ra.)

*Hiệu suất.* Phần $1 - 10^{-0{,}50} = 0{,}684$ của ánh sáng bị hấp thụ. Đó là 1,37 mmol photon. Vậy
$$ \Phi = \frac{\qty{0.40}{}}{\qty{1.37}{}} = \qty{0.29}{} . $$

*Tính trên mỗi photon chiếu tới.* $0{,}40/2{,}0 = 0{,}20$. Con số này cũng đúng, nhưng nó thuộc về cái bình này. Nếu trong bình có nhiều chất gấp đôi thì con số sẽ lớn hơn, còn các phân tử vẫn thế.

*Năng lượng trên năng lượng.* Các photon bị hấp thụ mang đến $1{,}37\ \mathrm{mmol} \times 265{,}8\ \mathrm{kJ/mol} = 364$ J. Sản phẩm giữ lại $0{,}40\ \mathrm{mmol} \times 120\ \mathrm{kJ/mol} = 48$ J trong số đó. Tức là 0,13. Tính trên ánh sáng chiếu tới thì là $48/532 = 0{,}09$.

*Nhìn lại.* Ta có 0,29; 0,20 và 0,13 (hoặc 0,09) cho một cái bình. Cả bốn đều trung thực, và người bán cái bình có thể gọi số nào trong đó là "hiệu suất" cũng được.
:::

Hiệu suất lượng tử cho bạn biết một *phân tử* kích thích làm gì. Các con số kia cho bạn biết một *cái bình* làm gì. Nếu bạn muốn hiểu phân tử, hãy lấy số thứ nhất. Nếu bạn trả tiền điện cho cái đèn, hãy lấy số cuối cùng.

## Hiệu suất lượng tử không phải là hiệu suất năng lượng {#sec:qyd-no-efficiency}

::: figure fig:qyd-no-efficiency {fig=p9-05-yield-is-no-efficiency width=0.9}
Bốn thí nghiệm tự nghĩ ra, thí nghiệm nào cũng có hiệu suất 0,90. Sản phẩm giữ 150 kJ/mol. Phần của các photon lần nào cũng như nhau, còn phần của năng lượng thì không.
:::

Giả sử chín trong mười photon làm đúng điều bạn muốn. Vậy có phải 90 phần trăm năng lượng được giữ lại không?

Cho mỗi mol sự kiện trữ năng lượng $\Delta E$. Với một mol photon, hiệu suất là $\Phi$, nên năng lượng trữ được là $\Phi\,\Delta E$. Còn ánh sáng đã mang đến $N_\mathrm{A}E_\mathrm{ph}$, năng lượng của một mol photon. Hiệu suất năng lượng là số này chia cho số kia:

$$ \text{hiệu suất năng lượng} = \Phi\,\frac{\Delta E}{N_\mathrm{A}E_\mathrm{ph}} . $$ {#eq:qyd-efficiency}

Một photon xanh lam không làm được nhiều hơn một photon đỏ, nếu cả hai chỉ làm cho sự kiện xảy ra. Phần nó mang thừa thì mất dưới dạng nhiệt. Trong @fig:qyd-no-efficiency, hiệu suất là 0,90 ở cả bốn trường hợp. Với ánh sáng 254 nm, sản phẩm giữ 29 phần trăm năng lượng, còn với ánh sáng 600 nm nó giữ 68 phần trăm. Bạn đã biết điều này từ quinine. Sự phát sáng của nó có ít photon hơn *và* photon nhỏ hơn, nên chỉ 42 phần trăm năng lượng trở ra (@sec:glw-yield).

Hiệu suất năng lượng có thể lớn hơn hiệu suất lượng tử không? Chỉ khi $\Delta E$ lớn hơn năng lượng của photon. Một sự kiện cần nhiều hơn số mà photon mang đến thì phải lấy phần còn thiếu từ nhiệt của các hàng xóm, và khi thiếu nhiều thì điều đó hiếm xảy ra. Vì thế gần như lúc nào bạn cũng thấy hiệu suất năng lượng nằm dưới hiệu suất lượng tử.

::: figure fig:qyd-check-missing {fig=p9-05-check-what-is-missing width=1}
Cho @chk:qyd-missing. Cả bốn câu đều là tự nghĩ ra.
:::

::: check chk:qyd-missing
1. Trong mỗi câu của bốn câu ở @fig:qyd-check-missing đều thiếu ít nhất một từ. Từ nào?
2. Trong 100 photon đi vào một cái bình, 40 photon đi xuyên qua. Có 30 phân tử sản phẩm. Hiệu suất là bao nhiêu?
3. Cùng loại ánh sáng này cho 1,6 gốc methyl và 0,4 gốc acetyl cho mỗi photon bị hấp thụ. Bao nhiêu phân tử acetone đã vỡ?
:::
