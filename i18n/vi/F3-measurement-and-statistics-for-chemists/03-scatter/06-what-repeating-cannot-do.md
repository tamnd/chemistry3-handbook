---
title: Điều mà đo lặp lại không làm được
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/06-what-repeating-cannot-do.md
source_hash: 53465633
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhóm nhà thống kê ở Bỉ muốn có số liệu thật cho trường học. Họ mượn 2000 đồng xu mới loại một euro, và hai người phụ việc cân từng đồng, đến một phần nghìn gam [@shkedy2006]. Tập P1 đã dùng những đồng xu này trong Chương 2 để đếm bằng cách cân.

Khi dập một đồng xu có nhiều nguyên nhân nhỏ cùng tác động, nên các nhà thống kê chờ đợi một hình chuông. Các phép thử của họ nói không phải. Vì vậy họ hỏi hai người phụ việc xem đồng xu đã đến như thế nào, và câu trả lời làm họ ngạc nhiên. Ngân hàng quốc gia đã giao tám gói, mỗi gói 250 đồng, và hai người phụ việc đã cân hết gói này đến gói khác. Danh sách ghi các đồng xu theo thứ tự ấy, và cho đến lúc đó các nhà thống kê không biết.

## Tám gói không đồng ý với nhau {#sec:sca-eight-packages}

Cả 2000 đồng xu cùng nhau có trung bình 7,5212 g và độ lệch chuẩn 0,0344 g. Mỗi gói là một mẫu 250 đồng xu. Vậy tám trung bình trong @fig:sca-eight-packages phải phân tán, nhưng chỉ một chút, và ta có thể nói bao nhiêu.

::: example ex:sca-euro (Tám trung bình của 250 đồng xu)
Trung bình của tám gói có thể nằm cách nhau bao xa?

Theo @eq:sca-mean-of-many, trung bình của 250 đồng xu phân tán
$$ \frac{s}{\sqrt{N}} = \frac{\qty{0.0344}{g}}{\sqrt{250}} = \qty{0.0022}{g}. $$
Trung bình của các gói là 7,5197; 7,5232; 7,5095; 7,5311; 7,5314; 7,5152; 7,5230 và 7,5167 g. Độ lệch chuẩn của chúng là \qty{0.0076}{g}. Con số ấy gấp
$$ \frac{\qty{0.0076}{g}}{\qty{0.0022}{g}} = \qty{3.5}{} $$
lần điều định luật nói trước. Có phải chỉ là không may? Độ lệch chuẩn tính từ tám giá trị có độ không đảm bảo $1/\sqrt{14}$, tức 27 phần trăm. Gấp 3,5 lần thì vượt xa mức ấy.
:::

::: figure fig:sca-eight-packages {fig=f3-03-eight-packages width=0.8}
Khối lượng trung bình của đồng xu trong từng gói của tám gói. Mỗi thanh đi từ $s/\sqrt{250}$ bên dưới trung bình đến $s/\sqrt{250}$ bên trên. Đường đứt nét là trung bình của cả 2000 đồng xu. Nếu định luật đúng ở đây, năm hoặc sáu trong tám thanh sẽ chạm vào nó. Số liệu: [@shkedy2006].
:::

Hãy xem các thanh ngắn thế nào. Gói 4 và gói 5 quá nặng, gói 3 quá nhẹ, và cân thêm đồng xu của chính gói ấy chỉ làm điều này chắc chắn hơn.

## Điều kiện đã hỏng {#sec:sca-condition-that-failed}

Định luật suy ra chỉ trong bốn dòng, nên ta có thể quay lại tìm dòng nào đã gãy. Đó là bước 4 của @der:sca-sum. Ở đó tích $e_1 e_2$ có trung bình bằng không, vì số đọc này không biết gì về số đọc kia. Hai đồng xu trong gói 4 thì có biết về nhau, theo nghĩa này: cả hai đến từ một gói nặng. Nếu đồng thứ nhất nặng hơn trung bình của mọi đồng xu, thì đồng thứ hai cũng dễ nặng hơn. Tích dương nhiều hơn âm, và nó ở lại trong tổng.

Vì sao các gói khác nhau? Các con số không nói, và bài báo không nêu nguyên nhân nào. Đồng xu của một gói có thể đến từ cùng một dải kim loại hoặc cùng một giờ chạy của một cái máy. Nhưng chúng cũng được cân nối tiếp nhau, trong vòng một giờ, và cân thì có thể trôi. Hai người phụ việc đã xem cho chắc rằng cân hiện 0,000 g trước mỗi đồng xu, nên số không của nó không dời. Số đọc ở 7,5 g thì vẫn có thể đã dời, chừng ba phần nghìn giữa gói 3 và gói 5. Với một cái cân tốt, như thế là nhiều, và danh sách không loại trừ được điều đó, vì ở đây đồng xu và cân để lại cùng một dấu vết. Muốn tách chúng ra, hai người phụ việc phải cân theo thứ tự xáo trộn, và đó là điều phải tính trước lần cân đầu tiên.

Ta vẫn nói được phần chung lớn bao nhiêu. Hãy cho mỗi gói một cái đẩy $g$ của riêng nó, như nhau cho mọi đồng xu trong gói. Khi đó sai số của trung bình một gói là $g$ cộng với trung bình của 250 sai số đơn lẻ. Hai phần này không biết gì về nhau, nên bình phương của chúng cộng lại:
$$ s_\mathrm{means}^2 = s_g^2 + \frac{s^2}{N}. $$ {#eq:sca-shared-part}
Với các con số của ví dụ,
$$ s_g = \sqrt{(\qty{0.0076}{g})^2 - (\qty{0.0022}{g})^2} = \qty{0.0073}{g}. $$
Với một đồng xu thì chừng này là nhỏ, bằng một phần năm độ phân tán của nó. Với trung bình của 250 đồng xu thì nó gần như là tất cả (@fig:sca-small-push-large-share).

::: figure fig:sca-small-push-large-share {fig=f3-03-small-push-large-share width=1}
Cái đẩy của gói, tức hình vuông ở góc dưới bên trái, nằm trong hình vuông của một đồng xu và trong hình vuông của trung bình 250 đồng xu. Ở cả hai chỗ, cái đẩy bằng nhau. Cái co lại là phần kia. Cạnh là độ phân tán, và diện tích là bình phương của chúng. Tính từ các tổng mà chúng tôi lấy từ danh sách của [@shkedy2006].
:::

Bây giờ hãy cho $N$ lớn lên trong @eq:sca-shared-part. Số hạng thứ hai tiến về không, còn số hạng thứ nhất đứng yên. Một gói có một triệu đồng xu vẫn thường lệch 0,007 g. Đo lặp lại có một mức sàn, và mức sàn ấy là cái mà các số đọc có chung.

::: simulation sim:sca-scatter (Hàng nghìn gói) {sim=scatter}
Chương trình làm ra một nghìn gói, và nó gọi mỗi gói là một người có $N$ số đọc. Một số đọc phân tán 1, và giá trị thật là 0. Vậy ở đây bạn biết mỗi trung bình đáng ra phải là bao nhiêu, và chương trình đếm xem thanh $s/\sqrt{N}$ quanh trung bình có với tới giá trị ấy thường xuyên đến đâu.

- Bắt đầu với `-n 250`, khi các gói không có gì chung. Trong 100 thanh, bao nhiêu thanh với tới giá trị thật? Bây giờ cho mỗi gói một cái đẩy lớn như của các đồng euro. Đó là 0,0073/0,0344, tức 0,21 của độ phân tán một đồng xu, nên hãy thêm `-push 0.21`. Còn lại bao nhiêu thanh? Hãy đoán trước khi chạy.
- Lấy số đồng xu gấp bốn với `-n 1000 -push 0.21`. Bây giờ các thanh với tới giá trị thật thường xuyên hơn, hay ít hơn?
- Xuống đến `-n 4` và giữ nguyên cái đẩy. Bạn có tìm ra nó từ độ phân tán của tám trung bình không?
:::

## Khe hở mở ra ở đâu {#sec:sca-where-the-gap-opens}

Với một mẫu nhỏ, liệu bạn có thấy được điều này không? @fig:sca-foretold-and-found xét các nhóm đủ mọi cỡ, lấy theo thứ tự của danh sách. Trung bình của hai đồng xu phân tán gần đúng như nói trước. Ở 25 đồng, với cách cắt này, độ phân tán đã lớn gấp 1,8 lần, và ở 250 đồng là 3,5 lần. Khi có ít số đọc, độ phân tán của riêng chúng che mất cái đẩy mà chúng có chung. Nó chỉ lộ ra khi bạn lấy trung bình, và lúc ấy bạn tin chắc vào trung bình của mình mà lại sai. (Các gói chỉ giải thích được một phần của con số 1,8. Trong danh sách còn có cái gì khác nữa, và @lab:sca-euro sẽ đi tìm.)

::: figure fig:sca-foretold-and-found {fig=f3-03-foretold-and-found width=0.85}
Độ phân tán của trung bình $N$ đồng xu. Đường thẳng là $s/\sqrt{N}$. Chấm đặc: nhóm những đồng xu cạnh nhau trong danh sách. Chấm rỗng: cùng 2000 khối lượng ấy sau khi máy tính đã xáo lên, với điểm khởi đầu cố định của dãy số ngẫu nhiên. Cả hai trục đều là trục logarit. Số liệu: [@shkedy2006].
:::

Các chấm rỗng là phép thử cho lời giải thích. Chúng dùng đúng 2000 con số ấy. Chỉ có thứ tự là mới, nên nhóm nào cũng có đồng xu từ mọi gói, và không nhóm nào có phần chung nhiều hơn nhóm khác. Định luật lại đúng. (Hai chấm rỗng cuối hơi thấp, nhưng chúng chỉ dựa trên 16 và 8 nhóm.) Vậy các đồng xu chưa bao giờ lạ, và phép tính cũng không sai. Cái sai là coi hàng xóm như người xa lạ.

## Cái đẩy mà mọi số đọc có chung {#sec:sca-shared-push}

Với tám gói, bạn thấy được chúng không đồng ý với nhau. Còn nếu chỉ có một gói?

Hãy chuẩn độ mười lần bằng một chai dung dịch chuẩn, và giả sử dung dịch ấy loãng hơn nhãn ghi 1 phần trăm. Mỗi lần chuẩn độ có những sai số nhỏ của riêng nó, và chúng phân tán. Dung dịch loãng thì có trong cả mười lần. Viết $b$ cho một cái đẩy như nhau ở mọi số đọc. Khi đó trung bình là
$$ \frac{1}{N} \sum_{i=1}^{N} (x_i + b) = \bar{x} + b. $$ {#eq:sca-shared-push}
Cái đẩy còn nguyên ở đó, chứ không phải một phần mười của nó. Các khoảng cách đến trung bình thì không hề chứa $b$, nên $s$ vẫn như trước. @fig:sca-shared-push cho thấy cả hai điều. Hàng dưới trông cũng tốt như hàng trên, và trong mười số đọc không có gì tố cáo nó.

::: figure fig:sca-shared-push {fig=f3-03-shared-push width=0.9}
Mười số đọc không có cái đẩy chung (trên) và có cái đẩy chung (dưới). Đường đứt nét là giá trị thật. Cái đẩy dời mỗi số đọc và dời trung bình đi cùng một khoảng, và nó để nguyên độ phân tán. Các con số là do chúng tôi đặt ra cho hình này.
:::

Đây là nửa thứ hai của định luật ở @sec:the-mean-of-many: đo lặp lại không làm gì được một sai số mà lần nào cũng như nhau. Vậy cái gì giúp được? Hãy thay cái mà các số đọc có chung. Dùng chai dung dịch chuẩn thứ hai của một nhà cung cấp khác, một cái cân khác, một ngày khác hoặc một người khác. Nếu kết quả dời đi nhiều hơn mức độ phân tán của chúng cho phép, bạn đã tìm ra một cái đẩy.

Ngay cả khi không biết nguyên nhân, bạn vẫn tính trước được cho nó. Giả sử bạn chỉ được cân 80 đồng xu và muốn biết trung bình của cả 2000. Nếu 80 đồng ấy đến từ một gói, độ không đảm bảo của trung bình là
$$ \sqrt{(\qty{0.0073}{g})^2 + \frac{(\qty{0.0344}{g})^2}{80}} = \qty{0.0083}{g}. $$
Thay vào đó, hãy lấy mười đồng từ mỗi gói của tám gói. Khi ấy cả tám cái đẩy đều có trong trung bình của bạn, mỗi cái với tỉ phần đúng như trong trung bình của cả 2000, nên chúng không thể đẩy hai trung bình ra xa nhau. Chỉ còn các đồng xu đơn lẻ phân tán:
$$ \frac{\qty{0.0344}{g}}{\sqrt{80}} = \qty{0.0038}{g}. $$
Công việc vẫn thế, mà trung bình tốt hơn gấp hai lần (@fig:sca-eighty-coins).

::: figure fig:sca-eighty-coins {fig=f3-03-eighty-coins width=0.85}
Hai cách lấy 80 trong 2000 đồng xu, và độ không đảm bảo của trung bình mà mỗi cách cho. Trên: tất cả từ một gói. Dưới: mười đồng từ mỗi gói của tám gói. Hai giá trị tính từ độ phân tán mà ta đã tìm cho các đồng xu. Số liệu: [@shkedy2006].
:::

Hỏi một câu rộng hơn thì một phần của cái đẩy quay lại. Với tất cả đồng xu mà xưởng đúc làm ra, tám gói của bạn chỉ là mẫu của rất nhiều gói, và trung bình của tám cái đẩy cũng có độ không đảm bảo:
$$ \sqrt{\frac{(\qty{0.0073}{g})^2}{8} + \frac{(\qty{0.0344}{g})^2}{80}} = \qty{0.0046}{g}. $$
Một nhà hoá học lấy đất từ cánh đồng hay nước từ hồ cũng phải chọn như vậy, và Chương 11 nói về chuyện đó.

::: check chk:what-repeating-cannot-do
1. Một nhiệt kế đọc cao hơn thật 0,4 °C. Bạn đọc nó 100 lần, và $s = 0{,}2$ °C. Trung bình cách nhiệt độ thật khoảng bao nhiêu?
2. Có người kiểm tra một phép chuẩn độ bằng mười lần lặp lại trong một buổi chiều và tìm thấy $s/\sqrt{N} = 0{,}01$ mL. Hãy kể hai sai số mà con số này không thể chứa.
3. Vì sao các chấm rỗng trong @fig:sca-foretold-and-found đi theo đường thẳng, dù 2000 khối lượng vẫn là những khối lượng cũ?
4. Bốn người thợ làm bánh, mỗi người cân 50 cái bánh mì nhỏ của mình. Bốn trung bình phân tán nhiều hơn hẳn $s/\sqrt{50}$. Bạn biết thêm được gì?
:::

Độ phân tán là phần sai số tự lộ mặt. Nó tạo ra một đám đông, và đám đông thì đo được. Phần kia, cái đẩy nằm trong mọi số đọc, không tạo ra đám đông nào và không để lại dấu hiệu gì. Nhân tiện, một trăm kết quả của thanh kim loại cũng có một thứ thuộc loại này, và ta đã đi ngang qua mà không để ý. Chương 4 quay lại và tìm ra nó.
