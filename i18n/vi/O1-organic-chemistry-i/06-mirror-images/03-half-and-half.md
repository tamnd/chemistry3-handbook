---
title: Nửa này nửa kia
source: content/O1-organic-chemistry-i/06-mirror-images/03-half-and-half.md
source_hash: 8d88c1c6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học làm ra 2-bromobutane từ but-1-ene và hydrogen bromide. Sản phẩm có một tâm, nên nó phải có tay. Bà đưa nó vào phân cực kế, và thang chỉ số không. Có phải phép thử ở Mục 6.1 đã hỏng?

## Hai phần bằng nhau {#sec:mir-equal}

Chẳng có gì hỏng cả. Phân tử nào trong ống cũng có tay. Nhưng tay này nhiều bằng tay kia, như trong @fig:mir-equal, và mỗi phân tử quay trái xoá đi việc của một phân tử quay phải.

::: figure fig:mir-equal {fig=o1-06-equal-parts-dark width=1}
Mỗi tay một trăm phân tử, trộn lẫn ngẫu nhiên. Các góc quay sang phải và sang trái cộng lại bằng không.
:::

::: definition def:mir-racemate (Hỗn hợp racemic) {lean="none: một định nghĩa bằng lời"}
**Hỗn hợp racemic** là hỗn hợp có lượng bằng nhau của hai đồng phân đối quang. Nó mang dấu (±), như trong (±)-2-bromobutane, và nó không làm ánh sáng quay.
:::

Cái tên lấy từ một từ Latinh chỉ chùm nho. Lúc đầu người ta đặt nó cho một acid có trong nghề làm rượu vang [@flack2009], và ta sẽ gặp acid ấy ở @sec:mir-pasteur. Nhà hoá học nào làm ra một phân tử có một tâm từ những phân tử không có tay thì được một hỗn hợp racemic. Vì sao phải như vậy là câu hỏi cuối cùng của chương này.

## Số không có hai lí do {#sec:mir-zero}

Vậy số không trên thang không nói "không có tay". @fig:mir-zero có hai lí do mà bạn đoán được, và một lí do thứ ba là lời cảnh báo.

::: figure fig:mir-zero {fig=o1-06-zero-has-two-reasons width=1}
Thang chỉ số không, và những thứ có thể đang ở trong ống. Chỉ riêng thang thì không nói được là thứ nào trong ba thứ.
:::

Dòng thứ ba không hiếm như bạn tưởng. L-Alanine trong nước có độ quay cực riêng chỉ là +2,4. Một dung dịch 0,05 g/mL trong ống 10 cm làm ánh sáng quay 0,12°. Dụng cụ của trường học đọc được đến nửa độ sẽ chỉ số không.

## Phần còn dư {#sec:mir-excess}

Bây giờ đến câu hỏi ở đầu chương. Cứ 100 phân tử thì 90 làm ánh sáng quay sang phải và 10 làm nó quay sang trái. Hỗn hợp làm nó quay bao nhiêu?

Hãy lấy mười phân tử trong số 90 và ghép đôi với 10 phân tử kia. Hai mươi phân tử này cùng nhau chẳng làm được gì. Còn dư lại gì? Tám mươi phân tử quay phải trong mỗi một trăm. Hai mươi phân tử kia chỉ có mặt cho đông, như nước vậy. Thế nên hỗn hợp làm ánh sáng quay 80 vạch, không phải 90. Trong @fig:mir-bars, bạn thấy điều đó như một thanh cắt ra nhiều đoạn.

::: figure fig:mir-bars {fig=o1-06-excess-as-bars width=1}
90 của tay này và 10 của tay kia. Mười và mười xoá nhau, còn dư tám mươi.
:::

::: definition def:mir-enantiomeric-excess (Lượng dư đối quang) {lean="none: một định nghĩa; phép tính với các phần đến ngay sau đó"}
**Lượng dư đối quang** $e$ của một mẫu là phần của đồng phân đối quang này trừ đi phần của đồng phân đối quang kia, tính bằng phần trăm. Ta còn gọi nó là *lượng dư của một tay*.
:::

Một tay tinh khiết có $e = 100\,\%$, hỗn hợp racemic có $e = 0$. Trong nhiều bài báo, bạn gặp nó dưới hai chữ "ee", như trong "95% ee".

Vì các phân tử đã ghép đôi không làm gì, lượng dư cũng là điều mà thang cho bạn biết:
$$ e = \frac{[\alpha]\text{ của mẫu}}{[\alpha]\text{ của tay tinh khiết}} \times 100\,\%. $$ {#eq:mir-excess}
Cả hai con số phải thuộc cùng một dung môi, cùng một nhiệt độ và cùng một màu ánh sáng.

Từ lượng dư, bạn thường muốn quay lại các phần. Trong chai có bao nhiêu của mỗi tay?

::: derivation der:mir-share-from-angle (Từ lượng dư đến hai phần) {lean="none: hai phương trình bậc nhất"}
Gọi $x$ là phần của tay còn dư và $y$ là phần của tay kia, cả hai tính bằng phần trăm. Ta biết hai điều:
$$ x + y = 100, \qquad x - y = e. $$
Cộng lại thì $y$ biến mất: $2x = 100 + e$. Trừ đi thì $x$ biến mất: $2y = 100 - e$. Vậy
$$ x = \frac{100 + e}{2}, \qquad y = \frac{100 - e}{2}. $$ {#eq:mir-share}

*Ba lần kiểm tra.* Với $e = 100$, bạn được 100 và 0, tức là một tay tinh khiết. Với $e = 0$, bạn được 50 và 50, tức là hỗn hợp racemic. Với $e = 80$, bạn được 90 và 10, tức là hỗn hợp ở trên.
:::

Bằng lời thì thế này. Phần của mẫu không nằm trong lượng dư là một hỗn hợp racemic, và nó chia đôi thành hai nửa bằng nhau. Vậy tay còn dư có $e$ và thêm một nửa của phần còn lại.

::: figure fig:mir-angle-share {fig=o1-06-angle-to-share width=1 interactive=angle-to-share}
Phần của tay quay phải theo góc, cả hai so với tay tinh khiết. Góc bằng không nghĩa là một nửa, chứ không phải là chẳng có gì.
:::

::: example ex:mir-excess (Đi và về)
*Đi.* 90 và 10 phần trăm: $e = 90 - 10 = 80\,\%$.

*Về.* Một mẫu có lượng dư 50%. Nó không chứa 50 phần trăm của tay ấy. Nó chứa $(100 + 50)/2 = 75$ phần trăm, và 25 phần trăm của tay kia.
:::

::: example ex:mir-limonene (Một thứ dầu quay hơi ít)
(+)-Limonene, một chất lỏng từ vỏ cam, có độ quay cực riêng +123,8 khi không có dung môi [@pubchem2026]. Một mẫu do chúng tôi nghĩ ra cho +118,0. Nếu trong đó không có gì khác thì có bao nhiêu của tay kia?

*Lượng dư.* $e = 118{,}0/123{,}8 \times 100\,\% = 95{,}3\,\%$.

*Các phần.* $x = (100 + 95{,}3)/2 = 97{,}7$ phần trăm của (+), và $y = 2{,}3$ phần trăm của (−).

*Kiểm tra từ các phần.* 97,7 phần với +123,8 và 2,3 phần với −123,8 cho $0{,}977 \times 123{,}8 - 0{,}023 \times 123{,}8 = 118{,}1$. Đó là góc của mẫu, sai khác chỉ do làm tròn.
:::

Góc hụt đi một chút thì phần của tay kia còn nhỏ hơn nữa. Góc thấp hơn 4,7 phần trăm, mà chỉ có 2,3 phần trăm số phân tử là sai tay. Mỗi phân tử sai tay tính hai lần: bên này thiếu nó, và nó lại làm việc cho bên kia.

## Một bromide của năm 1937 {#sec:mir-bromide}

Năm 1937, ba nhà hoá học ở London là Edward Hughes, Christopher Ingold và Standish Masterman muốn biết nguyên tử carbon bị tấn công từ phía nào khi bromide ra đi. Họ cần 2-bromooctane có càng nhiều một tay càng tốt. Họ làm ra nó từ octan-2-ol, một alcohol, và góc quay cho họ biết việc ấy thành công đến đâu. Họ không có tay tinh khiết. Mẫu tốt nhất làm ánh sáng quay 32,5. Từ nhiều phản ứng, họ tính ra tay tinh khiết sẽ quay bao nhiêu, và dùng số 33,8 [@hughes1937octyl].

::: example ex:mir-bromide-of-1937 (Trong chai có gì)
Một trong các mẫu 2-bromooctane của họ có độ quay cực riêng −24,54. Trong đó có gì?

*Lượng dư.* $e = 24{,}54/33{,}80 \times 100\,\% = 72{,}6\,\%$, và dấu cho biết đó là tay quay trái.

*Các phần.* $x = (100 + 72{,}6)/2 = 86{,}3$ phần trăm (−)-2-bromooctane, và $y = 13{,}7$ phần trăm (+)-2-bromooctane.

*Vì sao điều này quan trọng.* Nếu từ bromide này ta làm ra một chất khác, và sản phẩm cũng là hỗn hợp, thì một phần của hỗn hợp đã có sẵn từ trước phản ứng. Không biết lượng dư lúc đầu thì lượng dư lúc cuối chẳng có nghĩa gì.
:::

Bài thực hành với số liệu của chương này có thêm nhiều con số của bài báo ấy (@lab:mir-angles-of-1937). Hãy giữ bảng của bạn. Ở Chương 8, nó sẽ cho biết bao nhiêu phần của một sản phẩm đã lộn ngược.

Lượng dư tính theo cách này chắc chắn đến đâu? Nó chỉ tốt bằng con số của tay tinh khiết. Nếu con số thật là 35 chứ không phải 33,8 thì lượng dư của mẫu là 70%, không phải 73%. Ngày nay có những dụng cụ khác đếm thẳng hai tay. Chúng cho hỗn hợp chảy qua một bề mặt mà bản thân nó có tay, và đồng phân đối quang này ra trước đồng phân kia. Ở Mục 6.5, bạn sẽ thấy vì sao cách ấy làm được.

::: figure fig:mir-check-share {fig=o1-06-check-from-angle-to-share width=1}
Ba mẫu của cùng một chất trên cùng một thang, cho câu tự kiểm tra. Hai tay tinh khiết đứng ở hai đầu.
:::

::: check chk:mir-share
1. Hãy đọc ba góc trong @fig:mir-check-share. Với mỗi góc, cho biết lượng dư và cả hai phần.
2. Một mẫu có 60 phần trăm (+) và 40 phần trăm (−). Tay (+) tinh khiết có độ quay cực riêng +25. Mẫu này cho bao nhiêu?
3. "Mẫu có lượng dư 98%, vậy 2 phần trăm của nó là sai tay." Câu này sai ở đâu?
:::
