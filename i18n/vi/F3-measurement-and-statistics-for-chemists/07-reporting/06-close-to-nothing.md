---
title: Gần bằng không
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/06-close-to-nothing.md
source_hash: 1064f059
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn tìm sắt trong nước máy bằng một phép so màu đơn giản. Mẫu cho 1,5 mg/L. Nước tinh khiết, xử lí theo cùng cách, cho 1,2 mg/L. Đó là mẫu trắng của @sec:tru-blank, và bạn trừ nó đi: 0,3 mg/L. Mỗi số đọc có độ không đảm bảo đo chuẩn 0,28 mg/L, nên hiệu có $0{,}28\,\sqrt{2} = 0{,}4$ mg/L. (Các con số do chúng tôi nghĩ ra.) Bạn viết gì vào báo cáo?

## Ít hơn không {#sec:rep-less-than-nothing}

Bạn viết 0,3 mg/L với $u = 0{,}4$ mg/L. Đó là một kết quả như mọi kết quả.

Có thể nó không giống một kết quả, vì độ không đảm bảo lớn hơn giá trị. Nhưng hãy đọc xem nó nói gì. Lấy hai độ không đảm bảo đo chuẩn về mỗi phía, khoảng đi từ −0,5 đến 1,1 mg/L. Nước không thể chứa ít hơn không có sắt, vậy bạn đã biết rằng trong một lít khó có nhiều hơn 1,1 mg. Nếu câu hỏi là nước có 5 mg/L hay không, thì nó đã được trả lời (@fig:rep-close-to-nothing).

::: figure fig:rep-close-to-nothing {fig=f3-07-close-to-nothing width=0.85}
Kết quả 0,3 ± 0,4 mg/L, sau dấu ± là độ không đảm bảo đo chuẩn. Thanh dài là hai lần như thế về mỗi phía. Một phần của nó nằm ở chỗ không hàm lượng sắt nào có thể có. Thanh cho biết phép thử thấy được gì, mà phép thử thì không biết số không ở đâu.
:::

Nếu mẫu cho 1,1 mg/L thì sao? Khi đó hiệu là −0,1 mg/L. Hàm lượng âm thì không có, nhưng *kết quả* âm thì có. Nó là hiệu của hai số đọc mà số nào cũng phân tán. Với nước hoàn toàn không có sắt, một nửa các kết quả như thế phải âm. Với nước có hàm lượng thật 0,3 mg/L, chuyện này vẫn xảy ra trong 23 trên 100 trường hợp. Nếu một phòng thí nghiệm không bao giờ báo cáo kết quả âm, thì ở đó có người đang giấu chúng.

Cuốn sổ tay về phóng xạ ta đã gặp ở @sec:rep-spare-digits nói rõ điều này. Mọi kết quả, "dù dương, âm hay bằng không, nên được báo cáo đúng như đã thu được, cùng với độ không đảm bảo của chúng" [@marlap2004, 19.3.8]. Nó nêu thêm một giới hạn. Khi một kết quả thấp hơn số không hơn ba độ không đảm bảo đo chuẩn, khó mà đổ cho may rủi, và ta nên đi tìm một lỗi.

## Ba cách giấu nó {#sec:rep-three-ways}

Người ta đã tìm ra vài cách để tránh con số trông kì lạ ấy. Cách nào cũng vứt đi một thứ gì đó, như @fig:rep-three-ways-to-hide-it cho thấy.

*"0 mg/L".* Mất số 0,3, và mất cả số 0,4. Phần còn lại khẳng định nhiều hơn điều bất cứ ai biết, vì số không trông như một kết quả chắc chắn hoàn toàn.

*"< 1 mg/L".* Nhiều phòng thí nghiệm có một giới hạn cố định cho mỗi phương pháp, và ở đây chúng tôi lấy 1 mg/L. Cách này tốt hơn, vì người đọc biết phép thử nhìn được rõ đến đâu. Nhưng ai cộng lượng sắt của mười mẫu thì giờ phải tự bịa ra một con số. Người thì lấy 1, người lấy 0, người lấy một nửa.

*"Không tìm thấy".* Giờ thì cả giới hạn cũng mất. Mấy chữ ấy hợp với một phép thử thấy được một micrôgam, mà cũng hợp với một phép thử không thấy gì dưới một gam.

::: figure fig:rep-three-ways-to-hide-it {fig=f3-07-three-ways-to-hide-it width=1}
Một kết quả và ba cách viết ra ít hơn nó. Với mỗi cách, hình cho thấy người đọc còn biết gì: giá trị, độ không đảm bảo, và phép thử nhìn được rõ đến đâu.
:::

Nếu luật hay khách hàng đòi một câu "nhỏ hơn", hãy cho họ, nhưng giữ giá trị và độ không đảm bảo bên cạnh. Các phòng thí nghiệm có một quy trình cố định cho giới hạn như vậy, gọi là [giới hạn phát hiện]{.idx}. Đó là chuyện của A1, tập sách về hoá phân tích.

## Trung bình của những gì đã bị giấu {#sec:rep-mean-of-hidden}

Giấu một con số thì ít hại. Cái hại đến khi có người lấy trung bình của nhiều con số.

Chúng tôi cho máy tính đo cùng một thứ nước mười lần. Hàm lượng thật là 0,3 mg/L, và mỗi kết quả có $u = 0{,}4$ mg/L. @fig:rep-mean-of-hidden-zeros có mười kết quả ấy. Vài kết quả âm, đúng như phải thế.

::: figure fig:rep-mean-of-hidden-zeros {fig=f3-07-mean-of-hidden-zeros width=1}
Mười kết quả mô phỏng cho nước có 0,3 mg/L, và ba trung bình của chúng. (a) Cả mười, đúng như tìm thấy. (b) Các kết quả âm được viết thành không. (c) Các kết quả âm bị bỏ ra. Đường kẻ là hàm lượng thật. Chúng tôi chọn một ván gần với trung bình của nhiều ván.
:::

Lấy cả mười thì trung bình đúng, trong phạm vi độ không đảm bảo $0{,}4/\sqrt{10} = 0{,}13$ mg/L của nó. Các kết quả âm kéo xuống bao nhiêu thì các kết quả cao đẩy lên bấy nhiêu. Khi bạn viết chúng thành không, chúng kéo yếu đi. Khi bạn bỏ chúng ra, chúng không kéo gì nữa. Trong một loạt đo dài, ba trung bình tiến đến 0,30; 0,35 và 0,46 mg/L, và đo thêm cũng không giúp được. Thứ vốn là độ phân tán đã thành một độ chệch. Bạn tạo ra nó ở bàn giấy, sau khi phép đo cuối cùng đã xong.

Với nước tinh khiết thì còn lạ hơn. Ở đó trung bình trung thực tiến về không. Hai trung bình kia thì không bao giờ, nên ai giấu các con số âm sẽ tìm thấy sắt trong mọi thứ nước.

## Câu văn rời khỏi tay bạn {#sec:rep-sentence}

Mọi phần của chương này xếp vừa vào một câu. Với khí của Rayleigh, nó có thể là câu này:

"Lượng nitơ từ nitrogen monoxide chứa đầy quả cầu cân được 2,3001 g; độ không đảm bảo đo chuẩn là 0,0009 g, từ độ phân tán của bốn lần nạp khí."

Câu này có năm phần (@fig:rep-sentence): đã đo cái gì, giá trị cùng đơn vị, độ không đảm bảo cùng đơn vị, *loại* độ không đảm bảo, và nó từ đâu ra. Phần cuối cũng cho biết trong đó không có gì. Người biết về cân sẽ thấy ngay là thiếu các quả cân và độ tinh khiết của khí, và có thể hỏi.

::: figure fig:rep-sentence {fig=f3-07-sentence width=1}
Năm phần của một kết quả trong một câu. Từ ngữ có thể khác, thứ tự cũng vậy. Nếu thiếu một phần, sẽ có người phải viết thư hỏi bạn.
:::

::: check chk:close-to-nothing
1. Một phép thử cho −0,2 mg/L với $u = 0{,}3$ mg/L. Kết quả này có gì sai không? Còn −1,2 mg/L với cùng $u$?
2. Cho khoảng hai độ không đảm bảo đo chuẩn của −0,2 mg/L. Bạn nói gì với người hỏi nước có nhiều hơn 1 mg/L hay không?
3. Một báo cáo viết "chì: không tìm thấy". Bạn gửi lại câu hỏi nào?
4. Bốn kết quả là 0,5; −0,3; 0,1 và −0,1 mg/L. Hãy so sánh trung bình của tất cả, trung bình khi thay các số âm bằng không, và trung bình khi bỏ chúng ra.
:::
