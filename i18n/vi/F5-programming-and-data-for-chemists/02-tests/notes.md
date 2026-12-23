---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/02-tests/notes.md
source_hash: 80600f79
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Hai câu chuyện ở @sec:tst-files và @sec:tst-sign được kể theo lời của chính những người tìm ra lỗi. Với câu chuyện thứ nhất, chúng tôi đã đọc bài báo năm 2019 trong một bản mở [@bhandari2019]. Các chương trình mới đi cùng bài báo nằm trong một tệp thứ hai, và chúng tôi chưa mở tệp ấy. Với câu chuyện thứ hai, chúng tôi đã đọc thông báo mà các tác giả dùng để rút lại một bài báo của họ [@machang2007]. Trong chương, chúng tôi không nêu tên họ. Họ đã làm điều nên làm, và tên của họ có trong thông báo.

Ý tưởng so hai câu trả lời của một chương trình với nhau, khi không biết câu trả lời nào đúng, có một cái tên trong giới kiểm thử phần mềm: *metamorphic testing*. Một bài báo năm 2009 đã đem nó đến các chương trình cho sinh học [@chen2009]. Chúng tôi chỉ đọc phần tóm tắt của bài ấy. Chúng tôi không kể ai là người đầu tiên cố ý cài lỗi, vì chúng tôi chưa tìm những bài báo đầu tiên.
:::

## Dành cho thầy cô

::: note {for=teachers}
Hãy bắt đầu từ những cái đèn. Cho cả lớp bỏ phiếu xem trong tám bản sao có bao nhiêu bản qua được với nước, và ghi số phiếu lên bảng. Rồi đưa mỗi cặp một công thức trong @fig:tst-against cùng danh sách các lỗi. Sau mười phút, cả lớp có toàn bộ cái bảng, và không ai cần máy tính.

Trên giấy, @lab:tst-hunt-eight-bugs mất chừng bằng một ván bài. Người đóng vai bản sao sai học được nhiều hơn người hỏi, vì em ấy phải làm theo một quy tắc sai mà không được sửa nó. Chưa có người nào làm thử bài thực hành này.

Ý nghĩ đầu tiên cần để ý là "nó chạy với ví dụ của em, vậy nó chạy". Đừng tranh luận với ý nghĩ ấy. Hãy hỏi: "Ví dụ của em sẽ làm lộ lỗi nào?" Ý nghĩ thứ hai là dung sai cứ rộng dần cho đến khi đèn xanh (@pit:tst-widen).

Nếu tiết học ngắn, hãy lấy @sec:tst-table và @sec:tst-plant. Lớp nào không học lập trình thì bỏ qua được mọi đoạn mã. @sec:tst-gaps và @sec:tst-too-large dành cho những em sẽ tự viết chương trình.
:::

## Các con số lấy từ đâu

- *Kết quả in ra.* Mọi kết quả của chương trình là từ những lần chạy các tệp trong `examples/F5`, với Go 1.26.5 trên Linux. Điều này đúng cho các dấu chéo trong @fig:tst-against, cho 24 lỗi cài vào, cho các đèn đỏ và cho cái bảng trong @exr:tst-above-twenty.
- *Lần thứ hai.* Bảng của chín bài kiểm thử đã được làm lại một lần nữa bằng một bộ phân tích cú pháp thứ hai, viết theo cách khác và bằng ngôn ngữ khác. Nó có cũng tám lỗi ấy, và nó cho cũng những dấu chéo ấy. Các con số khác trong các mục và trong lời giải cũng đã được tính lại bằng ngôn ngữ đó.
- *Khối lượng.* Giá trị ngắn của các nguyên tử khối chuẩn, như ở Chương 1.
- *Điều Go hứa.* Hằng là chính xác, và một số nguyên lộn vòng mà không báo lỗi: hai điều này ghi trong bản đặc tả của ngôn ngữ [@gospec2026].
- *Bảng tính.* Các con số trong @mis:tst-i-looked là từ một bài báo mà trong đó Raymond Panko gộp nhiều nghiên cứu lại, của ông và của người khác [@panko2016]. Các nghiên cứu không cùng một loại, và trong một số nghiên cứu có ít ô sai hơn.
- *Tự đặt ra.* Tám bản sao và các lỗi của chúng, sáu hình dạng trong @fig:tst-files, thứ thuốc, miếng đồng thau trên cân, mọi người bạn và đồng nghiệp, và người sinh viên đổi chỗ hai chữ số.

## Từ đây đi tiếp

Từ bây giờ, chương trình nào trong tập sách này cũng đi cùng các bài kiểm thử, và bạn đánh giá được chúng. Ở Chương 3, một tệp từ máy đo là đầu vào sai. Ở Chương 5, một đường cong tính ra được so với các điểm đo được, và ở đó gần có nghĩa khác. Ở Chương 8, một chương trình theo dõi một phản ứng, và tổng các lượng chất phải giữ nguyên. Chương 13 làm lại công việc của người khác, và ở đó hai câu chuyện của chương này trở lại.

## Cùng trao đổi

1. Một chương trình chưa bao giờ có đèn đỏ. Điều đó làm bạn tin nó hơn hay ít tin hơn?
2. Hai nhóm đã kể cho mọi người về một lỗi trong công việc của chính mình. Họ đã mất gì? Nếu họ im lặng thì những người khác đã mất gì?
3. Bạn sẽ kiểm thử một cuốn sách dạy nấu ăn thế nào? Đâu là nước của nó, và đâu là dấu ngoặc của nó?
