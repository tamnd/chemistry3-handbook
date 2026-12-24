---
title: Đi xuống dốc
source: content/F5-programming-and-data-for-chemists/05-fitting/02-walk-downhill.md
source_hash: 02f8c75c
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đứng trên một ngọn đồi trong sương mù dày đặc và muốn xuống hồ. Bạn không thấy hồ đâu. Nhưng bàn chân bạn cảm được mặt đất dốc về phía nào. Thế là bạn bước một bước về phía ấy, lại dò, rồi bước bước tiếp theo. Chương trình khớp đường cong cũng chỉ làm có thế. Trước hết, chúng ta phải cho nó một ngọn đồi.

## Một con số cho cả đồ thị {#sec:cur-one-number}

Bốn số đo của một phẩm màu đang phai: 1,0; 0,6; 0,4 và 0,2, sau 0, 1, 2 và 3 phút. Chúng được bịa ra, và là số tròn để bạn tính tay được. Chúng ta giữ cố định điểm đầu ở 1, nên mô hình chỉ có một số chưa biết: $f(t) = \mathrm{e}^{-kt}$.

Giả sử $k = 0{,}3$ mỗi phút. Khi đó đường cong có các độ cao 1; 0,741; 0,549 và 0,407. Cả bốn đều quá cao hoặc vừa đúng. Hãy đo xem mỗi điểm nằm cao hơn đường cong bao nhiêu: 0; −0,141; −0,149; −0,207. Bình phương các độ lệch này rồi cộng lại. Dấu trừ mất đi, độ lệch lớn nặng hơn độ lệch nhỏ rất nhiều, và tổng là 0,0846. Đó là một con số cho cả đồ thị.

::: figure fig:cur-squares {fig=f5-05-squares-to-a-number width=1}
Từ bốn điểm và một đường cong đến một con số. Cạnh của mỗi hình vuông dài bằng độ lệch, và $S$ là diện tích của tất cả các hình vuông cộng lại.
:::

::: definition def:cur-sum-of-squares (Tổng bình phương) {lean="none: một định nghĩa, không có gì để chứng minh"}
Với các điểm $(t_i, y_i)$ và một mô hình $f$ có số $k$, độ lệch của một điểm là $r_i = y_i - f(t_i)$, và *tổng bình phương* là

$$ S(k) = \sum_i r_i^2 . $$

$k$ tốt nhất là giá trị cho $S$ nhỏ nhất. Nếu mô hình có nhiều số, $S$ phụ thuộc vào tất cả các số ấy.
:::

P4 cũng dùng tổng này và nói vì sao bình phương là lựa chọn tốt (@def:hon-sum-of-squares). Ở F3, nó dùng cho đường thẳng. Bây giờ hãy tính nó cho những giá trị $k$ khác:

| $k$ tính bằng 1/min | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,8 | 1,0 |
| -- | --: | --: | --: | --: | --: | --: | --: |
| $S$ | 0,243 | 0,085 | 0,018 | 0,002 | 0,014 | 0,074 | 0,146 |

Kia là ngọn đồi, và kia là cái hồ, ở gần 0,5.

::: figure fig:cur-sum-against-k {fig=f5-05-sum-against-k width=1}
Tổng bình phương ứng với từng $k$. Bảy chấm là bảng ở trên. Thung lũng dốc đứng ở bên trái và thoai thoải ở bên phải.
:::

Sao không tính cả bảng mỗi lần rồi lấy số nhỏ nhất? Với một số chưa biết, cách ấy chạy tốt, và chẳng ai phải ngượng vì nó. Với hai số chưa biết, bảng có hai chiều, và 100 giá trị cho mỗi số thành 10 000 tổng. Với bốn số chưa biết thì là một trăm triệu. Một cuộc đi chỉ cần năm bước.

## Một bước {#sec:cur-one-step}

Bạn đứng ở $k = 0{,}3$. Bạn đi về phía nào, và đi bao xa?

Hãy hỏi từng điểm xem nó muốn gì. Điểm ở $t = 3$ nằm thấp hơn đường cong 0,207, nên nó mong đường cong thấp xuống. Khi $k$ tăng, đường cong ở đó có đi xuống không? Có, và chúng ta biết nhanh đến đâu. Độ dốc của $\mathrm{e}^{-kt}$ theo $k$ là $-t\,\mathrm{e}^{-kt}$, và ở $t = 3$ đó là $-3 \times 0{,}407 = -1{,}220$. Chúng ta gọi số này là $J_i$, mỗi điểm một số. Bây giờ cứ coi như độ dốc giữ nguyên trong cả bước. Khi đó, bước $\Delta k = -0{,}207/{-1{,}220} = 0{,}17$ sẽ đưa đường cong xuống đúng điểm này.

Điểm ở $t = 1$ mong điều khác: $-0{,}141/{-0{,}741} = 0{,}19$. Điểm ở $t = 2$ xin 0,14. Còn điểm ở $t = 0$ chẳng xin gì, vì ở đó đường cong bằng 1 với mọi $k$. Không thể chiều tất cả, nên chúng ta tìm bước nào để lại tổng bình phương nhỏ nhất.

::: derivation der:cur-one-step (Bước đi khi chỉ $k$ là chưa biết) {lean="none: cùng phép hoàn thành bình phương như khi tìm đường thẳng tốt nhất ở F3"}
Sau bước $\Delta$, ở điểm $i$ đường cong đã dịch đi khoảng $J_i \Delta$. Độ lệch trước đó là $r_i$, bây giờ là $r_i - J_i\Delta$. Tổng bình phương mới là

$$ S(\Delta) = \sum_i (r_i - J_i \Delta)^2 = \sum_i r_i^2 - 2\Delta \sum_i J_i r_i + \Delta^2 \sum_i J_i^2 . $$

Đây là một parabol theo $\Delta$. Số đứng trước $\Delta^2$ là một tổng bình phương, nên parabol quay bề lõm lên trên, và độ dốc của parabol là $-2\sum J_i r_i + 2\Delta \sum J_i^2$. Ở điểm thấp nhất, độ dốc bằng không. Vậy

$$ \Delta = \frac{\sum_i J_i r_i}{\sum_i J_i^2}. $$ {#eq:cur-step}

Bước này đúng hẳn nếu mô hình là đường thẳng theo $k$. Với một đường cong, nó chỉ là một dự đoán tốt, nên sau mỗi bước chúng ta lại nhìn lại.
:::

Hãy đọc phân số này từ ngoài vào. Ở trên, mỗi điểm bỏ phiếu bằng độ lệch của mình, và lá phiếu nặng nếu đường cong làm được gì đó cho điểm ấy. Ở dưới là tất cả những gì đường cong làm được. Nếu ở các điểm đường cong chẳng làm được gì, số ở dưới gần bằng không. Hãy nhớ điều này. Nó sẽ gây rắc rối.

::: figure fig:cur-slope-at-the-place {fig=f5-05-slope-at-the-place width=1}
Thung lũng, và parabol mà chương trình tin vào khi nó đứng ở 0,3. Nó nhảy đến điểm thấp nhất của parabol rồi nhìn lại.
:::

## Hai bước bằng tay {#sec:cur-two-steps}

Bạn cần bút chì, máy tính bỏ túi và khoảng mười phút. Hãy kẻ năm cột.

| $t$ | đường cong | độ lệch $r$ | độ dốc $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 1,000 | 0 | 0 | 0 | 0 |
| 1 | 0,741 | −0,141 | −0,741 | 0,104 | 0,549 |
| 2 | 0,549 | −0,149 | −1,098 | 0,163 | 1,205 |
| 3 | 0,407 | −0,207 | −1,220 | 0,252 | 1,488 |
| tổng | | | | 0,520 | 3,241 |

Bước đi là $0{,}520/3{,}241 = 0{,}160$, và chỗ đứng mới là $k = 0{,}460$. Tổng bình phương giảm từ 0,0846 xuống 0,0036. Làm lại lần nữa ở chỗ mới.

| $t$ | đường cong | độ lệch $r$ | độ dốc $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 1,000 | 0 | 0 | 0 | 0 |
| 1 | 0,631 | −0,031 | −0,631 | 0,020 | 0,398 |
| 2 | 0,398 | 0,002 | −0,797 | −0,001 | 0,635 |
| 3 | 0,251 | −0,051 | −0,754 | 0,039 | 0,569 |
| tổng | | | | 0,057 | 1,601 |

Bước này là $0{,}057/1{,}601 = 0{,}036$, và bạn đang ở $k = 0{,}496$. Bước thứ ba chỉ nhích 0,001. Bạn đã đến nơi.

::: figure fig:cur-two-steps {fig=f5-05-two-steps-by-hand width=1}
Hai bước trong một hình: đường cong lúc trước, sau bước thứ nhất và sau bước thứ hai. Các mũi tên là độ lệch.
:::

Bây giờ hãy nhìn lại bảng thứ nhất và quên hoá học đi. Có một danh sách độ dốc và một danh sách độ lệch. Bạn đã nhân chúng từng cặp, cộng lại, rồi chia cho tổng các bình phương. Việc đó máy làm được.

::: algorithm alg:cur-fit (Khớp bằng cách đi từng bước xuống dốc)
1. Bắt đầu ở những số mà người dùng đưa cho. Tính các độ lệch và tổng bình phương $S$ của chúng.
2. Với mỗi số của mô hình, tìm xem ở từng điểm đường cong dâng lên nhanh đến đâu khi số ấy tăng. Đó là các độ dốc.
3. Tìm bước đi cho mỗi số: độ dốc nhân độ lệch, chia cho độ dốc nhân độ dốc. Chỉ dùng phần độ dốc mà các số khác không làm thay được.
4. Bước đi. Nếu ở đó $S$ lớn hơn lúc trước, hãy quay lại và chỉ đi nửa bước, rồi một phần tư bước, cứ thế tiếp tục.
5. Ở chỗ mới, làm lại từ quy tắc 2.
6. Dừng khi $S$ không nhỏ đi nữa, hoặc dừng sau 200 bước với một thông báo.
:::

*Phép khớp phi tuyến* làm theo những quy tắc như vậy. Nó có tên ấy vì đường cong không phải là đường thẳng *theo các số của nó*, và cũng vì lẽ đó mà một bước là chưa đủ. Bản thân đường cong trông cong đến đâu cũng được. Một mô hình như $a + bt + ct^2$ vẫn tuyến tính theo $a$, $b$ và $c$, và bước đầu tiên đưa nó về đến nơi.

::: definition def:cur-nonlinear-fit (Phép khớp phi tuyến) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phép khớp phi tuyến** tìm các số của mô hình từng bước một, vì mô hình không phải là đường thẳng theo ít nhất một trong các số ấy. Nó cần một chỗ để bắt đầu, và mỗi bước dùng độ dốc của đường cong ở chỗ nó đang đứng.
:::

## Bước đi thành chương trình {#sec:cur-the-step}

Hàm `Share` là phân số ở @eq:cur-step. Nó nhận hai danh sách dài bằng nhau và cho biết phải lấy danh sách `a` bao nhiêu lần để đến gần danh sách `r` nhất.

```go file=examples/F5/fit/fit.go region=share
// Share says how often to take the list a to come as close to the list r as it can.
func Share(a, r []float64) float64 {
    above, below := 0.0, 0.0
    for i := range a {
        above = above + a[i]*r[i]
        below = below + a[i]*a[i]
    }
    if below == 0 {
        return 0 // no point feels this number
    }
    return above / below
}
```

Hãy đi qua nó với bảng đầu tiên của bạn. `a` có các độ dốc 0; −0,741; −1,098; −1,220, còn `r` có các độ lệch. Sau vòng cuối, `above` là 0,520 và `below` là 3,241, và hàm trả về 0,160. Câu hỏi trước dòng cuối có mặt ở đó vì không ai chia được cho không.

Đến lượt mô hình. Mô hình cũng là một hàm, và nó nhận các số của mình trong danh sách `p`: `p[0]` là độ cao, `p[1]` là hằng số $k$. Hàm thứ hai cho độ dốc $-t\,\mathrm{e}^{-kt}$ ở mọi thời điểm.

```go file=examples/F5/cmd/05-walk/main.go region=model
func fading(p []float64, t float64) float64 {
    return p[0] * math.Exp(-p[1]*t)
}

// slopeK says for each time how fast the curve rises when k grows.
func slopeK(p, t []float64) []float64 {
    slope := []float64{}
    for i := range t {
        slope = append(slope, -t[i]*fading(p, t[i]))
    }
    return slope
}
```

Chúng ta muốn khớp nhiều mô hình chứ không chỉ mô hình này. Vì vậy, package nhận mô hình như một đối số, giống như nhận một số hay một đoạn chữ. Trong Go, có thể trao một hàm đi như thế, và một kiểu hàm có thể có tên:

```go file=examples/F5/fit/fit.go region=model
// Model gives the height of a curve at x, when the numbers of the curve are p.
type Model func(p []float64, x float64) float64
```

Từ giờ, mọi hàm nhận một danh sách cùng một số và trả về một số đều là `Model`, và `fading` là một trong số đó. Hai hàm cần đến nó là `Misses` và `Sum`. Ở bên trong chúng, mô hình có tên ngắn là `f`, và `f(p, x[i])` hỏi độ cao của mô hình ở một điểm.

```go file=examples/F5/fit/fit.go region=sum
// Misses gives for each point how far it lies above the curve.
func Misses(f Model, p, x, y []float64) []float64 {
    r := []float64{}
    for i := range x {
        r = append(r, y[i]-f(p, x[i]))
    }
    return r
}

// Sum gives the sum of the squares of all misses.
func Sum(f Model, p, x, y []float64) float64 {
    s := 0.0
    for _, r := range Misses(f, p, x, y) {
        s = s + r*r
    }
    return s
}
```

Và đây là chính cuộc đi, chỉ cho $k$ mà thôi. Không thể giản dị hơn nữa. Nó đi trọn từng bước, và dừng khi $k$ nhích đi chưa đến 0,0005.

```go file=examples/F5/cmd/05-walk/main.go region=one
// walkK changes only k. It stops when k does not move any more.
func walkK(t, y []float64, k float64) {
    for n := 1; n <= 60; n++ {
        p := []float64{1, k}
        step := fit.Share(slopeK(p, t), fit.Misses(fading, p, t, y))
        if math.Abs(step) < 0.0005 {
            return
        }
        k = k + step
        fmt.Printf("%2d  k %.3f\n", n, k)
    }
}
```

Toàn bộ chương trình nằm trong các thư mục `examples/F5/fit` và `examples/F5/cmd/05-walk` của kho mã của cuốn sách này. Nó bắt đầu với bốn điểm của bạn.

```text
$ go run ./F5/cmd/05-walk
four points, only k, from 0.3
 1  k 0.460
 2  k 0.496
 3  k 0.497
```

Đó là những con số trên tờ giấy của bạn. Chương trình đâu có biết là bạn đã không cần đến nó.

## Cùng một cuộc đi từ ba chỗ {#sec:cur-three-places}

Bây giờ chúng ta làm nó hỏng. Các điểm là 21 số đo ở đầu chương, $\mathrm{e}^{-t}$ từ 0 đến 4 phút, cách nhau 0,2, không có chút sai số nào. Vậy câu trả lời đúng là 1, và cuộc đi không có gì để đổ lỗi.

::: example ex:cur-three-starts (Ba giá trị đầu cho k)
Từ 0,3, cuộc đi qua 0,635; 0,897; 0,992 rồi đến 1,000. Bốn bước, bước nào cũng gần hơn.

Từ 3, bước đầu tiên dẫn đến −0,766. $k$ âm nghĩa là một phẩm màu tự mọc ra từ hư không. Rồi cuộc đi leo trở lại: −0,486; −0,194; 0,117; 0,450; 0,769; 0,959; 0,999; 1,000. Chín bước, và nó về đến nhà.

Từ 6, bước đầu tiên dẫn đến −6,336. Các bước sau là −6,085; −5,834; −5,582, lần nào cũng nhích một phần tư đơn vị. Tất cả mất 30 bước, và nó cũng về đến nhà.
:::

Vì sao nó nhảy xa đến thế? Hãy đến $k = 6$ và nhìn các điểm như chương trình nhìn. Ở số đo thứ hai, đường cong đã rơi xuống 0,30, và ở số đo thứ tư xuống 0,03. Mọi điểm đều nằm cao hơn nó rất nhiều, và tất cả bỏ phiếu cho một $k$ nhỏ hơn hẳn. Nhưng ở đó, khi $k$ đổi thì đường cong hầu như không nhúc nhích, vì đằng nào nó cũng gần bằng không rồi. Các độ dốc $J$ bé tí. Thế là chương trình nghĩ: "Đi một đơn vị $k$ mà tôi nhích được có chừng ấy, vậy tôi cần nhiều đơn vị." Nó chia một điều mong muốn cho một số nhỏ, và bước đi là −12,3. Nó đã quên rằng trên đường đi, độ dốc sẽ lớn lên.

Còn vì sao nó trở về từng phần tư một? Ở $k = -6{,}3$, đường cong là $\mathrm{e}^{6{,}3t}$, và ở số đo cuối cùng, sau 4 phút, nó cao khoảng một trăm nghìn triệu. Một điểm này hét to đến mức không ai nghe thấy những điểm khác. Đối với nó, bước tốt nhất vào khoảng $1/t$, tức là một phần tư.

## Hai số cùng một lúc {#sec:cur-two-numbers}

Trong một lần đo thật, độ cao lúc bắt đầu cũng không biết chắc. Vì vậy mô hình có hai số, độ cao và $k$. Mặt đất bây giờ là một vùng có hai chiều, và có hai danh sách độ dốc. Với độ cao, độ dốc là $\mathrm{e}^{-kt}$, vẫn chính đường cong ấy. Với $k$, đó là $-t$ nhân độ cao nhân $\mathrm{e}^{-kt}$, như trước.

Có thể để mỗi số tự tính bước của mình không? Hãy thử với bốn điểm, ở độ cao 1 và $k = 0{,}3$. Nếu tự tính, độ cao sẽ giảm 0,134, vì đường cong nằm quá cao. Nếu tự tính, $k$ sẽ tăng 0,160, cũng vì lí do ấy. Nếu cả hai cùng làm, đường cong hạ xuống hai lần, và sau đó nó quá thấp. Giống như hai người cùng đẩy một cái xe, mỗi người đẩy trọn quãng đường còn thiếu. Cái xe chạy quá đà.

Vậy mỗi số chỉ được tính phần mà *số kia không làm được*. Quy tắc 3 của @alg:cur-fit nói như thế, và `Share` cũng làm được việc này. Nó cho biết trong độ dốc của $k$ có bao nhiêu phần của độ cao. Chúng ta lấy phần ấy ra, và phần còn lại là của riêng $k$, không của ai khác.

```go file=examples/F5/fit/fit.go region=without
// without takes out of the list a all that the list b can do as well.
func without(a, b []float64) []float64 {
    n := Share(b, a)
    rest := []float64{}
    for i := range a {
        rest = append(rest, a[i]-n*b[i])
    }
    return rest
}
```

Đây là các con số cho bốn điểm. Hai hàng đầu là độ dốc, hai hàng cuối là phần mà mỗi số có riêng cho mình.

| $t$ | 0 | 1 | 2 | 3 |
| -- | --: | --: | --: | --: |
| độ dốc theo độ cao | 1,000 | 0,741 | 0,549 | 0,407 |
| độ dốc theo $k$ | 0 | −0,741 | −1,098 | −1,220 |
| độ dốc riêng của độ cao | 1,000 | 0,364 | −0,009 | −0,213 |
| độ dốc riêng của $k$ | 0,817 | −0,135 | −0,649 | −0,887 |

Với các độ dốc riêng, `Share` cho bước −0,005 đối với độ cao và 0,158 đối với $k$. Gần như toàn bộ công việc thuộc về $k$. Mắt bạn hẳn cũng nói như vậy: điểm đầu nằm ngay trên đường cong, chỉ có đoạn đi xuống là quá chậm.

Một mô hình có nhiều số hơn thì cần làm việc này lần lượt với từng số còn lại. Hàm `own` lo chuyện đó, và nó nằm trong cùng tệp ấy. Nó nhận độ dốc của mọi số trong một `map`, với tên là vị trí của số đó. Nhờ vậy, bước đi trở nên ngắn gọn:

```go file=examples/F5/fit/fit.go region=step
// Step gives the next step of each number, from all slopes and from the misses r.
func Step(all map[int][]float64, r []float64) []float64 {
    d := []float64{}
    for j := range len(all) {
        d = append(d, Share(own(all, j), r))
    }
    return d
}
```

::: figure fig:cur-code-step {fig=f5-05-code-of-the-step width=1}
Một bước bày trên bàn: độ dốc đi vào, phần mà số kia làm được bị lấy ra, rồi đến phần độ lệch còn lại cho mỗi số. Các con số là của bốn điểm.
:::

## Giá trị đầu xấu, lần thứ hai {#sec:cur-second-bad-start}

Bây giờ chúng ta cho cả hai số cùng lên đường, trên 21 điểm không có sai số. Độ cao luôn xuất phát từ 1, tức là giá trị đúng. Chỉ có giá trị đầu của $k$ là xấu.

::: example ex:cur-lost (Cuộc đi không về đến nhà)
Từ $k = 0{,}3$, cuộc đi cần bốn bước. Từ 3, nó rơi xuống −0,960, leo qua −0,941; −0,653; 0,067 và 1,257, rồi về đến nhà sau chín bước. Còn từ 6:

```text
height from 1 and k from 6
 1  height 0.957  k -6.514
 2  height 1.19e-11  k -6.514
 3  height 1.19e-11  k -6.266
 4  height 3.13e-11  k -5.614
 5  height 3.95e-10  k -2.482
 6  height 0.000105  k 67084.103
 7  height 1  k 67084.103
```

Rồi nó dừng. Đó chính là câu trả lời ở đầu chương.
:::

Hãy đi theo nó. Sau bước đầu tiên, ở điểm cuối cùng đường cong vọt lên 10¹¹. Ở bước thứ hai, độ cao sửa chuyện này theo cách của mình, và co lại còn một phần trăm của một phần nghìn triệu. Lúc này đường cong nằm bẹp dưới sàn, rồi dựng đứng lên ở cuối, và chẳng còn gì khớp nữa. Các bước mỗi lúc một dữ dội. Bước thứ sáu ném $k$ lên 67 084. Ở đó, đường cong bằng 1 tại $t = 0$ và bằng không ở mọi số đo sau. Đổi $k$ một chút có giúp được gì không? Không. Từ 67 084 sang 67 085, không điểm nào thấy gì động đậy. Mọi độ dốc đều bằng không, nên bước đi cũng bằng không. Một bước bằng không trông giống như đã đến nơi.

Bản thân con số ấy chẳng có ý nghĩa gì. Nó sinh ra từ việc làm tròn, ở những chữ số cuối của các số có mười sáu chữ số, và một máy tính khác hay một cách giải khác cho cùng các phương trình ấy sẽ in ra một số khác. Số này là do các độ dốc ở @der:cur-one-step và hàm `own` của chúng ta, với Go 1.26.5 trên một máy chủ có bộ xử lí loại amd64. Khi chúng tôi làm cùng phép tính bằng một chương trình khác, nó cho 66 214. Chỉ có đồ thị là lúc nào cũng như nhau, và lúc nào cũng tệ.

::: figure fig:cur-walk {fig=f5-05-walk-of-the-fit width=1 interactive=walk-of-the-fit}
Hai cuộc đi từ $k = 6$ trên cùng các điểm. Khi chỉ $k$ là chưa biết, cuộc đi trở về từng phần tư một. Khi độ cao là số chưa biết thứ hai, nó lạc ở bước thứ sáu. Trên trang web, bạn tự đặt giá trị đầu và đếm các bước.
:::

## Một cuộc đi cẩn thận {#sec:cur-careful}

Cuộc đi giản dị cứ mắc đi mắc lại một lỗi. Nó vẫn tin vào parabol của mình ngay cả khi đã nhảy đi rất xa. Người cẩn thận thì nhìn xem chân mình đặt xuống đâu. Nếu chỗ đó cao hơn lúc trước, bước ấy quá dài. Vậy chỉ đi nửa bước thôi.

```go file=examples/F5/fit/fit.go region=lower
// lower makes one step. As long as the step leads uphill, it takes half of it.
func lower(f Model, p, x, y []float64, s float64) ([]float64, float64) {
    d := Step(allSlopes(f, p, x), Misses(f, p, x, y))
    for part := 1.0; part > 1e-9; part = part / 2 {
        q := []float64{}
        for j := range p {
            q = append(q, p[j]+part*d[j])
        }
        if sq := Sum(f, q, x, y); sq <= s {
            return q, sq
        }
    }
    return p, s // no part of the step leads lower
}
```

`s` là tổng bình phương ở chỗ chúng ta đang đứng. `part` là 1, rồi ½, rồi ¼. Phần đầu tiên dẫn đến một chỗ không cao hơn `s` sẽ được chọn. Hãy làm thử với $k = 6$ là số chưa biết duy nhất. Ở đó $S$ là 1,48. Bước trọn vẹn dẫn đến −6,3, nơi $S$ có 23 chữ số. Nửa bước dẫn đến −0,17, nơi $S$ là 35. Một phần tư bước dẫn đến 2,9 với $S = 0{,}80$, và số này nhỏ hơn 1,48. Thế là chương trình đến đó.

::: figure fig:cur-step-smaller {fig=f5-05-step-made-smaller width=1}
Bước đầu tiên từ $k = 6$: trọn bước, nửa bước và một phần tư bước. Một phần tư là phần đầu tiên kết thúc ở chỗ thấp hơn lúc xuất phát. Trục của $S$ là trục logarit.
:::

`allSlopes` tìm độ dốc cho mọi mô hình mà không cần công thức nào cho chúng. Nó đổi một số đi khoảng một phần triệu, lên rồi xuống, và xem ở từng điểm đường cong nhích đi bao xa. Vậy bạn chỉ cần trao cho nó mô hình, thế thôi.

Hàm `Fit` trong cùng thư mục ghép cả sáu quy tắc lại. Nó dừng khi một bước làm $S$ nhỏ đi ít hơn một phần rất bé so với độ lớn của tín hiệu. Nó còn tự đặt hai câu hỏi. Trước cuộc đi: có đủ điểm không, và với giá trị đầu, mô hình có cho một số ở từng điểm không? Ở mỗi bước: các điểm còn cảm thấy mọi số của mô hình không? Kết quả có các số trong `P`, độ không đảm bảo của chúng trong `U`, tổng bình phương cuối cùng và số bước. Đây là những gì cuộc đi cẩn thận làm được với cùng các điểm ấy và với những giá trị đầu còn tệ hơn, khi cả độ cao lẫn $k$ đều chưa biết:

```text
the careful walk
from  0.3  steps 5  height 1.0000  k 1.0000 ± 0
from    3  steps 4  height 1.0000  k 1.0000 ± 0
from    6  steps 5  height 1.0000  k 1.0000 ± 0
from   20  steps 6  height 1.0000  k 1.0000 ± 0
from  300  steps 0  height 1.0000  k 300.0000 ± 1.9e+26
number 2 of the model is 5000 now, and no point feels it; is there a better start?
```

Từ 6, bây giờ nó cần năm bước. Ngay cả 20 cũng đủ tốt. Số sau dấu ± bằng không vì các điểm không có sai số. Rồi đến hai dòng cuối. Từ 300, chương trình không đi một bước nào và trả lại bạn chính số đoán của bạn. Nhưng lần này nó có kèm lời cảnh báo. Độ không đảm bảo là một số có 27 chữ số, và nó nói: "Tôi không biết gì cả." Từ 5000, nó từ chối in ra một con số và xin bạn một giá trị đầu tốt hơn.

## Khi nào thì dừng {#sec:cur-when-to-stop}

Khi nào thì một cuộc đi đã đến nơi? Một cuộc đi tốt cho thấy điều đó qua độ dài các bước. Trong lần chạy từ 0,3 với $k$ là số chưa biết duy nhất, khoảng cách đến câu trả lời đúng là 0,36 sau bước thứ nhất, rồi 0,10; 0,008; 0,00005 và 0,0000000015. Ở gần hồ, mỗi bước không phải đi được một nửa quãng đường còn lại. Nó đi gần hết quãng ấy, và số chữ số đúng tăng gấp đôi sau mỗi bước, giống như với phương pháp Newton.

::: figure fig:cur-when-to-stop {fig=f5-05-when-to-stop width=1}
Sau mỗi bước, $k$ còn cách 1 bao xa, trên trục logarit. Cuộc đi từ 0,3 lao thẳng xuống. Cuộc đi từ 6 bò suốt 25 bước rồi cũng lao xuống.
:::

Bò thì chưa phải là đến nơi. Cuộc đi từ 6 nhích cùng một phần tư ấy hai mươi lần, và một chương trình giới hạn mười bước hẳn đã dừng ở −4,1 với vẻ mặt tỉnh bơ. Vì vậy hãy xem hai điều: đã đi bao nhiêu bước, và vì sao cuộc đi kết thúc. "Nó đã dừng" chưa phải là "nó đã tìm thấy".

## Khi hai số bù cho nhau {#sec:cur-tied}

Hãy nhìn các độ dốc riêng thêm một lần nữa. Khi chúng ta lấy ra phần mà độ cao làm được, độ dốc của $k$ mất đi một ít. Nếu hai số tác động lên đường cong gần như giống nhau, thì hầu như chẳng còn lại gì. Khi đó, mỗi số có thể đi rất xa khỏi giá trị tốt nhất của mình, miễn là số kia bù lại.

::: law law:cur-tied (Hai số ràng buộc với nhau) {lean="none: đẳng thức giữa một danh sách đã làm sạch và hệ số tương quan của nó, chưa có trong thư viện"}
Gọi $\rho$ là mức độ ràng buộc giữa hai số của một phép khớp, từ 0 khi không ràng buộc chút nào đến 1 hoặc −1 khi ràng buộc hoàn toàn. Phần độ dốc còn lại của mỗi số có độ dài bằng $\sqrt{1-\rho^2}$ lần độ dài cũ. Vì vậy độ không đảm bảo của mỗi số lớn gấp

$$ \frac{1}{\sqrt{1-\rho^2}} $$ {#eq:cur-tied}

lần so với khi đã biết số kia. Trên mặt đất của $S$, đó là một thung lũng dài và hẹp chạy chéo qua cả hai chiều.
:::

Với độ cao và $k$ của 21 điểm ở trên, $\rho = 0{,}64$ và hệ số là 1,3. Như vậy là vô hại. Với một enzyme ở các mục sau, $\rho$ là 0,967 và hệ số là 3,9. Thung lũng cũng có thể dài đến mức cuộc đi phải bò dọc theo đáy. Khi $\rho$ đến gần 1, bạn không có hai câu trả lời. Bạn có một câu trả lời tốt cho cả hai số gộp lại, và P4 chỉ cách báo cáo nó (@law:hon-tied-numbers).

::: figure fig:cur-valley-of-two {fig=f5-05-valley-of-two width=1}
Những đường có $S$ bằng nhau, với hai số của một enzyme, $K_\mathrm{M}$ và $V$, khớp với 18 lần đo. $K_\mathrm{M}$ lớn hơn bù cho $V$ lớn hơn. Các chấm là từng bước của cuộc đi. Dữ liệu: Frère và cộng sự 2023 [@frere2023].
:::

::: figure fig:cur-check-walk {fig=f5-05-check-walk width=1}
Dùng cho phần tự kiểm tra: một đường cong của $S$ với ba chỗ đứng. Hình bịa ra.
:::

::: check chk:walk-downhill
1. Ở chỗ nào trong ba chỗ A, B và C trên @fig:cur-check-walk, bước tiếp theo đi sang phải? Ở chỗ nào bước đi gần bằng không, dù cuộc đi chưa đến nơi?
2. Hai điểm, $t = 1$ và $t = 2$, với $y = 0{,}4$ và $0{,}1$. Mô hình là $\mathrm{e}^{-kt}$, và bạn đứng ở $k = 0$. Hãy tính các độ lệch, các độ dốc và bước đi.
3. Vì sao điểm ở $t = 0$ không nói gì về $k$, nhưng nói nhiều về độ cao?
4. Một chương trình trả lời: độ cao 2,1 ± 0,1, $k$ 0,55 ± 0,02, số bước 0. Bạn hỏi gì?
:::

Cuộc đi cẩn thận khó mà lạc được. Nhưng nó chỉ đi xuống dốc, và không bao giờ hỏi xem sau ngọn đồi kế tiếp có một thung lũng thứ hai hay không.
