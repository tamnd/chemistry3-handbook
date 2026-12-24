---
title: Ngẫu nhiên từ một quy tắc
source: content/F5-programming-and-data-for-chemists/10-random-molecules/01-chance-from-a-rule.md
source_hash: 35569afd
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn 30 phân tử hành động ngẫu nhiên, mà cái máy của bạn không biết ngẫu nhiên là gì. Làm thế nào đây?

Bạn có thể làm như trẻ con đọc bài đồng dao để chọn người. Bài đồng dao có sẵn từng chữ, vậy mà lúc bắt đầu chẳng ai biết chữ cuối sẽ rơi vào ai. Vậy hãy lấy một quy tắc dễ làm theo mà khó nhìn thấu.

## Mười sáu con số với cây bút chì {#sec:rnd-wheel}

Hãy hình dung một bánh xe có 16 chỗ, đánh số từ 0 đến 15. Bạn đứng ở số 7. Nhân với 5 rồi cộng 3. Được 38. Bánh xe chỉ có 16 chỗ, nên bạn đi hết hai vòng, tức là bớt đi 32, và dừng ở 6. Đó là con số tiếp theo của bạn. Giờ làm như vậy với 6: $5 \times 6 + 3 = 33$, và số dư là 1. Rồi $5 \times 1 + 3 = 8$. Rồi 43, và số dư là 11.

::: figure fig:rnd-wheel {fig=f5-10-wheel-of-sixteen width=1}
Bánh xe có 16 chỗ. Mỗi đoạn thẳng đi từ một số đến số tiếp theo, theo quy tắc "nhân 5, cộng 3, giữ số dư". Bốn bước đầu vẽ đậm. Lối đi qua mỗi chỗ đúng một lần rồi trở về 7.
:::

::: algorithm alg:rnd-remainder (Con số tiếp theo)
Bạn cần ba con số cố định: một số nhân $a$, một số $c$ để cộng vào, và cỡ $m$ của bánh xe. Bắt đầu với một số bất kì từ 0 đến $m - 1$.

1. Nhân số vừa có với $a$ rồi cộng $c$.
2. Chia cho $m$. Số dư là con số tiếp theo.
3. Nếu bạn cần một số nằm giữa 0 và 1, hãy chia số dư cho $m$.
4. Quay lại bước 1 với con số mới.
:::

Viết trong một dòng, quy tắc là $x_\mathrm{next} = (a\,x + c) \bmod m$. Chữ "next" chỉ con số tiếp theo, và chữ ngắn "mod" nghĩa là: giữ lại số dư của phép chia.

::: example ex:rnd-sixteen (Một lượt quanh bánh xe)
Với $a = 5$, $c = 3$ và $m = 16$, quy tắc đi từ 7 đến

6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4

rồi trở về 7. Mỗi số từ 0 đến 15 đến đúng một lần. Hãy tự làm bước cuối: $5 \times 4 + 3 = 23$, và số dư là 7. Từ đó trở đi dãy cũ lặp lại, vì quy tắc không biết gì ngoài con số vừa có.
:::

Bạn có đoán được sau 12 là 15 không? Hầu hết mọi người không thấy trật tự nào trong dãy này. Nhưng trong đó không có may rủi gì cả. Ngày mai bạn tính lại được nó, và một người bạn ở nước khác cũng nhận được đúng dãy ấy.

::: definition def:rnd-pseudorandom (Số giả ngẫu nhiên) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **số giả ngẫu nhiên** đến từ một quy tắc cố định và được làm ra để cư xử như một số rút ngẫu nhiên. Với người biết quy tắc và biết nó đang đứng ở đâu, con số tiếp theo là chắc chắn. Với mọi người khác, nó chẳng kém gì một lần gieo xúc xắc.
:::

Quy tắc ấy nằm gọn trong một dòng Go. Dấu `%` cho số dư của phép chia hai số nguyên.

```go file=examples/F5/dice/dice.go region=next
// Next gives the number that comes after last: multiply by a, add c, and keep the
// rest of the division by m.
func Next(last, a, c, m int) int {
    return (a*last + c) % m
}
```

Một chương trình ngắn đi vòng quanh bánh xe cho đến khi gặp một số lần thứ hai. Cái map `seen` nhớ những chỗ đã đi qua.

```go file=examples/F5/cmd/10-rule/main.go region=round
func round(start, a, c, m int) {
    seen := map[int]bool{}
    number := start
    for !seen[number] {
        fmt.Print(number, " ")
        seen[number] = true
        number = dice.Next(number, a, c, m)
    }
    fmt.Println("and then", number, "again")
}
```

Toàn bộ chương trình nằm trong thư mục `examples/F5/cmd/10-rule` của kho mã đi cùng sách, còn các hàm của chương này ở trong `examples/F5/dice`. Hãy chạy nó từ thư mục `examples`. Dòng đầu là quy tắc của ta. Ở dòng thứ hai, số nhân là 4 thay cho 5.

```text
$ go run ./F5/cmd/10-rule
7 6 1 8 11 10 5 12 15 14 9 0 3 2 13 4 and then 7 again
7 15 and then 15 again
```

## Những quy tắc hỏng {#sec:rnd-bad-rules}

Hãy nhìn dòng thứ hai của kết quả in ra. Nó hỏng ngay sau một bước. Từ 7, quy tắc đi đến $4 \times 7 + 3 = 31$, còn dư 15. Và từ 15 nó đi đến 63, lại còn dư 15. Bánh xe đã kẹt. Chương trình nào xin quy tắc này một con số ngẫu nhiên thì mãi mãi chỉ nhận được một số ấy.

::: figure fig:rnd-bad-wheel {fig=f5-10-bad-wheel width=1}
Hai quy tắc trông cũng tốt như quy tắc của ta. Bên trái, số nhân là 4, và bắt đầu ở đâu thì sau nhiều nhất hai bước cũng kết thúc ở 15. Bên phải, số nhân là 3 và không cộng gì. Từ 7, lối đi chỉ chạy qua bốn chỗ.
:::

Vậy phải chọn ba con số cho cẩn thận, và chỉ làm bánh xe dài hơn thì chưa đủ. Lỗi tiếp theo khó thấy hơn. Hãy lấy một bánh xe có 256 chỗ, vẫn với số nhân 5. Nó gặp đủ 256 số rồi mới bắt đầu lại. Giờ hãy dùng các số theo từng cặp, số trước là khoảng cách sang phải, số sau là khoảng cách lên trên, để ném các điểm vào một hình vuông.

::: figure fig:rnd-planes {fig=f5-10-pairs-in-planes width=1}
256 điểm trong một hình vuông, mỗi điểm làm từ hai số đi liền nhau. Bên trái, các số đến từ một bánh xe có 256 chỗ và số nhân 5, và các điểm nằm trên năm đường thẳng. Bên phải, các số đến từ bộ xúc xắc của thư viện Go.
:::

Các điểm bên trái đứng thẳng hàng như cây trong vườn quả. Lí do nằm ngay trong quy tắc: số thứ hai bằng năm lần số thứ nhất, cộng một chút, bớt đi các vòng. Nếu bạn dùng những điểm này để ném các phân tử vào một cái hộp thì phần lớn cái hộp không bao giờ được chạm tới. Nhìn riêng từng số thì số nào cũng ổn. Lỗi nằm ở các cặp.

::: pitfall pit:rnd-own-dice (Xúc xắc tự chế)
Một quy tắc mà bạn nghĩ ra trong một buổi chiều rảnh gần như luôn có một lỗi như thế, và kết quả của bạn sẽ không báo cho bạn biết. Hãy dùng bánh xe để hiểu ý tưởng. Còn khi làm việc thật, hãy lấy bộ xúc xắc của một thư viện mà nhiều người đã kiểm tra.
:::

## Một điểm xuất phát ghi lại được {#sec:rnd-seed}

Thư viện của Go có bộ xúc xắc tốt. Chúng nằm trong gói `math/rand/v2`, và loại mà ta dùng tên là PCG. Lõi của nó chính là quy tắc của ta: nhân, cộng, giữ số dư. Nhưng bánh xe của nó có $2^{128}$ chỗ, một số có 39 chữ số, và trước khi đưa một số ra thì các chữ số của nó còn được khuấy thêm một lần [@goblogchacha2024; @gorand2026]. Nếu mỗi giây bạn rút một tỉ số, bạn sẽ cần lâu hơn tuổi của vũ trụ rất nhiều mới đi hết một vòng.

Bộ xúc xắc vẫn cần một chỗ để bắt đầu.

::: definition def:rnd-seed (Hạt giống) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hạt giống** là con số đặt ra chỗ bắt đầu của một dãy giả ngẫu nhiên. Cùng quy tắc và cùng hạt giống thì được cùng dãy số.
:::

```go file=examples/F5/dice/dice.go region=seeded
// New gives dice that begin at the seed.
func New(seed uint64) *rand.Rand {
    return rand.New(rand.NewPCG(seed, 0))
}
```

Ở đây có một từ mới của ngôn ngữ. Kiểu `*rand.Rand` là một bộ xúc xắc, và dấu sao nói rằng mọi hàm nhận nó đều gieo *cùng một* bộ xúc xắc, nên không số nào bị dùng hai lần. Ta gọi nó là `r` và chuyển nó cho từng hàm cần đến ngẫu nhiên:

```text
r := dice.New(10)
fmt.Println(r.Float64())
```

Mỗi lần gọi `r.Float64()` cho con số tiếp theo, từ 0 đến 1 nhưng không bao giờ đúng bằng 1. Trong mọi chương trình của chương này, hạt giống là 10. Đó là vì đây là Chương 10, và chúng tôi không đi tìm con số nào đẹp hơn. Chương trình tiếp theo in sáu số cho ba hạt giống, và hai hạt giống đầu bằng nhau.

```go file=examples/F5/cmd/10-seed/main.go region=seeds
    for _, seed := range []uint64{10, 10, 11} {
        r := dice.New(seed)
        fmt.Print("seed ", seed, ":")
        for i := 0; i < 6; i++ {
            fmt.Printf(" %.4f", r.Float64())
        }
        fmt.Println()
    }
```

```text
$ go run ./F5/cmd/10-seed
seed 10: 0.7850 0.0593 0.1476 0.8311 0.4192 0.4682
seed 10: 0.7850 0.0593 0.1476 0.8311 0.4192 0.4682
seed 11: 0.5345 0.2059 0.0267 0.8158 0.2061 0.5259
```

::: figure fig:rnd-same-seed {fig=f5-10-same-seed-same-story width=1}
Ba mươi bản sao của một phân tử, theo dõi trong một giờ với ba bộ xúc xắc. Hai bộ có hạt giống 10, và hai bậc thang của chúng nằm chồng khít lên nhau đến bậc cuối cùng. Bộ thứ ba có hạt giống 11 và kể một câu chuyện khác về chính phân tử ấy.
:::

Đây là một món quà chứ không phải một lỗi. Nếu chương trình của bạn cho thấy điều gì lạ ở phân tử thứ 300, bạn có thể quay lại xem đúng phân tử thứ 300 ấy lần nữa. Và nếu bạn ghi hạt giống bên cạnh kết quả, ai cũng làm ra được kết quả của bạn đến chữ số cuối cùng. Vì vậy, chương trình trong sách này in hạt giống của mình ra trước tiên. Những người làm ra Go cũng khuyên như thế với các bài kiểm thử có dùng ngẫu nhiên: hãy in hạt giống ra, để bài nào trượt thì chạy lại được [@goblogrand2024].

Có một việc mà bộ xúc xắc này không dùng được. Ai nhìn thấy vài con số thì có thể tính ra những số tiếp theo. Với mật khẩu và khoá, máy tính cần bộ xúc xắc khác, và chính thư viện nói như vậy [@gorand2026].

## Dãy nào do người bịa ra? {#sec:rnd-three-rows}

::: figure fig:rnd-three-rows {fig=f5-10-true-coin-or-rule width=1}
Ba hàng, mỗi hàng ba mươi lần tung, ô đen là 1 và ô trắng là 0. Một hàng đến từ bộ xúc xắc tốt với hạt giống 10: được 1 nếu con số nhỏ hơn một nửa. Một hàng đến từ bánh xe có 16 chỗ: được 1 nếu con số là số lẻ. Một hàng do người viết chương này gõ vào, cố làm cho giống đồng xu. Hàng nào là hàng nào?
:::

Hãy nhìn đoạn dài nhất gồm các ô giống nhau trong mỗi hàng. Hàng C đi 1, 0, 1, 0 mãi không thôi, vì trên bánh xe nhỏ của ta số lẻ và số chẵn thay phiên nhau. Đó là bánh xe. Hàng A không chỗ nào có quá hai ô giống nhau liền nhau. Đó là hàng do người bịa ra. Hàng B có những đoạn dài bốn ô, và trông như có gì đó không ổn. Đó là hàng của bộ xúc xắc tốt.

::: example ex:rnd-runs (Năm lần liền)
Có $2^{30}$, tức là 1 073 741 824, dãy khác nhau gồm 30 lần tung, và với một đồng xu cân đối thì dãy nào cũng có xác suất như nhau. Bao nhiêu dãy trong đó có ít nhất năm mặt giống nhau liền nhau ở đâu đó? Bạn không cần viết hết chúng ra. Bạn có thể đếm từ lần tung này sang lần tung kế tiếp xem bao nhiêu dãy kết thúc bằng một đoạn có một, hai, ba hay bốn mặt giống nhau, và bỏ đi mỗi dãy có mặt thứ năm đến.

Phép đếm nói rằng 62,6 phần trăm số dãy có một đoạn từ năm trở lên. Đoạn từ bốn trở lên có trong 90 phần trăm số dãy. Lựa chọn thứ ba trong phần dự đoán, 60 phần trăm, là đúng.
:::

Người ta khi bịa ra ngẫu nhiên thường đổi mặt quá nhiều lần. Họ cảm thấy sau ba mặt ngửa thì phải đến lượt mặt sấp. Đồng xu không có cảm giác ấy, và phân tử cũng không. Bạn sẽ gặp lại cảm giác này ở @sec:rnd-no-memory.

::: check chk:chance-from-a-rule
1. Trong @fig:rnd-check-rule, quy tắc là "nhân 5, cộng 1, giữ số dư của phép chia cho 8", và bạn đứng ở số 3. Ba số tiếp theo là gì?
2. Một bánh xe có $m$ chỗ cho được nhiều nhất bao nhiêu số khác nhau trước khi phải bắt đầu lại?
3. Hai người chạy cùng một chương trình với cùng một hạt giống trên hai máy tính. Một người thấy còn 14 bản, người kia thấy 17. Bạn kết luận gì?
4. Một người bạn nói: "Các số của tôi là ngẫu nhiên, vì tôi lấy giờ trên đồng hồ làm hạt giống." Trong dãy của bạn ấy, cái gì là ngẫu nhiên, và cái gì không?
:::

::: figure fig:rnd-check-rule {fig=f5-10-check-rule width=0.8}
Dùng cho câu 1 của phần tự kiểm tra ở trên. Bánh xe có tám chỗ, và con số đầu tiên là 3.
:::

Giờ bạn đã có xúc xắc. Hãy trao chúng cho ba mươi phân tử.
