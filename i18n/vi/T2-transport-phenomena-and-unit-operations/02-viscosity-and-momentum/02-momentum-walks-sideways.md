---
title: Động lượng đi ngang
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/02-momentum-walks-sideways.md
source_hash: d2206067
translator: agent:vi-2026-12
reviewed_by: ""
---

Giữa hai tấm phẳng, mỗi lớp nhanh hơn lớp dưới nó một chút. Tấm dưới thấy mình bị kéo, dù chẳng ai chạm vào nó. Sức kéo đi qua chất lỏng bằng cách nào?

## Người ở giữa hai đoàn tàu {#sec:vsc-two-trains}

Hai đoàn tàu dài lăn cạnh nhau trên hai đường ray, không có động cơ và không có ma sát. Một đoàn nhanh hơn đoàn kia. Cửa mở, và lúc nào cũng có người nhảy qua, số người sang bên này bằng số người sang bên kia. (Đừng thử việc này. Đây chỉ là một hình ảnh để nghĩ.)

::: figure fig:vsc-coins-between-two-trains {fig=t2-02-coins-between-two-trains width=1}
Hai đoàn tàu, và những người nhảy sang. Ai từ tàu nhanh đến thì quá nhanh so với tàu chậm, và đẩy nó tới. Ai từ tàu chậm đến thì quá chậm, và kìm tàu nhanh lại.
:::

Người từ tàu nhanh đáp xuống tàu chậm với tốc độ quá lớn. Đế giày của chị đẩy sàn tàu về phía trước, và tàu chậm nhanh lên một chút. Người từ tàu chậm đáp xuống tàu nhanh với tốc độ quá nhỏ. Sàn tàu phải kéo anh theo, và tàu nhanh chậm lại một chút. Hai đoàn tàu không chạm vào nhau. Không động cơ nào chạy. Thế mà tàu chậm vẫn bị kéo theo, còn tàu nhanh thì bị kìm lại.

::: example ex:vsc-two-trains (Những người nhảy kéo mạnh đến đâu?)
*Câu hỏi.* Hai đoàn tàu chạy với 6 m/s và 4 m/s. Mỗi giây có mười người, mỗi người 60 kg, nhảy sang mỗi bên. Lực lên tàu chậm là bao nhiêu? Mỗi người đến mang theo $60\times6 = 360$ kg m/s, và mỗi người đi mang mất $60\times4 = 240$ kg m/s. Vậy cứ mỗi cặp, tàu chậm được thêm 120 kg m/s. Trong một giây là 1200 kg m/s, tức là một lực 1200 N về phía trước. Lên tàu nhanh cũng có một lực như thế, về phía sau.

*Nhìn lại.* Khối lượng của mỗi đoàn tàu vẫn thế, vì bao nhiêu người đến thì bấy nhiêu người đi. Tính cho cùng, thứ đã đi sang chỉ là động lượng. Và lực tỉ lệ với hiệu của hai tốc độ, 2 m/s. Khi hai tốc độ bằng nhau, người ta vẫn nhảy, nhưng không có lực nào.
:::

## Các lớp trao đổi phân tử {#sec:vsc-layers}

Hãy đặt phân tử vào chỗ của người và đặt các lớp vào chỗ của tàu. Trong chất khí, các phân tử bay từ lớp này sang lớp kia. Trong chất lỏng, phân tử đẩy và kéo những phân tử bên cạnh ở lớp kế tiếp, và thỉnh thoảng nó đổi lớp. Trong cả hai trường hợp, lớp nhanh mất động lượng và lớp chậm nhận lấy (@fig:vsc-momentum-crosses-the-slice).

::: figure fig:vsc-momentum-crosses-the-slice {fig=t2-02-momentum-crosses-the-slice width=1}
Một lớp nhanh và một lớp chậm. Bao nhiêu phân tử đi xuống thì bấy nhiêu phân tử đi lên. Những phân tử đi xuống thì nhanh hơn, nên động lượng đi xuống.
:::

Vậy động lượng cũng có *mật độ dòng*, y như đường ở Chương 1. Trong một giây có bao nhiêu động lượng đi qua một mét vuông? Đơn vị là kg m/s cho mỗi mét vuông và mỗi giây. Bạn thử tính ra xem: đó là một niutơn trên một mét vuông, tức là một pascal. Ứng suất cắt và mật độ dòng động lượng là cùng một con số với hai cái tên.

::: pitfall pit:vsc-no-stream (Không có chất lỏng nào chảy từ tấm trên xuống bàn)
"Động lượng đi xuống, vậy si-rô chảy xuống." Không phải. Si-rô chỉ chuyển động dọc theo hai tấm, sang phải. Thứ đi xuống là động lượng hướng sang phải. Mật độ dòng này có hai hướng: hướng của tốc độ được mang đi, và hướng mà nó được trao tiếp. Trong mọi hình của chúng tôi, mũi tên màu xám xanh cho biết hướng thứ hai.
:::

## Định luật Newton {#sec:vsc-the-law}

Hãy vẽ tốc độ $u$ theo vị trí $x$. Trong chương này, $x$ luôn đi *ngang qua* các lớp. Trong khe nhỏ thì đường cong thành ra thẳng, và độ dốc của nó là hiệu của hai tốc độ chia cho bề dày khe. Nói chung thì đường ấy cong, và ở mỗi vị trí nó có độ dốc riêng.

::: law law:vsc-newton (Định luật Newton về độ nhớt) {lean="none: một định luật của tự nhiên, có giới hạn, tìm ra bằng cách đo"}
Trong dòng chảy êm, động lượng đi từ lớp nhanh sang lớp chậm. Mật độ dòng của nó tỉ lệ với độ dốc của tốc độ:
$$ \tau_\mathrm{s} = -\eta\,\frac{\mathrm{d}u}{\mathrm{d}x} . $$ {#eq:vsc-newton}
Định luật đúng với chất khí, với nước, với dầu và với dung dịch của các phân tử nhỏ. Nó không đúng với nhiều chất lỏng có mạch dài hoặc có nhiều hạt bên trong (@sec:vsc-four-curves).
:::

Dấu trừ đi cùng với mấy chữ "từ nhanh sang chậm", như trong định luật Fick. Ở chỗ nào tốc độ giảm theo $x$ thì độ dốc âm, và động lượng đi theo chiều của $x$. Trong @eq:vsc-plates, ta chỉ nghĩ đến độ lớn nên đã bỏ dấu đi.

::: figure fig:vsc-three-laws-first-card {fig=t2-02-three-laws-first-card width=1}
Tấm thẻ có ba ô. Cái gì đi qua, cái gì có độ dốc, và con số nào thuộc về chất. Bây giờ hai ô đã được điền. Bạn hãy điền ô thứ ba khi đọc xong Chương 3.
:::

Hãy đặt định luật này cạnh định luật Fick, như trên tấm thẻ. Trong định luật Fick có độ dốc của nồng độ, và $D$ đứng trước. Ở đây có độ dốc của tốc độ, và $\eta$ đứng trước. Muốn so sánh, hãy hỏi trong cả hai trường hợp: chỗ chênh lệch san bằng nhanh đến đâu? Với đường thì đó là $D$, tính bằng m²/s. Với động lượng thì đó là $\eta/\rho$, cũng tính bằng m²/s. Vậy động lượng có một chiếc đồng hồ giống như ở Chương 1, với $\eta/\rho$ ở chỗ của $D$:

| | $\eta/\rho$, m²/s | thời gian qua 1 mm | thời gian qua 1 cm |
| --- | ---: | ---: | ---: |
| nước, 20 °C | $1{,}0\times10^{-6}$ | 0,5 s | 50 s |
| không khí, 20 °C | $1{,}5\times10^{-5}$ | 0,03 s | 3 s |
| si-rô, 60 % đường | $4{,}5\times10^{-5}$ | 0,01 s | 1,1 s |

Hãy nhìn hàng đầu. Đường cần 16 phút để qua một milimét nước, còn động lượng chỉ cần nửa giây. Sao lại thế được, khi động lượng cũng do chính những phân tử ấy mang đi? Trong chất lỏng, một phân tử không cần đi sang mới trao được động lượng. Nó đẩy phân tử bên cạnh. Cái đẩy truyền qua đám đông nhanh hơn một người đi qua đám đông nhiều.

## Cân bằng trong bốn dòng {#sec:vsc-shell}

Bây giờ đến công cụ của cả tập này. Hãy cắt một lát mỏng trong chất lỏng, dọc theo các lớp. Ghi ra những gì mang động lượng đến cho nó và những gì lấy động lượng đi.

::: definition def:vsc-shell-balance (Cân bằng trên lớp mỏng) {lean="none: định nghĩa một phương pháp"}
**Cân bằng trên lớp mỏng** là cân bằng của động lượng, của nhiệt hoặc của một chất cho một lát mỏng của dòng chảy. Trong dòng chảy dừng, nó nói rằng: phần đi vào qua mặt này, cộng với phần sinh ra bên trong, thì đi ra qua mặt kia.
:::

Với động lượng, các lực lên lát mỏng "sinh ra" nó. Trọng lượng kéo lát mỏng xuống thì mỗi giây cho nó thêm động lượng hướng xuống. Áp suất đẩy nó thì cũng vậy.

::: figure fig:vsc-shell-in-four-lines {fig=t2-02-shell-in-four-lines width=1}
Lát mỏng và bốn dòng của nó: vào, sinh ra bên trong, ra, và tổng. Ở đây trọng lượng kéo, như trong cái màng ở mục sau.
:::

1. *Vào:* qua mặt trái có $\tau_\mathrm{s}(x)$, cho mỗi mét vuông.
2. *Sinh ra bên trong:* trọng lượng của lát mỏng cho mỗi mét vuông, $\rho g\,\Delta x$.
3. *Ra:* qua mặt phải có $\tau_\mathrm{s}(x+\Delta x)$.
4. *Trạng thái dừng:* $\tau_\mathrm{s}(x+\Delta x) - \tau_\mathrm{s}(x) = \rho g\,\Delta x$.

Chia dòng cuối cho $\Delta x$ rồi cho bề dày của lát nhỏ dần. Ta được $\mathrm{d}\tau_\mathrm{s}/\mathrm{d}x = \rho g$: mật độ dòng tăng thêm đúng bằng trọng lượng mà nó gom được trên đường đi. Chỉ có thế. Phần còn lại là một phép tích phân.

Khi bên trong không sinh ra gì, mật độ dòng ở mọi chỗ như nhau. Khi ấy độ dốc cũng như nhau, và đường cong tốc độ là một đường thẳng. Vì thế đường phân bố giữa hai tấm phẳng là đường thẳng. Lúc trước chúng tôi mới chỉ nói thế mà chưa đưa ra lí do.

::: figure fig:vsc-check-which-way {fig=t2-02-check-which-way width=1}
Dùng cho phần tự kiểm tra. Ba khe với đường phân bố của chúng. Trong mỗi khe, động lượng đi về phía nào?
:::

::: check chk:momentum-walks-sideways
1. Trong A, B và C của @fig:vsc-check-which-way, động lượng đi theo hướng nào? Trong khe nào mật độ dòng bằng không?
2. Hai đoàn tàu có cùng tốc độ. Người ta vẫn tiếp tục nhảy. Có lực nào không?
3. Khe 2 mm có đường phân bố thẳng từ 0 đến 0,4 m/s. Với nước, mật độ dòng động lượng là bao nhiêu?
4. Nếu cái màng treo trong một trạm vũ trụ, nơi không vật gì có trọng lượng, thì dòng nào trong bốn dòng của cân bằng sẽ bằng không?
:::
