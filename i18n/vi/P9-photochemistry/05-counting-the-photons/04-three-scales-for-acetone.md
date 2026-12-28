---
title: Ba thang đo cho acetone
source: content/P9-photochemistry/05-counting-the-photons/04-three-scales-for-acetone.md
source_hash: 6bbc665e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại với ba bàn thí nghiệm. Chúng ta có những con số đằng sau chúng, vì Michael Link và các đồng nghiệp đã đặt chúng vào một kho dữ liệu mở [@link2025]. Vậy lần này ta không phải tin ai cả. Ta tính được.

## Người ta đã đo gì {#sec:qyd-what-was-measured}

M. A. Blitz, D. E. Heard và M. J. Pilling chiếu ánh sáng nhiều màu vào hơi acetone có lẫn helium. Họ muốn biết mỗi photon cho bao nhiêu gốc acetyl, và họ biến mỗi gốc thành một thứ phát sáng trong một chùm laser. Sự phát sáng mạnh hơn nghĩa là có nhiều gốc hơn.

Nhưng "nhiều hơn" là bao nhiêu? Họ so màu nào cũng với cùng một màu. Phép đo ở 248 nm là chuẩn [@blitz2006]. Vậy trong tệp không có các hiệu suất. Trong đó có số *lần* mà ánh sáng 248 nm tốt hơn ánh sáng của một màu khác.

Helium làm hỏng phản ứng. Một phân tử kích thích va vào một nguyên tử helium có thể mất năng lượng trước khi kịp vỡ. Càng nhiều helium thì hiệu suất càng nhỏ. Điều ta muốn là hiệu suất của một phân tử không bị ai quấy rầy. Vì thế ta đặt một đường thẳng qua các điểm của mỗi màu và kéo nó lùi về chỗ không có helium nào cả. (Chương 6 nói về những đường như vậy.)

Ở đây đường thẳng là một dụng cụ thô. Blitz và các đồng nghiệp thấy các điểm cong đi với ánh sáng trên 300 nm, và mọi màu của chúng ta đều nằm ở đó. Họ coi chỗ cong ấy là dấu hiệu cho thấy acetone có thể vỡ từ hai trạng thái kích thích [@blitz2006]. Hãy nhớ điều này khi xem bảng bên dưới.

::: figure fig:qyd-against-colour {fig=p9-05-acetone-against-colour width=1}
Acetone ở 295 K, kéo lùi về chỗ không có helium. Hiệu suất ở 248 nm được đặt bằng 1. Mỗi chấm là phép khớp của chính chúng tôi, một đường thẳng qua các điểm của một màu, và độ không đảm bảo của phép khớp nhỏ hơn cái chấm [@link2025]. Theo các đường này, một photon 302 nm tốt gấp khoảng mười lần một photon 320 nm.
:::

Hãy nhìn thang của @fig:qyd-against-colour. Ở 302 nm, hiệu suất gấp 2,89 lần hiệu suất ở 248 nm. Đây không phải là mâu thuẫn. Ở 248 nm, một photon mang đến nhiều năng lượng đến nỗi nhiều gốc acetyl lại vỡ tiếp. Ở 302 nm, nó mang ít hơn 86 kJ/mol, và gần như mọi gốc acetyl còn nguyên. Vì vậy bạn đếm được nhiều gốc hơn.

Và hãy nhìn hình dạng. Từ 302 đến 327,5 nm, năng lượng của photon giảm 8 phần trăm, còn hiệu suất giảm xuống một phần hai mươi.

## Tệp mở chưa hẳn là tệp sạch {#sec:qyd-open-file}

Chúng tôi lấy các con số như chúng có trong kho, và có hai chỗ làm chúng tôi dừng lại.

::: figure fig:qyd-row-in-error {fig=p9-05-a-row-in-error width=1}
Sáu hàng từ tệp, cho 310,5 nm. Một hàng trong đó không thể đúng. Bạn thấy ngay mà không cần biết chút hoá học nào.
:::

Trong hàng có 1,0 × 10¹⁷ nguyên tử helium trong một xentimét khối là giá trị 7571, và độ không đảm bảo của nó được ghi là 0,049. Hai hàng xóm của nó là 0,664 và 0,837. Trên đời không có đường thẳng nào đi qua ba số này. Một trang khác của chính kho ấy có 7,571 ở chỗ này, và 0,7571 thì hợp với hai hàng xóm. Vậy rất có thể dấu thập phân đã trượt đi, hai lần, theo hai kiểu khác nhau.

Ta có được phép viết 0,7571 không? Không. Đó là một phỏng đoán hay, và nó vẫn là phỏng đoán. Chúng tôi bỏ hàng ấy ra và nói rõ điều đó ở đây.

Điều bất ngờ thứ hai kín đáo hơn. Cả dãy số cho 302 nm có trong trang *hai lần*, giống nhau từng số một. Một chương trình đọc mọi hàng sẽ không kêu ca gì. Nó sẽ lấy 26 điểm thay cho 13, và sẽ bảo bạn rằng độ không đảm bảo của đường thẳng nhỏ hơn thực tế, theo hệ số $\sqrt{2}$. Chúng tôi chỉ dùng mỗi điểm một lần.

Bài học này không trách ai. Những người công bố tệp của mình đã giúp ích cho khoa học. Trong một tệp đóng cũng có những chuyện như thế, và không ai nhìn thấy.

## Hình dạng và độ cao {#sec:qyd-shape-and-height}

Để biến "2,89 lần" thành một hiệu suất, ta cần hiệu suất ở 248 nm. Và bây giờ ba bàn thí nghiệm bước vào, vì đây chính là con số mà họ không thống nhất. Kho dữ liệu có 0,37 từ chính Blitz và các đồng nghiệp, 0,45 từ nhóm của M. Somnitz và 0,535 từ nhóm của B. Rajakumar [@link2025; @blitz2006; @somnitz2005; @rajakumar2008].

::: figure fig:qyd-same-shape {fig=p9-05-same-shape-other-height width=1 interactive=same-shape-other-height}
Cùng những điểm ấy trên ba thang đo. Trên trục, những bước bằng nhau là những hệ số bằng nhau, nên một thang đo khác dời cả đường cong lên hay xuống. Trên trang web, bạn dời thang đo. Hình dạng giữ nguyên, và vạch ở 1 là nơi một bước đầu tiên phải dừng.
:::

| Bước sóng, nm | so với 248 nm | thang 0,37 | thang 0,45 | thang 0,535 |
| ---: | ---: | ---: | ---: | ---: |
| 302 | 2,89 ± 0,06 | 1,07 | 1,30 | 1,55 |
| 305,5 | 2,37 ± 0,03 | 0,88 | 1,07 | 1,27 |
| 308 | 1,77 ± 0,03 | 0,66 | 0,80 | 0,95 |
| 310,5 | 1,23 ± 0,03 | 0,46 | 0,56 | 0,66 |
| 312,5 | 0,75 ± 0,02 | 0,28 | 0,34 | 0,40 |
| 315 | 0,69 ± 0,01 | 0,25 | 0,31 | 0,37 |
| 317,5 | 0,489 ± 0,007 | 0,18 | 0,22 | 0,26 |
| 320 | 0,299 ± 0,004 | 0,11 | 0,13 | 0,16 |
| 322,5 | 0,255 ± 0,006 | 0,094 | 0,115 | 0,137 |
| 325 | 0,211 ± 0,005 | 0,078 | 0,095 | 0,113 |
| 327,5 | 0,133 ± 0,006 | 0,049 | 0,060 | 0,071 |

Table: Hiệu suất của các gốc acetyl còn nguyên ở 295 K khi không có helium, trên ba thang đo. Các độ không đảm bảo chỉ là của các đường thẳng của chúng tôi, và độ không đảm bảo thật thì lớn hơn, vì các điểm cong đi. Nếu chỉ tính những điểm có ít helium, dưới 4 × 10¹⁷ nguyên tử trong một xentimét khối, thì giá trị cho 302 nm chỉ thay đổi trong vòng 3 phần trăm. Các giá trị từ 308 đến 325 nm tăng 20 đến 50 phần trăm.

Bạn bảo vệ được những câu nào, dù thang đo là bao nhiêu? "Ánh sáng 302 nm tốt gấp khoảng mười lần ánh sáng 320 nm." Đây là một *tỉ số*, và thang đo biến mất: $2{,}89/0{,}299 = 9{,}7$. (Nếu chỉ lấy những điểm có ít helium thì sẽ vào khoảng 7. Đó là độ không đảm bảo của hình dạng, và không thang đo nào chữa được.) Những câu nào treo trên thang đo? "Mỗi photon 302 nm làm vỡ một phân tử." Trên một thang đo thì có thể như vậy, còn trên các thang kia câu này là vô nghĩa, như bạn sẽ thấy ngay.

Vậy một đường cong đo được có một hình dạng và một độ cao, và chúng đến từ những thí nghiệm khác nhau. Những người đã đo hình dạng không có lỗi về độ cao.

## Nhiều hơn một {#sec:qyd-above-one}

::: figure fig:qyd-above-one {fig=p9-05-above-one width=0.9}
Hiệu suất ở 302 nm trên ba thang đo, với độ không đảm bảo của đường thẳng của chúng tôi. Một photon cho nhiều nhất một gốc acetyl, nên không điểm nào được nằm trên đường nét đứt. Dấu ở bên trái cho biết giá trị chuẩn lớn nhất được phép.
:::

::: example ex:qyd-acetone-scale (Một hiệu suất không thể có)
*Câu hỏi.* Trên thang 0,37, hiệu suất của acetyl ở 302 nm là 1,07. Đây là một sai lệch nhỏ hay một vấn đề thật sự?

*Điều gì được phép.* Trong bước đầu tiên, một phân tử kích thích vỡ một lần và cho một gốc acetyl. Với gốc methyl thì 1,42 không sao, vì lần vỡ thứ hai cho thêm một gốc nữa. Với acetyl thì không có nguồn thứ hai. Vậy $\Phi \le 1$.

*Xoay ngược lại.* Ta có $\Phi(302) = 2{,}89 \times \Phi(248)$. Nếu vế trái nhiều nhất bằng 1 thì
$$ \Phi(248) \le \frac{1}{\qty{2.89}{}} = \qty{0.35}{} . $$
Cả ba giá trị đã công bố đều lớn hơn số này: 0,37 lớn hơn một chút, 0,45 hơn một phần ba, 0,535 hơn một nửa.

*Tìm một lối ra.* Có ba thứ có thể sai.

1. *Đường thẳng.* Chúng tôi đã kéo nó lùi về một nơi chưa ai đo. Điểm có ít helium nhất cho 1,02 thay vì 1,07. Thanh sai số của điểm này xuống đến dưới 1. Với 0,37 thì có thể toàn bộ câu chuyện chỉ là thế.
2. *Thang đo.* Khi ấy 0,45 và 0,535 quá lớn.
3. *Thứ đã được đếm.* Nếu ở một trong hai màu người ta đã đếm một thứ khác với acetyl nguyên, thì 2,89 không phải là tỉ số của hai hiệu suất acetyl.

*Nhìn lại.* Với các thang 0,45 và 0,535 thì lối thứ nhất không giúp được, vì ngay điểm thấp nhất cũng đã ở 1,24 và 1,47.
:::

Vậy 0,37 là người thắng cuộc? Nói thế thì dễ. Nhưng hãy trở lại ví dụ ở Mục 1. Một phòng thí nghiệm đếm methyl tìm được $x = 0{,}42$, vậy ở 248 nm có 0,58 gốc acetyl nguyên. Hai bài báo đếm carbon monoxide để lại 0,5 đến 0,55 trong khí loãng, và cho bài thứ nhất thì kho dữ liệu ghi 0,45 [@link2025]. Những người này chẳng hề nhìn vào 302 nm. Với họ thì 0,37 là thấp, dù số đếm methyl có độ không đảm bảo rộng.

Vậy một loại thí nghiệm đòi giá trị chuẩn nhiều nhất là 0,35, còn một loại khác đòi từ 0,45 đến 0,58. Cả hai không thể cùng đúng như chúng đang có, và không phép tính nào trong cuốn sách này cho bạn biết bên nào đúng. Ở đâu đó có một sai sót mà chưa ai tìm ra. Khi ấy điều giúp được là một phép đo hoàn toàn không dùng đến 248 nm. Có một phép đo như thế. Năm 2013, V. Khamaganov và J. Crowley đo ở 300 và 308 nm, và dùng chlorine làm chất đếm photon. Các hiệu suất của họ khớp với công thức mà Blitz và các đồng nghiệp đã lập cho kết quả của mình [@khamaganov2013]. Điều này ủng hộ *độ cao* của đường cong Blitz ở gần 300 nm. Về 248 nm thì nó không nói gì.

Có ai cần biết chuyện này không? Acetone trôi trong không khí, ở trên cao, và ánh nắng làm nó vỡ ở đó. Các mảnh góp phần làm ra những gốc tự do dọn sạch không khí. Khi các hiệu suất được đo lại năm 2004, thời gian mà acetone tồn tại trên ấy trước khi ánh sáng làm vỡ nó đã dài ra 2,5 đến 10 lần trong các mô hình [@blitz2004]. Những người làm kho dữ liệu kết thúc bằng một mong muốn. Cần thêm những phép đo trực tiếp [@link2025].

::: figure fig:qyd-check-shape {fig=p9-05-check-shape-or-height width=0.95}
Cho @chk:qyd-shape. Cùng những hiệu suất ấy trên ba thang đo, từ 305,5 đến 320 nm.
:::

::: check chk:qyd-shape
1. Trong các câu sau, những câu nào đúng trên mọi thang đo ở @fig:qyd-check-shape? (a) "Ánh sáng 305,5 nm tốt gấp khoảng hai lần ánh sáng 310,5 nm." (b) "Ở 308 nm, hơn bảy trong mười photon cho một gốc acetyl." (c) "Từ 305,5 đến 320 nm, hiệu suất giảm xuống còn khoảng một phần tám."
2. Một phòng thí nghiệm thứ năm tìm được 0,30 ở 248 nm. Khi ấy hiệu suất ở 302 nm là bao nhiêu? Điều này có chứng tỏ rằng 0,30 là đúng không?
3. Bạn vẽ một đường thẳng qua 13 điểm. Rồi bạn phát hiện ra mỗi điểm có trong tệp hai lần. Cái gì thay đổi, đường thẳng hay độ không đảm bảo của nó?
:::
