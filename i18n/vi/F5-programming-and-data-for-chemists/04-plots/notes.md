---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/04-plots/notes.md
source_hash: 1882eb49
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thí nghiệm về chiều dài, vị trí và diện tích ở @sec:plt-four-ways là từ năm 2010 [@heer2010]. Nó làm lại một thí nghiệm mà William Cleveland và Robert McGill công bố năm 1984, và nó nói rõ điều đó ngay trang đầu. Chúng tôi đọc bài báo năm 2010, không đọc bài cũ. Nghiên cứu mới hỏi người ta qua mạng. Các tác giả của nó cho biết thứ tự của các cách giống như trong bài cũ, nhưng không nói rằng kết quả nào trùng khít với bài cũ.

Bước nào tốt cho vạch chia là hiểu biết lâu đời của những người làm thước và làm cân. Chúng tôi không đi tìm người đầu tiên viết chiếc thang 1, 2, 5 vào một chương trình, vì thế chúng tôi không nêu tên ai. Lời khuyên vẽ một đường ở khoảng 45 độ cũng vậy.
:::

## Dành cho thầy cô

::: note {for=teachers}
Hãy bắt đầu với @fig:plt-opening và che cái trục đi. Cho cả lớp biểu quyết: chất xúc tác mới tốt gấp mấy lần? Rồi mở trục ra và biểu quyết lần nữa. Ý nghĩ đầu tiên cần tìm là: đồ thị có con số đúng thì không thể đánh lừa ai (@mis:plt-neutral).

Có một trò chơi ngắn cho hai người, chỉ cần giấy kẻ ô. Một người viết mười con số rồi vẽ chúng ra. Người kia nhận đồ thị mà không có các con số, và viết ra những gì mình đọc được. So hai danh sách với nhau. Hãy tìm chỗ khác nhau nhiều nhất, và hỏi xem trong hai đồ thị của lớp, đồ thị nào sẽ làm chỗ ấy nhỏ hơn.

@lab:plt-repair-a-plot làm được trên giấy cũng như trên máy tính, và chưa có người nào làm thử. Trong lớp, hãy cho một nửa học sinh làm đồ thị hỏng thành hỏng hơn nữa. Những lỗi các em nghĩ ra là câu hỏi hay cho nửa kia.

Lớp không lập trình có thể bỏ qua mọi đoạn mã. Cho một tiết học ngắn, hãy lấy @sec:plt-bar và @sec:plt-few. Khi đến phần màu sắc, xin nhớ rằng trong phòng có thể có người thấy màu theo cách khác, và có thể người ấy không muốn nói ra.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả in ra đến từ những lần chạy các tệp trong `examples/F5`, với Go 1.26.5 trên Linux. Chương trình vẽ là `examples/F5/plot`.
- *Lần thứ hai.* Các vị trí, vạch chia, chiều dài và độ sáng trong bài và trong lời giải đã được tính thêm một lần nữa bằng một chương trình thứ hai, viết bằng ngôn ngữ khác.
- *Oxygen.* Các trung bình hằng năm là của Scripps O2 Program cho Mauna Loa, trong các tệp ngày 12 tháng 5 năm 2026, theo giấy phép CC BY 4.0 [@scripps2026]. Nguồn không cho độ không đảm bảo. Trong phần lớn các năm, từng tháng phân tán từ 3 đến 7 per meg quanh đường cong trơn của nguồn.
- *Các bài báo có cột.* Các tỉ lệ ở @sec:plt-few và @sec:plt-three-bars lấy từ một lần đếm 703 bài báo, tất cả đều về sinh lí học và đều từ đầu năm 2014 [@weissgerber2015]. Với hoá học, chúng tôi không tìm thấy lần đếm nào như thế.
- *Những đôi mắt.* Có bao nhiêu người thấy màu theo cách khác, và cầu vồng gây ra điều gì, là lấy từ một bài báo về màu sắc trong khoa học [@crameri2020]. Các màu trong @fig:plt-eyes được tính bằng những bảng mà Machado, Oliveira và Fernandes đưa ra trên trang của họ [@machado2009]. Chúng tôi đọc trang ấy, không đọc bài báo.
- *Độ sáng.* Ba bước ấy lấy từ hai trang Wikipedia, một trang về màu trên màn hình và một trang về không gian CIELAB [@wikipediasrgb2026; @wikipediacielab2026].
- *Những gì chúng tôi không mở ra.* Bài báo của Cleveland và McGill từ năm 1984; hai tiêu chuẩn đứng sau màu trên màn hình và sau CIELAB; bài báo của Machado, Oliveira và Fernandes, mà chúng tôi chỉ đọc trang của các tác giả. Không con số nào và không quy tắc nào của chương này dựa trên bài báo năm 1984. Độ sáng dựa trên hai trang Wikipedia, và những đôi mắt khác dựa trên các bảng ở trang của các tác giả.
- *Bịa ra.* Công ty với chất xúc tác của nó, các số đo phẩm màu, các nhóm tính theo mg, nhiệt độ trong phòng, hai đại lượng M và N, năm phần của cái bánh, các hiệu suất hằng tuần, tờ báo với con sông của nó, bài báo có hai cột, và mọi người bạn.

## Từ đây đi tiếp

Trong Chương 5, một đường cong tính ra đi qua các điểm đo, và bạn sẽ vẽ những gì còn lại giữa chúng. Trong Chương 6, các vạch chia giúp tìm một đỉnh, và trong Chương 7, một phổ có nhiều điểm hơn trang giấy chứa được. Nên chọn trung bình nào và khoảng tin cậy nào là chuyện của tập sách về đo lường (@sec:rep-bars).

## Cùng trao đổi

1. Một công ty đưa ra những cột trên một trục bắt đầu ở 98, và trục nói điều đó bằng chữ nhỏ. Đó có phải là nói dối không?
2. Một chương trình chọn cửa sổ, vạch chia và màu thay cho bạn. Ai đã làm ra đồ thị?
3. Có đồ thị nào không mang một cách nhìn nào không?
