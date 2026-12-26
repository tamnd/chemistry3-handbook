---
title: Bảng đặc biểu
source: content/F7-symmetry-and-group-theory-in-chemistry/06-the-character-table/index.md
source_hash: ba322725
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:chr-opening {fig=f7-06-opening-page-of-a-book width=1}
Những trang cuối của nhiều cuốn sách hoá học trông như thế này. Một bàn tay đang che một cái bảng. Dưới bàn tay có gì?
:::

Ở cuối nhiều cuốn sách hoá học có vài trang mà chẳng ai đọc. Trên đó là những cái bảng nhỏ, ba chục cái hoặc hơn, cái này nối cái kia. Một cái trong số đó có ba hàng và chín con số: 1; 1; 1, rồi 1; 1; −1, rồi 2; −1; 0. Cạnh các hàng có những chữ cái mang số nhỏ. Không lời nào cho biết ai đã tìm ra các số này, và tìm bằng cách nào. Người học chép chúng để đi thi, và mừng nếu dọc đường không đánh rơi số nào.

Hãy đặt tay lên cái bảng. Trong chương này, bạn sẽ tự viết ra chín con số ấy. Bạn cần sáu phép của một hình tam giác bằng giấy, các tổng đường chéo của Chương 5, và khoảng một giờ. Không có phép đo nào cả. Khi bạn nhấc tay ra, các số in trong sách phải khớp với số của bạn. Nếu có số nào không khớp, thì sách in sai, và bạn chứng minh được điều đó.

Chín con số mà phải bỏ nhiều công thế sao? Cái bảng trả lời một câu hỏi nghe quá lớn: *một thứ bất kì có thể xử sự theo bao nhiêu cách trong hình dạng của ammonia?* Không chỉ các nguyên tử của nó, mà cả một âm thanh chạy qua nó, một đám mây electron, một lực đẩy từ bên ngoài. Bạn nghĩ sẽ có một danh sách dài. Câu trả lời là ba.

::: figure fig:chr-three-views {fig=f7-06-three-views-ammonia-table width=1}
Ammonia ba lần: một cái chai đậy kín trong phòng thí nghiệm, một phân tử, và chín con số. Cách nhìn thứ ba không cho biết chất khí này có mùi gì hay phân tử nặng bao nhiêu. Nó cho biết một thứ có hình dạng này có thể xử sự theo những cách nào.
:::

Chương này khác các chương kia ở một điểm. Ở đây ta dùng một từ mà người làm hoá học hay dùng quá vội: *đã chứng minh*. Có những dòng trong chương này được chứng minh, cho mọi nhóm trên đời. Có những dòng ta chỉ kiểm tra, bằng bút chì, trên cái bảng trước mặt. Kiểm tra mà thấy đúng thì tốt, nhưng đó chưa phải là chứng minh cho cái bảng tiếp theo. Lần nào chúng tôi cũng sẽ nói rõ trước mặt bạn là loại nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một hàng và một cột của bảng đặc biểu có nghĩa gì;
- chỉ ra trong bốn dòng vì sao lấy trung bình trên mọi phép thì xoá sạch những gì bị một phép nào đó làm thay đổi;
- lập bảng của ammonia từ các phép, và thử lại nó bằng tay;
- viết bảng của nước và của trans-1,2-dichloroethene trong vài phút;
- đọc các chữ cái, các số nhỏ và các cột bên cạnh của một cái bảng in sẵn;
- so hai cuốn sách vẽ trục theo hai cách khác nhau.

## Bạn đã sẵn sàng chưa?

1. Các tổng đường chéo cho $x$ và $y$ của ammonia là bao nhiêu, với $E$, với một phép quay và với một phép gương?
2. Mỗi lớp của ammonia có bao nhiêu phép?
3. Trong một hàng của bảng các phép, mỗi phép đứng mấy lần?
4. Tích vô hướng của hai mũi tên (1; 2; 0) và (2; −1; 5) là bao nhiêu? Kết quả ấy nói gì?
5. Một bộ ma trận tách ra thành hai khối. Làm sao có được tổng đường chéo của nó từ các tổng của hai khối?

Trả lời: Ở câu 1, đó là 2; −1 và 0 (@ex:mtx-pattern-that-stays). Ở câu 2, đó là 1; 2 và 3 (@ex:mtb-classes-of-ammonia). Ở câu 3, mỗi phép đứng ở đó một lần (@prop:mtb-each-once). Ở câu 4, đó là $2 - 2 + 0 = 0$, vậy hai mũi tên vuông góc với nhau (@def:vec-dot). Ở câu 5, bạn cộng chúng lại (@def:mtx-block).

## Dự đoán

Vẽ một mũi tên trên một tờ giấy, theo hướng nào cũng được và dài bao nhiêu tuỳ bạn. Vẽ lại nó, sau khi quay 120°, rồi một lần nữa, sau khi quay 240°. Bây giờ hãy đi dọc theo ba mũi tên, hết cái này đến cái kia, đuôi mũi tên sau nối vào đầu mũi tên trước. Bạn dừng ở đâu? Hãy viết ra điều bạn đoán, và cho biết nó có phụ thuộc vào mũi tên đầu tiên không. Câu trả lời ở @ex:chr-three-arrows-zero.
