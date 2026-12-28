---
title: Ghi chú
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/notes.md
source_hash: "c23b3212"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Các lần chạy của chính chúng tôi cho chương này chưa xong, và @rem:ens-to-come nói những gì sẽ đến từ đó. Không con số nào ở đây lấy từ các lần chạy ấy, và không con số nào là một ước lượng thay cho chúng.

Các entropy, các lượng nhiệt và hằng số trong bản này là những phép cộng. Đầu vào của chúng là các hằng số quay đo được, các dải đo được và một lượng nhiệt đo được. Chúng tôi làm các phép cộng hai lần, bằng một chương trình Python và bằng gói Go của các ví dụ. Trong các phép cộng, mỗi dải đứng vào chỗ sóng của một lò xo. Điều này làm năng lượng điểm không hơi thấp quá: với nước, nó cho 53,9 kJ/mol, còn giá trị thật nằm giữa số ấy và 56,4.

Entropy của dao động xoắn của ethane, 6,92 J/(mol K), đến từ các mức của một nhóm quay trong một đường cong có ba ngọn đồi bằng nhau, cao 1024 cm⁻¹ [@cccbdbrotation2022]. Với hằng số của nhóm quay ấy, chúng tôi lấy 10,7 cm⁻¹ từ chỗ của các nguyên tử hydrogen. Trang về ethane nói rằng các hằng số quay của nó đến từ một cấu trúc [@cccbdb2022]. Bốn lần hằng số của trục dài trên trang ấy là 10,08 cm⁻¹, và con số này cho 7,14 J/(mol K). Cũng trang ấy in chỗ của các nguyên tử lấy từ một cấu trúc khác. Chúng tôi đã làm lại phép cộng trên những chỗ này, với 1,0078 u cho hydrogen và 12 u cho carbon: 2,684, 0,664 và 0,664 cm⁻¹, và bốn lần số đầu là 10,73. Trang ấy được đọc lại ngày 2026-12-28. Hai người đọc của chương đã tìm ra chuyện này.

Các khối lượng là của những nguyên tử hay gặp nhất nếu nói về một loại phân tử, 28,0061 u với $\ce{N2}$, hoặc là khối lượng trung bình của các nguyên tố ở những chỗ bài viết nói "khí". Chỗ khác nhau nằm rất xa dưới các chữ số chúng tôi in ra.

Cái nhiễu 300 cm⁻² ở @sec:ens-soft, các hằng số của phép tính trong @exr:ens-three-temperatures, các sóng trong câu hỏi đầu của @chk:the-soft-ones, phản ứng trong @fig:ens-two-become-one và đoạn văn trong @exr:ens-methods-paragraph là do chúng tôi nghĩ ra, và bài viết có nói như vậy. Chỗ sai trong @exr:ens-odd-wave cũng là của chúng tôi.

Chuyển động quay tự do trong quy tắc trộn cần một moment quán tính. Chúng tôi lấy moment ứng với sóng ấy và giữ nó dưới $10^{-44}$ kg m², như GoodVibes làm [@goodvibes2026]. Chương trình `xtb` lấy một giá trị từ phân tử, nên chuyển động quay tự do của nó khác của chúng tôi chưa đến 0,02 kJ/mol trong ví dụ trên trang của nó [@xtbhessian2026].

## Những gì chúng tôi chưa mở

Chúng tôi chỉ đọc phần tóm tắt các bài báo của Grimme và của Ribeiro cùng các đồng tác giả [@grimme2012; @ribeiro2011]. Công thức của quy tắc trộn với luỹ thừa bậc bốn, chúng tôi lấy từ mã nguồn của GoodVibes [@goodvibes2026]. Chúng tôi không mở những bài báo mà các bảng dùng để lấy các entropy đo được, trừ khi bài viết nói có. Chúng tôi không tìm thấy nghiên cứu nào về việc người học hiểu các năng lượng Gibbs tính ra như thế nào. Nếu bạn biết một nghiên cứu, xin hãy kể cho chúng tôi.

## Đôi lời về các từ

::: note {for=teachers}
*Sóng* trong chương này là cách nói ngắn của số sóng của một dao động, tính bằng cm⁻¹. Các chương trình gọi nó là "frequency", mà nó không phải là tần số, vì đơn vị của nó không phải là một phần giây. Hãy nói điều đó một lần rồi thôi.

*Quay* là chuyển động quay của cả phân tử và *bay* là chuyển động tịnh tiến. Trong kết quả in ra có các từ "rotational" và "translational", hoặc chỉ có ROT và TR.

*Sai số* ở đây luôn là giá trị tính ra trừ đi giá trị quy chiếu. Lần nào cũng hãy hỏi học sinh về dấu. Dấu rất dễ bị đánh rơi.

*Năng lượng tự do* là $G$ trong phần lớn các bài báo về dung dịch, và có thể là $A$ trong các bài báo về mô phỏng. Chúng tôi viết hẳn chữ cái ra.

Trong một lớp học, hai bài thực hành vừa đủ cho hai tiết liền nhau, nếu nửa lớp làm tờ giấy với máy tính bỏ túi và nửa kia làm sáu chất khí. Câu hỏi hay nhất để kết thúc là: "Con số nào thì các em đã không tin?"
:::

## Chương này dẫn đến đâu {#sec:ens-notes-forward}

Chương 7 tháo rời lời hứa về một hình dạng. Butane có vài thung lũng, và mỗi thung lũng có một cầu thang riêng. Chương 8 đưa các phân tử vào nước và cần bốn mũi tên của @fig:ens-gas-to-water-arrow. Chương 10 trở lại với các sóng và nhân chúng với một thừa số. Còn Q6 đứng trên một con đèo với một sóng ảo và hỏi một mol đi qua đèo nhanh đến đâu.

## Hãy trò chuyện

1. Một chương trình nâng mọi sóng dưới 100 cm⁻¹ lên 100 mà không nói với bạn. Đó là giúp đỡ hay là lỗi?
2. Hai nhóm tính cùng một $\Delta G$ bằng hai quy tắc trung thực và lệch nhau 5 kJ/mol. Một tạp chí nên đòi hỏi gì ở họ?
3. Bảng có các entropy "đo được" thật ra được tính từ những phổ đo được. Gọi nó là đo được có công bằng không?

*Một thứ để trưng bày:* hãy in kết quả của một phân tử nhỏ lên một tờ giấy lớn. Để người xem dán một chấm màu vào dòng mà họ cho là "kết quả". Rồi đếm các chấm.
