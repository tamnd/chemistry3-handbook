---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/summary.md
source_hash: 389be6ac
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:mon-summary gói con đường của chương này vào một hình vẽ. Con đường bắt đầu ở khối lượng của một nguyên tử và kết thúc ở một entropy. Hãy kể cho ai đó điều gì xảy ra ở mỗi mũi tên.

::: figure fig:mon-summary {fig=p6-04-summary-mass-to-entropy width=1}
Từ khối lượng đến entropy trong bốn bước: khối lượng, bước sóng, số trạng thái cho mỗi nguyên tử, entropy.
:::

- *Các điểm.* Trạng thái của một nguyên tử trong hộp là các điểm của một cái lưới. Số trạng thái dưới một năng lượng là thể tích của một phần tám quả cầu (@law:mon-states-below).
- *Một chiều dài.* Cái tổng trong một chiều là $L/\Lambda$, và trong không gian là $V/\Lambda^3$ (@law:mon-q). Nguyên tử nặng và nóng có $\Lambda$ ngắn.
- *Nhiều ghế.* Một chất khí như argon có mười triệu trạng thái cho mỗi nguyên tử (@ex:mon-chairs).
- *Không có tên.* Tráo hai nguyên tử cùng loại không phải là cách mới. Vậy chất khí được chia cho $N!$, còn tinh thể thì không (@law:mon-no-names).
- *Entropy.* Nó là $R$ nhân với logarit của số trạng thái cho mỗi nguyên tử, cộng thêm $\tfrac52R$ (@law:mon-sackur-tetrode).
- *Một món quà.* Định luật chất khí hiện ra, không có khối lượng và không có $h$ (@der:mon-gas-law).
- *Một phép thử.* Bảng số của argon không phải là phép thử, vì bảng dùng chính công thức ấy. Thuỷ ngân thì phải: 69,1 từ trên xuống và 70,0 từ dưới lên (@sec:mon-two-roads).
- *Giới hạn.* Nguyên tử nhẹ khi lạnh, và electron ở mọi nhiệt độ mà kim loại chịu nổi, có quá ít trạng thái (@sec:mon-where-it-fails).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $\Lambda = h/\sqrt{2\pi mkT}$ | @eq:mon-wavelength | luôn luôn, vì là định nghĩa |
| $q = V/\Lambda^3$ | @eq:mon-q | hộp lớn hơn $\Lambda$ rất nhiều |
| $q/N = kT/(p\Lambda^3)$ | @eq:mon-states-per-atom | định luật chất khí đúng |
| $Q = q^N/N!$ | @eq:mon-no-names | $q/N$ lớn, và các nguyên tử không ảnh hưởng đến nhau |
| $S_\mathrm{m} = R\,(\ln(kT/(p\Lambda^3)) + \tfrac52)$ | @eq:mon-sackur-tetrode | như trên, với các nguyên tử riêng lẻ chỉ có một trạng thái ngoài chuyển động bay |
| $U = \tfrac32NkT$ | @eq:mon-energy | như trên |

Những con số đáng thuộc lòng. $\Lambda$ của argon ở 25 °C là 16 pm, và entropy của argon là 155 J/(K mol). Khối lượng gấp đôi cộng thêm 8,6, chỗ rộng gấp đôi cộng thêm 5,8.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $j$ | số của một mức trong một chiều, 1, 2, 3 và cứ thế | @eq:mon-one-level |
| $j_x$, $j_y$, $j_z$ | cũng số ấy cho ba chiều | @law:mon-states-below |
| $q_1$ | tổng theo các trạng thái của một chiều, không có đơn vị | @eq:mon-sum-one |
| $\Lambda$ | bước sóng nhiệt, m | @def:mon-wavelength |
| $q/N$ | số trạng thái cho mỗi nguyên tử, không có đơn vị | @eq:mon-states-per-atom |
| $S_\mathrm{m}$ | entropy của một mol, J/(K mol) | @law:mon-sackur-tetrode |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao đếm chỗ thì cần đến hằng số Planck? (@sec:mon-why-h)
2. Nguyên tử nào có bước sóng nhiệt dài hơn, helium hay xenon? Nguyên tử nào có nhiều trạng thái hơn? (@sec:mon-wavelength)
3. Khi nào chia cho $N!$ là đúng, và khi nào thì không? (@sec:mon-no-names)
4. Entropy thay đổi thế nào khi bỏ tấm vách giữa hai nửa bình cùng chứa argon? (@sec:mon-wall)
5. Vì sao giá trị của argon trong bảng số không phải là một phép thử cho công thức? (@sec:mon-is-it-a-test)
6. Vì sao phép đếm hỏng với các electron trong đồng? (@sec:mon-where-it-fails)
