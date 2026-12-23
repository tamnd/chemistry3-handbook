---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/12-the-balance-point/summary.md
source_hash: 65a43e72
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao một phản ứng lên dốc lại xảy ra được? Cốc nước có gas đã cho ví dụ đầu tiên. Sản phẩm trộn lẫn với những gì đang có ở đó, những phân tử đầu tiên của nó rất rẻ, và phản ứng chạy cho đến khi logarit đã dùng hết độ dốc. @fig:ext-summary-balance-point có cả chương trên một trang.

::: figure fig:ext-summary-balance-point {fig=p3-12-summary-balance-point width=1}
Từ một bảng số đến một hỗn hợp. Năng lượng Gibbs chuẩn đặt độ nghiêng, sự trộn lẫn uốn cong con đường, và điểm thấp nhất là nơi thương số có giá trị $K$.
:::

1. Dọc theo một phản ứng, một hỗn hợp kín chỉ có một con số, độ tiến triển $\xi$. Độ dốc của năng lượng Gibbs của nó là $\Delta G = \sum\nu_\mathrm{B}\mu_\mathrm{B}$ (@der:ext-slope).
2. Nơi độ dốc âm, phản ứng đi sang phải, và nơi nó dương, phản ứng đi sang trái. Khi cân bằng, nó bằng không, và hai vế có cùng một giá.
3. Trong một hỗn hợp khí lí tưởng hay một dung dịch loãng, con đường là một thung lũng có một điểm thấp nhất, vì sự trộn lẫn uốn nó cong lên ở mọi chỗ (@der:ext-one-minimum). Ở hai đầu, con đường dốc đứng vô cùng.
4. $\Delta G^\circ$ làm thung lũng nghiêng đi. Một giá trị dương dời điểm thấp nhất về phía điểm xuất phát, nhưng không bao giờ dời hết.
5. $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ trong mọi hỗn hợp. Khi cân bằng, $Q_\mathrm{r} = K$ và $\Delta G^\circ = -RT\ln K$ (@der:ext-k-from-g).
6. Một sai số 1 kJ/mol ở $\Delta G^\circ$ là một hệ số 1,5 ở $K$ khi ở 25 °C, và 1,13 khi ở 1000 K.
7. Chất rắn tinh khiết và chất lỏng tinh khiết được tính là 1, nhưng chúng phải có mặt. Nơi không có gì trộn lẫn thì không có thung lũng, và phản ứng đi đến một đầu hoặc đứng yên.
8. Một $\Delta G^\circ$ thuộc về một phương trình, một nhiệt độ và một trạng thái chuẩn. Thiếu chúng, nó chẳng nói lên điều gì.
9. Hai phản ứng trong một bình có chung một điểm thấp nhất. Ở đó cả hai độ dốc đều bằng không, và mỗi nguyên tố có cùng một giá trong mọi phân tử của nó.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $n_\mathrm{B} = n_{\mathrm{B},0} + \nu_\mathrm{B}\,\xi$ | @eq:ext-amounts | một phản ứng trong một hệ kín |
| $\Delta G = \sum\nu_\mathrm{B}\,\mu_\mathrm{B}$ | @eq:ext-slope | $T$ và $p$ không đổi, công duy nhất là công của áp suất |
| $\Delta G^\circ = \sum\nu_\mathrm{B}\,\mu^\circ_\mathrm{B}$ | @eq:ext-standard | luôn luôn; đó là một định nghĩa |
| $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ | @eq:ext-quotient | luôn luôn, với hoạt độ; với áp suất cho khí lí tưởng, với nồng độ cho dung dịch loãng |
| $\Delta G^\circ = -RT\ln K$ | @eq:ext-rule | như trên |
| $K_\text{mới} = K_\text{cũ}\,\mathrm{e}^{-\delta/RT}$ | @eq:ext-factor | $\Delta G^\circ$ khác nhau $\delta$, cùng nhiệt độ |
| $\mathrm{d}G_\mathrm{sys} = \Delta G_1\,\mathrm{d}\xi_1 + \Delta G_2\,\mathrm{d}\xi_2$ | @eq:ext-two-slopes | hai phản ứng độc lập, $T$ và $p$ không đổi |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\xi$ | độ tiến triển của phản ứng, mol | @sec:ext-road |
| $\nu_\mathrm{B}$ | số tỉ lượng, âm với chất phản ứng | @sec:ext-road |
| $G_\mathrm{sys}$ | năng lượng Gibbs của tất cả những gì trong bình, kJ | @sec:ext-slope |
| $\Delta G$ | độ dốc của $G_\mathrm{sys}$ dọc theo phản ứng, kJ/mol | @sec:ext-slope |
| $\Delta G^\circ$ | cũng số ấy khi mỗi chất ở trạng thái chuẩn của nó, kJ/mol | @sec:ext-table |
| $a_\mathrm{B}$ | hoạt độ của B, không có đơn vị | @sec:ext-table |
| $Q_\mathrm{r}$, $K$ | thương số phản ứng, và giá trị của nó khi cân bằng | @sec:ext-table |

## Những con số đáng nhớ

| Đại lượng | Con số |
| -------------------------------------------- | ------------ |
| $RT$ ở 25 °C và ở 1000 K | 2,479 và 8,314 kJ/mol |
| $\Delta G^\circ$ cho một hệ số mười ở $K$, 25 °C | 5,71 kJ/mol |
| như trên, ở 1000 K | 19,1 kJ/mol |
| điểm thấp nhất của đường cong trộn lẫn với A và B, 25 °C | −1,72 kJ/mol |
| phần của B khi $\Delta G^\circ$ = +5 kJ/mol, 25 °C | 11,7 phần trăm |
| $K$ của phản ứng khí than ướt ở 1000 K | 1,44 |

## Gấp sách lại

1. Vẽ con đường của một phản ứng A ⇌ B có $\Delta G^\circ$ dương, rồi đánh dấu trên đó $\Delta G^\circ$, một $\Delta G$ và điểm thấp nhất.
2. Vì sao với chất khí, điểm thấp nhất nằm ở bên trong, còn với đá vôi dưới một áp suất $\ce{CO2}$ cố định thì nó nằm ở một đầu?
3. Hãy kể cho ai đó trong ba câu vì sao nước có gas chua dù acid nằm ở phía lên dốc.
4. Bốn dòng nào dẫn từ độ dốc đến $\Delta G^\circ = -RT\ln K$?
