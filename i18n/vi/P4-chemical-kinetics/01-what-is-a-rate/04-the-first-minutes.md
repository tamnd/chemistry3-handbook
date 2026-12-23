---
title: Những phút đầu tiên
source: content/P4-chemical-kinetics/01-what-is-a-rate/04-the-first-minutes.md
source_hash: dd998747
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao ai cũng muốn có độ dốc ở *lúc bắt đầu*?

Hãy nghĩ xem trong bình có gì. Sau một giờ có phần còn lại của A, phần còn lại của B, các sản phẩm, có thể có thứ gì đó ở giữa đường, và bình có thể ấm hơn lúc trước. Một tốc độ ở thời điểm này trả lời một câu hỏi có năm ẩn số. Lúc bắt đầu thì chỉ có những gì bạn đã cân vào. Chưa có gì được tạo ra, nên không có gì phản ứng ngược lại được, và không có sản phẩm nào giúp hay cản. Bạn biết từng nồng độ vì chính bạn pha ra nó.

::: figure fig:rat-why-the-start {fig=p4-01-why-the-start width=1}
Trong bình có gì lúc bắt đầu và về sau. Lúc bắt đầu, bạn biết hết.
:::

::: definition def:rat-initial-rate (Tốc độ đầu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tốc độ đầu** $r_0$ là tốc độ phản ứng ở thời điểm $t = 0$, khi mỗi nồng độ còn đúng giá trị mà nó có được khi pha trộn.
:::

Với các tốc độ đầu, bạn đặt được những câu hỏi gọn gàng. Tốc độ sẽ ra sao khi có gấp đôi A và mọi thứ khác vẫn thế? P2 đã làm việc này với đồng hồ iodine, và Chương 2 làm nó một cách nghiêm túc. Nhưng trước hết bạn cần con số ấy, và khó khăn nằm ở đây: ở $t = 0$, không có điểm nào ở bên trái. Độ dốc thuộc về chỗ chính giữa hai điểm, mà lúc bắt đầu thì không nằm giữa cái gì cả.

## Cát tuyến luôn quá thấp {#sec:rat-chord}

Cách đơn giản nhất: đợi đến khi một phần nhỏ đã phản ứng, rồi chia độ biến thiên cho thời gian. Đó là độ dốc của một [cát tuyến]{.idx}, đường thẳng từ điểm đầu đến một điểm về sau. Nếu phản ứng chậm dần thì cát tuyến quá thoải. Thoải quá bao nhiêu?

::: derivation der:rat-chord-too-low (Cát tuyến thấp quá bao nhiêu) {lean="none: một tích phân và một chuỗi"}
Gọi $X$ là phần của A đã phản ứng đến thời điểm $t$.

*Bậc một.* Khi đó $1 - X = e^{-kt}$, nên $kt = -\ln(1 - X)$. Cát tuyến có độ dốc $X c_0/t$, còn tốc độ thật lúc bắt đầu là $kc_0$. Thương của chúng là
$$ \frac{\text{cát tuyến}}{r_0} = \frac{X}{kt} = \frac{X}{-\ln(1 - X)} \approx 1 - \frac{X}{2}. $$ {#eq:rat-chord}
Bước cuối dùng $-\ln(1-X) = X + \tfrac{1}{2}X^2 + \dots$

*Bậc hai.* Khi đó $1/c = 1/c_0 + kt$ (P2, Chương 6), nên $kc_0t = X/(1-X)$, và thương là $Xc_0/t$ chia cho $kc_0^2$. Nó bằng đúng $1 - X$.
:::

Vậy một cát tuyến trên 10 phần trăm đầu tiên thấp hơn 5 phần trăm với bậc một, và thấp hơn 10 phần trăm với bậc hai. Sai số này không liên quan gì đến sự cẩn thận của bạn. Nó đến từ phương pháp, lúc nào cũng cùng một dấu, và làm lại bao nhiêu lần cũng không để lộ ra nó.

::: figure fig:rat-chord-is-low {fig=p4-01-chord-is-low width=0.8}
Cát tuyến từ lúc bắt đầu thấp hơn bao nhiêu, theo phần đã phản ứng. Bậc càng cao thì sai số càng lớn.
:::

Vậy lấy một phần nhỏ hơn, một phần trăm chẳng hạn? Bây giờ đến lượt các bước nhảy trả thù. Một phần trăm của phản ứng là một phần trăm của tín hiệu, và khi số đọc có độ không đảm bảo đo nửa phần trăm thì hiệu của hai số đọc có 0,7. Bạn mất nhiều hơn được. Vẫn là cuộc mặc cả như lúc trước: gần thì nhiễu, xa thì sai.

## Ba cách tốt hơn {#sec:rat-better-ways}

**Trao cát tuyến cho chỗ chính giữa.** Ta đã thấy độ dốc thuộc về chỗ chính giữa hai điểm của nó. Vậy đừng nói "đây là tốc độ ở $c_0$". Hãy nói "đây là tốc độ ở nồng độ trung bình của hai điểm của tôi". Với một cát tuyến đến 10 phần trăm, đó là ở 95 phần trăm của $c_0$. Chỉ một thay đổi nhỏ này đã đưa sai số từ 5 phần trăm xuống 0,1 phần trăm với bậc một, và từ 10 phần trăm xuống 0,3 với bậc hai. Nó không tốn gì cả.

**Dùng cả đường cong.** Hãy khớp một đường cong trơn với nhiều điểm rồi lấy độ dốc của nó ở số không. Nếu bạn biết định luật thì dùng định luật.

**Theo dõi thứ đang xuất hiện.** Lúc bắt đầu, sản phẩm có tín hiệu bằng không. Thay đổi từ 0 lên 1 thì dễ thấy, còn từ 100 xuống 99 thì khó. Khi chọn được, hãy theo dõi sản phẩm.

::: figure fig:rat-tangent-chord-and-curve {fig=p4-01-tangent-chord-and-curve width=1}
Ba con đường đến độ dốc lúc bắt đầu, trên cùng một sự giảm được tính ra: cát tuyến từ điểm đầu, cát tuyến đã dời về chỗ chính giữa, và tiếp tuyến của cả đường cong.
:::

::: figure fig:rat-start-by-hand {fig=p4-01-start-by-hand width=1 interactive=start-by-hand}
Hãy tự đặt cát tuyến. Di chuyển đầu mút của nó dọc theo đường cong, và so độ dốc của nó với độ dốc thật lúc bắt đầu và với độ dốc thật ở chính giữa.
:::

::: example ex:rat-start-of-run-26 (Lúc bắt đầu của lần chạy 26)
Điểm đầu tiên của lần chạy 26 ở phút thứ 3. Đến lúc ấy, 72,9 trong 331,3 mmHg $\ce{N2O5}$ đã phản ứng. Tốc độ lúc bắt đầu là bao nhiêu?

*Cát tuyến.* $72{,}9/3 = 24{,}3$ mmHg/min.

*Sửa cho chỗ uốn.* Phần đã phản ứng là $X = 72{,}9/331{,}3 = 0{,}220$. Theo @eq:rat-chord, một cát tuyến trên 22 phần trăm bằng $0{,}220/0{,}2485 = 0{,}8854$ giá trị thật lúc bắt đầu. Vậy $r_0 = 24{,}3/0{,}8854 = 27{,}4$ mmHg/min.

*Cả đường cong.* Đường thẳng qua cả 16 điểm có $k = 0{,}0900$ mỗi phút, nên $r_0 = 0{,}0900 \times 331{,}3 = 29{,}8$ mmHg/min.

Cát tuyến để nguyên thì thấp hơn 18 phần trăm. Chỗ uốn giải thích phần lớn hơn của khoảng này, và còn lại 8 phần trăm. Vì sao?
:::

## Đồng hồ và cái bình không bắt đầu cùng lúc {#sec:rat-blind-start}

Hãy đi theo đường thẳng của lần chạy 26 ngược về bên trái. Ở thời điểm không, nó không đến 331,3 mmHg. Nó đến 335, với độ không đảm bảo đo 2. Hoặc nói bằng thời gian: nó đi qua 331,3 mmHg ở 0,13 min, tám giây sau khi đồng hồ được bấm. Trông như thể phản ứng bắt đầu hơi muộn.

Với độ không đảm bảo đo 2 trên 335 thì có thể chỉ là ngẫu nhiên. Nhưng chính các tác giả đã cảnh báo ta (trang 56). Họ bấm đồng hồ khi cái bình lạnh được đưa vào bể nước ấm, và bình cần một lúc mới ấm lên. Một phần khí cũng đã phản ứng từ trước đó, trong lúc người ta đóng kín bình. Bình lạnh làm đường thẳng lên quá cao ở thời điểm không, như ở đây. Phần khí đã phản ứng từ trước thì làm ngược lại. Vì vậy họ nói rằng chỉ có *hiệu* của các thời điểm là có nghĩa, và họ lấy mỗi hằng số từ hai số đọc.

Cái cốc của bạn cũng gặp rắc rối ấy, mà nặng hơn nhiều. Hãy xem những gì chương trình biết mà cái cân không biết.

| Giây | Khí đã tạo ra, g | Độ hao trên cân, g | Còn trong nước, g | Nằm trong cốc, số g nặng hơn không khí |
| --- | --- | --- | --- | --- |
| 10 | 0,149 | 0,054 | 0,074 | 0,022 |
| 20 | 0,265 | 0,100 | 0,130 | 0,036 |
| 30 | 0,352 | 0,143 | 0,166 | 0,045 |

(Tổng của ba chỗ lớn hơn lượng đã tạo ra 0,001 hoặc 0,002 g. Đó là phần nước đã bay vào không khí, và cái cân cũng thấy nó.)

Ở giây 30, cái cân đã thấy chưa đến một nửa lượng khí. Ở giây không thì còn tệ hơn: mỗi giây có 16,7 mg được tạo ra, mà số trên cân chỉ giảm 5,5 mg/s. Một tốc độ đầu lấy từ đoạn phim này sẽ nhỏ hơn thật ba lần, và không phép khớp nào cứu được nó, vì đoạn phim đúng. Nó chỉ trả lời một câu hỏi khác.

::: figure fig:rat-blind-first-minute {fig=p4-01-blind-first-minute width=1}
Khí của viên sủi ở đâu. Đường trên là toàn bộ khí đã tạo ra. Cái cân chỉ thấy phần thấp nhất. Phần còn lại tan trong nước, hoặc nằm trong cốc bên trên mặt nước. Tính bằng mô hình tự đặt ra của chương này.
:::

::: example ex:rat-gas-that-stays (Trong nước giấu được bao nhiêu khí?)
100 mL nước ở 25 °C giữ được bao nhiêu carbon dioxide, khi bên trên là khí nguyên chất ở 1 bar?

Một bảng cho năng lượng Gibbs tạo thành: $-394{,}36$ kJ/mol cho khí và $-385{,}98$ cho chất đã tan [@wagman1968]. Khí phải leo 8,38 kJ/mol để vào nước. Ở 25 °C, $RT$ là 2,479 kJ/mol, nên quãng leo gấp 3,38 lần $RT$, và hằng số cân bằng là
$$ e^{-\qty{3.38}{}} = \qty{0.034}{}. $$
Đó là \qty{0.034}{mol/L} ở 1 bar. Trong 100 mL thì đó là 3,4 mmol, hay \qty{0.15}{g}.

Một viên sủi tạo ra tất cả 0,50 g có thể giấu gần một phần ba lượng ấy. Và trong một thời gian ngắn, nước còn giữ nhiều hơn thế, vì một chất khí thoát ra từ chất lỏng thì trước hết phải tạo thành bọt.
:::

Vậy tốc độ lúc bắt đầu cần hai thứ: một phương pháp để lấy độ dốc, và một dụng cụ tỉnh táo. Thứ nhất thì ta đã có. Thứ hai là câu hỏi cuối cùng của chương này.

::: check chk:the-first-minutes
1. Một cát tuyến trên 6 phần trăm đầu của một phản ứng bậc một: nó thấp hơn khoảng bao nhiêu?
2. Bạn gán cũng cát tuyến ấy cho nồng độ $0{,}97\,c_0$. Bạn được lợi gì?
3. Vì sao tốc độ đầu không nói gì về việc sản phẩm ảnh hưởng đến phản ứng ra sao? Điều đó tốt hay xấu?
4. Hãy đọc tốc độ đầu từ đường cong trong @fig:rat-check-initial-rate. Sau đó nói phần nào đã phản ứng ở cuối đoạn thẳng của bạn.
:::

::: figure fig:rat-check-initial-rate {fig=p4-01-check-initial-rate width=0.8}
Cho câu hỏi 4 của phần kiểm tra. Nồng độ của một chất theo thời gian.
:::
