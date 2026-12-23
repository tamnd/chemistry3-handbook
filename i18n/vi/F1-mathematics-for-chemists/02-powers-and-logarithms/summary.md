---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/summary.md
source_hash: b3f62c5b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn định vẽ một cây thước chung cho ion hydrogen của một acid và của một dung dịch kiềm, và nó vượt qua cả Mặt Trăng. Với một cây thước đếm số lần, cũng những vạch ấy chỉ cách nhau 13 cm. @fig:lgs-chapter-map có mọi thứ mọc ra từ một lần đổi thước này.

::: figure fig:lgs-chapter-map {fig=f1-02-chapter-map width=1}
Cả chương trên một trang. Ở giữa là ý tưởng duy nhất, rằng những bước bằng nhau là những số lần bằng nhau. Xung quanh là những chỗ hoá học dùng đến nó.
:::

- *Cây thước luỹ thừa của mười.* Một bước là gấp mười lần. Nhân đôi là 0,30 bước, ở bất kì chỗ nào trên thước.
- *Logarit.* Nó trả lời một câu hỏi: số này là mười mũ mấy? Số không và các số âm không có logarit.
- *Ba quy tắc.* Tích thành tổng, thương thành hiệu, và số mũ xuống dòng thành thừa số. Không có quy tắc nào cho một tổng.
- *Đại lượng.* Logarit chỉ nhận con số thuần tuý. Trước hết hãy chia cho một giá trị quy chiếu, và nói rõ đó là giá trị nào. Với pH là 1 mol/L.
- *Hiệu thì đếm số lần.* Một bước pH 0,30 là gấp hai lần. Một sai số 0,01 là 2,3 % của nồng độ.
- *Số e.* Đó là cái mà số một trở thành khi lớn lên không ngừng với tốc độ 100 % trong một đơn vị thời gian. Trong $\mathrm{e}^{-kt}$, tốc độ mất đi hiện ra ngay trên số mũ.
- *Hai cây thước trong một.* $\ln x$ bằng 2,303 lần $\log_{10} x$. Con số này xuất hiện ở mọi chỗ hai loại gặp nhau.
- *Chu kì bán rã.* Trong mỗi chu kì, một nửa của số đang có mất đi. Sau mười chu kì còn lại một phần nghìn.
- *Đường thẳng.* Hãy chọn các trục mà trên đó định luật là đường thẳng, lấy hằng số từ độ dốc, rồi xem phần dư.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $10^a \times 10^b = 10^{a+b}$ | @eq:lgs-add | luôn đúng |
| $\log_{10}(ab) = \log_{10} a + \log_{10} b$ | @eq:lgs-product | $a$ và $b$ là số thuần tuý và dương |
| $\log_{10}(a/b) = \log_{10} a - \log_{10} b$ | @eq:lgs-quotient | như trên |
| $\log_{10} a^n = n \log_{10} a$ | @eq:lgs-power | $a$ dương |
| $\mathrm{pH} = -\log_{10} ([\ce{H+}]/(\qty{1}{mol/L}))$ | @eq:lgs-ph | dung dịch loãng |
| $A = \log_{10}(I_0/I)$ | @eq:lgs-absorbance | luôn đúng, đây là định nghĩa của $A$ |
| $\Delta_\mathrm{r}G^\circ = -\qty{5.708}{kJ/mol} \times \log_{10} K$ | @eq:lgs-gibbs | 25 °C |
| $\ln x = 2{,}302585 \log_{10} x$ | @eq:lgs-change | $x$ dương |
| $\mathrm{e}^x \approx 1 + x$ | @eq:lgs-small-x | $x$ nhỏ; ở 0,1 thì lệch 0,5 % |
| $N = N_0\,\mathrm{e}^{-kt}$ | @eq:lgs-decay | cùng một tỉ lệ mất đi sau những khoảng thời gian bằng nhau |
| $t_{1/2} = \ln 2/k$ | @eq:lgs-half-life | như trên |
| $\ln p = \text{hằng số} - \Delta_\mathrm{vap}H/(RT)$ | @eq:lgs-vapour | trong một khoảng nhiệt độ hẹp; trên khoảng rộng 80 độ thì lệch đến 2 % |

Các quy tắc là toán học, và không gì có thể làm chúng sai đi. Các định luật ở nửa dưới nói về thiên nhiên, và định luật nào cũng phải được kiểm tra. Một đường thẳng trên đúng tờ giấy là một cách kiểm tra như thế.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\log_{10} x$ | logarit thập phân, một con số thuần tuý | @sec:which-power |
| $\ln x$ | logarit tự nhiên, một con số thuần tuý | @sec:the-number-e |
| $\mathrm{e}$ | cơ số của logarit tự nhiên, 2,71828 | @sec:the-number-e |
| $A$ | độ hấp thụ, một con số thuần tuý | @sec:the-logarithm-of-a-quantity |
| $k$ | hằng số của sự phân rã, 1/s, 1/h hay 1/d | @sec:the-number-e |
| $t_{1/2}$ | chu kì bán rã, chu kì bán huỷ, s, h hay d | @sec:the-number-e |
| $N$, $N_0$ | lượng lúc này và lượng lúc đầu | @sec:the-number-e |
| $\Delta_\mathrm{vap}H$ | nhiệt hoá hơi, kJ/mol | @sec:straight-lines-from-curves |

## Sáu câu hỏi cho ngày mai

Hãy gập sách lại và trả lời vào ngày mai. Câu nào không nhớ ra thì mở lại mục ghi trong ngoặc.

1. Trên cây thước luỹ thừa của mười, số 2 nằm ở đâu giữa 1 và 10, và số 20 nằm ở đâu? (@sec:powers-and-decades)
2. $\log_{10}$ đặt ra câu hỏi nào? Vì sao với số không thì không có câu trả lời? (@sec:which-power)
3. Sai số 0,02 của một pH có nghĩa gì với nồng độ? (@sec:the-logarithm-of-a-quantity)
4. Một chất mất đi 18 % mỗi ngày, mà sau một ngày chỉ mất 17 %. Làm sao cả hai đều đúng? (@sec:the-number-e)
5. Làm sao đọc chu kì bán huỷ từ đồ thị nửa logarit mà không cần tính gì? (@sec:straight-lines-from-curves)
6. Bạn đã kẻ xong đường thẳng tốt nhất qua các điểm. Tiếp theo bạn xem cái gì? (@sec:straight-lines-from-curves)
