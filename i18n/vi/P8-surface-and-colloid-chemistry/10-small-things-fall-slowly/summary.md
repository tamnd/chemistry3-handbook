---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/summary.md
source_hash: 93052ea3
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che nửa bên phải của @fig:stl-summary. Mỗi bức tranh trong bốn bức ứng với định luật nào, và trong đó $d$ có luỹ thừa bậc mấy?

::: figure fig:stl-summary {fig=p8-10-summary-small width=1}
Cả chương trong bốn bức tranh: rơi, điệu nhảy, độ cao và ánh sáng. Mỗi bức có một luỹ thừa của kích thước.
:::

- *Hệ keo.* Những mảnh cỡ 1 nm đến 1 µm của một chất ở trong một chất khác (@def:stl-colloid).
- *Bề mặt tăng lên.* Một gam thạch anh ở dạng hạt 1 µm có 2,3 m², và ở dạng hạt 10 nm có 226 m² (@eq:stl-area).
- *Sự rơi.* Nhỏ đi mười lần thì rơi chậm đi một trăm lần. Một hạt 100 nm cần 114 ngày cho 10 cm (@law:stl-stokes).
- *Một kích thước từ một cái đồng hồ.* Quãng đường và thời gian cho ra kích thước, với một quả cầu khô, cứng và đứng riêng một mình (@eq:stl-clock).
- *Điệu nhảy.* Quãng đường của nó đi theo căn bậc hai của thời gian và không hỏi đến khối lượng riêng (@law:stl-stokes-einstein).
- *Bên nào thắng?* Trong một giây, đường biên là 1 µm cho thạch anh trong nước. Với thời gian dài hơn thì sự rơi thắng, vậy mà không hạt nào ở mãi dưới đáy (@sec:stl-who-wins).
- *Độ cao.* Một đám đông đứng cao bằng cỡ một $k_\mathrm{B}T$ có thể nâng một hạt (@def:stl-gravitational-length, @thm:stl-height-law).
- *Đám đông cần chỗ.* Định luật đơn giản đúng ở phần thưa phía trên (@sec:stl-crowd-needs-room).
- *Ánh sáng.* Một hạt nhỏ làm ánh sáng rẽ sang bên theo $d^6/\lambda^4$. Vậy lối đi có màu xanh, và các cục làm nó đục (@law:stl-rayleigh).
- *Sự nhấp nháy.* Hạt nhỏ làm ánh sáng run rẩy nhanh (@thm:stl-dls).
- *Ba dụng cụ, ba kích thước.* Kích thước nào cũng là một trung bình, và ánh sáng thấy các hạt lớn (@sec:stl-three-means).
- *Cái chai.* Vàng 10 nm sẽ đứng cao 4,4 cm. 10 nm là lời đoán của chúng tôi, và câu này chỉ đúng chừng nào không hạt nào dính vào hạt khác (@sec:stl-back-to-the-bottle).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $A_\mathrm{s} = 6/(\rho d)$ | @eq:stl-area | các mảnh là những quả cầu cùng kích thước |
| $u = (\rho_\mathrm{p}-\rho)\,g\,d^2/(18\eta)$ | @eq:stl-stokes | một quả cầu, chậm, ở xa thành bình và xa các quả cầu khác |
| $D = k_\mathrm{B}T/(3\pi\eta d)$ | @eq:stl-stokes-einstein | một quả cầu lớn so với các phân tử |
| $l_\mathrm{g} = 6k_\mathrm{B}T/(\pi(\rho_\mathrm{p}-\rho)\,g\,d^3)$ | @eq:stl-length | luôn luôn, vì đó là định nghĩa |
| $n(z) = n(0)\,\mathrm{e}^{-z/l_\mathrm{g}}$ | @eq:stl-height | trạng thái dừng, ít hạt, chất lỏng lặng |
| $I \propto d^6/\lambda^4$ | @eq:stl-rayleigh | $d$ nhỏ hơn khoảng $\lambda/10$, và hạt không nuốt ánh sáng |
| $g(\tau) = \mathrm{e}^{-2Dq^2\tau}$ | @eq:stl-flicker | các hạt như nhau, đơn lẻ, và ánh sáng rẽ chỉ một lần |

## Điều gì hỏng

| Người ta nói | Đúng ra là |
| ------------------------------ | ------------------------------------------ |
| "Nó nhỏ đến mức lơ lửng." | Nó rơi, nhưng chậm (@mis:stl-light). |
| "Có gì đó đẩy nó lên." | Không có gì đẩy. Nó lang thang (@mis:stl-pushed-up). |
| "31 năm nữa nó sẽ xuống đến đáy." | Ở 10 nm, điệu nhảy mạnh hơn sự rơi rất nhiều (@ex:stl-dance). |
| "Kích thước là 198 nm." | Theo trung bình nào? (@ex:stl-means) |
| "Sữa trắng vì trong đó có một chất trắng." | Trong đó có những thứ trong suốt với nhiều bề mặt (@sec:stl-white-blue-clear). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | đường kính của một mảnh, m | @eq:stl-area |
| $\rho_\mathrm{p}$, $\rho$ | khối lượng riêng của mảnh và của chất lỏng, kg/m³ | @eq:stl-stokes |
| $\eta$ | độ nhớt, Pa s | @eq:stl-stokes |
| $u$ | tốc độ rơi không đổi, m/s | @eq:stl-stokes |
| $D$ | hệ số khuếch tán, m²/s | @eq:stl-stokes-einstein |
| $F$ | trọng lượng trừ lực đẩy, N; ở đây không phải năng lượng tự do | @eq:stl-weight |
| $l_\mathrm{g}$ | độ dài trọng trường, m | @eq:stl-length |
| $n(z)$ | số hạt trong một thể tích ở độ cao $z$, 1/m³ | @eq:stl-height |
| $n$ | chiết suất, không đơn vị, chỉ có trong $q$ | @eq:stl-flicker |
| $\theta$ | góc giữa chùm sáng và mắt; ở đây không phải phần chỗ ngồi | @eq:stl-flicker |
| $\lambda$ | bước sóng của ánh sáng, m | @eq:stl-rayleigh |
| $\tau$, $\tau_\mathrm{c}$ | thời gian giữa hai lần nhìn, và thời gian để nhảy múa hết quãng $1/q$, s | @eq:stl-time |
| $q$ | sóng xoay nhanh đến đâu theo quãng đường, 1/m; ở đây không phải nhiệt | @eq:stl-flicker |
| $g(\tau)$ | độ giống của ánh sáng với chính nó sau $\tau$; ở đây không phải sức hút của Trái Đất | @eq:stl-flicker |
| $C$ | độ lách trong một chất khí, không đơn vị | @eq:stl-slip |

## Sáu câu hỏi cho ngày mai

1. Vì sao một hạt 100 nm cần thời gian gấp mười nghìn lần một hạt 10 µm?
2. Vì sao điệu nhảy không hỏi đến khối lượng riêng?
3. $l_\mathrm{g}$ là gì, nói bằng một câu, không có công thức?
4. Vì sao một hệ keo đục hơn khi các hạt của nó dính vào nhau?
5. Trong một nghìn hạt có một hạt rộng gấp mười. Trung bình theo số hạt nói gì, và ánh sáng nói gì?
6. Ngoài điệu nhảy, cái chai của Faraday cần gì để vàng của nó ở lại phía trên?
