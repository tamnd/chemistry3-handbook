---
title: Cái giá của ba vùng biển
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/08-the-price-of-three-seas.md
source_hash: 6d774d76
translator: agent:vi-2026-12
reviewed_by: ""
---

Biển không phải nơi nào cũng giống nhau. Biển Baltic nhạt, Biển Đỏ mặn. Điều đó có làm thay đổi giá của nước ngọt không?

::: lab lab:mbr-sea-water (Ba vùng biển và một danh sách ion) {kind=data data=P2/sea-water-reference}

**Các con số.** Các nhà hải dương học đã thống nhất một thành phần chung cho muối của biển [@ioc2010]. Một kilôgam nước của đại dương chuẩn có 35,165 g muối. Bảng này cho các lượng có trong đó. Chín chất có lượng nhỏ được gộp thành một dòng.

| Hạt | mol trong 1 kg nước biển |
| --- | ---: |
| $\ce{Cl-}$ | 0,5459 |
| $\ce{Na+}$ | 0,4690 |
| $\ce{Mg^2+}$ | 0,0528 |
| $\ce{SO4^2-}$ | 0,0282 |
| $\ce{Ca^2+}$ | 0,0103 |
| $\ce{K+}$ | 0,0102 |
| chín chất khác | 0,0034 |

Tỉ lệ giữa các ion gần như giống nhau ở mọi vùng biển. Chỉ tổng lượng là thay đổi. Ở gần mặt nước, Biển Baltic có 3 đến 9 g muối trong một kilôgam [@wikipediabalticsea2026]. Chúng ta lấy 7. Biển Đỏ có 36 đến 41 g [@wikipediaredsea2026]. Chúng ta lấy 40.

Bạn cần bút chì, giấy và máy tính bỏ túi. Không có gì bị đun hay pha trộn, nên bạn không cần kính bảo hộ. Chưa có người nào làm thử bài này.

1. Trong một kilôgam nước của đại dương chuẩn có bao nhiêu mol hạt? Ion nào hay bị quên nhất?
2. Một kilôgam nước biển không phải là một kilôgam nước. Hãy chia cho khối lượng của nước, 0,9648 kg.
3. Ở 25 °C, một mol hạt trong một kilôgam nước cho 24,7 bar, nếu dung dịch là lí tưởng. Tính $\Pi$ của đại dương chuẩn.
4. Làm như thế cho hai vùng biển kia. Lượng các ion tỉ lệ với lượng muối.
5. Tính công tối thiểu cho mét khối đầu tiên từ mỗi vùng biển, theo kWh. Một kWh bằng 36 bar nhân một mét khối.
6. Giá trị thật của đại dương là 25,6 đến 26 bar. Giá trị lí tưởng của bạn lệch bao nhiêu, và về phía nào? Lí do có thể là gì?

:::

## Ba vùng biển nói gì {#sec:mbr-seas-answer}

Hãy che phần này lại cho đến khi bạn có bảng của riêng mình.

::: figure fig:mbr-three-seas {fig=t2-12-three-seas width=1}
Áp suất thẩm thấu ở 25 °C theo lượng muối trong một kilôgam nước biển. Đường nét gạch là lí tưởng. Đường liền thấp hơn một phần mười, như đã đo với đại dương. Các chấm là ba vùng biển của bài này.
:::

| | Biển Baltic | Đại dương | Biển Đỏ |
| --- | ---: | ---: | ---: |
| muối, g/kg | 7 | 35,165 | 40 |
| mol hạt cho mỗi kg nước | 0,224 | 1,161 | 1,327 |
| $\Pi$ lí tưởng, bar | 5,5 | 28,7 | 32,8 |
| công tối thiểu lí tưởng, kWh/m³ | 0,15 | 0,80 | 0,91 |
| với giá trị thật của đại dương: $\Pi$, bar | 5,0 | 25,8 | 29,5 |
| công tối thiểu, kWh/m³ | 0,14 | 0,72 | 0,82 |

Đại dương chuẩn có 1,12 mol hạt trong một kilôgam. Magnesium và sulfate chiếm một phần mười bốn số ấy, và ai coi biển là nước muối ăn thì quên mất chúng.

Giá trị lí tưởng cao hơn 10 phần trăm. Trong nước nhiều muối như thế, các ion cảm thấy nhau. Quanh một ion dương có nhiều ion âm hơn một chút so với ngẫu nhiên, và thế hoá học của nước bị hạ ít hơn một chút so với khi các ion tự do. Bảng dùng cùng một hệ số 0,90 cho cả ba vùng biển. Với Biển Baltic nhạt, hệ số thật gần 1 hơn một chút, nên con số 5,0 bar của chúng ta hơi thấp.

Từ Biển Baltic đến Biển Đỏ, công tối thiểu tăng sáu lần. Vậy một nhà máy bên Biển Baltic có cần ít điện hơn sáu lần không? Không. Làm sạch nước, bơm ở chỗ lấy nước và quãng đường đến thị trấn thì ở đâu cũng tốn gần như nhau.

*Nếu bạn muốn làm thêm.* Trên mạng có một bảng miễn phí tên là Open Membrane Database, ở `openmembranedatabase.org`, thu thập các màng đã được đo. Giấy phép của bảng không cho chúng tôi in nó ở đây. Hãy xem hai cột của nó, một cột cho nước và một cột cho muối. Những màng cho nhiều nước qua hơn có cho nhiều muối qua hơn không? Hãy nói bạn đoán gì trước khi xem.
