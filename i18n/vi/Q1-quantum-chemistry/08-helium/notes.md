---
title: Ghi chú
source: content/Q1-quantum-chemistry/08-helium/notes.md
source_hash: 8a62784e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1929, Egil Hylleraas công bố bài "Neue Berechnung der Energie des Heliums im Grundzustande, sowie des tiefsten Terms von Ortho-Helium", nghĩa là "một phép tính mới về năng lượng của helium ở trạng thái cơ bản, và về mức thấp nhất của ortho-helium" [@hylleraas1929]. Chúng tôi biết nhan đề chứ không biết nội dung. Các hàm có khoảng cách $r_{12}$ mang tên ông. Năm 1958, C. L. Pekeris công bố bài "Ground State of Two-Electron Atoms", "trạng thái cơ bản của các nguyên tử có hai electron" [@pekeris1958], và ở đây chúng tôi cũng chỉ biết nhan đề. Vậy là 29 năm sau, vẫn nguyên tử nhỏ ấy còn đáng để người ta nghiên cứu tiếp.
:::

::: note {for=history}
Cũng trong năm 1929, Hans Bethe nêu ý kiến rằng một nguyên tử hydrogen có thể giữ electron thứ hai [@milosevic2016]. Mười năm sau, Rupert Wildt nêu ý kiến rằng ion này làm khí của mặt trời không cho ánh sáng đi qua [@bhatia2020]. Bước thứ nhất là một phép tính về một ion mà không ai cho vào bình được. Bước thứ hai nói về ánh sáng trên bàn học của bạn.
:::

::: note {for=history}
Hàm có hai kích thước giữ được H⁻ mang tên Chandrasekhar. Các giá trị của ông là $a = 1{,}03925$ và $b = 0{,}28309$ [@milosevic2016], và phép tính của chúng tôi cũng cho như vậy.
:::

## Các con số của chúng tôi

Trong chương này, mọi năng lượng không ghi nguồn là do chúng tôi tự tính. Các hàm có một kích thước, có hai kích thước và có một số hạng theo $r_{12}$ được tính bằng các tích phân chính xác. 50 số hạng kia là tích các luỹ thừa của $r_1 + r_2$, $(r_1 - r_2)^2$ và $r_{12}$, đứng trước một hàm mũ. Năng lượng của hàm này không còn thay đổi ở chữ số thập phân thứ sáu khi thêm số hạng. Với tích tốt nhất, chúng tôi đã dùng nhiều hàm mũ có kích thước khác nhau cho một electron. Giá trị −2,8790 cho kiểu trong và ngoài chỉ có các số hạng theo $r_1 + r_2$ và $(r_1 - r_2)^2$. Các cái giá nằm trong bộ số liệu `helium-like-ions`.

## Một câu hỏi còn mở

Người ta chưa biết hàm sóng chính xác của helium dưới dạng một công thức, và chúng tôi không thể nói rằng công thức ấy không có. Với năng lượng thì điều đó không còn quan trọng. Với việc *hiểu* thì có. Mỗi phương pháp trong cuốn sách này phải quyết định nó theo dõi bao nhiêu phần của việc các electron tránh nhau, và nó trả gì cho việc đó. Với hai electron, bạn theo dõi được tất cả. Với năm mươi thì không, và được phép bỏ qua phần nào là một câu hỏi mà ngày nay người ta vẫn đang nghiên cứu.

## Đi tiếp đến đâu

Chương 9 biến bước thứ nhất thành một phương pháp và tính xem một nguyên tử mềm đến mức nào. Chương 11 đặt hai electron lên hai hạt nhân. Chương 13 tìm tích tốt nhất cho một số electron bất kì. Chương 14 trở lại với 1,14 eV mà tích tốt nhất còn thiếu. Các hàm có $r_{12}$ cho những phân tử thật là một đề tài của Q3. Sự che chắn cho mọi nguyên tử, bằng quy tắc và không có tích phân, nằm trong P1 (@mod:pul-effective-charge).

## Để trò chuyện

1. Ta đã cố ý bỏ lực đẩy ra và được một con số sai rất xa. Việc ấy có phí thời gian không?
2. "Mỗi electron chuyển động trong đám mây trung bình của electron kia." Phần nào của câu này đúng với nguyên tử, và phần nào chỉ đúng với một tích?
3. Khi nào một công thức tốt hơn một danh sách 50 con số, và khi nào thì ngược lại?

Và một việc để làm cho người khác xem. Hãy vẽ một cái bàn tròn có tám ghế, rồi đánh số các ghế. Hai người bạn, mỗi người bí mật viết ra một ghế, mười lần. Họ muốn những ghế cạnh cửa sổ, và họ không muốn ngồi cạnh nhau. Lần đầu, mỗi người viết mà không nói lời nào với người kia. Sau đó họ được nói chuyện trước mỗi lượt. Hãy so hai danh sách, và hỏi xem danh sách nào có thể mô tả bằng một tích của hai xác suất.
