---
title: Tóm tắt
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/summary.md
source_hash: ad61475b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một điện cực là một bức tường biết so sánh, kèm một cái máy hầu như không lấy gì và một thang đo do chính bạn lập. @fig:sen-summary-wall-meter-scale cho thấy mỗi thứ trong ba thứ ấy có thể làm hỏng điều gì.

::: figure fig:sen-summary-wall-meter-scale {fig=a3-11-summary-wall-meter-scale width=1}
Bức tường, cái máy và thang đo, và một lỗi của mỗi thứ. Hai dung dịch đệm tìm ra lỗi thứ hai. Lỗi thứ ba cần thêm một dung dịch đệm ở ngoài hai dung dịch kia. Chỉ một mẫu có ion cạnh tranh mới tìm ra lỗi đầu tiên.
:::

- *Một cái màng so sánh hai bên.* Nó đáp lại tỉ số của các hoạt độ: với ion mang một điện tích ở 25 °C, tỉ số thay đổi mười lần thì điện áp thay đổi 59,16 mV (@def:sen-ion-selective và @law:sen-slope).
- *Có hai điện cực*, vì một điện áp cần một mặt sàn. Cái gì làm sàn dời đi thì cũng làm con số dời đi (@sec:sen-floor).
- *Mẫu là nguồn của chính nó.* Bộ chọn là cái màng, và đầu dò là một cái vôn kế (@sec:sen-five-boxes).
- *Hai dung dịch đệm cho điểm 0 và độ dốc.* Sai số nhỏ nhất ở giữa chúng và lớn dần ra bên ngoài. Một dung dịch đệm thứ ba có thể nói không (@sec:sen-width-of-the-line).
- *Một milivôn là 4 phần trăm* của lượng chất với một điện tích và 8 phần trăm với hai điện tích, ở mọi lượng chất (@der:sen-four-percent).
- *Thuỷ tinh có khoảng một trăm triệu ôm.* Máy cần gấp mười nghìn lần thế, nếu không nó làm mất một phần điện áp (@sec:sen-divider).
- *Một ion cạnh tranh được cộng thêm vào.* Phần của nó là hệ số chọn lọc, và mẫu quyết định điều này có quan trọng không (@def:sen-selectivity-coefficient và @law:sen-other-ion).
- *Mặt sàn của một điện cực* được tìm trong một mẫu có ion cạnh tranh và không có ion cần đo (@sec:sen-if-not-there).
- *Một cảm biến đo dòng điện đếm những gì đi đến.* Một phần trăm vẫn là một phần trăm, và nó có mức 0. Nó dùng mất một ít mẫu, và lớp màng của nó già đi (@sec:sen-volts-or-amperes).

## Các công thức

| Công thức | Ý nghĩa | Ở đâu |
| ------------------------------- | ------------------------------------------ | ---------------- |
| $E = K + \frac{RT\ln 10}{zF}\log_{10} a$ | điện áp và hoạt độ | @law:sen-slope |
| $u(\text{pH}) = \frac{u}{S}\sqrt{1 + (1-t)^2 + t^2}$ | sai số của một pH tính từ hai dung dịch đệm | @eq:sen-width |
| $\delta a/a = zF\,\delta E/RT$ | sai số tương đối của một lượng chất | @der:sen-four-percent |
| $E_\text{read} = E\,R_\mathrm{m}/(R_\mathrm{m} + R_\mathrm{g})$ | một cái máy có điện trở đọc được gì | @eq:sen-divider |
| $a_i + K_{ij}\,a_j^{\,z_i/z_j}$ | điện cực cảm thấy gì khi có ion cạnh tranh | @law:sen-other-ion |

## Năm câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Một bầu thuỷ tinh so sánh những gì, và vì sao nó không cho biết số ion? (@sec:sen-two-faces)
2. Một cốc có pH 9. Bạn lấy hai dung dịch đệm nào, và vì sao? (@sec:sen-width-of-the-line)
3. Một cái máy trong ngăn kéo chỉ một phần mười điện áp của một que đo pH. Chín phần mười kia ở đâu? (@sec:sen-divider)
4. Trong loại dung dịch nào thì que đo pH đọc quá thấp, và vì sao lúc nào cũng quá thấp? (@sec:sen-wrong-guest)
5. Vì sao một cảm biến oxygen cần nước chuyển động, còn que đo pH thì không? (@sec:sen-eats)
