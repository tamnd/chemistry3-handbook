---
title: Ai đã đi đâu?
source: content/E4-geochemistry/02-goldschmidts-rules/07-who-went-where.md
source_hash: 28c839f2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì, một máy tính bỏ túi, bốn cây bút chì màu và khoảng 45 phút. Thời gian là phỏng đoán. Cho đến nay mới chỉ có một chương trình làm bài này.

Mười nguyên tố, hai cột số và một người bạn. Bạn tìm xem ai đã bỏ đi, đoán xem đi đâu, rồi so với bảng tuần hoàn. Hai trong mười nguyên tố sẽ không chịu nghe lời.

::: lab lab:gds-who-went-where (Ai đã đi đâu?) {kind=data data=E4/crust-and-chondrite materials=none}

*Câu hỏi.* Bạn có đọc được nhóm của một nguyên tố từ những gì lớp vỏ đã mất không?

*Trước khi bắt đầu.* Hãy tô màu ô của mười nguyên tố trên một bảng tuần hoàn của riêng bạn, theo cách của @fig:gds-table, nhưng làm theo trí nhớ. Rồi hãy đoán: hệ số *nhỏ nhất* trong mười hệ số là của ______.

| Nguyên tố | Vỏ Trái Đất, tính bằng ppm | Chondrite CI, tính bằng ppm |
| :--- | ---: | ---: |
| kali | 20 900 | 544 |
| titanium | 5700 | 442 |
| calcium | 41 500 | 9148 |
| magnesium | 23 300 | 95 600 |
| chromium | 100 | 2616 |
| sắt | 56 300 | 185 000 |
| nickel | 75 | 11 180 |
| vàng | 0,004 | 0,150 |
| đồng | 55 | 133 |
| lưu huỳnh | 260 | 51 800 |
| *nhôm* | 82 300 | 8470 |

: Các con số cho bài thực hành, theo [@parker1967; @lodders2025]. Nhôm là người bạn.

*Việc của bạn.*

1. Chia hai con số của nhôm cho nhau. Viết kết quả lên đầu tờ giấy. Bạn sẽ cần nó mười lần.
2. Với mỗi nguyên tố, chia số của vỏ Trái Đất cho số của chondrite, rồi chia tiếp cho con số ở bước 1. Giữ lại hai chữ số.
3. Xếp mười hệ số theo thứ tự, từ lớn đến nhỏ.
4. Kẻ một vạch ở 0,1. Bên trên viết *giữ được*, bên dưới viết *mất đi*.
5. Tô mỗi nguyên tố bằng màu của nhóm nó trong bảng.
6. So sánh. Bạn chờ đợi gì ở một nguyên tố màu xanh lá, và gì ở mọi nguyên tố khác? Đánh dấu những nguyên tố không khớp.

*Các câu hỏi.*

- *(a)* Bạn được những hệ số nào?
- *(b)* Hai nguyên tố nào không khớp, và chúng có gì không ổn?
- *(c)* Tìm cả hai trên thang oxide (@fig:gds-ladder). Chúng có thể nằm trong lõi không?
- *(d)* Đá của cả Trái Đất có 23,4 phần trăm magnesium và 2,36 phần trăm nhôm. Tính hệ số của magnesium cho loại đá này. Bạn học được gì?
- *(e)* Hai trong số các nguyên tố đã mất còn có một lí do thứ hai để vắng mặt, ngoài kim loại. Đó là lí do nào, và với nguyên tố nào thì nó chắc chắn không áp dụng?

*Kết quả của chúng tôi, tính bằng một chương trình.*

*(a)*

| Nguyên tố | Hệ số | Nhóm | Có khớp không? |
| :--- | ---: | :--- | :--- |
| kali | 4,0 | đá | có |
| titanium | 1,3 | đá | có |
| calcium | 0,47 | đá | có |
| đồng | 0,043 | lưu huỳnh | có |
| sắt | 0,031 | sắt | có |
| magnesium | 0,025 | đá | *không* |
| chromium | 0,0039 | đá, chưa thống nhất | *không* |
| vàng | 0,0027 | sắt | có |
| nickel | 0,00069 | sắt | có |
| lưu huỳnh | 0,00052 | lưu huỳnh | có |

: Mười hệ số theo thứ tự.

*(b)* Magnesium và chromium. Chúng có màu xanh lá, thế mà phần lớn đã thiếu, chromium thậm chí còn thiếu nhiều hơn đồng.

*(c)* Không, hoặc hầu như không. Cả hai oxide đều nằm thấp hơn sắt nhiều: −569 và −351 kJ cho một mol nguyên tử oxygen, so với −245. Sắt kim loại không lấy được oxygen của chúng. (Khi rất nóng, một ít chromium có thể đã đi vào, và vì thế nhóm của nó chưa thống nhất.)

*(d)* $(23{,}4/9{,}56)/(2{,}36/0{,}847) = 0{,}88$. Gần như toàn bộ magnesium nằm trong đá của Trái Đất. Nhưng nó ở trong *lớp manti*, và lớp vỏ đã không mang nó theo. Đây là cánh cửa thứ hai của @sec:gds-two-doors.

*(e)* Chúng có thể đã mất ở dạng khí. Điều này áp dụng cho lưu huỳnh, và có lẽ một phần cho đồng. Nó không áp dụng cho vàng và nickel, và chắc chắn không áp dụng cho calcium hay titanium, vốn không hề mất.

*Bài này không cho thấy điều gì.* Hệ số so lớp vỏ với vật liệu xây dựng và không biết gì về lớp manti. "Lớp vỏ đã mất" là tất cả những gì nó nói được. Bước cuối cùng của bạn, *vào lõi*, đến từ chiếc thang chứ không đến từ hệ số.
:::

**Thay đổi một điều.** Hãy lấy magnesium làm bạn và tính lại tất cả. Bây giờ những nguyên tố nào trông như thể lớp vỏ đã giữ chúng lại? Thứ tự trong danh sách có còn như cũ không?
