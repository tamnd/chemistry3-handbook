---
title: Một cái bể được rửa sạch dần
source: content/T1-chemical-engineering-principles/10-balances-in-time/02-a-tank-that-washes-out.md
source_hash: 06d5ac42
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bể có 100 L nước muối, với 2 kg muối ở trong. Bạn mở vòi, và nước sạch chảy vào, mỗi phút 5 L. Ở phía bên kia cũng chảy ra đúng chừng ấy. Một máy khuấy quay đều. Bao lâu thì bể sạch?

"Hai mươi phút," bạn của bạn nói. "Bể có 100 L, mỗi phút vào 5 L. Sau 20 phút thì toàn bộ là nước mới." Nghe hay đấy. Sai ở đâu?

::: figure fig:tim-stirred-tank {fig=t1-10-stirred-tank width=1}
Máy khuấy giữ cho muối ở đâu cũng như nhau. Vì vậy một lít đi ra có đúng bằng số muối của một lít ở lại. Nước sạch cũng chảy ra, dù nó vừa mới vào.
:::

## Cái đi ra giống cái ở lại {#sec:tim-stirred}

Sai ở cái máy khuấy. Nước mới không lịch sự đứng chờ sau nước cũ cho đến khi nước cũ đi hết. Nó trộn ngay với nước cũ, và một phần của nó lại đi ra cùng lít kế tiếp (@fig:tim-stirred-tank).

Vậy ta hãy nói rõ mình giả thiết những gì. *Bể được khuấy đều*: mọi lít trong bể có cùng nồng độ $c$, và thứ chảy ra cũng có nồng độ $c$ ấy. Và *bể giữ nguyên thể tích* $V$: nước ra bằng nước vào. Khi đó phép cân bằng của *muối* rất ngắn. Đi vào: không có gì, vì nước mới là nước sạch. Đi ra: $\dot V c$. Đang chứa: $V c$. Vậy
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = 0 - \dot V c . $$ {#eq:tim-wash}

Hãy đọc nó trước khi giải. Càng nhiều muối thì muối đi càng nhanh. Càng ít muối thì phần còn lại càng lâu. Trong phút đầu, 5 trong 100 lít chảy ra, nên một phần hai mươi số muối đi theo. Trong phút thứ hai, một phần hai mươi của *chỗ còn lại* ra đi. Không bao giờ là tất cả.

Bạn muốn tận mắt thấy điều này mà không cần giải tích? Hãy đi từng bước năm phút, với các con số của đường cong chính xác:

| Thời gian, min | 0 | 5 | 10 | 15 | 20 | 40 | 60 | 80 |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Muối trong bể, g | 2000 | 1558 | 1213 | 945 | 736 | 271 | 100 | 37 |
| Phần so với lúc đầu | 100 % | 78 % | 61 % | 47 % | 37 % | 14 % | 5,0 % | 1,8 % |

Cứ năm phút, 22 phần trăm của chỗ đang có đi mất: $2000 \to 1558$, $1558 \to 1213$, $1213 \to 945$. Thời gian bằng nhau, *phần* bằng nhau. Bạn đã biết điều này từ nguyên tử phóng xạ và phản ứng bậc nhất. Không phải ngẫu nhiên. Mỗi hạt muối có cùng cơ hội nằm trong lít kế tiếp, cũng như mỗi nguyên tử có cùng cơ hội phân rã.

::: figure fig:tim-equal-shares {fig=t1-10-equal-shares width=1}
Muối trong bể cứ mười lăm phút một lần. Ở mỗi bước, 53 phần trăm của chỗ đang có đi mất. Phần đậm của mỗi cột là phần ở lại.
:::

## Thời gian lưu trung bình {#sec:tim-mean-time}

Trong @eq:tim-wash có hai con số của cái bể, và chỉ thương của chúng là quan trọng. Thương ấy là một thời gian, và nó cho biết cái bể lớn bằng *bao nhiêu phút dòng chảy*.

::: definition def:tim-mean-time (Thời gian lưu trung bình) {lean="none: một định nghĩa, không có gì phải chứng minh"}
Lượng chứa của một cái bể, chia cho dòng chảy qua bể, là **thời gian lưu trung bình** trong bể:
$$ \tau = \frac{V}{\dot V} , \qquad \text{hay} \qquad \tau = \frac{m}{\dot m} . $$ {#eq:tim-tau}
:::

Với cái bể của ta, đó là $100/5 = 20$ min. Vậy bạn của bạn không tính sai. Hai mươi phút là một con số có thật của cái bể này. Đó là thời gian mà *tính trung bình* một giọt nước ở lại trong bể. Có giọt ra đi sau một phút, có giọt sau một giờ vẫn còn. Nhưng đó không phải là lúc bể sạch.

::: theorem thm:tim-washout (Rửa sạch dần một bể khuấy đều)
Một cái bể được khuấy đều và giữ nguyên thể tích. Nước sạch chảy vào. Lúc đầu nồng độ là $c_0$. Khi đó
$$ c = c_0\,\mathrm{e}^{-t/\tau} , \qquad \tau = \frac{V}{\dot V} . $$ {#eq:tim-washout}
:::

::: lean thm:tim-washout
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng sổ cân bằng của muối và đường cong ở @eq:tim-washout nói cùng một điều ở mọi thời điểm kể từ lúc đầu. Vậy không có đường cong nào khác làm được như thế. Việc bể được khuấy đều và giữ nguyên thể tích thì đưa vào làm giả thiết.
:::

*Vì sao như vậy?* Chia @eq:tim-wash cho $V$. Bạn được $\mathrm{d}c/\mathrm{d}t = -c/\tau$. Đây là quy tắc của phản ứng bậc nhất với $k = 1/\tau$, và Tập F1 đã giải nó trong năm bước (@der:req-first). Bạn cũng có thể kiểm tra bằng cách thay ngược vào. Độ dốc của $c_0\,\mathrm{e}^{-t/\tau}$ là $-\frac{1}{\tau}\,c_0\,\mathrm{e}^{-t/\tau}$, tức là $-c/\tau$, đúng như phép cân bằng đòi hỏi. Còn tại $t = 0$ nó cho $c_0$. Không đường cong nào khác làm được cả hai việc (@der:req-one-solution).

::: figure fig:tim-washout-curve {fig=t1-10-washout-curve width=1}
Đường cong của cái bể. Nếu muối cứ đi nhanh như ở thời điểm đầu tiên thì sau một thời gian lưu trung bình nó sẽ hết sạch, ở chân của đường thẳng. Thật ra vẫn còn 37 phần trăm.
:::

::: example ex:tim-washout (Khi nào bể sạch?)
*Sau 20 phút còn bao nhiêu muối?* Đó là một thời gian lưu trung bình: $\mathrm{e}^{-1} = 0{,}368$. Trong 2000 g, vẫn còn 736 g trong bể. Bạn của bạn hẳn sẽ ngạc nhiên.

*Còn sau một giờ?* Ba lần thời gian lưu trung bình: $\mathrm{e}^{-3} = 0{,}050$, vậy còn 100 g.

*Khi nào chỉ còn 1 phần trăm?* Ta hỏi thời gian:
$$ t = \tau \ln 100 = \qty{20}{min} \times \qty{4.61}{} = \qty{92}{min} . $$

*Tốn bao nhiêu nước?* $92 \times 5 = 460$ L. Hơn bốn lần rưỡi cái bể.

*Kiểm tra bằng một phép cân bằng ta chưa dùng.* Sau 92 phút, 1980 g muối phải đã ra đi trong 460 L nước. Tính trung bình là 4,3 g trong một lít. Lúc đầu là 20 g/L, lúc cuối là 0,2. Trung bình 4,3 là một con số hợp lí nằm giữa chúng.
:::

Hãy thuộc lòng hai cặp số, và bạn tính nhẩm được gần hết các bài kiểu này: *sau một thời gian lưu trung bình còn 37 phần trăm, sau ba lần còn 5 phần trăm*. Để còn một nửa, bạn cần 0,69 lần thời gian lưu trung bình, ở đây là 14 phút.

::: figure fig:tim-washout-slider {fig=t1-10-washout-slider width=1 interactive=tim-washout-slider}
Bạn đặt thể tích và dòng chảy. Bể lớn hơn thì đường cong dài ra, dòng lớn hơn thì đường cong ngắn lại. Điều gì xảy ra nếu bạn tăng cả hai lên gấp đôi?
:::

Trên giấy có thang logarit, đường cong trở thành đường thẳng (@fig:tim-straight-on-log-paper). Khi bạn có số liệu đo được, đây là phép thử tốt nhất. Nếu các điểm nằm trên một đường thẳng thì bể được khuấy đều. Nếu không, có chuyện gì khác đang xảy ra.

::: figure fig:tim-straight-on-log-paper {fig=t1-10-straight-on-log-paper width=1}
Vẫn cái bể ấy, với thang logarit ở bên trái. Mỗi bậc đi xuống bằng một phần mười của bậc trước, và bậc nào cũng mất 46 phút.
:::

## Từng bước hay chảy đều {#sec:tim-steps-or-smooth}

::: example ex:tim-steps-or-smooth (Mười xô hay một ống nước)
Bạn muốn xả sạch cái bể ấy, và bạn có 200 L nước sạch. Có hai cách.

*(a) Từng bước.* Bạn múc 20 L ra, đổ 20 L nước sạch vào rồi khuấy. Bạn làm như vậy mười lần.

*(b) Cho chảy.* 200 L từ từ chảy vào trong khi 200 L chảy ra.

*Từng bước:* mỗi lần, bốn phần năm số muối ở lại. Sau mười lần
$$ \qty{0.8}{}^{10} = \qty{0.107}{} , $$
tức là 10,7 phần trăm.

*Cho chảy:* 200 L là hai lần thời gian lưu trung bình:
$$ \mathrm{e}^{-2} = \qty{0.135}{} , $$
tức là 13,5 phần trăm.

Với cùng lượng nước, mấy cái xô thắng. Vì sao? Xô đầu tiên bạn múc ra không có chút nước mới nào. Còn khi cho chảy, một ít nước mới ra đi ngay lập tức.

*Và một phép kiểm tra.* Hãy lấy các bước ngày càng nhỏ, chẳng hạn 100 lần 2 L: $0{,}98^{100} = 0{,}133$. Vậy các bước tiến dần tới dòng chảy đều, đúng như phải thế.
:::

Bạn đã gặp cách thứ nhất rồi. Trong Chương 5, một vòng tuần hoàn mỗi vòng bỏ đi một phần năm số nước, và muối cũ vơi đi đúng theo kiểu này. Vòng tuần hoàn và cái bể là anh em họ.

Còn nếu bạn đổ được cạn cái bể trước khi đổ đầy lại thì sao? Khi ấy một lần đổ đầy đã gần như đủ. Máy rửa bát làm như vậy. Người tráng cốc ba lần với ít nước, thay vì một lần với nhiều nước, cũng làm như vậy. Khi muốn rửa sạch một thứ, máy khuấy không giúp gì cho bạn.

## Khi máy khuấy không với tới mọi chỗ {#sec:tim-dead-corner}

Bể thật có các góc. Trong @fig:tim-not-stirred, một phần năm cái bể nằm sau một vách ngăn, và máy khuấy hầu như không với tới đó. Đường cong của dòng ra sẽ thế nào?

::: figure fig:tim-not-stirred {fig=t1-10-not-stirred width=1}
Một cái bể có góc chết 20 L. Trên thang logarit, lúc đầu dòng ra giảm *nhanh hơn* so với bể tốt, rồi mãi không chịu hết.
:::

Lúc đầu muối giảm nhanh hơn bạn nghĩ, vì dòng chảy chỉ rửa 80 L chứ không phải 100. Sau nửa giờ bạn sẽ nghĩ: "tốt rồi, sắp xong." Nhưng cái góc trả muối của nó ra rất chậm, mỗi phút một ít. Theo phép tính của chúng tôi, sau một giờ dòng ra còn 6 phần trăm, trông gần giống bể tốt với 5 phần trăm. Nhưng hãy nhìn vào trong: 13 phần trăm số muối vẫn còn trong bể, vì chúng nằm trong góc. Người chỉ đo ở đường ra thì không thấy chúng.

Một đường cong có cái đuôi dài như thế là một bức thư gửi từ trong lòng bể. Tập T6 chỉ cách đọc bức thư ấy. Ở đây bạn chỉ cần lời nhắc này: *$\mathrm{e}^{-t/\tau}$ đúng cho một bể được khuấy đều, và chưa ai hứa với bạn rằng bể của bạn là như vậy*.

::: figure fig:tim-check-mean-time {fig=t1-10-check-mean-time width=1}
Câu hỏi tự kiểm tra. Một chất màu được rửa dần ra khỏi hồ bơi, và người ta đo nồng độ của nó. Thời gian lưu trung bình là bao nhiêu? Hãy tìm bằng hai cách.
:::

::: check chk:tim-washout
1. Trả lời câu hỏi của @fig:tim-check-mean-time.
2. Hồ bơi trong hình có 60 m³ nước. Dòng chảy qua bộ lọc của nó là bao nhiêu?
3. Một cái bể có thời gian lưu trung bình 2 h. Bao lâu thì chỉ còn một phần nghìn số muối?
4. Bạn tăng gấp đôi cả thể tích *và* dòng chảy. Đường cong thay đổi thế nào, và tiền nước thay đổi thế nào?
:::
