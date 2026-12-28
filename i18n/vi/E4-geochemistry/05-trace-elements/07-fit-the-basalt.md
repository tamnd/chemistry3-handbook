---
title: Khớp mẩu basalt
source: content/E4-geochemistry/05-trace-elements/07-fit-the-basalt.md
source_hash: d8c92dac
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính bằng một chương trình. Chưa ai vẽ các đường ấy bằng tay.

## Câu hỏi {#sec:ppm-fit-question}

Mẩu basalt thứ ba của cùng chuyến khảo sát đang đợi, 561-1-1. Bao nhiêu phần của lớp manti đã nóng chảy để làm ra nó? Lần này bạn làm tất cả. Bạn cần giấy, bút chì, thước kẻ và một máy tính bỏ túi có phím logarit. Không cần hòn đá nào, cũng không cần nhà bếp.

Trước khi bắt đầu, hãy nhìn hàng đầu tiên của bảng dưới đây và so với basalt 558-29-1, mẩu đã cho 7 phần trăm (@sec:ppm-one-that-fits). Phần nóng chảy của 561-1-1 lớn hơn, nhỏ hơn hay gần như nhau? Hãy viết ra điều bạn đoán: ______ phần trăm.

::: lab lab:ppm-fit-the-basalt (Bao nhiêu phần của lớp manti đã nóng chảy?) {kind=data data=E4/basalts-leg-82}

Mọi hàm lượng đều đã chia cho chondrite. Hòn đá là đá manti của ta với 57 phần trăm olivine, 28 phần trăm orthopyroxene và 15 phần trăm diopside, và nó bắt đầu với 2,7.

| | Ce | Nd | Sm | Eu | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt 561-1-1 | 40,9 | 28,0 | 21,8 | 20,0 | 14,8 | 18,0 |
| $D$ | 0,0212 | 0,0310 | 0,0459 | 0,0460 | 0,1272 | 0,1462 |
| Mô hình, $F$ = ____ | | | | | | |
| Mô hình, $F$ = ____ | | | | | | |
| Mô hình, $F$ = ____ | | | | | | |

Table: Tờ giấy của bạn. Basalt theo [@hertogen1985; @lodders2025], $D$ tính từ [@arth1976].

1. **Chọn ba phần nóng chảy.** Lấy một giá trị bạn cho là quá nhỏ, một giá trị bạn thích và một giá trị quá lớn.
2. **Tính.** Tính khối nóng chảy cho từng nguyên tố và từng phần nóng chảy: $C = 2{,}7/(D + F(1-D))$. Đó là 18 con số. Với 5 phần trăm nóng chảy, $F$ bằng 0,05.
3. **Vẽ.** @fig:ppm-lab-paper đã có sẵn basalt. Vẽ thêm ba mô hình của bạn, mỗi mô hình một dấu riêng, và nối các điểm của cùng một mô hình bằng những đoạn thẳng.
4. **Đánh giá bằng mắt.** Đường nào nằm sát hòn đá nhất? Hãy viết ra trước khi sang bước sau.
5. **Đánh giá bằng số.** Với mỗi mô hình, tính $\ln(\text{mô hình}/\text{basalt})$ sáu lần. Bình phương từng số, lấy trung bình của cả sáu, rồi khai căn.
6. **Đi thêm một lần.** Chọn phần nóng chảy thứ tư ở gần giá trị tốt nhất, và xem khoảng cách có nhỏ đi không.
7. **Đổi lúc ban đầu.** Lấy 3,2 thay cho 2,7, rồi làm bước 2 và bước 5 cho 8 phần trăm. Bạn thấy gì?

:::

::: figure fig:ppm-lab-paper {fig=e4-05-lab-paper-for-the-fit width=1}
Giấy cho bài thực hành. Các chấm tròn là basalt 561-1-1. Trục đứng đi theo những *tỉ số* bằng nhau, nên quãng từ 10 đến 20 dài bằng quãng từ 20 đến 40. Dữ liệu theo [@hertogen1985; @lodders2025].
:::

## Chúng tôi tìm được gì {#sec:ppm-fit-found}

Hãy gập trang giấy ở đây cho đến khi bạn có các con số của mình.

| $F$ tính bằng phần trăm | 3 | 5 | 6 | 7 | 8 | 10 | 15 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Khoảng cách tính bằng phần trăm | 40 | 23 | 19 | 20 | 23 | 33 | 58 |

Table: Khoảng cách từ mô hình đến basalt 561-1-1, tính ra. Khoảng cách 0,19 được viết là 19 phần trăm.

Phần nóng chảy tốt nhất ở gần 6 phần trăm, và mọi giá trị từ 5 đến 8 đều gần tốt như thế. Hãy soát các phép tính của bạn với hàng 6 phần trăm: Ce 33,8; Nd 30,3; Sm 26,2; Eu 26,2; Yb 15,0; Lu 13,7.

**Mắt và con số.** Hai bên có đồng ý với nhau không? Mắt nhìn nhiều nhất vào hai đầu của đường, và ở đó cả cerium lẫn lutetium đều nằm trên mọi mô hình tốt. Con số thì tính cả sáu nguyên tố ngang nhau.

**Lệch ở đâu.** Ở 6 phần trăm, mô hình có quá ít cerium và quá nhiều samarium và europium. Biểu đồ thật cong hơn biểu đồ của ta. Nóng chảy nhiều hơn thì mọi số cùng hạ, ít hơn thì mọi số cùng tăng, nên không phần nóng chảy nào chữa được chuyện này. Cái gì chữa được? Một thứ đá có thêm một chút các anh em nhẹ, hoặc những hệ số khác. Số đo lutetium cũng yếu nhất trong sáu số, với độ bất định 0,07 trên 0,46 ppm.

**Lúc ban đầu.** Với 3,2 và 8 phần trăm, khoảng cách lại là 19 phần trăm. Bạn đã đi dọc thung lũng của @fig:ppm-valley-of-pairs. Câu trả lời "6 phần trăm" gắn với giá trị ban đầu 2,7 của ta, và đừng bao giờ nói cái này mà thiếu cái kia.

**Câu trả lời này không chứng minh điều gì?** Hãy viết hai câu của riêng bạn. Đây là hai câu của chúng tôi: Con số không nói rằng lớp manti dưới lỗ khoan đúng là thứ đá mà ta đã chọn. Nó cũng không nói rằng khối nóng chảy đi lên trong một mẻ, vì nhiều giọt trộn lại cũng cho được cùng một biểu đồ.

Bạn vừa làm bằng bút chì điều mà người ta làm bằng máy tính cho hàng nghìn mẩu basalt. Ở trang cuối của Chương 9, công việc này lại đợi bạn với 558-29-1, cùng với một phép định tuổi và một cơn mưa (@lab:wea-a-date-and-a-rain).
