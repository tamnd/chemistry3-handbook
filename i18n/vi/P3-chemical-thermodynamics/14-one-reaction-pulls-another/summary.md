---
title: Tóm tắt
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/summary.md
source_hash: 250f6feb
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao đồng đến trước, rồi đến thiếc và sắt, còn nhôm thì muộn đến thế? Không thứ quặng nào tự nó cho oxygen đi. Phải có một đối tác lấy oxygen. Carbon là một đối tác có đường đi xuống theo nhiệt độ, và nó gặp các đường của kim loại, hết đường này đến đường khác. Kim loại giữ oxygen càng chặt thì lửa phải càng nóng, và với nhôm thì lửa không đủ. @fig:cou-summary-coupling có cả chương trên một trang.

::: figure fig:cou-summary-coupling {fig=p3-14-summary-coupling width=1}
Cả chương trên một trang. Câu hỏi ở giữa đến trước tiên. Chỉ khi có một chất chung thì hai mũi tên mới cộng lại được.
:::

Tám câu giữ cả chương lại với nhau.

1. Cộng hai phản ứng thì bạn cộng $\Delta G$ của chúng và nhân $K$ của chúng.
2. Tổng chỉ có nghĩa khi phản ứng này tạo ra thứ mà phản ứng kia dùng, và thứ ấy đi được từ phản ứng này sang phản ứng kia.
3. Một tấm bản đồ của các oxide có $\Delta G^\circ$ cho 1 mol $\ce{O2}$, nên hai đường bất kì trừ cho nhau được.
4. Một đường đi lên vì mất đi một chất khí. Nó dốc hơn từ chỗ kim loại sôi.
5. Kim loại của đường dưới lấy oxygen của đường trên.
6. Carbon cháy thành $\ce{CO}$ thì tạo thêm khí, nên đường của nó đi xuống và cuối cùng đến được mọi kim loại.
7. Tế bào trao tận tay một nhóm phosphate. ATP trả bằng khoảng cách của nó đến cân bằng chứ không phải bằng một liên kết.
8. Các định luật nói đi theo chiều nào và đi được bao xa. Chúng không nói nhanh đến đâu.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| --- | --- | --- |
| $\Delta G_1 + \Delta G_2 = \Delta G_3$ | @eq:cou-add | mỗi chất có một $\mu$ trong cả hai phản ứng |
| $\Delta G_1^\circ + \Delta G_2^\circ = \Delta G_3^\circ$ | @eq:cou-add-standard | một nhiệt độ và một bảng số |
| $K_3 = K_1K_2$ | @eq:cou-multiply | một nhiệt độ |
| $\mathrm{d}\,\Delta G^\circ/\mathrm{d}T = -\Delta S^\circ$ | @eq:cou-slope | giữa hai chỗ gãy, ở áp suất không đổi |
| $RT\ln(p_{\ce{O2}}/p^\circ) = \Delta G^\circ$ | @eq:cou-oxygen | kim loại và oxide tinh khiết, ở thể rắn hoặc lỏng, và oxygen là khí lí tưởng |
| $\Delta G' = \Delta G'^\circ + RT\ln Q_\mathrm{r}$ | @ex:cou-atp-in-the-cell | pH là 7 và dung dịch loãng |
| $\Delta G = RT\ln(c_\mathrm{in}/c_\mathrm{out}) + zF\,U$ | @eq:cou-sodium | các ion loãng; $U$ là điện thế bên trong trừ đi bên ngoài |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $\nu_\mathrm{B}$ | số của chất B trong một phương trình, dương với sản phẩm, không có đơn vị | @sec:cou-why-add |
| $\Delta G$, $\Delta G^\circ$ | năng lượng Gibbs của một phản ứng, thực và chuẩn, kJ/mol | @sec:cou-why-add |
| $K$, $Q_\mathrm{r}$ | hằng số và thương số của một phản ứng, không có đơn vị | @sec:cou-why-add |
| $\Delta S^\circ$ | entropy chuẩn của một phản ứng, J/K cho các lượng trong phương trình | @sec:cou-why-rise |
| $p_{\ce{O2}}$ | áp suất oxygen khi cân bằng với một oxide và kim loại của nó, bar | @sec:cou-oxygen-scale |
| $\Delta G'^\circ$ | năng lượng Gibbs chuẩn ở pH 7, trong nước, kJ/mol | @ex:cou-glucose |

## Gấp sách lại

Hãy lấy một tờ giấy và trả lời mà không nhìn sách. Một tuần sau hãy làm lại.

1. Vẽ một tấm bản đồ có đường của một kim loại, của $\ce{2C + O2 -> 2CO}$ và của $\ce{C + O2 -> CO2}$. Với mỗi độ dốc, hãy nói nó từ đâu mà có.
2. Khí của một cái lò có 50 % $\ce{CO}$ và 50 % $\ce{CO2}$ ở 1000 K. Kim loại sắt có an toàn trong khí ấy không?
3. ATP sẽ trả bao nhiêu trong một tế bào đã đến cân bằng?
4. Bạn hỏi gì trước khi cộng $\Delta G$ của hai phản ứng?

Câu trả lời thứ hai là không, vì sắt cần hơn 59 %. Câu thứ ba là không trả gì cả. Các câu khác ở @sec:cou-two-gases và @sec:cou-condition.
