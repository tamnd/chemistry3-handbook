---
title: Tóm tắt
source: content/B2-metabolism-and-bioenergetics/13-traffic-lights/summary.md
source_hash: 7edcb038
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con đường chuyển hoá cần một chỗ để cái cổng đứng, một tín hiệu xoay cái cổng, và một con số nói cái cổng đáng kể đến đâu. @fig:trf-summary đặt cả ba cạnh nhau.

::: figure fig:trf-summary {fig=b2-13-summary-gates width=1}
Cả chương trong ba bức hình: một bước cách chỗ nghỉ bao xa, một tín hiệu mở hoặc đóng, và các phần của quyền kiểm soát lấp đầy một thanh.
:::

1. Ở trạng thái dừng, mọi bước của một hàng có cùng một thông lượng (@def:trf-flux).
2. $Q/K'$ cho biết một bước cách chỗ nghỉ bao xa, @eq:trf-distance. Trong một hồng cầu, bước 1, 3 và 10 của sự đường phân ở xa, và bảy bước kia ở gần.
3. Một bước gần chỗ nghỉ bị các lượng ở hai bên giữ lấy. Một bước xa chỗ nghỉ thì tuỳ vào enzyme của nó (@sec:trf-leash).
4. Sản phẩm của một con đường thường đóng enzyme đầu tiên của con đường ấy, tại một chỗ riêng (@sec:trf-first-door).
5. Phosphofructokinase có một chỗ làm việc và một chỗ thứ hai. Ở chỗ thứ hai, ATP đóng nó, và AMP mở nó (@sec:trf-two-places).
6. ATP mất một chút thì AMP tăng nhiều, vì AMP đi theo bình phương của ADP (@ex:trf-alarm).
7. Sự tân tạo glucose dùng chung bảy bước với sự đường phân và đi vòng qua ba bước (@def:trf-gluconeogenesis).
8. Ở ba chỗ mà hai con đường khác nhau, cả hai cùng xuống dốc ở cùng một lúc trong một lá gan. Vậy $\Delta G$ không chọn giữa chúng, mà các enzyme chọn (@sec:trf-both-downhill).
9. Một vòng xuống rồi lên tốn hai ATP và hai GTP, và chỉ cho nhiệt (@ex:trf-circle).
10. Các bước chia nhau quyền kiểm soát thông lượng, và các phần cộng lại bằng 1 (@law:trf-sum-of-control). Chúng dời chỗ khi một cái cổng nhúc nhích.
11. Một nhóm phosphate trên enzyme là một lời nhắn ở lại lâu. Cùng một nhóm phosphate mở con đường này và đóng con đường kia (@sec:trf-one-acid).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $\Delta G = RT\ln(Q/K')$ | @eq:trf-distance | luôn luôn, với các lượng tính bằng mol/L trong dung dịch loãng |
| tốc độ đi ngược : tốc độ đi tới = $Q/K'$ | @eq:trf-one-way-rates | chỉ có một lối đơn giản để đi và về |
| $[\mathrm{ATP}][\mathrm{AMP}] \approx [\mathrm{ADP}]^2$ | @eq:trf-adenylate | adenylate kinase nhanh, và bước của nó ở gần chỗ nghỉ |
| $J = S_0/(R_1 + R_2 + R_3)$ | @eq:trf-row | mỗi tốc độ đi theo mức sụt qua bước ấy |
| $C_i = R_i/(R_1 + R_2 + R_3)$ | @eq:trf-share | cũng hàng ấy |
| $C_1 + C_2 + \dots = 1$ | @eq:trf-sum | trạng thái dừng, và các tốc độ tỉ lệ với enzyme |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $J$ | thông lượng của một con đường, lượng chất trong một đơn vị thời gian | @def:trf-flux |
| $Q$, $K'$ | thương số trong tế bào, hằng số ở pH 7 | @sec:trf-far-from-rest |
| $S_0$ | lượng ở chỗ xuất phát của hàng, theo đơn vị của mô hình | @sec:trf-row-of-gates |
| $R_i$ | trở lực của bước $i$: cổng rộng gấp đôi thì trở lực còn một nửa | @sec:trf-row-of-gates |
| $C_i$ | hệ số kiểm soát thông lượng của bước $i$, không có đơn vị | @def:trf-control-coefficient |

## Những con số đáng nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| $Q/K'$ của bước 3 trong một hồng cầu | khoảng 1/1500 |
| ADP gấp đôi: ATP và AMP thay đổi | −10 phần trăm, và hơn 4 lần |
| cái giá của đường đi lên, và phần lãi của đường đi xuống | 6 nhóm phosphate, 2 ATP |
| cả hai con đường trong một mô hình gan, cho một glucose | xuống −114 kJ/mol, lên −75 kJ/mol |
| cổng thứ nhất trong 12, 3 và 3 rộng gấp đôi | thông lượng gấp 1,5 lần |

## Gấp sách lại

1. Vì sao một hàng ở trạng thái dừng không có bước nào chậm nhất?
2. Hai bước có cùng một $Q$. Một bước ở gần chỗ nghỉ, và bước kia ở xa. Sao lại thế được?
3. Hãy giải thích vì sao tế bào nghe AMP mà không chỉ nghe ATP.
4. Con đường đi lên đi vòng qua ba chỗ nào, và ở đó người ta làm gì?
5. Cả hai con đường của gan có $\Delta G$ âm. Vì sao các phân tử đường không chạy vòng tròn?
6. Có người làm cho lượng của một enzyme gấp đôi, và thông lượng tăng một phần mười. Bạn nói gì về các enzyme khác?
