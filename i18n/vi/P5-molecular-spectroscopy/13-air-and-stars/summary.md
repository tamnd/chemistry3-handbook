---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/13-air-and-stars/summary.md
source_hash: de10c9d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che các chữ trên những mũi tên của @fig:sky-summary-map. Với mỗi hình, hãy nói bạn đọc ra nhiệt độ nào, và thứ có nhiệt độ ấy nằm ở đâu.

::: figure fig:sky-summary-map {fig=p5-13-summary-map width=1}
Một câu hỏi cho không khí và cho các vì sao: ánh sáng này từ đâu đến, và ở đó ấm đến đâu?
:::

- *Mọi thứ đều phát sáng.* Một vật ấm phát ra ánh sáng, và màu mà nó phát ra nhiều nhất cho biết nhiệt độ của nó. Một nơi trên Trái Đất phát ra nhiều nhất ở gần 565 cm⁻¹ (@law:sky-planck).
- *Mỗi màu một nhiệt kế.* Lượng ánh sáng nào cũng nói được thành nhiệt độ của một vật đen phát ra đúng lượng ấy (@def:sky-brightness-temperature).
- *Ai tham gia.* Một phân tử chỉ nhận ánh sáng này khi điện tích của nó đung đưa. Nitơ, oxygen và argon thì không, và chúng chiếm hơn 99 trong 100 phần của không khí khô (@sec:sky-charge-must-swing).
- *Nhận, chia, phát.* Một phân tử đã nhận một photon thì trao năng lượng cho láng giềng từ rất lâu trước khi nó kịp phát sáng. Tầng không khí phát ra ánh sáng của chính nó, theo nhiệt độ của chính nó (@sec:sky-taken-shared-sent).
- *Trạm cuối.* Ánh sáng rời đi đến từ độ cao mà phía trên đó có một cái bóng trên mỗi điểm (@law:sky-light-leaves-from-depth-one).
- *Vết cắn là không khí lạnh.* Ở giữa dải, trạm cuối nằm cao, và ở đó lạnh. Nơi nào trên cao không lạnh hơn thì không có vết cắn (@sec:sky-bite-is-gone).
- *Đen, mà vẫn lớn lên.* Thêm khí làm các mép dời đi. Đôi cánh giảm theo những thừa số đều nhau, nên mỗi lần gấp đôi cho cùng một bước (@law:sky-wings-and-logarithm).
- *Hai vạch, một đám mây lạnh.* Các vạch của carbon monoxide cho thấy các phân tử đứng trên cái thang của chúng thế nào, và nhờ đó cho thấy đám mây ấm đến đâu (@eq:sky-ratio-to-temperature).
- *Đến hay đi.* Một vạch bị dời cho biết tốc độ dọc theo đường nhìn của ta, và không nói gì về tốc độ vuông góc với nó (@law:sky-doppler).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------------- | ------------ | -------------------------- |
| $\tilde\nu_\text{đỉnh} = 1{,}961\,T$ | @eq:sky-top | ánh sáng tính cho mỗi cm⁻¹; $T$ tính bằng K |
| $\lambda_\text{đỉnh} = 2898/T$ | @eq:sky-top-in-micrometres | ánh sáng tính cho mỗi µm; $T$ tính bằng K |
| $T = 1{,}4388\,\tilde\nu/\ln(1+q)$ | @eq:sky-strip-to-temperature | một cột hẹp; kết quả là nhiệt độ của một vật đen |
| mép dời đi $\ell\ln2$ ở mỗi lần gấp đôi | @eq:sky-doubling | phần giữa đen, và đôi cánh giảm theo những thừa số đều nhau |
| $F_2/F_1 = 32\,\mathrm{e}^{-11{,}06/T}$ | @eq:sky-ratio-to-temperature | đám mây $\ce{CO}$ loãng, các mức được lấp nhờ va chạm; $T$ tính bằng K |
| $\Delta\nu/\nu = v/c$ | @eq:sky-doppler | tốc độ nhỏ hơn nhiều so với tốc độ ánh sáng |

Có ba con số đáng thuộc lòng. Dao động uốn của carbon dioxide nằm ở 667 cm⁻¹. Trạm cuối của nó có khoảng 220 K, còn mặt đất trung bình có 288 K. Và vạch đầu tiên của carbon monoxide nằm ở 115 GHz.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Chất khí là một cái nắp ném nhiệt trở lại." | Nó nhận ánh sáng và phát ra ánh sáng của chính nó (@sec:sky-lid). |
| "Đen nghĩa là không có ánh sáng nào ra." | Ánh sáng đến từ không khí cao hơn và lạnh hơn (@sec:sky-black-is-black). |
| "Ít khí đến thế thì không đáng kể." | Hãy đếm các cái bóng trên một điểm, đừng đếm phần chia (@sec:sky-so-little). |
| "Lỗ thủng ozone để nhiệt lọt vào." | Một thứ ánh sáng khác và một hướng khác (@sec:sky-ozone-hole). |
| "Đỉnh đồi là một màu." | Nó phụ thuộc vào cái trục (@sec:sky-one-top). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\tilde\nu$, $\Delta\tilde\nu$ | số sóng, và bề rộng của một cột, cm⁻¹ | @eq:sky-planck |
| $\lambda$ | bước sóng, µm | @eq:sky-top-in-micrometres |
| $T$ | nhiệt độ, K | @law:sky-planck |
| $F$ | ánh sáng rời một mét vuông trong một cột, W/m² | @eq:sky-strip-to-temperature |
| $\tau$ | độ sâu quang học: số cái bóng trung bình trên một điểm | @def:sky-optical-depth |
| $\sigma$ | cái bóng của một phân tử, m² | @def:sky-optical-depth |
| $\ell$ | bước tính bằng cm⁻¹ mà trên đó đôi cánh giảm e lần | @law:sky-wings-and-logarithm |
| $J$ | số của chuyển động quay; một vạch mang $J$ của mức trên của nó | @eq:sky-line-light |
| $F_J$ | ánh sáng của vạch rơi từ $J$, W/m² | @eq:sky-line-light |
| $v$ | tốc độ dọc theo đường nhìn của ta, km/s | @law:sky-doppler |

## Sáu câu hỏi cho ngày mai

1. Vì sao nitơ không hiện ra trong ánh sáng nhiệt của Trái Đất, tuy phần lớn không khí là nitơ?
2. Một cột cho thấy 220 K. Ba câu nào về không khí có thể đúng?
3. Phần giữa của dải đã đen. Vì sao thêm khí vẫn làm thay đổi một điều gì đó?
4. Vết cắn sẽ trông thế nào nếu càng lên cao không khí càng ấm?
5. Vì sao các nhà thiên văn dùng một chất độc chỉ chiếm một phần nhỏ của đám mây, chứ không dùng hydrogen?
6. Câu nào của chương này là do một vệ tinh đo, và câu nào là do một mô hình cho?
