---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/05-areas/summary.md
source_hash: 95bf2894
translator: agent:vi-2026-12
reviewed_by: ""
---

Một khối nước đá lạnh nhận bao nhiêu nhiệt trên đường đến nhiệt độ nóng chảy? Một con số của bảng thì không đủ, vì con số ấy thay đổi dọc đường. Câu trả lời là một diện tích. @fig:are-chapter-map gom các cách tìm diện tích vào một trang.

::: figure fig:are-chapter-map {fig=f1-05-chapter-map width=1}
Bốn cách làm việc với một diện tích, và điều phải hỏi ở mỗi cách.
:::

- *Các dải.* Cắt khoảng ra thành những dải mà trong đó gần như không có gì thay đổi. Độ cao nhân bề rộng, rồi cộng lại. Với một đường cong chỉ đi lên, tổng dưới và tổng trên kẹp diện tích thật ở giữa.
- *Tích phân.* Con số mà các tổng tiến đến khi các dải mỏng dần (@def:are-integral). Đơn vị của nó là đơn vị của độ cao nhân với đơn vị của bề rộng.
- *Độ dốc và diện tích.* Độ dốc của một diện tích là độ cao ở điểm cuối của nó. Vì thế hai phép toán đảo ngược nhau, và một công thức có độ dốc bằng độ cao thì cho diện tích từ hai đầu mút.
- *Dưới trục.* Các dải nằm dưới trục mang dấu trừ. Trước hết hãy hỏi bạn muốn biết số còn lại sau khi bù trừ, hay toàn bộ phần đã đi qua theo cả hai chiều.
- *Một bảng nhỏ.* Số mũ của luỹ thừa tăng thêm một, rồi chia cho số mũ mới. Với $1/x$, diện tích là một logarit. Hàm mũ giữ nguyên, rồi chia cho $k$ của nó.
- *Số liệu.* Nóc nghiêng tốt hơn nóc bằng. Bề rộng còn một nửa thì sai số còn một phần tư, và hai tổng gộp lại cho bạn biết sai số lớn bao nhiêu.
- *Các đỉnh.* Lượng chất nằm ở diện tích chứ không ở độ cao. Đường nền là một lựa chọn, và các đỉnh nhỏ chịu sai lệch vì nó nhiều nhất.
- *Khoảng không có điểm cuối.* Một diện tích không có điểm cuối vẫn có thể hữu hạn, nếu đường cong giảm đủ nhanh.
- *Số trung bình.* Độ cao của hình chữ nhật có cùng bề rộng và cùng diện tích. Với một sự phân rã, thời gian sống trung bình là $1/k$, dài hơn chu kì bán rã.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| diện tích $= F(b) - F(a)$ | @eq:are-ends | độ dốc của $F$ là độ cao, ở mọi nơi từ $a$ đến $b$ |
| luỹ thừa: $x^{n+1}/(n + 1)$ | @eq:are-power | $n$ khác $-1$ |
| hàm mũ: $\mathrm{e}^{kx}/k$ | @eq:are-exp | $k$ là hằng số và khác không |
| nóc nghiêng | @eq:are-trapezoid | luôn đúng nếu coi là một tổng; coi là diện tích thì nó có sai số của @eq:are-rule-error |
| giá trị tốt hơn từ hai tổng | @eq:are-better | bề rộng còn một nửa, và đường cong trơn |
| quả chuông: $1{,}064\,h\,w$ | @eq:are-half-width | đỉnh có hình quả chuông và không có đuôi |
| $\int_0^\infty \mathrm{e}^{-kt}\,\mathrm{d}t = 1/k$ | @eq:are-endless | $k$ dương |
| $t_{1/2} = 0{,}693\,\tau$ | @eq:are-half-and-mean | sự phân rã theo hàm mũ |

Tất cả các hàng này là toán học. Hoá học đi vào cùng với độ cao. Công của một chất khí ở một nhiệt độ, $-nRT\ln(V_2/V_1)$, là diện tích dưới $1/V$, và nó chỉ đúng chừng nào định luật chất khí đúng và pit-tông đi chậm.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\int_a^b f\,\mathrm{d}x$ | diện tích dưới $f$ từ $a$ đến $b$, đơn vị của $f$ nhân đơn vị của $x$ | @sec:strips |
| $F$ | ở đây là một công thức có độ dốc bằng $f$; ở nơi khác là hằng số Faraday | @sec:slope-and-area |
| $w$ | công thực hiện lên chất khí, J; với các đỉnh là bề rộng ở nửa độ cao, s | @sec:a-small-table |
| $h$ | độ cao của một đỉnh, mV | @sec:area-from-data |
| $\sigma$ | quả chuông rộng đến đâu, s | @sec:area-from-data |
| $\bar f$ | trung bình của $f$ trên một khoảng, đơn vị của $f$ | @sec:endless-ranges-and-means |
| $\tau$ | thời gian sống trung bình, s hoặc h | @sec:endless-ranges-and-means |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao tổng dưới và tổng trên kẹp diện tích thật ở giữa, và khi nào thì không? (@sec:strips)
2. Độ dốc của một diện tích là gì, và vì sao? Hãy vẽ dải cuối cùng. (@sec:slope-and-area)
3. Vì sao mỗi lần thể tích của một chất khí tăng gấp đôi thì cho cùng một công? (@sec:a-small-table)
4. Bạn có một tổng với 10 dải và một tổng với 20 dải. Hai tổng gộp lại cho bạn biết điều gì? (@sec:area-from-data)
5. Một đỉnh cao bằng một nửa và rộng gấp ba đỉnh bên cạnh. Đỉnh nào có diện tích lớn hơn? Bạn phải biết điều gì trước khi nói đến lượng chất? (@sec:area-from-data)
6. Vì sao thời gian sống trung bình dài hơn chu kì bán rã? (@sec:endless-ranges-and-means)
