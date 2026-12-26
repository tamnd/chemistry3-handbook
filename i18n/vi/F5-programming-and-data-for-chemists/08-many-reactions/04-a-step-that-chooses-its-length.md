---
title: Bước tự chọn độ dài
source: content/F5-programming-and-data-for-chemists/08-many-reactions/04-a-step-that-chooses-its-length.md
source_hash: 484eba92
translator: agent:vi-2026-12
reviewed_by: ""
---

Đêm tối, bạn cầm đèn đi qua một cánh đồng. Chỗ cỏ bằng phẳng, bạn đi nhanh. Chỗ đất gồ ghề, bạn bước ngắn, và bạn không quyết định chuyện này một lần cho cả cánh đồng. Các chương trình của ta thì từ đầu đến cuối vẫn đi với một độ dài. Trong một phần nghìn giây đầu tiên, B leo từ 0 lên giá trị cao nhất, và một bước 0,1 s nhảy qua hết. Sau một ngày thì gần như chẳng còn gì nhúc nhích, và chính bước ấy lại cẩn thận quá mức. Ai nên là người chọn?

## Một lần bước dài, hai lần bước ngắn {#sec:mny-two-halves}

Chương trình chọn được, nếu nó biết một bước sai bao nhiêu. Nó không so được với đáp án đúng, vì nó không có. Nhưng nó làm được điều mà bạn cũng sẽ làm. Nó đi trọn bước ấy một lần, rồi đi lại lần nữa bằng hai nửa bước (@fig:mny-halves).

::: figure fig:mny-halves {fig=f5-08-one-and-two-halves width=1}
Một sự phân huỷ với $kh = 1{,}2$, nhìn từ điểm cuối. Vòng tròn màu xanh lục nằm dưới hai nửa bước đúng bằng khoảng mà hai nửa bước nằm dưới bước dài.
:::

Bước dài để lại $1/2{,}2 = 0{,}455$. Hai nửa bước để lại $1/1{,}6^2 = 0{,}391$. Chúng khác nhau 0,064, nên ít nhất một trong hai phải sai cỡ chừng ấy. Đó là điều thứ nhất chương trình biết được.

Điều thứ hai là một món quà. Sai số của phương pháp này tăng theo bình phương độ dài của bước. Vậy một nửa bước có một phần tư sai số, và hai nửa bước có một nửa. Nếu hai nửa bước có sai số bằng nửa bước dài, thì đường từ bước dài đến hai nửa bước dài bằng đường từ hai nửa bước đến đáp án đúng. Vậy hãy đi thêm đúng chừng ấy:
$$ \qty{0.391}{} - \qty{0.064}{} = \qty{0.327}{}. $$
Đáp án đúng là 0,301. Con số này gần hơn cả hai số kia, mà không tốn thêm bước nào. Bạn sẽ tự tìm ra lí do ở @exr:mny-one-and-two.

```go file=examples/F5/network/follow.go region=halves
// twoHalves goes once with h and twice with h/2. The difference shows the error,
// and the better answer takes it away.
func (n Network) twoHalves(c []float64, h float64, tol Tolerance) ([]float64, float64) {
    one, err1 := n.End(c, h)
    half, err2 := n.End(c, h/2)
    if err1 != nil || err2 != nil {
        return nil, 100 // no answer: as good as a large error
    }
    two, err := n.End(half, h/2)
    if err != nil {
        return nil, 100
    }
    miss := 1e-6
    best := make([]float64, len(c))
    for i := range c {
        best[i] = two[i] + (two[i] - one[i])
        allowed := tol.Share*math.Abs(two[i]) + tol.Floor
        miss = max(miss, math.Abs(two[i]-one[i])/allowed)
    }
    return best, miss
}
```

Ba dòng trong vòng lặp cuối chính là hình vẽ. `best` đi thêm đúng chừng ấy. `miss` là chỗ khác nhau, đo bằng đơn vị là mức ta cho phép. `miss` bằng 1 là vừa đủ tốt, và bằng 3 là sai gấp ba mức cho phép. Mạng có nhiều chất, và chất tệ nhất quyết định.

## Bạn cho phép sai bao nhiêu? {#sec:mny-tolerance}

Ngoài bạn ra, không ai nói được một bước có thể sai bao nhiêu. Chương trình hỏi bạn điều đó bằng hai con số:

```go file=examples/F5/network/follow.go region=tolerance
// A Tolerance says which error of one step we accept: a share of the amount,
// plus the floor.
type Tolerance struct {
    Share float64 // 1e-4 is one part in ten thousand
    Floor float64 // what may be wrong even where the amount is zero
}
```

Sao lại hai? Nếu chỉ có tỉ lệ, một chất chưa xuất hiện sẽ không cho phép sai số nào cả, và chương trình sẽ đứng im. Nếu chỉ có mức sàn, bạn sẽ đối xử với A và B như nhau. Mức sàn 0,0001 là nghiêm với A. Với B, nó nhiều hơn toàn bộ lượng B đang có. Vậy hãy dùng tỉ lệ cho những gì đáng kể, và đặt mức sàn thấp hơn nhiều so với lượng nhỏ nhất mà bạn quan tâm.

::: algorithm alg:mny-step-control (Một bước tự chọn độ dài của mình)
1. Đi trọn bước một lần, và đi bằng hai nửa bước một lần. Gọi chỗ khác nhau, đo bằng đơn vị là mức bạn cho phép, là $m$.
2. Nếu $m \le 1$, chấp nhận: đi tiếp từ đáp án tốt hơn.
3. Nếu $m > 1$, từ chối: quay về đầu bước này.
4. Trong cả hai trường hợp, độ dài tiếp theo là $0{,}9\,h/\sqrt{m}$, nhưng không bao giờ quá năm lần $h$ và không bao giờ dưới một phần năm của $h$.
:::

Đó là **điều khiển độ dài bước**. Căn bậc hai ở dòng 4 đến từ chính quy tắc lúc nãy: bước còn một nửa thì sai số còn một phần tư. Nếu bước đã sai gấp bốn mức cho phép thì một nửa độ dài của nó là vừa vặn. Số 0,9 là sự thận trọng. Một bước bị từ chối là công sức bỏ đi, và ta muốn có ít bước như thế.

```go file=examples/F5/network/follow.go region=control
best, miss := n.twoHalves(c, h, tol) // miss: the error, in units of the tolerance
if miss <= 1 {
    c, now = best, now+h
    work.Steps++
} else {
    work.Refused++ // we go back to c
}
h = h * min(5, max(0.2, 0.9/math.Sqrt(miss)))
```

::: figure fig:mny-refused {fig=f5-08-refused-step width=1}
Một bước bị từ chối trong lượt chạy của mục sau. Chương trình đang ở 7,8 phần triệu giây, và B vẫn còn đang leo lên.
:::

## Bốn ngày trong 285 bước {#sec:mny-four-days}

Giờ hãy cho nó chạy. Ta cho phép sai một phần nghìn và hỏi bảy thời điểm, xa nhất là 400 000 giây.

```text
go run ./F5/cmd/08-long 1e-3
```

```text
    0.4 s  A 0.985173  B 3.3864e-05  C 0.014793
      4 s  A 0.905538  B 2.2407e-05  C 0.094440
     40 s  A 0.715926  B 9.1894e-06  C 0.284065
    400 s  A 0.450677  B 3.2249e-06  C 0.549320
   4000 s  A 0.183335  B 8.9503e-07  C 0.816664
  40000 s  A 0.039021  B 1.6234e-07  C 0.960979
 400000 s  A 0.004943  B 1.9871e-08  C 0.995057
285 steps, 3 refused; the next step would have 17164 s
```

Bước đầu tiên của lượt chạy này dài chưa đến một phần nghìn triệu giây. Bước tiếp theo, sau điểm cuối, sẽ dài gần năm tiếng. Với các bước Euler, độ dài an toàn lớn nhất ở cuối là 0,0002 s, vì C đã nhiều lên và giai đoạn 3 nhanh hơn bao giờ hết. Muốn đi như thế đến 400 000 giây thì phải mất khoảng hai nghìn triệu bước.

::: figure fig:mny-longer {fig=f5-08-steps-get-longer width=1}
Độ dài của các bước, cứ sáu bước lấy một, với dung sai $10^{-4}$. Chương trình bắt đầu bằng những bước bé xíu, dò dẫm qua phần nghìn giây đầu tiên, rồi thả sức mà đi.
:::

Hãy nhìn chỗ lõm trong @fig:mny-longer. Giữa một phần trăm nghìn giây và một phần nghìn giây, các bước lại *ngắn* đi. Không ai bảo chương trình rằng ở đó có chuyện xảy ra. Đó là lúc B leo lên rồi uốn vào đường êm của nó. Một chương trình cảm thấy được sai số của mình thì tự tìm ra chỗ như thế. Vì vậy @fig:mny-longer còn là một tấm bản đồ: trong phản ứng này, mọi chuyện xảy ra ở đâu?

## Điều mà dung sai không hứa {#sec:mny-not-promised}

Bạn đã xin một phần nghìn. Vậy đáp án có đúng đến một phần nghìn không? Ở 40 giây, A là 0,715926, mà đáng lẽ là 0,715827. Đó là một phần bảy nghìn, tức là tốt hơn mức ta xin. Ở 400 000 giây, nó là 0,004943 thay vì 0,004938. Đó là một phần nghìn.

Đừng coi đó là một lời hứa. Dung sai là cho *một bước*. Có 285 bước, và sai số của chúng cộng dồn hay bù trừ nhau là tuỳ ở phản ứng. Phản ứng của ta thì hiền. Phần nhanh của nó hay quên, và mọi con đường đều dẫn đến C. Một phản ứng dao động thì nhớ từng sai số nhỏ trong nhịp của mình. Vì vậy dung sai là một điều mong muốn, còn đáp án có sai số riêng của nó.

| Dung sai | Số bước | Bị từ chối | Ở 400 000 s, A sai |
| ---: | ---: | ---: | ---: |
| $10^{-1}$ | 45 | 0 | 3,7 % |
| $10^{-2}$ | 102 | 3 | 0,80 % |
| $10^{-3}$ | 285 | 3 | 0,10 % |
| $10^{-4}$ | 867 | 4 | 0,011 % |
| $10^{-5}$ | 2712 | 3 | 0,0012 % |

Làm sao bạn tìm được sai số khi không biết đáp án đúng? Bạn làm điều mà chương trình làm với mỗi bước, nhưng cho cả lượt chạy. Hãy chạy lại với dung sai nhỏ hơn mười lần. Những chữ số giữ nguyên là tốt, những chữ số khác thì không. Trong báo cáo, hãy ghi dung sai bên cạnh kết quả.

::: figure fig:mny-turn {fig=f5-08-turn-the-tolerance width=1 interactive=turn-the-tolerance}
Mỗi chấm là một bước, với dung sai $10^{-3}$. Trên trang web, bạn vặn được dung sai. Mỗi chữ số mới đòi thêm bao nhiêu công?
:::

**Làm hỏng nó.** Hãy thay một con số trong tệp của `08-long`: đặt mức sàn bằng 1. Như thế là cho phép một sai số lớn bằng toàn bộ lượng A lúc đầu. Theo bạn thì chuyện gì xảy ra? Chương trình lao đi. Nó dùng 26 bước thay vì 285 và không từ chối bước nào. Vì mỗi bước nhìn vào điểm cuối của mình, các lượng vẫn tăng giảm êm ả. Nhưng ở 400 000 giây, A là 0,005567, tức là thừa 13 phần trăm. Không có thông báo nào hiện ra. Một dung sai quá dễ dãi chẳng làm vỡ thứ gì, và chính điều đó làm nó nguy hiểm.

::: figure fig:mny-check-tolerance {fig=f5-08-check-tolerance width=1}
Dùng cho phần tự kiểm tra: công sức và sai số của ba lượt chạy.
:::

::: check chk:a-step-that-chooses-its-length
1. Hãy đọc @fig:mny-check-tolerance. Mỗi lượt chạy cần bao nhiêu bước, và sai số của nó lớn bao nhiêu? Bạn chọn lượt nào cho một hình vẽ trong báo cáo?
2. Một bước dài 2 s có $m = 9$. Nó có được chấp nhận không? Bước tiếp theo dài bao nhiêu?
3. Với một chất, bước dài cho 0,80 và hai nửa bước cho 0,74. Chương trình lấy số nào làm đáp án tốt hơn?
4. Vì sao bảng ở trên nói về *phản ứng* này nhiều hơn là về dung sai nói chung?
:::
