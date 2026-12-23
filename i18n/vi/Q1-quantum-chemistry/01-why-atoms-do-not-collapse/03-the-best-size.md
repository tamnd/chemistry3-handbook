---
title: Kích thước tốt nhất
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/03-the-best-size.md
source_hash: bb4aa54d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cho electron lại gần hơn. Nó được lợi năng lượng nhờ lực hút, và phải trả tiền cho căn phòng nhỏ hơn. Ta cần hai cột số và tổng của chúng.

## Hai khoản, một tổng {#sec:col-two-costs}

Năng lượng của lực hút là $-e^2/(4\pi\varepsilon_0 r)$, tức $-1440/r$ tính bằng electronvolt khi $r$ tính bằng picômét. Giá của căn phòng là $38\,100/r^2$. Tổng của hai khoản là
$$ E(r) \approx \frac{\hbar^2}{2m_\mathrm{e}r^2} - \frac{e^2}{4\pi\varepsilon_0 r}. $$ {#eq:col-sum}

::: example ex:col-five-rooms (Năm căn phòng đặt cạnh nhau)
Lấy một căn phòng 53 pm, hai căn nhỏ hơn và hai căn lớn hơn. Ta tính cái giá, lực hút và tổng.

| $r$, pm | giá, eV | lực hút, eV | tổng, eV |
| ---: | ---: | ---: | ---: |
| 13,2 | 217,7 | −108,8 | +108,8 |
| 26,5 | 54,4 | −54,4 | 0,0 |
| 52,9 | 13,6 | −27,2 | −13,6 |
| 105,8 | 3,4 | −13,6 | −10,2 |
| 211,7 | 0,9 | −6,8 | −6,0 |

Đi từ hàng cuối lên hàng thứ ba, lực hút cho nhiều hơn số mà căn phòng đòi. Từ hàng thứ ba lên hàng thứ hai, căn phòng đòi thêm 41 eV, mà lực hút chỉ cho 27 eV. Bước này lỗ.
:::

::: figure fig:col-five-rooms {fig=q1-01-five-rooms-table width=1}
Năm căn phòng, vẽ bằng cột. Màu đỏ đi lên, là phần phải trả. Màu lục đi xuống, là phần được lợi. Dấu gạch là tổng.
:::

Cứ mỗi lần căn phòng thu còn một nửa, lực hút gấp đôi, còn cái giá gấp bốn. Cái gì mỗi lần tăng gấp bốn thì sớm muộn cũng vượt cái chỉ tăng gấp đôi. Lúc đầu lực hút mạnh đến đâu cũng vậy. *Ở gần hạt nhân, cái giá luôn thắng.* Ở xa thì lực hút luôn thắng, vẫn vì lí do ấy đọc theo chiều ngược lại. Vậy ở đâu đó giữa hai đầu phải có một chỗ tốt nhất (@fig:col-two-costs).

::: figure fig:col-two-costs {fig=q1-01-two-costs-one-sum width=1}
Hai khoản và tổng của chúng cho hydrogen. Tổng có một điểm thấp nhất, ở 52,9 pm và −13,6 eV.
:::

Đây là lời giải cho điều khó hiểu ở đầu chương. Electron dừng lại không phải vì có gì đẩy nó ra. Nó dừng vì từ chỗ tốt nhất, bước nào cũng cần thêm năng lượng, dù vào hay ra, mà không ai cho nó năng lượng ấy. Cũng vì thế nó không phát ra ánh sáng: photon cần năng lượng, mà bên dưới không còn chỗ nào để rơi xuống. Trong @fig:col-ball, bạn có thể kéo kích thước ra khỏi chỗ tốt nhất.

::: figure fig:col-ball {fig=q1-01-ball-in-the-cost-valley width=1 interactive=ball-in-the-cost-valley}
Hãy kéo kích thước ra khỏi chỗ tốt nhất. Ở phía trong, cái giá tăng nhanh hơn phần lực hút cho. Ở phía ngoài, phần lực hút cho mất đi nhanh hơn cái giá giảm.
:::

## Điểm thấp nhất, tính chính xác {#sec:col-lowest-place}

Trong bảng, bạn chỉ dò tìm được điểm thấp nhất. Có đạo hàm thì bạn tính được nó. F1 có đủ những gì bạn cần: tại điểm thấp nhất, độ dốc bằng không (@sec:slo-flat).

::: derivation der:col-best-size (Kích thước của nguyên tử hydrogen) {lean="none: cực tiểu của A/r^2 - B/r với r dương, sơ cấp; đầu vào là một ước lượng"}
Viết $A = \hbar^2/(2m_\mathrm{e})$ và $B = e^2/(4\pi\varepsilon_0)$, khi đó $E = A r^{-2} - B r^{-1}$. Quy tắc đạo hàm của luỹ thừa cho độ dốc
$$ \frac{\mathrm{d}E}{\mathrm{d}r} = -\frac{2A}{r^3} + \frac{B}{r^2} = \frac{B}{r^3}\left(r - \frac{2A}{B}\right). $$
Với $r$ nhỏ, dấu ngoặc âm, và năng lượng giảm khi đi ra. Với $r$ lớn, nó dương. Độ dốc chỉ bằng không ở một chỗ:
$$ r = \frac{2A}{B} = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2} = a_0. $$ {#eq:col-a-zero}
Thay giá trị này vào năng lượng. Cái giá là $A/r^2 = B^2/(4A)$, còn lực hút là $-B/r = -B^2/(2A)$. Vậy
$$ E = -\frac{B^2}{4A} = -\frac{m_\mathrm{e}}{2\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2. $$ {#eq:col-best-energy}
:::

Giờ đến các con số. $r = 2 \times 38\,100/1440 = 52{,}9$ pm, và $E = -1440^2/(4 \times 38\,100) = -13{,}6$ eV. Độ dài này là *bán kính Bohr* $a_0$. P1 đã gặp nó như vòng tròn thứ nhất của Bohr. Ở đây nó không phải là vòng tròn. Nó là kích thước mà tại đó tổng của hai khoản nhỏ nhất.

::: figure fig:col-slope-zero {fig=q1-01-slope-is-zero-here width=0.8}
Độ dốc của tổng. Ở gần hạt nhân nó âm và dốc đứng, nó qua số không ở 52,9 pm, rồi từ đó trở đi vẫn nhỏ.
:::

Bạn cũng làm được mà không cần đạo hàm. Mẹo ở đây là viết thành một bình phương đủ, và @exr:col-without-derivative dẫn bạn đi từng bước.

## Hãy nhìn kết quả {#sec:col-what-came-out}

::: law law:col-half (Tại điểm thấp nhất) {lean="none: suy ra từ độ dốc của tổng, ở phần chữ phía trên"}
Tại điểm thấp nhất của @eq:col-sum, năng lượng chuyển động là $+13{,}6$ eV, năng lượng của lực hút là $-27{,}2$ eV, và tổng là $-13{,}6$ eV. Ba số ấy theo tỉ lệ $+1$, $-2$, $-1$.
:::

::: figure fig:col-half {fig=q1-01-half-and-minus-one width=0.7}
Ba năng lượng tại điểm thấp nhất. Tổng bằng một nửa năng lượng của lực hút, và bằng năng lượng chuyển động mang dấu trừ.
:::

Tỉ lệ này đến từ các luỹ thừa chứ không đến từ các con số. Khi cái giá đi theo $1/r^2$ và lực hút đi theo $1/r$, điểm thấp nhất luôn có tỉ lệ ấy. Lí thuyết chính xác vẫn giữ nó, cho mọi nguyên tử, và cho mọi phân tử ở hình dạng tốt nhất của nó. Đó là *định lí virial*, và Chương 10 cần đến nó để nói liên kết làm bằng gì. Từ giờ đến đó, hãy nhớ một điều: khi electron bị giữ chặt hơn, năng lượng chuyển động của nó *tăng lên*.

::: figure fig:col-constants {fig=q1-01-constants-in-the-size width=0.85}
Hằng số nào làm nguyên tử lớn lên, hằng số nào làm nó nhỏ đi. Tất cả đều có mặt trong @eq:col-a-zero.
:::

Hãy xem các hằng số trong @eq:col-a-zero (@fig:col-constants). Điện tích lớn hơn thì hút mạnh hơn, và nguyên tử co lại. Electron nặng hơn thì trả ít hơn cho căn phòng, và nguyên tử cũng co lại. Còn $\hbar$ thì ở trên tử số, và được bình phương. Nếu $\hbar$ bằng không, phòng nhỏ chẳng tốn gì, và nguyên tử có kích thước bằng không. Vậy các nguyên tử trong cái ghế của bạn có kích thước *vì* $\hbar$ khác không. Hằng số còn thiếu ở Mục 1 đã tìm ra, và nó làm được điều ta muốn: từ một điện tích và một khối lượng, nó tạo ra một độ dài.

::: figure fig:col-if-planck {fig=q1-01-if-planck-were-larger width=1 interactive=if-planck-were-larger}
Hãy thay đổi hằng số Planck hoặc khối lượng electron. Nguyên tử lớn bao nhiêu, và nó giữ electron chặt đến đâu?
:::

## Có đúng không? {#sec:col-is-it-right}

Năng lượng thì thử được. Ánh sáng của hydrogen đã cho ta biết cần bao nhiêu để lấy electron ra khỏi mức thấp nhất: 13,598 eV. Con số này đến từ các bước sóng, và trong đó không có gì của tổng mà ta vừa tính. Ta tìm được 13,606 (@fig:col-found-measured). Phần dư nhỏ 0,007 eV có lí do của nó, và bạn sẽ tìm ra ở mục sau.

::: figure fig:col-found-measured {fig=q1-01-measured-against-found width=0.85}
Năng lượng cần để tách electron ra khỏi hydrogen. Ở trên là cả thang đo. Ở dưới là chính chỗ ấy, phóng to 500 lần.
:::

Kích thước thì khó thử hơn. Nguyên tử không có mép để bạn đặt thước vào. Nhưng trong phân tử, hai nguyên tử hydrogen cách nhau 74 pm, tính từ hạt nhân đến hạt nhân, và khoảng này đã đo được. Quanh mỗi hạt nhân là một đám mây cỡ 53 pm thì rất hợp với số ấy. Nguyên tử lớn hơn hay nhỏ hơn mười lần thì không hợp.

Có một câu hỏi bạn nên hỏi lúc này, và nó không dễ chịu. Ta đã nói "chừng" mấy lần. Căn phòng rộng "chừng" $r$, và sóng dài nhất thì lấy "đúng một vòng". Làm sao một tổng sơ sài như thế cho ra 13,6, mà không phải 5 hay 40? Một phần câu trả lời là may mắn, và Mục 5 nói rõ phần nào.

::: check chk:the-best-size
1. Vì sao ở gần hạt nhân cái giá luôn thắng, dù lực hút mạnh đến đâu?
2. Ở 80 pm, cái giá, lực hút và tổng là bao nhiêu? Hãy dùng 38 100 và 1440.
3. @fig:col-check-lowest vẽ tổng cho một nguyên tử không phải hydrogen. Hãy đọc kích thước và năng lượng tại điểm thấp nhất.
4. Electron trong nguyên tử hydrogen có năng lượng $-13{,}6$ eV. Năng lượng chuyển động của nó trung bình là bao nhiêu?
:::

::: figure fig:col-check-lowest {fig=q1-01-check-lowest-place width=0.8}
Dùng cho câu 3 của phần tự kiểm tra. Tổng của hai khoản cho một nguyên tử chưa biết tên, có một electron.
:::

Một tổng, một nguyên tử. Trong tổng ấy có một điện tích và một khối lượng, và cả hai đều thay đổi được.
