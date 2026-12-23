---
title: Gần không kelvin
source: content/P3-chemical-thermodynamics/05-down-to-zero/02-near-zero.md
source_hash: 6172b981
translator: agent:vi-2026-12
reviewed_by: ""
---

Bảng của benzoic acid bắt đầu ở 0 K. Các phép đo bắt đầu ở 13 K. Sáu dòng đầu của bảng hoàn toàn không phải là số đo. Như thế có trung thực không?

## Cái góc không ai đo {#sec:low-near-zero}

Trước hết hãy xem chuyện này đáng giá bao nhiêu. Ở 13 K, bảng cho 1,40 J/(mol K). Ở 25 °C, nó có 167,59. Vậy phần không ai đo chiếm chưa đến một phần trăm của tất cả. Nếu phần ấy sai một phần mười thì con số cuối cùng xê dịch 0,14.

Và đây là câu trả lời cho câu hỏi ở trang đầu. Ở 2 K, nhiệt dung là 0,0155 J/(mol K). Ở 25 °C, nó là 146,8. *Gấp chín nghìn lần.* Một tinh thể ở 2 K hầu như không nhận gì, nên cũng hầu như không có gì để bỏ sót.

@fig:low-share cắt entropy thành từng lát. Mười kelvin đầu tiên cho 0,4 phần trăm của nó. Một bước mười kelvin ở gần nhiệt độ phòng cho 5 J/(mol K), gấp tám lần cả mười kelvin đầu cộng lại.

::: figure fig:low-share {fig=p3-05-how-small-is-the-rest width=1}
Entropy của benzoic acid ở 25 °C, cắt thành từng lát nhiệt độ. Lát đầu mỏng đến mức phải có mũi tên chỉ vào.
:::

Nhỏ thì tốt, nhưng làm sao họ biết là nó nhỏ? Họ cần một quy tắc cho hình dạng của đường cong.

## Luỹ thừa bậc ba {#sec:low-third-power}

@fig:low-cold-end cho thấy quy tắc ấy. Hãy vẽ nhiệt dung theo $T^3$, và các điểm ở gần không kelvin nằm trên một đường thẳng. Ở 4 K, tinh thể có 0,1242 J/(mol K). Nhiệt độ gấp đôi thì phải được gấp tám, tức là 0,994, và bảng ghi 0,992 ở 8 K. Ở 14 K, đường thẳng cho 5,33 còn bảng có 4,93. Đến đó thì quy tắc hết hiệu lực.

::: figure fig:low-cold-end {fig=p3-05-cold-end width=1 interactive=p3-cold-end}
16 kelvin đầu tiên trên thang $T^3$. Đường thẳng đi qua không và qua giá trị ở 4 K. Trong hình động, bạn trượt nhiệt độ và thấy bảng rời khỏi đường thẳng ở đâu.
:::

Có một điều cần cẩn thận. Dưới 13 K, các điểm của bảng không phải là số đo. Ba nhà khoa học lấy một công thức của Peter Debye và chỉnh nó cho khớp với những điểm đo đầu tiên, ở 14 K và cao hơn một chút. Trong công thức ấy đã có sẵn luỹ thừa bậc ba. Vậy @fig:low-cold-end cho thấy điều họ *giả định*. Nó không kiểm tra quy tắc cho tinh thể này. Phép kiểm tra đến từ những chất khác, mà người ta đã đo xuống đến 1 K và thấp hơn nữa. Đồng là một trong số đó, và lát nữa ta sẽ gặp nó.

Vì sao lại là bậc ba? @fig:low-cold-atoms có bức tranh. Trong tinh thể, nguyên tử nào cũng bám vào các nguyên tử bên cạnh, nên không nguyên tử nào rung một mình được. Cả tinh thể rung thành sóng. Sóng ngắn thì rung nhanh, và rung nhanh thì chỉ nhận những gói năng lượng lớn. Trong cái lạnh không kiếm đâu ra gói lớn. Vậy chỉ còn lại các sóng dài.

::: figure fig:low-cold-atoms {fig=p3-05-cold-atoms width=1}
Một hàng nguyên tử ở hai nhiệt độ. Trong tinh thể ấm có cả sóng ngắn chạy, và các nguyên tử cạnh nhau rung ngược chiều nhau. Trong tinh thể lạnh chỉ còn sóng dài, và các nguyên tử cạnh nhau chuyển động cùng nhau. Biên độ được vẽ lớn hơn thật rất nhiều.
:::

Có bao nhiêu sóng dài? Giảm nhiệt độ đi một nửa thì sóng ngắn nhất còn hoạt động dài gấp đôi. Một cái hộp có chỗ cho sóng dài 1 theo cả ba hướng thì chứa số sóng dài 2 ít hơn $2^3 = 8$ lần. Vậy số sóng còn lại để nhận năng lượng ít đi tám lần. Đó là luỹ thừa bậc ba, và số 3 là số chiều của không gian. Ở tập P6, điều này sẽ thành một chứng minh. Ở đây nó là một bức tranh cho ra con số đúng.

Có quy tắc này rồi thì entropy ở gần không kelvin rất dễ.

::: derivation der:low-cube-law-third (Entropy bằng một phần ba nhiệt dung) {lean="none: tích phân của một luỹ thừa; quy tắc cho nhiệt dung là vật lí"}
Ở gần không kelvin, đặt $C_p = aT^3$ với $a$ là một số riêng của tinh thể. Khi ấy $C_p/T = aT^2$, và theo @eq:low-area
$$ S(T) - S(0) = \int_0^T a t^2\,\mathrm{d}t = \frac{aT^3}{3} = \frac{C_p(T)}{3}. $$ {#eq:low-third}

*Hãy nhìn nó.* Thừa số $1/T$ từng nguy hiểm ở gần không. Bây giờ nó vô hại, vì $C_p$ tiến về không nhanh hơn $T$ nhiều. Bạn cũng thấy được điều này mà không cần tích phân. @fig:low-one-third đặt đường cong $aT^2$ vào một hình chữ nhật, và diện tích dưới một đường cong như thế bằng một phần ba hình chữ nhật. Hình chữ nhật rộng $T$ và cao $C_p/T$, nên diện tích của nó là $C_p$.
:::

::: figure fig:low-one-third {fig=p3-05-one-third width=0.8}
Đường cong $C_p/T$ ở gần không kelvin, đặt trong một hình chữ nhật. Hình chữ nhật có diện tích $C_p$, và một phần ba của nó nằm dưới đường cong.
:::

::: example ex:low-start (Bốn kelvin đầu tiên)
Ở 4 K, benzoic acid có $C_p = 0{,}1242$ J/(mol K). Một phần ba của nó là
$$ S(\qty{4}{K}) - S(\qty{0}{K}) = \tfrac{1}{3} \times \qty{0.1242}{J/(mol K)} = \qty{0.0414}{J/(mol K)}. $$
Bảng có 0,0414. *Một phép chia, và xong phần từ không đến 4 K.* Ở 10 K, một phần ba của 1,923 là 0,641, còn bảng có 0,645. Ở đó quy tắc bắt đầu lệch.
:::

Vậy một nhà khoa học xuống được đến 13 K thì không cần đi sâu hơn. Chị đo một giá trị $C_p$ cho tốt, lấy khoảng một phần ba của nó, và bắt đầu cộng từ đó.

## Kim loại thì khác {#sec:low-metals}

Kim loại còn một kho chứa nhiệt thứ hai. Các electron tự do của nó cũng nhận năng lượng, và phần của chúng chỉ giảm theo luỹ thừa bậc nhất của $T$:
$$ C_p = \gamma T + aT^3. $$ {#eq:low-metal}

Ở nhiệt độ phòng, bạn không nhận ra phần của electron. Ở gần không kelvin thì chúng thắng, vì $T$ giảm chậm hơn $T^3$. @fig:low-metal cho thấy điều ấy với đồng. Chia cho $T$ rồi vẽ theo $T^2$, bạn được một đường thẳng. Nó không đi qua không. Chỗ nó cắt cạnh trái, bạn đọc được $\gamma$.

::: figure fig:low-metal {fig=p3-05-metal-has-a-line width=1}
Đồng từ 1 K đến 6 K. Nét đứt là phần mà mạng tinh thể sẽ cho nếu không có electron. Các chấm là giá trị trong bảng của [@nsrds1968].
:::

Từ các giá trị ở 1 K và 2 K, bạn tìm được $\gamma = 0{,}70$ mJ/(mol K²) và $a = 0{,}047$ mJ/(mol K⁴). Ở 3,8 K, hai phần bằng nhau. Thấp hơn nữa thì đồng là một tinh thể mà nhiệt nằm chủ yếu trong các electron. Nếu dùng quy tắc một phần ba cho kim loại, bạn sẽ được số nhỏ quá. @exr:low-metal có quy tắc đúng.

## Định luật thứ ba {#sec:low-third-law}

Bây giờ đến cái góc cuối cùng. Tổng bắt đầu ở 0 K. Ở đó ta viết gì?

$C_p$ tiến về không, nên diện tích cũng tiến về không. Nhưng @eq:low-area chỉ cho các hiệu. Một tinh thể vẫn có thể còn một ít entropy ở 0 K mà không bộ đốt nóng nào làm lộ ra. Muốn trả lời, bạn phải bỏ bộ đốt nóng lại và ngồi đếm. Bạn đã biết $S = k_\mathrm{B}\ln W$. Ở 0 K, tinh thể có năng lượng thấp nhất mà nó có thể có. Nếu nó hoàn hảo thì nguyên tử nào cũng ngồi đúng chỗ, và chỉ có một cách để làm như thế. $W = 1$, và $\ln 1 = 0$.

Đó là **định luật thứ ba của nhiệt động lực học**, và nó là một câu ngắn.

::: law law:low-third-law (Định luật thứ ba của nhiệt động lực học) {lean="none: một định luật của thiên nhiên"}
Entropy của một tinh thể hoàn hảo tiến về không khi $T$ tiến về 0 K.
:::

Vậy ta viết số không, và tổng trở thành chính entropy. Vì thế một cái bảng có thể cho $S$ chứ không chỉ cho $\Delta S$. Không chất nào được ai chọn cho một số không, như các đơn chất trong bảng nhiệt. Tất cả đều có chung một điểm xuất phát, và thiên nhiên đã chọn nó.

Bạn đã gặp định luật này ở tập P2 (@law:why-third-law). Ở đây ta phải nhìn nó kĩ hơn, vì nó nói đến ba điều.

Nó nói *số không cho tất cả*. Hai tinh thể hoàn hảo có cùng entropy ở 0 K, nên ở đó khi tinh thể này biến thành tinh thể kia thì $\Delta S = 0$. Điều này kiểm tra được, và phần tiếp theo của chương sẽ làm việc ấy.

Nó nói *hoàn hảo*. Một tinh thể còn sót lại một lựa chọn thì không có $W = 1$. @sec:low-ice-rest mở đầu bằng một tinh thể như thế.

Và nó nói *tiến về*. Có ai đến được đó không?

## Bạn không bao giờ đến nơi {#sec:low-never}

Làm lạnh một vật bằng cách nào khi chẳng còn gì lạnh hơn để áp vào nó? Năm 1924, William Giauque chỉ ra rằng một nam châm làm được việc ấy, và năm 1933 ông đã làm với một muối của gadolinium [@giauque1949]. Các nguyên tử của nó là những nam châm nhỏ.

@fig:low-steps có ý tưởng này. Khi không có từ trường, các nam châm nhỏ chỉ về mọi hướng. Trong từ trường mạnh, chúng xếp thẳng hàng, nên ở cùng nhiệt độ thì muối có ít entropy hơn. Thế là có hai đường cong. Trước hết bạn bật từ trường, và nhiệt đi ra vào helium lỏng. Đó là bước đi xuống. Rồi bạn tách muối khỏi mọi thứ và tắt từ trường. Không có nhiệt ra vào, nên entropy giữ nguyên, và muối lạnh đi. Đó là bước sang trái.

::: figure fig:low-steps {fig=p3-05-never-at-zero width=1}
Các bậc đi về phía không, cho một muối mô hình mà các nam châm nhỏ có hai hướng. Mỗi cặp bước làm nhiệt độ giảm một nửa. Hai đường cong kết thúc ở cùng một điểm, nên cầu thang không bao giờ tới được đó.
:::

Hai đường cong kết thúc ở cùng một điểm, vì định luật thứ ba là thế. Vậy các bậc cứ nhỏ dần, nhỏ dần. Ở @fig:low-steps, mỗi cặp bước làm nhiệt độ giảm một nửa: 1, một nửa, một phần tư, một phần tám. Bạn muốn đi tiếp bao lâu cũng được, và không bao giờ có số không. *Chưa ai làm lạnh được vật gì xuống 0 K, và theo định luật này thì sẽ không ai làm được.* Hai giáo sư ở Leiden đã xuống đến 0,004 K bằng cách ấy [@giauque1949].

Nếu hai đường cong kết thúc ở hai điểm khác nhau thì một bước cuối sẽ dẫn thẳng đến không. Vậy định luật này và cầu thang không có bậc cuối là hai mặt của cùng một điều.

::: check chk:low-continue
1. @fig:low-check-curve có những điểm đo đầu tiên của một tinh thể và bốn cách đi tiếp về không. Cách nào đúng với một tinh thể không có electron tự do?
2. Một tinh thể có $C_p = 0{,}60$ J/(mol K) ở 6 K. $C_p$ ở 3 K và $S$ ở 6 K là bao nhiêu?
3. Có người nói: "Họ không đo ở dưới 13 K, vậy cả cái bảng là đoán mò." Bạn trả lời thế nào? Hãy dùng một con số.
4. Vì sao định luật thứ ba nói "tinh thể hoàn hảo" mà không nói "chất"?
5. Bảng ghi 167,59 J/(mol K), và các tác giả cho biết sai số là 0,1 J/(mol K). Trong năm chữ số, họ biết những chữ số nào, và những chữ số nào chỉ được in ra?
:::

::: figure fig:low-check-curve {fig=p3-05-check-continue-the-curve width=1}
Cho @chk:low-continue. Các điểm là số đo. Đường nào đi tiếp đúng cách?
:::
