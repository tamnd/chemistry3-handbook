---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/summary.md
source_hash: 2f2a9d0a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:wid-summary-map và che cột bên phải. Trong bốn lí do, bạn làm nhỏ được lí do nào bằng một cái máy tốt hơn, và lí do nào bằng ít khí hơn?

::: figure fig:wid-summary-map {fig=p5-10-summary-map width=1}
Bốn lí do của một bề rộng. Với mỗi lí do: cái gì gây ra nó, nó lớn lên theo cái gì, nó cho hình dạng nào, và nó nói với bạn điều gì.
:::

- *Không vạch nào không có bề rộng.* Một sóng kéo dài trong thời gian ngắn không có màu chính xác. Bề rộng là một chia cho $\pi$ lần thời gian sống của sự đung đưa (@law:wid-life-and-width).
- *Hai thời gian sống.* Sự đung đưa sống lâu gấp đôi năng lượng, khi không có gì khác làm phiền nó. Mỗi công thức phải nói rõ nó dùng cái nào (@law:wid-swing-lives-twice).
- *Bay.* Các phân tử đến và đi lấy những màu hơi khác nhau. Bề rộng là một phần cố định của số sóng, lớn lên theo căn bậc hai của nhiệt độ và giảm theo căn bậc hai của khối lượng (@law:wid-doppler).
- *Gặp.* Mỗi cuộc gặp làm sự đung đưa lạc nhịp. Bề rộng lớn lên cùng nhịp với áp suất (@law:wid-pressure).
- *Chỗ giữa ở yên.* Thêm nữa vẫn chất khí ấy làm vạch rộng ra chứ không sâu thêm, một khi các cuộc gặp đã thắng (@sec:wid-middle-stays).
- *Hai hình dạng.* Chuyển động cho một vạch có chân ngắn, và một sóng bị cắt cho một vạch có cánh dài (@def:wid-lorentz-and-gauss).
- *Cái máy.* Một cửa sổ rộng hơn vạch làm vạch thấp và rộng. Diện tích của một vạch yếu đứng vững trước điều đó, còn độ cao thì không (@sec:wid-window).
- *Đen ở giữa.* Một vạch bão hoà giấu các phân tử khỏi mọi con số đơn giản (@def:wid-saturated-line).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $\tau_\mathrm{s} = 2\tau$ | @eq:wid-twice | chỉ sự mất năng lượng chấm dứt sự đung đưa |
| $\Gamma = 1/(\pi c\tau_\mathrm{s}) = 1/(2\pi c\tau)$ | @eq:wid-life | sự đung đưa giảm theo một hàm mũ |
| $\tilde\nu_\text{lấy} = \tilde\nu_0(1 - v/c)$ | @eq:wid-shift | vận tốc nhỏ hơn vận tốc ánh sáng rất nhiều |
| $\Gamma_\mathrm{D} = 7{,}162\times10^{-7}\,\tilde\nu\sqrt{T/M}$ | @eq:wid-doppler | khí có một nhiệt độ và không có dòng chảy; K và g/mol |
| $\Gamma_\text{gặp} = \gamma_1p_1 + \gamma_2p_2$ | @eq:wid-pressure | chất khí, không phải chất lỏng; một nhiệt độ |
| $2^{-(2u)^2}$ và $1/(1+(2u)^2)$ | @eq:wid-shapes | chỉ một lí do tác động |
| $\Gamma \approx 0{,}53\,\Gamma_\text{gặp} + \sqrt{0{,}22\,\Gamma_\text{gặp}^2 + \Gamma_\mathrm{D}^2}$ | @eq:wid-both | chuyển động và các cuộc gặp cùng lúc, đúng đến một phần trăm |

Có ba con số đáng thuộc lòng. Một thời gian sống 1 ps tạo ra khoảng 5 cm⁻¹. Ở áp suất thường, một vạch của một phân tử nhỏ rộng khoảng một phần mười số sóng. Và chuyển động tạo ra vài phần triệu của số sóng.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Bề rộng là lỗi của máy." | Chỉ khi một cái máy tốt hơn làm nó nhỏ đi (@sec:wid-window). |
| "Lượng khí gấp đôi, độ sâu gấp đôi." | *Diện tích* gấp đôi, nếu vạch yếu (@sec:wid-middle-stays). |
| "Ánh sáng có đúng một màu." | Chỉ một sóng không có điểm cuối mới thế (@sec:wid-counting-waves). |
| "Vạch rộng nghĩa là thời gian sống ngắn." | Nó nghĩa là thời gian sống *ít nhất* là chừng đó (@sec:wid-read-a-life). |
| "Bề rộng là 0,065." | Hãy hỏi người ta đếm từ giữa ra hay từ bên này sang bên kia (@def:wid-line-width). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Gamma$ | toàn bộ bề rộng ở nửa độ cao, cm⁻¹ hoặc Hz | @def:wid-line-width |
| $\Gamma_\mathrm{D}$ | phần do chuyển động | @eq:wid-doppler |
| $\Gamma_\text{gặp}$ | phần do các cuộc gặp | @eq:wid-pressure |
| $\gamma$ | bề rộng cho mỗi đơn vị áp suất, cm⁻¹/kPa | @eq:wid-pressure |
| $\tau$ | thời gian sống của năng lượng, s | @sec:wid-molecule-rings |
| $\tau_\mathrm{s}$ | thời gian sống của sự đung đưa, s | @eq:wid-twice |
| $u$ | khoảng cách tới điểm giữa, tính bằng toàn bộ bề rộng | @eq:wid-shapes |
| $v$ | vận tốc dọc theo chùm sáng, m/s | @eq:wid-shift |

## Sáu câu hỏi cho ngày mai

1. Vì sao một nốt ngắn không có tần số chính xác, ngay cả với một chiếc micrô hoàn hảo?
2. Sự đung đưa sống lâu gấp đôi năng lượng. Hãy nói vì sao, không dùng công thức.
3. Vạch nào của một chất khí là nhiệt kế tốt hơn, vạch ở 100 cm⁻¹ hay vạch ở 10 000 cm⁻¹?
4. Lượng khí gấp năm lần, mà chỗ giữa của vạch vẫn ở yên. Các phân tử mới đã đi đâu?
5. Bạn thấy một vạch rộng 0,3 cm⁻¹. Hãy nêu hai phép thử cho biết đó có phải là do cái máy không.
6. Khi nào diện tích của một vạch không còn đếm được các phân tử?
