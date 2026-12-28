---
title: Tóm tắt
source: content/P7-electrochemistry/13-boxes-of-charge/summary.md
source_hash: 8ebc32c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên giấy, một cặp chất hứa điện tích và vôn. Chiếc hộp thêm khối lượng, dòng điện lấy đi vôn, còn năm tháng lấy đi lithium. @fig:pwr-summary-map có lối đi qua cả chương.

::: figure fig:pwr-summary-map {fig=p7-13-summary-map width=1}
Ba phần mất giữa tờ giấy và bóng đèn của bạn. Dưới mỗi phần là câu hỏi của nó và con số trả lời câu hỏi ấy.
:::

1. Điện tích của một cặp chất suy ra từ phương trình của nó: số electron nhân $F$, chia cho khối lượng của mọi chất phản ứng (@der:pwr-charge-of-a-pair).
2. Một chiếc hộp thật giữ được từ một phần năm đến gần ba phần tư giá trị trên giấy. Kim loại, chất lỏng, bức tường và cái vỏ cũng có khối lượng.
3. Một cặp dùng không khí trông có vẻ nhẹ, vì không ai cân oxygen. Hãy hỏi trong một kilôgam ấy có gì.
4. Khi có dòng điện, ba phần mất đứng thành một hàng: bước qua, điện trở và quãng đường (@law:pwr-three-losses).
5. Trong pin nhiên liệu của chương này, bước qua lấy nhiều vôn nhất ở mọi mức tải. Hai phần kia lớn nhanh hơn ở đoạn cuối.
6. Một phép khớp tốt phù hợp với công thức của nó và không chứng minh điều gì. Các phép khớp khác nhau đồng ý ở các chấm và bất đồng ở các phần, nhất là sau chấm cuối.
7. Pin nhiên liệu nhận chất phản ứng từ bên ngoài (@def:pwr-fuel-cell). Từ một điểm trên đường cong của nó, bạn biết lượng khí, nước, công và nhiệt.
8. Mỗi ampe thêm vào đều làm hiệu suất giảm. Với một nguồn có một điện trở, công suất lớn nhất đến ở một nửa điện áp, và khi ấy một nửa bị mất.
9. Trong pin lithium-ion, một vị khách đi đi về về giữa hai chất chủ. Hai chất rắn nằm cạnh nhau trong một chất chủ cho điện áp phẳng. Một chất rắn đầy dần cho điện áp dốc (@der:pwr-host-voltage).
10. Điện áp của pin là khoảng cách giữa hai đường cong. Than chì đầy chỉ nằm cao hơn kim loại lithium 0,1 V, nên sạc nhanh hay sạc lúc lạnh có thể để lại kim loại trên nó.
11. Một nghìn phần mất nhỏ là một phần mất lớn: $0{,}999^{1000} = 0{,}37$. Một lớp màng tự chặn mình thì lớn theo căn bậc hai của thời gian, và không phải phần mất nào cũng thế.
12. Năng lượng nói được bao lâu, công suất nói nhanh đến đâu. Trước tiên hãy hỏi trong công việc của bạn, thứ nào hết trước.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $q = zF/\sum M$ | @eq:pwr-charge | cân mọi thứ ở vế trái, và không cân gì khác |
| $w = zFE/\sum M$ | @eq:pwr-energy | pin làm việc chậm đến mức không mất gì |
| $U = E - \eta_\text{bước} - IR - \eta_\text{đường}$ | @eq:pwr-three-losses | pin cho dòng điện; mọi phần mất đều dương |
| $\eta_\text{đường} = b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}$ | @eq:pwr-way | bước qua chậm, có lớp đứng yên ở trước nó |
| $U/E_\mathrm{tn}$ | @eq:pwr-efficiency | không mất hydrogen; phải nói nước có ở thể lỏng không |
| $P = U(U_0 - U)/R$ | @eq:pwr-power | một điện trở không đổi |
| $E = E^* - \frac{RT}{F}\ln\frac{x}{1-x} - \frac{\Omega}{F}(1 - 2x)$ | @eq:pwr-host-voltage | một loại phòng, không tách khu |
| $r = Q_\text{ra}/Q_\text{vào}$ | @eq:pwr-return | chỉ điện tích, một chu kì |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $q$, $w$ | điện tích và năng lượng cho một gam của một cặp chất, Ah/g và Wh/g | @sec:pwr-one-turn |
| $U$, $U_0$ | điện áp của pin khi có dòng điện, và lúc nghỉ, V | @sec:pwr-one-curve |
| $\eta_\text{bước}$, $\eta_\text{đường}$ | số vôn mà bước qua và quãng đường lấy, V | @sec:pwr-one-curve |
| $U_1$, $b$ | điện áp ở 1 A/cm² khi không có các phần mất khác; số vôn cho một hệ số mười, V | @sec:pwr-take-apart |
| $j_\mathrm{lim}$ | cái trần, A/m² hoặc A/cm² | @sec:pwr-take-apart |
| $E_\mathrm{tn}$ | điện áp mà ở đó pin không toả nhiệt, V | @sec:pwr-most-or-best |
| $P$ | công suất, W | @sec:pwr-most-or-best |
| $x$, $\Omega$ | phần số phòng đã có khách; sở thích của các vị khách, J/mol | @sec:pwr-host-voltage |
| $r$ | tỉ lệ trở về của điện tích | @sec:pwr-comes-back |
| $R_\text{trong}$ | điện trở bên trong viên pin, ôm | @lab:pwr-inside-a-battery |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| điện tích của một mol electron | 26,8 Ah |
| trên giấy: chì, kẽm, lithium-ion, $\ce{H2}$ với $\ce{O2}$ | 171, 336, 370, 3657 Wh/kg |
| than chì, một nửa $\ce{LiCoO2}$, kim loại lithium | 0,372; 0,137; 3,86 Ah/g |
| một pin nhiên liệu tốt ở 1,4 A/cm² | 0,66 V, 44 phần trăm |
| công suất lớn nhất của một nguồn đơn giản | $U_0^2/4R$ ở $U_0/2$ |
| than chì đầy nằm cao hơn kim loại lithium | 0,1 V |
| còn 80 phần trăm sau 1000 chu kì | mỗi lần trở về 99,978 phần trăm |

## Gập sách lại

1. Ba phần mất của một viên pin lộ ra ở đâu trên một đường cong, và ở đâu trên một phổ?
2. Vì sao ô tô chạy pin phải chở cùng một khối lượng ở cuối đường như ở đầu đường?
3. Hãy vẽ công suất theo dòng điện cho một nguồn đơn giản. Hiệu suất bằng một nửa ở đâu?
4. Vì sao iron phosphate giữ nguyên điện áp? Vì thế mà người chủ mất đi điều gì?
5. Một viên pin cũ chạy tốt trong đồng hồ mà không chạy nổi trong máy ảnh. Thứ gì đã lớn lên?
