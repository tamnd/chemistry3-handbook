---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/summary.md
source_hash: 4e471182
translator: agent:vi-2026-12
reviewed_by: ""
---

Thứ đi qua các lớp là động lượng, và nó đi từ nhanh sang chậm.

::: figure fig:vsc-summary-momentum {fig=t2-02-summary-momentum width=1}
Cả chương trong năm hình: hai tấm phẳng, một lát mỏng, một cái màng, một cái ống và một hạt.
:::

- *Độ nhớt là ứng suất cho mỗi đơn vị tốc độ cắt.* Nó là độ dốc trên đồ thị, và bên cạnh nó phải ghi nhiệt độ (@def:vsc-viscosity).
- *Chất lỏng bám vào thành.* Nước cũng thế (@sec:vsc-two-plates).
- *Ứng suất và mật độ dòng động lượng là một con số với hai cái tên* (@sec:vsc-layers).
- *Định luật Newton:* mật độ dòng bằng $-\eta$ nhân với độ dốc của tốc độ (@law:vsc-newton).
- *Cân bằng trên lớp mỏng có bốn dòng:* vào, sinh ra bên trong, ra, và tổng (@sec:vsc-shell).
- *Ở đâu bên trong không sinh ra gì, đường phân bố là thẳng.* Ở đâu trọng lượng hay áp suất đẩy vào từng lát, nó là parabol.
- *Màng chảy theo bình phương bề dày của nó.* Vì thế nó mỏng đi theo căn của thời gian, và chẳng có giọt nào là giọt cuối cùng (@eq:vsc-drain).
- *Ống cho chảy qua theo luỹ thừa bậc bốn của bán kính.* Hai bậc là do diện tích, và hai bậc là do tốc độ (@thm:vsc-pipe).
- *Trước hết hãy tìm chỗ hẹp nhất* (@ex:vsc-narrow-place).
- *Hạt nhỏ chìm theo bình phương kích thước của nó.* Hãy kiểm tra Re rồi mới tin (@law:vsc-stokes).
- *Mạch dài, đám đông và lưới thì không nghe lời.* Hãy hỏi độ nhớt được đo ở tốc độ cắt nào (@sec:vsc-four-curves).

Bốn con số nên nhớ:

| Cái gì | Con số |
| --- | --- |
| nước ở 20 °C | 1 mPa s |
| động lượng qua 1 mm nước | nửa giây |
| ống rộng bằng một nửa | một phần mười sáu dòng chảy |
| hạt 10 µm trong nước | 10 cm trong 18 phút |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $\tau_\mathrm{s}$ | ứng suất cắt, tính bằng Pa, luôn có chỉ số s | @def:vsc-shear-stress |
| $\eta$ | độ nhớt, tính bằng Pa s | @def:vsc-viscosity |
| $\dot\gamma$ | tốc độ cắt, tính bằng 1/s | @sec:vsc-two-plates |
| $\tau_\mathrm{s} = -\eta\,\mathrm du/\mathrm dx$ | định luật Newton về độ nhớt | @eq:vsc-newton |
| $\eta/\rho$ | chênh lệch tốc độ san bằng nhanh đến đâu, tính bằng m²/s | @sec:vsc-the-law |
| $\bar u = \rho g\delta^2/3\eta$ | tốc độ trung bình của màng | @eq:vsc-film-mean |
| $\delta = \sqrt{\eta z/\rho gt}$ | màng đang chảy hết | @eq:vsc-drain |
| $\dot V = \pi R^4\Delta p/8\eta L$ | Hagen và Poiseuille | @eq:vsc-pipe-flow |
| $\mathrm{Re} = \rho\bar ud/\eta$ | số Reynolds của ống | @sec:vsc-reynolds |
| $F = 3\pi\eta du$ | định luật Stokes | @eq:vsc-stokes |
| $u = (\rho_\mathrm{p}-\rho)gd^2/18\eta$ | vận tốc lắng | @eq:vsc-settling |
| $\tau_0$ | ứng suất khởi đầu của chất lỏng cần một cái đẩy | @eq:vsc-bingham |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Hai đoàn tàu lăn cạnh nhau, và người ta nhảy qua lại. Vì sao tàu chậm nhanh lên? (@sec:vsc-two-trains)
2. Cân bằng trên lớp mỏng có bốn dòng nào? (@sec:vsc-shell)
3. Sau một phút, trên tấm còn 2 g. Khi nào thì còn 1 g? (@sec:vsc-drain)
4. Bốn bậc trong định luật của ống từ đâu ra? (@sec:vsc-rings)
5. Sau khi dùng định luật Stokes, bạn tính thêm gì, và vì sao? (@sec:vsc-stokes-stops)
