---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/summary.md
source_hash: c3bc32e7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:fcp-summary-map và che các chữ trên mũi tên. Mũi tên nào cần một bức tường? Mũi tên nào cần một tổng?

::: figure fig:fcp-summary-map {fig=p5-08-summary-map width=1}
Từ các hạt nhân chậm đến một dãy dải, và từ dãy ấy đến một liên kết và đến một ngọn đồi.
:::

- *Thẳng đứng lên.* Electron nhảy, còn các hạt nhân giữ nguyên chỗ và giữ nguyên vận tốc. Mũi tên đi thẳng đứng lên và đáp xuống bức tường của thung lũng mới (@mod:fcp-straight-up).
- *Các trọng số.* Diện tích của một dải tỉ lệ với bình phương phần xen phủ của hai đám mây của liên kết (@law:fcp-overlap).
- *Tổng.* Các trọng số của một dãy cộng lại bằng một. Khi thung lũng dời chỗ, độ mạnh được chia ra theo cách khác chứ không thay đổi (@eq:fcp-sum).
- *Số trung bình.* Với hai lò xo như nhau, một con số là đủ, số bậc trung bình. Nó là bình phương của độ dời, đo bằng hai lần bề rộng của đám mây (@eq:fcp-mean).
- *Việc của electron.* Một dải mạnh nói rằng electron làm ít cho liên kết. Một dãy dài nói rằng nó làm nhiều (@fig:fcp-bonding-or-not).
- *Hai dãy.* Các dải xuất phát cao hơn một bậc đến từ các phân tử nóng. Hai dải có cùng chỗ đến cho bậc đầu tiên của thung lũng dưới (@ex:fcp-hot-row).
- *Chỗ chấm dứt.* Các bậc ngắn dần đến hết, và diện tích dưới chúng là một năng lượng. Hãy trừ phần mà nguyên tử bị kích thích giữ lại, và bạn có liên kết (@law:fcp-end-of-the-ladder).
- *Ngọn đồi.* Trong chất lỏng, chiếc lược nhoè đi. Diện tích, vị trí và bề rộng còn lại, và bề rộng vẫn nói lên độ dời (@eq:fcp-wall).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------------- | ------------ | ------------------------------ |
| $\mu_{v'v''} \approx \mu\,\langle v'\vert v''\rangle$ | @eq:fcp-split | độ mạnh của bước nhảy ít thay đổi trên một đám mây |
| $\sum_{v'} \lvert\langle v'\vert v''\rangle\rvert^2 = 1$ | @eq:fcp-sum | luôn luôn, kể cả các trạng thái cao hơn chỗ chấm dứt |
| $\bar v = (\Delta R/2\sigma)^2$ | @eq:fcp-mean | hai lò xo như nhau |
| $P_v = \mathrm{e}^{-\bar v}\,\bar v^{\,v}/v!$ | @eq:fcp-poisson | hai lò xo như nhau, các phân tử lạnh |
| $\sigma_{\tilde\nu} = g\,\sigma$ | @eq:fcp-wall | bức tường thẳng trên bề rộng của đám mây |

Hai con số đáng thuộc lòng. Một sóng của ánh sáng lục cần khoảng 2 femtô giây. Một lượt đung đưa của một liên kết cần ít nhất 8, và với các nguyên tử nặng thì hơn 100.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Mũi tên đi từ đáy đến đáy." | Nó đi thẳng đứng lên (@sec:fcp-floor-to-floor). |
| "Phân tử chờ cho đến khi liên kết đúng độ dài." | Lượt đung đưa đến sau bước nhảy (@sec:fcp-no-waiting). |
| "Mỗi dải là một electron khác." | Một electron làm ra cả dãy (@sec:fcp-one-electron). |
| "Đỉnh của ngọn đồi là độ dài của mũi tên." | Nó ở gần đó, và đó là một ước đoán (@pit:fcp-arrow-is-a-guess). |
| "Chỗ chấm dứt của dãy là năng lượng liên kết." | Một nguyên tử có thể giữ lại một phần (@sec:fcp-two-atoms). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $v'$, $v''$ | số bậc dao động ở trạng thái trên và ở trạng thái dưới | @sec:fcp-lands |
| $\chi_v(R)$ | hàm của liên kết; bình phương của nó là đám mây | @sec:fcp-two-clouds |
| $\langle v'\vert v''\rangle$ | phần xen phủ của hai hàm như thế | @eq:fcp-split |
| $\Delta R$, $\sigma$ | độ dời của thung lũng, bề rộng của đám mây thấp nhất, pm | @eq:fcp-mean |
| $\bar v$ | số bậc trung bình; nhiều cuốn sách viết $S$ | @eq:fcp-mean |
| $P_v$ | trọng số của dải đến $v$ | @eq:fcp-poisson |
| $D_0$ | năng lượng liên kết tính từ mức thấp nhất, cm⁻¹ | @ex:fcp-bond-of-iodine |
| $g$ | độ dốc của bức tường, cm⁻¹/pm | @eq:fcp-wall |

## Năm câu hỏi cho ngày mai

1. Vì sao mũi tên đi thẳng đứng lên?
2. Một dãy có năm dải mạnh gần như nhau. Điều gì đã xảy ra với liên kết?
3. Một phổ cho biết các bậc của hai thung lũng. Bằng cách nào?
4. Làm sao tìm được năng lượng của một liên kết mà không cắt đứt liên kết nào?
5. Vì sao một dung dịch không có chiếc lược, và ngọn đồi vẫn còn giữ gì?
