---
title: Tóm tắt
source: content/P7-electrochemistry/04-the-thin-layer/summary.md
source_hash: 8bc0e4a5
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở ranh giới giữa kim loại và nước muối có hai tấm điện tích trái dấu, cách nhau một nanômét. Chúng được nạp mà không có phản ứng. Phần trong của khe là một phân tử nước, phần ngoài là một đám mây. @fig:lay-summary-map cho thấy con đường đi qua chương này.

::: figure fig:lay-summary-map {fig=p7-04-summary-map width=1}
Một bức tường, đám mây của nó, lớp cứng của nó, và những gì chúng cho một chỗ trũng và một gam carbon. Các khung viền đậm là những thứ đo được.
:::

1. Dòng điện ở một điện cực có thể nạp lớp điện kép mà không có electron nào qua ranh giới (@def:lay-double-layer).
2. Dòng nạp kết thúc sau vài lần $RC$, và nó tỉ lệ với tốc độ của điện áp. Một phản ứng chậm thì không có cả hai điều ấy.
3. Trước một bức tường phẳng, đám đông ion đẩy ra và điện trường kéo vào. Thế cân bằng của chúng cho điện tích của đám mây (@law:lay-flat-cloud).
4. Khi tường không mang điện tích, điện dung của đám mây bằng điện dung của một bản cực đặt cách $\lambda_\mathrm{D}$. Ở mọi điện áp khác, nó lớn hơn. Đó là chỗ trũng.
5. Định luật không còn đúng ở một phần mười vôn, vì các điểm không chiếm chỗ còn ion thì có. Một ion mặc áo nước ở cách tường khoảng 0,3 nm. Đó là lớp cứng.
6. Lớp cứng và đám mây nối tiếp nhau, và cái nhỏ hơn quyết định: đám mây trong muối loãng, lớp cứng trong muối đặc.
7. Điện áp của chỗ trũng là thế tại điện tích 0 (@def:lay-zero-charge). Với một tinh thể platinum, nó là +0,30 V trên thang thông thường.
8. Trên platinum, chỗ trũng nằm đúng vị trí, và muối lấp đầy nó. Độ lớn của nó sai hơn hai mươi lần. Trên thuỷ ngân, độ lớn đúng.
9. Một gam carbon có một nghìn mét vuông và chứa khoảng một trăm fara. Hai khối carbon nối tiếp chỉ cho một phần tư số ấy trên mỗi gam.
10. Lớp điện kép không phóng tia lửa. Giới hạn của nó là một phản ứng, ở giữa 1 và 3 V.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $C_\mathrm{d} = \mathrm{d}\sigma/\mathrm{d}E$ | @eq:lay-capacitance | luôn luôn, vì là định nghĩa |
| $I = \frac{\Delta E}{R}\,\mathrm{e}^{-t/(RC)}$ | @eq:lay-fade | bước nhỏ, không có phản ứng |
| $I = C\,v$ | @eq:lay-scan | sau vài lần $RC$, không có phản ứng |
| $\sigma = \sqrt{8\varepsilon_\mathrm{r}\varepsilon_0RTc}\,\sinh(f\varphi_0/2)$ | @eq:lay-flat-cloud | điện tích đơn, dưới khoảng 0,1 V |
| $C_\text{mây} = \frac{\varepsilon_\mathrm{r}\varepsilon_0}{\lambda_\mathrm{D}}\cosh(f\varphi_0/2)$ | @eq:lay-cloud-capacitance | như trên |
| $\frac1{C_\mathrm{d}} = \frac1{C_\text{cứng}} + \frac1{C_\text{mây}}$ | @eq:lay-series | không có gì dính vào kim loại |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\sigma$ | điện tích của kim loại cho mỗi đơn vị diện tích, C/m² | @sec:lay-a-current-that-ends |
| $C_\mathrm{d}$ | điện dung của lớp điện kép cho mỗi đơn vị diện tích, F/m² | @sec:lay-a-current-that-ends |
| $C_\text{cứng}$, $C_\text{mây}$ | cũng thế, cho hai phần của lớp, F/m² | @sec:lay-two-in-a-row |
| $\varphi_0$ | điện thế ở chỗ đám mây bắt đầu, so với giữa khối nước, V | @sec:lay-ions-at-a-wall |
| $f$ | $F/(RT)$, 38,9 V⁻¹ ở 25 °C | @sec:lay-ions-at-a-wall |
| $\mathcal E$ | cường độ điện trường, V/m | @sec:lay-push-and-pull |
| $v$ | tốc độ thay đổi của điện áp, V/s | @sec:lay-how-long |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| điện dung của lớp ở một kim loại nhẵn trong nước muối | khoảng 20 µF/cm² |
| điện trường khi 0,5 V nằm trên một phân tử nước | $1{,}7\times10^{9}$ V/m |
| điện tích thêm vào cho 0,1 V và 20 µF/cm² | một electron cho 8 nm² |
| đám mây ở điện tích 0 trong 0,001, 0,01 và 0,1 mol/L | 7,2, 22,8 và 72 µF/cm² |
| thời gian nạp 20 µF qua 10 ôm | 0,2 ms |
| thế tại điện tích 0 của mặt platinum | +0,30 V trên thang thông thường |
| than hoạt tính | 1000 m² và 100 F cho mỗi gam |

## Gập sách lại

1. Hãy vẽ ranh giới giữa một kim loại và nước muối với mọi thứ mang điện tích. Viết các bề rộng bên cạnh.
2. Một dòng điện chạy trong một mili giây rồi dừng. Chuyện gì đã xảy ra, và bạn thử điều đó thế nào?
3. Hãy suy ra điện tích của đám mây từ một cái đẩy và một lực kéo. Ở chỗ nào bạn cần các ion là những điểm?
4. Có người cho bạn xem một đường cong có chỗ trũng sâu và nói: "Ở đây kim loại không mang điện tích." Bạn hỏi gì trước khi tin?
5. Vì sao một tụ điện làm bằng carbon có nhiều fara đến thế mà lại ít vôn đến thế?
