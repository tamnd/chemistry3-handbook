---
title: Độ xê dịch của một câu trả lời
source: content/F5-programming-and-data-for-chemists/10-random-molecules/04-scatter-of-an-answer.md
source_hash: 8ca91ab7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy chạy một chương trình có số ngẫu nhiên hai lần với hai hạt giống, và bạn được hai câu trả lời. Bạn tin câu nào? Bạn không thể nói, chừng nào chưa biết các câu trả lời của một chương trình như thế thường cách nhau bao xa. Vậy câu trả lời từ các lần thử ngẫu nhiên có hai phần: con số, và độ xê dịch của nó. Độ xê dịch cho biết con số sẽ thay đổi chừng bao nhiêu nếu ta gieo lại từ đầu.

## Những điểm trong một hình tròn {#sec:rnd-pi}

Ta lấy một câu hỏi đã biết đáp án, để xem phương pháp làm ăn ra sao. Hãy vẽ một hình vuông có cạnh 1, và trong đó một phần tư hình tròn có bán kính 1. Hình vuông có diện tích 1, và phần tư hình tròn có diện tích $\pi/4$. Giờ hãy ném các điểm vào hình vuông mà không ngắm. Tỉ lệ điểm rơi vào phần tư hình tròn là chừng $\pi/4$, và bốn lần tỉ lệ này là chừng $\pi$.

::: figure fig:rnd-circle {fig=f5-10-points-in-a-circle width=1}
400 điểm của bộ xúc xắc tốt với hạt giống 10. Các điểm tô kín nằm trong phần tư hình tròn, các điểm rỗng nằm ngoài. Ta đếm các điểm tô kín.
:::

Làm bằng tay thì như thế này. Hai số đầu của hạt giống 10 là 0,7850 và 0,0593. Điểm nằm cách góc 0,785 về bên phải và 0,059 lên trên. Khoảng cách từ nó đến góc nhỏ hơn 1, vì $0{,}785^2 + 0{,}059^2 = 0{,}62$. Điểm này được đếm. Điểm tiếp theo có 0,1476 và 0,8311, và $0{,}148^2 + 0{,}831^2 = 0{,}71$. Nó cũng được đếm.

```go file=examples/F5/dice/dice.go region=inside
// Inside throws points into a square with the side 1 and gives the share that lies
// in the quarter circle.
func Inside(points int, r *rand.Rand) float64 {
    inside := 0
    for i := 0; i < points; i++ {
        x, y := r.Float64(), r.Float64()
        if x*x+y*y < 1 {
            inside++
        }
    }
    return float64(inside) / float64(points)
}
```

Chương trình tiếp theo ném 100 điểm, rồi 400, rồi 1600, và cứ thế. Mỗi lần nó lấy nhiều gấp bốn, và bắt đầu lại với hạt giống 10. Nó in ra câu trả lời và độ xê dịch `u`, công thức của `u` sẽ đến ngay sau đây.

```go file=examples/F5/cmd/10-pi/main.go region=pi
    for points := 100; points <= 102400; points = points * 4 {
        share := dice.Inside(points, dice.New(seed))
        u := math.Sqrt(share * (1 - share) / float64(points))
        fmt.Printf("%6d points: %.3f, scatter %.3f\n", points, 4*share, 4*u)
    }
```

```text
$ go run ./F5/cmd/10-pi
seed 10
   100 points: 3.200, scatter 0.160
   400 points: 3.150, scatter 0.082
  1600 points: 3.170, scatter 0.041
  6400 points: 3.178, scatter 0.020
 25600 points: 3.149, scatter 0.010
102400 points: 3.145, scatter 0.005
```

Hãy đi dọc xuống cột cuối. Số điểm gấp bốn, độ xê dịch còn một nửa. Rồi số điểm lại gấp bốn, và độ xê dịch lại còn một nửa. Giờ hãy nhìn các câu trả lời. Chúng không tiến lại gần 3,1416 từng bước một. Câu trả lời với 400 điểm còn tốt hơn câu trả lời với 6400 điểm. Đó là may, và bạn thấy được đó là may chỉ vì bạn biết $\pi$. Với một câu hỏi thật, bạn không biết đáp án. Khi ấy độ xê dịch là tất cả những gì bạn có.

::: figure fig:rnd-fan {fig=f5-10-fan-of-answers width=1}
Năm mươi lượt chạy với năm mươi hạt giống. Mỗi đường là một câu trả lời cho $\pi$, thay đổi khi các điểm được thêm vào. Dải màu là độ xê dịch, về hai phía của giá trị đúng. Ở chỗ nào thì chừng hai phần ba số đường cũng nằm trong dải.
:::

## Định luật căn bậc hai {#sec:rnd-root}

::: law law:rnd-root-n (Số lần thử gấp bốn, độ xê dịch còn một nửa) {lean="none: định luật chung nằm ở S1, ở đây nó được dùng cho các lần thử của một chương trình"}
Nếu một câu trả lời là trung bình của $n$ lần thử không phụ thuộc vào nhau, và một lần thử có độ phân tán $s$, thì câu trả lời có độ xê dịch

$$ u = \frac{s}{\sqrt n}. $$

Với một tỉ lệ $q$ đếm được trong $n$ lần thử, độ phân tán của một lần thử là $\sqrt{q(1-q)}$, nên $u = \sqrt{q(1-q)/n}$.
:::

Bạn đã biết định luật này từ những lần cân lặp lại (@law:sca-mean-of-many). Mỗi lần thử của chương trình giống như một lần cân. Trong chừng hai phần ba số lượt chạy, câu trả lời nằm trong khoảng một $u$ quanh giá trị đúng, và chừng 19 trên 20 lượt thì nằm trong khoảng $2u$.

Định luật cần một điều: các lần thử không được biết gì về nhau. Mục sau có một chuyến đi ngẫu nhiên, trong đó mỗi lần thử là láng giềng của lần trước. Ở đó định luật hứa quá nhiều.

::: example ex:rnd-pi (Cần bao nhiêu điểm cho hai chữ số thập phân?)
Bạn muốn có $\pi$ với độ xê dịch 0,01. Tỉ lệ là $q = \pi/4 = 0{,}785$, và một điểm có độ phân tán $\sqrt{0{,}785 \times 0{,}215} = 0{,}411$. Câu trả lời bằng bốn lần tỉ lệ, nên độ xê dịch của nó là $4 \times 0{,}411/\sqrt n = 1{,}64/\sqrt n$. Cho nó bằng 0,01:

$$ n = \left(\frac{\qty{1.64}{}}{\qty{0.01}{}}\right)^2 \approx \qty{27000}{}. $$

Thêm một chữ số thập phân, tức là độ xê dịch 0,001, thì tốn gấp một trăm lần: 2,7 triệu điểm. Dùng cách này để tìm $\pi$ thì thật dở. Archimedes đã có hai chữ số thập phân mà chẳng cần xúc xắc.
:::

::: figure fig:rnd-more-trials {fig=f5-10-add-more-trials width=1 interactive=add-more-trials}
Độ xê dịch của $\pi$ theo số điểm. Đường cong lúc đầu xuống nhanh, về sau gần như không xuống nữa. Trên trang web, bạn thêm điểm và xem câu trả lời cùng dải của nó.
:::

Vậy sao vẫn có người dùng phương pháp này? Vì định luật căn bậc hai không hỏi câu hỏi khó đến đâu. Muốn đếm các phân tử trong một tế bào có mười loại mẩu tin, hay muốn tìm áp suất của một chất lỏng gồm rất nhiều phân tử, ta không có công thức nào. Các lần thử ngẫu nhiên vẫn làm được, và chúng vẫn nói chúng tốt đến đâu.

## Nói câu trả lời ra sao {#sec:rnd-say-it}

::: figure fig:rnd-answer {fig=f5-10-answer-with-scatter width=1}
Hai cách in ra cùng một lượt chạy có 1600 điểm. Cách ở trên có bảy chữ số sau dấu phẩy, và năm chữ số trong đó là nhiễu. Cách ở dưới thì người lạ kiểm tra được.
:::

Một câu trả lời từ các lần thử ngẫu nhiên là đầy đủ khi nó có bốn thứ: con số, độ xê dịch của nó, số lần thử, và hạt giống. Với lượt chạy có 1600 điểm, hãy viết: 3,17 ± 0,04 (1600 điểm, hạt giống 10). Các chữ số đứng sau nữa là của bộ xúc xắc này, không phải của $\pi$.

::: pitfall pit:rnd-seed-shopping (Đi chợ chọn hạt giống)
Bạn chạy một chương trình với các hạt giống 1, 2 và 3, và hạt giống thứ ba cho con số bạn mong có. Nếu bây giờ bạn báo cáo "hạt giống 3" thì từng chữ trong báo cáo đều đúng, vậy mà báo cáo làm người đọc hiểu sai. Hãy chọn hạt giống và số lần thử trước khi nhìn kết quả. Nếu bạn chạy nhiều hạt giống, hãy báo cáo tất cả, và lấy trung bình của chúng.
:::

::: misconception mis:rnd-even (Ngẫu nhiên nghĩa là đều)
*Ý nghĩ:* nếu 30 phân tử đi lại ngẫu nhiên trong 30 ô bằng nhau thì mỗi ô có chừng một phân tử. Có lẽ một hai ô sẽ trống.

*Điều đúng:* trung bình có 10,8 trong 30 ô để trống (@sec:rnd-say-it). Một ô định sẵn bị một phân tử bỏ qua với xác suất 29/30, và bị cả ba mươi phân tử bỏ qua với xác suất $(29/30)^{30} = 0{,}362$. Tức là ba ô thì hơn một ô để trống. Bức tranh mà ô nào cũng có một phân tử trông có vẻ ngẫu nhiên với nhiều người, nhưng nó là một tinh thể. Chúng tôi không đi tìm nghiên cứu nào về ý nghĩ này, nên hãy coi đây là một chỗ dễ trượt. Trong @exr:rnd-boxes, bạn sẽ tự đếm các ô.
:::

::: check chk:scatter-of-an-answer
1. Trong @fig:rnd-check-trials, độ xê dịch với 100 lần thử là 0,4. Cần bao nhiêu lần thử để nó xuống 0,1?
2. Một chương trình trả lời 0,52 ± 0,03, và một chương trình khác 0,47 ± 0,04. Chúng có trái nhau không?
3. Có người viết "$\pi$ = 3,1700000, tính bằng các điểm ngẫu nhiên". Thiếu cái gì?
4. Một lượt chạy mất 10 phút và có độ xê dịch 4 phần trăm. Muốn có 0,4 phần trăm thì mất bao lâu?
:::

::: figure fig:rnd-check-trials {fig=f5-10-check-trials width=0.9}
Dùng cho câu 1 của phần tự kiểm tra ở trên. Độ xê dịch của một câu trả lời theo số lần thử.
:::

Cho đến giờ, các phân tử hoặc đã mất hoặc chưa mất. Bây giờ một phân tử được chọn giữa hai mức.
