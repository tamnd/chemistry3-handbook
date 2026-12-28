---
title: Va chạm hay cặp
source: content/P9-photochemistry/06-putting-out-the-light/04-a-collision-or-a-pair.md
source_hash: 57580598
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy dự đoán của bạn từ phần mở đầu ra. Muối làm sự phát sáng giảm còn một nửa. Thời gian sống thì sao?

Đến giờ ta chỉ có một loại kẻ trộm, loại đi ngang qua trong lúc phân tử đang bị kích thích. Có một loại thứ hai.

## Các cặp trong bóng tối {#sec:qch-pairs-in-the-dark}

Cho một chất màu D và một đối tác Q vào một cốc, và để đèn tắt. Có lẽ không có gì xảy ra. Nhưng cũng có thể vài phân tử bám vào nhau, trong bóng tối hoàn toàn, và tạo thành một cặp:

$$ \mathrm{D} + \mathrm{Q} \rightleftharpoons \mathrm{DQ}, \qquad K_\mathrm{s} = \frac{[\mathrm{DQ}]}{[\mathrm{D}][\mathrm{Q}]} . $$ {#eq:qch-pair}

Bây giờ đèn bật lên. Một phân tử chất màu không có đối tác nhận một photon và phát sáng như mọi khi. Một phân tử chất màu trong một cặp cũng nhận một photon. Nhưng đối tác của nó đã ở sẵn đó, sát bên. Năng lượng biến đi trong chớp mắt, và cặp này không bao giờ phát sáng.

::: figure fig:qch-pairs {fig=p9-06-pairs-before-the-light width=1}
Hai cốc chỉ sáng bằng một nửa cốc không có đối tác. Bên trái, phân tử nào cũng có thể phát sáng, nhưng các đối tác bơi quanh và ghé qua. Bên phải, một nửa số phân tử nằm trong các cặp tối ngay từ đầu, và những phân tử khác không bị quấy rầy. Hình vẽ minh hoạ.
:::

Còn lại bao nhiêu ánh sáng? Phần chất màu còn tự do. Từ @eq:qch-pair, tỉ số giữa số cặp và số phân tử tự do là $K_\mathrm{s}[\mathrm{Q}]$. Vậy phần tự do là $1/(1 + K_\mathrm{s}[\mathrm{Q}])$, và

$$ \frac{F_0}{F} = 1 + K_\mathrm{s}[\mathrm{Q}] . $$ {#eq:qch-static}

Bạn có nhận ra đường thẳng này không? Đó là đường thẳng Stern-Volmer, với một hằng số khác. *Đồ thị của sự phát sáng thẳng y như với các va chạm.* Không có gì trong đó cho bạn biết chuyện gì đã xảy ra.

::: definition def:qch-static-quenching (Sự dập tắt tĩnh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự dập tắt tĩnh** là sự mất phát sáng do một số phân tử nằm trong các cặp với một đối tác từ trước khi ánh sáng đến, và các cặp này không phát sáng. Sự phát sáng giảm theo $F_0/F = 1 + K_\mathrm{s}[\mathrm{Q}]$, trong đó $K_\mathrm{s}$ là hằng số cân bằng của cặp. Thời gian sống của những phân tử còn phát sáng vẫn là $\tau_0$.
:::

Loại kia, do các cuộc gặp trong đời của phân tử kích thích, gọi là *động* hoặc *do va chạm*. Các từ này đã cũ, và chúng nói đúng ý: tĩnh thì đứng yên, động thì chuyển động.

## Đồng hồ quyết định {#sec:qch-clock-decides}

Phép đo nào phân biệt được hai loại? Hãy nghĩ về *một* phân tử còn phát sáng.

Trong cốc có va chạm, nó sống trong nguy hiểm. Lúc nào cũng có thể có một đối tác đến. Nó phải phát sáng sớm, nếu không nó sẽ không phát sáng. Vậy ánh sáng mà ta thấy là ánh sáng *sớm*, và thời gian sống thì ngắn. Với các va chạm, $\tau$ là một chia cho tổng của mọi lối ra, và một phép chia cho

$$ \frac{\tau_0}{\tau} = 1 + k_\mathrm{q}\tau_0[\mathrm{Q}] . $$ {#eq:qch-lifetimes}

Trong cốc có các cặp, một phân tử phát sáng không có đối tác nào ở gần. Nó sống như nó vẫn sống. Có ít phân tử như thế hơn, nhưng phân tử nào cũng dùng trọn thời gian của mình. Vậy $\tau = \tau_0$.

::: figure fig:qch-other-clock {fig=p9-06-same-glow-other-clock width=1 interactive=same-glow-other-clock}
Số photon đếm được sau một ánh chớp, tự nghĩ ra. Màu xám là chất màu không có đối tác. Trong cả hai cốc, còn lại một nửa ánh sáng. Bên trái là các cặp: sự phát sáng bắt đầu cao bằng một nửa và giảm chậm như trước. Bên phải là các va chạm: nó bắt đầu ở đủ độ cao và giảm nhanh gấp đôi. Trên trang web, bạn đi qua chuyện này từng bước.
:::

Hãy nhìn khoảnh khắc đầu tiên trong @fig:qch-other-clock. Với các va chạm, sự phát sáng bắt đầu sáng như khi không có đối tác, vì ở thời điểm số 0 chưa ai bị lấy trộm. Với các cặp, nó bắt đầu ở một nửa, vì một nửa số phân tử đã mất trước lúc xuất phát. Diện tích dưới hai đường cong bằng nhau, và một ngọn đèn sáng liên tục chỉ cho thấy diện tích.

Vậy câu trả lời cho câu hỏi ở phần mở đầu là: *bạn không thể biết điều đó.* Chỉ riêng độ sáng thì không quyết định được. Một bài báo năm 2026 nói đúng điều này bằng nhiều toán học hơn. Bài ấy hỏi một bộ dữ liệu có thể chứng minh được những gì, và thấy rằng chỉ riêng độ sáng thì không tách được hai trường hợp, còn độ sáng cùng với thời gian sống thì tách được [@gong2026].

Còn quinine với chloride? Với cặp chất này, người ta đã đọc đồng hồ. Hằng số tốc độ $5{,}2 \times 10^{9}$ lấy từ những thời gian sống ngắn dần khi có thêm muối [@gutow2005]. Kẻ trộm đã tình cờ đi ngang qua.

::: misconception mis:qch-fewer-molecules (Phát sáng yếu hơn nghĩa là còn ít phân tử hơn)
*Vì sao người ta nghĩ vậy.* Trong nhiều phép đo, nhiều ánh sáng hơn nghĩa là nhiều chất hơn. Khi đó một sự phát sáng yếu hơn có vẻ nói rằng chất đã mất đi.

*Sai ở đâu* (@sec:qch-clock-decides). Trong cốc có va chạm, *tất cả* các phân tử vẫn ở đó, và tất cả đều có thể phát sáng. Phân tử nào cũng có ít thời gian hơn. Trong cốc có các cặp, tất cả cũng vẫn ở đó, nhưng một số đã bị đối tác giữ. Không trường hợp nào chất màu bị phá huỷ.

*Một phép thử.* Hãy nghĩ đến một con phố có những ngọn đèn nhấp nháy. Con phố tối đi một nửa. Có phải một nửa số đèn đã tắt, hay mỗi lần nháy chỉ dài bằng một nửa? Một bức ảnh phơi sáng lâu không phân biệt được. Một đoạn phim thì được.
:::

::: figure fig:qch-lamps {fig=p9-06-error-dimmer-means-fewer width=1}
Hai con phố trung bình sáng như nhau. Ở con phố trên, một nửa số đèn đã tắt. Ở con phố dưới, mọi ngọn đèn đều chạy, nhưng mỗi lần nháy chỉ dài bằng một nửa. Hình vẽ minh hoạ.
:::

::: misconception mis:qch-line-proves (Đồ thị là một đường thẳng, nên các đối tác va chạm)
*Vì sao người ta nghĩ vậy.* Định luật được suy ra từ các va chạm. Dữ liệu tuân theo định luật. Vậy ý tưởng đứng sau nó phải đúng.

*Sai ở đâu* (@sec:qch-pairs-in-the-dark). Hai ý tưởng dự đoán cùng một đường thẳng. Một đường thẳng khớp với cả hai thì không chọn được ý nào.

*Một phép thử.* Hãy hỏi thời gian sống ở chính các nồng độ ấy. Nếu người ta chỉ có độ sáng, hãy hỏi độ dốc và thời gian sống khi không có đối tác, rồi tính $k_\mathrm{q}$. Nếu nó cao hơn hẳn giới hạn của chất lỏng, ý tưởng về va chạm coi như bỏ (@sec:qch-the-limit). Nếu nó nằm dưới, câu hỏi vẫn còn ngỏ.
:::

## Một nhân chứng thứ hai {#sec:qch-second-witness}

Không phải phòng thí nghiệm nào cũng có một đồng hồ cho nanô giây. Có cách nào khác không? Hãy làm cốc ấm lên một chút.

Các va chạm trở nên *thường xuyên hơn*. Nước ấm loãng hơn, và ai cũng bơi nhanh hơn. Từ 10 đến 40 °C, giới hạn trong nước đi từ $4{,}8 \times 10^{9}$ đến $10{,}6 \times 10^{9}$ L/(mol s), hơn gấp đôi (@sec:cro-liquids). Vậy đường thẳng dốc hơn.

Các cặp trở nên *ít hơn*. Phần lớn các cặp tự hình thành đều toả nhiệt khi hình thành, và hơi ấm kéo chúng ra. $K_\mathrm{s}$ giảm, và đường thẳng thoải hơn [@brandt2010].

::: figure fig:qch-warm {fig=p9-06-warm-tells-too width=1}
Các đường thẳng của cùng một đối tác trong một cốc lạnh và trong một cốc ấm. Bên trái là các va chạm: đường ấm dốc hơn. Bên phải là các cặp: đường ấm thoải hơn. Hình vẽ phác với những độ dốc do chúng tôi chọn.
:::

Nhân chứng này yếu hơn cái đồng hồ. $\tau_0$ cũng có thể thay đổi theo nhiệt độ, và có những cặp giữ nhau chặt hơn khi ấm. Nhưng hai nhân chứng nói cùng một điều thì tốt hơn một.

Có một nhân chứng thứ ba, và nó chỉ cần một máy quang phổ. Một va chạm xảy ra sau khi photon đã bị hấp thụ. Nó không thể thay đổi việc chất màu nhận ánh sáng *nào*. Một cặp thì có sẵn trước photon, và đó là một thứ mới với một đám mây mới. Vậy phổ hấp thụ có thể dịch đi một chút khi các cặp hình thành [@tonet2024].

## Cả hai cùng lúc {#sec:qch-both-at-once}

Tự nhiên không hứa chỉ dùng một cách. Nếu một đối tác tạo thành cặp *và* còn ghé qua thì sao?

::: derivation der:qch-both (Hai cách, một đường cong) {lean="none: một tích của hai phần"}
**Ta muốn gì.** Phần phát sáng còn lại khi một chất màu tạo thành các cặp tối với hằng số $K_\mathrm{s}$ và đồng thời bị dập tắt do va chạm với $K_\mathrm{SV}$.

**Bước 1. Ai có thể phát sáng?** Chỉ các phân tử tự do. Phần của chúng là $1/(1 + K_\mathrm{s}[\mathrm{Q}])$.

**Bước 2. Trong số đó, ai thật sự phát sáng?** Một phân tử tự do có thể bị lấy trộm dọc đường. Trong số các phân tử tự do, sự phát sáng giữ lại phần $1/(1 + K_\mathrm{SV}[\mathrm{Q}])$.

**Bước 3. Nhân.** Phải qua cả hai cửa. Vậy các phần nhân với nhau, và khi lật ngược lại, ta có
$$ \frac{F_0}{F} = (1 + K_\mathrm{SV}[\mathrm{Q}])(1 + K_\mathrm{s}[\mathrm{Q}]) . $$ {#eq:qch-both}

**Bước 4. Còn cái đồng hồ?** Nó chỉ thấy các phân tử tự do. Vậy $\tau_0/\tau = 1 + K_\mathrm{SV}[\mathrm{Q}]$, như trước.

**Kiểm tra.** Đặt $K_\mathrm{s} = 0$ thì đường thẳng của các va chạm trở lại. Đặt $K_\mathrm{SV} = 0$ thì đường thẳng của các cặp trở lại.
:::

Nhân ra, bạn gặp một số hạng có $[\mathrm{Q}]^2$. Vậy đồ thị không còn là đường thẳng nữa. Nó uốn *lên*.

::: figure fig:qch-curve {fig=p9-06-curve-from-two-ways width=1}
Một đối tác có $K_\mathrm{SV} = 100$ L/mol và $K_\mathrm{s} = 20$ L/mol, một mô hình. Độ sáng đi theo đường cong ở trên. Thời gian sống đi theo đường thẳng. Khoảng hở giữa hai đường là phần của các cặp.
:::

::: example ex:qch-both (Tách hai cách ra)
*Câu hỏi.* Một chất màu với một đối tác cho $F_0/F = 2{,}4$ ở 10 mmol/L và 12 ở 50 mmol/L. Các thời gian sống cho $\tau_0/\tau = 2{,}0$ và 6,0. Hai hằng số lớn bao nhiêu?

*Tính.* Các thời gian sống chỉ biết các va chạm. Từ số thứ nhất, $1 + K_\mathrm{SV} \times 0{,}010 = 2{,}0$, vậy $K_\mathrm{SV} = 100$ L/mol. Số thứ hai nói đúng như thế: $5{,}0/0{,}050 = 100$.

Bây giờ chia độ sáng cho nó. Ở 10 mmol/L còn lại $2{,}4/2{,}0 = 1{,}2$, và ở 50 mmol/L còn lại $12/6{,}0 = 2{,}0$. Đây là $1 + K_\mathrm{s}[\mathrm{Q}]$. Vậy $K_\mathrm{s} = 0{,}2/0{,}010 = 20$ L/mol, và $1{,}0/0{,}050 = 20$ L/mol.

*Nhìn lại.* Cả hai nồng độ cho cùng hai hằng số ấy. Nếu không như vậy, cái tích sẽ là bức tranh sai.
:::

Ở nồng độ cao, một đường thẳng còn có thể uốn lên vì một lí do thứ ba. Khi đó, vào lúc có ánh chớp, một đối tác thường tình cờ ở gần đến mức nó không cần đi. Đó không phải là một cặp, vì không có gì giữ nó, nhưng nó tác động ngay lập tức như một cặp [@brandt2010]. Ở đây chúng tôi chỉ nêu tên nó.

::: figure fig:qch-decision {fig=p9-06-decision-in-three-questions width=1}
Từ dữ liệu đến loại dập tắt trong ba câu hỏi. Đồng hồ là quan toà, và hơi ấm là một nhân chứng.
:::

::: check chk:qch-collision-or-pair
@fig:qch-check-pair cho thấy hai chất màu tự nghĩ ra với các đối tác. Các ô vuông đặc lấy từ độ sáng, các vòng rỗng lấy từ thời gian sống.

1. Loại dập tắt nào đang diễn ra ở đồ thị bên trái, và loại nào ở đồ thị bên phải?
2. Đọc hằng số ở cả hai.
3. Cả hai chất màu có $\tau_0 = 5$ ns. Với đồ thị nào bạn được phép tính $k_\mathrm{q}$? Hãy tính.
4. Có người chỉ cho bạn xem các ô vuông của cả hai đồ thị. Bạn có thể nói gì?
:::

::: figure fig:qch-check-pair {fig=p9-06-check-collision-or-pair width=1}
Cho @chk:qch-collision-or-pair. Các điểm là tự nghĩ ra.
:::
