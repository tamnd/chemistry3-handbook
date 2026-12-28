---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/03-wet-or-not-wet/summary.md
source_hash: fd9d0044
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mép một giọt nước có ba mặt gặp nhau, và mỗi mặt có cái giá của mình. Phần mà chất rắn được lợi khi bị ướt quyết định góc. Cũng phần được ấy nâng nước lên trong ống, đẩy nước đi trong giấy, và làm mỡ rời ra trong bồn rửa.

::: figure fig:wtn-summary-wetting {fig=p8-03-summary-wetting width=1}
Một tích số, $\gamma\cos\theta_\mathrm{c}$, và việc nó làm ở mép giọt, trên nền nhám, trong ống và trong giấy.
:::

1. Góc tiếp xúc đo bên trong chất lỏng. Nó cho biết về những phân tử ngoài cùng của chất rắn (@def:wtn-contact-angle).
2. Sự cân bằng dọc theo nền cho $\gamma\cos\theta_\mathrm{c}$ bằng hiệu giữa chất rắn khô và chất rắn bị phủ (@law:wtn-young). Không ai cân riêng được hai sức căng này.
3. Góc là một phép so sánh. Nó cho biết chất rắn giữ chất lỏng mạnh bao nhiêu, đo bằng sức mà chất lỏng giữ chính mình (@thm:wtn-adhesion).
4. Ngay cả Teflon cũng giữ nước, bằng một phần ba của sự giữ trọn vẹn.
5. Thung lũng đầy nước làm cái ướt càng ướt và cái khô càng khô (@thm:wtn-wenzel).
6. Trên một cái nền có sáp với đồi dốc, nước nằm trên các đỉnh và trên không khí (@thm:wtn-cassie). Đó là thứ mà lá sen có và cái đĩa không có.
7. Một cái mép thật nằm yên trong cả một khoảng góc. Khoảng trải ấy cho biết chất rắn không đều đến mức nào (@def:wtn-hysteresis).
8. Một bức tường giữ giọt nước bằng một lực tăng theo bề rộng của giọt. Trọng lượng tăng theo luỹ thừa ba của bề rộng, nên bức tường nào cũng có một giọt lớn nhất.
9. Trong một ống hẹp, nước leo đến một độ cao tỉ lệ nghịch với bán kính (@thm:wtn-rise). Bán kính quyết định là bán kính ở nơi có mặt cong.
10. Cái cây là một ống dẫn rộng với chỗ hẹp nằm ở lá. Nước của nó treo dưới một lực kéo.
11. Trong giấy, lực kéo giữ nguyên còn ma sát lớn dần, nên quãng đường tăng theo căn bậc hai của thời gian (@thm:wtn-washburn).
12. Xà phòng, sơn, tuyển nổi và vải che mưa đều thay đổi một hay hai trong ba cái giá, bằng một lớp dày một phân tử.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\gamma_\mathrm{sg} = \gamma_\mathrm{sl}+\gamma\cos\theta_\mathrm{c}$ | @eq:wtn-young | chất rắn nhẵn, cứng, sạch, mép nằm yên |
| $W_\mathrm{a} = \gamma(1+\cos\theta_\mathrm{c})$ | @eq:wtn-adhesion | như trên |
| $\cos\theta_\mathrm{c}^* = r_\mathrm{w}\cos\theta_\mathrm{c}$ | @eq:wtn-wenzel | mọi thung lũng đều đầy, đồi nhỏ hơn giọt rất nhiều |
| $\cos\theta_\mathrm{c}^* = f(1+\cos\theta_\mathrm{c})-1$ | @eq:wtn-cassie | đỉnh phẳng, giữa các đỉnh là không khí |
| $F_\mathrm{hold} = k\gamma w(\cos\theta_\mathrm{r}-\cos\theta_\mathrm{a})$ | @eq:wtn-hold | một ước lượng, $k$ từ 0,5 đến 1,2 |
| $h = 2\gamma\cos\theta_\mathrm{c}/(\rho g r)$ | @eq:wtn-rise | ống tròn, hẹp hơn 2,7 mm rất nhiều |
| $L^2 = \gamma r\cos\theta_\mathrm{c}\,t/(2\eta)$ | @eq:wtn-washburn | ống thẳng, không có trọng lượng, không khô đi |
| $\tan(\theta_\mathrm{c}/2) = 2h/w$ | @eq:wtn-cap | giọt nhỏ, không bị ép bẹt |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta_\mathrm{c}$ | góc tiếp xúc | @sec:wtn-look-inside-the-water |
| $\theta_\mathrm{c}^*$ | góc nhìn từ xa trên một nền nhám | @sec:wtn-follow-the-ground |
| $\theta_\mathrm{a}$, $\theta_\mathrm{r}$ | góc tiến và góc lùi | @sec:wtn-front-and-back |
| $\gamma$, $\gamma_\mathrm{sg}$, $\gamma_\mathrm{sl}$ | sức căng của chất lỏng, của chất rắn khô, của chất rắn bị phủ, N/m | @sec:wtn-the-balance |
| $W_\mathrm{a}$ | công bám dính, J/m² | @sec:wtn-one-edge-becomes-two |
| $r_\mathrm{w}$ | diện tích thật trên mỗi diện tích nhìn từ trên xuống | @sec:wtn-follow-the-ground |
| $f$ | phần của nền mà nước chạm vào | @sec:wtn-on-the-tops |
| $F_\mathrm{hold}$, $k$, $w$ | lực giữ một giọt, N; con số cho hình dạng của mép; bề rộng của chân giọt, m | @sec:wtn-how-large-a-drop |
| $h$, $r$ | độ cao, m; bán kính của ống, m | @sec:wtn-a-curve-that-pulls |
| $L$, $\eta$ | quãng đường của đầu vệt nước, m; độ nhớt, Pa s | @sec:wtn-a-way-that-grows |

## Những con số nên nhớ

| Điều gì | Con số |
| -------------------------------------------- | ------------ |
| nước trên thuỷ tinh sạch | gần 0° |
| nước trên thuỷ tinh hữu cơ, trên Teflon | 78°; 107° |
| nước trên lá sen | 163° |
| phần của lá mà nước chạm vào | khoảng 6 % |
| độ cao nhân bán kính cho nước trong thuỷ tinh sạch | 15 mm² |
| độ cao trong ống rộng 1 mm | 30 mm |
| bán kính giữ được một cột nước 100 m | 0,15 µm |
| thời gian gấp bốn trong giấy | quãng đường gấp hai |

## Gập sách lại

1. Hãy vẽ mép một giọt nước với ba mũi tên của nó. Bạn biết mũi tên nào, và hai mũi tên nào bạn chỉ biết hiệu của chúng?
2. Vì sao độ nhám làm cây nến khô hơn và viên gạch ướt hơn?
3. Trên lá sen, nước chạm vào cái gì? Vì sao giọt nước lăn đi, và vì sao góc lớn không phải là lí do?
4. Một cái ống 10 µm nâng nước lên 1,5 m. Thân cây có những ống dẫn 50 µm, và cây cao 100 m. Bí mật nằm ở đâu?
5. Mực đã đi được 2 cm trong một phút. Sau chín phút, nó ở đâu, và câu trả lời này đã bỏ qua điều gì?
6. Bạn rửa một cái đĩa dính mỡ. Hai mặt nào trong ba mặt ở mép vết dầu rẻ đi?
