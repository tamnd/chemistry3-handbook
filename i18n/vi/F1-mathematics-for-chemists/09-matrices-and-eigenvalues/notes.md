---
title: Ghi chú
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/notes.md
source_hash: bfdbd80d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

Glucose của chương này đã được đo từ lâu. Năm 1917, Hudson và Dale công bố hai dạng của nó biến thành nhau trong nước nhanh đến mức nào, ở nhiều nhiệt độ [@hudson1917]. Họ có một con số cho nhịp độ, và đó là tổng của hai chiều, như trong @exr:eig-there-and-back. Một cái bình có nhiều phản ứng là một bảng có nhiều hàng. Năm 1962, James Wei và Charles Prater viết gần hai trăm trang về cấu trúc của những hệ như thế [@wei1962]. Chúng tôi chỉ thấy nhan đề và bản ghi thư mục của công trình, nên không thể kể họ đã làm ra sao. Có lẽ thư viện của bạn có nó.

## Một câu hỏi còn để ngỏ

Mỗi liên kết một lò xo thì cho 2552 cm⁻¹ thay vì 2349. Hằng số thứ hai giữa hai liên kết sửa được chỗ này, nhưng ta phải thêm một ẩn nữa. Nó là một sự thật về các electron, hay là một miếng vá cho chuyện khác? Liên kết thật không kéo lại đúng tỉ lệ với độ dãn, và một phân tử thật không bao giờ đứng yên, kể cả ở trạng thái thấp nhất. Cả hai điều đều làm các con số thay đổi một chút, và hằng số thứ hai của chúng ta nuốt hết vào nó. Các đồng vị trong phần bài tập không phân xử được, vì ở đó hằng số bị giản ước. Bạn sẽ đo cái gì?

## Đi tiếp về đâu

Chương 10 cộng các sóng lại rồi tách chúng ra, bằng cái bóng trên những mũi tên có hàng nghìn thành phần. Tập Q1 hỏi về các mức của nguyên tử và phân tử, và ở đó giá trị riêng chính là năng lượng. Tập ấy cũng cho thấy sự ghép $\beta$ từ đâu mà có, và việc các orbital chồng lên nhau thay đổi điều gì. Tập F7 tìm các mũi tên của một phân tử từ sự đối xứng của nó, không cần định thức. Trong Tập O1, các mức của vòng và chuỗi quyết định những phân tử nào dễ tạo ra.

## Những cuốn sách khác

Khoá học đại số tuyến tính của Gilbert Strang có miễn phí trên các trang của MIT [@strang2010]. Theo lịch của khoá, bài 21 nói về giá trị riêng, bài 23 về những bảng dẫn từ bước này sang bước khác, và bài 27 về ma trận đối xứng. Chúng tôi đã đọc trang giới thiệu và lịch học, chưa xem các bài giảng. Các chứng minh thuộc về Math 3.0, và tập math3:A1 dự kiến sẽ có định lí của @sec:eig-symmetric.

Có những công trình nghiên cứu về cách người học tiếp cận chủ đề này. Một công trình là của Michael Thomas và Sepideh Stewart, về ba cách nghĩ về vectơ riêng [@thomas2011]. Một công trình khác là của Megan Wawro, Kevin Watson và Michelle Zandieh, về các tổng của vectơ riêng [@wawro2019]. Chúng tôi chỉ đọc nhan đề, và không lấy kết quả nào từ đó.

## Cùng nhau bàn luận

1. "2349 là liên kết C=O của carbon dioxide." Trong nhiều danh sách, bạn gặp những dòng như thế. Dòng ấy có ích ở chỗ nào, và sai ở chỗ nào?
2. Một công ty nói rằng quy trình của họ có mười phản ứng, và họ đã đo cả mười hằng số. Bạn được hỏi một con số. Bạn hỏi con số nào, nếu muốn biết khi nào một mẻ thì xong?
3. Cùng một bảng mô tả hai con lắc và hai orbital. Như thế có phải là electron dao động giữa hai nguyên tử như một con lắc không? Phần nào của sự so sánh này bạn muốn giữ lại?

Và một thứ để cho người khác xem, trên giấy. Hãy viết các hàng (2; 1) và (1; 2) lên một tờ giấy, và để một người bạn chọn một mũi tên bất kì có hai con số nhỏ. Cho nó đi qua cái bảng năm lần, và mỗi lần vẽ kết quả ngắn lại một chút để vừa tờ giấy. Rồi hỏi sau một trăm lần nó sẽ chỉ về đâu, và để người bạn thử một điểm xuất phát khác.
