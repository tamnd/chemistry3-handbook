---
title: Bốn ý nghĩ về các phỏng đoán
source: content/Q1-quantum-chemistry/07-the-variational-principle/08-four-ideas-about-guesses.md
source_hash: 54076a69
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi chưa đọc nghiên cứu nào đếm xem người học có những ý nghĩ này nhiều đến đâu. Có một danh sách câu hỏi kiểm tra về hoá học lượng tử từ năm 2016 có lẽ là chỗ để tìm [@perezgarcia2016]. Chúng tôi chỉ biết nhan đề của nó. Bốn ý nghĩ dưới đây rút ra từ các trang của chương này, và ý nào cũng gần đúng. Hãy dừng lại sau câu hỏi trong mỗi khung, và trả lời trước đã.

::: misconception mis:gue-below-the-line (Một phỏng đoán khéo có thể xuống dưới vạch)
Phỏng đoán tồi thì quá cao. Vậy một phỏng đoán đủ tốt cũng có thể quá *thấp*, như một phát bắn tốt vẫn có thể trượt sang cả hai phía. Có thể không?

Không. Trung bình của các con số không bao giờ thấp hơn số nhỏ nhất trong chúng, và chọn khéo cũng không thay đổi được điều ấy (@sec:gue-average). Có hai cách để in ra một con số nằm dưới vạch, và cả hai đều là lỗi chứ không phải tài năng. Các diện tích có thể sai. Hoặc năng lượng có thể thuộc về một bài toán khác, vì một phần của $\hat H$ đã bị bỏ quên (@fig:gue-error-lower). Trong Chương 8, bạn sẽ cố ý bỏ lực đẩy giữa hai electron, và con số rơi xuống rất xa dưới giá trị đo được.
:::

::: figure fig:gue-error-lower {fig=q1-07-error-lower-than-true width=1}
Ý nghĩ sai và ý nghĩ đúng. Bên trái, bị gạch chéo: các phỏng đoán toả ra cả hai phía của năng lượng đúng, như những phát bắn quanh một cái bia. Bên phải: các phỏng đoán đều đứng ở một phía của vạch.
:::

::: misconception mis:gue-right-everywhere (Năng lượng thấp nhất nghĩa là hàm đúng ở mọi chỗ)
Hai người tính cùng một phân tử. Hàm của một người có năng lượng thấp hơn. Với mọi câu hỏi, đó có phải là hàm tốt hơn không?

Nó tốt hơn cho câu hỏi "năng lượng lớn bao nhiêu?". Những câu hỏi khác nhìn vào những chỗ khác. Phỏng đoán A của @ex:gue-two-guesses thắng về năng lượng, và thua khi bạn hỏi electron ở bên nào. Bốn hình chuông cho năng lượng của hydrogen đúng đến 0,14 phần trăm, mà mật độ ở hạt nhân thì lệch 16 phần trăm (@fig:gue-error-everywhere). @sec:gue-what-energy-hides nói lí do.
:::

::: figure fig:gue-error-everywhere {fig=q1-07-error-low-energy-right-function width=1}
Một hàm và ba câu hỏi. Tổng của bốn hình chuông cho hydrogen có năng lượng gần đúng. Mật độ của nó ở hạt nhân quá thấp, và ở cách 8 bohr nó chỉ có 2,5 phần trăm của mật độ đúng.
:::

::: misconception mis:gue-try-longer (Cứ thử đủ lâu thì bạn sẽ tìm ra sự thật)
Một chương trình đã vặn các núm của nó suốt một tuần. Trong hai ngày cuối, năng lượng không dời đi nữa. Đó có phải là năng lượng đúng không?

Đó là năng lượng tốt nhất *của họ hàm này*. Một hình chuông cho hydrogen dừng lại ở −0,4244 $E_\mathrm{h}$, dù bạn vặn bao lâu (@ex:gue-one-bell). Muốn xuống thấp hơn, bạn cần những hàm mới chứ không phải thêm kiên nhẫn. Và ngay cả với những hàm mới, một chỗ dừng cũng có thể đánh lừa bạn: trong @lab:gue-bells-for-hydrogen, hàm sin thứ năm hầu như chẳng giúp gì, rồi hàm thứ sáu lại giúp.
:::

::: misconception mis:gue-ten-percent (Vào mười phần trăm, ra mười phần trăm)
Một đường cong sai mười phần trăm, vậy năng lượng của nó cũng sai mười phần trăm. Trong phần lớn các phép tính, sai số đi như thế. Vì sao ở đây lại không?

Năng lượng đứng ở đáy một thung lũng, và ở đó nó đi theo bình phương của sai số (@sec:gue-square). Bình phương của 0,1 là 0,01. Điều này tốn bao nhiêu thì còn tuỳ trạng thái nào bị trộn vào: 3 phần trăm với trạng thái thứ hai, gần 100 phần trăm với trạng thái thứ mười (@ex:gue-tenth). Với một đại lượng *không* ở đáy một thung lũng, quy tắc cũ vẫn đúng.
:::
