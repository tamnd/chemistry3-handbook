---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/summary.md
source_hash: 6f72b6ff
translator: agent:vi-2026-12
reviewed_by: ""
---

Tách ra tốn ít nhất bằng phần mà trộn lẫn đã cho đi, và cỗ máy thật trả nhiều hơn vì có thứ gì đó dồn lại trong một lớp mỏng.

::: figure fig:mbr-summary-membranes {fig=t2-12-summary-membranes width=1}
Cả chương trong bốn hình: công tối thiểu, sức đẩy, chỗ dồn và ranh giới.
:::

- *Tách ra có một cái sàn.* Nó tuỳ vào điểm đầu, điểm cuối và nhiệt độ, không tuỳ vào cỗ máy nào (@thm:mbr-minimum-work).
- *Loãng thì đắt, nhưng theo logarit.* Ở 25 °C, loãng đi mười lần thì mỗi mol tốn thêm 5,7 kJ (@eq:mbr-first-drop).
- *Với biển, cái sàn là $\Pi V$.* Đó là 0,72 kWh cho mét khối đầu tiên (@sec:mbr-sea-price).
- *Dưới $\Pi$, nước đi về phía muối.* Chỉ phần vượt trên nó mới làm ra nước ngọt (@fig:mbr-osmosis-three-ways).
- *Ép mạnh hơn, nước sạch hơn.* Nước tăng theo áp suất, muối thì không (@eq:mbr-two-fluxes).
- *Cái gì bị giữ thì dồn lại.* Mặt màng gặp nhiều muối hơn dòng nước, theo hệ số $\mathrm e^{J/k}$ (@eq:mbr-pile).
- *Hãy quét, đừng chỉ ép.* Màng đứng yên mỏng hơn thì chỗ dồn thấp hơn (@sec:mbr-sweep).
- *Tầng hạt chỉ trả lại một hiệu số.* Hãy đổi áp suất hoặc nhiệt độ (@sec:mbr-swings).
- *Một ranh giới đi qua tầng hạt.* Đếm là ra tốc độ của nó, còn bề rộng của nó quyết định phần bỏ phí (@eq:mbr-front-speed).
- *Lối ra không báo trước.* Nó sạch cho đến khi ranh giới tới nơi (@sec:mbr-change-over).
- *Hãy hỏi khác nhau ở đâu.* Rồi hỏi loãng đến đâu, tinh khiết đến đâu và bao nhiêu (@sec:mbr-four-questions).

Bốn con số đáng nhớ:

| Cái gì | Con số |
| --- | ---: |
| áp suất thẩm thấu của biển | 26 bar |
| công tối thiểu cho một mét khối nước ngọt, khi lấy một nửa nước biển | 1,0 kWh |
| một nhà máy thật | 3 kWh |
| đun bay hơi hết một lần | 630 kWh |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $W_\mathrm{min} = RT\sum x_i\ln(1/x_i)$ | công tối thiểu cho một mol hỗn hợp, sản phẩm tinh khiết | @eq:mbr-least-work |
| $W_\mathrm{min} = RT\ln(1/x)$ | công tối thiểu cho mol đầu tiên của một chất | @eq:mbr-first-drop |
| $\Pi$ | áp suất thẩm thấu | @def:osm-osmotic-pressure |
| $J_\mathrm w = A(\Delta p - \Delta\Pi)$ | nước qua một lớp da đặc | @eq:mbr-two-fluxes |
| $J_\mathrm s = B(c_\mathrm w - c_\mathrm p)$ | muối qua một lớp da đặc | @eq:mbr-two-fluxes |
| $c_\mathrm b$, $c_\mathrm w$, $c_\mathrm p$ | nồng độ muối trong dòng, ở sát mặt màng, trong nước ngọt | @thm:mbr-polarization |
| $\mathrm e^{J/k}$ | chỗ dồn ở mặt màng | @eq:mbr-pile |
| $q$ | lượng mà một kilôgam chất rắn giữ được, mol/kg | @sec:mbr-rooms |
| $w = N/(\rho_\mathrm b q)$ | tốc độ của một ranh giới | @eq:mbr-front-speed |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao công tối thiểu không tuỳ thuộc vào cỗ máy? (@sec:mbr-unmixing)
2. Bạn ép lên biển 20 bar. Nước đi về đâu? (@sec:mbr-three-ways)
3. Vì sao ép mạnh hơn làm cho nước ngọt sạch hơn? (@sec:mbr-purer)
4. Ở áp suất cao, dòng nước uốn xuống. Cái gì giúp được? (@sec:mbr-sweep)
5. Hai tầng hạt có cùng chất rắn và cùng độ dài, nhưng ranh giới của một tầng rộng hơn. Ở hai tầng ấy, cái gì giống nhau và cái gì không? (@sec:mbr-change-over)
