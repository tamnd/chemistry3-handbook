---
title: Đó có phải argon không?
source: content/Q2-computational-chemistry/09-balls-and-springs/06-is-it-argon.md
source_hash: "38345422"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhiệt kế trong cốc argon lỏng chạm vào vô số nguyên tử và chỉ một con số. Cái hộp của ta có 108 quả cầu và không có nhiệt kế. Nhiệt độ của nó là bao nhiêu?

## Nhiệt độ lấy từ chuyển động {#sec:spr-warm}

Tập P6 đã thấy rằng năng lượng chuyển động trung bình của một nguyên tử không phụ thuộc vào gì khác ngoài nhiệt độ (@law:stp-equipartition). Ta lật ngược điều này lại: ta đo chuyển động, rồi gọi kết quả là nhiệt độ.

::: law law:spr-temperature (Nhiệt độ của một cái hộp) {lean="none: một định nghĩa kèm một tổng, lấy lại từ Tập P6"}
Hãy cộng năng lượng chuyển động của cả $N$ quả cầu. *Nhiệt độ* của cái hộp là $T$ trong
<!-- chb:allow U003 v is a speed here -->
$$ \sum_i \tfrac12 m v_i^2 = \tfrac32\,(N-1)\,k_\mathrm{B}T . $$ {#eq:spr-temperature}
Tính cho một mol hộp thì $R$ đứng ở chỗ của $k_\mathrm{B}$.
:::

Mỗi quả cầu có $\tfrac32k_\mathrm{B}T$. Vì sao là $N-1$ chứ không phải $N$? Lúc đầu ta đã lấy đi chuyển động chung của mọi quả cầu, để cái hộp không bay đi nguyên cả khối. Các lực đẩy không bao giờ đem nó trở lại, vì mỗi lực đẩy lên một quả cầu đều lấy từ một quả khác. Vậy vận tốc của quả cầu cuối cùng do những quả kia quyết định, và nó không được tính.

```go file=examples/Q2/balls/balls.go region=motion
// Motion gives the energy of the motion, and the temperature that belongs to it.
func (b *Box) Motion() (energy, kelvin float64) {
    for _, v := range b.V {
        energy += b.Mass / 2 * (v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
    }
    return energy, 2 * energy / (3 * float64(len(b.V)-1) * R)
}
```

Hãy kiểm tra với dòng đầu của lần chạy ở Mục 5. Chuyển động có 533,8 kJ/mol. Khi đó $T = 2\times533{,}8/(3\times107\times0{,}0083145) = 400$ K, đúng như ta đã yêu cầu.

## Từ một tinh thể đến một chất lỏng {#sec:spr-order}

Cái hộp mất một nửa độ ấm của nó trong nửa picô giây (@fig:spr-order). Nó đi đâu? Vào các cặp. Trong tinh thể, mỗi quả cầu ngồi ở đáy một thung lũng, và cú đẩy ném tất cả chúng lên các vách. Từ đó năng lượng được chia giữa chuyển động và vị trí. Trật tự thì cần lâu hơn. Một quả cầu trước hết phải len qua các láng giềng của nó, và việc đó mất vài cú va chạm.

::: figure fig:spr-order {fig=q2-09-order-is-lost width=1}
Ba picô giây đầu của lần chạy đầu tiên. Bên trái: trật tự. Bên phải: nhiệt độ.
:::

Có phải cú đẩy nào cũng làm ra chất lỏng không? Chúng tôi đã thử những cú đẩy khác. Với 150 hoặc 200 K, trật tự ở gần 0,7 suốt cả 10 ps. Với 300 K trở lên thì nó mất. Với 250 K thì tuỳ hạt giống: ba hạt giống cho 0,02, 0,25 và 0,64. Điều này không nói rằng argon nóng chảy ở một nhiệt độ nào đó trong khoảng ấy. Một tinh thể không có bề mặt, chỉ có 108 quả cầu và mười picô giây, thì cầm cự quá lâu.

Sau lần chạy đầu tiên, cái hộp có khoảng 200 K. Như thế quá nóng so với chất lỏng đã được đo, vốn ở 85 K. Vì vậy chúng tôi làm lần chạy thứ hai, gọi là *lần chạy yên*. Trong 10 ps, cứ mỗi nửa picô giây chúng tôi đặt mọi vận tốc trở lại 85 K. Đó là một cách làm nguội thô sơ; Tập Q5 có những cách tốt hơn. Rồi chúng tôi để yên cái hộp trong 20 ps, và chỉ phần này được tính.

Nhiệt độ không đứng yên, dù không ai chạm vào hộp (@fig:spr-shakes). Nó nhảy giữa 73 và 98 K, với độ phân tán 4,6 K. Với 108 quả cầu, đây không phải là sai số. Năng lượng lúc nào cũng đi qua đi lại giữa chuyển động và vị trí. Trong một cái cốc, chuyện ấy cũng xảy ra ở từng góc nhỏ, và nhiệt kế chỉ giá trị trung bình trên mọi góc.

::: figure fig:spr-shakes {fig=q2-09-temperature-shakes width=1}
Nhiệt độ của 108 quả cầu trong 20 ps của lần chạy yên. Dải màu cho biết độ phân tán ở hai phía của giá trị trung bình.
:::

@fig:spr-speeds cho thấy các tốc độ phân bố ra sao. Đường đen là quy tắc Maxwell của Tập P1 (@eq:gas-maxwell). Ở đó nó là quy tắc cho một chất khí, còn đây là những quả cầu trong một đám đông. Nó vẫn khớp, vì các tốc độ không để ý láng giềng ở gần đến đâu. Không ai đặt đường cong này vào chương trình. Các quả cầu tìm ra nó bằng cách va vào nhau.

::: figure fig:spr-speeds {fig=q2-09-spread-of-speeds width=1}
Tốc độ của các quả cầu ở 40 khoảnh khắc của lần chạy yên, và đường cong Maxwell cho 86,4 K.
:::

## Bên cạnh chất lỏng đo được {#sec:spr-beside}

Bây giờ đến câu hỏi của mục này. Ở Tập P6 bạn đã gặp $g(r)$, số láng giềng ở một khoảng cách, chia cho số mà sự ngẫu nhiên sẽ đặt vào đó (@eq:rdf-g). Để lấy nó từ cái hộp, hãy đếm các cặp theo từng lớp, rồi chia.

```go file=examples/Q2/balls/balls.go region=shells
// Shells counts the pairs in shells of the given width, up to half of the side.
func (b *Box) Shells(width float64) []int {
    n := make([]int, int(b.Side/2/width))
    for i := range b.X {
        for j := 0; j < i; j++ {
            _, r := b.Gap(i, j)
            if k := int(r / width); k < len(n) {
                n[k]++
            }
        }
    }
    return n
}

// Chance is the number of pairs that a shell would hold if the balls were anywhere.
func (b *Box) Chance(from, to float64) float64 {
    n := float64(len(b.X))
    room := 4 * math.Pi / 3 * (to*to*to - from*from*from)
    return n / 2 * n * room / (b.Side * b.Side * b.Side)
}
```

Các lớp dừng ở nửa cạnh, vì xa hơn thì một quả cầu sẽ gặp các bản sao của chính nó. Từ `quiet` đứng sau hạt giống và bước sẽ khởi động lần chạy thứ hai. Đây là những dòng đầu của thứ nó in ra:

```text
$ go run ./Q2/cmd/09-first-run 1 10 quiet
quiet run, 20 ps, mean temperature 83 K
shell/nm      pairs   chance  ratio
0.30-0.33       0.5     43.0   0.01
0.33-0.36      60.2     51.5   1.17
0.36-0.39     184.9     60.9   3.04
0.39-0.42     163.7     71.0   2.31
0.42-0.45     107.9     81.9   1.32
0.45-0.48      75.7     93.6   0.81
0.48-0.51      62.8    106.0   0.59
0.51-0.54      61.3    119.3   0.51
0.54-0.57      72.9    133.3   0.55
0.57-0.60      95.8    148.1   0.65
```

Hãy đọc lớp thứ ba. Từ 0,36 đến 0,39 nm có trung bình 185 cặp, còn sự ngẫu nhiên sẽ cho 61. Tỉ số là 3,0.

Chương trình này cho trung bình 83 K. Nghiên cứu dài hơn của chúng tôi, nơi lấy ra các hình, được viết bằng một ngôn ngữ khác. Nó có cùng chỗ xuất phát và cùng quy tắc, và nó cho 86 K. Hai chương trình làm tròn các chữ số cuối theo hai cách khác nhau. Sau mười picô giây va chạm hoặc hơn, chỗ khác nhau nhỏ xíu ấy đã lớn lên, và không quả cầu nào còn ở chỗ của bạn sinh đôi với nó. Chỉ các giá trị trung bình là gần nhau. 3 K giữa chúng vào cỡ độ phân tán giữa hai lần chạy. Bây giờ ta đặt các lớp của lần chạy yên lên trên các lớp đo được (@fig:spr-beside).

::: figure fig:spr-beside {fig=q2-09-box-beside-the-liquid width=1}
Màu đen: $g(r)$ của argon lỏng ở 85 K, đo bằng neutron (Tập P6, Chương 11). Vòng tròn rỗng: lần chạy yên, tính với 108 quả cầu.
:::

| | lần chạy | đo được |
| --- | ---: | ---: |
| chỗ của đỉnh thứ nhất, nm | 0,375 | 0,364 |
| chiều cao của đỉnh thứ nhất | 3,2 | 3,1 |
| chỗ của thung lũng, nm | 0,53 | 0,52 |
| chỗ của đỉnh thứ hai, nm | 0,72 | 0,70 |
| số láng giềng cho đến 0,52 nm | 12,5 | 12,1 |

Table: Cái hộp và chất lỏng, cả hai ở gần 85 K. Lần chạy có các lớp dày 0,01 nm.

Một quy tắc có hai con số đã làm ra hai lớp của một chất lỏng thật. Các đỉnh nằm xa quá 2 đến 3 %. Có phải hộp quá nhỏ không? Tập P6 có một cái hộp 500 quả cầu với cùng đường cong của cặp, và đỉnh thứ nhất của nó ở 0,376 nm (@sec:rdf-model-test). Vậy cỡ của hộp không phải là lí do. Lí do là đường cong của cặp.

Và bây giờ là gáo nước lạnh. *Một cái đỉnh khớp nhau là một phép thử yếu.* Những quả cầu không hề hút nhau cũng có đỉnh thứ nhất. Tập P6 đã thấy điều đó khi đếm những que cứng trên một hàng (@fig:rdf-fuller). Cái đỉnh nói rằng các quả cầu có một cỡ và đứng sát nhau. Nó nói rất ít về lực hút. Một phép thử mạnh hơn cần một con số phụ thuộc vào lực hút, chẳng hạn nhiệt hoá hơi (@sec:rdf-energy). Tập P6 đã làm phép thử này với 500 quả cầu của nó, và ở đó các quả cầu giữ nhau quá chặt, 8 đến 10 %.

## Điều một cái hộp nhỏ bỏ ra ngoài {#sec:spr-small}

Giả sử không có bản sao mà có vách cứng. Bao nhiêu quả cầu sẽ nằm trong lớp đầu tiên sát vách? Lớp ấy dày bằng khoảng cách đến một láng giềng, 0,37 nm. Phần không gian bên trong có cạnh $1{,}72 - 2\times0{,}37 = 0{,}98$ nm. Nó chiếm $(0{,}98/1{,}72)^3 = 0{,}18$ thể tích. Vậy 82 % số quả cầu sẽ nằm sát vách.

Ngay cả với một triệu quả cầu, 6 % trong số đó vẫn cảm thấy một cái vách (@fig:spr-small-box). Có các bản sao thì không quả nào cảm thấy vách. Nhưng một cái hộp nhỏ có bản sao lại có những khuyết điểm riêng. Ở 1,72 nm, một quả cầu không thấy ai lạ mà thấy chính nó. Những sóng dài hơn cạnh hộp không thể có mặt trong hộp. Và sẽ không có gì hiếm xảy ra: nếu cứ một triệu nguyên tử thì có một nguyên tử làm điều gì đó một lần trong một nanô giây, cái hộp của ta sẽ không cho thấy điều ấy trong 20 picô giây của nó.

::: figure fig:spr-small-box {fig=q2-09-small-box-small-truth width=1}
Bên trái: một cái hộp 108 quả cầu, cắt mở ra, với lớp sát vách của nó. Bên phải: phần quả cầu nằm sát vách trong những hộp lớn hơn, tính như trong bài.
:::

## Hạt giống khác, lần chạy khác {#sec:spr-seeds}

Trong @fig:spr-two-seeds, cùng một quả cầu đi hai lối khác nhau. Vậy một lối đi riêng lẻ không phải là một kết quả. Không ai nói được quả cầu 17 của một chất lỏng thật ở đâu sau 20 ps, và lần chạy cũng không nói điều đó.

::: figure fig:spr-two-seeds {fig=q2-09-two-seeds-two-runs width=1 interactive=two-seeds-two-runs}
Lần chạy yên với hai hạt giống, do máy tính ra. Bên trái: lối đi của cùng một quả cầu, nhìn từ trên xuống. Bên phải: trung bình của nhiệt độ từ lúc đầu đến từng khoảnh khắc. Trên trang web, bạn đi tới theo thời gian.
:::

Các giá trị trung bình thì là kết quả, nhưng hãy xem chúng khớp nhau đến đâu: 86,4 và 87,8 K. Mỗi đường bên phải đều phẳng lặng ở cuối, và bạn có thể nghĩ rằng chữ số cuối là chắc chắn. Không phải vậy. Hạt giống thứ hai dời giá trị trung bình đi 1,4 K. *Một lần chạy không biết sai số của chính nó.* Hãy chạy ít nhất hai lần, hay hơn là năm, và ghi độ phân tán giữa các lần.

Chạy lâu hơn thì đỡ được phần ngẫu nhiên. Nó không giúp gì với một đường cong của cặp bị sai, một điện tích sai hay một phản ứng mà mô hình không cho thấy được. Những sai số ấy vẫn y nguyên sau một micrô giây.

## Ba lí do {#sec:spr-reasons}

Vậy lần chạy này không phải là một phép đo argon:

1. *Đường cong của cặp là do ta đặt vào.* Lần chạy cho thấy điều suy ra từ đường cong ấy. Nếu đường cong sai, lần chạy cũng sai, sai một cách ngăn nắp.
2. *Cái hộp thì nhỏ.* Nó có 108 quả cầu và là láng giềng của chính mình.
3. *Thời gian thì ngắn, và chỗ xuất phát là do ta chọn.* Hai hạt giống khác nhau nhiều hơn chữ số cuối.

Nó có ích gì? Nó nối một quy tắc cho hai nguyên tử với một chất lỏng. Nếu ta đổi độ sâu của đường cong, ta thấy chuyện gì xảy ra với các đỉnh. Không phép đo nào trên argon làm được điều này. Rahman làm công trình đầu tiên như thế, cho một chất lỏng với một đường cong của cặp thuộc dạng này, vào năm 1964, với 864 quả cầu [@rahman1964]. Đường cong láng giềng của ông khớp tốt với đường cong đo được. Các quả cầu lan đi trong hộp chậm quá khoảng 15 %.

Một cái hộp ở nhiệt độ không đổi, những lần chạy đủ dài và các năng lượng tự do là chuyện của Tập Q5.

::: check chk:spr-run
1. @fig:spr-check-run có bốn câu về lần chạy của ta. Những câu nào là công bằng?
2. Một cô bạn cho cái hộp chạy dài gấp đôi thời gian và được đúng cái đỉnh thứ nhất ấy. Cô nói: "Vậy đường cong của cặp là đúng." Bạn trả lời sao?
:::

::: figure fig:spr-check-run {fig=q2-09-check-what-the-run-shows width=1}
Bốn câu về lần chạy.
:::
