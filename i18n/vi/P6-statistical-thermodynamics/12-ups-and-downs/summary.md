---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/12-ups-and-downs/summary.md
source_hash: a6a903b5
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:ups-summary có cả chương trong bốn hình. Hãy kể lại câu chuyện từ trái sang phải, với một con số cho mỗi hình.

::: figure fig:ups-summary {fig=p6-12-summary-wobble-and-work width=1}
Thăng giáng cho biết những gì: số hạt, một nhiệt dung, lực kéo của một chuỗi, và một năng lượng tự do.
:::

- *Một số đếm.* Những vật đến và đi ngẫu nhiên thì chao theo căn bậc hai của trung bình (@law:ups-count). Ít hơn nghĩa là có trật tự, nhiều hơn nghĩa là có nhóm. Với $m$ lần nhìn, chính phương sai cũng lệch chừng $\sqrt{2/m}$.
- *Một năng lượng.* Thăng giáng của năng lượng chính là nhiệt dung (@law:ups-energy). Một khối nước cạnh 10 nm lên xuống nửa độ. Một mol thì chỉ chao một phần trong $10^{12}$ phần.
- *Một chuỗi.* $N$ mắt xích chỉ đi xa được $\sqrt N$ mắt xích (@law:ups-chain-size). Một chuỗi kéo trở lại vì khi bị kéo dãn, nó có ít cách hơn. Lực kéo ấy tăng theo $T$.
- *Một công.* Khi một vật nhỏ bị biến đổi nhanh, mỗi lần thử tốn một công khác. Trung bình của các thừa số $\mathrm{e}^{-w/(kT)}$ vẫn cho $\Delta A$ (@law:ups-jarzynski).
- *Định luật thứ hai.* Nó đúng cho trung bình. Một lần thử có thể rẻ hơn $z\,kT$, nhưng nhiều nhất là một lần trong $\mathrm{e}^z$ lần thử (@eq:ups-price-of-luck).
- *Một phép thử.* Sáu dòng của những lần kéo một sợi RNA có trung bình từ 104 đến 116 $kT$, và tất cả thuộc về một năng lượng tự do gần 110 (@lab:ups-six-rows).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ---------------------------------- | ------------ | ------------------------------ |
| $\sigma^2 = \langle n\rangle$ | @eq:ups-count | mỗi vật có xác suất nhỏ và không biết đến các vật kia |
| $\sigma_E^2 = kT^2C_V$ | @eq:ups-energy | mẫu đã yên với một cái kho; $C_V$ của cả mẫu |
| $\langle R^2\rangle = Nb^2$ | @eq:ups-chain-size | các mắt xích không có cái giá và không có trí nhớ |
| $\langle x\rangle/(Nb) = \tanh(fb/(kT))$ | @eq:ups-chain-force | cũng chuỗi ấy trên một đường thẳng; trong không gian thì @eq:ups-chain-space |
| $\langle\mathrm{e}^{-w/(kT)}\rangle = \mathrm{e}^{-\Delta A/(kT)}$ | @eq:ups-jarzynski | mỗi lần thử bắt đầu khi đã yên; thật nhiều lần thử |
| $\langle w\rangle \ge \Delta A$ | @eq:ups-second-law-mean | luôn luôn, cho trung bình |
| $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ | @eq:ups-bell | công có dạng một quả chuông |

Những con số đáng thuộc lòng. Ở nhiệt độ phòng, $kT$ là 4,1 pN nm: một lực vài piconiutơn trên một nanômét. Số đếm 100 chắc đến 10 %, số đếm 10 000 chắc đến 1 %.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\langle n\rangle$ | trung bình của một số đếm, không có đơn vị | @law:ups-count |
| $\sigma_E$ | độ lệch chuẩn của năng lượng, J | @law:ups-energy |
| $\sigma_T$ | thăng giáng của nhiệt độ của một mẫu nhỏ, K | @eq:ups-sigma-t |
| $N$, $b$ | số mắt xích; chiều dài một mắt xích, m | @law:ups-chain-size |
| $R$ | khoảng cách giữa hai đầu của một chuỗi, m | @law:ups-chain-size |
| $f$ | lực kéo một chuỗi, N | @law:ups-chain-force |
| $\langle x\rangle$ | vị trí trung bình của đầu cuối theo hướng kéo, m | @law:ups-chain-force |
| $w$ | công của một lần thử, J; dương khi nó đi vào | @law:ups-jarzynski |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Một số đếm 100 chao bao nhiêu? (@sec:ups-same-place)
2. Một số đếm chao ít hơn căn bậc hai của nó thì nghĩa là gì? (@sec:ups-too-calm)
3. Vì sao không ai thấy năng lượng của một mol chao? (@sec:ups-never-saw)
4. Khi bạn kéo một chuỗi, cái gì kéo trở lại? (@sec:ups-no-spring)
5. Loại trung bình nào của công cho năng lượng tự do? (@sec:ups-why-right)
6. Một lần kéo riêng lẻ có được phép tốn ít hơn $\Delta A$ không? (@sec:ups-second-law)
