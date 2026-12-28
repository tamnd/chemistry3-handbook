---
title: Đếm các ô trên bản đồ
source: content/P10-nuclear-and-radiochemistry/02-which-nuclei-last/07-count-the-squares-of-the-map.md
source_hash: 34e83fcd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã lên kế hoạch cho bài thực hành này trên giấy và bằng một chương trình, và chưa lớp nào làm. Nó dùng một bảng số liệu, không dùng chất nào.

::: lab lab:nls-count-the-squares (Đếm các ô) {kind=data data=P10/ground-states materials=none}

*Câu hỏi.* Các số chẵn có làm cho nuclit bền không? Bạn đếm, rồi thử quy tắc ấy trên những nuclit được chọn ngẫu nhiên.

*Trước khi bắt đầu.* Trong 74 nuclit bền ở bảng dưới đây, có bao nhiêu nuclit vừa có số proton chẵn *vừa* có số neutron chẵn? Viết ra một lời đoán: ______. Và nếu bạn thử một quy tắc kinh nghiệm trên mười trường hợp, bạn chờ bao nhiêu lần trúng, khi quy tắc đúng hai lần trong ba lần? ______.

*Phần một: đếm.* Đây là mọi nuclit bền của các nguyên tố từ 40 đến 60, ghi theo số khối [@iaealivechart2026].

| Proton | Nguyên tố | Số khối của các nuclit bền |
| ---: | :--- | :--- |
| 40 | zirconium | 90, 91, 92, 94 |
| 41 | niobium | 93 |
| 42 | molybdenum | 92, 94, 95, 96, 97, 98 |
| 43 | technetium | không có |
| 44 | ruthenium | 96, 98, 99, 100, 101, 102, 104 |
| 45 | rhodium | 103 |
| 46 | palladium | 102, 104, 105, 106, 108, 110 |
| 47 | bạc | 107, 109 |
| 48 | cadmium | 106, 108, 110, 111, 112, 114 |
| 49 | indium | 113 |
| 50 | thiếc | 112, 114, 115, 116, 117, 118, 119, 120, 122, 124 |
| 51 | antimony | 121, 123 |
| 52 | tellurium | 120, 122, 124, 125, 126 |
| 53 | iodine | 127 |
| 54 | xenon | 126, 128, 129, 130, 131, 132 |
| 55 | caesium | 133 |
| 56 | barium (bari) | 130, 134, 135, 136, 137, 138 |
| 57 | lanthanum | 139 |
| 58 | cerium | 136, 140 |
| 59 | praseodymium | 141 |
| 60 | neodymium | 142, 143, 145, 146, 148 |

: Các nuclit bền của 21 nguyên tố, theo bảng của dịch vụ số liệu. Một danh sách khác có thể khác ở vài chỗ.

1. Đánh dấu mỗi nuclit có số neutron *lẻ*. Lấy số khối trừ số proton.
2. Điền bốn số đếm: chẵn và chẵn, proton chẵn với neutron lẻ, proton lẻ với neutron chẵn, lẻ và lẻ.
3. Tìm dòng dài nhất và dòng trống.
4. Tìm trong bảng hai nuclit có cùng một số khối *lẻ*.

*Phần hai: thử quy tắc.* Một chương trình đã chọn mười bộ ba láng giềng trong 1154 bộ của @sec:nls-rule-tested, với một số khởi đầu cố định cho phần ngẫu nhiên. Loại ở giữa có số neutron lẻ. Các con số là $\log_{10}$ của chu kì bán rã tính bằng giây.

| Nuclit ở giữa | bớt một neutron | ở giữa | thêm một neutron |
| :--- | ---: | ---: | ---: |
| germanium-61 | −6,96 | −1,36 | −0,89 |
| bromine-90 | 0,64 | 0,28 | −0,27 |
| antimony-112 | 1,88 | 1,73 | 2,60 |
| terbium-142 | 0,54 | −0,22 | 1,08 |
| thallium-182 | 0,51 | 0,49 | 0,84 |
| actinium-224 | 2,10 | 4,00 | 5,93 |
| protactinium-218 (protactini) | −2,42 | −3,96 | −7,27 |
| uranium-235 (urani) | 12,89 | 16,35 | 14,87 |
| nobelium-255 | 1,71 | 2,32 | 0,46 |
| seaborgium-265 | −1,43 | 1,16 | −0,47 |

: Mười bộ ba được chọn ngẫu nhiên.

5. Với mỗi dòng, lấy trung bình của hai con số ngoài.
6. Viết "trúng" nếu con số ở giữa *nhỏ hơn* trung bình này. Đếm số lần trúng.

*Câu hỏi thêm.*

- *(a)* Trong 74 nuclit, phần chẵn và chẵn là bao nhiêu? So với cả bản đồ, 140 trên 244.
- *(b)* Bạn có bao nhiêu lần trúng? Có khớp với 68 phần trăm không?
- *(c)* Dòng nào trượt xa nhất, tính theo luỹ thừa của mười?
- *(d)* Có người nhìn mười dòng của bạn và nói: "Quy tắc này sai." Bạn trả lời thế nào?

*Chúng tôi tìm được gì, bằng một chương trình.* Các số đếm là 46, 17, 11 và 0. Dòng dài nhất là thiếc với mười, và dòng trống là technetium. Không có hai nuclit nào chung một số khối lẻ. *(a)* 62 phần trăm, còn trên cả bản đồ là 57 phần trăm. *(b)* Bốn lần trúng: antimony, terbium, thallium và actinium, lần cuối chỉ hơn một sợi tóc. Lẽ ra chờ bảy lần. *(c)* Germanium-61 và uranium-235, cả hai lệch khoảng 2,5. *(d)* Mười trường hợp là quá ít. Nếu quy tắc đúng trong 68 trên 100 trường hợp, thì cứ khoảng mười lăm nhóm mười trường hợp lại có một nhóm chỉ được bốn lần trúng hoặc ít hơn. Chúng tôi đã gặp một nhóm như vậy, và không chọn nhóm khác cho đến khi trông đẹp hơn. Cả 1154 trường hợp cộng lại nói được điều mà mười trường hợp không nói được.

*Bài này không cho thấy điều gì.* Ba láng giềng trên một dòng có thể đi theo những lối khác nhau, alpha hoặc beta. Quy tắc trộn lẫn tất cả. Và một bảng chu kì bán rã bỏ sót mọi nuclit mà chưa ai làm ra.
:::
