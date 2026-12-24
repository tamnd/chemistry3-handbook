---
title: Tóm tắt
source: content/E2-environmental-chemistry/01-where-it-goes/summary.md
source_hash: 568fda55
translator: agent:vi-2026-12
reviewed_by: ""
---

Giọt nước đã ở trong không khí bao lâu? Bạn cần biết ở đó có bao nhiêu và bao nhiêu đi qua. @fig:wdg-summary cho thấy bốn câu hỏi để hỏi về bất cứ chất nào, theo đúng thứ tự mà bạn hỏi.

::: figure fig:wdg-summary {fig=e2-01-summary-store-and-flow width=1}
Bốn câu hỏi cho một chất: hộp nào, trong hộp có bao nhiêu, bao nhiêu đi qua, và tiếp theo chất ấy đi đâu. Bên dưới là ba câu trả lời mà bạn tính được từ ba câu hỏi đầu. Hình vẽ.
:::

- *Một chiếc hộp* là một phần của thế giới mà trong đó bạn đếm gộp một chất. Hộp có lượng chứa, nguồn và lối thoát. Nó nói bao nhiêu, và không bao giờ nói ở chỗ nào (@def:wdg-box).
- *Tỉ lệ mol trong không khí* đếm phân tử. Một ppb là một phân tử trong một tỉ phân tử không khí khô. Với methane, 1 ppb là 2,75 Tg trong toàn bộ không khí (@sec:wdg-ppb-to-tonnes).
- *Lượng chứa tăng* khi nguồn lớn hơn lượng mất đi. Bản thân nguồn đang tăng hay giảm thì không quan trọng (@law:wdg-store).
- *Trạng thái dừng* là một sự cân bằng giữa vào và ra, có dòng đi xuyên qua. Mức thì đứng yên, còn chất thì không (@sec:wdg-tap-and-drain).
- *Thời gian lưu* là lượng chứa chia cho dòng. Trong không khí, thời gian này đi từ nửa ngày của muối biển đến 52 năm của CFC-11 (@sec:wdg-five-times).
- *Phần lớn các chất mất đi theo tỉ lệ.* Khi đó thời gian lưu không phụ thuộc vào việc có bao nhiêu, và hộp tự tìm được mức của mình (@sec:wdg-crossing).
- *Khi nguồn ngừng,* còn lại 37, 14 và 5 phần trăm sau một, hai và ba lần thời gian lưu (@sec:wdg-what-is-left).
- *Khi nguồn thôi tăng,* lượng chứa vẫn tăng cho đến khi lượng mất đi đuổi kịp (@sec:wdg-still-rising).
- *Trong một chuỗi,* chiếc hộp chậm nhất quyết định một sai lầm kéo dài bao lâu, dù hộp ấy đứng ở đâu (@sec:wdg-two-tubs).
- *Một bản cân đối* cho thấy cái gì lớn, và phải tìm ở đâu. Khi khớp, nó vẫn có thể sai (@sec:wdg-open-budget).

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------------ | ------------ | ------------------------------ |
| thay đổi của lượng chứa = nguồn $-$ lượng mất đi | @eq:wdg-store | luôn luôn, nếu bạn đếm đủ mọi nguồn và mọi lối thoát |
| $\tau = m/S$ | @eq:wdg-residence | lượng chứa đứng yên. Nếu không thì chia cho lượng mất đi, và nói rõ như vậy |
| lượng mất đi $= k\,m$ và $\tau = 1/k$ | @eq:wdg-loss, @eq:wdg-tau-k | mỗi phân tử có cùng cơ may đi ra, dù có bao nhiêu phân tử |
| $m = m_\infty + (m_0 - m_\infty)\,\mathrm{e}^{-t/\tau}$ | @eq:wdg-approach | một hộp, một nguồn không đổi, và mất đi theo tỉ lệ |

## Chỗ hay sai, và cách tránh

| Bạn đọc hay làm | Cái bẫy | Cách tránh |
| --- | --- | --- |
| "Lượng thải đã thôi tăng, vậy chất khí cũng thôi tăng." | lấy đường cong của nguồn làm đường cong của lượng chứa | hỏi xem nguồn có ở trên lượng mất đi không |
| "Nó ở lại chín năm, rồi hết." | lấy trung bình làm điểm kết thúc | ba lần thời gian lưu cho 95 phần trăm |
| "Không khí lại sạch rồi." | lấy một chiếc hộp làm cả thế giới | hỏi xem chất ấy đã đi đâu |
| lượng chứa chia cho nguồn, với một chất khí đang tăng | lượng chứa chưa đuổi kịp | chia cho lượng mất đi |
| "Sổ khớp, vậy sổ đúng." | hai sai lầm có thể bù nhau | đo từng dòng một |
| ppm của một chất khí và ppm của đất | tỉ lệ số phân tử và tỉ lệ khối lượng | với đất thì viết mg/kg |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $m$ | lượng chứa của một hộp, g hoặc Tg | @def:wdg-box |
| $S$ | nguồn, khối lượng trong một thời gian, Tg mỗi năm | @def:wdg-residence-time |
| $\tau$ | thời gian lưu, ngày hoặc năm | @def:wdg-residence-time |
| $k$ | tỉ lệ đi ra trong một đơn vị thời gian, 1/ngày hoặc 1/năm | @eq:wdg-loss |
| $m_0$, $m_\infty$ | lượng chứa lúc đầu, và sau một thời gian dài | @eq:wdg-approach |
| $x$ | tỉ lệ mol trong không khí, bằng ppm, ppb hoặc ppt | @def:wdg-mixing-ratio |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời. Mục cần xem lại ghi trong ngoặc.

1. Tất cả nước trong không khí sâu 24 mm. Từ đó làm sao ra được chín ngày? (@sec:wdg-residence-time)
2. Làm thế nào để tìm khối lượng của một ppb của một chất khí? (@sec:wdg-ppb-to-tonnes)
3. Vì sao một chiếc hộp tự tìm được mức của mình mà không ai lái? (@sec:wdg-crossing)
4. Một nguồn thôi tăng. Lượng chứa thế nào, và vì sao? (@sec:wdg-still-rising)
5. Chiếc hộp nào quyết định thuỷ ngân ở lại với chúng ta bao lâu? (@sec:wdg-two-tubs)
6. Hai tổng của các nguồn methane lệch nhau 94 Tg. Chỗ lệch nằm ở dòng nào, và vì sao ở đó? (@sec:wdg-open-budget)
