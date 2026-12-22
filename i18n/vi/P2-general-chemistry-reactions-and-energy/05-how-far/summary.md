---
title: Tóm tắt
source: content/P2-general-chemistry-reactions-and-energy/05-how-far/summary.md
source_hash: 15468849
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ống khí nâu hàn kín, đi từ nước đá hay đi từ nước nóng, đều đến cùng một màu. Nó đứng yên ở chỗ mà số cặp tách ra bằng số cặp tạo thành, và chỗ ấy tính được từ một bảng năng lượng Gibbs. @fig:far-summary đặt cạnh nhau điều bạn thấy, điều các phân tử làm và điều công thức nói.

::: figure fig:far-summary {fig=p2-05-summary-three-views width=1}
Khí nâu ở 25 °C và 1 bar, theo ba cách nhìn. Hai ống đi từ hai phía đến cùng một màu nâu. Tách ra và ghép lại vẫn tiếp diễn với cùng tốc độ. Năng lượng Gibbs thấp nhất ở đúng chỗ hỗn hợp dừng lại.
:::

Sáu câu nên giữ lại:

- Khi cân bằng, phản ứng thuận và phản ứng nghịch vẫn chạy với cùng tốc độ, nên các lượng không đổi. Chúng không nhất thiết bằng nhau.
- Mọi hỗn hợp của một phản ứng ở một nhiệt độ có cùng $K$ khi cân bằng, dù lúc đầu thế nào.
- So sánh $Q_\mathrm{r}$ với $K$: nhỏ hơn thì phản ứng đi sang phải, lớn hơn thì đi sang trái.
- $K$ có được từ $\Delta G^\circ$, và $\Delta G^\circ$ dương nghĩa là $K$ nhỏ hơn 1. Vẫn có một ít xảy ra.
- Áp suất và việc thêm chất làm thay đổi $Q_\mathrm{r}$. Chỉ nhiệt độ mới làm thay đổi $K$, và nóng lên thì có lợi cho chiều thu nhiệt.
- $K$ nói phản ứng đi xa đến đâu, không nói nó nhanh đến đâu, và chất xúc tác chỉ làm thay đổi chuyện nhanh.

## Các công thức và giới hạn của chúng

| Công thức | Dùng khi |
| ------------------------------ | -------------------------------------------- |
| $K = \dfrac{[\ce{C}]^c[\ce{D}]^d}{[\ce{A}]^a[\ce{B}]^b}$ | hỗn hợp đã yên, đủ loãng, và ở một nhiệt độ; chất rắn và chất lỏng tinh khiết đứng ngoài |
| $\alpha = \sqrt{K/(K + 4p)}$ | một phân tử khí tách thành hai phân tử giống nhau, áp suất chung là $p$ tính bằng bar, và không có khí nào khác |
| $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ | nhiệt độ và áp suất không đổi; khí là lí tưởng, hoặc dung dịch loãng |
| $\Delta G^\circ = -RT\ln K$ | $\Delta G^\circ$ và $K$ ứng với cùng một phương trình và cùng một nhiệt độ |
| $\ln\dfrac{K_2}{K_1} = -\dfrac{\Delta H^\circ}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$ | $\Delta H^\circ$ gần như không đổi giữa hai nhiệt độ: tốt cho vài chục độ, kém cho vài trăm độ |

## Cách tính một hỗn hợp

1. Viết phương trình và $K$ của nó ở nhiệt độ này.
2. Lập ba hàng: lúc đầu, thay đổi, lúc cuối. Hàng thay đổi đi theo các hệ số.
3. Đưa hàng cuối vào thương số rồi cho nó bằng $K$. Nếu tổng số mũ ở tử số và mẫu số không bằng nhau thì hãy dùng nồng độ hay áp suất, đừng dùng lượng chất.
4. Giải bằng căn bậc hai, bằng công thức nghiệm của phương trình bậc hai, hoặc bằng cách chia đôi. Bỏ mọi nghiệm cho một lượng âm.
5. Thay các lượng trở lại vào thương số. Có ra đúng $K$ không?

## Mỗi thay đổi làm gì

| Bạn làm thế này | $Q_\mathrm{r}$ | $K$ | Hỗn hợp |
| ------------------------ | --------------- | --------------- | ------------------------------ |
| thêm một chất phản ứng, cùng thể tích | giảm | giữ nguyên | đi sang phải |
| lấy bớt một sản phẩm, cùng thể tích | giảm | giữ nguyên | đi sang phải |
| nén khí lại | thay đổi, nếu số phân tử khí hai bên khác nhau | giữ nguyên | đi về phía có ít phân tử khí hơn |
| thêm argon, cùng thể tích | giữ nguyên | giữ nguyên | đứng yên |
| thêm một chất rắn tinh khiết đã có sẵn | giữ nguyên | giữ nguyên | đứng yên |
| làm nóng | giữ nguyên | thay đổi | đi theo chiều thu nhiệt |
| thêm chất xúc tác | giữ nguyên | giữ nguyên | đứng yên, nhưng nếu chưa đến nơi thì đến sớm hơn |

## Kí hiệu

| Kí hiệu | Tên | Đơn vị |
| ------------ | -------------------------------------- | ---------------- |
| $K$ | hằng số cân bằng | không có |
| $Q_\mathrm{r}$ | thương số phản ứng | không có |
| $[\ce{A}]$ | nồng độ của A, chia cho 1 mol/L | không có |
| $p(\ce{A})$ | áp suất riêng phần của A | bar |
| $x$, $\xi$ | độ tiến triển của phản ứng | mol |
| $\alpha$ | độ phân li, tức là phần bị tách | không có |
| $\Delta G^\circ$ | năng lượng Gibbs của phản ứng, mọi chất ở 1 bar hoặc 1 mol/L | kJ/mol |
| $\Delta G$ | năng lượng Gibbs của phản ứng trong hỗn hợp như nó đang có | kJ/mol |
| $\Delta H^\circ$ | enthalpy của phản ứng | kJ/mol |
