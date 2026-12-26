---
title: Tóm tắt
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/summary.md
source_hash: 3435a3f8
translator: agent:vi-2026-12
reviewed_by: ""
---

Lúc nghỉ, hai dòng điện bằng nhau đi qua ranh giới của một kim loại. Điện áp làm nghiêng ngọn đồi giữa hai bên, giúp một dòng và cản dòng kia. Chiều cao đứng trong một số mũ, nên các bước điện áp bằng nhau làm dòng điện nhân lên. @fig:btv-summary-map vẽ con đường ấy.

::: figure fig:btv-summary-map {fig=p7-07-summary-map width=1}
Từ một ngọn đồi đến ba vùng của một phương trình. Các khung đậm là hai con số thuộc về điện cực.
:::

1. Một điện cực đang nghỉ có hai dòng điện cùng độ lớn, ngược chiều nhau. Độ lớn này là mật độ dòng trao đổi $j_0$. Đồng hồ chỉ cho thấy hiệu của chúng.
2. Quá thế $\eta$ là khoảng cách từ một điện cực đến cân bằng của nó (@def:btv-overpotential).
3. Kim loại dương hơn thì hạ thấp bên của ngọn đồi mà ở đó electron còn nằm trong kim loại. Đỉnh hạ theo với phần $1-\alpha$.
4. Vì vậy sự oxi hoá được nhân với $\mathrm{e}^{(1-\alpha)F\eta/RT}$, và sự khử với $\mathrm{e}^{-\alpha F\eta/RT}$. Hiệu của chúng là phương trình của Butler và Volmer (@law:btv-butler-volmer).
5. Gần lúc nghỉ, nó là một đường thẳng, và điện cực trông như một điện trở $RT/(Fj_0)$. $\alpha$ biến mất.
6. Xa lúc nghỉ, chỉ còn một hàm mũ. Dòng điện gấp mười tốn một bước điện áp cố định, đó là độ dốc Tafel.
7. Trên giấy có các luỹ thừa của mười, độ dốc cho $\alpha$, và lối về $\eta = 0$ cho $j_0$. Lối về ấy là niềm tin vào một đường thẳng mà chưa ai đo.
8. Chiều về làm hỏng đầu bên trái của đường Tafel, và một điện trở làm hỏng đầu bên phải. Độ dốc của các bước ngắn cho thấy điều đó.
9. Với một phản ứng có nhiều giai đoạn, độ dốc cho một $\alpha$ *biểu kiến*. Nó có thể loại trừ một cơ chế. Nó không thể chọn ra một cơ chế.
10. Dòng trao đổi của hydrogen trải qua chín luỹ thừa của mười từ kim loại này sang kim loại khác, còn cân bằng thì như nhau trên tất cả.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\eta = E - E_\mathrm{eq}$ | @eq:btv-overpotential | luôn luôn, vì là định nghĩa |
| $j = j_0[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}]$ | @eq:btv-butler-volmer | một giai đoạn, một electron, nguồn cung tốt |
| $j = j_0F\eta/(RT)$ | @eq:btv-small | dưới khoảng 30 mV với $\alpha = 0{,}5$, dưới 6 mV với 0,3 |
| $R_\mathrm{ct} = RT/(Fj_0)$ | @eq:btv-resistance | như trên |
| $\lvert\eta\rvert = b\,\lg(\lvert j\rvert/j_0)$ | @eq:btv-tafel | trên khoảng 80 mV |
| $\Delta\lvert\eta\rvert/\Delta\lg\lvert j\rvert = b + 2{,}303\,R\lvert j\rvert$ | @eq:btv-local-slope | một đường Tafel ở sau một điện trở |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $j_0$ | mật độ dòng trao đổi, A/m², trong các bảng là mA/cm² | @sec:btv-how-large |
| $E_\mathrm{eq}$ | thế của một điện cực đang cân bằng, V | @sec:btv-away-from-rest |
| $\eta$ | quá thế, V | @sec:btv-away-from-rest |
| $\Delta G^\ddagger_0$ | chiều cao ngọn đồi lúc nghỉ, kJ/mol | @sec:btv-hill |
| $\alpha$ | hệ số chuyển điện tích, không có đơn vị | @sec:btv-top |
| $R_\mathrm{ct}$ | điện trở chuyển điện tích, ôm m² hoặc ôm cm² | @sec:btv-close-to-rest |
| $b$ | độ dốc Tafel, V cho một hệ số mười | @sec:btv-far-out |
| $U$ | điện áp của pin khi có dòng điện chạy, V | @sec:btv-fuel-cell |

## Những con số nên nhớ

| Cái gì | Số |
| -------------------------------------------- | ------------ |
| hệ số nhân cho 0,1 V với $\alpha = 0{,}5$, 25 °C | 7,0 |
| như thế cho 1 V | 2,8 × 10⁸ |
| độ dốc Tafel với $\alpha = 0{,}5$, 25 °C | 118 mV |
| $R_\mathrm{ct}$ ở 1 mA/cm² | 25,7 ôm cm² |
| chiều về dưới 1 phần trăm | khi vượt quá 118 mV |
| số electron cho mỗi nguyên tử trong một giây ở 1 mA/cm² | khoảng 6 |
| $j_0$ của hydrogen trong acid, platinum và thuỷ ngân | khoảng 10⁻³ và 10⁻¹² A/cm² |

## Gập sách lại

1. Vẽ ngọn đồi lúc nghỉ và sau một cái đẩy +0,1 V. Trong ba chiều cao, bạn đã dời những cái nào, và để yên cái nào?
2. Lấy cả hai hàm mũ ra từ hình vẽ của bạn, không nhìn sách.
3. Một người bạn đo được 3 mV và 0,6 mA/cm². Bạn nói được gì với bạn ấy, và không nói được gì?
4. Vẽ một đường Tafel bị hỏng ở cả hai đầu, và đánh dấu đoạn mà bạn sẽ dùng.
5. Vì sao ắc quy chì giữ được điện tích? Hãy viết một câu có chữ "năng lượng" và một câu có chữ "nhanh".
