---
title: Xuống dốc với một cây bút chì
source: content/Q2-computational-chemistry/04-finding-the-minimum/02-downhill-with-a-pencil.md
source_hash: "63ab3171"
translator: agent:vi-2026-12
reviewed_by: ""
---

Phân tử thật là một chỗ tồi để học đi. Nước đã có chín con số, và không ai vẽ nổi một vùng đất có chín hướng. Vì vậy ta lấy một vùng đất có hai hướng. Nó vừa một trang giấy, mỗi độ cao của nó là một tổng ngắn, và bạn đi trên đó được bằng bút chì. Bạn sẽ học quy tắc xuống dốc lâu đời nhất, và thấy nó mắc kẹt ở đâu.

## Một vùng đất để tập {#sec:min-test-surface}

Năm 1979, K. Müller và L. D. Brown nghĩ ra một mặt để thử phương pháp của mình [@pal2024]. Nó không phải là phân tử nào cả. Hai toạ độ $x$ và $y$ không có đơn vị, và độ cao cũng không. Nhưng nó có những thứ mà một mặt thật vẫn có: thung lũng, đèo và những sườn dốc chạy xiên. Bốn mảnh được cộng lại:
$$ E(x, y) = \sum_{k=1}^{4} A_k\, \mathrm{e}^{a_k (x-x_k)^2 + b_k (x-x_k)(y-y_k) + c_k (y-y_k)^2}. $$ {#eq:min-muller-brown}

| Mảnh | $A$ | $a$ | $b$ | $c$ | $x_k$ | $y_k$ | Nó là gì |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | −200 | −1 | 0 | −10 | 1 | 0 | một chỗ trũng ở dưới bên phải |
| 2 | −100 | −1 | 0 | −10 | 0 | 0,5 | một chỗ trũng ở giữa |
| 3 | −170 | −6,5 | 11 | −6,5 | −0,5 | 1,5 | một chỗ trũng dài, nằm xiên, ở trên bên trái |
| 4 | 15 | 0,7 | 0,6 | 0,7 | −1 | 1 | một bức tường cao dần ra phía ngoài |

::: figure fig:min-map {fig=q2-04-map-of-the-test-surface width=1}
Mặt thử vẽ thành bản đồ. Các đường nối những chỗ có cùng độ cao. Có ba thung lũng, và giữa chúng là hai con đèo.
:::

::: example ex:min-three-valleys (Ba thung lũng, hai con đèo)
*Những chỗ bằng phẳng của mặt trong @fig:min-map nằm ở đâu, và thung lũng nào thấp nhất?*

Chúng tôi để một chương trình đi tìm, với các độ dốc bằng không đến tám chữ số.

| Chỗ | $x$ | $y$ | Độ cao |
| --- | ---: | ---: | ---: |
| thung lũng bên trái | −0,558 | 1,442 | −146,70 |
| thung lũng bên phải | 0,623 | 0,028 | −108,17 |
| thung lũng ở giữa | −0,050 | 0,467 | −80,77 |
| đèo cao, từ trái sang giữa | −0,822 | 0,624 | −40,66 |
| đèo thấp, từ giữa sang phải | 0,212 | 0,293 | −72,25 |

*Kiểm tra một chỗ bằng máy tính cầm tay.* Ở thung lũng bên trái, các mảnh 1 và 2 gần như bằng không, vì chúng ở xa. Mảnh 3 có $x - x_3 = -0{,}058$ và $y - y_3 = -0{,}058$, nên số mũ của nó là $-6{,}5 \times 0{,}0034 + 11 \times 0{,}0034 - 6{,}5 \times 0{,}0034 = -0{,}007$. Nó cho $-170 \times 0{,}993 = -168{,}8$. Mảnh 4 cho chừng $+22$. Tổng gần bằng −147.

*So sánh.* Thung lũng bên trái thấp nhất. Thung lũng ở giữa chỉ cách thung lũng bên phải một con đèo cao hơn nó 8,5. Hãy nhớ ngọn đồi nhỏ này. Nó sẽ đưa người đi bộ sang nhầm phía.
:::

Bạn nhìn một cái là thấy cả tấm bản đồ. Người đi bộ thì không. Ở mỗi chỗ, cô nhận được ba con số: độ cao, độ dốc theo $x$ và độ dốc theo $y$.

::: figure fig:min-surface-in-space {fig=q2-04-test-surface-in-space width=1 interactive=test-surface-in-space}
Cũng mặt ấy trong không gian. Trên màn hình, bạn xoay được nó và nhìn vào các thung lũng từ mọi phía.
:::

## Tự tay bước một bước {#sec:min-one-step}

Độ dốc là một mũi tên nhỏ trên bản đồ. Nó chỉ về phía mặt đất lên nhanh nhất. Vậy hướng ngược lại xuống nhanh nhất, và quy tắc đầu tiên tự hiện ra.

::: law law:min-steepest (Bước theo độ dốc) {lean="none: một quy tắc cho chuyến đi; đoạn đầu rất nhỏ của nó đi xuống thì suy ra từ độ dốc"}
Hãy đi ngược với độ dốc. Cho bước dài bằng độ dốc nhân với một thừa số $t$ do bạn chọn:
$$ \mathbf s = -t\,\mathbf g. $$ {#eq:min-steepest}
Chỗ nào đất dốc thì bước dài, chỗ nào đất bằng thì bước ngắn.
:::

::: example ex:min-pencil (Ba bước với một cây bút chì)
*Xuất phát ở (−1,00; 0,80) với thừa số 0,0002. Sau ba bước, bạn ở đâu?*

*Độ dốc ở chỗ xuất phát.* Chương trình cho độ cao −64,63 và các độ dốc $g_x = 46{,}3$ và $g_y = -148{,}8$. Mặt đất cao lên theo $x$ và thấp xuống theo $y$.

*Đoán.* Bước ấy sẽ đi về phía nào: sang trái và lên phía trên của bản đồ, hay sang phải và xuống phía dưới?

*Bước 1.* Nhân cả hai độ dốc với −0,0002:
$$ s_x = \qty{-0.0002}{} \times \qty{46.3}{} = \qty{-0.0093}{}, \qquad s_y = \qty{-0.0002}{} \times (\qty{-148.8}{}) = +\qty{0.0298}{}. $$
Bạn đứng ở (−1,0093; 0,8298). Đó là đi lên trên bản đồ và đi xuống trên mặt đất.

*Độ cao phải thay đổi thế nào?* Với một bước nhỏ, thay đổi của độ cao là độ dốc nhân với bước, cộng qua cả hai hướng: $46{,}3 \times (-0{,}0093) + (-148{,}8) \times 0{,}0298 = -4{,}9$. Chương trình cho −69,43 ở chỗ mới, tức là thấp hơn 4,8. Quy tắc đã giữ gần trọn lời hứa.

*Bước 2 và 3.* Cứ thế đi tiếp, mỗi lần dùng các độ dốc của chỗ mới.

| Bước | $x$ | $y$ | Độ cao | $g_x$ | $g_y$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | −1,0000 | 0,8000 | −64,63 | 46,3 | −148,8 |
| 1 | −1,0093 | 0,8298 | −69,43 | 28,2 | −149,2 |
| 2 | −1,0149 | 0,8596 | −73,93 | 6,3 | −143,8 |
| 3 | −1,0162 | 0,8884 | −77,94 | −15,9 | −135,0 |

*Hãy nhìn lại.* Ba bước, và bạn đã xuống thấp hơn 13. Thung lũng còn thấp hơn 69 nữa. Nếu cứ đi thế này thì cần bao nhiêu bước? Hãy viết ra một con số. Lát nữa chương trình sẽ cho bạn biết.
:::

::: figure fig:min-three-steps {fig=q2-04-three-steps-by-hand width=1}
Ba bước của @ex:min-pencil trên một mẩu bản đồ phóng to. Mỗi bước vuông góc với đường cùng độ cao nơi nó bắt đầu.
:::

## Quy tắc viết thành chương trình {#sec:min-fixed-program}

Giờ hãy giao việc này cho máy. Viết bằng lời, quy tắc rất ngắn.

::: algorithm alg:min-steepest (Xuống dốc với một thừa số cố định)
1. Tính độ cao và độ dốc ở chỗ bạn đứng.
2. Nếu độ dốc nhỏ hơn một cái mốc bạn đã đặt, hãy dừng. Bạn đang ở một chỗ bằng phẳng.
3. Đi một đoạn $-t\,\mathbf g$.
4. Bắt đầu lại từ quy tắc 1. Sau một số bước định trước thì bỏ cuộc và nói rõ như thế.
:::

Chương trình cần một vùng đất và một người đi bộ. Vùng đất là @eq:min-muller-brown cùng với các độ dốc của nó. `At` đi qua bốn mảnh và cộng những gì mỗi mảnh đóng góp.

```go file=examples/Q2/surface/surface.go region=surface
// A hill is height * exp(a*u*u + b*u*v + c*v*v), with u = x - x0 and v = y - y0.
// With a height below zero it is a hollow.
type hill struct{ height, a, b, c, x0, y0 float64 }

var hills = []hill{
    {-200, -1, 0, -10, 1, 0},
    {-100, -1, 0, -10, 0, 0.5},
    {-170, -6.5, 11, -6.5, -0.5, 1.5},
    {15, 0.7, 0.6, 0.7, -1, 1},
}

// At gives the height of the land at a place, and the two slopes there.
func At(p Place) (height float64, slope Place) {
    for _, h := range hills {
        u, v := p.X-h.x0, p.Y-h.y0
        part := h.height * math.Exp(h.a*u*u+h.b*u*v+h.c*v*v)
        height += part
        slope.X += part * (2*h.a*u + h.b*v)
        slope.Y += part * (h.b*u + 2*h.c*v)
    }
    return height, slope
}
```

Hãy so `slope.X` với giải tích của bạn. Độ dốc của $\mathrm{e}^{q}$ là $\mathrm{e}^{q}$ nhân với độ dốc của $q$, và ở đây độ dốc của số mũ theo $x$ là $2au + bv$. Một `Place` giữ hai con số, và cũng loại cặp số ấy dùng được cho một độ dốc và cho một bước.

Người đi bộ chính là @alg:min-steepest, từng dòng một. `Small` là 0,001.

```go file=examples/Q2/walk/walk.go region=fixed
// Fixed goes downhill. Each step is the slope times a factor that never changes.
func Fixed(p place, factor float64, most int) (path []place, settled bool) {
    path = append(path, p)
    for len(path) <= most {
        _, slope := surface.At(p)
        if slope.Long() < Small {
            return path, true
        }
        p = p.Plus(slope.Times(-factor))
        path = append(path, p)
    }
    return path, false
}
```

Toàn bộ chương trình nằm trong các thư mục `examples/Q2/surface`, `examples/Q2/walk` và `examples/Q2/cmd/04-three-walks` của kho lưu trữ của cuốn sách này. Nó bắt đầu bằng ba bước của bạn.

```text
$ go run ./Q2/cmd/04-three-walks
Fixed factor 0.0002 from (-1.00, 0.80)
step       x       y   height  slope x  slope y
   0 -1.0000  0.8000   -64.63     46.3   -148.8
   1 -1.0093  0.8298   -69.43     28.2   -149.2
   2 -1.0149  0.8596   -73.93      6.3   -143.8
   3 -1.0162  0.8884   -77.94    -15.9   -135.0
```

Bảng của bạn và bảng của chương trình phải khớp nhau. Và câu trả lời cho câu hỏi ở cuối @ex:min-pencil là 160. Nếu bạn đã viết 20 thì nhiều người cũng đoán như bạn. Phần lớn trong 160 bước ấy bé tí. Gần thung lũng, độ dốc nhỏ, nên quy tắc đi những bước nhỏ đúng vào lúc một người vội chỉ muốn cho xong.

## Một bước được phép dài bao nhiêu? {#sec:min-how-long}

Vậy sao không lấy thừa số lớn hơn? Hãy thử từ một chỗ khác, (−0,75; 0,80), với tám thừa số. Đoán trước đã: điều gì xảy ra nếu 0,0002 thành 0,0004, và nếu nó là 0,0008?

```text
Fixed factor from (-0.75, 0.80), at most 1000 steps
0.00010  319 steps
0.00020  157 steps
0.00030  103 steps
0.00040   76 steps
0.00045   67 steps
0.00050  not settled
0.00060  not settled
0.00080  not settled
```

Lúc đầu mọi chuyện đúng như mong đợi: thừa số gấp đôi, số bước còn một nửa. Rồi đến một bức tường. Giữa 0,00045 và 0,00050, chuyến đi không còn kết thúc được nữa (@fig:min-steps-against-factor).

::: figure fig:min-steps-against-factor {fig=q2-04-steps-against-factor width=1}
Số bước theo thừa số, đi từ (−0,75; 0,80). Đến đường nét đứt là hết. Bên phải đường ấy, không chuyến đi nào đứng yên lại.
:::

Bức tường ấy từ đâu ra? Hãy đứng gần đáy một thung lũng có dạng parabol. Nếu độ cong của nó là $b$ và bạn cách đáy một đoạn $u$ thì độ dốc là $bu$. Quy tắc đưa bạn đến
$$ u_\text{mới} = u - t\,b\,u = (1 - tb)\,u. $$ {#eq:min-one-factor}
Bước nào cũng nhân khoảng cách của bạn với cùng một số, $1 - tb$. Nếu số ấy là 0,5 thì mỗi lần khoảng cách còn một nửa. Nếu nó là −0,5 thì bạn sang phía bên kia, nhưng chỉ còn nửa khoảng cách. Còn nếu nó là −1,1 thì bạn nhảy sang phía bên kia và đứng *xa hơn* trước.

::: example ex:min-step-too-long (Bức tường ở đâu?)
*Thung lũng bên trái có độ cong 4068 theo chiều ngang và 410 theo chiều dọc. Thừa số nào thì quá lớn? Và vì sao chuyến đi cần nhiều bước đến thế?*

*Theo chiều ngang thung lũng.* Số $1 - tb$ phải nằm giữa −1 và 1, nên $tb$ phải nhỏ hơn 2:
$$ t < \frac{2}{4068} = \qty{0.00049}{}. $$
Đó là bức tường. Thừa số 0,00045 nằm dưới nó một chút, còn 0,00050 nằm trên một chút.

*Theo chiều dọc thung lũng.* Lấy $t = 0{,}0002$. Ở đây mỗi bước nhân khoảng cách với $1 - 0{,}0002 \times 410 = 0{,}918$. Mỗi bước bạn bớt được 8 phần trăm quãng đường.

*Thế là bao nhiêu bước?* Độ dốc phải giảm từ khoảng 130 xuống 0,001, tức là giảm 130 000 lần. Từ $0{,}918^n = 1/130\,000$ suy ra $n = \ln 130\,000 / 0{,}0856 = 138$. Chương trình đếm được 157, vì đoạn đầu của đường đi chưa phải là một parabol.

*So sánh.* Phía dốc đứng định ra thừa số lớn nhất, còn phía thoải lại cần một thừa số lớn. Bạn không thể chiều cả hai. Tỉ số của hai độ cong, ở đây là mười, quyết định chuyến đi dài bao nhiêu.
:::

::: figure fig:min-to-and-fro {fig=q2-04-to-and-fro width=1}
Đoạn cuối của hai chuyến đi trong thung lũng bên trái, phóng to. Với 0,0002, chuyến đi bò dọc theo đáy và đến nơi. Với 0,0006, nó nhảy từ bên này sang bên kia, và các cú nhảy lớn dần cho đến khi không đổi nữa.
:::

::: figure fig:min-choose-the-step {fig=q2-04-choose-the-step width=1 interactive=choose-the-step}
Ba chuyến đi từ cùng một chỗ xuất phát với các thừa số 0,0001, 0,0004 và 0,0006. Trên màn hình, bạn tự chọn thừa số.
:::

Mười là một tỉ số còn hiền. Trong một phân tử thật, một liên kết bị kéo giãn đẩy trả mạnh hơn một liên kết bị xoắn hàng trăm lần. Khi ấy chuyến đi với một thừa số cố định mất hàng nghìn bước, và bước nào cũng tốn trọn một phép tính.

## Nhìn dọc theo đường {#sec:min-search}

Có một cách sửa không cần ý tưởng mới. Đừng tin thừa số, hãy thử nó. Bước một bước dài và tính độ cao ở đó. Nếu bạn không xuống thấp hơn, hãy lấy nửa bước rồi thử lại (@fig:min-search).

::: figure fig:min-search {fig=q2-04-search-along-the-line width=1}
Độ cao dọc theo hướng của độ dốc từ (−0,74; 1,17), chỗ mà chuyến đi từ (−1,00; 0,80) đứng sau bốn bước. Lần thử đầu đi quá xa và kết thúc cao hơn chỗ xuất phát. Lần thử thứ hai, dài bằng nửa, thì được nhận.
:::

Từ (−1,00; 0,80), chuyến đi này cần 53 bước thay vì 160, và nó không đâm vào bức tường. Nhưng nó không miễn phí. Mỗi lần thử dọc đường cũng tốn một phép tính, và trong thung lũng dài nó vẫn nhảy qua nhảy lại. Rắc rối nằm ở hướng đi, và không độ dài nào sửa được một hướng tồi. Độ dốc chỉ *ngang* qua thung lũng, còn ngôi làng nằm *dọc* theo thung lũng.

::: check chk:min-downhill
1. Bạn đứng ở một chỗ có các độ dốc $g_x = -20$ và $g_y = 5$. Với thừa số 0,001, quy tắc đưa bạn đi đâu?
2. Ở đó, mặt đất lên nhanh nhất theo hướng nào, và theo hướng nào thì nó không lên chút nào?
3. Một cái bát có độ cong 500 theo mọi hướng. Thừa số nào đưa bạn xuống đáy chỉ trong một bước? Từ thừa số nào trở đi thì bạn không bao giờ đến nơi?
4. @fig:min-check-crawl cho thấy ba chuyến đi với các thừa số 0,0001, 0,0004 và 0,0006. Chuyến nào là chuyến nào?
:::

::: figure fig:min-check-crawl {fig=q2-04-check-crawl-or-jump width=1}
Ba chuyến đi từ cùng một chỗ xuất phát. Chỉ có thừa số là khác nhau.
:::
