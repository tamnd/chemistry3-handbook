---
title: Các thuốc nhuộm của Kuhn
source: content/Q1-quantum-chemistry/02-waves-in-boxes/08-the-dyes-of-kuhn.md
source_hash: 3af0d02b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bốn con số, một máy tính cầm tay và giấy kẻ ô. Một chương trình đã chép các con số, và lần chép thứ hai khớp với lần đầu. Chưa có người nào so chúng với trang gốc.

## Câu hỏi

Cái hộp ở @sec:box-jump quá ngắn cho cả bốn thuốc nhuộm. Ngắn quá bao nhiêu? Và *một* đoạn thêm vào có chữa được cả bốn không?

::: lab lab:box-the-dyes-of-kuhn (Một đoạn thêm cho bốn thuốc nhuộm) {kind=data data=cyanine-dyes}

Ở đây mọi việc đều làm với những con số. Đừng mua và đừng hoà tan các thuốc nhuộm này.

Bước sóng mà bốn thuốc nhuộm hấp thụ mạnh nhất [@lakehead2013, Table 7.1]:

| Số electron $N$ | 6 | 8 | 10 | 12 |
| --- | ---: | ---: | ---: | ---: |
| $\lambda$, nm | 423 | 557 | 650 | 758 |

**Việc của bạn.**

1. **Cái hộp mà mỗi thuốc nhuộm cần.** Hãy đảo @eq:box-gap lại: chiều dài $L$ nào cho đúng photon đo được? Tính bằng số thì $L = \sqrt{0{,}376\,(N+1)\,\lambda/1239{,}8}$, với $L$ và $\lambda$ tính bằng nm.
2. **Đoạn thêm.** Lấy mỗi chiều dài trừ đi $N \times 0{,}139$ nm. Bạn được bốn đoạn thêm. Chúng có bằng nhau không?
3. **Một con số cho tất cả.** Chọn một đoạn thêm $d$, rồi tính bốn bước sóng với $L = N \times 0{,}139\ \mathrm{nm} + d$. Trước hết hãy thử $d$ = 0,05 và 0,12 nm. Rồi tìm $d$ cho tổng bình phương các sai số nhỏ nhất.
4. **Còn lại gì.** Viết ra bốn sai số ứng với $d$ tốt nhất của bạn. Chúng có theo quy luật nào không?
5. **Một dự báo.** Hai cái hộp nói gì về một thuốc nhuộm có $N = 14$?

:::

## So sánh

Hãy tự làm trước. Đây là các số của chúng tôi.

- **Các cái hộp.** 0,948; 1,233; 1,473 và 1,729 nm.
- **Các đoạn thêm.** 114, 121, 83 và 61 pm. Cả bốn đều dương, và không đoạn nào dài hơn một liên kết 139 pm. Vậy ở mỗi phía, cái hộp kết thúc xa hơn quy tắc đơn giản của Kuhn chừng nửa liên kết. Với một bức tường mềm, đó là một con số hợp lí, mà trong phép tính không có gì bắt nó phải như thế.
- **Một con số.** Với 50 pm, mô hình cho 368, 495, 622 và 749 nm. Với 120 pm, nó cho 429, 556, 683 và 811 nm. Giá trị tốt nhất chừng 95 pm, tức 0,68 của một liên kết.
- **Còn lại gì.** Với 95 pm, bốn bước sóng là 407, 534, 661 và 788 nm. Các sai số là −16, −23, +11 và +30 nm. Trước đó chúng đi từ −52 đến −104.
- **Dự báo.** 832 nm khi không có đoạn thêm và 916 nm khi có. Hãy nhìn lại quy luật của bạn trước khi tin số nào trong hai số ấy.

Kuhn cũng đã làm việc này, với đúng bốn thuốc nhuộm ấy. Ông thêm vào chiều dài hai phần ba liên kết, vì đám mây của hai vòng benzene làm cho tường ở đó mềm hơn [@kuhn1949, footnote f]. Phép khớp của chúng tôi cho 0,68.

**Các số liệu nói gì.** Một đoạn thêm lấy đi phần lớn chỗ lệch. Vậy một phần khá lớn của sai số thuộc về hai đầu.

**Điều còn lại.** Khi mạch dài ra, các sai số đi từ âm sang dương. Các bước thật là 134, 93 và 108 nm, còn cái hộp thì lúc nào cũng cho chừng 127. Kéo dài hai đầu không đổi được điều ấy. Trong mô hình có gì đó sai ở *dọc theo mạch*, chứ không phải ở hai đầu. Các electron đẩy nhau, mà mô hình không có lời nào cho chuyện đó. Bốn con số không nói được gì hơn.

**Câu hỏi cuối bài.** Bạn đã thêm một con số tự do vào mô hình, và nó khớp hơn. Nó buộc phải thế: thêm một con số tự do thì chỗ khớp tốt nhất không bao giờ xấu đi. Điều gì sẽ thuyết phục bạn rằng đoạn thêm không chỉ là một miếng vá? Hãy nghĩ đến một thuốc nhuộm có cùng cái mạch mà hai đầu khác đi. Viết ra điều bạn chờ đợi, rồi làm @exr:box-without-the-rings.
