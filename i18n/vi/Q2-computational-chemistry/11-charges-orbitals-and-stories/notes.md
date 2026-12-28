---
title: Ghi chú
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/notes.md
source_hash: "07395293"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Robert Mulliken đưa ra quy tắc chia đôi năm 1955, trong bài đầu tiên của một loạt bài báo về việc đếm electron trong các orbital phân tử [@mulliken1955]. Tên của năm quy tắc trong chương này đến từ các bài báo giữa năm 1950 và năm 2013. Chúng tôi chỉ mở được phần tóm tắt của bài mới nhất. Với bốn bài cũ hơn, chúng tôi biết các tựa đề và những gì các bài báo về sau nói về chúng.
:::

::: note {for=history}
Vào những năm ấy, bộ hàm của một chương trình còn nhỏ. Với một hàm cho mỗi orbital của một nguyên tử, câu hỏi "hàm này thuộc về nguyên tử nào?" có một câu trả lời tốt. Rắc rối bắt đầu khi các bộ hàm lớn lên. Quy tắc vẫn như cũ, còn thứ mà nó đếm thì đã khác.
:::

## Các con số của chúng tôi

*Các lần chạy.* Mọi điện tích, moment lưỡng cực và mức không ghi nguồn là của chính chúng tôi, trong `data/Q2/charges-3`, cùng với chương trình đã làm ra chúng. Hình dạng là cực tiểu của B3LYP/6-31G*. Các moment lưỡng cực và điện tích thuộc về hình dạng này chứ không thuộc về hình dạng đo được.

*Những gì chưa xong.* Vào ngày 28 tháng 12 năm 2026, thư mục có các bảng của ba lần chạy trong số 29, tất cả đều cho nước. Nước trong def2-TZVP và aug-cc-pVTZ còn chưa đến. Cũng chưa đến là methanol, formaldehyde, ammonia, dimethyl ether, acetone, propane và butane, ánh sáng mà ba phân tử hấp thụ, các đám mây trong một bộ lớn và điện thế trên các bức tường. Những chỗ ấy trong bài đã được đánh dấu.

*Các con số của người khác.* Các điện tích trong chín bộ hàm, các mức của mười phân tử và các khoảng chênh là từ CCCBDB, một bộ sưu tập của NIST [@cccbdbcharges2022; @cccbdblevels2022]. Chúng tôi chép chúng vào `data/Q2/levels-and-charges`. Mỗi con số ở hình dạng mà chính phương pháp và bộ hàm của nó tìm ra. Với 6-31G\* và B3LYP, đó cũng là hình dạng của chúng tôi, thế mà điện tích của oxygen ở đó là −0,774 còn trong lần chạy của chúng tôi là −0,794. Chương trình của chúng tôi dùng năm hàm d trên một nguyên tử. Có những chương trình dùng sáu hàm với bộ này. Chúng tôi chưa thử xem điều đó có giải thích được chỗ khác nhau hay không.

*Các quy tắc trong chương trình của chúng tôi.* Các tên "Mulliken" và "Löwdin" có nghĩa đúng như bài viết nói. Với "nội tại", bộ nhỏ là bộ mà PySCF mang theo. Với "Hirshfeld", các nguyên tử tự do đến từ Hartree-Fock trong cùng bộ hàm, với các electron trải đều theo mọi hướng. Những chương trình khác lấy những nguyên tử tự do khác, và các điện tích của chúng có thể khác ở chữ số thứ hai. Với "trường", chúng tôi lấy bốn bức tường ở 1,4; 1,6; 1,8 và 2,0 lần kích thước của các nguyên tử, và giữ tổng các điện tích bằng không. Chúng tôi không thêm quy tắc nào kéo các điện tích về phía số không, như nhiều trường lực vẫn làm.

*Các orbital của nước.* Các hình ở Mục 5 là từ Hartree-Fock với bộ nhỏ nhất, STO-3G. Chúng cho thấy ý tưởng, và các mức của chúng cách xa các vạch đo được. Các bản đồ của mật độ cũng đến từ các orbital ấy. Để xoay sang các liên kết và cặp electron riêng, chúng tôi dùng một chương trình ngắn của mình với quy tắc Boys. Hai bức tranh cho cùng một ma trận mật độ đến bốn chữ số, và `fetch.py --check` kiểm tra điều này.

*Những gì chưa ai làm.* Chưa có người nào làm hai bài thực hành. Các con số trong đó đến từ một chương trình. Chưa có ai lặp lại các lần chạy của chúng tôi bằng một chương trình khác.

## Một câu hỏi còn bỏ ngỏ

Các quy tắc không đồng ý về một con số. Chúng có đồng ý về một thứ tự không? Nếu bạn lấy 100 phân tử và hỏi phân tử nào có nguyên tử oxygen âm nhất, năm quy tắc sẽ cho năm danh sách hay một danh sách? Các nghiên cứu với hàng nghìn phân tử xem xét những xu hướng như thế, và có những tác giả tìm quy tắc đồng ý nhất với mọi quy tắc khác [@manz2020]. Quy tắc ở giữa có phải là quy tắc tốt nhất không? Trung bình của các ý kiến vẫn là một ý kiến.

## Chương này dẫn đến đâu

Tập Q4 cắt mật độ bằng chính các ngọn đồi và thung lũng của nó. Tập Q7 cắt *năng lượng* giữa hai phân tử thành các phần, và ở đó cuộc tranh cãi ấy lại trở về. Các Tập O3 và O18 dùng các orbital để nói về phản ứng. Chương 12 xem một phép thử cũng cần đến một lựa chọn, và Chương 13 có một hộp nước mang các điện tích.

## Các sách khác

Tập S14 giải thích vì sao oxygen kéo mạnh hơn carbon. Tập P1, Chương 11 có moment lưỡng cực từ hai điện tích, và Tập Q1, Chương 14 hỏi một orbital là gì.

## Hãy trò chuyện

1. Hai nhóm công bố điện tích của cùng một nguyên tử, −0,45 và −0,82. Một nhà báo viết: "Các nhà khoa học bất đồng." Họ có bất đồng không?
2. Số dân của một thành phố cũng phụ thuộc vào một quy tắc. Bạn biết những quy tắc nào? Bạn có nói rằng con số ấy "không có thật" không?
3. Một hình về điện thế được đưa vào sách giáo khoa. Màu đỏ và màu xanh có sắc mạnh nhất trong hộp màu. Bạn sẽ đổi điều gì?

Và một việc để làm. Hãy tìm một bài báo hay một trang có các điện tích của nguyên tử. Hãy tìm quy tắc, phương pháp và bộ hàm. Rồi tìm trong bài một câu dùng các điện tích làm lí do. Câu ấy có sống sót với một quy tắc khác không? Hãy kể cho ai đó nghe bạn đã tìm thấy gì.
