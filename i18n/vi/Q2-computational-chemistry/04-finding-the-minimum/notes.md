---
title: Ghi chú
source: content/Q2-computational-chemistry/04-finding-the-minimum/notes.md
source_hash: "40d2f125"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn và số liệu

Các năng lượng, độ dốc và số sóng của phân tử lấy từ các lần chạy của chính chúng tôi với PySCF 2.15.1 [@sun2026]. Người đi bộ là chương trình geomeTRIC 1.1 [@geometricdocs2026]. Thư mục `walks` của Q2 giữ từng bước của từng chuyến đi, chương trình đã làm ra chúng và các số phiên bản. Những gì chương này nói về các tên, các vòng tròn tin cậy và các mốc đều lấy từ tài liệu hướng dẫn của geomeTRIC. Một chương trình khác có những con số khác ở đó.

Đứng sau mặt thử là một bài báo năm 1979 của Müller và Brown. Chúng tôi không có bài ấy. Hai mươi hằng số lấy từ một bài báo có in chúng [@pal2024], và chúng tôi đã kiểm tra thung lũng thấp nhất và con đèo cao của nó bằng chương trình của mình. Các chuyến đi trên mặt này, số bước đếm được và các màu của tấm bản đồ nằm trong thư mục `muller-brown`.

Độ dài đo được của năm phân tử hai nguyên tử lấy từ các bảng của Huber và Herzberg [@huberherzberg2026]. Độ dài của methane, carbon dioxide, nước và ammonia lấy từ một ngân hàng dữ liệu của NIST [@nistgeometry2022]. Với carbon dioxide, ngân hàng này không nói độ dài ấy có thuộc về điểm thấp nhất của đường cong hay không. Nếu không thì chênh vài phần mười picomét.

Bản kết quả không chịu đứng yên, bốn danh sách của @fig:min-check-minimum và đoạn phương pháp là do chúng tôi nghĩ ra. Cô gái đi bộ trên núi và ngôi làng của cô cũng vậy.

## Lịch sử

::: note {for=history}
Quy tắc của @alg:min-steepest thì cũ, còn chuyến đi biết học thì không. Bốn bài báo đứng sau cái tên BFGS đều ra năm 1970 [@wikipediabfgs2026]. Broyden, Fletcher, Goldfarb và Shanno đi đến cùng một quy tắc, mỗi người bằng một con đường khác. Chuyện như thế hay xảy ra khi thời điểm đã chín: lúc ấy máy tính đã giữ được một bảng số, nhưng một bảng độ cong thật vẫn còn quá đắt. Bản thân cái bảng có từ thế kỉ 19, và về sau được đặt theo tên của Ludwig Otto Hesse [@wikipediahessian2026].
:::

## Cho giáo viên

::: note {for=teachers}
Hãy bắt đầu bằng hoạt động của @lab:min-walk-in-fog, trước khi có ai mở sách. Nó mất một tiết. Thu các điểm kết thúc của mọi cặp lên bảng, và đừng nói cái nào đúng. Nếu hai cặp kết thúc ở hai thung lũng thì cả lớp đã tự tìm ra ý chính của @sec:min-valley-of-the-start. Chưa lớp nào làm thử, nên hãy kể cho chúng tôi nghe chuyện diễn ra thế nào.

Hãy để học sinh tranh luận về phân tử nước thẳng trước khi các em thấy đáp án. Chúng tôi cho rằng phần lớn sẽ chọn A. Câu hỏi "Nó nên gập về hướng nào?" thường mở được cánh cửa.

Nếu có sẵn máy tính thì một chuyến đi với chương trình thật rất hợp ở đây. Một phân tử nước chỉ mất vài giây. Hãy để mỗi học sinh gõ vào một chỗ xuất phát xấu khác nhau và gom các điểm kết thúc vào một bảng.
:::

## Một câu hỏi còn bỏ ngỏ

Không người đi bộ nào biết thung lũng nơi mình dừng có phải là thấp nhất không. Với một mặt có hai con số, bạn tô màu được cả tấm bản đồ. Với một phân tử ba mươi nguyên tử thì không ai làm được. Có dấu hiệu nào rẻ tiền, nhìn từ đáy một thung lũng, cho biết còn một thung lũng thấp hơn không? Chưa ai biết một dấu hiệu lúc nào cũng dùng được. Chương 7 có những dụng cụ tốt nhất hiện nay, và tất cả đều là những cách để bắt đầu lại.

## Đọc tiếp ở đâu

- Chương 5 đi tìm các con đèo, những chỗ có đúng một độ cong dưới không.
- Chương 6 tính nhiệt và entropy từ danh sách các số sóng.
- Chương 7 đi tìm mọi thung lũng của một phân tử có thể xoay.
- Tập F1, Chương 6, có cái bát và con đèo với hai biến (@thm:var-bowl-or-pass), và Chương 9 có các hướng chính (@thm:eig-spectral).
- Tập F5, Chương 5, có thung lũng giả của một phép khớp (@ex:cur-false-valleys). Đó là cùng một rắc rối trên một vùng đất khác.
