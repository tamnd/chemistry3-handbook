---
title: Tóm tắt
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/summary.md
source_hash: c918c2d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Nam Cực không ai phun DDT. Nó đến được đó vì lúc nào cũng có một phần nhỏ ở trong không khí, vì không khí rộng, và vì nó tồn tại đủ lâu. @fig:mvl-summary cho thấy ba tỉ số và cái đồng hồ trên cùng một trang.

::: figure fig:mvl-summary {fig=e2-02-summary-four-constants width=1}
Từ bốn con số đến một con đường. Mỗi tỉ số mở hoặc đóng một cánh cửa, còn chu kì bán huỷ nói có bao nhiêu thời gian. Các con số bên phải là của DDT. Hình vẽ.
:::

- *Hệ số phân bố* là tỉ số của hai nồng độ khi không còn gì thay đổi nữa. Nó không phụ thuộc vào việc có bao nhiêu chất (@def:mvl-partition-coefficient).
- *Tỉ số không phải là phần.* Phần còn tuỳ các hộp rộng đến đâu (@sec:mvl-size-counts).
- *Không khí và nước:* $K_\mathrm{aw} = 1/(K_\mathrm{H}RT)$. Nó đi từ 31 của oxygen xuống $2\times 10^{-7}$ của nitric acid (@law:mvl-henry, @fig:mvl-kaw-ladder).
- *Mưa* lấy những gì có tỉ số khoảng $10^{-5}$ hoặc nhỏ hơn, và những gì thành ion trong giọt nước (@sec:mvl-cloud).
- *Mỡ và nước:* octanol đóng thế cho mỡ. Với DDT, một lít octanol chứa bằng tám triệu lít nước (@sec:mvl-six-point-nine).
- *Đất và nước:* phân tử không mang điện tích thì carbon hữu cơ giữ lại, $K_\mathrm{d} = f_\mathrm{oc}K_\mathrm{oc}$. Cation thì sét giữ, còn anion bơi đi mất (@sec:mvl-charge).
- *Ánh sáng, nước, OH và sinh vật* phá vỡ phân tử. Tốc độ của chúng cộng lại, nên lối nhanh nhất quyết định (@eq:mvl-rates-add).
- *Chu kì bán huỷ thuộc về một nơi.* Với DDT trong đất, nó đi từ 22 ngày đến 17 năm. Và nó có thể đếm gộp phần đã bay đi với phần đã bị phá vỡ (@sec:mvl-range).
- *Cái lạnh* đẩy tỉ số về phía nước và băng. Vì vậy thứ gì nhảy từng bước ở vùng ấm thì ngồi yên ở vùng lạnh (@sec:mvl-small-share).

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------------ | ------------ | ------------------------------ |
| $K_{12} = c_1/c_2$ | @eq:mvl-partition | các hỗn hợp loãng, và không còn gì thay đổi nữa |
| $K_\mathrm{aw} = 1/(K_\mathrm{H}RT)$ | @eq:mvl-kaw | chất khí không phản ứng với nước, và $K_\mathrm{H}$ có áp suất ở mẫu số |
| $K_\mathrm{ow} = c_\mathrm{octanol}/c_\mathrm{water}$ | @eq:mvl-kow | phân tử không mang điện tích ở pH này |
| $K_\mathrm{d} = f_\mathrm{oc}K_\mathrm{oc}$ | @eq:mvl-koc | phân tử không mang điện tích, và đất có một ít chất hữu cơ |
| $1/t_{1/2} = \sum 1/t_i$ | @eq:mvl-rates-add | mỗi lối ra lấy đi một tỉ lệ không đổi trong một đơn vị thời gian |
| phần $= K_iV_i/\sum K_jV_j$, với $K = 1$ cho nước | @eq:mvl-shares | các hộp đã có đủ thời gian, và không có gì bị phá vỡ |

## Chỗ hay sai, và cách tránh

| Bạn đọc hay làm | Cái bẫy | Cách tránh |
| --- | --- | --- |
| "hằng số Henry lớn" | có hai loại, loại này là nghịch đảo của loại kia | nhìn đơn vị |
| $K_\mathrm{aw} = 0{,}0007$, "vậy nó ở lại trong nước" | không khí rộng gấp một nghìn lần | nhân với các thể tích |
| $\log K_\mathrm{ow}$ đi từ 3 đến 6, "gấp đôi" | logarit che mất hệ số 1000 | viết ra luỹ thừa của mười |
| $K_\mathrm{oc}$ cho một acid | cái bảng dành cho dạng không mang điện tích | nhìn $\mathrm{p}K_\mathrm{a}$ và pH trước |
| "Nó biến mất trong vòng một tháng." | lấy đã bỏ đi làm bị phá vỡ | hỏi xem nó ở đâu |
| một chu kì bán huỷ không kèm nơi chốn | ở nơi khác nó có thể dài gấp trăm lần | hỏi ở đâu, và ấm đến mức nào |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $K_{12}$ | nồng độ trong hộp 1 chia cho nồng độ trong hộp 2, không có đơn vị | @def:mvl-partition-coefficient |
| $K_\mathrm{H}$ | hằng số Henry, nồng độ trong nước chia cho áp suất, mol/(m³ Pa) | @law:mvl-henry |
| $K_\mathrm{aw}$ | không khí trên nước, không có đơn vị | @eq:mvl-kaw |
| $K_\mathrm{ow}$ | octanol trên nước, không có đơn vị | @def:mvl-octanol-water-ratio |
| $K_\mathrm{d}$ | đất khô trên nước của đất, L/kg | @eq:mvl-kd |
| $f_\mathrm{oc}$ | phần khối lượng carbon hữu cơ trong đất khô | @law:mvl-organic-carbon |
| $K_\mathrm{oc}$ | carbon hữu cơ trên nước, L/kg | @law:mvl-organic-carbon |
| $t_{1/2}$ | chu kì bán huỷ, tính bằng ngày hoặc năm, ở một nơi được nêu rõ | @def:mvl-persistence |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời. Mục cần xem lại ghi trong ngoặc.

1. Vì sao tỉ số giữa hai hộp không phụ thuộc vào việc bạn cho vào bao nhiêu? (@sec:mvl-two-rooms)
2. Một chất khí có $K_\mathrm{aw} = 0{,}001$. Khi nào thì phần lớn chất ấy vẫn ở trong không khí? (@sec:mvl-pond-and-sky)
3. $\log K_\mathrm{ow} = 6{,}9$ nghĩa là gì, nói cho một người không biết logarit? (@sec:mvl-six-point-nine)
4. Phần nào của đất giữ một phân tử không mang điện tích, và phần nào giữ một cation? (@sec:mvl-charge)
5. Sau vài tháng, DDT không còn trên một cánh đồng ấm. Vì sao đó chưa phải là tin tốt khi chưa có con số thứ hai? (@sec:mvl-range)
6. Chỉ 0,16 phần trăm DDT ở trong không khí. Nó đến với chim cánh cụt bằng cách nào? (@sec:mvl-small-share)
