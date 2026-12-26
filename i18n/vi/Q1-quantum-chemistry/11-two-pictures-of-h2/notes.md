---
title: Ghi chú
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/notes.md
source_hash: 85fa3a2d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Walter Heitler và Fritz London tìm ra hàm của mình ở Zurich vào mùa hè năm 1927 [@heitler1927; @shaik2021]. Từ năm 1928, Friedrich Hund và Robert Mulliken đặt nền cho các orbital của phân tử, và năm 1929 John Lennard-Jones viết chúng thành tổng của các hàm nguyên tử. Cái tên "molecular orbital theory" (thuyết orbital phân tử) có từ năm 1932. Vậy hai cuốn sách gần như cùng tuổi.
:::

Trong một thời gian dài, các cặp electron dẫn trước. Linus Pauling đã biến chúng thành một ngôn ngữ cho toàn bộ hoá học, và ngôn ngữ ấy hợp với những vạch mà dù sao các nhà hoá học cũng đã vẽ. Từ những năm 1950, các orbital thắng thế, vì người ta viết được chương trình cho chúng, và chúng cho các mức mà ánh sáng nhìn thấy [@shaik2021]. Việc hai bức tranh thành một sau một lần trộn thì người ta đã biết từ sớm. Những cách sửa của các năm đầu tiên chính là những cách của chương này: nguyên tử có kích thước tốt nhất, các số hạng ion, và những hàm nghiêng sang bên kia.

(Chúng tôi đã đọc nhiều phần của bài báo năm 2021 kể lại lịch sử này. Tác giả là ba nhà lí thuyết làm việc với liên kết hoá trị. Với bài báo năm 1927, chúng tôi chỉ thấy tên bài.)

## Các con số đến từ đâu

Năng lượng của năm hàm là do chúng tôi tự tính. Mọi diện tích của các hàm $\mathrm{e}^{-\zeta r}$ ở hai nguyên tử đều có công thức gọn, và một chương trình ngắn trong thư mục dữ liệu của chương dùng các công thức ấy. Hai phép kiểm tra nói rằng nó đúng. Chương trình tính một số diện tích theo cách thứ hai, bằng cách cộng những mẩu không gian nhỏ. Và một bài báo năm 2015 có cùng độ dài và cùng độ sâu cho nguyên tử giữ nguyên có số hạng ion, 88,4 pm và 311,6 kJ/mol [@sax2015]. Của chúng tôi là 88,3 pm và 311,5 kJ/mol.

Các bước trong @fig:pic-missing và phép đếm theo hai nửa với "hàm tốt nhất của chúng tôi" đến từ một chương trình thứ hai có nhiều hàm ở mỗi nguyên tử. Năng lượng tốt nhất của nó nằm cao hơn đường cong đã biết 0,02 eV.

Đường cong đã biết là của Pachucki [@pachucki2010], và Tập P1 cũng dùng nó. Năng lượng ion hoá của hydrogen lấy từ các bảng của NIST [@kramida2024], và phần một nguyên tử được lợi khi có thêm electron thứ hai cũng vậy [@linstrom2026]. Các đơn vị là của CODATA [@codata2022].

## Ngày nay nó được dùng ở đâu

Một chương trình cho phân tử bắt đầu với một orbital cho mỗi cặp, rồi sửa. Việc sửa có nhiều tên, và cách nào cũng đưa thêm các cấu hình khác vào hàm. Còn lại bao nhiêu phần của cấu hình thứ nhất là con số mà các chuyên gia nhìn vào. Trong hàm trộn tốt nhất của chúng ta, nó là 99 phần trăm ở liên kết và một nửa khi ở xa. Nó càng gần một nửa thì bạn càng nên bớt tin vào một định thức duy nhất.

Ngôn ngữ của các cặp sống trong mọi hình vẽ có vạch. Khi một nhà hoá học dời một mũi tên trong một cơ chế phản ứng, cô ấy dời một cặp electron từ chỗ này sang chỗ khác. Đó là một bức tranh liên kết hoá trị, và không ai muốn làm việc ấy bằng những đám mây.

## Đi tiếp đến đâu

Chương 12 dùng orbital cho phẩm màu và các vòng, nơi một cặp electron thuộc về nhiều nguyên tử. Chương 13 tìm định thức duy nhất tốt nhất và cho thấy nó dừng lại ở đâu. Chương 14 thêm các cấu hình cho đến khi không còn gì thay đổi. Lực đẩy giữa hai phân tử đã khép kín trở lại trong Tập Q7. Trọng số của các hình vẽ, tức sự cộng hưởng, ở trong các Tập P1 và O1.

## Những cuốn sách khác

*Chemical Principles* của Atkins, Jones và Laverman có cả hai bức tranh, cái này sau cái kia [@atkins2016]. Chúng tôi không lấy con số nào từ đó. Hãy xem sách giáo khoa của chính bạn kể bức tranh nào trước, và nó có nói hai bức tranh liên hệ với nhau thế nào không.

## Để trò chuyện

1. Cả hai bức tranh trở thành cùng một hàm. Vậy nói rằng một liên kết "là" một cặp electron dùng chung có còn hợp lí không?
2. Suốt ba mươi năm, cả một ngành theo bức tranh này rồi theo bức tranh kia. Điều gì nên phân xử giữa hai ngôn ngữ nói cùng một điều?
3. Một bước đầu tiên sai có thể tốt hơn một bước đúng, nếu nó rẻ hơn không?

Và một việc để làm trên giấy: hãy lấy tờ giấy của bạn với bốn ô và bốn miếng giấy nhỏ. Hãy xếp bức tranh thứ nhất, bức tranh thứ hai và hàm trộn tốt nhất. Với hàm trộn, bạn cần những mẩu nhỏ hơn. Bạn cắt các miếng giấy thế nào?
