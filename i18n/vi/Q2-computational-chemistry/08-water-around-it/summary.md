---
title: Tóm tắt
source: content/Q2-computational-chemistry/08-water-around-it/summary.md
source_hash: "adfbf363"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có thể đặt nước quanh một phân tử theo ba cách: như một môi trường trơn, như vài phân tử đặt từng cái một, hoặc như một cái hộp đầy (@fig:sur-three-waters-one-page).

::: figure fig:sur-three-waters-one-page {fig=q2-08-summary-three-ways width=1}
Cả chương trên một trang: ba loại nước, mỗi loại biết gì, và phải chờ đợi sai số nào.
:::

- *Một bên tham gia chứ không phải cái nền.* Năng lượng của một ion chloride trong nước thấp hơn trong pha khí 340 đến 373 kJ/mol.
- *Quả cầu Born.* Phần lợi đi theo bình phương của điện tích, theo nghịch đảo của bán kính, và theo $1 - 1/\varepsilon_\mathrm{r}$ (@der:sur-born). Ở $\varepsilon_\mathrm{r} = 2$ đã có một nửa của nó (@law:sur-half).
- *Ở sát bên.* Một nửa phần lợi đến từ lớp chạm vào ion (@ex:sur-where). Ở đó chất lỏng không trơn.
- *Lỗ hổng.* Chương trình đặt phân tử vào một lỗ hổng gồm những quả cầu chồng lên nhau, và môi trường đáp lại bằng các điện tích trên thành (@def:sur-continuum). Đám mây lại đáp lại.
- *Hai phần.* Phần điện được tính ra. Phần lớp đầu, cho lỗ hổng và lực hút tầm ngắn, thì được khớp (@law:sur-two-parts).
- *Hai bên như nhau.* Từ 1 bar đến 1 mol/L là 7,96 kJ/mol (@eq:sur-bar). Hãy ghi trạng thái chuẩn bên cạnh mỗi con số.
- *Từng phân tử một.* Vài phân tử nước thật đem liên kết hydrogen trở lại. Hãy nói bao nhiêu phân tử trước khi tính (@pit:sur-one-more).
- *Phản ứng chậm.* Điện tích trải ra được lợi ít hơn điện tích ở một chỗ. Vì vậy nước hạ điểm xuất phát nhiều hơn hạ ngọn đèo (@ex:sur-half-balls).
- *Hình dạng.* Hình dạng trong nước thì tìm trong nước (@law:sur-shape-too).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $\Delta G = -\dfrac{N_\mathrm{A} q^2}{8\pi\varepsilon_0 r}\left(1 - \dfrac{1}{\varepsilon_\mathrm{r}}\right)$ | @eq:sur-born | ion là một quả cầu và chất lỏng trơn cho đến sát thành của nó; bán kính là do chọn |
| $c(\text{nước})/c(\text{khí}) = \mathrm{e}^{-\Delta G_\mathrm{hyd}/RT}$ | @eq:sur-hydration | dung dịch loãng, và 1 mol/L ở cả hai bên |
| $\Delta G(\text{từ 1 bar}) = \Delta G_\mathrm{hyd} + \qty{7.96}{kJ/mol}$ | @eq:sur-bar | khí lí tưởng ở 25 °C |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $\varepsilon_\mathrm{r}$ | hằng số điện môi tương đối của chất lỏng, không có đơn vị | @sec:sur-charge |
| $r$ | bán kính của quả cầu hoặc của lỗ hổng, pm | @der:sur-born |
| $q$ | điện tích của ion, C | @der:sur-born |
| $\Delta G_\mathrm{hyd}$ | năng lượng Gibbs hydrat hoá, từ 1 mol/L đến 1 mol/L, kJ/mol | @def:sur-hydration |
| $n$ | số phân tử nước được đặt từng cái một | @ex:sur-cycle |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Vì sao một chất lỏng có hằng số điện môi 2 đã cho một nửa phần lợi? (@sec:sur-half)
2. Con số nào trong công thức của quả cầu không ai đo được? (@sec:sur-radius)
3. Một chương trình in ra hai phần cho một phân tử trong nước. Phần nào được khớp? (@sec:sur-first-layer)
4. Một giá trị tính ra và một giá trị đo khác nhau 8 kJ/mol. Bạn kiểm tra điều gì trước tiên? (@sec:sur-hydration)
5. Vì sao bốn phân tử nước đặt riêng có thể tệ hơn ba? (@sec:sur-more)
6. Nước làm chậm sự trao đổi chloride. Điểm xuất phát hay ngọn đèo chìm xuống nhiều hơn, và vì sao? (@sec:sur-half-balls)
