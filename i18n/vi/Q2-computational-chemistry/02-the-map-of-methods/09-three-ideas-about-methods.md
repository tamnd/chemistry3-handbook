---
title: Ba ý nghĩ đưa bạn đi lạc
source: content/Q2-computational-chemistry/02-the-map-of-methods/09-three-ideas-about-methods.md
source_hash: "e2ca4e40"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong ba ý nghĩ này, ý nào cũng có một phần đúng. Chúng tôi không tìm được nghiên cứu nào đếm xem bao nhiêu người học nghĩ như vậy, nên hãy coi chúng là những chỗ dễ trượt chân.

::: misconception mis:lev-higher-better (Mức cao hơn thì cho câu trả lời tốt hơn)
Trả nhiều hơn thì được nhiều hơn. Nhìn chung điều đó đúng, nhưng với riêng một con số thì nó có thể sai (@sec:lev-map). Một kết quả có hai sai số, một của phương pháp và một của bộ hàm. Nếu chúng trái dấu, chúng triệt tiêu nhau một phần, và bước sang một bộ hàm tốt hơn sẽ lấy đi món quà ấy. Con số thì tệ đi, còn phép tính lại tốt lên (@fig:lev-higher).
:::

::: figure fig:lev-higher {fig=q2-02-error-higher-is-better width=1}
Hai sai số vẽ thành hai mũi tên, cho một trường hợp lấy từ @fig:lev-map: MP2 và năng lượng khi tạo ra nước. Trong bộ cc-pVTZ, chúng ngược chiều nhau và gần như triệt tiêu. Trong aug-cc-pVQZ, hầu như chỉ còn sai số của phương pháp. Chúng tôi coi bộ này là cuối con đường.
:::

Trường hợp nổi tiếng là B3LYP/6-31G*. Các nhà hoá học đã dùng cặp này suốt mấy chục năm. Kruse, Goerigk và Grimme chỉ ra vì sao các con số của nó hay trông đẹp: hai sai số đỡ cho nhau. Nó thiếu lực hút tầm xa, thứ sẽ giữ các phân tử lại với nhau, còn bộ hàm nhỏ của nó thì làm chúng dính vào nhau quá chặt [@kruse2012]. Khi hai thứ ấy không khớp nhau, nó thất bại, và Bursch cùng các đồng tác giả kể rằng có cả những trường hợp dễ mà nó cũng thất bại [@bursch2022].

**Vậy nên làm gì?** Hãy hỏi lí do của một con số đẹp. Nếu một bộ hàm tốt hơn làm kết quả tệ đi, thì kết quả đầu là do may mắn.

::: misconception mis:lev-functional-orbital (Phiếm hàm là một loại orbital)
B3LYP và 6-31G* đứng cạnh nhau trong một cái tên, nên trông như hai thứ cùng loại. Bộ hàm nói các orbital được làm từ những hàm nào. Phiếm hàm là một quy tắc biến mật độ thành năng lượng (@def:lev-functional). Bạn có thể dùng một phiếm hàm với cả trăm bộ hàm, và một bộ hàm với cả trăm phiếm hàm. Đó là hai hướng của tấm bản đồ (@sec:lev-two-savings).
:::

**Vậy nên làm gì?** Đặt một ngón tay lên dấu gạch chéo. Bên trái nó là cách các electron cảm nhận nhau, bên phải nó là thứ dùng để làm ra các orbital.

::: misconception mis:lev-dft-exact (Lí thuyết là chính xác, nên phiếm hàm của tôi cũng thế)
Chứng minh nói rằng có một phiếm hàm chính xác (@sec:lev-density). Nó không nói gì về B3LYP. Mỗi phiếm hàm có tên đều là một phỏng đoán, và không có chứng minh nào đứng sau các con số của nó.
:::

**Vậy nên làm gì?** Hãy đọc "bằng DFT" thành "bằng một trong khoảng một trăm phỏng đoán", rồi hỏi đó là phỏng đoán nào.

## Trộn lẫn không phải là tiết kiệm {#sec:lev-mixing}

Còn một chỗ trượt chân nữa phải kể ở đây, vì nó gây thiệt hại nhiều hơn cả ba ý trên. Phân tử lớn thì quá đắt trong bộ hàm tốt. Thế là có người tính các phân tử nhỏ trong bộ tốt, phân tử lớn trong một bộ nhỏ, rồi lấy hiệu.

::: figure fig:lev-mixing {fig=q2-02-mixing-is-no-saving width=1}
Một phản ứng, $\ce{C2H4 + H2O -> C2H5OH}$, theo B3LYP bằng hai cách. Ở trên, cả ba phân tử trong bộ cc-pVTZ. Ở dưới, ethanol trong bộ nhỏ hơn 6-31G*. Tính từ các năng lượng trong CCCBDB [@cccbdbenergy2022].
:::

Với cc-pVTZ cho cả ba phân tử, B3LYP cho −60 kJ/mol, và giá trị quy chiếu là −59. Với ethanol trong 6-31G*, nó cho +129 kJ/mol. Một phản ứng toả năng lượng đã thành một phản ứng thu năng lượng. Con số lệch 189 kJ/mol, và không có gì trong kết quả in ra báo cho bạn biết. Ngay cả dùng bộ nhỏ cho cả ba phân tử cũng còn tốt hơn: −98 kJ/mol.

Điều vô lí này lớn bằng sai số của bộ hàm đối với một năng lượng *toàn phần*, và ở vế kia không có gì triệt tiêu nó. Vì vậy @law:lev-same-for-both không có ngoại lệ.
