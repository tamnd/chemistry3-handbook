---
title: Hai trăm mảnh
source: content/P10-nuclear-and-radiochemistry/11-splitting/07-two-hundred-pieces.md
source_hash: 0f80d868
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã thấy hai cái bướu dưới dạng một đường cong vẽ sẵn. Bây giờ hãy tự vẽ chúng từ các con số, và đếm xem có đủ mọi mảnh không.

**Chưa có người nào làm thử.** Một chương trình đã tính các tổng dưới đây từ bảng của dịch vụ số liệu.

::: lab lab:spt-humps (Hai trăm mảnh) {kind=data data=P10/split-yields materials=none}

*Câu hỏi.* Các hiệu suất cộng lại có được hai mảnh cho mỗi lần vỡ không, và thiếu những nguyên tố nào?

*Trước khi bắt đầu.* Trong 200 mảnh, ______ mảnh sẽ nằm giữa các số khối 85 và 104. Nhóm năm số khối gặp thường nhất bắt đầu ở ______.

Số nguyên tử cho 100 lần vỡ của uranium-235 (urani) do neutron chậm, gộp năm số khối một lần [@iaealivechart2026]:

| Các số khối | Số nguyên tử | Các số khối | Số nguyên tử |
| :--- | ---: | :--- | ---: |
| 75 đến 79 | 0,08 | 120 đến 124 | 0,09 |
| 80 đến 84 | 2,21 | 125 đến 129 | 1,24 |
| 85 đến 89 | 14,09 | 130 đến 134 | 23,31 |
| 90 đến 94 | 30,52 | 135 đến 139 | 32,35 |
| 95 đến 99 | 30,72 | 140 đến 144 | 29,46 |
| 100 đến 104 | 20,68 | 145 đến 149 | 11,89 |
| 105 đến 109 | 1,58 | 150 đến 154 | 1,54 |
| 110 đến 114 | 0,09 | 155 đến 159 | 0,05 |
| 115 đến 119 | 0,07 | | |

*Bạn làm gì.*

1. Vẽ 17 con số thành các cột. Giữa các cột đừng để khoảng trống nào.
2. Cộng cột bên trái, rồi cộng cột bên phải. Cộng cả hai lại.
3. Tìm điểm giữa của mỗi cái bướu: nhân mỗi con số với điểm giữa của nhóm (77, 82, 87 và cứ thế), cộng lại, rồi chia cho tổng của bướu.
4. Bây giờ đến các nguyên tố. Tệp `elements.csv` có số nguyên tử của mỗi nguyên tố vào lúc mới sinh. Nếu không có máy tính, hãy dùng bảng ở @sec:spt-partners. Cộng các con số của mười nguyên tố ở đó.
5. Đánh dấu các nguyên tố của tệp vào một Bảng tuần hoàn: tô sẫm nếu trên 10, tô nhạt nếu từ 1 đến 10, và chấm một chấm nếu dưới mức đó.

*Các câu hỏi.*

- *(a)* Các tổng của bạn là bao nhiêu, và chúng phải là bao nhiêu?
- *(b)* Điểm giữa của hai cái bướu ở đâu? Cộng lại chúng cho bao nhiêu, và còn thiếu bao nhiêu mới đủ 236?
- *(c)* Bao nhiêu mảnh trong 200 mảnh thuộc về mười nguyên tố của bảng?
- *(d)* Những nguyên tố nào giữa bromine (brom, 35) và cerium (58) gần như vắng mặt?
- *(e)* Năm 1938, người ta tìm ở gần uranium. Họ có thể đã tìm thấy mảnh nào có số hiệu nguyên tử trên 65?

*Chúng tôi tìm được gì, bằng một chương trình.* *(a)* 100,04 ở bên trái và 99,93 ở bên phải, cộng lại 199,97. Phần còn thiếu là vài mảnh nằm ngoài bảng và chỗ làm tròn. *(b)* 94,9 và 138,6. Cộng lại là 233,5, vậy thiếu 2,5. Đó là các neutron tự do, "hai hoặc ba" trong mỗi lần vỡ. Vì dùng cả nhóm nên phép tính hơi thô. *(c)* 153, ba phần tư của tất cả. *(d)* Những nguyên tố từ technetium (43) đến indium (49): ruthenium, rhodium, palladium, bạc và cadmium lúc mới sinh có chưa đến 0,05 mỗi thứ. Technetium và indium có 0,3 đến 0,4. *(e)* Không mảnh nào. Ai cũng đã tìm ở nơi chẳng có gì nằm đó.

*Bài này không cho thấy điều gì.* Các con số là trung bình, có độ không chắc riêng, phần lớn là vài phần trăm, và với các mảnh hiếm thì nhiều hơn hẳn. Và các nguyên tố lúc mới sinh không phải là những nguyên tố mà nhà hoá học tìm thấy một ngày sau. Đến lúc ấy, nhiều mảnh đã leo lên một, hai hoặc ba ô. Ruthenium chẳng hạn, khi ấy không còn hiếm nữa (@sec:spt-walk).
:::
