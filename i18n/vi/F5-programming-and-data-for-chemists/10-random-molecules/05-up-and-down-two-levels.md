---
title: Lên xuống giữa hai mức
source: content/F5-programming-and-data-for-chemists/10-random-molecules/05-up-and-down-two-levels.md
source_hash: 002dc8c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử có thể ở một trong hai mức. Mức dưới dễ chịu hơn, và giữa hai mức có một khoảng cách năng lượng. Các phân tử xung quanh thỉnh thoảng lại xô nó, nên đôi khi nó ở trên và phần lớn thời gian ở dưới. Nó ở trên bao nhiêu phần thời gian của mình?

Có một công thức cho việc này, định luật Boltzmann (@der:cha-boltzmann). Hãy quên nó đi một lát. Ta để phân tử tự tìm câu trả lời bằng xúc xắc.

::: figure fig:rnd-stair {fig=f5-10-two-steps-of-a-stair width=1}
Hai mức với khoảng cách $\Delta E$ giữa chúng. Lối xuống lúc nào cũng mở. Lối lên chỉ thỉnh thoảng mới mở, và khoảng cách càng lớn thì càng ít mở.
:::

## Một quy tắc cho mỗi bước đi {#sec:rnd-metropolis}

Năm 1953, năm người ở Los Alamos có một trong những máy tính đầu tiên và một câu hỏi về các phân tử trong chất lỏng [@metropolis1953]. Họ cần một quy tắc di chuyển các phân tử một cách ngẫu nhiên mà vẫn cho chất lỏng nóng nhiều năng lượng hơn chất lỏng lạnh. Quy tắc của họ nằm gọn trong hai dòng, và nó mang tên người đầu tiên trong nhóm, Nicholas Metropolis.

::: law law:rnd-metropolis (Quy tắc Metropolis) {lean="none: một quy tắc cho chương trình; điều suy ra từ nó nằm ở phần dẫn ra sự cân bằng"}
Hãy thử một bước đi chọn ngẫu nhiên, sao cho lối về được thử nhiều lần bằng lối đi. Nếu năng lượng giảm hoặc giữ nguyên thì giữ bước đi ấy. Nếu năng lượng tăng thêm $\Delta E$ thì giữ bước đi với xác suất

$$ \mathrm{e}^{-\Delta E/k_\mathrm{B}T} $$

còn không thì ở lại chỗ cũ. Trong cả hai trường hợp, hãy đếm chỗ mà bạn đang đứng.
:::

Đây là **quy tắc Metropolis**. Chỉ lối lên mới cần xúc xắc. Bạn rút một số nằm giữa 0 và 1, và nếu nó nhỏ hơn $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ thì bạn đi.

::: figure fig:rnd-accept {fig=f5-10-accept-or-stay width=1}
Quy tắc vẽ thành một lối đi có hai chỗ rẽ. Bước đi xuống được giữ mà không cần xúc xắc. Bước đi lên phải hỏi xúc xắc. Mọi lối đều kết thúc ở cùng một chỗ: đếm nơi bạn đang đứng.
:::

Có thể có hai chữ cái còn mới với bạn. $T$ là nhiệt độ tính bằng kelvin. $k_\mathrm{B}$ là hằng số Boltzmann, và $k_\mathrm{B}T$ là một năng lượng: chừng bằng năng lượng mà một cú xô của láng giềng mang đến ở nhiệt độ này. Điều quan trọng chỉ là khoảng cách so với $k_\mathrm{B}T$. Nếu khoảng cách bằng một $k_\mathrm{B}T$ thì xác suất đi lên là $\mathrm{e}^{-1} = 0{,}368$. Nếu nó bằng năm thì xác suất là 0,0067.

Chữ $k$ trong các mục trước là một hằng số tốc độ, còn $k_\mathrm{B}$ là thứ khác hẳn. Chúng chung nhau một chữ cái và không chung gì nữa.

Hãy làm sáu bước đi bằng tay, với khoảng cách bằng một $k_\mathrm{B}T$ và các số của hạt giống 10. Phân tử bắt đầu ở mức dưới.

| Bước đi | Thử đi | Con số | Nhỏ hơn 0,368? | Giờ nó ở | Đếm |
| ---- | ---- | ---- | ---- | ---- | ---- |
| 1 | lên | 0,785 | không | dưới | thêm một lần dưới |
| 2 | lên | 0,059 | có | trên | trên |
| 3 | xuống | không cần | | dưới | dưới |
| 4 | lên | 0,148 | có | trên | trên |
| 5 | xuống | không cần | | dưới | dưới |
| 6 | lên | 0,831 | không | dưới | thêm một lần dưới |

Trong sáu lần đếm có hai lần ở trên. Hãy nhìn bước đi 1 và 6. Chẳng có gì nhúc nhích, vậy mà chúng vẫn được đếm.

::: figure fig:rnd-stay {fig=f5-10-stay-counts-too width=1}
Hai mươi bước đi đầu tiên vẽ theo thời gian. Khi một bước đi bị từ chối, đường kẻ đi thẳng tiếp, và chỗ ấy được đếm thêm một lần. Nếu bạn bỏ các bước đi bị từ chối ra ngoài thì trên và dưới thay phiên nhau, và mỗi bên được một nửa.
:::

```go file=examples/F5/dice/dice.go region=levels
// Levels lets one molecule move between two levels, with the rule of Metropolis.
// The gap is the energy between them, divided by kT. It gives the share of the
// moves after which the molecule is on the upper level.
func Levels(gap float64, moves int, r *rand.Rand) float64 {
    level, up := 0, 0
    for i := 0; i < moves; i++ {
        next := 1 - level
        climb := float64(next-level) * gap
        if climb <= 0 || r.Float64() < math.Exp(-climb) {
            level = next
        }
        up = up + level
    }
    return float64(up) / float64(moves)
}
```

Hai mức có tên là 0 và 1, nên `1 - level` luôn là mức kia. Dấu `||` nghĩa là "hoặc": chương trình chỉ nhìn đến xúc xắc khi bước đi hướng lên. Dòng `up = up + level` đến sau chỗ lựa chọn và đứng bên ngoài nó. Chính ở đây, bước đi bị từ chối được đếm.

```go file=examples/F5/cmd/10-levels/main.go region=share
    for moves := 100; moves <= 1000000; moves = moves * 10 {
        fmt.Printf("%7d moves: %.4f\n", moves, dice.Levels(1, moves, dice.New(seed)))
    }
```

```text
$ go run ./F5/cmd/10-levels
seed 10
    100 moves: 0.2600
   1000 moves: 0.2700
  10000 moves: 0.2718
 100000 moves: 0.2713
1000000 moves: 0.2693
...
```

Dòng cuối của kết quả in ra được bỏ bớt ở đây. Nó thuộc về @sec:rnd-ladder.

## Vì sao nó kết thúc ở Boltzmann {#sec:rnd-balance}

::: derivation der:rnd-two-level-balance (Sự cân bằng của hai mức) {lean="none: một đoạn đại số ngắn với sự cân bằng của các bước đi, người đọc kiểm tra bằng số"}
*Bước 1.* Hãy nghĩ đến nhiều phân tử, tất cả đều theo quy tắc này. Một phần $q$ ở trên, và phần $1 - q$ ở dưới.

*Bước 2.* Trong một bước đi, mọi phân tử ở trên đều xuống. Đó là phần $q$. Trong những phân tử ở dưới, một phần $b = \mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ đi lên. Đó là $(1 - q)\,b$.

*Bước 3.* Các phần giữ nguyên khi số đi lên bằng số đi xuống:

$$ (1 - q)\,b = q. $$

*Bước 4.* Vậy $q/(1-q) = b$. Mức trên so với mức dưới là $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ so với 1. Đây chính là định luật Boltzmann. Giải ra $q$, ta được

$$ q = \frac{b}{1 + b} = \frac{1}{1 + \mathrm{e}^{\Delta E/k_\mathrm{B}T}}. $$
:::

::: figure fig:rnd-balance {fig=f5-10-balance-of-moves width=1}
Sự cân bằng với khoảng cách bằng một $k_\mathrm{B}T$, cho 1000 phân tử. Trong 731 phân tử ở dưới có 269 đi lên, và cả 269 phân tử ở trên đều đi xuống.
:::

::: example ex:rnd-two-levels (Khoảng cách bằng một kT)
Với $\Delta E = k_\mathrm{B}T$, công thức cho $q = 1/(1 + \mathrm{e}) = 0{,}2689$. Một triệu bước đi cho 0,2693.

Bây giờ hãy phá quy tắc: giữ mọi bước đi, kể cả mỗi bước đi lên. Khi ấy phân tử đi lên, xuống, lên, xuống, và tỉ lệ là 0,500 với mọi khoảng cách và mọi nhiệt độ. Chương trình chạy mà không kêu ca gì, và con số trông cũng hợp lí. Nhưng đó là câu trả lời cho một phân tử chẳng hề cảm thấy khoảng cách.
:::

::: figure fig:rnd-always {fig=f5-10-always-accept width=1}
Tỉ lệ của mức trên khi thêm dần các bước đi. Đường thấp theo đúng quy tắc và kết thúc ở 0,269. Đường cao giữ mọi bước đi và kết thúc ở một nửa.
:::

Khi nóng lên thì sao? Khoảng cách vẫn thế, còn $k_\mathrm{B}T$ lớn lên. Vậy khoảng cách bớt quan trọng đi, và nhiều bước đi lên được giữ hơn. Ở nhiệt độ cao, tỉ lệ lại gần một nửa, và không bao giờ vượt qua một nửa.

::: figure fig:rnd-warm {fig=f5-10-warm-the-two-levels width=1 interactive=warm-the-two-levels}
Tỉ lệ của mức trên theo nhiệt độ, nhiệt độ tính bằng đơn vị là khoảng cách. Đường kẻ là công thức, và các chấm là những lượt chạy của chương trình, mỗi lượt 20 000 bước đi. Trên trang web, bạn thay đổi nhiệt độ.
:::

## Nhiều hơn hai {#sec:rnd-ladder}

Với hai mức thì công thức dễ hơn chương trình. Vậy cần xúc xắc làm gì? Vì quy tắc đòi hỏi rất ít. Nó so chỗ bạn đang đứng với chỗ bạn có thể đến. Nó không bao giờ cần tổng trên mọi chỗ, mà với một chất lỏng thì không ai tính nổi tổng ấy.

Hãy lấy một cái thang có mười bậc, bậc sau cao hơn bậc trước $0{,}5\,k_\mathrm{B}T$. Một đồng xu quyết định phân tử thử đi lên hay đi xuống. Bước nào đi ra ngoài đầu thang thì bị từ chối, và chỗ đang đứng được đếm thêm một lần. Đừng cho phân tử đi vào phía trong để thay: khi ấy bước đi từ đầu thang sang bậc bên cạnh sẽ được thử nhiều gấp đôi lối về, và các tỉ lệ sẽ sai. Phần còn lại của quy tắc vẫn như cũ.

::: figure fig:rnd-ladder {fig=f5-10-ladder-of-levels width=1}
Mười mức cách đều nhau nửa $k_\mathrm{B}T$. Các cột là tỉ lệ sau 200 000 bước đi của chương trình, và các vòng tròn nhỏ là định luật Boltzmann.
:::

Chương trình `10-levels` in mười tỉ lệ ấy ở dòng cuối:

```text
ten levels: 0.394 0.241 0.147 0.089 0.054 0.032 0.020 0.012 0.007 0.004
```

Mỗi bậc có tỉ lệ bằng 0,61 lần tỉ lệ của bậc ngay dưới, vì $\mathrm{e}^{-0{,}5} = 0{,}61$ (@sec:cha-ladder). Không ai nói cho chương trình biết điều đó. Nó chỉ biết cách đi từ bậc này sang bậc bên cạnh.

Hãy cẩn thận với độ xê dịch. Trong một chuyến đi, mỗi chỗ là láng giềng của chỗ trước, nên 200 000 bước đi không phải là 200 000 lần thử chẳng biết gì về nhau. Quy luật $1/\sqrt n$ vẫn nói độ xê dịch giảm ra sao, nhưng nó bắt đầu từ một con số lớn hơn. Cách chắc chắn là cách của @fig:rnd-fan: chạy với nhiều hạt giống, rồi xem các câu trả lời cách nhau bao xa.

::: check chk:up-and-down-two-levels
1. Trong @fig:rnd-check-metropolis, những bước đi nào được giữ mà không cần xúc xắc?
2. Khoảng cách là $2\,k_\mathrm{B}T$. Một bước đi lên được giữ với xác suất bao nhiêu, và bao nhiêu phần ở mức trên?
3. Một chương trình chỉ đếm những bước đi được giữ. Nó tìm được tỉ lệ nào cho mức trên trong hai mức?
4. Quy tắc Metropolis có cho bạn biết một phân tử đi lên *nhanh* đến đâu không?
:::

::: figure fig:rnd-check-metropolis {fig=f5-10-check-metropolis width=0.9}
Dùng cho câu 1 của phần tự kiểm tra ở trên. Bốn bước đi trên một cái thang có các mức không cách đều nhau.
:::

Bạn đã theo dõi hàng nghìn phân tử mà chưa chạm vào phân tử nào. Đã đến lúc làm việc với ba mươi cái mà bạn cầm được trong tay.
