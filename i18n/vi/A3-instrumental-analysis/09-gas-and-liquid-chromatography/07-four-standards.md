---
title: Bốn dung dịch chuẩn từ một tệp mở
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/07-four-standards.md
source_hash: d9c64f07
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Aachen, một nhóm nghiên cứu đã cho bốn dung dịch của một chất furan chạy qua một cột sắc kí lỏng, và năm 2023 họ đặt mọi tệp lên một máy chủ mở [@fischer2023]. Trong F5, chính các tệp ấy được đọc bằng một chương trình. Ở đây bạn cần một cây bút chì, và câu hỏi của bạn thì khác: *một đường thẳng đi qua bốn điểm tốt đến đâu?*

::: lab lab:clm-four-standards (Bốn dung dịch chuẩn) {kind=data data=F5/liquid-chromatogram}

Chúng tôi đã đọc các con số này từ các tệp. Đường nền là một đường thẳng từ 4,7 đến 5,2 phút. Các tệp không ghi đơn vị của tín hiệu, nên nó được tính theo đơn vị của đầu dò.

| Nồng độ (mg/mL) | Thời gian (phút) | Chiều cao | $w_{1/2}$ (phút) | Đuôi | Diện tích |
| ------------------ | ------------ | ------------ | ------------ | ------------ | ------------ |
| 0,10 | 4,928 | 117 340 | 0,0907 | 1,46 | 11 700 |
| 0,25 | 4,928 | 290 731 | 0,0909 | 1,21 | 29 176 |
| 0,50 | 4,928 | 602 133 | 0,0893 | 1,31 | 59 524 |
| 1,00 | 4,928 | 1 314 180 | 0,0839 | 1,22 | 124 375 |

Số ghi ở cột "Đuôi" là phần bên phải của bề rộng chia cho phần bên trái, cả hai đo ở một phần mười chiều cao. Với một ngọn đồi không có đuôi, nó bằng 1.

::: figure fig:clm-four {fig=a3-09-data-lab-four-peaks width=1}
Bốn pic từ các tệp mở, vẽ pic này phía trên pic kia, mỗi pic trên đường nền của nó.
:::

1. *Đoán.* Hãy nhìn @fig:clm-four. Con số nào phải giống nhau ở cả bốn hàng, con số nào phải tăng theo nồng độ, và con số nào muốn sao cũng được?
2. *Số đĩa.* Tính $N$ cho mỗi hàng. Các số đọc cách nhau 0,011 phút. Giá trị cuối cùng có phải là chuyện đáng nói không?
3. *Chiều cao hay diện tích?* Ở mỗi hàng, chia diện tích cho nồng độ, rồi chia chiều cao cho nồng độ. Thương số nào ổn định hơn?
4. *Một đường thẳng.* Đường thẳng khớp nhất với bốn diện tích là $125\,607\,c - 1899$, và các điểm nằm quanh nó với độ phân tán 1330. Một dung dịch chưa biết cho diện tích 45 000. Nồng độ của nó là bao nhiêu?
5. *Pic khổng lồ.* Trong mỗi tệp, dung môi tạo ra ở phía trước một pic cao khoảng 3 820 500 đơn vị. Vì sao không thể dùng nó để so lượng mẫu đã bơm vào mỗi lần?
6. *Còn thiếu gì?* Mỗi dung dịch chỉ được bơm một lần. Bảng này không thể cho bạn thấy sai số nào?

:::

## So sánh {#sec:clm-four-compare}

**Phần đoán.** Thời gian phải giống nhau, và quả đúng vậy, đến tận chữ số cuối cùng. Diện tích phải tăng theo nồng độ. Cái đuôi thì muốn sao cũng được, chừng nào chất ấy chưa làm cột quá tải.

**Số đĩa.** Từ trên xuống dưới, $N$ là 16 350; 16 280; 16 870 và 19 110. Ba số đầu khớp nhau. Số cuối lớn hơn số thứ ba 13 phần trăm, vì bề rộng của nó nhỏ hơn nửa khoảng cách giữa hai số đọc. Vậy nó nằm ở ranh giới giữa ngẫu nhiên và chuyện đáng nói. Chúng tôi không biết lí do, và các tệp cũng không ghi lí do nào.

**Chiều cao hay diện tích.** Diện tích chia cho nồng độ cho 117,0; 116,7; 119,0 và 124,4 nghìn. Chiều cao chia cho nồng độ cho 1173, 1163, 1204 và 1314 nghìn. Giữa giá trị nhỏ nhất và lớn nhất có 7 phần trăm với diện tích và 13 phần trăm với chiều cao. Vậy diện tích thắng, như @sec:clm-area đã nói. Nhưng nó không thắng nhiều như người ta mong. Ở cả hai dãy, giá trị cuối đều cao, và một đường thẳng đi qua gốc toạ độ không mô tả tốt giá trị ấy. Chúng tôi kể cho bạn điều này vì các con số nói thế.

**Đường thẳng.** $c = (45\,000 + 1899)/125\,607 = 0{,}373$ mg/mL. Theo quy tắc cho một đường thẳng ở Tập A1 (@sec:cal-runner), độ không đảm bảo là 0,012 mg/mL, khoảng 3 phần trăm. Chỉ có bốn điểm mà đã phải rút ra hai con số, nên chính độ không đảm bảo này cũng không được biết rõ.

**Pic khổng lồ.** Đỉnh của nó phẳng. Con số ghi ở đó chỉ là mức cao nhất của thang đo (@ex:clm-top-of-the-scale).

**Còn thiếu gì.** Sai số từ lần bơm mẫu này sang lần khác. Nếu bộ lấy mẫu lấy dư 5 phần trăm ở một dung dịch, điểm ấy nằm quá cao mà không ai biết được. Bơm mỗi dung dịch hai lần thì thấy được sai số này, và một chất nội chuẩn thì chữa được nó (@sec:clm-friend).
