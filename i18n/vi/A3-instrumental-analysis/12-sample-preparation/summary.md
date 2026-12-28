---
title: Tóm tắt
source: content/A3-instrumental-analysis/12-sample-preparation/summary.md
source_hash: 3de1c590
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu không có con đường ấy thì con số sẽ là bao nhiêu? Một mẫu đi qua nhiều bàn tay trước khi một cái máy thấy nó. Ở mỗi bước, có thể có thứ mất đi, có thể có thứ lọt vào, hoặc phần lấy ra có thể không giống toàn bộ (@fig:pre-summary).

::: figure fig:pre-summary {fig=a3-12-summary-the-way width=1}
Các bước của con đường, mỗi bước có thể làm hỏng điều gì, và nhân chứng nào tìm ra điều ấy.
:::

- *Sai số cộng lại theo bình phương,* nên sai số lớn nhất quyết định. Một máy đo hoàn hảo chỉ đưa được 5,41 phần trăm xuống 5,39 (@ex:pre-which-step).
- *Đo lặp lại chỉ cho thấy những bước nằm sau chỗ bắt đầu lặp lại* (@sec:pre-how-to-know).
- *Cái thìa bắt các hạt,* và sai số của nó giảm theo một chia cho căn bậc hai của số hạt (@law:pre-grains). Nghiền trước, rồi mới lấy thìa.
- *Lấy phần nhỏ hơn là chịu sai số lớn hơn,* chừng nào mẫu còn là bột. Dung dịch thì không có hạt (@ex:pre-smaller-portion).
- *Tỉ số phân bố* tính gộp mọi dạng của một chất. Với một acid yếu, pH mở và đóng cánh cửa giữa hai chất lỏng (@sec:pre-door).
- *Vài phần nhỏ thắng một phần lớn,* nhưng có một mặt sàn (@law:pre-left-behind, @sec:pre-floor).
- *Tráng cũng là phép tính ấy.* Điều quan trọng là bạn đổ đi mấy lần (@sec:pre-rinse).
- *Một cột ngắn* giữ một chất lại rồi thả nó ra trong một thể tích nhỏ. Mọi thứ khác mà cột giữ cũng đặc lên (@sec:pre-litre).
- *Các độ thu hồi nhân với nhau,* và cả chuỗi kém hơn mắt xích kém nhất của nó (@sec:pre-chain).
- *Mẫu trắng đi hết con đường,* và vài mẫu trắng nhập vào ở các bước khác nhau sẽ tìm ra cánh cửa (@sec:pre-blank-goes-along).
- *Một mẫu trắng ổn định thì trừ đi được,* còn độ phân tán của mẫu trắng thì không (@sec:pre-blank-goes-along).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $D = K/(1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}})$ | @eq:pre-d-ph | X là một acid yếu, và chỉ dạng không mang điện đi qua |
| phần còn lại $= \left( \frac{V_1}{V_1 + D V_2/n} \right)^n$ | @eq:pre-left-behind | $D$ lần nào cũng như nhau, và mọi thứ được trộn kĩ |
| mặt sàn $= e^{-D V_2/V_1}$ | @eq:pre-floor | như trên, với vô số phần |
| $c_\mathrm{end} = R\,c_\mathrm{sample} V_\mathrm{sample}/V_\mathrm{end}$ | @eq:pre-enrich | cột chưa đầy |
| $R = R_1 R_2 R_3$ | @eq:pre-chain | mỗi độ thu hồi được đo cho đúng bước của nó |

## Điều gì sai, và cách gỡ

| Bạn đọc hoặc làm | Cái bẫy | Cách gỡ |
| --- | --- | --- |
| "Máy của chúng tôi đúng đến nửa phần trăm." | đo lặp lại bắt đầu từ lọ nhỏ | bắt đầu từ cái bao |
| "Nó chỉ cần 5 mg." | quá ít hạt | hoà tan nhiều, rồi lấy ít |
| "Chúng tôi đã tráng bằng cả một lít." | tráng một lần là một hệ số | ba lần với ít nước |
| "Mẫu trắng bằng 0." | nó không đi hết con đường | gửi một cái chai rỗng đi cùng |
| "Chúng tôi đã trừ mẫu trắng." | độ phân tán của nó vẫn còn | tìm cánh cửa rồi đóng lại |
| "Hai phòng thí nghiệm khớp nhau." | cả hai có thể mất cùng một phần | thêm một lượng đã biết từ đầu |
| "Chúng tôi làm nó đặc lên 500 lần." | những chất đi cùng cũng đặc lên | rửa, và một mẫu trắng cùng thể tích |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $D$ | tỉ số phân bố, một con số | @eq:pre-ratio |
| $V_1$ | thể tích của chất lỏng cho chất đi, chẳng hạn tính bằng mL | @eq:pre-left-behind |
| $V_2$ | thể tích của chất lỏng thứ hai, tất cả các phần cộng lại | @eq:pre-left-behind |
| $n$ | số phần | @eq:pre-left-behind |
| $x$ | trong chương này: $D V_2/V_1$, một con số | @eq:pre-floor |
| $R$ | độ thu hồi, một số giữa 0 và 1 | @eq:pre-chain |

## Sáu câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Mười lần đọc một lọ có độ phân tán nửa phần trăm. Bạn vẫn chưa biết điều gì? (@sec:pre-how-to-know)
2. Vì sao bột mịn hơn thì chỉ cần lấy ít hơn? (@sec:pre-mill)
3. Làm sao đưa một acid yếu từ nước sang một chất lỏng thứ hai, rồi đưa về? (@sec:pre-door)
4. Mặt sàn là gì? (@sec:pre-floor)
5. Một lít thành hai mililít. Còn thứ gì khác đã đặc lên? (@sec:pre-litre)
6. Mẫu trắng cho thấy có sắt. Bạn tìm cánh cửa thế nào? (@sec:pre-blank-goes-along)
