---
title: Tóm tắt
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/summary.md
source_hash: c54cf2e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu không nhìn thấy cái màng, hãy đo thứ mà nó cho đi qua, rồi đặt tên cho kết quả.

::: figure fig:cnv-summary-numbers {fig=t2-05-summary-numbers width=1}
Cả chương trong bốn hình: cái màng, con số, đường cong và tỉ lệ.
:::

- *Hệ số là một phép chia.* $h$ là mật độ dòng ứng với mỗi độ, và $k$ là mật độ dòng ứng với mỗi đơn vị nồng độ (@def:cnv-heat-transfer-coefficient, @def:cnv-mass-transfer-coefficient).
- *Hãy đổi nó thành một cái màng.* "Như thể có một lớp đứng yên dày 0,2 mm nằm trên vách" (@eq:cnv-film).
- *$h$ không phải là tính chất của nước.* Nó thuộc về một chất lưu, một dòng chảy và một hình dạng (@sec:cnv-four-values).
- *$\mathrm{Re}$ tách êm khỏi rối.* Trong ống, các ranh giới ở gần 2100 và 4000 (@def:cnv-reynolds).
- *Sát vách lúc nào cũng yên tĩnh.* Dòng nhanh hơn làm lớp yên tĩnh mỏng đi (@sec:cnv-quiet-layer).
- *Số đại lượng trừ số đơn vị cơ bản.* Chừng ấy con số thuần tuý làm nên một quy luật (@thm:cnv-counting).
- *Công thức thực nghiệm là một đường kẻ qua các điểm đo.* Nó có phạm vi và độ tản (@eq:cnv-pipe).
- *Một phần nước, ba món hàng.* Ai biết ma sát thì biết cả nhiệt và phân tử, ở vách nhẵn trong dòng chảy rối (@eq:cnv-analogy).
- *Miếng vải ướt dừng ở chỗ hai mật độ dòng bằng nhau.* Gió biến mất khỏi công thức (@eq:cnv-wet-bulb).
- *Bạn chỉ giữ được một thứ.* Khi bể lớn lên, phần vách cho mỗi lít giảm và quãng đường dài ra (@sec:cnv-what-stays).

Bốn bức vách đáng nhớ, với $h$ tính bằng W/(m² K):

| Bức vách | $h$ | Màng |
| --- | ---: | ---: |
| không khí trong phòng | 10 | 3 mm |
| nước đứng yên ở một cái ống ấm | 600 | 1 mm |
| nước trong ống, 0,8 m/s | 3000 | 0,2 mm |
| không khí trong cùng ống, cùng $\mathrm{Re}$ | 60 | 0,4 mm |

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $h = J_q/\Delta T$ | hệ số truyền nhiệt, đơn vị W/(m² K) | @eq:cnv-h |
| $k = J/\Delta c$ | hệ số truyền khối, đơn vị m/s | @eq:cnv-k |
| $\delta = \lambda/h$ hoặc $D/k$ | cái màng cho kết quả y như thế | @eq:cnv-film |
| $\mathrm{Re} = \rho uL/\eta$ | dòng chảy so với độ nhớt | @eq:cnv-reynolds |
| $\mathrm{Pr} = \eta c_p/\lambda$, $\mathrm{Sc} = \eta/(\rho D)$ | động lượng so với nhiệt, động lượng so với phân tử | @eq:cnv-prandtl |
| $\mathrm{Nu} = hL/\lambda$, $\mathrm{Sh} = kL/D$ | độ dài so với màng | @eq:cnv-nusselt |
| $f = 8\tau_\mathrm s/(\rho\bar u^2)$ | hệ số ma sát của ống | @sec:cnv-cloud-and-line |
| $j$ | đường cong chung, gần $f/8$ | @eq:cnv-analogy |
| $T_\mathrm w$ | nhiệt độ bầu ướt | @eq:cnv-wet-bulb |
| $N_\mathrm p = P/(\rho N^3D_\mathrm s^5)$ | chuẩn số công suất của cánh khuấy | @eq:cnv-power-number |
| $t_\mathrm m$ | thời gian trộn | @eq:cnv-mixing-time |

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau một ngày kể từ hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Lấy gì chia cho gì thì được $h$, và vì sao đó không phải là một định luật? (@sec:cnv-divide)
2. Hãy nói bằng một câu xem $\mathrm{Re}$ so cái gì với cái gì. (@sec:cnv-reynolds)
3. Bảy đại lượng và bốn đơn vị cơ bản: bao nhiêu con số thuần tuý? (@sec:cnv-count)
4. Vì sao nhiệt kế ướt không để ý đến gió? (@sec:cnv-wet-cloth)
5. Một cái bể có chiều dài tăng gấp mười, công suất cho mỗi lít giữ nguyên. Thời gian trộn và phần vách cho mỗi lít thay đổi thế nào? (@sec:cnv-what-stays)
