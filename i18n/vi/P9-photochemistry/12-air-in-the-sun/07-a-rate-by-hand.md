---
title: Tính tay một tốc độ
source: content/P9-photochemistry/12-air-in-the-sun/07-a-rate-by-hand.md
source_hash: 3397c60f
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử bài này.** Bài này cũng do một chương trình làm, và ngoài nó ra thì chưa ai làm.

::: lab lab:chp-a-rate-by-hand (Tính tay một tốc độ) {kind=data data=E2/ozone-light materials=none}

*Câu hỏi.* Những photon nào tạo ra các nguyên tử oxygen kích thích ở gần mặt đất? Và điều gì xảy ra với chúng khi ozone ít đi, hoặc khi Mặt Trời xuống thấp?

*Trước khi bắt đầu.* Trong sáu dải màu giữa 294 và 322 nm, dải nào thắng? Tôi đoán: ______. Khi một phần mười lượng ozone mất đi, tốc độ ở mặt đất tăng ______ phần trăm.

| Dải tính bằng nm | Photon ở phía trên không khí, cho mỗi cm² và giây | Cái bóng tính bằng cm² | Hiệu suất ở 298 K |
| :--- | ---: | ---: | ---: |
| 294,1 đến 298,5 | $3{,}40\times 10^{14}$ | $6{,}24\times 10^{-19}$ | 0,95 |
| 298,5 đến 303,0 | $3{,}22\times 10^{14}$ | $3{,}43\times 10^{-19}$ | 0,95 |
| 303,0 đến 307,7 | $4{,}23\times 10^{14}$ | $1{,}85\times 10^{-19}$ | 0,93 |
| 307,7 đến 312,5 | $4{,}95\times 10^{14}$ | $9{,}80\times 10^{-20}$ | 0,47 |
| 312,5 đến 317,5 | $5{,}44\times 10^{14}$ | $5{,}01\times 10^{-20}$ | 0,27 |
| 317,5 đến 322,5 | $5{,}93\times 10^{14}$ | $2{,}49\times 10^{-20}$ | 0,10 |

: Ánh nắng và các cái bóng lấy từ bản báo cáo năm 1985 [@wmo1985], các hiệu suất từ bản báo cáo năm 1997 [@demore1997].

*Các bước.*

1. Cho $N = 9{,}34\times 10^{18}$ phân tử trên mỗi cm² và Mặt Trời ở ngay trên đỉnh đầu. Với mỗi dải, tính $\sigma N$ và phần $\mathrm{e}^{-\sigma N}$.
2. Nhân số photon ở phía trên không khí với phần ấy. Đó là số photon ở mặt đất.
3. Nhân với cái bóng và với hiệu suất. Đó là phần của $J$ do dải này đem lại.
4. Cộng sáu phần lại.
5. Làm lại một lần cho $0{,}9\,N$, và một lần nữa cho Mặt Trời ở 60°, khi đó $N/\cos\theta = 2N$. Nếu ba người cùng làm thì mỗi người nhận một trường hợp.
6. Vẽ ba hàng gồm các phần thành những khối, hàng này trên hàng kia, theo cùng một thang.

*Các câu hỏi.*

- *(a)* $J$ bằng bao nhiêu trong ba trường hợp?
- *(b)* Dải nào thắng trong mỗi trường hợp?
- *(c)* Dải nào tăng với *hệ số* lớn nhất khi một phần mười lượng ozone mất đi? Dải nào đem lại nhiều nhất trong phần tăng thêm?
- *(d)* Nếu không có chút ozone nào, dải nào sẽ thắng?

*Những gì chúng tôi tìm được bằng một chương trình.* Các phần tính theo đơn vị $10^{-5}$ s⁻¹.

| Dải tính bằng nm | $N$ | $0{,}9\,N$ | $2N$ |
| :--- | ---: | ---: | ---: |
| 294,1 đến 298,5 | 0,06 | 0,11 | 0,00 |
| 298,5 đến 303,0 | 0,43 | 0,59 | 0,02 |
| 303,0 đến 307,7 | 1,29 | 1,54 | 0,23 |
| 307,7 đến 312,5 | 0,91 | 1,00 | 0,37 |
| 312,5 đến 317,5 | 0,46 | 0,48 | 0,29 |
| 317,5 đến 322,5 | 0,12 | 0,12 | 0,09 |
| Tổng | 3,27 | 3,83 | 0,99 |

*(a)* Các tổng là $3{,}3$; $3{,}8$ và $1{,}0\times 10^{-5}$ s⁻¹. Bớt một phần mười ozone thì được thêm 17 phần trăm. Mặt Trời ở 60° để lại chưa đến một phần ba. *(b)* Khi Mặt Trời ở ngay trên đỉnh đầu, dải gần 305 nm thắng, kể cả khi có ít ozone hơn. Khi Mặt Trời ở thấp, dải gần 310 nm thắng. Ngọn đồi dời về phía sóng dài hơn. *(c)* Dải đầu tăng với hệ số lớn nhất, 1,8, và nó hầu như chẳng đem lại gì. Dải thứ ba đem lại nhiều nhất, 0,25 trong 0,56. *(d)* Khi ấy dải đầu sẽ thắng. Tích của số photon, cái bóng và hiệu suất của nó là $20\times 10^{-5}$ s⁻¹, lớn hơn mọi dải khác.

*Điều mà bài này không cho thấy.* Chúng tôi lấy một hiệu suất cho cả một dải, và cũng chỉ một cái bóng. Các dải thật không đều đến thế. Hai bản báo cáo là của năm 1985 và năm 1997, và chúng tôi chưa so chúng với những bản mới hơn. Ánh sáng của bầu trời xanh bị thiếu.
:::
