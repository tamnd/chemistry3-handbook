---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/summary.md
source_hash: f4cb3142
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:stp-summary gom cả ba chuyển động vào một hình vẽ. Hãy kể cho ai đó mỗi con số trên hình có nghĩa gì, và nó từ đâu đến.

::: figure fig:stp-summary {fig=p6-05-summary-three-motions width=1}
Ba chuyển động của một phân tử, mỗi chuyển động với bậc của nó, cái tổng của nó, và phần nhiệt dung của nó khi đang thức.
:::

- *Một bậc có một nhiệt độ.* $\theta$ là bậc của một chuyển động chia cho $k$ (@def:stp-theta). Khi nhiệt độ thấp hơn $\theta$ nhiều, chuyển động ngủ, còn khi cao hơn nhiều thì nó thức.
- *Tích và tổng.* Các tổng thống kê của các chuyển động thì nhân với nhau, nên nhiệt dung và entropy của chúng thì cộng lại (@law:stp-product).
- *Quay.* Mức $J$ có $2J+1$ trạng thái. Trong một chất khí ấm, cái tổng là $T/(s\,\theta_\mathrm{r})$, và chuyển động quay của phân tử thẳng nhận một $R$ (@law:stp-rotation).
- *Hai đầu giống nhau.* Phép quay không làm thay đổi gì thì không sinh ra trạng thái mới. Vậy cái tổng được chia cho số đối xứng (@law:stp-symmetry). Entropy nhìn thấy điều này, còn nhiệt dung thì không.
- *Dao động.* Đó là cái tổng của một cái thang. Ở một phần ba của $\theta_\mathrm{v}$, dao động nhận nửa $R$ (@law:stp-vibration).
- *Bình phương.* Khi các bậc nhỏ, mỗi bình phương trong năng lượng đáng giá $\tfrac12R$ (@law:stp-equipartition). Khi các bậc không nhỏ, định luật ấy sai.
- *Một phép thử.* Nhiệt dung của $\ce{CO2}$, tính từ ba số sóng, khớp với các số đo năm 1952 đến 0,05 % (@sec:stp-misfit).
- *Ánh sáng đối chiếu với nhiệt.* Các entropy trong bảng số đến từ ánh sáng. Ở đâu dây đốt tìm thấy ít hơn, ở đó tinh thể giữ một bí mật (@sec:stp-table-or-test).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $\theta_\mathrm{r} = hc\tilde B/k$, $\theta_\mathrm{v} = hc\tilde\nu/k$ | @eq:stp-theta | luôn đúng, vì là định nghĩa |
| $q = q_\mathrm{tr}\,q_\mathrm{rot}\,q_\mathrm{vib}\,q_\mathrm{el}$ | @eq:stp-product | các chuyển động không làm phiền nhau |
| $q_\mathrm{rot} = T/(s\,\theta_\mathrm{r})$ | @eq:stp-rot-s | các nguyên tử thẳng hàng, và $T$ ít nhất là $10\,\theta_\mathrm{r}$ |
| $q_\mathrm{vib} = 1/(1-\mathrm{e}^{-\theta_\mathrm{v}/T})$ | @eq:stp-vib | mọi bậc bằng nhau |
| $C_\mathrm{vib} = Rx^2\mathrm{e}^x/(\mathrm{e}^x-1)^2$ | @eq:stp-vib-heat | cũng như trên |
| $q_\mathrm{rot} = (\sqrt\pi/s)\sqrt{T^3/(\theta_1\theta_2\theta_3)}$ | @eq:stp-water | các nguyên tử không thẳng hàng, $T$ lớn hơn mỗi $\theta$ rất nhiều |

Những con số đáng thuộc lòng. Một đơn vị số sóng là 1,44 K. $\theta_\mathrm{r}$ của nitơ là 2,9 K, còn $\theta_\mathrm{v}$ của nó là 3350 K. $R\ln2$ là 5,8 J/(K mol).

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta_\mathrm{r}$, $\theta_\mathrm{v}$ | nhiệt độ đặc trưng của chuyển động quay và của dao động, K | @def:stp-theta |
| $\theta_1$, $\theta_2$, $\theta_3$ | cũng thế, cho ba trục của một vật, K | @law:stp-water |
| $J$ | số thứ tự của một mức quay: 0, 1, 2 và cứ thế | @eq:stp-rot-sum |
| $s$ | số đối xứng, không có đơn vị | @def:stp-symmetry-number |
| $x$ | $\theta_\mathrm{v}/T$, không có đơn vị | @law:stp-vibration |
| $q_\mathrm{tr}$, $q_\mathrm{rot}$, $q_\mathrm{vib}$, $q_\mathrm{el}$ | cái tổng theo các trạng thái của một chuyển động, không có đơn vị | @law:stp-product |
| $C_\mathrm{rot}$, $C_\mathrm{vib}$ | nhiệt dung của một chuyển động, J/(K mol) | @law:stp-rotation |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao vào một ngày ấm, nitơ có $\tfrac52R$ chứ không phải $\tfrac72R$? (@sec:stp-theta)
2. Trong một chất khí ấm, vì sao $J = 0$ không phải là mức hay gặp nhất? (@sec:stp-two-tendencies)
3. Nitơ và carbon monoxide gần như là một cặp sinh đôi. Khí nào có entropy lớn hơn, và lớn hơn bao nhiêu? (@sec:stp-twins)
4. Bạn đếm số đối xứng của methane thế nào? (@sec:stp-symmetry)
5. Ở 0 °C, chuyển động nào của $\ce{CO2}$ nhận nhiều nhiệt nhất, và vì sao nó được tính hai lần? (@sec:stp-co2-motions)
6. Oxygen có 9 J/(K mol) mà không ai tìm thấy trong chuyển động quay hay dao động của nó. Chúng từ đâu đến? (@sec:stp-oxygen-spin)
