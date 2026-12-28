---
title: Phần ánh sáng bị mất
source: content/P9-photochemistry/05-counting-the-photons/05-the-light-that-is-lost.md
source_hash: a336c1ef
translator: agent:vi-2026-12
reviewed_by: ""
---

"Bị hấp thụ" là mấy chữ ngắn có một tờ hoá đơn dài. Bây giờ bạn đã biết ngọn đèn. Các photon của nó đi đâu trước khi một phân tử nhận được một photon?

::: figure fig:qyd-where-lost {fig=p9-05-where-light-gets-lost width=1}
Một cuvette nhìn từ bên cạnh, với ánh sáng đến từ bên trái. Một phần ánh sáng bị các mặt hắt lại, một phần đi xuyên qua, và một phần bị một thứ mà bạn không muốn nhận mất. Phần còn lại mới thuộc về dưới vạch.
:::

## Các mặt {#sec:qyd-faces}

Ban đêm nhìn vào cửa sổ, bạn thấy chính mình. Một tấm kính hắt lại vài phần trăm ánh sáng, và một cuvette đựng dung dịch cũng vậy. Với ánh sáng rọi thẳng vào một mặt trong suốt, chỉ cần hai chiết suất là tính được phần ấy:

$$ R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2 . $$

Ở 254 nm, bước từ không khí vào thạch anh hắt lại 4,2 phần trăm. Bước từ thạch anh vào nước chỉ hắt lại 0,25 phần trăm, vì hai thứ này giống nhau hơn. Gộp lại là 4,45 phần trăm. J. R. Bolton và các đồng nghiệp cũng đo cuvette của họ và tìm được gần đúng con số ấy [@bolton2011].

Vậy nếu bạn biết ngọn đèn chiếu tới bao nhiêu mà quên mặt trước, hiệu suất của bạn nhỏ hơn thực tế 4,5 phần trăm. Có đáng để nghĩ không? Bước từ 1,25 đến 1,39 là 11 phần trăm, và gần một nửa của một bước như thế là nhiều. Nhưng đây là mặt tốt của @eq:qyd-relative. Nếu chất chuẩn và chất chưa biết đứng trong cùng một cuvette, cả hai cùng mất 4,45 phần trăm, và nó biến khỏi kết quả.

## Sản phẩm chắn đường {#sec:qyd-product-in-the-way}

Sự mất tiếp theo thì lén lút, vì nó lớn lên trong lúc bạn chờ.

Lúc đầu chỉ có chất của bạn nhận ánh sáng. Sau một lúc, trong bình có sản phẩm. Nếu sản phẩm nhận ánh sáng cùng màu thì sao? Khi ấy một số photon đi vào một phân tử không làm gì với chúng. Ngày càng ít photon đến được chất mà bạn muốn nghiên cứu.

::: figure fig:qyd-product-in-the-way {fig=p9-05-product-takes-the-light width=0.95}
Một mô hình. Cái bình nhận toàn bộ ánh sáng, hiệu suất đúng là 0,50, và sản phẩm nhận ánh sáng mạnh gấp đôi chất đầu. Trục ngang: phần của chất đã phản ứng. Trục đứng: hiệu suất mà bạn sẽ báo cáo, tức sản phẩm chia cho mọi photon bị hấp thụ.
:::

::: example ex:qyd-product-in-the-way (Còn lại phần nào?)
*Câu hỏi.* Trong mô hình của @fig:qyd-product-in-the-way, ba phần mười của chất đã phản ứng. Phần nào của các photon vẫn đi vào chất ấy?

*Tính.* Hai loại phân tử tranh nhau ánh sáng, và mỗi loại được tính bằng lượng của nó nhân với độ mạnh của nó. Chất đầu có 0,7 với độ mạnh 1. Sản phẩm có 0,3 với độ mạnh 2. Vậy chất đầu nhận
$$ \frac{\qty{0.7}{}}{\qty{0.7}{} + \qty{0.6}{}} = \qty{0.54}{} $$
số photon, và sản phẩm lấy phần còn lại.

*Người đọc bài báo của bạn thấy gì.* Nếu bạn dừng ở một phần mười, bạn sẽ báo cáo 0,45. Ở ba phần mười bạn báo cáo 0,36, và ở năm phần mười là 0,28. Phân tử thì vẫn có 0,50.

*Nhìn lại.* Con số của bạn giảm theo thời gian, dù không phân tử nào đổi thói quen. Đó là dấu hiệu cần tìm. Hãy đo ở nhiều thời điểm, và kéo hiệu suất lùi về lúc đầu.
:::

Chuyện này xảy ra cả với những người giỏi nhất. Trong bài báo năm 2011, người ta thử một chất đếm thứ hai, có iodide. Sản phẩm của nó nhận ánh sáng cùng màu. Các tác giả thấy hiệu suất giảm khi tia laser mạnh hơn. Khi ấy có nhiều sản phẩm ở ngay mặt trước, và họ nêu điều này là lí do có khả năng nhất [@bolton2011].

Cách chữa là dừng sớm. Vì thế các nhà quang hoá học thích tắt đèn khi mới có vài phần trăm phản ứng, và vì thế họ cần những máy tốt đến vậy để tìm ra một chút sản phẩm.

## Một quả cầu bắt được tất cả {#sec:qyd-ball}

Có nhất thiết phải có một chất chuẩn không? Với sự phát sáng thì có một cách khác. Người ta đặt mẫu vào một quả cầu rỗng, bên trong màu trắng. Mọi ánh sáng, dù đến từ đâu, bị hắt qua hắt lại cho đến khi nó ra được một cái lỗ nhỏ để tới đầu dò. Trước hết quả cầu để trống, sau đó mẫu ở bên trong. Bây giờ một phần ánh sáng của đèn bị thiếu, và có một ít ánh sáng mới do mẫu phát ra. Lấy số này chia cho số kia thì được hiệu suất, và ta không phải tin ai cả.

Không phải tin ai? Đầu dò phải coi ánh sáng xanh lam và ánh sáng đỏ như nhau, và quả cầu cũng phải thế. Đó lại là một chuẩn, chỉ có điều nó được giấu kĩ hơn. Năm 2024, ba phòng thí nghiệm đo cùng những mẫu ấy bằng cách này. Với chất lỏng, các con số của họ khớp nhau. Với những miếng gốm đục, việc chọn phép đo "để trống" nào gây ra độ không đảm bảo hơn 20 phần trăm [@fiedler2024].

::: figure fig:qyd-check-correct {fig=p9-05-check-correct-for-light width=1}
Cho @chk:qyd-correct. Một cuvette với các con số tự nghĩ ra. Phần ánh sáng bị mặt sau hắt lại ít đến nỗi bạn có thể bỏ qua.
:::

::: check chk:qyd-correct
1. Trong @fig:qyd-check-correct có 5,00 µmol photon đến mặt trước. Hãy đi cùng chúng qua cuvette và tìm xem bao nhiêu bị hấp thụ. Hiệu suất là bao nhiêu?
2. Trong hai hiệu chỉnh, cái nào sẽ biến mất khi so với một chất chuẩn trong cùng một cuvette, và cái nào thì không?
3. Một sinh viên tìm được các hiệu suất 0,42; 0,38 và 0,33 sau một, hai và bốn phút. Bạn nghi điều gì, và bạn sẽ báo cáo số nào?
:::
