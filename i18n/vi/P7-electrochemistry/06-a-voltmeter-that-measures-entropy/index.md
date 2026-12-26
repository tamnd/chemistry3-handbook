---
title: Vôn kế đo được entropy
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/index.md
source_hash: 2d1963c3
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ent-opening-two-readings {fig=p7-06-opening-two-readings width=1}
Hai lần đọc của một cái pin, ở 20 và ở 30 °C. Đó là pin hydrogen với silver chloride, và mọi chất trong đó đều ở trạng thái chuẩn. Số liệu: Bates và Bower [@bates1954].
:::

Có người đặt một cái pin vào bể nước 20 °C và đọc được 225,57 mV. Rồi bể nước ấm lên. Ở 30 °C đồng hồ chỉ 219,04 mV. Trong @fig:ent-opening-two-readings chỉ có thế: hai chấm, và một đường đi xuống sáu milivôn rưỡi.

Từ hai chấm này, bạn đọc ra được một entropy. Khi phản ứng này chạy, entropy của nó giảm 63 J/(K mol).

Điều đó đáng làm bạn ngạc nhiên. Tập P3 đã phải trả giá đắt cho các entropy. Người ta làm lạnh từng chất đến gần độ 0 tuyệt đối. Rồi nhiệt đi vào, từng bước một, và cả một đường cong được cộng lại. Muốn biết nhiệt của một phản ứng, bạn cần một nhiệt lượng kế, trong đó các chất phản ứng đến hết. Còn ở đây thì sao? Đồng hồ gần như không lấy dòng điện nào. Trong một giờ đo, hầu như chẳng có gì phản ứng. Không ở đâu có ai đo nhiệt.

Vậy làm sao hai điện áp biết được điều mà một nhiệt lượng kế lạnh biết? Và nếu chúng biết, thì chúng còn biết gì nữa?

## Mục tiêu

Sau chương này bạn có thể:

- chứng tỏ bằng hai cách rằng độ dốc của một điện áp là một entropy;
- rút $\Delta G$, $\Delta S$, $\Delta H$ và $\Delta C_p$ của một phản ứng ra từ một bảng điện áp, và nói mỗi đại lượng chắc đến đâu;
- nói pin nào lấy nhiệt từ căn phòng, và vì sao việc đó không phá định luật nào;
- tính điện áp mà ở đó pin không cho ra nhiệt;
- tính nhiệt của một cái pin đang làm việc, và nói phần nào trong đó bạn tiết kiệm được.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng có $\Delta H = \qty{-40.1}{kJ/mol}$ và $\Delta S = \qty{-62.5}{J/(K.mol)}$. Ở 25 °C, $\Delta G$ bằng bao nhiêu? Xem @def:gib-gibbs-energy.
2. Năng lượng Gibbs của một chất thay đổi bao nhiêu trong một kelvin, nếu entropy của nó là 130 J/(K mol)? Xem @law:gib-slopes.
3. Một phản ứng chuyển hai electron và cho 1,10 V. $\Delta G$ bằng bao nhiêu? Xem @eq:ele-gibbs.
4. Một động cơ làm việc giữa 30 và 20 °C. Nhiều nhất thì phần nào của nhiệt nó nhận có thể thành công? Xem @eq:one-carnot.

Câu trả lời là: (1) $-40{,}1 + 298{,}15\times0{,}0625 = \qty{-21.5}{kJ/mol}$. (2) Nó giảm 130 J/mol. (3) −212 kJ/mol. (4) $10/303{,}15$, tức là 3,3 phần trăm.

## Dự đoán

Một ắc quy chì phóng điện với một dòng điện rất nhỏ. Mọi chất trong đó đều ở trạng thái chuẩn. Lúc đầu ắc quy ấm đúng bằng căn phòng. Nhiệt độ của nó sẽ thế nào?

- **A.** Tăng một chút. Ắc quy nào làm việc cũng ấm lên.
- **B.** Giảm một chút.
- **C.** Đứng yên. Dòng điện rất nhỏ thì không sinh nhiệt.
- **D.** Tăng nhiều bằng khi có dòng điện lớn, nhưng chậm hơn.

Hãy viết ra chữ bạn chọn và một lí do. @sec:ent-lead-takes-heat sẽ trở lại câu này.
