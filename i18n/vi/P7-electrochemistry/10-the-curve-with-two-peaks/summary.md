---
title: Tóm tắt
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/summary.md
source_hash: 9bcaaed8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một điện thế đi lên rồi trở về đòi chất lỏng đứng yên mỗi lúc một nhiều, rồi đòi điều ngược lại. Chất lỏng chỉ cho được những gì lớp của nó để lọt qua. Hai điều ấy cùng nhau làm ra con vịt. @fig:duk-summary-map kể cả câu chuyện.

::: figure fig:duk-summary-map {fig=p7-10-summary-map width=1}
Kim loại đòi gì, con đường cho gì, và chiếc đồng hồ chạy suốt cả hai. Các khung đậm là hai cái mốc bạn thử bằng thước.
:::

1. Trong đường vôn-ampe, điện thế chuyển động với tốc độ đều. Vậy cái trục là một chiếc đồng hồ chạy đi rồi chạy về (@sec:duk-recipe).
2. Với một cặp nhanh, điện thế đặt ra tỉ lệ của hai dạng ở kim loại (@def:duk-half-wave).
3. Dòng điện là phần thiếu ở kim loại chia cho độ dài của vùng vơi. Phần thiếu có giới hạn, độ dài thì không, và vì thế có một cái đỉnh (@sec:duk-gives).
4. Sau đỉnh, kim loại đã cạn. Cái đuôi là một đường cong Cottrell.
5. Trên lượt về, kim loại lấy lại phần sản phẩm còn ở gần. Đó là đỉnh thứ hai.
6. Khuấy lên thì cả hai đỉnh biến mất. Còn lại một bậc thang.
7. Mọi cặp nhanh có hai dạng tan đều có cùng một đường cong. Đỉnh của nó tăng theo nồng độ và theo căn bậc hai của tốc độ quét (@law:duk-peak-current).
8. Ở 25 °C, hai đỉnh cách nhau khoảng 57 mV$/z$, và thế nửa sóng ở chính giữa (@law:duk-two-marks).
9. Hãy đo mỗi đỉnh từ dòng điện sẽ có nếu không có đỉnh ấy.
10. Một màng trên kim loại có đỉnh tăng theo chính tốc độ quét.
11. Điện trở đẩy hai đỉnh ra xa nhau theo dòng điện. Electron chậm đẩy chúng ra xa nhau theo tốc độ quét. Dòng nạp nâng và hạ đường cong (@sec:duk-tell-apart).
12. Nếu thiếu đỉnh thứ hai thì có cái gì đó đã dùng hết sản phẩm. Quét nhanh hơn thì hỏi sớm hơn.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $E = E_1 + vt$ | @eq:duk-ramp | trên lượt đi |
| $c_\mathrm{ox}/c_\mathrm{red} = \mathrm{e}^{zF(E - E_{1/2})/RT}$ | @eq:duk-ask | bước qua nhanh, ở kim loại, hai dạng tự đi nhanh như nhau |
| $j = zFDc^*s/\delta$ | @eq:duk-lack-over-length | chỉ có việc tự đi mang chất phản ứng đến |
| $j_\mathrm{p} = 0{,}4463\,zFc^*\sqrt{zFvD/(RT)}$ | @eq:duk-peak | nhanh, phẳng, đứng yên, nhiều muối thêm vào, hai dạng tan |
| $E_\mathrm{p} = E_{1/2} \pm 28{,}5\ \text{mV}/z$ | @eq:duk-two-marks | như trên, 25 °C, quay đầu ở xa |
| $j_\mathrm{fill} = C_\mathrm{d}v$ | @eq:duk-filling | điện dung không đổi |
| $\Lambda = k/\sqrt{zFvD/(RT)}$ | @eq:duk-race | so việc bước qua với việc tự đi; trên 10 thì là nhanh |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $v$ | tốc độ quét, V/s | @sec:duk-recipe |
| $E_{1/2}$ | thế nửa sóng, V | @sec:duk-asks |
| $s$ | phần chất phản ứng ở kim loại đã phản ứng | @sec:duk-asks |
| $\delta$ | độ dài của vùng vơi, tính từ tiếp tuyến ở kim loại, m | @sec:duk-gives |
| $\tau$ | thời gian cho một nấc điện thế $RT/(zF)$, s | @sec:duk-one-shape |
| $j_\mathrm{p}$, $E_\mathrm{p}$ | mật độ dòng điện và điện thế của một đỉnh | @sec:duk-two-marks |
| $C_\mathrm{d}$ | điện dung của lớp điện kép, F/m² | @sec:duk-filling |
| $k$ | hằng số tốc độ của việc bước qua, m/s | @sec:duk-slow |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| khoảng cách hai đỉnh, một electron, 25 °C | khoảng 57 mV |
| đỉnh thứ nhất quá điểm giữa | 28,5 mV |
| đỉnh thứ nhất, 1 mmol/L, một electron, 0,1 V/s | khoảng 0,2 mA/cm² |
| độ dài của vùng vơi ở đỉnh ấy | khoảng 20 µm |
| tốc độ quét gấp mười | đỉnh cao gấp 3,2 lần |
| dòng nạp ở 0,1 V/s | khoảng 2 µA/cm² |
| 0,1 mA qua 100 ôm | 10 mV |

## Gập sách lại

1. Vẽ một con vịt, và bên cạnh năm điểm của nó, ghi thời gian và trạng thái của chất lỏng.
2. Giải thích cái đỉnh bằng hai câu mà không dùng chữ "điện áp vừa đúng".
3. Bạn nhận được hai đường cong của một cặp, ở 0,1 và ở 1 V/s. Bạn làm ba phép thử nào bằng thước?
4. Một con vịt có khoảng cách 90 mV. Bạn làm thí nghiệm nào tiếp theo, và mỗi câu trả lời nói gì với bạn?
5. Thiếu một đỉnh thứ hai. Bạn nói gì, và bạn thử gì?
