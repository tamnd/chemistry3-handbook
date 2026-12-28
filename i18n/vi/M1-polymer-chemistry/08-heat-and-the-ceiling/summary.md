---
title: Tóm tắt
source: content/M1-polymer-chemistry/08-heat-and-the-ceiling/summary.md
source_hash: 95f8d9e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với hai xe rác, và với một chiếc khoá kéo đóng lại khi lạnh và mở ra khi nóng. Nhiệt độ nằm giữa hai bên là cái trần, và bây giờ bạn tính được nó từ hai con số.

::: figure fig:cei-summary {fig=m1-08-summary-two-signs width=1}
Con đường của chương này. Nhiệt đến từ các liên kết và có hỏi đến các nhóm. Sự tự do thì gần như nhau ở mọi chất. Hai thứ cùng nhau cho ra cái trần, và một đầu đang sống quyết định có điều gì xảy ra hay không.
:::

- *Nhiệt.* Một liên kết pi trở thành một liên kết sigma. Ước đoán là 83 kJ cho một mol đơn vị (@ex:cei-heat-from-bonds). Số đo là 70 với styrene và 54 với methyl methacrylate.
- *Sự tự do.* Sự lớn lên lấy đi của monomer khoảng 100 đến 120 J/(mol K), dù nó trông thế nào. Con số này là của chất lỏng nguyên chất, và một dung dịch loãng thì tốn hơn.
- *Thế cân bằng.* Ở nhiệt độ nào cũng còn lại một ít monomer bên cạnh các mạch đang sống (@der:cei-balance). Khi ấm lên thì còn lại nhiều hơn.
- *Cái trần.* Ở chỗ hai bên bằng nhau, các mạch dài ngừng lớn lên (@def:cei-ceiling-temperature). Chỗ ấy phụ thuộc vào nồng độ (@law:cei-dainton-ivin).
- *Sự chen chúc.* Hai nhóm trên một nguyên tử carbon của liên kết đôi thì trong mạch đè lên nhau. Chúng làm tốn nhiệt, và trần hạ xuống (@law:cei-crowd).
- *Đầu mạch.* Trên trần, một mạch chỉ mở ra từ một đầu đang sống (@law:cei-needs-an-active-end). Một thấu kính ở trên trần của nó có thể vẫn là thấu kính nhiều năm.
- *Mở khoá hay đứt.* Một mạch không có nguyên tử hydrogen ở mỗi nguyên tử carbon thứ hai thì trả lại monomer của nó. Một mạch đầy nguyên tử hydrogen thì đứt thành mảnh.
- *Bài thực hành.* Với một entropy cho tất cả, bốn trong năm cái trần ra đúng trong vòng 60 độ (@lab:cei-line-for-styrene). Thứ tự thì đúng, còn các con số chưa đủ tốt để lựa chọn trong một nhà máy.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\Delta H \approx E(\ce{C=C}) - 2E(\ce{C-C})$ | @eq:cei-heat-from-bonds | chất khí, và trong mạch không chen chúc |
| $\Delta S_{[\mathrm{M}]} = \Delta S + R\ln([\mathrm{M}]/c_\mathrm{pure})$ | @eq:cei-entropy-and-room | các monomer không để ý đến nhau |
| $[\mathrm{M}]_\mathrm{eq} = k_\mathrm{dp}/k_\mathrm{p}$ | @eq:cei-balance | các đầu đang sống, mạch dài |
| $\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure}) = \Delta H/(RT) - \Delta S/R$ | @eq:cei-monomer-left | $\Delta H$ và $\Delta S$ không đổi theo nhiệt độ |
| $T_\mathrm{c} = \Delta H/(\Delta S + R\ln([\mathrm{M}]/c_\mathrm{pure}))$ | @eq:cei-ceiling | như trên, và nồng độ được nói rõ |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta H$ | nhiệt của sự lớn lên cho một mol đơn vị, kJ/mol; âm khi nhiệt đi ra | @sec:one-pi-for-one-sigma |
| $\Delta S$ | entropy của sự lớn lên từ chất lỏng nguyên chất, J/(mol K) | @sec:freedom-lost |
| $\Delta S_{[\mathrm{M}]}$ | cũng đại lượng ấy ở nồng độ $[\mathrm{M}]$ | @sec:freedom-lost |
| $c_\mathrm{pure}$ | nồng độ của monomer lỏng nguyên chất, mol/L | @sec:freedom-lost |
| $k_\mathrm{p}$, $k_\mathrm{dp}$ | hằng số tốc độ của sự lớn lên và của quá trình ngược lại; L/(mol s) và 1/s | @sec:the-ceiling |
| $[\mathrm{M}]_\mathrm{eq}$ | monomer cân bằng với các mạch đang sống, mol/L | @sec:the-ceiling |
| $T_\mathrm{c}$ | nhiệt độ trần, K; luôn kèm nồng độ của nó | @sec:the-ceiling |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra thì đi đến mục ghi trong ngoặc.

1. Nhiệt của sự lớn lên từ đâu ra? (@sec:one-pi-for-one-sigma)
2. Vì sao gần như monomer nào cũng mất cùng một lượng entropy? (@sec:freedom-lost)
3. Vì sao trần hạ xuống khi bạn thêm dung môi? (@sec:the-ceiling)
4. Một nhóm methyl thứ hai trên cùng nguyên tử carbon làm gì, và làm điều đó ở đâu? (@sec:crowded-monomers)
5. Ngoài nhiệt, một mạch cần gì để mở ra như khoá kéo? (@sec:zip-or-tear)
6. Với một entropy cho mọi monomer, bạn đoán trước được điều gì, và không đoán được điều gì? (@sec:one-entropy-for-all)
