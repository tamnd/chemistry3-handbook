---
title: Cuốn sổ ghi năm 1850
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/08-the-notebook-of-1850.md
source_hash: 6a8bb93f
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng dưới đây, một máy tính bỏ túi và giấy để vẽ. Các con số là số đo thật. James Prescott Joule in chúng năm 1850, và chúng tôi lấy chúng từ một bản quét của tuyển tập các bài báo của ông [@joule1850]. Bản quét ấy do máy đọc, và trong 280 con số của tệp chúng tôi có, 27 con số phải sửa lại nhờ hai cột khác của cùng bảng. Chưa ai so chúng với ảnh của trang giấy. Tệp `data/P3/joule-1850/CITATION.md` nói việc này đã được làm thế nào.

## Câu hỏi

Cần bao nhiêu công để làm một gam nước ấm thêm một kelvin? Và sáu thí nghiệm của một người trả lời câu này tốt đến đâu?

::: lab lab:acc-joule-1850 (Sáu thí nghiệm của Joule) {kind=data data=joule-1850}

Ở đây bạn chỉ làm việc với các con số. Trong mỗi thí nghiệm, khối chì rơi hai mươi lần. Bảng cho tổng các quãng rơi tính bằng inch, và ba nhiệt độ tính bằng độ Fahrenheit: nhiệt độ trung bình của không khí, nhiệt độ của nước lúc trước và lúc sau.

| Thí nghiệm | Quãng rơi, in | Không khí, °F | Nước lúc trước, °F | Nước lúc sau, °F |
| --- | --- | --- | --- | --- |
| 1 | 1256,96 | 57,698 | 55,118 | 55,774 |
| 2 | 1255,16 | 58,085 | 55,882 | 56,539 |
| 3 | 1253,66 | 60,788 | 58,870 | 59,515 |
| 4 | 1252,74 | 61,001 | 59,592 | 60,191 |
| 5 | 1251,81 | 60,940 | 60,222 | 60,797 |
| 6 | 1254,71 | 59,919 | 59,795 | 60,357 |

**Bạn cần thêm.** Một inch là 2,54 cm. Một bước 1 °F là $\frac{5}{9}$ K. Khối chì kéo dây có 26,13 kg, sau khi đã trừ phần ma sát của các ròng rọc. Sức đàn hồi của dây thêm 23 J vào mỗi thí nghiệm. Nước và kim loại cộng lại được tính như 6316 g nước.

**Căn phòng.** Trước hoặc sau mỗi thí nghiệm, Joule để mọi thứ nguyên như cũ trong cùng khoảng thời gian, với cánh khuấy đứng yên. Nhờ vậy ông biết không khí trong hầm làm được gì. Chúng tôi kẻ một đường thẳng qua bốn mươi lượt đứng yên của ông. Nếu không khí ấm hơn nhiệt độ trung bình của nước là $d$ (tính bằng °F), thì trong một thí nghiệm, dù không khuấy, nước cũng ấm thêm
$$ e = \qty{0.0464}{}\,d - \qty{0.0020}{} $$ {#eq:acc-room}
tính bằng °F.

**Việc của bạn.**

1. **Độ tăng.** Tính độ tăng nhiệt độ trong mỗi thí nghiệm, bằng °F. Bạn nhận thấy điều gì?
2. **Căn phòng.** Tìm nhiệt độ trung bình của nước trong mỗi thí nghiệm, rồi $d$, rồi $e$ theo @eq:acc-room. Lấy độ tăng trừ đi $e$.
3. **Đơn vị.** Đổi độ tăng đã hiệu chỉnh ra kelvin và quãng rơi ra mét.
4. **Công.** $w = \qty{26.13}{kg} \times \qty{9.81}{m/s^2} \times h + \qty{23}{J}$.
5. **Con số.** Chia công cho 6316 g và cho độ tăng tính bằng kelvin. Bạn được sáu giá trị tính bằng J/(g K). Tìm giá trị trung bình của chúng.
6. **Sự nghi ngờ.** Tìm độ lệch chuẩn $s$ của sáu giá trị. Giá trị trung bình có độ không đảm bảo $s/\sqrt 6$. Giá trị ngày nay, 4,19, có nằm bên trong không?
7. **Không tính căn phòng.** Làm lại bước 5 cho thí nghiệm đầu và thí nghiệm cuối, lần này bỏ bước 2. Joule sẽ tìm ra số nào?

:::

## So sánh

Hãy tự làm xong phần của mình trước. Một chương trình đã làm đúng những bước ấy.

| Thí nghiệm | Độ tăng, °F | $e$, °F | Đã hiệu chỉnh, °F | Đã hiệu chỉnh, K | Công, J | J/(g K) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0,656 | 0,102 | 0,554 | 0,308 | 8207 | 4,23 |
| 2 | 0,657 | 0,085 | 0,572 | 0,318 | 8195 | 4,08 |
| 3 | 0,645 | 0,072 | 0,573 | 0,318 | 8185 | 4,07 |
| 4 | 0,599 | 0,049 | 0,550 | 0,305 | 8179 | 4,24 |
| 5 | 0,575 | 0,018 | 0,557 | 0,309 | 8173 | 4,18 |
| 6 | 0,562 | −0,009 | 0,571 | 0,317 | 8192 | 4,09 |

- Trung bình của sáu giá trị là 4,15 J/(g K), độ lệch chuẩn là 0,08, và độ không đảm bảo của giá trị trung bình là 0,03. Giá trị 4,19 cách đó hơn một lần độ không đảm bảo một chút. Vậy sáu thí nghiệm khớp với nó.
- Cả bốn mươi thí nghiệm cho 4,17 với độ không đảm bảo 0,01. Joule xử lí các con số theo một cách hơi khác và được 4,16.
- Vậy có ba con số cho một thứ: 4,15 là của sáu thí nghiệm đầu, 4,17 là của cả bốn mươi theo cách của chúng tôi, và 4,16 là số mà Joule đã in.
- Nếu không tính căn phòng, thí nghiệm thứ nhất cho 3,57 và thí nghiệm thứ sáu cho 4,15. Nhìn thí nghiệm đầu, ta tưởng như nước dễ làm ấm hơn. Nhưng hầm ấm hơn nước hơn 2 °F, và nó đã giúp vào.

Hãy nhìn lại cột đầu tiên của bảng kết quả. Các độ tăng chưa hiệu chỉnh giảm từ 0,656 xuống 0,562, và ta dễ nghĩ rằng cánh khuấy đã mệt. Sau khi hiệu chỉnh, chúng nhảy lên nhảy xuống mà không theo hướng nào (@fig:acc-room). Khi chỉ còn lại sự ngẫu nhiên thì phải như vậy.

::: figure fig:acc-room {fig=p3-02-room-and-rise width=0.97}
Sáu thí nghiệm của bảng [@joule1850]. Màu xám: độ tăng mà Joule đọc được. Màu đỏ: độ tăng sau khi đã trừ phần của căn phòng. Các mũi tên là phần ấy.
:::

**Điều ta không được nói.** Bốn mươi thí nghiệm không làm cho nhiệt kế đúng hơn. Nếu mỗi độ của nó dài quá nửa phần trăm, thì cả bốn mươi thí nghiệm sai nửa phần trăm. Giá trị trung bình thấp hơn giá trị ngày nay 0,6 phần trăm, trong khi độ không đảm bảo do độ phân tán chỉ là 0,3 phần trăm. Có một cái gì đó nhỏ và không đổi đang ẩn ở đây. Chúng tôi không biết đó là gì.

## Thay đổi một điều

- Chỉ dùng ba thí nghiệm đầu. Bây giờ độ không đảm bảo lớn đến đâu? Nếu là bạn, bạn có đem in con số ấy không?
- Trong sáu thí nghiệm, ở thí nghiệm nào phần hiệu chỉnh cho căn phòng nhỏ hơn độ phân tán? Nếu được chọn nhiệt độ của hầm, bạn sẽ làm gì?
- Tệp `data/P3/joule-1850/extract/water.csv` có cả bốn mươi thí nghiệm, kèm các lượt đứng yên. Hãy vẽ độ ấm thêm lúc đứng yên theo $d$, và tự tìm ra đường thẳng của chúng tôi.
