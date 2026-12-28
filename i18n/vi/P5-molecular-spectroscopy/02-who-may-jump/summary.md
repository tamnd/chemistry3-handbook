---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/02-who-may-jump/summary.md
source_hash: 41682c9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:jmp-summary-map và che các chữ trên mũi tên. Mũi tên nào cần hai trạng thái? Mũi tên nào cần một hình vẽ của ba hàm?

::: figure fig:jmp-summary-map {fig=p5-02-summary-map width=1}
Từ trường của ánh sáng đến một quy tắc, và từ một quy tắc trở lại một vạch yếu.
:::

- *Chỗ bám.* Ở một phân tử trung hoà, một sóng dài chỉ cảm thấy một điều: moment lưỡng cực của nó. Nó chỉ cho được năng lượng cho một lưỡng cực đung đưa cùng nhịp với nó (@eq:jmp-power).
- *Ba cách đung đưa.* Lưỡng cực có sẵn lúc nghỉ đung đưa khi phân tử quay. Lưỡng cực thay đổi theo liên kết đung đưa khi phân tử dao động. Một đám mây đung đưa khi một electron nhảy (@sec:jmp-turn-it, @sec:jmp-shake-it, @sec:jmp-lift-one).
- *Vì sao là một hiệu.* Một trạng thái thì đứng yên. Trạng thái trộn của hai trạng thái sóng sánh với tần số $(E_2 - E_1)/h$, và đây là tần số của vạch (@eq:jmp-beat).
- *Một con số.* Đám mây sóng sánh xa đến đâu, đó là moment lưỡng cực chuyển mức, một tích phân có ba thừa số (@def:jmp-transition-dipole).
- *Con số ấy làm gì.* Bình phương của nó làm nên diện tích của vạch và tốc độ của đường đi xuống. Màu có mặt với luỹ thừa ba, nên các trạng thái năng lượng cao rơi xuống nhanh (@der:jmp-life).
- *Các quy tắc.* Mỗi quy tắc là một danh sách các số 0. Chẵn đi sang lẻ, lò xo đi một bậc, cây gậy đi một bậc, và spin giữ nguyên (@fig:jmp-rules).
- *Bị cấm.* Số 0 thuộc về một mô hình. Các phân tử bên cạnh, điện trường, tứ cực, nam châm, dao động và sự ghép spin-quỹ đạo làm cửa hé ra một khe. Khi ấy một đường dài hoặc một thời gian dài làm vạch hiện ra (@sec:jmp-weak).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------- | ------------ | ------------------------------ |
| $\nu = (E_2 - E_1)/h$ | @eq:jmp-beat | luôn luôn, với hai mức sắc nét |
| $\boldsymbol\mu_{fi} = \int \psi_f^{*}\hat{\boldsymbol\mu}\psi_i\,\mathrm{d}\tau$ | @eq:jmp-transition-dipole | sóng dài hơn phân tử rất nhiều |
| $\lvert x_{kj}\rvert = 8jkL/\pi^2(j^2-k^2)^2$ | @eq:jmp-box-area | cái hộp có tường cứng, $j + k$ lẻ |
| $A = 16\pi^3\nu^3\lvert\mu\rvert^2/3\varepsilon_0hc^3$ | @eq:jmp-life | một đường đi xuống, nhờ lưỡng cực, khí loãng |
| diện tích $= 2\pi^2\tilde\nu\lvert\mu\rvert^2/3\varepsilon_0hc$ | @eq:jmp-area | mọi hướng, trạng thái dưới đầy, trạng thái trên trống |
| $q\psi_v = \sqrt{\tfrac{v+1}2}\,\psi_{v+1} + \sqrt{\tfrac v2}\,\psi_{v-1}$ | @eq:jmp-spring | một lò xo hoàn hảo |

Có hai con số đáng thuộc lòng. Một electron ở trên cao rơi xuống trong vài nanô giây. Một liên kết đang dao động mà không ai chạm vào thì chờ nhiều mili giây.

## Hay nhầm ở đâu

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Bị cấm nghĩa là không bao giờ." | Nghĩa là yếu (@sec:jmp-never). |
| "Không có vạch, vậy không có chuyển động." | Không có vạch, vậy không có chỗ bám (@sec:jmp-twins-shake). |
| "Moment lưỡng cực càng lớn thì dải dao động càng mạnh." | *Sự thay đổi* của moment lưỡng cực càng lớn thì mới thế (@sec:jmp-shake-it). |
| "Các quy tắc là những định luật riêng." | Chúng là các số 0 của một tích phân (@sec:jmp-who-made). |
| "Electron chạy dọc theo đường cong." | Đường cong không phải là một con đường (@sec:jmp-no-path). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\boldsymbol\mu_{fi}$, $\mu_{ul}$ | moment lưỡng cực chuyển mức, D | @eq:jmp-transition-dipole |
| $x_{kj}$ | cũng là nó nhưng không có điện tích, theo một hướng, nm | @eq:jmp-box-area |
| $A_{ul}$ | tốc độ của đường tự rơi xuống, s⁻¹ | @eq:jmp-life |
| $\tau$ | thời gian sống trung bình, s | @der:jmp-life |
| $\tilde\nu$, $\nu$ | số sóng, cm⁻¹, và tần số, Hz | @eq:jmp-handy |
| $\mathcal E$ | điện trường, V/m | @eq:jmp-power |
| $v$, $J$ | số của dao động và số của chuyển động quay | @eq:jmp-spring, @prop:jmp-stick |

## Năm câu hỏi cho ngày mai

1. Vì sao một sóng dài chỉ cảm thấy moment lưỡng cực của một phân tử trung hoà?
2. Một trạng thái thì đứng yên. Vậy sự đung đưa từ đâu ra?
3. Hãy vẽ lí do vì sao ánh sáng không dẫn từ trạng thái 1 lên trạng thái 3 của một cái hộp.
4. Cùng một moment lưỡng cực, một lần ở vi sóng và một lần ở tử ngoại. Trạng thái nào sống lâu hơn, và vì sao?
5. Một vạch bị cấm, mà bạn thấy nó. Hãy kể ba chuyện có thể đã xảy ra.
