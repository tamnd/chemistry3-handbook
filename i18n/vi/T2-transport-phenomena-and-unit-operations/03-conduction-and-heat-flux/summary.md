---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/summary.md
source_hash: e3224e5d
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi tính một bức tường, hãy hỏi nhiệt trở nào lớn nhất.

::: figure fig:cdc-summary-heat {fig=t2-03-summary-heat width=1}
Cả chương trong bốn hình: độ dốc, bàn tay, hàng các lớp và chiếc đồng hồ.
:::

- *Các nguyên tử truyền tay nhau sự rung.* Chúng ở nguyên chỗ, còn nhiệt đi qua (@sec:cdc-shaking).
- *Định luật Fourier:* mật độ dòng nhiệt bằng $-\lambda$ nhân với độ dốc của nhiệt độ (@law:cdc-fourier).
- *Không khí đứng yên là lớp cách nhiệt rẻ và tốt nhất.* Bông và xốp chỉ giữ nó ở nguyên chỗ (@sec:cdc-conductivity).
- *Dừng nghĩa là một đường thẳng* trong mỗi lớp phẳng làm từ một vật liệu (@sec:cdc-steady).
- *Bàn tay cảm thấy mật độ dòng, không cảm thấy nhiệt độ.* Kim loại lấy nhiệt nhanh hơn gỗ (@sec:cdc-touch).
- *Nhiệt trở xếp thành hàng thì cộng lại.* Mỗi lớp lấy phần của mình trong độ giảm (@thm:cdc-series).
- *Nhiệt trở lớn nhất quyết định.* Ở cửa sổ đó là không khí, ở bức tường đó là bông (@sec:cdc-window).
- *Chiếc áo nằm ở phía ngoài.* Khi ấy bức tường ấm và khô (@sec:cdc-wall).
- *Quanh ống, chỉ tỉ số của hai bán kính là quan trọng.* Mỗi xentimét mới bớt được ít hơn (@thm:cdc-pipe).
- *Nhiệt có đồng hồ của đường,* $L^2/2a$, và trong nước nó nhanh hơn 280 lần (@sec:cdc-clock).
- *Năm vào sâu trong đất hơn ngày 19 lần,* vì độ sâu đi theo căn của chu kì (@sec:cdc-ground-wave).
- *Một vật chỉ có một nhiệt độ* khi bên trong nó giữ nhiệt lại ít hơn hẳn không khí quanh nó (@sec:cdc-one-or-many).

Bốn thời gian nên nhớ:

| Quãng đường | Thời gian |
| --- | --- |
| 2 cm nhôm | 2 giây |
| 2 cm nước đứng yên | 23 phút |
| 2 cm gỗ | 40 phút |
| 25 cm gạch | 17 giờ |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $J_q$ | mật độ dòng nhiệt, tính bằng W/m² | @sec:cdc-shaking |
| $J_q = -\lambda\,\mathrm dT/\mathrm dx$ | định luật Fourier | @eq:cdc-fourier |
| $\lambda$ | độ dẫn nhiệt, tính bằng W/(m K) | @sec:cdc-conductivity |
| $e = \sqrt{\lambda\rho c_p}$ | một vật giữ nhiệt độ của mình chắc đến đâu khi bị chạm vào | @eq:cdc-touch |
| $R_\mathrm{th} = d/\lambda$ | nhiệt trở của một lớp phẳng, tính bằng m² K/W | @eq:cdc-resistance |
| $J_q = \Delta T/(R_1 + R_2 + \dots)$ | các lớp xếp thành hàng | @eq:cdc-series |
| $\dot Q/L = 2\pi\lambda\,\Delta T/\ln(r_2/r_1)$ | lớp áo của một cái ống | @eq:cdc-pipe |
| $a = \lambda/\rho c_p$ | hệ số khuếch tán nhiệt, tính bằng m²/s | @eq:cdc-diffusivity |
| $t_L = L^2/2a$ | đồng hồ của nhiệt | @eq:cdc-clock |
| $\delta = \sqrt{aP/\pi}$ | độ sâu của một làn sóng có chu kì $P$ | @eq:cdc-depth |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao sờ vào thép thấy lạnh hơn gỗ, khi cả hai có cùng nhiệt độ? (@sec:cdc-touch)
2. Một bức tường có các lớp 0,1; 0,4 và 2,5 m² K/W. Phần lớn độ giảm nằm ở đâu, và bạn sẽ làm lớp nào dày thêm? (@sec:cdc-series)
3. Vì sao xentimét xốp thứ hai quanh ống bớt được ít hơn xentimét thứ nhất? (@sec:cdc-lagging)
4. Lớp dày 6 cm cần thời gian lâu gấp mấy lần lớp dày 2 cm để ấm đến tận giữa? (@sec:cdc-clock)
5. Vào buổi trưa mùa hè, đất ở độ sâu nửa mét lại mát nhất. Sao lại thế được? (@sec:cdc-ground-wave)
