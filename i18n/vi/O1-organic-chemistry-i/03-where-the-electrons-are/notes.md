---
title: Ghi chú
source: content/O1-organic-chemistry-i/03-where-the-electrons-are/notes.md
source_hash: 83f5557c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số từ đâu ra

Gần hết các giá trị $\mathrm{p}K_\mathrm{a}$ của chương này lấy từ bảng số mà IUPAC làm từ ba tập bảng in [@iupac2026]. Ở đó mỗi giá trị có một bản ghi, với phương pháp, nhiệt độ và phần lớn có một lời về việc nó tốt đến đâu. Chúng tôi lấy giá trị có lời khen tốt nhất, và bộ số liệu `acids-o1` ghi tên từng bản ghi. Với một số acid, bảng có nhiều giá trị, và chúng lệch nhau vài phần trăm đơn vị, hoặc vài phần mười với những acid yếu nhất.

Các giá trị trên 20 thuộc một loại khác. Không ai đo được chúng trong nước, vì chính nước sẽ phản ứng trước. Chúng đến từ những chuỗi so sánh trong các chất lỏng khác, và các sách khác nhau in những con số khác nhau. Trong chương này, không có gì phụ thuộc vào giá trị chính xác.

Các bản đồ điện tích đến từ một phép tính mà chúng tôi làm cho tập này với chương trình miễn phí PySCF [@sun2026]. Nó cho trường điện quanh một phân tử. Sau đó, người ta đặt những điện tích nhỏ lên các nguyên tử sao cho chúng tạo ra cùng trường ấy, gần đúng nhất có thể. Những điện tích như vậy là một cách để viết một đám mây thành một danh sách con số, và cách khác thì cho con số khác. Bộ số liệu `charges-o1` có tất cả, cùng với các moment lưỡng cực để kiểm tra. Cũng những màu ấy, với cùng thang màu, sẽ trở lại ở Chương 8 và Chương 13.

## Một câu chuyện đang được viết lại

Sách giáo khoa nào cũng kể hiệu ứng cảm ứng như chương này kể ở phần thứ hai: các nguyên tử tham kéo electron qua các liên kết. Những con số ủng hộ nó đã nằm trong các bảng từ nhiều chục năm. Điều mới là bây giờ người ta tính được điện tích trên các nguyên tử, và đo rất cẩn thận xem nước làm gì. Thế là câu chuyện có những lỗ thủng. Nghiên cứu năm 2025 mà chúng tôi dùng hỏi ngay trong tên bài rằng có phải sách giáo khoa của chúng ta sai không [@johnson2025]. Đó là một câu hỏi công bằng, và nó còn để ngỏ. Nếu bạn học hoá, một ngày nào đó bạn có thể đọc được câu trả lời, hoặc tự tìm ra nó.

## Chương này dẫn đến đâu

Chương 4 vẽ các mũi tên từ chỗ giàu đến chỗ nghèo. Trong Chương 8, một ion âm gặp vùng xanh ở phía sau nguyên tử carbon của một haloalkane, và những thứ giữ điện tích cho bạn biết nhóm nào rời đi dễ. Trong Chương 10, vùng đỏ nhạt của ethene có khách đến thăm. Chương 11 dùng ion của ethyne để làm những mạch dài hơn. Và hydrogen bên cạnh nhóm C=O, với giá trị 19,3, mở ra cả một thế giới trong Tập O2.

## Các sách khác

Sách giáo khoa miễn phí của Flowers và các tác giả khác có một chương về acid và base bắt đầu sớm hơn chương này và đi chậm hơn [@flowers2019]. Bảng của Hans Reich có nhiều acid hơn hẳn, trong nước và trong một chất lỏng khác, và nêu bài báo đầu tiên cho mỗi acid [@reich2024]. Bảng ấy cũng đọc được miễn phí. Chúng tôi không lấy bài tập nào từ đó.

## Hãy trò chuyện

1. Một người bạn nói: "Quy tắc có ngoại lệ thì không phải là quy tắc." @law:whe-stable-anion có đáng học không? Không có nó thì bạn sẽ làm gì?
2. Hình ảnh lực kéo dọc theo mạch đoán trước đúng thứ tự của các acid, mà nó có thể sai về các electron. Thầy cô có còn được dạy nó không? Khi dạy thì nên nói thêm điều gì?
3. Nguyên tử oxygen thì "tham", proton thì "xuống dốc", còn điện tích thì có "hai nhà". Những từ như thế ngắn và dễ nhớ. Chương này đã dùng những từ nào, và từ nào có thể dẫn bạn đến một câu trả lời sai?
