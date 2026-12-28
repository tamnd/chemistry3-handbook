---
title: Ghi chú
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/notes.md
source_hash: "935e0519"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Lời khuyên bắt đầu từ mô hình chứ không từ phương pháp là của bài báo do Bursch, Mewes, Hansen và Grimme viết về cách làm việc tốt với các phiếm hàm mật độ [@bursch2022]. Chúng tôi đã đọc phần lớn bài ấy. Bài viết cho những người tính toán hằng ngày, đọc miễn phí, và là cuốn thứ hai rất hợp để đọc sau tập này.

Các năng lượng toàn phần của nước và của các nguyên tử là do chính chúng tôi chạy với PySCF 2.15.1 [@sun2026]. Chúng nằm trong thư mục `water-ladder` của Tập Q2 và `atoms-hf` của Tập Q1, mỗi thư mục có chương trình đã làm ra chúng. Con số ở trang đầu, −76,02677 $E_\mathrm{h}$, là một trong số đó. Cô bạn và tin nhắn của cô là do chúng tôi nghĩ ra. Năng lượng và các dao động của ethanol và dimethyl ether không phải của chúng tôi. Chúng lấy từ cơ sở dữ liệu CCCBDB của NIST [@cccbdbenergy2022], và thư mục `ethanol-and-ether` của Tập Q2 giữ những giá trị chúng tôi đã lấy, kèm một chương trình tính lại các khoảng chênh và nhiệt. Ba mức lí thuyết cho dạng gập, theo thứ tự trong bài, là MP2/cc-pVTZ, HF/6-31G* và B2PLYP/aug-cc-pVTZ. Số −155,0 $E_\mathrm{h}$ trong @fig:pln-gas-or-bottle là của B3LYP/cc-pVDZ.

Khoảng chênh giữa hai hình dạng của ethanol, 0,5 kJ/mol nghiêng về dạng thẳng, và tỉ lệ 62 % phân tử ở dạng gập đến từ những công trình cũ hơn dùng vi sóng và ánh sáng hồng ngoại. Chúng tôi lấy cả hai từ phần mở đầu của một bài báo năm 2022 [@nandi2022], và không mở các bài cũ hơn. Bạn có thể kiểm tra rằng hai con số ấy hợp nhau: hai dạng gập ở mức 0,5 kJ/mol cho 62 % ở 25 °C.

Enthalpy tạo thành của hai chất khí lấy từ các bảng của NIST [@nistethanolgas2026; @nistdimethylether2026]. Với ethanol, bảng có nhiều giá trị, và trung bình của chúng là −234 ± 2 kJ/mol.

## Lịch sử

::: note {for=history}
Năng lượng toàn phần của một phân tử từng là một giải thưởng lớn. Năm 1933, Hubert James và Albert Coolidge tính năng lượng của hydrogen với mười ba số hạng, khi chưa có máy tính điện tử nào [@jamescoolidge1933]. Tập Q1, Chương 11, có đường cong của họ. Với nước, một con số như của cô bạn ngày nay chỉ mất một giây. Thứ không nhanh lên được là câu hỏi. Giờ đây người ta có thể trả lời một nghìn câu hỏi tồi trong một đêm.
:::

## Cho giáo viên

::: note {for=teachers}
Hoạt động của @lab:pln-write-the-plan không cần máy tính, và chúng tôi sẽ đặt nó *trước* giờ học đầu tiên với chương trình. Hãy cho các cặp đổi trang giấy cho nhau, rồi gom các lỗ hổng lên bảng theo từng phần. Chúng tôi đoán phần 3 và phần 5 có nhiều lỗ hổng nhất. Chưa lớp nào làm thử.

Một cách mở đầu ngắn cho tiết học: viết "−76,02677" lên bảng, không nói lời nào, rồi chờ. Ghi lại mọi câu hỏi được nêu ra. Khi đủ bảy câu, hãy mở sách ở @fig:pln-opening.
:::

## Một câu hỏi còn bỏ ngỏ

Sai số của một phép tính cho *một* phân tử chưa ai đo là bao nhiêu? Chương này dùng sai số thường gặp của một phương pháp, tức là trung bình trên nhiều phân tử. Nhưng phân tử của bạn không phải là trung bình. Sẽ tốt biết mấy nếu chương trình in ra thanh sai số của chính nó, cho phân tử này và cho câu hỏi này. Một ý tưởng là chạy nhiều phiếm hàm hơi khác nhau rồi nhìn xem kết quả trải rộng ra sao. Một ý tưởng khác là khớp những sai số đã biết. Một thanh sai số như vậy có trung thực với một phân tử khác hẳn mọi phân tử còn lại hay không thì chưa ngã ngũ. Chương 12 quay lại chuyện này.

## Đọc tiếp ở đâu

- Chương 2 có bảng giá: một phương pháp tốn bao nhiêu, và đổi lại bạn nhận sai số cỡ nào.
- Chương 3 nói về những bộ hàm có cái tên kì lạ, và vì sao "aug" lại tốt cho moment lưỡng cực đến thế.
- Tập O3, Chương 13, nói về cái mặt mà mọi điểm này nằm trên đó (@def:dyn-surface).
- Tập P3 có con đường từ một năng lượng Gibbs đến một hằng số (@sec:ext-factor).
