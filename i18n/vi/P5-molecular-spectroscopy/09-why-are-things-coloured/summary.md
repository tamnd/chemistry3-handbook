---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/09-why-are-things-coloured/summary.md
source_hash: f8fcc3a9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:cfl-summary-map và che các chữ trên những mũi tên. Mũi tên nào chỉ đi một chiều? Mũi tên nào không cần một phân tử nào cả?

::: figure fig:cfl-summary-map {fig=p5-09-summary-map width=1}
Từ cấu trúc đến bước nhảy, từ bước nhảy đến dải, và từ dải đến màu.
:::

- *Cái còn lại.* Một vật chỉ lấy ánh sáng thì có màu của ánh sáng mà nó để lại (@law:cfl-missing-light).
- *Các phần nhân với nhau.* Hai tấm kính, tấm này sau tấm kia, nhân các phần đi qua với nhau. Độ hấp thụ của chúng cộng lại (@eq:cfl-passes).
- *Một chiều.* Một phổ cho một màu. Một màu không trả lại phổ (@sec:cfl-no-way-back).
- *Diện tích.* Không phải độ cao mà diện tích của một dải đo độ mạnh của nó. Một electron trên một lò xo có $f = 1$ (@def:cfl-oscillator-strength).
- *Độ đung đưa.* Từ diện tích, người ta có moment lưỡng cực chuyển mức, và từ đó biết điện tích đung đưa bao xa (@eq:cfl-strength-from-dipole).
- *Dãy.* Càng nhiều liên kết đôi trong một dãy không đứt quãng thì bước nhảy càng nhỏ (@fig:cfl-longer-row).
- *Khoảng cách.* Các liên kết thay phiên nhau giữ lại một khoảng cách, và vì thế củ cà rốt màu cam chứ không đen cũng không trong suốt (@prop:cfl-gap-stays).
- *Bốn loại.* Bước nhảy của một dãy thì mạnh. Bước nhảy từ một cặp electron riêng thì yếu, và nước dời nó về phía xanh lam. Bước nhảy giữa hai đám mây d thì yếu. Bước nhảy làm dời điện tích thì mạnh (@sec:cfl-four-kinds).
- *Không phẩm màu.* Bầu trời, một màng xà phòng và một đống muối có vẻ ngoài của chúng nhờ cấu trúc. Màu của một cấu trúc có thể đổi khi vật bị xoay, nghiền hay ép. Màu của một phẩm màu thì ở lại (@sec:cfl-film).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------- | ------------ | ------------------------------ |
| $T = 10^{-A}$ | @eq:cfl-passes | vật lấy ánh sáng và không tán xạ nó |
| $\sigma = \qty{3.82e-21}{cm^2} \times \varepsilon$ | @eq:cfl-shadow | ε tính bằng L/(mol cm) |
| $f = 4{,}32 \times 10^{-9} \int \varepsilon\,\mathrm{d}\tilde\nu$ | @def:cfl-oscillator-strength | dải đứng tách khỏi các láng giềng |
| $f = 4{,}70 \times 10^{-7}\,\tilde\nu\,\mu^2$ | @eq:cfl-strength-from-dipole | μ tính bằng debye, phân tử nằm theo mọi hướng |
| $E(q) \approx E_\infty + b/q$ | @eq:cfl-gap-that-stays | các chuỗi cùng một họ, từ 3 đến 15 liên kết đôi |
| $\lambda = 2nd/(m + \tfrac12)$ | @eq:cfl-film | một màng trong không khí, ánh sáng rơi thẳng xuống |

Có hai con số đáng thuộc lòng. Photon khả kiến có từ 1,8 đến 3,1 eV. Một phẩm màu mạnh có $\varepsilon$ gần 100 000 L/(mol cm).

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Một vật màu lục lấy ánh sáng lục." | Nó để lại ánh sáng lục (@mis:cfl-green-takes-green). |
| "Một phẩm màu lấy hết một màu, hoặc không lấy gì." | Nó lấy một phần, và nhiều phẩm hơn thì lấy nhiều hơn (@mis:cfl-all-or-nothing). |
| "Dải cao nhất là dải mạnh nhất." | Diện tích mới đáng kể (@sec:cfl-area). |
| "Chuỗi dài hơn thì lúc nào cũng đỏ hơn." | Dãy mới đáng kể, và nó không được đứt (@mis:cfl-longer-chain-redder). |
| "Ánh sáng vàng có bước sóng 580 nm." | Nó cũng có thể là lục cùng với đỏ (@sec:cfl-no-way-back). |
| "Màu nào cũng đến từ một phẩm màu." | Có những màu đến từ một cấu trúc (@mis:cfl-every-colour-a-dye). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $T$ | phần ánh sáng đi qua | @eq:cfl-passes |
| $A$ | độ hấp thụ | @eq:cfl-passes |
| $\varepsilon$ | hệ số hấp thụ mol, L/(mol cm) | @sec:cfl-shadow |
| $\sigma$ | bóng của một phân tử, cm² | @eq:cfl-shadow |
| $f$ | lực dao động tử | @def:cfl-oscillator-strength |
| $\mu$ | moment lưỡng cực chuyển mức, D | @eq:cfl-strength-from-dipole |
| $q$ | số liên kết đôi trong một dãy | @eq:cfl-gap-that-stays |
| $E_\infty$ | năng lượng photon của một chuỗi không có điểm cuối, eV | @eq:cfl-gap-that-stays |
| $n$, $d$ | chiết suất và bề dày của một màng | @eq:cfl-film |

## Năm câu hỏi cho ngày mai

1. Vì sao củ cà rốt không đen?
2. Hai dải có cùng độ cao, và một dải rộng gấp đôi. Dải nào mạnh hơn, và mạnh hơn bao nhiêu?
3. Với hai dung môi, bạn làm cách nào biết được một dải đến từ một cặp electron riêng?
4. Vì sao từ một màu, bạn không nói được phân tử nào ở đó?
5. Bạn thử thế nào để biết màu xanh lam của một chiếc lông chim có phải là một phẩm màu không?
