---
title: Ghi chú
source: content/Q2-computational-chemistry/02-the-map-of-methods/notes.md
source_hash: "592dc6a9"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Các năng lượng của cửa hàng, của tấm bản đồ của nước, của hai nguyên tử neon và của hai hình dạng của butane lấy từ CCCBDB, một cơ sở dữ liệu của NIST [@cccbdbenergy2022]. Chúng tôi chép chúng từ các trang của cơ sở dữ liệu này ngày 28 tháng 12 năm 2026, và tính các sai số từ đó. Chúng nằm trong thư mục `many-levels` của Tập Q2, cùng với chương trình đã làm ra các bảng. Trên những trang ấy, 6-31G* có 19 hàm cho nước, với sáu hàm loại d. Các chương trình của chúng tôi dùng năm và có 18.

Những lần chạy của chính chúng tôi là như sau. Các vòng của nước và các thời gian của HF cho nước nằm trong thư mục `water-ladder`. Các cú nâng của nước và hydrogen trong STO-3G nằm trong `few-lifts`; chương trình ở đó chỉ cần thư viện chuẩn của Python. Các thời gian của những mạch carbon nằm trong `small-field`. Các lần chạy HF cho nước và B3LYP cho các mạch dùng chương trình PySCF [@sun2026]. Năng lượng của nước với mọi định thức cho 13 hàm lấy từ thư mục `bonds-hf` của Tập Q1. Mọi thời gian đều đo trên một máy chủ đang làm cả việc khác, và chúng cho thấy cỡ độ lớn chứ không hơn.

Các năng lượng quy chiếu của mười lăm phản ứng lấy từ bộ W4-11 [@karton2011], còn khoảng chênh của butane lấy từ bộ ACONF. Chúng tôi lấy cả hai từ bộ sưu tập GMTKN55 [@goerigk2017]. Chúng tôi đã mở phần tóm tắt của bài báo năm 2017 và chỉ mở tên của bài báo năm 2011. Từ W4-11, chúng tôi lấy mười tám phân tử có mặt trong các phản ứng của mình.

Bài của Bursch và các đồng tác giả đã được đọc phần lớn [@bursch2022], bài của Liang và Head-Gordon đọc một phần [@liang2025]. Với các bài về B3LYP/6-31G* [@kruse2012], GFN2-xTB [@bannwarth2019], ωB97X-V [@mardirossian2014], ωB97X-D [@chai2008], D4 [@caldeweyher2019] và bài năm 1993 của Becke [@becke1993], chúng tôi đọc phần tóm tắt. Các hằng số của B3LYP và những lời về phiếm hàm chính xác lấy từ Wikipedia [@wikipediahybrid2026; @wikipediadft2026].

Người bán hàng và cửa hàng của ông là do chúng tôi nghĩ ra. Các thời gian trên những tấm thẻ của @lab:lev-cards-on-the-map và số liệu của những bài tập có nói rõ điều đó cũng vậy.

## Lịch sử

::: note {for=history}
Bài báo năm 1993 của Becke dài năm trang, và hỗn hợp trong đó có ba hằng số [@becke1993]. Công thức mà các chương trình gọi là B3LYP có những mảnh khác trong cùng một hỗn hợp, và người ta thường dẫn một bài báo năm 1994 cho nó [@stephens1994]. PBE có từ năm 1996 [@perdew1996], còn cái thang của các phiếm hàm đến từ tập bài của một hội nghị, in năm 2001 [@perdew2001].
:::

## Cho giáo viên

::: note {for=teachers}
Hoạt động của @lab:lev-cards-on-the-map không cần máy tính. Hãy cho hai nhóm trả tiền cho cùng năm đơn hàng, rồi so các lựa chọn của họ chứ không so các tổng. Đơn hàng thứ năm được đặt ra để thất bại. Chưa lớp nào làm thử.

@sec:lev-rounds có thể chia đôi: một nửa lớp cầm bút chì đi theo chương trình cho một ô của ma trận, nửa kia đọc các vòng được in ra và vẽ @fig:lev-rounds trên giấy logarit.
:::

## Một câu hỏi còn bỏ ngỏ

Có một phiếm hàm nào dùng được cho mọi thứ không? Các phép thử nói rằng phiếm hàm tốt nhất phụ thuộc vào câu hỏi, và một phiếm hàm tốt cho năng lượng có thể kém với các tính chất khác [@liang2025]. Người ta có thể khớp thêm hằng số, hoặc thêm điều kiện, hoặc để một mạng nơ-ron học quy tắc ấy từ những mật độ tốt. Con đường nào trong số này dẫn đến quy tắc chính xác, và có con đường nào dẫn đến đó không, thì chưa ai biết.

## Đọc tiếp ở đâu

- Chương 3 đi theo hướng còn lại của tấm bản đồ: các bộ hàm.
- Chương 5 thử các phương pháp cho một con đèo, và Chương 7 dùng những cái cổng cho các hình dạng.
- Chương 12 làm một phép thử như của chúng ta, ở cỡ lớn hơn.
- Tập Q3 nói về con đường hàm sóng, Tập Q4 về con đường mật độ, và Tập Q7 về lực hút tầm xa.
