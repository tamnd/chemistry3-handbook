---
title: Con mực trong chín loại nước
source: content/P7-electrochemistry/08-walls-that-choose/06-a-squid-in-nine-waters.md
source_hash: d431d528
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một máy tính bỏ túi hay một bảng tính. Chương này không có bài nào làm bằng tay với vật thật. Muốn đo điện áp qua một bức tường thì cần hai điện cực so sánh yên tĩnh và một đồng hồ gần như không cho dòng điện qua, và không căn bếp nào có những thứ ấy. Và trong cuốn sách này, không cơ thể nào nằm trong một mạch điện: không phải của bạn, cũng không phải của một con vật.

## Câu hỏi

Phương trình Goldman đã được chỉnh cho khớp trong nước biển. Nó còn khớp khi nước thay đổi không? Một mô hình mới chỉnh cho khớp một lần thì là một lời đoán. Một mô hình đứng vững qua chín loại nước mới thì đáng giá hơn.

::: lab lab:wal-squid-of-1949 (Con mực trong chín loại nước) {kind=data data=P7/squid-1949 materials=none}

Hodgkin và Katz đặt những sợi khổng lồ vào nước biển, rồi vào một loại nước khác, và đo xem điện áp thay đổi bao nhiêu [@hodgkin1949]. Các loại nước A, B và C có lượng ion potassium khác. Từ D đến G là nước biển pha loãng bằng dung dịch đường. H và I có nhiều muối hơn.

| nước | $\ce{K+}$ | $\ce{Na+}$ | $\ce{Cl-}$ | thay đổi khi nghỉ, mV | thay đổi ở đỉnh, mV |
| --- | --- | --- | --- | --- | --- |
| A | 0 | 465 | 587 | −3 | +1 |
| B | 15 | 450 | 587 | +2 | −1 |
| C | 20 | 445 | 587 | +4 | −5 |
| D | 7 | 324 | 384 | 0 | −9 |
| E | 5 | 227 | 270 | −2 | −21 |
| F | 3 | 152 | 180 | −2 | −44 |
| G | 2 | 91 | 108 | −4 | −59 |
| H | 10 | 573 | 658 | −1 | +3 |
| I | 10 | 711 | 796 | +2 | +9 |

Các nồng độ tính bằng mmol/L. Các điện áp là bên trong trừ bên ngoài. Bài báo dùng dấu ngược lại. A, B và C được so với nước biển nhân tạo (10 K, 455 Na, 587 Cl), các loại khác so với nước biển (10 K, 455 Na, 540 Cl). Bên trong sợi, ta lấy 345 K, 72 Na và 61 Cl. $RT/F$ là 25,35 mV ở 21 °C.

**Việc của bạn.**

1. Hãy nhìn bảng trước đã. Cột nào cảm nhận ion potassium, và cột nào cảm nhận ion sodium?
2. Tính điện áp khi nghỉ trong nước biển với các tỉ số 1 : 0,04 : 0,45, và ở đỉnh tín hiệu với 1 : 20 : 0,45.
3. Làm như vậy cho nước E, rồi lấy hiệu. So với hai thay đổi đo được.
4. Điền một bảng cho cả chín loại nước. Vẽ thay đổi đo được theo thay đổi tính ra, một lần cho lúc nghỉ và một lần cho đỉnh. Kẻ đường thẳng mà trên đó hai số bằng nhau.
5. Những loại nước nào trượt khỏi đường ấy hơn 6 mV? Chúng có gì chung?
6. Với nước G, hãy tìm tỉ số $P_{\ce{Na}}/P_{\ce{K}}$ cho đúng thay đổi đo được ở đỉnh.
7. Đặt $P_{\ce{Cl}} = 0$ rồi tính lại thay đổi khi nghỉ ở E. Bạn học được gì về chloride?

:::

Hãy tự làm phần của bạn trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh

*Nước biển.* Chúng tôi được −59,9 mV khi nghỉ và +38,2 mV ở đỉnh.

| nước | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nghỉ, tính ra | −4,8 | +2,1 | +4,0 | −0,9 | −1,6 | −2,5 | −3,1 | −0,1 | −0,2 |
| nghỉ, đo được | −3 | +2 | +4 | 0 | −2 | −2 | −4 | −1 | +2 |
| đỉnh, tính ra | +0,5 | −0,3 | −0,5 | −7,7 | −16,0 | −25,5 | −37,9 | +5,2 | +9,9 |
| đỉnh, đo được | +1 | −1 | −5 | −9 | −21 | −44 | −59 | +3 | +9 |

::: figure fig:wal-data-goldman-of-1949 {fig=p7-08-data-goldman-of-1949 width=1}
Thay đổi điện áp đo được, vẽ theo thay đổi tính ra, trong chín loại nước. Trên đường thẳng, hai số bằng nhau. Bên trái: khi nghỉ. Bên phải: ở đỉnh tín hiệu. Nước F và G nằm thấp hơn đường thẳng nhiều. Các chấm lấy từ [@hodgkin1949], tính với các tỉ số của bài báo ấy.
:::

**Lúc nghỉ khớp tốt.** Chỗ trượt lớn nhất chừng 2 mV. Bản thân điện áp khi nghỉ thì tản mát 4 mV từ sợi này sang sợi khác. Nhưng chính các thay đổi cũng chỉ có vài milivôn. Một mô hình nói "chẳng có gì mấy xảy ra" thì dễ được thoả mãn.

**Đỉnh nói nhiều hơn.** Các thay đổi của nó lên đến 59 mV. Bảy loại nước khớp trong khoảng 5 mV. Chiều thì đúng ở cả chín. Điều này ủng hộ mạnh cho ion sodium trong vai ion của tín hiệu: một sợi trong nước ít ion sodium có tín hiệu nhỏ.

**F và G không khớp.** Hai loại nước này có ít ion sodium nhất, và tín hiệu đo được nhỏ hơn tín hiệu tính ra rất nhiều. Ở G, ta cần $P_{\ce{Na}}/P_{\ce{K}} = 2{,}4$ thay cho 20, và các tác giả nói 2,5. Họ cũng giải thích như vậy: trong các loại nước này, bức tường không đạt đến độ thấm đầy đủ cho ion sodium. Bạn cũng có thể nghĩ ra một lí do. Tín hiệu nhỏ là một cú đẩy nhỏ, và cú đẩy nhỏ mở ít cửa hơn. Nhưng đó là một giả thiết mới, và các số liệu này không kiểm tra được nó.

**Chloride đáng kể khi nghỉ.** Không có nó, thay đổi tính ra ở E là −18 mV, trong khi đo được −2. Khi nước biển loãng đi, ion potassium và chloride cùng giảm, và hai tác động của chúng gần như triệt tiêu nhau. Các tác giả tìm ra điều này bằng cách thử.

## Ta chắc đến đâu?

- Các tỉ số được tìm ra bằng chính một phần những con số này. Thử với những sợi khác sẽ là một phép thử khó hơn.
- Các nồng độ bên trong lấy từ những sợi khác và những tác giả khác. Hodgkin và Katz nói rằng chúng "có thể sai đáng kể".
- Mọi thay đổi đều là hiệu, nên điện áp chưa biết ở chỗ tiếp xúc biến mất. Vì thế bảng này tốt hơn một bảng có chín điện áp.
- Một chương trình gõ bảng quét hai lần, và hai bản khớp nhau. Chưa có người nào đặt bài báo cạnh tệp của chúng tôi để so.

## Thay đổi một thứ

- Giữ mọi tỉ số, và cho ion sodium bên trong là 50 hoặc 100 mmol/L thay cho 72. Cột nào dời đi?
- Bảng của mười lăm sợi cũng có trong thư mục số liệu. Lúc nghỉ của nó là 48 ± 4 mV và chiều cao là 88 ± 5 mV, trung bình và độ tản mát. Những sợi nghỉ ở điện áp sâu có tín hiệu cao không? Hãy vẽ đại lượng này theo đại lượng kia.
- Trong thư mục còn một cột thay đổi thứ ba, cho điểm thấp nhất sau tín hiệu. Hãy dự đoán nó với 1,8 : 0 : 0,45 trước khi bạn mở ra.
