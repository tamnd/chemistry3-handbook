---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/summary.md
source_hash: 3bdbb32d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con số bên mũi tên cần ba điều đi cùng: *trong bao lâu*, *của cái gì* và *cho cơ sở nào*. @fig:ucf-summary-three-roads gom cả ba vào một hình.

::: figure fig:ucf-summary-three-roads {fig=t1-02-summary-three-roads width=1}
Ba câu hỏi cho mỗi con số trên một sơ đồ công nghệ, và những gì có thể sai khi không ai hỏi.
:::

- *Một lượng* thì nằm ở đó. *Một lưu lượng* thì đi qua một chỗ, và trong đơn vị của nó có thời gian (@def:ucf-mass-flow).
- *Ca đong và đồng hồ* đo được lưu lượng. Đồng hồ là chỗ yếu, và đo lâu hơn thì chỗ sai của nó nhỏ đi (@ex:ucf-tap, @lab:ucf-tap).
- *Ba thị trấn:* khối lượng, thể tích, lượng chất. Các con đường là khối lượng riêng, khối lượng mol và thể tích mol (@sec:ucf-three-towns).
- *Khối nước đi qua trong một giây* cho biết tốc độ. Đường kính ống còn một nửa thì nước chảy nhanh gấp bốn, chứ không nhiều hơn (@thm:ucf-continuity).
- *Chất khí phải kèm theo thời tiết.* Mét khối của một chất khí không có nghĩa gì nếu thiếu nhiệt độ và áp suất (@sec:ucf-gas-weather).
- *Hai loại phần.* Theo số mol là đếm, theo khối lượng là cân. Lấy 100 mol hoặc 100 g, nhân hoặc chia từng hàng, rồi cộng lại (@ex:ucf-air).
- *Ướt hay khô.* Hãy hỏi về cái tổng trước khi dùng một phần trăm (@sec:ucf-wet-and-dry, @sec:ucf-wet-gas).
- *Một tổng không bằng một trăm* thì có lí do. Hãy đi tìm lí do ấy, đừng sửa các con số (@sec:ucf-not-a-hundred).
- *Bạn chọn cơ sở tính toán,* và một hệ số đưa đáp số về lưu lượng thật (@def:ucf-basis, @sec:ucf-scale).
- *Thứ đi thẳng qua* buộc hai dòng lại với nhau (@ex:ucf-rusk).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ----------------------- | ------------------------------------------ | ---------------- |
| $\dot m$, $\dot V$, $\dot n$ | khối lượng, thể tích, lượng chất trong mỗi đơn vị thời gian | @def:ucf-mass-flow, @def:ucf-molar-flow |
| $\dot m = \rho\,\dot V$ | từ lít sang kilôgam | @eq:ucf-density |
| $\dot V = A\,v$ | lưu lượng trong một ống đầy | @eq:ucf-speed |
| $V_\mathrm{m} = RT/p$ | thể tích của một mol khí loãng | @eq:ucf-molar-volume |
| $w$ | phần khối lượng | @sec:ucf-two-shares |
| $x$, $y$ | phần mol, trong chất lỏng và trong chất khí | @sec:ucf-two-shares |
| $\bar M = y_1M_1 + y_2M_2 + \dots$ | khối lượng mol trung bình | @eq:ucf-mean-molar-mass |
| $w/(1-w)$ | lượng nước cho mỗi kilôgam chất khô | @eq:ucf-dry-basis |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, vào ngày này hôm sau. Câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Nhìn vào chỗ nào của đơn vị thì nhận ra một lưu lượng? (@sec:ucf-jug-and-tap)
2. Vì sao trong ống có đường kính bằng một nửa, nước chảy nhanh gấp bốn chứ không phải gấp đôi? (@sec:ucf-narrow-and-wide)
3. Khi đi từ phần trăm số mol sang phần trăm khối lượng, những khí nào được thêm phần? (@ex:ucf-air)
4. Vì sao bánh mì có thể có hơn 100 phần trăm nước theo cơ sở khô? (@ex:ucf-wet-bread)
5. Khi đi từ cơ sở tính toán đến nhà máy, những con số nào được nhân với hệ số, những con số nào không? (@sec:ucf-scale)
