---
title: Năm lactone và trần của chúng
source: content/M1-polymer-chemistry/12-rings-that-open/06-heat-freedom-and-ceiling.md
source_hash: cfbe3ecd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần trang này, giấy kẻ ô vuông và một máy tính bỏ túi. Các con số lấy từ hai bài tổng quan mà ai cũng đọc được. Một chương trình đã so chúng với văn bản của hai bài ấy.

## Câu hỏi

Vòng càng căng thì cái trần càng cao. Nghe thì đúng, và với những vòng chỉ có nguyên tử carbon (cacbon) thì đó là một quy tắc tốt. Nó có phải là một định luật không? Hãy lấy bốn chiếc vòng cùng cỡ, cùng loại, và nhìn xem.

Cả bốn là lactone (lacton) vòng sáu. Chúng chỉ khác nhau ở thứ treo trên vòng: không có gì, một nhóm CH₃ ở một trong hai chỗ, hoặc một cái đuôi năm nguyên tử carbon. Lactone thứ năm, một vòng năm, đứng cạnh chúng để so sánh.

Trước khi bắt đầu, hãy viết ra một lời đoán. Vòng nào có trần cao nhất, vòng toả ít nhiệt nhất hay vòng toả nhiều nhiệt nhất?

::: lab lab:rop-strain-and-ceiling (Năm lactone và trần của chúng) {kind=data data=rings-and-ceilings}

**Các con số.** Tất cả là của 1 mol/L. Bốn hàng đầu lấy từ một bài tổng quan năm 2016 [@olsen2016thermodynamic], hàng cuối từ một bài tổng quan năm 2025 [@monomerdesign2025].

| Lactone | Trên vòng | $-\Delta H$, kJ/mol | $-\Delta S$, J/(mol K) | trần, °C |
| ------------------------ | ------------ | ------------ | ------------ | ------------ |
| δ-valerolactone | không có gì | 12,2 | 28,6 | 155 |
| δ-caprolactone | CH₃ cạnh O | 13,8 | 41,3 | 62 |
| β-methyl-δ-valerolactone | CH₃ xa O | 13,8 | bài không ghi | 34 |
| δ-decalactone | C₅H₁₁ cạnh O | 20 | 62,5 | 46 |
| γ-butyrolactone (vòng năm) | không có gì | 5,4 | 39,6 | bài không ghi |

**Phần việc của bạn.**

1. **Chỉ nhìn nhiệt.** Vẽ trần của bốn lactone vòng sáu theo $-\Delta H$ vào @fig:rop-lab. Có quy tắc nào không?
2. **Tính.** Tìm $T_\mathrm{c} = \Delta H/\Delta S$ cho ba vòng có cả hai con số. Bạn có được những cái trần của bảng không?
3. **Entropy còn thiếu.** β-methyl-δ-valerolactone phải có $\Delta S$ bằng bao nhiêu?
4. **Cái trần còn thiếu.** Ở 1 mol/L, trần của γ-butyrolactone nằm ở đâu?
5. **Nếu như.** Cho mọi vòng entropy của δ-valerolactone. Trần của chúng sẽ ở đâu? Sự tự do lấy mất bao nhiêu độ?
6. **Hãy phân xử.** Một cái đuôi trên vòng làm gì với nhiệt, và làm gì với sự tự do? Bên nào thắng?

:::

::: figure fig:rop-lab {fig=m1-12-datalab-square width=1}
Giấy cho các điểm của bạn. Nhiệt ở bên dưới và cái trần ở bên trái.
:::

## So sánh

Hãy tự làm trước. Đây là các con số của chúng tôi.

- **Chỉ có nhiệt.** Không có quy tắc nào. Vòng toả ít nhiệt nhất có trần cao nhất. Vòng toả nhiều nhiệt nhất có một trong những cái trần thấp nhất.
- **Tính.** 427, 334 và 320 K, tức 153, 61 và 47 °C. Bảng có 155, 62 và 46 °C. Những chênh lệch nhỏ là do các con số đã làm tròn.
- **Entropy còn thiếu.** $13800/307{,}15 = 44{,}9$ J/(mol K), với dấu trừ. Con số này lớn hơn một chút so với người chị em có nhóm CH₃ cạnh nguyên tử oxygen (oxi).
- **Cái trần còn thiếu.** $5400/39{,}6 = \qty{136}{K}$, tức −137 °C. Ở nhiệt độ này không gì chuyển động. Vì vậy không ai làm chiếc vòng này lớn lên từ một dung dịch 1 mol/L. Người ta lấy nó gần như nguyên chất.
- **Nếu như.** Năm cái trần sẽ là 153, 209, 209, 426 và −84 °C. Với δ-decalactone, phần tự do mất thêm lấy đi 380 độ.
- **Lời phân xử.** Một cái đuôi làm vòng căng hơn, và nhiệt tăng lên. Nhưng sự tự do mất đi tăng nhanh hơn, và sự tự do thắng.

Vì sao một cái đuôi lại tốn tự do? Trong chiếc vòng tự do, cái đuôi vung được theo mọi hướng. Trong mạch, nó đứng cạnh những đơn vị khác và cản đường chúng, còn chúng cản đường nó. Các tác giả của bài tổng quan nói thế này: trật tự cao hơn trong mạch cuối cùng lấn át sức căng.

::: pitfall pit:rop-two-numbers (Hai chiếc vòng tám)
Chuyện này cũng xảy ra với các cyclooctene (xicloocten) ở @sec:double-bonds-change-partners. Với vòng gắn thêm có bốn nguyên tử, sức căng là 20,5 kJ/mol và trần là 335 °C. Với vòng có năm nguyên tử thì là 22,2 kJ/mol và 614 °C. Nếu sức căng là toàn bộ nhiệt, và entropy bằng nhau, thì sức căng thêm 8 phần trăm sẽ cho cái trần thêm 8 phần trăm tính bằng kelvin. Thật ra là 46 phần trăm. Vậy đừng bao giờ tính một cái trần chỉ từ một con số sức căng.
:::

**Dữ liệu loại bỏ điều gì.** Rằng sức căng xếp thứ tự cho các cái trần, dù chỉ trong một họ vòng.

**Chúng không nói được gì.** Các con số tốt đến đâu. Trong bài tổng quan không ghi sai số. Bước 2 cho lại những cái trần của bài trong vòng hai độ, nên có lẽ chúng đã được tính từ chính những nhiệt và entropy ấy. Khi đó bước này thử xem ta đọc bảng có đúng không, chứ không thử thiên nhiên. Một phép thử thật sự sẽ là một cái bình, trong đó có người đi tìm mạch cuối cùng.
