---
title: Trở lại với sô cô la
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/09-the-chocolate-once-more.md
source_hash: c53660d2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một bảng tính và 62 con số lấy từ mạng. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Trong @sec:man-the-guess chúng ta đã bỏ phòng D019 ra ngoài, và chúng tôi hứa rằng bạn sẽ lo chuyện của nó. Phòng này báo cáo 0,00; 0,06 và 0,06 mg/kg cadmium trong sô cô la. Bạn có được phép bỏ nó không? Và câu chuyện của thí nghiệm phụ thuộc bao nhiêu vào một hàng này?

Hãy viết ra một phỏng đoán: khi có D019, độ phân tán giữa các phòng sẽ gấp ______ lần khi không có nó.

::: lab lab:man-chocolate (Trở lại với sô cô la) {kind=data data=nist-cadmium-2020}

**Lấy số liệu.** Chúng nằm trong Table 2-2 của báo cáo NIST về thí nghiệm này [@barber2020], và trong một bảng nhỏ của cuốn sách này, `data/F3/nist-cadmium-2020/extract/cadmium.csv`. Mỗi hàng là một phòng với nhiều nhất ba kết quả, cho sô cô la và cho mẫu thứ hai, một loại bơ đậu phộng. Một ô như `<0.010` nói rằng phòng ấy không thấy được một lượng ít như thế. Nếu máy tính của bạn viết số thập phân bằng dấu phẩy, trước hết hãy đổi các dấu chấm thành dấu phẩy.

**Việc của bạn.**

1. **Nhìn.** Liệt kê mọi kết quả của sô cô la, và vẽ xem mỗi giá trị gặp mấy lần, theo từng bước 0,005 mg/kg. Theo bạn thì điểm giữa ở đâu?
2. **Tách hai phần.** Tính $s_\mathrm{r}$, $s_\mathrm{L}$ và $s_\mathrm{R}$ cho 20 phòng không có D019. Với D024, phòng có hai kết quả, chỉ tính một bậc tự do thay vì hai.
3. **Khi có D019.** Làm như thế cho cả 21 phòng. Phần nào trong hai phần tăng nhiều hơn?
4. **Tìm một nguyên nhân.** Đọc lại hàng của D019, và đếm các chữ số. Số 0,00 có thể có nghĩa gì? Rồi hãy nhìn hàng của cùng phòng ấy ở bơ đậu phộng.
5. **Hai cách tìm điểm giữa.** Tính trung bình và trung vị của các phòng, khi có và khi không có D019.
6. **Quy tắc.** Quy tắc Horwitz cho bao nhiêu với lượng chất này?
7. **Giấy chứng nhận.** NIST chứng nhận 0,0734 ± 0,0077 mg/kg, một khoảng cho 95 phần trăm. Trung bình của 20 phòng có đạt @eq:man-known-bottle không?
8. **Ít chữ số hơn.** Làm tròn mọi kết quả của 20 phòng đến hai chữ số sau dấu phẩy, như D019 đã làm. Tách hai phần lại lần nữa.

:::

## So sánh

Hãy tự làm trước.

- **Nhìn.** Phần lớn kết quả nằm từ 0,065 đến 0,075 (@fig:man-data-histogram). Số 0,00 đứng một mình ở xa.

::: figure fig:man-data-histogram {fig=f3-11-data-histogram-cadmium width=0.95}
Cả 62 kết quả của cadmium trong sô cô la, theo từng bước 0,005 mg/kg. Ba kết quả của D019 có màu nâu đỏ. Dải màu là giá trị chứng nhận với khoảng cho 95 phần trăm. Dữ liệu: [@barber2020, Table 2-2].
:::

- **Hai phần, và điểm giữa.** Bảng có các con số tính bằng mg/kg. Nếu chữ số cuối của bạn lệch một đơn vị, bạn đã tính hai kết quả của D024 theo cách khác, và điều đó không hại gì.

| | $s_\mathrm{r}$ | $s_\mathrm{L}$ | $s_\mathrm{R}$ | $s_\mathrm{R}$, phần trăm | Trung bình | Trung vị |
| --------------------- | ------ | ------ | ------ | ---- | ------ | ------ |
| 20 phòng, không có D019 | 0,0032 | 0,0047 | 0,0056 | 8,0 | 0,0704 | 0,0703 |
| cả 21 phòng | 0,0082 | 0,0067 | 0,0106 | 15 | 0,0690 | 0,0701 |
| cả 21 phòng, bỏ riêng số 0,00 | 0,0031 | 0,0051 | 0,0060 | 8,5 | 0,0700 | 0,0701 |

Một kết quả trong 62 làm $s_\mathrm{R}$ lớn gần gấp đôi. Phần *bên trong* tăng nhiều nhất, gấp 2,6 lần, vì số 0,00 đứng cạnh hai kết quả 0,06 trong cùng một hàng. Trung vị dời 0,0002 còn trung bình dời 0,0014.

- **Một nguyên nhân.** D019 viết hai chữ số sau dấu phẩy. Một số 0 thật thì không thể có, vì trong sô cô la có cadmium và chính phòng ấy đã tìm thấy nó hai lần. Ô ấy có thể là một phần mẫu bị mất, một ô trống mà chương trình biến thành số 0, hay một kết quả thấp hơn mức mà máy thấy được. Ở bơ đậu phộng, hàng của D019 là 0,05; 0,0003 và 0,001, lại là một kết quả giống các phòng khác và hai kết quả gần 0. Vậy đã có chuyện xảy ra hơn một lần, và nó xảy ra với từng phần mẫu. Bản báo cáo đánh dấu D019 là có thể bất thường ở cả hai mẫu và không nêu nguyên nhân. Chúng tôi không biết nguyên nhân.
- **Quyết định.** @fig:man-data-choice có ba cách. Chúng tôi bỏ số 0,00, vì số 0 không thể là lượng cadmium của sô cô la này, và chúng tôi nói rõ như vậy. Nếu bạn bỏ cả hàng, bạn được gần như cùng kết quả. Nếu bạn giữ lại tất cả, hãy lấy trung vị.

::: figure fig:man-data-choice {fig=f3-11-data-choice width=1}
Một hàng, ba quyết định. Mỗi thanh có trung bình của các phòng ở giữa và dài một $s_\mathrm{R}$ về mỗi phía. Vạch nhỏ là trung vị. Tính từ [@barber2020, Table 2-2].
:::

- **Quy tắc.** Với 0,07 mg/kg, nó cho 24 phần trăm. Thí nghiệm có một phần ba số này, và cả khi có D019 thì vẫn ở dưới nó.
- **Giấy chứng nhận.** Hai mươi trung bình phân tán 0,0050, nên trung bình của chúng có độ không đảm bảo $0{,}0050/\sqrt{20} = 0{,}0011$. Giấy chứng nhận có $u_0 = 0{,}0039$ mg/kg. Khoảng cách là 0,0030, còn giới hạn là $2\sqrt{0{,}0011^2+0{,}0039^2} = 0{,}0080$. Trung bình này đạt.
- **Ít chữ số hơn.** Với hai chữ số sau dấu phẩy, phép tách cho $s_\mathrm{r} = 0{,}0041$ và $s_\mathrm{L} = 0{,}0044$ mg/kg. Độ phân tán giữa các phòng gần như không đổi. Nhưng các lần lặp lại có vẻ phân tán nhiều hơn, vì làm tròn theo từng bước 0,01 thêm vào mỗi kết quả một sai số đến 0,005. Cùng lúc đó, mười phòng bây giờ có ba kết quả bằng nhau. $s$ của chúng bằng 0, và số 0 này cũng không thật.

## Nếu bạn muốn đi tiếp

Hãy làm như thế với bơ đậu phộng. Hai phòng, D002 và D036, chỉ báo cáo rằng họ không thấy được cadmium. Bạn làm gì với một "<0,010" trong một trung bình? Và phòng kia muốn nói gì khi viết "<0,000"? Khi không có hai phòng này và không có D019, còn lại 19 phòng, và độ phân tán $s_\mathrm{R}$ của chúng là 9,6 phần trăm của 0,054 mg/kg. Khi có D019 thì là 21 phần trăm. Ở đây bạn chọn quyết định nào trong ba quyết định?
