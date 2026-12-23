---
title: Hai nghìn đồng xu trong bảng tính của bạn
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/09-two-thousand-coins.md
source_hash: 9572d1ef
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính và một danh sách 2000 khối lượng trên mạng. Chưa có người nào làm thử trang này. Chúng tôi tính các con số ở mục "So sánh" bằng một chương trình.

## Câu hỏi

Ở @sec:sca-eight-packages, chúng tôi nói với bạn rằng tám gói đồng xu không đồng ý với nhau. Đừng tin lời chúng tôi. Bạn có tìm thấy điều đó trong danh sách không, và có tìm ra điều gì mà chúng tôi chưa nói không? Đây là một điều nên tìm: khối lượng thay đổi từ từ suốt danh sách, hay nhảy từ gói này sang gói khác?

::: lab lab:sca-euro (Hai nghìn đồng xu) {kind=data data=euro-coins-2006}

**Lấy danh sách.** Các tác giả đã đưa nó lên mạng, ai cũng tải về được, không mất tiền [@shkedy2006]. Nó không có giấy phép cho chúng tôi in lại, nên bạn tự lấy:

- phần mô tả: <https://jse.amstat.org/v14n2/datasets.aerts.html>
- danh sách: <https://jse.amstat.org/datasets/euroweight.dat.txt>

Mỗi dòng có ba cột: số thứ tự của đồng xu, khối lượng tính bằng gam, và số thứ tự của gói. Chép tất cả vào bảng tính. Nếu máy của bạn viết số thập phân bằng dấu phẩy, hãy đổi các dấu chấm thành dấu phẩy trước.

Vào ngày bạn đọc trang này, địa chỉ ấy không còn mở được? Vậy hãy dùng bảng của chúng tôi, `data/F3/euro-coins-2006/extract/parts.csv`. Bảng có trung bình và $s$ của từng 25 đồng xu đứng liền nhau trong danh sách, và như thế là đủ cho các bước 3, 4 và 5.

**Phần việc của bạn.**

1. **Danh sách có đủ không?** Đếm số dòng, và đếm số đồng xu trong mỗi gói. Tìm khối lượng nhỏ nhất và lớn nhất.
2. **Đám đông.** Tính trung bình và $s$ của cả 2000 đồng xu. Vẽ biểu đồ tần số với ngăn rộng 0,02 g. Bao nhiêu phần số đồng xu nằm trong một $s$ quanh trung bình, và bao nhiêu phần trong hai $s$? So với hình chuông.
3. **Các gói.** Tính trung bình của mỗi gói và độ lệch chuẩn của tám trung bình. $s/\sqrt{250}$ nói trước bao nhiêu?
4. **Hàng xóm.** Cắt mỗi gói thành mười phần, mỗi phần 25 đồng xu, theo thứ tự của danh sách. Trong mỗi gói, tính độ lệch chuẩn của mười trung bình. Lấy trung bình của tám bình phương rồi rút căn. Nếu bên trong các gói chỉ có tình cờ thì phải ra bao nhiêu?
5. **Hai nửa.** Cắt mỗi gói thành 125 đồng xu đầu và 125 đồng xu cuối, rồi tính 16 trung bình. Gọi $d$ là hiệu giữa hai nửa của một gói. Nếu bên trong các gói không có gì ngoài tình cờ, thì hai vế này gần nhau:
$$ \sqrt{\frac{\sum d^2}{16}} \approx \frac{s}{\sqrt{125}}. $$ {#eq:sca-halves}
Mỗi $d$ mang độ phân tán của hai trung bình, nên bình phương của nó tính gấp đôi, và có tám hiệu như thế. Con số 16 từ đó mà ra. Trước hết hãy viết ra bạn chờ đợi điều gì nếu cân trôi từ từ suốt danh sách, và chờ đợi điều gì nếu chính các gói khác nhau.
6. **Hai đồng xu lạ.** Có hai khối lượng nằm cách trung bình hơn sáu $s$. Bỏ chúng ra và làm lại bước 3. Chúng có giải thích được các gói không?
7. **Xáo.** Điền các số ngẫu nhiên vào một cột mới và sắp xếp cả danh sách theo cột ấy. Bây giờ lại cắt nó thành tám nhóm 250 đồng. Tám trung bình phân tán bao nhiêu? Làm năm lần.

@fig:sca-lab-four-cuts cho thấy các nhát cắt của bước 3, 4, 5 và 7 nằm ở đâu.

::: figure fig:sca-lab-four-cuts {fig=f3-03-lab-four-cuts width=1}
Một danh sách và bốn cách cắt nó. Mỗi sắc độ là một gói. Các con số bên trái cho biết có bao nhiêu mảnh, và mỗi mảnh có bao nhiêu đồng xu. Thứ tự xáo trộn của bước 7 chỉ là một ví dụ.
:::

:::

## So sánh

Hãy tự làm phần của mình trước.

- **Đám đông.** Trung bình là 7,5212 g và $s$ là 0,0344 g. Các khối lượng đi từ 7,201 đến 7,752 g. Trong một $s$ có 68,8 phần trăm số đồng xu, và trong hai $s$ có 97,0 phần trăm. Hình chuông có 68,3 và 95,4. Nếu bạn nhìn tất cả đồng xu cùng một lúc thì không thấy gì sai.
- **Các gói.** Độ lệch chuẩn của tám trung bình là 0,0076 g, còn định luật nói trước 0,0022 g.

| Gói | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Trung bình, g | 7,5197 | 7,5232 | 7,5095 | 7,5311 | 7,5314 | 7,5152 | 7,5230 | 7,5167 |
| $s$, g | 0,0344 | 0,0355 | 0,0370 | 0,0294 | 0,0296 | 0,0334 | 0,0330 | 0,0364 |

- **Hàng xóm.** Bên trong một gói, trung bình của 25 đồng xu phân tán 0,0109 g, còn $s/5$ là 0,0069 g. Điều này làm chúng tôi ngạc nhiên (@fig:sca-lab-tens). Trong một nghìn danh sách mà chúng tôi xáo bên trong từng gói, không có giá trị nào lớn như vậy. Vậy hàng xóm có chung một điều gì đó, ngay bên trong một gói. Có chung bao nhiêu thì ít chắc hơn, vì nó tuỳ vào chỗ cắt. Hãy bắt đầu các phần muộn hơn mười đồng xu, mỗi gói chín phần, thì độ phân tán chỉ còn 0,0079 g. Chúng tôi đã thử 24 cách cắt khác. Trung bình các kết quả của chúng là 0,0086 g, tức 1,3 lần định luật, và cách cắt đầu tiên của chúng tôi cho nhiều hơn bất cứ cách nào trong số đó. Trong hai nghìn danh sách đã xáo, trung bình này không lần nào vượt quá 0,0083 g.
- **Hai nửa.** Vế trái của @eq:sca-halves cho 0,0030 g, vế phải cho 0,0031 g. Hai nửa của một gói đứng cùng nhau, còn các gói thì không (@fig:sca-lab-halves). Hai nửa của gói 3 cách nhau xa hơn các gói khác, 0,011 g. Đó là 2,5 lần độ phân tán của một hiệu như thế, và với tám gói thì tình cờ làm được điều này khoảng mười lần một lần.
- **Hai đồng xu lạ.** Đó là đồng số 516 với 7,201 g, trong gói 3, và đồng số 1775 với 7,752 g, trong gói 8. Không có chúng thì $s$ giảm xuống 0,0332 g, và tám trung bình vẫn phân tán 0,0074 g. Chúng không giải thích gì cả.
- **Xáo.** Chúng tôi làm việc này một nghìn lần. Khi ấy tám trung bình phân tán trung bình 0,0021 g, và giá trị lớn nhất trong một nghìn lần là 0,0042 g. Con số 0,0076 g của thứ tự thật không bao giờ đến.

::: figure fig:sca-lab-tens {fig=f3-03-lab-tens width=1}
Cả danh sách từ trái sang phải. Mỗi chấm là trung bình của 25 đồng xu. Các đường nằm ngang là trung bình của từng gói, và các dải vươn $s/5$ về mỗi phía. Đáng ra khoảng hai phần ba số chấm phải nằm trong dải, nhưng chỉ có 38 trong 80 chấm. Số liệu: các tổng chúng tôi lấy từ danh sách của [@shkedy2006].
:::

::: figure fig:sca-lab-halves {fig=f3-03-lab-halves width=0.85}
Mỗi gói cắt thành hai nửa 125 đồng xu. Mỗi thanh vươn $s/\sqrt{125}$ về mỗi phía. Nếu cân trôi từ từ thì hai nửa của một gói cũng phải tách nhau ra. Số liệu: các tổng chúng tôi lấy từ danh sách của [@shkedy2006].
:::

**Bạn kết luận được gì?** Hai người phụ việc cần 7 giờ 22 phút cho 2000 đồng xu. Đó là 13 giây cho một đồng, 6 phút cho 25 đồng và gần một giờ cho một gói. Vậy danh sách kể hai câu chuyện. Một cái đẩy nhảy ở chỗ gói này hết và gói kia bắt đầu, và nó ở lại suốt cả gói. Một sự trôi từ từ trong ngày thì không khớp, vì nó không thể biết một gói hết ở đâu.

Câu chuyện kia là hàng xóm có chung một điều gì đó. Nếu cứ 25 đồng xu lại có một cái đẩy riêng, thì hai nửa cũng phải để lộ nó, với $0{,}0109/\sqrt{5} = 0{,}0049$ g thay cho 0,0030 g. Chúng để lộ ít hơn thế. Chúng tôi đã xếp mười phần của mỗi gói theo thứ tự ngẫu nhiên hai mươi nghìn lần, và trong 8 trên 100 trường hợp, hai nửa cũng lặng như ở đây. Vậy đây có thể là tình cờ, và danh sách không nói.

Chúng tôi không biết nguyên nhân của cả hai chuyện. Những đồng xu nằm cạnh nhau trong một gói có thể đã được dập nối tiếp nhau. Cân hiện 0,000 g trước mỗi đồng xu, nên số không của nó đúng, nhưng số đọc ở 7,5 g vẫn có thể dời. Hai câu trong bài báo nói rằng khó có thể là do cân: người ta đã hiệu chuẩn cân lúc bắt đầu, và giữ nhiệt độ phòng không đổi. Bài báo cũng nói rằng mỗi khối lượng đã được gõ vào danh sách ngay khi đọc, và toàn bộ phép thử về hàng xóm dựa vào điều đó. Nguyên nhân không có trong bài báo, và danh sách không cho bạn biết được. Ai cân 2000 đồng xu tiếp theo thì nên trộn chúng trước.

Bạn vừa dùng một phép so sánh mà các nhà hoá học làm hằng tuần: độ phân tán bên trong các nhóm so với độ phân tán giữa các nhóm. Chương 11 biến nó thành một phương pháp.

## Thay đổi một điều

- Dời nhát cắt. Bỏ 5, 10 hoặc 20 đồng xu đầu của mỗi gói, rồi cắt phần còn lại thành chín phần 25 đồng. Con số 1,6 còn lại bao nhiêu?
- Cắt các gói thành những phần 5, 10 và 50 đồng xu. Với cỡ nào thì độ phân tán vượt định luật xa nhất?
- Lấy từ mỗi gói một đồng xu, tám đồng cả thảy, và tính trung bình của chúng. Làm thế với đồng thứ nhất, thứ hai, thứ ba của mỗi gói, và cứ tiếp tục. 250 trung bình này phân tán thế nào, và định luật nói gì?
- Cân 20 đồng xu cùng loại từ ví của bạn trên cái cân có bước số 0,01 g. $s$ của chúng có lớn hơn 0,034 g không? Đồng xu của bạn đã trải qua điều gì mà những đồng xu kia chưa trải qua? Không bao giờ cho đồng xu vào miệng, và để chúng xa trẻ nhỏ, vì trẻ có thể bị nghẹn. Rửa tay sau khi làm.
