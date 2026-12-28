---
title: Ghi chú
source: content/Q2-computational-chemistry/08-water-around-it/notes.md
source_hash: "6ddfa2b1"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Các năng lượng Gibbs hydrat hoá đo được lấy từ FreeSolv, một bộ số liệu có giấy phép mở [@freesolvfile2017; @mobley2014]. Các giá trị tính ra ở @sec:sur-table lấy từ cùng tệp ấy. Tệp nêu tên trường lực GAFF cho chúng, và cái hộp đầy nước chuyển động. Thư mục `hydration-12` của Q2 giữ 24 con số mà chúng tôi lấy, tính bằng kJ/mol. Các lần chạy của chúng tôi bằng PySCF [@sun2026] cho môi trường trơn, các cụm, phản ứng và alanine chưa kết thúc, và @rem:sur-to-come nói những gì sẽ đến từ chúng. Các bán kính của SMD và số điểm trên một quả cầu được đọc từ mã nguồn của chương trình này.

Tệp không nêu trạng thái chuẩn của các năng lượng. Chúng tôi tìm ra nó bằng hàng của benzene và một hằng số từ một bộ số liệu khác [@sander2023], như trong bài đã cho thấy.

Các giá trị đã công bố cho các ion lấy từ một bài báo in hai bộ số liệu cạnh nhau [@joung2008]. Chúng tôi không có trong tay chính hai bộ ấy. Bán kính các ion là của Shannon, lấy từ một tệp đi kèm một chương trình mở [@shannon1976; @shannonpymatgen2023].

Những gì chúng tôi nói về mô hình SMD, 2821 giá trị và các sai số của nó, lấy từ đoạn ngắn ở đầu bài báo [@marenich2009]. Chúng tôi chưa đọc phần còn lại. Ngọn đồi của phản ứng trong nước, cái hộp 740 phân tử và giá của nó lấy từ một bài báo mở năm 2019 [@tiradorives2019], còn ngọn đồi trong pha khí lấy từ một bài báo năm 2001 [@parthiban2001].

Đoạn phương pháp ở @exr:sur-methods-paragraph và mô hình dung môi ở @exr:sur-never-met là do chúng tôi nghĩ ra.

## Lịch sử

::: note {for=history}
Năm 1920, chưa ai có một hình ảnh tốt về phân tử nước. Max Born cần năng lượng của các ion trong nước, và ông dùng những gì mình có: định luật Coulomb và một con số cho cả khối chất lỏng. Chúng tôi chưa thấy bài báo của ông, và đó là một chỗ hổng của chương này. Quả cầu của ông vẫn còn nằm trong các chương trình ngày nay. Chúng khoét một lỗ hổng tốt hơn, và tính các điện tích thay vì đoán. Nhưng chúng dùng vẫn con số một nửa ấy và vẫn $1 - 1/\varepsilon_\mathrm{r}$ ấy, hoặc một thứ gần như thế.
:::

## Cho giáo viên

::: note {for=teachers}
Hãy cho lớp bỏ phiếu ở phần dự đoán và ghi ba con số lên bảng. Chúng tôi chờ đợi là đa số chọn A. Đừng sửa. Hãy để lớp tính phần lợi cho 2, 10 và 78 ở @ex:sur-chloride, và cuộc bỏ phiếu tự trả lời.

Bài thực hành @lab:sur-ball-with-a-calculator hợp với từng cặp: một người lập quy tắc, người kia giữ các giá trị đã công bố và chỉ đưa ra khi dự báo đã nằm trên giấy. Điểm chính là ở nghi thức nhỏ ấy. Chưa lớp nào làm thử, vì vậy hãy kể cho chúng tôi biết nó diễn ra thế nào.

Một rắc rối hay gặp là cái dấu. "Nước nâng ngọn đèo lên" nghe đúng mà không dẫn đến đâu. Hãy vẽ cả hai đường cong từ cùng một số không, hai chất phản ứng tự do trong pha khí, và hỏi đầu nào hạ xuống nhiều hơn.
:::

## Một câu hỏi còn bỏ ngỏ

Một môi trường trơn còn đúng đến kích thước nhỏ nào? Một phân tử nước thì không trơn, một cốc nước thì trơn. Ở đâu đó giữa hai thứ ấy, một con số cho cả khối chất lỏng bắt đầu có nghĩa. Chúng tôi không biết quy tắc đơn giản nào cho chỗ xảy ra điều này mà một chương trình có thể dùng cho mọi phân tử. Các chương trình ngày nay đặt ranh giới ngay ở thành và sửa phần còn lại bằng những con số được khớp.

## Đọc tiếp ở đâu

- Chương 9 cho các phân tử nước những điện tích cố định và lò xo, để máy tính làm cho cả một cái hộp đầy nước chuyển động.
- Chương 12 tháo rời các giá trị hydrat hoá đo được, và chỉ cách đặt một khoảng trung thực cho giá trị tiếp theo.
- O3, Chương 11, có những chiếc đồng hồ cho thấy dung môi đang làm việc (@sec:ipr-eight-clocks).
- Q5 đổ đầy cái hộp và lấy các trung bình.
