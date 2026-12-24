---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/12-approximation/summary.md
source_hash: b0a5e964
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi nào thì polonium hết? Đường thẳng nói "sau 200 ngày", mà khi ấy vẫn còn 37 phần trăm. Đường thẳng là một công cụ tốt mà ai đó đã mang ra khỏi phạm vi của nó. @fig:apx-chapter-map có bốn ý của chương, và với mỗi ý là câu hỏi giúp tìm ra phạm vi.

::: figure fig:apx-chapter-map {fig=f1-12-chapter-map width=1}
Bốn cách làm một phép tính ngắn hơn hoặc an toàn hơn, sai số của mỗi cách thay đổi ra sao, và phải hỏi gì trước khi tin nó.
:::

- *Tiếp tuyến.* Ở gần một điểm, đường cong gần như là tiếp tuyến của nó. Một độ cao, một độ dốc và một bước cho mọi giá trị ở gần đó (@def:apx-linear).
- *Độ lệch.* Nó lớn lên như bình phương của bước. Xa điểm ấy gấp đôi thì sai gấp bốn.
- *Thêm một số hạng.* Cho đường thay thế cùng độ cong với đường cong, và độ lệch lớn lên như lập phương. Với bước nhỏ, số hạng đầu tiên mà bạn bỏ đi cho biết độ lớn của sai số.
- *Giữa hai tổng.* Khi dấu của các số hạng đổi luân phiên và các số hạng nhỏ dần, giá trị đúng nằm giữa một tổng và tổng kế tiếp.
- *Lò xo.* Ở đáy thung lũng, độ dốc bằng không, nên số hạng đầu tiên đáng kể là một bình phương. Vì thế gần như liên kết nào cũng là lò xo khi dãn ít, và cũng vì thế nó thôi không còn là lò xo.
- *Bỏ rồi kiểm tra.* Một số hạng chỉ nhỏ khi đứng cạnh một số hạng khác của cùng một tổng. Bỏ nó đi, giải, rồi dùng đáp số để tính số hạng đã bỏ.
- *Đặt trở lại.* Khi phép kiểm tra không qua, hãy đặt đáp số vào phương trình đầy đủ rồi giải lại. Mỗi vòng làm sai số nhỏ đi theo một thừa số mà bạn tính được. Khi thừa số này gần bằng một, hãy dùng công thức nghiệm của phương trình bậc hai.
- *Chữ số bị mất.* Hiệu của hai số gần bằng nhau có ít chữ số tốt. Một dạng khác của cùng công thức, hoặc một chuỗi, cứu được chúng.
- *Đủ là đủ.* Sai số lớn nhất quyết định bạn được viết bao nhiêu chữ số. Hãy tìm nó trước.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó sai bao nhiêu |
| ------------------------ | ------------ | ------------------------------ |
| $f(x_0 + \Delta x) \approx f(x_0) + f'\,\Delta x$ | @eq:apx-tangent | nửa độ cong nhân $(\Delta x)^2$, với bước nhỏ |
| $\mathrm{e}^{-kt} \approx 1 - kt$ | @eq:apx-gap | quá thấp, một lượng nhỏ hơn $(kt)^2/2$ |
| $1 - u + u^2/2$ thay cho $\mathrm{e}^{-u}$ | @eq:apx-three | quá cao, một lượng nhỏ hơn $u^3/6$ |
| lò xo thay cho liên kết | @eq:apx-spring | khoảng một phần $ax$ của năng lượng, quá cao khi dãn |
| $h \approx \sqrt{K_\mathrm{a}c}$ | @eq:apx-half | quá cao khoảng một nửa phần $f$ đã phân li |
| các bước cho acid yếu | @eq:apx-factor | mỗi bước nhân sai số với $-f/(2(1 - f))$ |
| $a - b$ với hai số gần bằng nhau | @eq:apx-lost | sai số tương đối lớn lên $a/(a - b)$ lần |

Ba hàng đầu và hàng cuối là toán học. Ở hàng của lò xo, $a$ cho biết thung lũng của liên kết hẹp đến đâu, và chính đường cong thì đến từ mô hình đơn giản đứng sau @eq:apx-well. Các hàng về acid bỏ qua nước và lực giữa các ion.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $x_0$, $\Delta x$ | điểm của tiếp tuyến, và bước đi ra xa điểm ấy | @sec:the-tangent-stands-in |
| $u$ | ở đây là con số thuần tuý $kt$ | @sec:one-more-term |
| $k_\mathrm{s}$ | độ cứng của lò xo, N/m | @sec:one-more-term |
| $h$ | con số của $\ce{H3O+}$ tính bằng mol/L | @sec:which-term-may-go |
| $s$ | con số của công thức gần đúng, $\sqrt{K_\mathrm{a}c}$ | @sec:which-term-may-go |
| $f$ | phần acid đã phân li; ở chỗ khác là một hàm bất kì | @sec:which-term-may-go |
| $\delta$ | độ không đảm bảo của một số, tính theo phần của chính nó | @sec:digits-that-die |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Một giờ sau lúc đầu, tiếp tuyến sai 0,5 phần trăm. Sau ba giờ nó sẽ sai khoảng bao nhiêu? (@sec:the-tangent-stands-in)
2. Tiếp tuyến phải có chung hai con số nào với đường cong? Số hạng tiếp theo thêm vào điều gì? (@sec:one-more-term)
3. Vì sao liên kết giống như lò xo, dù chẳng ai đặt lò xo vào đó? (@sec:one-more-term)
4. "$x$ nhỏ, nên tôi bỏ nó đi." Bạn hỏi câu gì, và kiểm tra đáp số thế nào? (@sec:which-term-may-go)
5. Với ethanoic acid, công thức gần đúng tốt hơn ở cốc nào, cốc đặc hay cốc loãng? Vì sao? (@sec:which-term-may-go)
6. Vì sao hai công thức bằng nhau trên giấy lại cho hai con số khác nhau trên cùng một máy tính bỏ túi? (@sec:digits-that-die)
