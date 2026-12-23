---
title: Hai chất cùng quan trọng
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/04-two-partners-that-both-matter.md
source_hash: 3b85adb2
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười hai cái tách và mười cái đĩa ở trên bàn, và có người mang chúng đi từng đôi một. Sau năm đôi còn bảy tách và năm đĩa. Sau chín đôi còn ba tách và một đĩa. Lần nào hai hàng cũng ngắn đi cùng một số. Vì vậy *hiệu* của chúng vẫn là hai, từ đôi đầu tiên đến đôi cuối cùng.

Điều này mở ra trường hợp không chất nào dư nhiều. Có hai thứ thay đổi, nhưng chúng bị buộc vào nhau. Bạn chỉ cần một trong hai.

## Logarit của một tỉ số {#sec:fad-quotient}

Lại lấy $\ce{A + B -> P}$ với $r = k[\ce{A}][\ce{B}]$. Gọi $D = [\ce{B}]_0 - [\ce{A}]_0$ là lượng B còn lại lúc cuối. Sách vở giải bài này bằng cách tách phân số thành tổng, nhưng có một lối ngắn hơn. Đừng hỏi A giảm như thế nào. Hãy hỏi *tỉ số* của hai chất thay đổi như thế nào.

::: derivation der:fad-two-partners (Hai chất với một hiệu) {lean="none: đạo hàm của hai logarit"}
Trong mỗi giây, cả hai chất mất đi như nhau, là $r$. Vậy
$$ \frac{\mathrm{d}\ln[\ce{B}]}{\mathrm{d}t} = -\frac{r}{[\ce{B}]} = -k[\ce{A}], \qquad \frac{\mathrm{d}\ln[\ce{A}]}{\mathrm{d}t} = -\frac{r}{[\ce{A}]} = -k[\ce{B}]. $$
Logarit của A giảm theo lượng B, và ngược lại. Lấy dòng thứ nhất trừ dòng thứ hai:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\ln\frac{[\ce{B}]}{[\ce{A}]} = k\left([\ce{B}] - [\ce{A}]\right) = kD. $$
Vế phải là hiệu số, và hiệu số thì không thay đổi. Vậy logarit của tỉ số tăng với tốc độ không đổi:
$$ \ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + k\left([\ce{B}]_0 - [\ce{A}]_0\right)t. $$ {#eq:fad-two-partners}
:::

::: figure fig:fad-two-that-both-matter {fig=p4-02-two-that-both-matter width=1}
Bên trái, A và B giảm cạnh nhau, và khoảng cách giữa chúng không đổi. Bên phải, logarit của tỉ số là một đường thẳng. Tính cho 0,020 và 0,030 mol/L với $k$ = 0,50 L/(mol s).
:::

Muốn có riêng A, hãy dùng $[\ce{B}] = [\ce{A}] + D$ rồi giải ra:
$$ [\ce{A}] = \frac{D}{\dfrac{[\ce{B}]_0}{[\ce{A}]_0}\,e^{kDt} - 1}. $$ {#eq:fad-scarce}

::: example ex:fad-unequal (B nhiều hơn một chút)
A bắt đầu ở 0,0200 mol/L và B ở 0,0240, với $k$ = 0,50 L/(mol s). Khi nào thì một nửa A đã hết?

*Tính đúng.* Lúc ấy A có 0,0100 và B có 0,0140 mol/L. Tỉ số lúc đầu là 1,20 và bây giờ là 1,40. Vậy $\ln(1{,}40/1{,}20) = 0{,}154$, và $kD = 0{,}50 \times 0{,}0040 = 0{,}0020$ 1/s. Thời gian là $0{,}154/0{,}0020 = 77$ s.

*Như thể B dư nhiều:* $\ln 2/(k[\ce{B}]_0) = 0{,}693/0{,}0120 = 58$ s. Ngắn hơn hẳn.

*Như thể hai chất bằng nhau:* $1/(k[\ce{A}]_0) = 1/0{,}0100 = 100$ s. Quá dài.

Trong hai tấm thẻ đơn giản, không tấm nào cho câu trả lời. Sự thật nằm ở giữa chúng, và lúc nào cũng vậy.
:::

## Hai đầu của định luật {#sec:fad-two-ends}

Một định luật tốt phải trả lại những gì bạn đã biết từ trước. Định luật này có làm được không?

*B nhiều hơn hẳn.* Khi đó $D$ gần bằng $[\ce{B}]_0$, và B hầu như không nhúc nhích. Đường thẳng nói $\ln([\ce{A}]_0/[\ce{A}]) = k[\ce{B}]_0 t$, và đó là bậc một trong @sec:one-partner-in-excess.

*Lượng bằng nhau.* Khi đó $D = 0$, tỉ số mãi mãi bằng 1, và định luật nói $0 = 0$. Ta đã gặp chuyện này rồi: định luật của các luỹ thừa cũng im lặng như vậy ở bậc một. Hãy đến gần chỗ đó, và nó cho $1/[\ce{A}] = 1/[\ce{A}]_0 + kt$. Đó là bậc hai ở P2.

Vậy cùng một hỗn hợp trượt từ bậc hai sang bậc một khi bạn thêm B. Với chu kì bán huỷ đầu tiên của A, bạn nói được điều đó trong một dòng. Với $m = [\ce{B}]_0/[\ce{A}]_0$,
$$ k[\ce{B}]_0\,t_{1/2} = \frac{\ln(2 - 1/m)}{1 - 1/m}. $$ {#eq:fad-scarce-half}

| $m$ | 1 | 1,2 | 1,5 | 2 | 3 | 5 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $k[\ce{B}]_0\,t_{1/2}$ | 1 | 0,925 | 0,863 | 0,811 | 0,766 | 0,735 | 0,713 | 0,695 |
| chu kì thứ hai chia cho thứ nhất | 2 | 1,63 | 1,41 | 1,26 | 1,15 | 1,08 | 1,04 | 1,00 |

Hàng thứ nhất đi từ 1 xuống đến 0,693 và không bao giờ rời khỏi lối hẹp này. Vậy muốn đoán nhanh, hãy lấy 0,8 chia cho $k[\ce{B}]_0$. Bạn không bao giờ sai quá 20 phần trăm.

::: figure fig:fad-scarce-partner {fig=p4-02-scarce-partner width=1}
Chất ít là A, với lượng B gấp 1, 1,5, 3 và 100 lần. Thời gian được đếm bằng $1/(k[\ce{B}]_0)$. Mọi đường cong bắt đầu với cùng một độ dốc. Khi hai lượng bằng nhau thì phần đuôi dài, vì B cũng trở nên khan hiếm.
:::

Bây giờ hãy nhìn hàng cuối và nhớ lại @sec:fad-half-lives. Khi B gấp 1,5 lần, hai chu kì bán huỷ có tỉ lệ 1 với 1,41. Quy tắc hai nửa nói: bậc 3/2! Nói thế là sai. Phương trình tốc độ có bậc một theo A và bậc một theo B, và trong nó không có ba phần hai nào cả. Phép thử bằng chu kì bán huỷ được làm ra cho *một* chất mất dần. Khi có hai chất, nó chỉ công bằng nếu chất kia đứng yên hoặc giảm cùng nhịp.

::: pitfall pit:fad-half-order-from-a-mixture (Một bậc thật ra chỉ là một hỗn hợp)
Một đường cong trơn cho một bậc nằm đâu đó giữa một và hai với mọi hỗn hợp không bằng nhau mà cũng không dư nhiều. Trước khi tin một bậc lẻ, hãy viết ra bạn đã cho vào bao nhiêu mỗi chất. Nếu là "gần như nhau", hãy chạy lại với một chất dư nhiều, hoặc với hai lượng đúng bằng nhau.
:::

::: figure fig:fad-log-of-a-ratio {fig=p4-02-log-of-a-ratio width=1}
Một lần chạy với B gấp 1,5 lần, thử theo ba cách. Logarit của A thoải dần và một chia cho A dốc dần, nên không đường nào theo đường đứt nét của nó. Logarit của B chia cho A thì theo. Kết quả tính toán.
:::

## Khi một lượt lấy đi hai phân tử {#sec:fad-two-for-one}

Nếu phương trình là $\ce{A + 2B -> P}$ thì B giảm nhanh gấp đôi. Khi đó hiệu đứng yên là $[\ce{B}] - 2[\ce{A}]$. Cách làm vẫn thế, chỉ thêm một thừa số, và độ dốc của logarit là $k([\ce{B}]_0 - 2[\ce{A}]_0)$. Bạn không cần một công thức mới. Hãy viết ra mỗi chất mất bao nhiêu trong một lượt, tìm tổ hợp không thay đổi, rồi làm tiếp.

::: check chk:two-partners-that-both-matter
1. A bắt đầu ở 0,010 và B ở 0,014 mol/L. Khi A còn 0,002 thì B ở đâu?
2. Với một lần chạy có hai chất mà không chất nào dư nhiều, bạn đặt gì lên trục đứng? Độ dốc là gì?
3. @fig:fad-check-mixture cho thấy một lần chạy với hai chất. Chất nào ít hơn? Lúc đầu chất kia nhiều gấp bao nhiêu lần?
4. Có người trộn hai lượng "đúng bằng nhau" và sai 2 phần trăm. Điều đó có làm hỏng đồ thị của $1/[\ce{A}]$ trong hai chu kì bán huỷ đầu tiên không?
:::

::: figure fig:fad-check-mixture {fig=p4-02-check-mixture width=0.8}
Cho câu hỏi 3 của phần kiểm tra. Hai chất phản ứng với nhau một đổi một.
:::

Bây giờ bạn có một định luật cho một chất, một mẹo cho hai chất, và một định luật cho hai chất. Đã đến lúc đứng trước một phản ứng chưa ai biết và chọn cách làm.
