---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/summary.md
source_hash: aa78301e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mặt cong rộng ra hay hẹp lại khi vật ở phía sau nó lớn lên hay co lại. Vì thế chính vật ấy trả tiền cho bề mặt. Nó trả bằng áp suất, bằng hơi và bằng nhiệt độ nóng chảy. @fig:crv-summary-curves đặt bốn hoá đơn lên một trang.

::: figure fig:crv-summary-curves {fig=p8-02-summary-curves width=1}
Một ý và bốn hoá đơn. Độ cong tốn $2\gamma/r$ cho mỗi đơn vị thể tích. Từ đó có một áp suất, một áp suất hơi cao hơn, một ngọn đồi trước mỗi sự ra đời, và sự tan chảy sớm hơn.
:::

1. Áp suất trong một quả cầu cao hơn $2\gamma/r$, vì lực đẩy lên thể tích trả tiền cho phần diện tích mới (@thm:crv-laplace). Màng có hai mặt, nên bong bóng xà phòng có $4\gamma/r$.
2. Bong bóng nhỏ có áp suất cao hơn. Qua một ống mở, nó nuôi bong bóng lớn.
3. Mặt nào cũng có hai bán kính, và bán kính có dấu. Áp suất tỉ lệ với độ cong trung bình (@def:crv-mean-curvature).
4. Một cái màng hở ở cả hai phía không có áp suất, và nó cong lên bao nhiêu thì cong xuống bấy nhiêu. Nó là một mặt cực tiểu.
5. Một cái cổ nước lõm có áp suất thấp và kéo hai hạt lại với nhau.
6. Một giọt nhỏ cần nhiều hơi hơn cái ao, còn một mặt lõm cần ít hơn (@thm:crv-kelvin). Cây thước là độ dài Kelvin, 1 nm với nước.
7. Trong một đám giọt, bọt hay tinh thể, những cái nhỏ nuôi những cái lớn, qua khoảng không gian ở giữa (@def:crv-ripening).
8. Sự chín càng lúc càng chậm. Bán kính tăng theo căn bậc ba của thời gian khi đi qua chất lỏng, và theo căn bậc hai khi đi qua những vách mỏng.
9. Một giọt mới phải leo qua một ngọn đồi, vì bề mặt tốn $r^2$ và bên trong được $r^3$. Đỉnh đồi là mầm tới hạn (@thm:crv-critical-nucleus).
10. Tốc độ tỉ lệ với $e^{-\Delta G^*/kT}$, nên nó là một vách đá. Không khí sạch đợi đến khoảng bốn lần lượng hơi của cái ao.
11. Bụi, vết xước và sợi vải giúp một pha mới khỏi phải đi những bước đầu.
12. Tinh thể nhỏ tan chảy sớm (@thm:crv-gibbs-thomson). Với nước đá, độ dịch là khoảng 50 K chia cho bán kính tính bằng nanômét.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\Delta p = 2\gamma/r$ | @eq:crv-laplace | quả cầu có một mặt, đứng yên |
| $\Delta p = 4\gamma/r$ | @eq:crv-soap-bubble | màng mỏng có hai mặt |
| $\Delta p = \gamma(1/r_1+1/r_2)$ | @eq:crv-young-laplace | mặt bất kì; bán kính có dấu |
| $\ln x = l_\mathrm{K}/r$ | @eq:crv-kelvin | hơi lí tưởng, $r$ lớn hơn khoảng 1 nm |
| $r^3 = r_0^3 + k_3t$ | @eq:crv-third-root | các giọt ở xa nhau, đã lâu sau lúc đầu |
| $r^2 = r_0^2 + k_2t$ | @eq:crv-square-root | bọt có vách mỏng |
| $r^* = l_\mathrm{K}/\ln x$ | @eq:crv-critical-radius | $x > 1$, giới hạn như của phương trình Kelvin |
| $\Delta G^* = \tfrac43\pi r^{*2}\gamma$ | @eq:crv-barrier | giọt tròn trong hơi sạch |
| $T_\mathrm{m}-T = 2\gamma_\mathrm{sl}V_\mathrm{m}T_\mathrm{m}/(\Delta H\,r)$ | @eq:crv-gibbs-thomson | tinh thể tròn trong chất nóng chảy của nó, $\Delta H$ cố định |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta p$ | áp suất bên trong trừ bên ngoài, Pa | @sec:crv-one-step-larger |
| $r$, $r_1$, $r_2$ | bán kính của quả cầu, và hai bán kính của một mặt, m | @sec:crv-the-pear |
| $H$ | độ cong trung bình, 1/m | @sec:crv-the-pear |
| $p_0$ | áp suất hơi của chất lỏng phẳng, Pa | @sec:crv-from-pressure-to-vapour |
| $x = p/p_0$ | áp suất tương đối | @sec:crv-from-pressure-to-vapour |
| $l_\mathrm{K}$ | độ dài Kelvin, m | @sec:crv-from-pressure-to-vapour |
| $k_2$, $k_3$ | tốc độ của sự chín, m²/s và m³/s | @sec:crv-how-fast |
| $r^*$, $\Delta G^*$ | bán kính của mầm tới hạn, m, và chiều cao ngọn đồi của nó, J | @sec:crv-the-hill |
| $\gamma_\mathrm{sl}$ | giá của mặt chung giữa chất rắn và chất nóng chảy của nó, J/m² | @sec:crv-same-bill |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| áp suất thêm trong một giọt nước bán kính 1 µm | 1,4 bar |
| áp suất thêm trong một bong bóng xà phòng bán kính 1 cm | 10 Pa |
| độ dài Kelvin của nước ở 25 °C | 1,05 nm |
| một giọt bán kính 10 nm cần | 111 phần trăm |
| áp suất tương đối để có giọt trong không khí sạch ở 20 °C | khoảng 4 |
| mầm tới hạn ở đó | 66 phân tử, 45 $kT$ |
| mây thật | cao hơn 100 từ 0,2 đến 0,8 phần trăm |
| độ dịch của nhiệt độ nóng chảy của nước đá | 50 K nm chia cho $r$ |
