---
title: Biên giới
source: content/M3-materials-chemistry/02-structure-at-six-scales/03-borders.md
source_hash: 3b26147d
translator: agent:vi-2026-12
reviewed_by: ""
---
Hai tinh thể gặp nhau. Các hàng nguyên tử của chúng chạy theo hai hướng khác nhau, và đến một chỗ nào đó chúng phải đổi hướng. Chỗ ấy trông thế nào?

## Những nguyên tử không hợp với bên nào {#sec:spo-fit-neither}

::: figure fig:spo-border-with-atoms {fig=m3-02-border-with-atoms width=1}
Hai tinh thể nghiêng về phía nhau. Các nguyên tử được đánh dấu không có đủ sáu hàng xóm theo hình mẫu của mình. Mô hình phẳng bằng những quả bóng.
:::

Các nguyên tử ở biên giới chạm vào những nguyên tử bên trái và cả những nguyên tử bên phải. Nhưng chúng chỉ ở đúng khoảng cách với một số trong đó. Chỗ này các quả bóng nằm hơi quá sát, chỗ kia còn một khoảng trống nhỏ. Biên giới không rỗng, và cũng không phải là vết nứt. Các nguyên tử hút nhau qua nó, và hai hạt giữ lấy nhau.

::: definition def:spo-boundary (Biên giới hạt) {lean="none: một định nghĩa"}
**Biên giới hạt** là lớp mỏng ở nơi một tinh thể kết thúc và một hàng xóm cùng loại nhưng khác hướng bắt đầu. Nó chỉ rộng vài nguyên tử.
:::

Ngày xưa người ta nghĩ rằng giữa các hạt có một thứ như thuỷ tinh, hoặc một chất lỏng đông cứng. Rồi kính hiển vi điện tử cho thấy các hàng nguyên tử ở hai bên chạy đến gần sát đường biên [@wikipediagrainboundary2026]. Biên giới không phải là chất trám. Nó là nơi hai trật tự gặp nhau.

Ở đó có ba điều khác, và cả ba sẽ còn trở lại trong tập này.

- *Nguyên tử ở biên giới được giữ kém chặt hơn.* Mỗi biên giới tốn năng lượng, và chất rắn nóng tiết kiệm được phần ấy khi hạt lớn nuốt hạt nhỏ.
- *Ở đó rộng chỗ hơn.* Nguyên tử đi dọc theo biên giới dễ hơn đi xuyên qua hạt, và những nguyên tử lạ thường đọng lại ở đó. Gỉ và những kiểu ăn mòn khác hay bắt đầu từ chỗ như thế [@wikipediagrainboundary2026].
- *Các hàng không đi tiếp.* Khi kim loại bị uốn, các hàng nguyên tử trượt trên nhau. Đến biên giới thì hàng hết, và sự trượt dừng lại.

::: figure fig:spo-border-as-an-obstacle {fig=m3-02-border-as-an-obstacle width=1}
Một hàng đang trượt đi đến biên giới. Trong hạt bên cạnh, không có hàng nào đi tiếp theo cùng hướng. Hình chỉ vẽ ý.
:::

Điều cuối cùng giải thích vì sao kim loại có hạt nhỏ phải chịu lực lớn hơn thì mới cong mãi. Lớn hơn bao nhiêu là chuyện của một định luật riêng, và định luật ấy nằm ở Tập M8.

## Có bao nhiêu nguyên tử ở đó? {#sec:spo-how-many-sit-there}

Vậy một biên giới là quan trọng. Nhưng nó có quan trọng với cả cái thìa không? Điều đó tuỳ vào việc có bao nhiêu nguyên tử nằm ở biên giới, và ở đây cỡ hạt là thứ quyết định.

::: derivation der:spo-border-share (Phần nằm ở biên giới) {lean="none: hình lập phương có một lớp vỏ, phần chữ nói rõ từng bước"}
1. Lấy các hạt là những hình lập phương cạnh $d$, và giữa chúng là biên giới rộng $\delta$.
2. Mỗi bên nhận một nửa biên giới. Vậy ở mỗi mặt trong sáu mặt, hình lập phương mất một lớp dày $\delta/2$. Bên trong còn lại một hình lập phương cạnh $d-\delta$.
3. Phần bên trong là $(d-\delta)^3/d^3$. Phần còn lại là biên giới:
$$ x = 1-\Bigl(1-\frac{\delta}{d}\Bigr)^{3} . $$ {#eq:spo-border-exact}
4. Khi $\delta$ nhỏ hơn $d$ rất nhiều, chỉ số hạng đầu là đáng kể:
$$ x \approx \frac{3\delta}{d} . $$ {#eq:spo-border-share}
5. *Thử lại.* Với $d = \delta$, dạng chính xác cho 1, tức là toàn bộ là biên giới. Dạng ngắn cho 3, và điều đó vô nghĩa. Vậy chỉ dùng dạng ngắn cho những phần nhỏ.
:::

::: example ex:spo-border-share (Ba cỡ hạt)
*Cho biết.* Biên giới rộng 0,6 nm, bằng hai đến ba nguyên tử. Bề rộng này là một con số tròn do chúng tôi chọn.

| Bề rộng của hạt | Phần nguyên tử ở biên giới |
| --: | --: |
| 50 µm | 0,0036 phần trăm |
| 1 µm | 0,18 phần trăm |
| 10 nm | 18 phần trăm |

*Nhìn lại.* Với dòng cuối, dạng chính xác cho 17 phần trăm. Dạng ngắn là đủ tốt.
:::

Trong một cái thìa thường, cứ 28 000 nguyên tử thì có một nằm ở biên giới. Với những gì mỗi nguyên tử tự nó góp vào, chẳng hạn khối lượng, biên giới không đáng kể. Chúng đáng kể với những gì xảy ra *ở* biên giới và không ở đâu khác: một con đường cho kẻ đi xa, một chỗ chặn các hàng đang trượt, một chỗ yếu trước sự ăn mòn. Trên bức tường nghìn viên đá, một cánh cửa khoá quyết định ai vào được.

Ở 10 nm thì bức tranh đảo ngược. Khoảng một phần sáu số nguyên tử thuộc về biên giới, và chất rắn trở thành một thứ mới, vừa là tinh thể vừa là biên giới. Những chất rắn như thế là đề tài của Tập M5.

::: figure fig:spo-share-at-the-border {fig=m3-02-share-at-the-border width=1}
Phần nguyên tử ở biên giới theo bề rộng của hạt, tính cho hình lập phương. Hai đường chỉ tách nhau ở nơi hạt rộng vài nguyên tử.
:::

::: figure fig:spo-check-half-the-size {fig=m3-02-check-half-the-size width=1}
Dành cho câu hỏi đầu tiên bên dưới. Cùng một hình vuông, một lần với hạt lớn và một lần với hạt nhỏ.
:::

::: check chk:borders
1. Trong @fig:spo-check-half-the-size, mỗi hạt bên phải chỉ rộng bằng nửa hạt bên trái. Diện tích biên giới trong chất rắn thay đổi thế nào?
2. "Giữa hai hạt là một vết nứt, nên kim loại đầy vết nứt." Hãy nêu hai sự thật chống lại câu này.
3. Một đơn tinh thể và một miếng có nhiều hạt, cả hai bằng sắt tinh khiết. Hãy nêu một tính chất giống nhau và một tính chất khác nhau.
:::
