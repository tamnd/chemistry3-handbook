---
title: Sáu cái ống, một đường cong
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/07-six-pipes-one-curve.md
source_hash: 7e9c3c18
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @sec:cnv-cloud-and-line, một đám mây điểm đã rơi vào một đường. Ở đây bạn tự tay làm điều đó. Bạn cần bút chì, máy tính bỏ túi và giấy.

::: lab lab:cnv-hundred-pipes (Kéo đám mây lại) {kind=data data=T2/smooth-pipes}

**Các con số.** Stanton và Pannell thổi không khí và ép nước qua những ống nhẵn, rồi đo xem thành ống ghì dòng chảy lại mạnh đến đâu [@stantonpannell1914]. Đây là chín trong số 74 phép đo của họ. Độ nhớt được suy ra từ số Reynolds mà họ in.

| | Chất lưu | $d$, mm | $\bar u$, m/s | $\tau_\mathrm s$, Pa | $\rho$, kg/m³ | $\eta$, mPa s |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| A | nước | 12,55 | 0,386 | 0,73 | 999 | 1,11 |
| B | nước | 12,55 | 1,16 | 5,03 | 999 | 1,14 |
| C | nước | 12,55 | 5,24 | 69,3 | 999 | 1,11 |
| D | không khí | 28,55 | 3,11 | 0,0544 | 1,226 | 0,0181 |
| E | không khí | 28,55 | 9,85 | 0,402 | 1,226 | 0,0181 |
| F | không khí | 126,2 | 10,04 | 0,292 | 1,219 | 0,0182 |
| G | không khí | 126,2 | 31,72 | 2,215 | 1,219 | 0,0182 |
| H | dầu | 101,3 | 0,0802 | 2,72 | 930 | 444 |
| I | dầu | 101,3 | 0,549 | 17,7 | 930 | 424 |

1. Vẽ $\tau_\mathrm s$ theo $\bar u$, trên cả hai trục mỗi luỹ thừa của mười là một bước dài như nhau. Bạn có kẻ được một đường qua chín điểm không?
2. Tính $\mathrm{Re} = \rho\bar ud/\eta$ và $f = 8\tau_\mathrm s/(\rho\bar u^2)$ cho từng hàng. Nếu có nhiều người, hãy chia nhau các hàng.
3. Vẽ $f$ theo $\mathrm{Re}$ trên những trục cùng kiểu. Hàng nào thuộc về dòng chảy êm?
4. Với hàng H và I, tính $64/\mathrm{Re}$, với các hàng khác, tính $0{,}316\,\mathrm{Re}^{-1/4}$. Mỗi điểm lệch khỏi đường của nó bao nhiêu phần trăm?
5. Đường thứ hai được lập cho $\mathrm{Re}$ dưới 100 000. Hàng nào nằm ngoài phạm vi, và nó lệch về phía nào?
6. Bây giờ hãy đoán trước một điều không có trong bảng. Nước có $\eta$ = 1,00 mPa s chảy 2,0 m/s qua một ống nhẵn 50 mm. Ma sát ở thành ống mạnh bao nhiêu?

:::

## Các con số nói gì {#sec:cnv-pipes-answer}

Hãy che phần này lại cho đến khi bạn có bảng của riêng mình.

| | $\mathrm{Re}$ | $f$ | Đường | Lệch |
| --- | ---: | ---: | ---: | ---: |
| A | 4360 | 0,0392 | 0,0389 | +1 % |
| B | 12 800 | 0,0299 | 0,0297 | +1 % |
| C | 59 200 | 0,0202 | 0,0203 | 0 % |
| D | 6010 | 0,0367 | 0,0359 | +2 % |
| E | 19 000 | 0,0270 | 0,0269 | +1 % |
| F | 84 900 | 0,0190 | 0,0185 | +3 % |
| G | 268 000 | 0,0144 | 0,0139 | +4 % |
| H | 17 | 3,64 | 3,76 | −3 % |
| I | 122 | 0,51 | 0,52 | −4 % |

Chín giá trị ma sát nằm giữa 0,05 Pa và 69 Pa, và không đường nào đi qua hết được. Trong hình vẽ thứ hai, chúng nằm trên hai đường. Hàng H và I là dòng chảy êm, và chúng ở gần $64/\mathrm{Re}$. Hai hàng dầu lệch 3 và 4 phần trăm. Hàng A đến F lệch khỏi đường kia nhiều nhất là 3 phần trăm. Hàng G có $\mathrm{Re}$ = 268 000, ở ngoài phạm vi, và nằm cao hơn đường 4 phần trăm. Đi xa hơn nữa thì tệ hơn. Ở 430 000, giá trị lớn nhất của bộ số liệu, nước nằm cao hơn đường 13 phần trăm. Công thức thực nghiệm bị đem dùng ngoài phạm vi của mình thì không hề báo cho bạn biết.

Với câu hỏi cuối, $\mathrm{Re}$ là 100 000, vậy $f$ = 0,0178 và $\tau_\mathrm s = \tfrac f8\rho\bar u^2$ = 8,9 Pa. Năm 1914 không ai đo cái ống này. Đường cong biết nó, vì đường cong chỉ biết một con số.

Cả bộ 74 hàng là một phần của dự án (`T2/smooth-pipes`). Trong đó bạn còn thấy cái ống nhỏ nhất, 3,6 mm, nơi dòng chảy giữ được êm lâu hơn một chút so với các ống khác.
