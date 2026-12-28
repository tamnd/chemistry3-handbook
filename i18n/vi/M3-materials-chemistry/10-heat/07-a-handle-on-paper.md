---
title: Tay cầm trên giấy
source: content/M3-materials-chemistry/10-heat/07-a-handle-on-paper.md
source_hash: dd07622a
translator: agent:vi-2026-12
reviewed_by: ""
---
**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì, một cái thước và một máy tính có phím căn. Chúng tôi nghĩ nó mất 40 phút. Không đun nóng thứ gì cả.

::: lab lab:xpn-handle-on-paper (Tay cầm trên giấy) {kind=data data=M3/heat-in-solids materials=none}

**Câu hỏi.** Một cái chảo, một ấm trà và một cánh cửa lò, mỗi thứ cần một tay cầm. Một chất rắn có làm được cả ba việc không? Tôi dự đoán ______.

Bạn cần một bản in của @fig:xpn-lab-sheet. Các công việc là tự nghĩ ra. Giới hạn cho cả ba là 43 °C ở chỗ bắt đầu có bàn tay (@sec:xpn-handle). Không khí có 20 °C, và $h$ là 10 W/(m² K).

| | Chảo | Ấm trà | Cửa lò |
| --- | --- | --- | --- |
| Gốc của tay cầm | 180 °C | 90 °C | 90 °C |
| Tiết diện | 20 × 4 mm | 10 × 10 mm | 30 × 10 mm |
| Bàn tay bắt đầu ở | 110 mm | 20 mm | 60 mm |
| Còn phải chịu được | một lần rơi, và 200 °C | nước sôi | lực kéo của 20 kg, và nhiều năm dầu mỡ, xà phòng |

| Chất rắn | $\lambda_\mathrm{th}$, W/(m K) | Ghi chú của chúng tôi cho dòng cuối |
| --- | ---: | --- |
| nhôm | 237 | chịu được tất cả |
| thép carbon | 46 | chịu được nóng và lực kéo, gỉ trong nước |
| thép không gỉ | 16 | chịu được tất cả |
| thuỷ tinh borosilicate | 1,2 | chịu được nóng và nước, vỡ khi rơi |
| gỗ | 0,16 | nâu đi ở 200 °C, hút nước và xà phòng |

1. Tính $A/u$ cho từng tay cầm. $A$ là tiết diện và $u$ là chu vi của nó.
2. Tính $\ell$ cho từng chất rắn ở tay cầm của chảo, theo @eq:xpn-decay.
3. Vẽ nhiệt độ của ba chất trong số đó lên tờ giấy. Lấy $T = 20 + 160\,\mathrm{e}^{-x/\ell}$ và tính nó ở 0, 50, 100 và 150 mm. Đường 43 °C đã có sẵn ở đó.
4. Những chất rắn nào nằm dưới đường ấy ở chỗ bắt đầu có bàn tay? Trong số đó, chất nào cũng chịu được dòng cuối?
5. Làm như vậy với ấm trà và cánh cửa, chỉ bằng con số. Khi ấy thừa số đứng trước là 70 chứ không phải 160.
6. Có một công việc mà không chất rắn nào trong danh sách qua được. Nếu chất rắn là thép không gỉ, bạn sẽ đổi điều gì?
7. Viết bốn dòng của @sec:xpn-four-lines cho một trong ba tay cầm: chức năng, điều kiện, mục đích, và những gì được tự chọn. Hãy cho một con số vào điều kiện.
:::

::: figure fig:xpn-lab-sheet {fig=m3-10-lab-handle-on-paper width=1}
Tờ giấy cho cái chảo. Đường cong của đồng đã được vẽ, còn các đường của bạn thì chưa có.
:::

## So sánh {#sec:xpn-sheet-compare}

*Tỉ số $A/u$.* Nó là 1,67 mm cho chảo, 2,5 mm cho ấm trà và 3,75 mm cho cửa lò.

*Nhiệt độ ở chỗ bắt đầu có bàn tay, bằng °C.*

| Chất rắn | Chảo | Ấm trà | Cửa lò |
| --- | ---: | ---: | ---: |
| nhôm | 112 | 84 | 77 |
| thép carbon | 66 | 78 | 64 |
| thép không gỉ | 39 | 71 | 52 |
| thuỷ tinh borosilicate | 20 | 42 | 24 |
| gỗ | 20 | 23 | 20 |

*Cái chảo.* Thép không gỉ, thuỷ tinh và gỗ ở dưới 43 °C. Thuỷ tinh vỡ khi rơi, và gỗ nâu đi ở gốc. Còn lại thép không gỉ.

*Ấm trà.* Quãng đường ngắn, nên thép quá nóng. Thuỷ tinh qua được, chỉ hơn một kelvin, còn gỗ qua dễ dàng. Nhiều ấm trà có quai bằng mây hay gỗ, hoặc có một vòng bấc giữa thân ấm và chỗ nắm.

*Cánh cửa.* Thép không gỉ có 52 °C, còn thuỷ tinh và gỗ hỏng ở dòng cuối. Vậy không chất nào qua được. Nhưng chất rắn không phải là thứ duy nhất được tự chọn. Hãy để bàn tay bắt đầu ở 90 mm thay vì 60 mm, và thép không gỉ có 42 °C. Thế là xong việc. Một thanh mỏng hơn cũng có ích, miễn là nó chịu được lực kéo.

Một chất rắn đã không làm được cả ba việc. Và ở việc thứ ba, đổi *hình dạng* đã làm được điều mà không cách đổi chất rắn nào làm nổi.

## Bài này bỏ qua điều gì {#sec:xpn-sheet-out}

*Thanh có chỗ kết thúc.* Công thức ngắn là cho một thanh không có đầu cuối. Trong tay cầm thật, nhiệt không chạy tiếp được, nên phần cuối ấm hơn vài kelvin. Với thép không gỉ ở cái chảo, công thức dài hơn @eq:xpn-handle cho 43 °C chứ không phải 39.

*Bàn tay.* Bàn tay cũng lấy nhiệt đi, và giỏi hơn không khí nhiều. Còn cảm giác tay cầm nóng đến đâu thì tuỳ vào việc nó đưa nhiệt sang da nhanh thế nào (@sec:cdc-touch). Giới hạn cho một sản phẩm thật nằm trong một tiêu chuẩn mà chúng tôi chưa đọc.

*Không khí.* Con số $h$ là tự chọn. Trên ngọn lửa, khí nóng chạy dọc theo tay cầm, và khi ấy tay cầm có thể nóng hơn nhiều. Vì vậy đừng bao giờ tin một cái tay cầm chỉ vì một trang giấy nói rằng nó mát.
