---
title: Tóm tắt
source: content/P9-photochemistry/09-bonds-that-turn/summary.md
source_hash: b29d5e1d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với một cái chớp mắt, và với một phân tử sẽ chờ hàng trăm năm trong tối. Ánh sáng không làm nó vội vã vượt qua ngọn đồi của mình. Ánh sáng đưa nó đến một nơi không có ngọn đồi.

::: figure fig:ret-summary {fig=p9-09-summary-hinge-and-funnel width=1}
Cả chương trong một hàng: ánh sáng, con dốc, cái phễu, hai phía, và một hỗn hợp đi đến chỗ dừng. Dưới mỗi bước có ghi điều gì quyết định ở đó.
:::

- *Một liên kết xoay.* Trong sự đồng phân hoá quang, mọi nguyên tử ở lại, và một liên kết đôi có hình dạng khác (@def:ret-photoisomerization).
- *Trong một trăm photon* mà chất màu của mắt nhận, 65 photon làm nó xoay. Sự kiện kết thúc sau 200 fs, và khoảng bốn trong một trăm nghìn có thể phát sáng (@ex:ret-eye).
- *Một liên kết đôi nghỉ phép.* Một electron ở hộp trên lấy đi cái giữ cho phân tử phẳng (@sec:ret-boxes).
- *Núi ở dưới, thung lũng ở trên.* Ở 90°, trạng thái cơ bản cao nhất và trạng thái kích thích thấp nhất (@fig:ret-hinge).
- *Trong tối*, liên kết chờ hơi ấm. Ở 25 °C, một cái đèo 100 kJ/mol nghĩa là mười giờ, và thêm 5,7 kJ/mol làm thời gian ấy dài gấp mười lần (@ex:ret-dark).
- *Ánh sáng làm việc theo cả hai chiều.* Một công tắc trong ánh sáng một màu dừng lại ở một hỗn hợp (@def:ret-photostationary). Đó không phải là cân bằng. Độ mạnh của đèn đặt ra thời gian chứ không đặt ra chỗ dừng.
- *Các mặt có thể chạm nhau.* Với hai hướng, hai mặt có thể gặp nhau ở một điểm, và phân tử rơi qua đó mà không phát sáng (@def:ret-conical-intersection).
- *Ở lại hay thay đổi?* Sự ghép mạnh và phân tử chậm: tính cách thay đổi. Sự ghép yếu và phân tử nhanh: tính cách được giữ (@law:ret-landau-zener).

Dự đoán của bạn ở trang đầu: *C* đúng. *A* quên rằng dạng cong cũng nhận ánh sáng. *B* cần hai tích $\varepsilon\Phi$ bằng nhau cho cả hai dạng, và đó là một sự tình cờ hiếm có.

## Các công thức và khi nào chúng đúng

| Công thức | Ở đâu | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $x_\mathrm{pss} = \dfrac{\varepsilon_t\Phi_{t\to c}}{\varepsilon_t\Phi_{t\to c} + \varepsilon_c\Phi_{c\to t}}$ | @eq:ret-mixture | một màu, không có gì khác phản ứng, và lối đi trong tối chậm so với ánh sáng |
| $k = (k_\mathrm{B}T/h)\,\mathrm{e}^{-\Delta G^\ddagger/RT}$ | @law:pas-eyring | phân tử ở lại trên mặt dưới và vượt một cái đèo |
| $P_\mathrm{LZ} = \mathrm{e}^{-2\pi H_{12}^2/(\hbar v \lvert s_1 - s_2\rvert)}$ | @eq:ret-landau-zener | hai trạng thái, một đường thẳng, một lần đi qua, tốc độ không đổi. Một cái phễu thật có nhiều hướng hơn |
| thời gian của các electron $\approx h/\Delta E$ | @sec:ret-old-rule | một ước lượng, đúng trong phạm vi vài lần |

## Chỗ nào hay hỏng, và điều gì giúp được

| Chỗ trượt | Điều giúp được |
| ------------------------------ | -------------------------------------------- |
| So photon với ngọn đồi của đường cong dưới | Vẽ cả hai đường cong, và bắt đầu mũi tên ở chỗ phân tử |
| Quên lối trở về bằng ánh sáng | Hỏi về sản phẩm: nó có nhận cả màu này không? |
| Đưa độ mạnh của đèn vào hỗn hợp | Xem $q$ biến mất như thế nào trong @der:ret-mixture |
| Chỉ dùng $\varepsilon$ hoặc chỉ dùng $\Phi$ | Luôn dùng tích của cả hai |
| Đặt kJ/mol vào công thức của Landau và Zener | Chia sự ghép và các độ dốc cho $N_\mathrm{A}$ |
| Lẫn "ở lại trên đường cong" với "giữ tính cách" | Mỗi lần đều nói rõ mình muốn nói điều nào |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta$ | góc xoay, 0° là cong và 180° là thẳng | @sec:ret-hinge |
| $\Phi_{t\to c}$, $\Phi_{c\to t}$ | hiệu suất xoay, cho mỗi photon mà dạng này đã nhận | @der:ret-mixture |
| $\varepsilon_t$, $\varepsilon_c$ | hệ số hấp thụ của hai dạng, L/(mol cm) | @der:ret-mixture |
| $x_\mathrm{pss}$ | phần của dạng cong ở trạng thái quang dừng | @eq:ret-mixture |
| $q$ | độ mạnh của đèn, biến mất | @der:ret-mixture |
| $H_{12}$ | sự ghép của hai trạng thái, J, in ra bằng kJ/mol | @law:ret-landau-zener |
| $s_1$, $s_2$ | độ dốc của hai đường thẳng, N | @law:ret-landau-zener |
| $v$ | tốc độ dọc theo đường đi, m/s | @law:ret-landau-zener |
| $P_\mathrm{LZ}$ | cơ hội giữ tính cách trong một lần đi qua | @eq:ret-landau-zener |

## Sáu câu hỏi cho ngày mai

Gấp sách lại và trả lời chúng sau một ngày. Nếu có câu nào chưa ra, hãy đến mục ghi trong ngoặc.

1. Một liên kết đôi trở thành gì khi một electron được nâng lên? (@sec:ret-boxes)
2. Vì sao chất màu của mắt hầu như không phát sáng? (@sec:ret-hundred)
3. Bốn con số nào đặt ra hỗn hợp của một công tắc ánh sáng, và con số nào thì không? (@sec:ret-tug)
4. Bạn phân biệt một trạng thái quang dừng với một cân bằng bằng cách nào? (@sec:ret-how-long)
5. Vì sao hai nguyên tử không có giao điểm nón, khi các trạng thái của chúng pha trộn được? (@sec:ret-landscape)
6. Một phân tử đi qua chỗ cắt nhau nhanh hơn. Nó giữ tính cách của mình thường xuyên hơn hay ít hơn? (@sec:ret-two-lines)
