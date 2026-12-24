---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/08-many-reactions/notes.md
source_hash: f51bbfbb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Ba giai đoạn của A, B và C chúng tôi lấy từ một ví dụ trong thư viện SUNDIALS [@sundialsroberts2026]. Ví dụ ấy nói rằng chúng đến từ động hoá học và chúng cứng, rồi in một bảng kết quả đến tận 40 000 triệu giây. Theo chúng tôi biết, các giai đoạn này mang tên H. H. Robertson và được in lần đầu trong một cuốn sách năm 1966. Chúng tôi không tìm thấy bản mở của cuốn sách ấy. Vì vậy chúng tôi chưa đọc nó, và chưa kiểm tra câu chuyện của nó.

Từ *cứng* có trước danh sách này. Tập về toán học kể nó từ đâu ra (@sec:num-still-rules).

Danh sách các giai đoạn cho không khí đã dài ra cùng với máy tính. Danh sách 24 giai đoạn trong chương này là một mẩu nhỏ, chọn ra để học. Danh sách đứng sau bài báo năm 2003 có hàng nghìn giai đoạn, và bài báo nói về những quy tắc mà người ta theo khi viết nó [@saunders2003].
:::

## Dành cho thầy cô

::: note {for=teachers}
Hãy bắt đầu với @fig:mny-opening, và che phần chữ đi. Hỏi xem chuyện gì đang xảy ra trong cái cốc bên trái. Nhiều câu trả lời sẽ nói về cái cốc. Hãy ghi chúng lại, và quay lại với chúng sau @sec:mny-longest. Đó là ý chính của chương này (@mis:mny-wild).

Cả lớp có thể đóng vai một mạng cứng mà không cần máy tính. Hai học sinh là A và C, một học sinh là B. Thỉnh thoảng A đưa cho B một đồng xu, và B phải chuyển ngay từng đồng đi. Nhờ ai đó quay phim, cứ mười giây một hình. Trong phim, tay B lúc nào cũng trống. Có phải B đã không làm gì?

@fig:mny-jump-over là một bài tốt để làm trên bảng. Hãy để cả lớp chọn $\lambda h$, rồi để các em nhân. Mọi số giữa 1 và 2 cho dao động tắt dần, 2 cho dao động mãi mãi, và lớn hơn 2 thì dao động lớn lên.

@lab:mny-robertson làm bằng bút chì cũng được, và chưa có người nào làm thử. Một lớp không học lập trình có thể bỏ qua mọi đoạn mã, và đọc @sec:mny-left-side, @sec:mny-longest, @sec:mny-from-the-end và @sec:mny-air-blind.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả in ra đều lấy từ các lượt chạy của những tệp trong `examples/F5`, với Go 1.26.5 trên Linux. Mạng nằm ở `examples/F5/network`.
- *Tính lần thứ hai.* Các lượt chạy, các tốc độ tắt, một ngày của không khí và các con số của bài tập đã được tính lại bằng một chương trình thứ hai, viết bằng ngôn ngữ khác. Phương pháp của nó là bậc năm, và nó cho mọi giá trị mà bài gọi là đúng. Ở 40 s nó cho A là 0,715827, còn bảng của SUNDIALS có 0,715802, từ một lượt chạy với dung sai dễ dãi hơn.
- *Ba giai đoạn.* A, B, C và các hằng số của chúng lấy từ ví dụ trong SUNDIALS [@sundialsroberts2026]. Chúng tôi không biết chất nào làm như thế.
- *Không khí.* Hằng số của 19 giai đoạn là giá trị được đề nghị ở 298 K [@atkinson2004; @atkinson2006]. Bốn hằng số trong đó phụ thuộc áp suất, và chúng tôi đã tính chúng cho 1 bar. Ánh sáng của năm giai đoạn và tỉ lệ của các chất vết lấy từ bài báo năm 2003 [@saunders2003]. Tỉ lệ của nước, 1 phần trăm, là do chúng tôi chọn. Trang và hàng cho từng giai đoạn nằm trong thư mục `data/F5/clean-air-24`.
- *Danh sách bỏ ra ngoài những gì.* Lưu huỳnh, chlorine, mọi phân tử lớn hơn có carbon, nitrate ban đêm, phần ozone mất đi vì HO, phần HO mất đi vì $\ce{HO2}$, mưa, gió và mặt đất. Đừng dùng danh sách này cho không khí thật. Không đường cong nào của ngày ấy đã được so với một phép đo.
- *Độ không đảm bảo.* Hai bản đánh giá cho độ không đảm bảo của từng hằng số, và lớn nhất là sai gấp 2 lần. Bài báo năm 2003 không cho độ không đảm bảo nào cho ánh sáng trong bảng của nó. Các đường cong của ngày ấy không mang độ không đảm bảo, vì chúng tôi không tính.
- *Những gì chúng tôi không mở.* Cuốn sách năm 1966 in ba giai đoạn lần đầu. Không con số nào của chương này dựa vào nó.
- *Ý sai.* Chúng tôi không tìm thấy nghiên cứu nào về ba ý sai của chương này, và chúng tôi cũng không làm nghiên cứu nào.
- *Bịa ra.* Danh sách bốn giai đoạn, ba cái bể, danh sách biết dao động, các danh sách có lỗi, con chip, và tất cả những người bạn.

## Từ đây đi tiếp

Trong chương sau, thời gian biến mất, và chương trình chỉ hỏi một hỗn hợp dừng lại ở đâu. Cách tìm ra một cơ chế, và các hằng số của nó từ đâu đến, là chuyện của tập về động học. Ở đó bạn cũng biết được khi nào một trạng thái dừng là chấp nhận được (@law:nev-steady-state-fair). Câu hỏi về một loại chương trình khác, đi từ hạt này sang hạt khác và để cho ngẫu nhiên quyết định, thuộc về tập về tính toán.

## Cùng trao đổi

1. Một chương trình cho đường cong êm, và nó sai. Một chương trình khác cho một cơn bão, và nó cũng sai. Bạn thích có cái nào hơn?
2. Một danh sách hàng nghìn giai đoạn mô tả không khí tốt hơn danh sách 24 giai đoạn. Bạn sẽ đưa danh sách nào cho một lớp học xem, và vì sao?
3. Ai phải chịu trách nhiệm về một đường cong trong một báo cáo về khí hậu: những người đã đo các hằng số, những người đã viết danh sách, hay người đã chọn dung sai?
