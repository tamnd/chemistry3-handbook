---
title: Các hằng số
source: content/F3-measurement-and-statistics-for-chemists/13-the-constants/index.md
source_hash: f0da9de6
translator: agent:vi-2026-12
reviewed_by: ""
---

Mặt Trời cách ta bao xa? Từ năm 1895 đến năm 1961, người ta đã đo khoảng cách này mười lăm lần. Lần nào cũng có người ghi thêm một giới hạn dưới và một giới hạn trên, để nói con số chắc đến đâu. Đây là bốn kết quả đầu tiên, tính bằng triệu dặm [@youden1984, Table 16]:

| Năm | Kết quả | Giới hạn |
| --- | --- | --- |
| 1895 | 93,28 | 93,20 đến 93,35 |
| 1901 | 92,83 | 92,79 đến 92,87 |
| 1921 | 92,91 | 92,90 đến 92,92 |
| 1928 | 92,87 | 92,82 đến 92,91 |

Hãy so mỗi kết quả với các giới hạn ở dòng trên nó. Kết quả thứ hai nằm ngoài giới hạn của kết quả thứ nhất. Kết quả thứ ba nằm ngoài giới hạn của kết quả thứ hai, và kết quả thứ tư nằm ngoài giới hạn của kết quả thứ ba. Cứ như thế cho đến cuối danh sách. Có mười bốn kết quả đến sau một kết quả khác, và cả mười bốn đều nằm ngoài giới hạn của kết quả ngay trước mình.

::: figure fig:con-opening {fig=f3-13-opening width=1}
Mười lăm khoảng cách từ Trái Đất đến Mặt Trời, với các giới hạn mà người ta đã nêu. Đường thẳng là độ dài được ấn định ngày nay. Hai thanh vẽ màu tím chạm đến nó. Số liệu: [@youden1984, Table 16], [@sibrochure2019, Table 8].
:::

Lần này thì ta nói được ai đúng. Độ dài mà tất cả họ tìm kiếm có tên là đơn vị thiên văn. Từ đó đến nay nó đã được đo tốt hơn nhiều, bằng ra đa và bằng tàu vũ trụ, và năm 2012 nó được ấn định là 149 597 870 700 m, tức 92,9558 triệu dặm. Trong @fig:con-opening nó là một đường thẳng. Chỉ hai trong mười lăm thanh chạm đến đường ấy. Bạn nghĩ sao?

1. Các nhà thiên văn ngày xưa làm việc không cẩn thận.
2. Khoảng cách đến Mặt Trời đã thay đổi.
3. Ai cũng đã ghi ra những gì mình nghĩ đến. Rắc rối đến từ một thứ khác.

Hãy chọn một câu trước khi đọc tiếp. @sec:people-are-too-sure sẽ trở lại với chuyện này. Câu hỏi cũng là về chính chúng ta. Trong tập này, bạn đã đặt một độ không đảm bảo bên cạnh mỗi con số. Nó đáng giá bao nhiêu, nếu mười lăm chuyên gia có thể trượt như thế?

Hoá học cũng có những con số như vậy. Một trong số đó đứng sau mọi phép cân trong cuốn sách này, vì nó dẫn từ gam đến nguyên tử: $N_\mathrm{A}$ = \const{N_A}. Bảng ghi nó với chín chữ số và *không có* độ không đảm bảo nào cả. Có ai đã đo nó mà không hề có sai số ư?

Không. Nhiều người đã đo nó bằng nhiều con đường, và lúc đầu các kết quả không hợp nhau. Một nhóm nhỏ đã đặt tất cả lên bàn cân, so với nhau rồi ghép lại. Việc này gọi là **hiệu chỉnh các hằng số** [@mohr2025]. Cuối cùng, một hội nghị đã ấn định con số bằng một cuộc bỏ phiếu. Từ đó nó là một **hằng số định nghĩa**: nó không còn là một kết quả, và có một đơn vị dựa vào nó. Chương này đi theo con số ấy suốt chặng đường. Ta bắt đầu với một quả cầu mà bạn có thể cầm trong tay.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm số nguyên tử trong một quả cầu silicon từ bề rộng của nó, và từ đó tìm ra $N_\mathrm{A}$;
- đọc bảng thành phần độ không đảm bảo của một quả cầu như thế, và nói vì sao quả cầu thứ hai không làm kết quả tốt hơn bao nhiêu;
- ghép nhiều giá trị của cùng một hằng số, và kiểm tra xem các độ không đảm bảo có trung thực không;
- nói những hằng số nào là chính xác từ năm 2019, và độ không đảm bảo của chúng đã đi đâu;
- nói một hằng số có đáng kể gì đối với độ không đảm bảo của kết quả của chính bạn hay không.

## Bạn đã sẵn sàng chưa?

1. Một quả cầu rộng 2,00 cm. Thể tích của nó là bao nhiêu?
2. Trong 56 g silicon có bao nhiêu mol? Một mol có khoảng 28 g.
3. 6,022140516(85) nghĩa là gì? @sec:val-three-words có các từ cần cho câu này.
4. Hai người đo cùng một độ dài. Một người được 10,0 mm với độ không đảm bảo 1 mm, người kia được 13,0 mm với độ không đảm bảo 2 mm. Giá trị tốt hơn được bốn phiếu, giá trị kia được một phiếu. Trung bình theo số phiếu là bao nhiêu?

Đáp án: 4,19 cm³. Rồi 2 mol. Trong ngoặc là độ không đảm bảo đo chuẩn ở hai chữ số cuối, 0,000000085. Và $(4\times 10{,}0 + 1\times 13{,}0)/5 = 10{,}6$ mm. Số phiếu tỉ lệ với một chia cho bình phương của độ không đảm bảo, vì thế độ không đảm bảo giảm một nửa thì số phiếu gấp bốn.

## Dự đoán

Hai quả cầu được cắt từ cùng một tinh thể silicon. Cùng những người ấy đo cả hai, với cùng các dụng cụ. Mỗi quả cầu cho một giá trị của $N_\mathrm{A}$ với độ không đảm bảo 14 phần tỉ. Bạn lấy trung bình của hai giá trị. Độ không đảm bảo của trung bình là bao nhiêu: 14, 10 hay 7? Hãy ghi lại lựa chọn của bạn. Câu trả lời nằm ở @sec:the-doubts-of-a-perfect-ball.
