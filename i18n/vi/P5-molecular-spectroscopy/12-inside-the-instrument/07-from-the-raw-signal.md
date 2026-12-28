---
title: Từ tín hiệu thô
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/07-from-the-raw-signal.md
source_hash: d206a173
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã làm mọi phép tính của bài thực hành này. Chưa có ai thử nó bằng bảng tính giúp chúng tôi.

## Câu hỏi {#sec:ftr-data-question}

Đây là hai tín hiệu thô ở đầu chương, dưới dạng các con số: 65 536 số đo khi có hydrogen chloride và 65 536 số đo khi không có. *Từ quãng đường nào trở đi thì bạn thấy mỗi vạch có một vạch sinh đôi?*

Hãy nói trước. Cặp sinh đôi ở 2925,91 và 2923,74 cm⁻¹ cách nhau 2,17. Vạch sinh đôi thấy được từ $\delta_\text{max}$ = ______ cm trở đi.

::: remark rem:ftr-what-is-measured (Ở đây cái gì được đo, và cái gì không)
*Vị trí* của các vạch là số đo [@plyler1960, Table 9]. Mọi thứ khác là tính ra: độ mạnh của các vạch, bề rộng 0,15 cm⁻¹ của chúng, ánh sáng của một thanh nóng ở 1300 K, và hai tín hiệu. Chúng tôi thêm nhiễu bằng một chương trình, như thể đã làm mười sáu lượt quét. Không cái máy nào ghi ra những con số này.
:::

::: lab lab:ftr-from-the-raw-signal (Hãy tự làm một phổ) {kind=data data=hcl-raw-signal materials="none"}

Bạn cần một máy tính có chương trình bảng tính, và khoảng một giờ. Nếu không có máy tính, hãy bắt đầu ở bước 5 và dùng bảng bên dưới. Ở đây chất khí chỉ là những con số.

::: figure fig:ftr-data-raw {fig=p5-12-data-raw-hcl width=1}
Các con số của `raw.csv` vẽ thành hình, với bốn quãng đường của bài. Thang chia tính theo phần triệu của cú vọt khi máy trống. Sau chỗ ngắt nó mịn hơn một nghìn lần. Tính ra cho bài này, với nhiễu do chúng tôi tạo ra.
:::

1. Mở tệp `raw.csv` của bộ dữ liệu `hcl-raw-signal`. Cột A là số thứ tự của lần đọc, B là tín hiệu khi có chất khí và C là tín hiệu khi không có, cả hai tính theo phần triệu của cú vọt. Ở hàng đầu tiên của C có con số nào, và vì sao?
2. **Tìm chất khí.** Lập một cột B trừ C. Hãy nhìn các lần đọc từ 200 đến 400, rồi từ 700 đến 900. Đoạn thứ hai cách cú vọt nửa milimét. Có gì khác?
3. **Làm kết thúc êm.** Với quãng đường có $n$ số đo, cột D nhận trọng số $\tfrac12 + \tfrac12\cos(\pi A/n)$, và hàng đầu tiên nhận một phần hai, vì số đo ở giữa thuộc về cả hai phía. Hãy bắt đầu với $n$ = 8192.
4. **Hỏi một màu.** Viết số sóng vào một ô, chẳng hạn 2925,8. Độ sáng khi có chất khí là tổng của B nhân D nhân sóng thử: `=SUMPRODUCT(B2:B8193, D2:D8193, COS(2*PI()*F1*A2:A8193/15798))`, nếu số sóng nằm ở F1. Làm như vậy với C. Độ hấp thụ là trừ logarit của tỉ số. Hãy so nó với bảng. Rồi làm tiếp với các màu khác, và với $n$ = 16 384; 32 768 và 65 536.
5. **Vẽ.** Vẽ bốn cột của bảng vào cùng một đồ thị, hoặc vẽ tay trên giấy kẻ ô.
6. **Quyết định.** Ở những cột nào bạn thấy hai đỉnh? Ở cột nào có một thung lũng sâu giữa hai đỉnh?
7. **Độ cao.** Hãy so con số lớn nhất của mỗi cột. Khi quãng đường giảm một nửa, chúng nhỏ đi mấy lần?
8. **Nhiễu.** Bảng thứ hai cho thấy một đoạn mà ở đó chất khí không có vạch nào. Hãy bỏ các dấu và cộng hai mươi con số lại, một lần cho một lượt quét và một lần cho trung bình của mười sáu lượt. Chia hai tổng cho nhau. Bạn đã dự đoán bao nhiêu? Nếu có bảng tính, hãy làm như vậy với cả một trăm chỗ.

Độ hấp thụ tính theo phần nghìn với bốn quãng đường, từ `spectra.csv`:

| cm⁻¹ | Một phần tám, 0,52 cm | Một phần tư, 1,04 cm | Một nửa, 2,07 cm | Tất cả, 4,15 cm |
| ---: | ---: | ---: | ---: | ---: |
| 2922,8 | 15 | 4 | 2 | 2 |
| 2923,0 | 19 | 11 | 4 | 4 |
| 2923,2 | 22 | 24 | 7 | 6 |
| 2923,4 | 24 | 38 | 31 | 15 |
| 2923,6 | 26 | 48 | 75 | 83 |
| 2923,8 | 27 | 50 | 88 | 132 |
| 2924,0 | 28 | 43 | 49 | 29 |
| 2924,2 | 29 | 31 | 14 | 9 |
| 2924,4 | 32 | 18 | 6 | 5 |
| 2924,6 | 35 | 8 | 6 | 5 |
| 2924,8 | 40 | 6 | 5 | 5 |
| 2925,0 | 46 | 13 | 8 | 7 |
| 2925,2 | 52 | 33 | 11 | 10 |
| 2925,4 | 58 | 65 | 27 | 20 |
| 2925,6 | 63 | 100 | 96 | 55 |
| 2925,8 | 66 | 125 | 213 | 281 |
| 2926,0 | 66 | 126 | 222 | 318 |
| 2926,2 | 62 | 102 | 107 | 63 |
| 2926,4 | 56 | 67 | 30 | 20 |
| 2926,6 | 47 | 35 | 11 | 10 |
| 2926,8 | 38 | 14 | 7 | 6 |
| 2927,0 | 28 | 4 | 4 | 4 |

Và đoạn yên tĩnh, tính theo phần trăm nghìn, hai mươi chỗ đầu tiên trong một trăm chỗ của `quiet.csv`:

| Lượt quét | Độ hấp thụ ở 2400, 2401 và cứ thế đến 2419 cm⁻¹ |
| --- | ---------------------------------------------------------------- |
| 1 | 89; 67; 34; −7; −85; −65; −14; 254; −42; 82; 119; −112; 90; 62; −67; 88; −12; −35; −21; −14 |
| 16 | −9; −4; −17; 1; 3; 18; 30; −1; 23; 8; 17; −13; 5; 13; −32; −5; −29; 2; −23; −3 |

:::

## Chúng tôi tìm thấy gì {#sec:ftr-data-found}

Hãy làm phần của bạn trước.

::: figure fig:ftr-data-lengths {fig=p5-12-data-three-lengths width=1}
Bảng vẽ thành đường cong, cho mọi số đo, một phần tư và một phần tám số đo. Các chấm là những con số của bảng. Tính ra.
:::

**Hàng đầu tiên** của C ghi 999 988 chứ không phải một triệu. Đó là nhiễu. Ở cột B là 998 331: chất khí chỉ lấy một phần sáu trăm của toàn bộ ánh sáng. Cả một dải mà chỉ có chừng ấy, nếu bạn nhìn mọi màu cùng lúc!

*Gần nửa milimét* bạn tìm thấy gói đầu tiên của những gợn sóng nhỏ. Ở đó mọi vạch lại cùng nhịp, vì chúng cách nhau khoảng 20 cm⁻¹ (@sec:ftr-where-is-the-gas).

**Cặp sinh đôi.** Với một phần tám, có một ngọn đồi với sườn thoai thoải ở bên trái. Với một phần tư, có hai đỉnh, nhưng thung lũng giữa chúng còn chưa xuống đến mặt đất. Với một nửa và với mọi số đo, có hai vạch tách rời. Quy tắc nói 0,46 cm. Thật ra 0,52 cm vẫn chưa đủ, còn 1,04 cm thì đủ, vì chúng tôi dùng kết thúc êm và vì một vạch cao gấp ba lần vạch sinh đôi của nó.

**Các độ cao** tụt từ 318 xuống 222, 126 và 66. (Bảng có bước 0,2 nên nó vừa trượt qua đỉnh.) Khi cái máy đã cùn hơn vạch, nửa quãng đường cho nửa độ cao.

**Nhiễu.** Hai tổng là 1359 và 256, và tỉ số của chúng là 5,3. Định luật căn bậc hai nói 4. Định luật có sai không? Hai mươi chỗ là ít, và sự ngẫu nhiên đùa với chúng. Trong tệp có năm nhóm hai mươi chỗ, và chúng cho 5,3; 4,5; 4,1; 1,6 và 1,9. Cả một trăm chỗ cho 5266 và 1601, tỉ số 3,3. Con số 4 là cái bạn tiến gần đến khi lấy nhiều chỗ. Một định luật về nhiễu không hứa điều đó cho hai mươi chỗ.

**Dữ liệu nói gì.** Quãng đường quyết định bạn tách được cái gì, và số lượt quét quyết định phổ yên đến đâu.

**Điều mà dữ liệu không nói.** Một cái máy thật cư xử ra sao. Máy thật có một tấm tách chùm làm các màu chậm lại những lượng khác nhau, một tấm gương run rẩy, và không khí có nước trong đó. Thư viện của cơ quan bảo vệ môi trường có những tín hiệu với tất cả những điều ấy [@epaftir2026]. Bài thực hành của chúng tôi không cần đến chúng.

**Thay đổi một điều.** Hãy dùng một nửa số đo, nhưng không có kết thúc êm: trọng số nào cũng là 1, và chỉ hàng đầu tiên giữ một phần hai của nó. Trước khi tính: con số ở 2926,0 sẽ lớn hơn hay nhỏ hơn 222? Và bạn được gì ở 2924,6 và ở 2925,0? (Bạn được 360, và *nhỏ hơn 0* ở cả hai chỗ kia. Đó là những cái tai của @sec:ftr-windows.)
