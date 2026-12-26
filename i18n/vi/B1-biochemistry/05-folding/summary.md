---
title: Tóm tắt
source: content/B1-biochemistry/05-folding/summary.md
source_hash: dca500c5
translator: agent:vi-2026-12
reviewed_by: ""
---

Protein là một hình mà một chuỗi luôn cử động cứ trở về. Các chữ cái và nước chọn ra hình ấy. Cán cân giữ nó thì nhỏ, nên một ít nhiệt, một ít acid hay một chữ cái xấu cũng có thể mở nó ra (@fig:fld-summary).

::: figure fig:fld-summary {fig=b1-05-summary-folding width=1}
Cả chương trên một tấm thẻ: các chữ cái chọn một hình, hai tổng lớn để lại một phần còn lại nhỏ, cuộc tìm kiếm đi xuống dốc, và nhiệt mở chuỗi ra trong một khoảng hẹp.
:::

- *Thứ bị mất.* Protein bị biến tính giữ lại chuỗi và các chữ cái, và mất hình dạng (@def:fld-native-state, @def:fld-denaturation).
- *Hai màn.* Trước hết chuỗi mở ra. Rồi các chuỗi mở có thể dính vào nhau. Màn thứ nhất có thể quay lại, còn màn thứ hai làm lòng trắng chắc lại (@sec:fld-stick).
- *Nhiệt, acid, muối.* Nhiệt có lợi cho chuỗi mở. Acid đổi các điện tích. Chỉ riêng muối thì mở được ít (@sec:fld-three-ways).
- *Chuỗi tự biết.* Trong một cái cốc, ribonuclease tìm lại được hình của mình, và cùng với nó là bộ cầu nối đúng trong 105 bộ (@sec:fld-anfinsen, @law:fld-sequence-decides).
- *Hai tổng lớn.* Bề mặt như dầu được giấu đi ủng hộ hình cuộn gấp, sự tự do mà chuỗi bị mất thì chống lại. Phần còn lại khoảng 40 kJ/mol (@sec:fld-two-sums).
- *Bên trong như dầu.* Ở giữa ubiquitin, 15 trong 17 mạch bên như dầu (@ex:fld-core).
- *Lúc nào cũng có chuỗi mở.* Ở −30 kJ/mol và 25 °C, cứ một triệu chuỗi thì lúc nào cũng có năm hay sáu chuỗi đang mở, và không phải lúc nào cũng là những chuỗi ấy, như @eq:fld-unfolded-share cho biết.
- *Nóng chảy.* Ở $T_\mathrm{m}$, một nửa số chuỗi đang mở. $\Delta H$ lớn làm đường cong dốc, như @eq:fld-stability cho biết.
- *Không phải mọi hình.* Thử hết thì mất $10^{27}$ năm. Chuỗi giữ lại một thời gian những gì đã tốt, và đi xuống dốc theo nhiều lối (@sec:fld-levinthal).
- *Những kẻ giúp việc* giữ các chuỗi khác ở xa. Chúng không chọn hình (@sec:fld-helpers).
- *Các hình đoán trước* đi kèm một mức nghi ngờ cho từng gốc. Hãy đọc chỗ nghi ngờ trước (@sec:fld-doubt).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi nào |
| ------------------------ | ------------ | ------------------------------ |
| $f = 1/(1 + e^{-\Delta G/RT})$ | @eq:fld-unfolded-share | protein có hai trạng thái và không có gì ở giữa; $\Delta G$ là của sự cuộn gấp |
| $\Delta G = \Delta H\,(1 - T/T_\mathrm{m})$ | @eq:fld-stability | trong khoảng chừng mười độ quanh $T_\mathrm{m}$ |
| số cách ghép cặp $2n$ cysteine $= (2n-1)(2n-3)\cdots 1$ | @ex:fld-pairs | cysteine nào cũng có liên kết, và cặp nào cũng có khả năng như nhau |
| độ dốc ở $T_\mathrm{m}$ $= \Delta H_\mathrm{u}/(4RT_\mathrm{m}^2)$ | @exr:fld-slope-at-middle | hai trạng thái |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta G$ | năng lượng Gibbs của sự cuộn gấp, kJ/mol; âm với một protein bền | @sec:fld-share |
| $\Delta H$ | enthalpy của sự cuộn gấp, kJ/mol; âm ở gần $T_\mathrm{m}$ | @eq:fld-stability |
| $\Delta H_\mathrm{u}$ | lượng nhiệt mà sự mở ra thu vào, $-\Delta H$ | @exr:fld-slope-at-middle |
| $f$ | phần số chuỗi đang mở, từ 0 đến 1 | @eq:fld-unfolded-share |
| $T_\mathrm{m}$ | nhiệt độ nóng chảy của một protein, K | @sec:fld-melting |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Khi bị biến tính, protein giữ lại gì? (@sec:the-egg-turns-white)
2. Nhóm của Anfinsen làm ra ribonuclease xáo trộn bằng cách nào, và nó cần gì để trở lại tự nhiên? (@sec:the-chain-knows)
3. Hãy kể tên hai tổng lớn của cán cân và cho biết phần còn lại lớn bao nhiêu. (@sec:a-small-balance)
4. Ở nhiệt độ nóng chảy, $\Delta G$ của sự cuộn gấp bằng bao nhiêu? (@sec:a-small-balance)
5. Vì sao một chuỗi không cần đến cả tuổi của vũ trụ để cuộn gấp? (@sec:not-all-shapes)
6. Một chương trình đoán trước một hình, trong đó một vòng có điểm 35. Bạn viết gì về cái vòng ấy? (@sec:shapes-from-letters)
