---
title: Ghi chú
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/notes.md
source_hash: 9d548fb1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Tháng 9 năm 1971, Jean Jeener giảng một bài tại một trường hè ở Basko Polje, Nam Tư. Ông đề nghị đẩy một mẫu hai lần, xem câu trả lời, rồi tính từ đó một tờ phổ có hai trục [@wikipediajeener2026]. Về sau người ta gọi tấm bản đồ này là COSY.
:::

::: note {for=history}
Năm năm sau, Walter Aue, Enrico Bartholdi và Richard Ernst công bố những phổ hai chiều như vậy và chỉ ra cách dùng chúng [@aue1976]. Chúng tôi đã đọc phần tóm tắt của bài báo. Từ đó đến các tấm bản đồ của chương này không còn xa: HMBC ra đời mười năm sau [@bax1986].
:::

## Ngày nay dùng ở đâu

Các bản ghi của chương này đến từ một bộ sưu tập dành cho những người nghiên cứu các phân tử nhỏ của sinh vật. Khi có người tìm thấy một tín hiệu lạ trong một dịch chiết thực vật, các tấm bản đồ của những chất đã biết là một chỗ để so sánh [@bmrb2026]. Với một hỗn hợp, tấm bản đồ giúp hai lần, vì hai chất nằm chồng lên nhau trên một trục thường tách xa nhau trên trục kia.

## Chương này dẫn đến đâu

Chương 11 lấy một cái lọ không có nhãn, và ở đó một tấm bản đồ thứ tư nói ai ở gần ai trong không gian. Chương 13 xét những cấu trúc đã được công bố với một sợi chỉ thừa. Trong Chương 14, một số hồ sơ có sẵn các tấm bản đồ, và bạn chọn mình có cần chúng không. Một cặp cú đẩy tạo ra trục thứ hai bằng cách nào là chuyện của tập P15.

## Những cuốn sách khác

Các tệp số liệu thô của cả hai chất được đọc tự do, và `fetch.py` trong bộ số liệu `bmrb-maps` cho thấy cách mở chúng bằng một chương trình ngắn. Nếu bạn thích tìm những thứ ẩn giấu, hãy lấy dải ở 1,28 ppm và viết quy tắc của riêng bạn để phân biệt một đốm giả với một đốm thật. Mục từ về phổ hai chiều trong Wikipedia có danh sách các tấm bản đồ dài hơn chương này [@wikipediatwodnmr2026].

## Cùng trao đổi

1. Một cái máy làm ba tấm bản đồ trong một đêm, và một chương trình đề nghị một cấu trúc từ chúng trong một giây. Bạn sẽ hỏi chương trình điều gì trước khi tin nó?
2. Trên bản đồ của linalool có hai đốm đi qua năm liên kết, và chúng tôi không giải thích được vì sao chúng cao như vậy. Một bản báo cáo có nên nêu chúng không, nếu cấu trúc không có gì đáng ngờ?

## Nguồn của các bản ghi {#sec:crs-credits}

*Linalool.* Bản ghi bmse001138 của BMRB, 100 mM trong CDCl₃, Bruker Avance III, 500 MHz. Người gửi: Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson và John Markley, ngày 17 tháng 2 năm 2016, <https://doi.org/10.13018/BMSE001138>.

*Vanillin.* Bản ghi bmse000597 của BMRB, bão hoà trong DMSO, Bruker DMX, 500 MHz. Người gửi: Francisca Jofre, Mark Anderson và John Markley, ngày 4 tháng 3 năm 2009, <https://doi.org/10.13018/BMSE000597>. Trong tệp COSY của nó, trục dọc bị kéo dài: các tín hiệu ở 3,84; 6,96 và 9,77 ppm đứng ở 3,41; 7,70 và 11,56 ppm, nên một ppm đã thành 1,374 ppm. Chúng tôi tự bỏ phần kéo dài ấy đi và chỉ đọc một điều từ tệp này, cặp 7,42 với 6,96. Hai đốm của cặp cao gấp 3356 và 2091 lần nhiễu.

Trang về chính sách số liệu nói rằng số liệu miễn phí, và không nêu giấy phép nào cho từng bản ghi. Chúng tôi lấy cả hai ngày 23 tháng 12 năm 2026. Chúng tôi chia các chiều cao cho nhiễu, bỏ dấu của chúng, bỏ mọi điểm ở gần nhiễu, rồi vẽ các đường nối những chỗ có cùng chiều cao. Với bản đồ COSY, trong mỗi cặp chỗ ở hai phía của đường chéo chúng tôi giữ chiều cao nhỏ hơn. Với các bản đồ HMBC và COSY của linalool, bản ghi không có danh sách đốm, còn với vanillin thì danh sách có hai đốm. Chúng tôi tự đọc những đốm khác, và chưa có ai khác kiểm tra những gì chúng tôi đọc. Các bảng nằm trong bộ số liệu `bmrb-maps`.
