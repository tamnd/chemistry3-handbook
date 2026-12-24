---
title: Những từ nghe giống nhau
source: content/F3-measurement-and-statistics-for-chemists/00-front/04-f3-words.md
source_hash: d6715f96
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà hoá học nói "sai số", bảng tính nói "sai số chuẩn", giấy chứng nhận nói "độ không đảm bảo", còn một người bạn nói "vậy là bạn làm nhầm". Họ có nói về cùng một thứ không? Không, và ở đây một từ sai làm con số lệch đi hai lần hoặc hơn. Trang này đặt các từ cạnh nhau. Bạn có thể đọc ngay bây giờ rồi quên gần hết. Hãy quay lại khi có một từ nhìn bạn lạ lùng.

## Ba từ cho "không chính xác"

- **Sai số:** một khoảng cách có dấu, là kết quả trừ đi giá trị thật. Không ai viết ra được nó, trừ khi giá trị thật đã biết từ nơi khác.
- **Độ không đảm bảo:** một bề rộng không có dấu. Nó nói giá trị thật có thể cách xa bao nhiêu, theo như ta biết.
- **Lỗi làm nhầm:** một việc đã hỏng mà đáng lẽ tránh được, chẳng hạn số 7 đọc thành số 1.

Một kết quả có thể có độ không đảm bảo lớn mà nhờ may mắn sai số lại bé tí. Chiều ngược lại cũng có thể xảy ra, và đó mới là trường hợp nguy hiểm (@sec:val-three-words).

## Ba từ cho "tốt"

- **Độ chụm:** các số đọc nằm gần nhau.
- **Độ đúng:** trung bình của chúng nằm gần giá trị thật.
- **Độ chính xác:** một kết quả riêng lẻ nằm gần giá trị thật. Nó cần cả hai điều trên.

Nhiều cuốn sách và phần lớn các cửa hàng nói "độ chính xác" cho cả ba. Chúng tôi theo từ điển quốc tế về đo lường [@jcgm2012]. Con số cho độ chụm kém là một độ lệch chuẩn, và con số cho độ đúng kém là một độ chệch (@sec:four-targets).

Độ chụm cần thêm một từ nữa, vì nó tuỳ theo cái gì được giữ nguyên. Trong một giờ, với một người và một cái cân, đó là *độ lặp lại*. Ở những nhà khác, với những người khác, đó là *độ tái lập*, và con số ấy hầu như bao giờ cũng lớn hơn (@sec:the-same-again-or-another).

## Một dấu cho bốn thứ

Dấu ± có thể chỉ độ phân tán của các số đọc, độ không đảm bảo đo chuẩn của một trung bình, một khoảng rộng hơn do ai đó chọn, hoặc giới hạn của nhà sản xuất. @sec:rep-one-sign tách chúng ra. Trong tập này, nó chỉ một độ không đảm bảo đo chuẩn, nếu bên cạnh không có lời nào nói khác. Ở nơi khác, trước hết hãy tìm lời giải thích. Khi không có lời nào thì bạn không biết con số ấy nghĩa là gì, và hỏi lại không có gì đáng xấu hổ.

## Tên khác của cùng một con số

| Bạn đọc thấy | Trong tập này, đó là | Ở đâu |
| :--------------------------- | :------------------------------- | :----------- |
| sai số chuẩn, sai số chuẩn của trung bình, SEM | độ không đảm bảo đo chuẩn của một trung bình, $u(\bar{x}) = s/\sqrt{N}$ | @sec:the-mean-of-many |
| SD, "trung bình ± SD" | độ lệch chuẩn $s$ của từng số đọc | @sec:a-typical-distance |
| sai số chuẩn của độ dốc | độ không đảm bảo đo chuẩn của một độ dốc | @sec:how-sure-is-the-slope |
| 95% CI | một khoảng với $t_{95}$ | @sec:how-sure-with-few-readings |
| độ không đảm bảo đo mở rộng $U$, với $k = 2$ | hai lần độ không đảm bảo đo chuẩn | @sec:four-meanings-of-plus-minus |
| độ đọc, vạch chia, độ phân giải của một cái cân | bước $d$ của số hiện | @sec:reading-a-scale |
| dung sai, "± 0,10 mL" trên một bình | một giới hạn $a$, với hình phẳng hoặc hình tam giác | @sec:the-shape-of-not-knowing |
| độ lệch chuẩn tương đối, RSD, CV | $s/\bar{x}$ tính bằng phần trăm | @sec:two-numbers-for-a-method |
| sai số hệ thống | một độ chệch, hoặc một sai số như nhau ở mọi số đọc | @sec:four-targets |
| sai số ngẫu nhiên | phần của sai số thay đổi từ số đọc này sang số đọc khác | @sec:four-targets |
| thanh sai số | hãy hỏi chú thích: nó có thể là bất kì thứ nào trong bốn thứ | @sec:tables-and-graphs |

## Bảng tính gọi nó là gì

Các tên là của LibreOffice Calc và của Excel bản tiếng Anh. Các số đọc nằm trong các ô từ A1 đến A10.

| Bạn muốn | Bạn viết | Hãy cẩn thận |
| :------------------------------ | :----------------------------- | :--------------------------------- |
| trung bình | `=AVERAGE(A1:A10)` | ô trống không được tính, còn số 0 thì có |
| độ lệch chuẩn của các số đọc | `=STDEV.S(A1:A10)` | `STDEV.P` chia cho $N$, không dùng cho số đọc |
| độ không đảm bảo đo chuẩn của trung bình | `=STDEV.S(A1:A10)/SQRT(10)` | số 10 là số lượng số đọc |
| trung vị | `=MEDIAN(A1:A10)` | |
| $t_{95}$ cho 9 khoảng cách tự do | `=T.INV.2T(0.05; 9)` | `T.INV` một phía cho một con số khác |
| khả năng $P$ của một chênh lệch $t$ | `=T.DIST.2T(2.5; 9)` | $t$ bỏ dấu |
| độ dốc và hằng số | `=SLOPE(B1:B10; A1:A10)` và `INTERCEPT` | $y$ đứng trước, rồi mới đến $x$ |
| độ không đảm bảo của chúng | `=LINEST(B1:B10; A1:A10; TRUE; TRUE)` | hàng thứ hai của khối kết quả |

Ở nhiều nước, giữa các mục là dấu chấm phẩy, và trong các con số là dấu phẩy. Nếu máy của bạn dùng dấu phẩy cho số thập phân, hãy viết 0,05 và 2,5 trong các công thức trên.

## Những chữ cái làm việc khác ở nơi khác

Chữ cái thì ít hơn ý. Nếu bạn có Tập P1 và Tập P2 trên giá sách, đây là những chữ cần để mắt:

| Chữ | Ở đây | Trong P1 hoặc P2 |
| :--- | :------------------------------------- | :------------------------------------ |
| $k$ | hệ số nới rộng một khoảng | một hằng số tốc độ |
| $U$ | một độ không đảm bảo đo mở rộng | nội năng |
| $\nu$ | số khoảng cách tự do | một tần số |
| $t$ | một chênh lệch chia cho độ không đảm bảo của nó | thời gian |
| $z$ | một khoảng cách đến trung bình, hoặc một điểm số | một số điện tích |
| $G$ | khoảng cách của số đọc xa nhất | năng lượng Gibbs |
| $\chi^2$ | một tổng các khoảng cách bình phương | $\chi$ là độ âm điện |
| $d$ | bước của một cái cân | khoảng cách giữa hai hạt nhân |

Có một cặp thì chỗ nào trong bộ sách này cũng như nhau. Chữ $n$ nhỏ là một lượng chất tính bằng mol, và chữ $N$ hoa là một số đếm, ở đây là số lượng số đọc hoặc số điểm.
