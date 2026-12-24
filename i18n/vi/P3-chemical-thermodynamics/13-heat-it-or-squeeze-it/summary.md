---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/summary.md
source_hash: fbf0b438
translator: agent:vi-2026-12
reviewed_by: ""
---

Có thể tìm ra 16,35 phần trăm ở bàn giấy không? Gần như được. Các bảng cho 16,2 phần trăm với khí lí tưởng và 16,9 với khí thực, và trong hai đáp số, ta hiểu rõ đáp số thứ hai hơn. Kèm độ không đảm bảo, nó là $16{,}9 \pm 0{,}7$, và cái ống năm 1923 nằm ở bên trong. @fig:sqz-summary-heat-or-squeeze có cả chương trên một trang.

::: figure fig:sqz-summary-heat-or-squeeze {fig=p3-13-summary-heat-or-squeeze width=1}
Hai bàn tay khác nhau trên một hỗn hợp. Hơi nóng thay đổi $K$. Áp suất thay đổi $Q_\mathrm{r}$. Hỗn hợp dịch đi cho đến khi hai số ấy lại bằng nhau.
:::

1. Độ dốc của $\ln K$ theo $1/T$ là $-\Delta H^\circ/R$ ở mỗi nhiệt độ (@der:sqz-van-t-hoff). Một phản ứng toả nhiệt có hằng số nhỏ hơn ở chỗ nóng.
2. Nhiệt không đổi thì tốt cho một bước ngắn. Từ 25 đến 450 °C, nó làm hằng số của ammonia sai 3,9 lần.
3. Áp suất không đụng đến $K$. Nó làm $Q_\mathrm{r}$ thay đổi $f^{\Delta\nu}$ lần, và hỗn hợp dịch về bên có ít phân tử khí hơn (@der:sqz-pressure).
4. Một chất khí không phản ứng thì không thay đổi gì ở thể tích không đổi. Ở áp suất không đổi, nó có tác dụng như một áp suất thấp hơn (@der:sqz-inert-gas).
5. Thêm một chất phản ứng có thể làm bớt sản phẩm: ở áp suất không đổi, khi nitơ đã chiếm hơn một nửa khối khí, thêm nitơ sẽ lấy bớt ammonia.
6. Với một phần nitơ và ba phần hydrogen, một căn bậc hai cho phần ammonia ở mọi nhiệt độ và áp suất (@der:sqz-one-equation).
7. Trong khí thực, mỗi áp suất riêng phần có $\phi$ của nó. Tất cả đi vào một hệ số $K_\phi$, bằng 0,89 ở 100 atmôtphe và 450 °C.
8. Một lần trúng duy nhất chứng minh được ít. Độ lệch thay đổi theo áp suất thì chỉ về phía chất khí. Độ lệch đứng yên thì chỉ về phía $K$.
9. Độ không đảm bảo 0,35 kJ/mol ở một lượng nhiệt là 12 phần trăm ở $K$ tại 450 °C, và 0,7 điểm phần trăm ammonia. Lượng ammonia năm 1923 đòi một nhiệt tạo thành gần −45,55 kJ/mol, và ba cái ống khác đồng ý. Các nhiệt lượng kế nói −45,90 và hơn thế. Những người lập bảng đã biết chuyện này và không tìm ra lời giải.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\mathrm{d}\ln K/\mathrm{d}(1/T) = -\Delta H^\circ/R$ | @eq:sqz-van-t-hoff | luôn luôn, với nhiệt ở đúng nhiệt độ này |
| $\ln(K_2/K_1) = -(\Delta H^\circ/R)(1/T_2 - 1/T_1)$ | @eq:sqz-integral | $\Delta H^\circ$ không đổi giữa $T_1$ và $T_2$ |
| $Q_\mathrm{r} = Q_x\,(p/p^\circ)^{\Delta\nu}$ | @eq:sqz-pressure | khí lí tưởng |
| $\Delta G = \Delta\nu\,RT\ln f$ | @eq:sqz-slope-after | khí lí tưởng, ngay sau khi một hỗn hợp cân bằng bị ép $f$ lần |
| $Q_\mathrm{r} = K\,g^{\Delta\nu}$ | @eq:sqz-inert | khí lí tưởng, khí trơ ở $T$ và $p$ không đổi |
| $K = Q_x\,(p/p^\circ)^{-2}K_\phi$ | @eq:sqz-k-phi | phản ứng tạo ammonia, khí thực |
| $y/(1-y)^2 = q$ | @eq:sqz-one-equation | như trên, một phần nitơ với ba phần hydrogen |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta\nu$ | số phân tử khí tạo ra trừ số phân tử khí dùng hết, theo phương trình | @sec:sqz-squeeze |
| $f$, $g$ | số lần mà mọi áp suất riêng phần tăng lên hay giảm đi | @sec:sqz-squeeze, @sec:sqz-argon |
| $Q_x$ | thương số viết bằng phần mol | @sec:sqz-squeeze |
| $y$ | phần mol của ammonia | @sec:sqz-one-equation |
| $q$ | con số chứa $T$, $p$ và $\phi$ của hỗn hợp ammonia | @sec:sqz-one-equation |
| $K_\phi$ | thương số của các hệ số hoạt áp | @sec:sqz-one-equation, @sec:sqz-factor |
| $\delta$ | độ dịch của nhiệt tạo thành của ammonia, kJ/mol | @sec:sqz-turned |

## Những con số đáng nhớ

| Đại lượng | Con số |
| -------------------------------------------- | ------------ |
| $K$ của $\ce{N2 + 3H2 <=> 2NH3}$ ở 25 và ở 450 °C | $5{,}4 \times 10^5$ và $4{,}90 \times 10^{-5}$ |
| nhiệt độ mà ở đó $K$ này bằng 1 | 183 °C |
| thêm mười độ ở 450 °C | $K$ bớt đi 21 phần trăm |
| ammonia ở 450 °C và 100 atm: lí tưởng, thực, đo năm 1923 | 16,2; 16,9 và 16,35 phần trăm |
| ammonia ở 450 °C và 300 atm, lí tưởng và thực | 32,0 và 35,4 phần trăm |
| $RT$ ở 450 °C | 6,013 kJ/mol |

## Gấp sách lại

1. Không dùng công thức, hãy giải thích cho ai đó vì sao hằng số của một phản ứng toả nhiệt giảm ở chỗ nóng. Hãy dùng entropy của môi trường.
2. Argon đi vào một hỗn hợp đang cân bằng. Trước khi trả lời, bạn hỏi câu gì?
3. Hai sai số nào gặp nhau ở 100 atmôtphe, và các điểm ở 10 atmôtphe đã tách chúng ra như thế nào?
4. Viết chuỗi bước từ một nhiệt tạo thành đến một phần ammonia, mỗi bước một công thức.
