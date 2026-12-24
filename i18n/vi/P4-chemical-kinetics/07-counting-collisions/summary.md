---
title: Tóm tắt
source: content/P4-chemical-kinetics/07-counting-collisions/summary.md
source_hash: 37450bc4
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với một cái đê khâu đầy không khí và một con số có 29 chữ số. @fig:hit-summary cho thấy nó co lại thành một hằng số tốc độ như thế nào.

::: figure fig:hit-summary {fig=p4-07-summary-meetings width=1}
Bốn chặng từ một kích thước đến một hằng số tốc độ: cái ống, các cặp, phần tốt, và thừa số cho tất cả những gì các quả cầu không biết.
:::

- *Một phân tử.* Nó quét một cái ống có diện tích $\sigma = \pi d^2$. Trong một căn phòng, nó gặp phân tử khác 7 tỉ lần trong một giây, và giữa hai lần nó bay khoảng 67 nm, gấp 180 lần kích thước của chính nó (@sec:one-molecule-on-its-way).
- *Mọi cuộc gặp.* Hãy đếm các cặp. Tăng gấp đôi cả hai bên thì được gấp bốn lần. Nếu mọi cuộc gặp đều có tác dụng thì một hằng số tốc độ sẽ ở gần $10^{11}$ L/(mol s), và đó là giới hạn tốc độ cho hai phân tử trung hoà (@sec:all-meetings).
- *Số ít.* Chỉ năng lượng dọc theo đường nối hai tâm mới ép được. Phần ở phía trên ngưỡng là $\mathrm{e}^{-E_0/RT}$, hai trong một tỉ với 50 kJ/mol (@der:hit-line-of-centres).
- *Độ dốc.* Trong mô hình, nó lớn hơn ngưỡng một nửa $RT$, tức 1,2 kJ/mol trong một căn phòng (@der:hit-slope-of-the-model).
- *Thừa số không gian.* Số đo được chia cho số tính được. Với bảy cặp của không khí, nó nằm giữa 0,02 và 0,0005. Nó là một thừa số sửa chữa, chứ không chỉ là chuyện các phía (@def:hit-steric-factor).
- *Chỗ hình ảnh này dừng.* Một ion thì kéo, và $P$ lớn hơn 1. Hai phân tử có thể ở lại với nhau, và một phản ứng có thể chậm lại khi nóng lên. Các quả cầu không có hình dạng, không có lò xo, không có lực kéo và không có entropy (@sec:where-the-picture-stops).
- *Bài thực hành.* Kích thước là do chọn, và $A$ nằm rất xa các điểm đo. Một thừa số không gian đúng đến hai hay ba lần, và đôi khi chẳng đúng đến đâu cả (@lab:hit-factors-from-the-air).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\sigma = \pi d^2$ | @eq:hit-cross-section | các quả cầu cứng |
| $z = \sqrt2\,\sigma\bar v\,N/V$ | @eq:hit-one-molecule | một chất khí gồm các quả cầu cứng, loãng hơn chất lỏng rất nhiều |
| $\lambda = \dfrac{1}{\sqrt2\,\sigma N/V}$ | @eq:hit-free-path | như trên; và bình rộng hơn $\lambda$ |
| $k_\text{all} = \sigma\bar v_\mathrm{r}N_\mathrm{A}$ | @eq:hit-k-all | lần chạm nào cũng có tác dụng; không có gì kéo |
| $\varepsilon_\text{line} = \varepsilon(1 - b^2/d^2)$ | @eq:hit-line-energy | các quả cầu cứng và nhẵn |
| $k = \sigma\bar v_\mathrm{r}N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}$ | @eq:hit-line-of-centres | các quả cầu cứng có một ngưỡng, và các tốc độ của một chất khí ở trạng thái cân bằng |
| $E_\mathrm{a} = E_0 + \tfrac12RT$ | @eq:hit-half-rt | cùng mô hình ấy |
| $P = \dfrac{A}{\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r}N_\mathrm{A}}$ | @eq:hit-steric-factor | luôn luôn: đó là một định nghĩa, với một $\sigma$ được chọn |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $d$, $\sigma$ | khoảng cách hai tâm lúc chạm nhau, nm, và tiết diện, nm² | @sec:one-molecule-on-its-way |
| $z$, $Z$ | số cuộc gặp của một phân tử trong mỗi giây; mọi cuộc gặp trong mỗi đơn vị thể tích và mỗi giây | @sec:one-molecule-on-its-way |
| $\lambda$ | quãng đường tự do trung bình, nm | @sec:one-molecule-on-its-way |
| $\bar v$, $\bar v_\mathrm{r}$ | tốc độ trung bình, và tốc độ trung bình của hạt này so với hạt kia, m/s | @sec:one-molecule-on-its-way |
| $m_\mathrm{r}$ | khối lượng rút gọn | @sec:one-molecule-on-its-way |
| $b$ | khoảng cách mà đường đi lệch khỏi tâm, nm | @sec:the-few-that-count |
| $\varepsilon_0$, $E_0$ | ngưỡng cho một cuộc gặp, J, và cho một mol, kJ/mol | @sec:the-few-that-count |
| $P$ | thừa số không gian, không có đơn vị | @sec:the-steric-factor |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Vì sao bán kính của cái ống là $d$ chứ không phải $d/2$? (@sec:one-molecule-on-its-way)
2. Vì sao tốc độ biến mất khỏi quãng đường tự do? (@sec:one-molecule-on-its-way)
3. Câu nào về các cặp đứng sau $r = k[\ce{A}][\ce{B}]$? (@sec:all-meetings)
4. Năng lượng nào phải lớn hơn ngưỡng? (@sec:the-few-that-count)
5. Bên trong một thừa số không gian có gì? Hãy kể ba thứ. (@sec:the-steric-factor)
6. Một phản ứng chậm lại khi được làm ấm. Điều ấy nói gì về các quả cầu? (@sec:where-the-picture-stops)
