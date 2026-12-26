---
title: Từ một con số đến một vị trí
source: content/F5-programming-and-data-for-chemists/04-plots/01-from-a-number-to-a-place.md
source_hash: a595e83f
translator: agent:vi-2026-12
reviewed_by: ""
---

Màn hình và tờ giấy không biết giây là gì. Chúng chỉ biết vị trí. Màn hình đếm vị trí bằng *điểm ảnh*, những ô vuông nhỏ xếp thành dòng và cột. Vậy câu hỏi đầu tiên của mọi đồ thị là: 24 giây nằm ở điểm ảnh nào?

## Phần đường đã đi {#sec:plt-share}

Hai cái thước đủ để trả lời. Đặt một thước chia theo giây, từ 0 đến 60, lên trên một thước chia theo điểm ảnh, từ 60 đến 460, sao cho hai đầu trùng nhau (@fig:plt-rulers). Từ 24 s đi thẳng xuống, rồi đọc.

::: figure fig:plt-rulers {fig=f5-04-number-to-pixel width=1}
Hai thước có hai đầu trùng nhau. Trên cả hai, con số đã đi được cùng một phần đường.
:::

Thứ giống nhau trên cả hai thước là *phần đường* đã đi. 24 s nằm ở 0,4 quãng đường từ 0 đến 60. Vậy vị trí của nó nằm ở 0,4 quãng đường từ điểm ảnh 60 đến điểm ảnh 460, tức là điểm ảnh 220. Bí mật của đồ thị chỉ có thế, và viết ra được trong một dòng.

::: derivation der:plt-scale (Quy tắc từ con số đến vị trí) {lean="none: đường thẳng qua hai điểm, hai dòng đại số ở trường"}
Một trục đi từ số $\text{lo}$ đến số $\text{hi}$. Trên trang giấy nó đi từ vị trí $a$ đến vị trí $b$. Số $v$ nằm ở đâu?

1. Phần đường mà $v$ đã đi là $(v - \text{lo})/(\text{hi} - \text{lo})$. Nó bằng 0 tại $\text{lo}$ và bằng 1 tại $\text{hi}$.
2. Vị trí $p$ đã đi cùng một phần đường như thế từ $a$ đến $b$:
$$ p = a + \frac{v - \text{lo}}{\text{hi} - \text{lo}}\,(b - a). $$ {#eq:plt-scale}
3. Muốn đi ngược lại, hãy giải ra $v$. Các chữ đổi chỗ cho nhau theo từng cặp:
$$ v = \text{lo} + \frac{p - a}{b - a}\,(\text{hi} - \text{lo}). $$ {#eq:plt-back}
:::

Một quy tắc như thế gọi là [thang đo]{.idx}. Bước 3 cho thấy đường về cũng là một thang đo, từ $[a, b]$ sang $[\text{lo}, \text{hi}]$. Bạn cần đến nó khi trong tay chỉ có một đồ thị. Ai đó in nó ra ba mươi năm trước, bảng số đã mất, còn bạn thì cần các con số.

Hãy để ý xem quy tắc *không* đòi hỏi điều gì. Không chỗ nào trong đó bắt $b$ phải lớn hơn $a$. Điều này có ích cho ta ngay lập tức.

::: example ex:plt-pixel (Một số đo, hai điểm ảnh)
Sau 24 s dưới ánh đèn, độ hấp thụ của phẩm màu là 0,150. Trục thời gian đi từ 0 đến 60 s, giữa hai điểm ảnh 60 và 460. Trục độ hấp thụ đi từ 0 đến 0,25. Nó cao 300 điểm ảnh, và phía trên nó để trống 20 điểm ảnh.

*Theo x:* $60 + \dfrac{24}{60} \times 400 = 220$.

*Theo y:* màn hình đếm các dòng từ trên xuống. Vậy đầu trên, 0,25, nằm ở điểm ảnh 20, còn đầu dưới, 0, nằm ở điểm ảnh 320. Ta lấy $a = 320$ và $b = 20$. Khi đó $320 + \dfrac{0{,}150}{0{,}25} \times (20 - 320) = 320 - 180 = 140$.

Số đo trở thành một điểm cách mép trái 220 điểm ảnh và cách mép trên 140 điểm ảnh.
:::

::: figure fig:plt-down {fig=f5-04-down-is-more width=1}
Con số lớn dần khi đi lên, điểm ảnh lớn dần khi đi xuống. Một thang đo có $a > b$ lo được việc này.
:::

Quên cú lật ấy thì đồ thị của bạn lộn ngược. Phẩm màu sẽ có vẻ xanh thêm dưới ánh đèn. Chương trình không hề phàn nàn, vì con số nào cũng nằm đúng chỗ mà quy tắc đã đặt.

## Quy tắc ấy trong Go {#sec:plt-scale-go}

Một đồ thị cần hai thang đo, mỗi trục một cái, và mỗi thang dùng cho mọi điểm. Lần nào cũng viết lại bốn đầu mút thì thật chán. Có thể đưa các đầu mút vào một lần, rồi nhận về một thứ biết sẵn chúng không? Trong Go thì được. Một hàm có thể trả về một con số, một đoạn chữ hay một slice, và cũng có thể trả về *một hàm khác*. Bạn khai báo điều đó ở chỗ ghi kiểu của kết quả: `func(float64) float64` là kiểu "hàm nhận một con số và cho một con số".

```go file=examples/F5/plot/scale.go region=scale
// Scale gives the rule that puts lo at a and hi at b, on a straight line.
func Scale(lo, hi, a, b float64) func(float64) float64 {
    return func(v float64) float64 {
        return a + (v-lo)/(hi-lo)*(b-a)
    }
}
```

Hãy đọc nó từ ngoài vào. `Scale` nhận bốn đầu mút. Thứ nó trả về là một hàm mới không có tên, và dòng ở giữa chính là @eq:plt-scale. Hàm bên trong ấy vẫn biết `lo`, `hi`, `a` và `b` sau khi `Scale` đã chạy xong. Nó mang các biến ấy đi theo [@gospec2026]. Toàn bộ chương trình nằm trong thư mục `examples/F5/plot` ở kho mã của cuốn sách.

Giờ ta làm hai thang đo rồi dùng chúng:

```go file=examples/F5/cmd/04-scale/main.go region=use
x := plot.Scale(0, 60, 60, 460)
y := plot.Scale(0, 0.25, 320, 20)
fmt.Println(x(24), y(0.15))
```

```text
220 140
```

`x` là một biến như mọi biến khác, chỉ có điều thứ nằm trong đó là một quy tắc. Vì vậy bạn viết được `x(24)`. Hai con số in ra đúng là hai con số ta đã tìm được bằng bút chì.

Đường về không cần hàm mới, chỉ cần đổi thứ tự các đầu mút:

```go file=examples/F5/cmd/04-scale/main.go region=back
second := plot.Scale(60, 460, 0, 60)
fmt.Println(second(220), second(x(24)))
```

```text
24 24
```

Đi rồi về thì gặp lại con số ban đầu. Bạn đã biết loại bài kiểm thử này từ Chương 2: phải có một thứ giữ nguyên.

Điều gì làm nó hỏng? Hãy cho `lo` bằng `hi`, chẳng hạn khi mọi số đo đều như nhau. Khi đó phần đường là một thứ chia cho 0. Go không làm ầm lên mà đưa cho bạn `NaN` hoặc một số vô cùng lớn. Vì vậy ai gọi `Scale` thì phải nhìn các đầu mút trước đã. Chương trình của chúng ta sẽ làm việc đó ở dưới.

## Đồ thị bằng chữ {#sec:plt-text}

Có quy tắc này rồi, bạn vẽ được ngay mà không cần chương trình vẽ hình nào. Hãy xoay trang giấy một phần tư vòng cho thời gian chạy xuống dưới, và lấy các kí tự trên một dòng làm điểm ảnh. Ở đây mười hai số đo của phẩm màu nằm trong hai slice, `seconds` và `readings`.

```go file=examples/F5/cmd/04-fading/main.go region=text
func text() {
    column := plot.Scale(0, 0.25, 0, 50)
    for i, t := range seconds {
        fmt.Printf("%2.0f s |", t)
        place := int(math.Round(column(readings[i])))
        for k := 0; k < place; k++ {
            fmt.Print(" ")
        }
        fmt.Println("*")
    }
}
```

Thang đo chạy từ cột 0 đến cột 50. `math.Round` làm tròn đến số nguyên gần nhất, vì không có nửa cột. Rồi vòng lặp bên trong in ra bấy nhiêu dấu cách, và sau đó là một ngôi sao. Kết quả là thế này:

::: figure fig:plt-in-text {fig=f5-04-plot-in-text width=1}
Kết quả in ra của `go run ./F5/cmd/04-fading`. Mười hai dòng chữ, và bạn thấy các số đo giảm dần, về cuối thì giảm chậm hơn.
:::

Đây không phải trò chơi. Nó chạy trên mọi máy, kể cả một máy ở xa mà bạn chỉ gõ được từng dòng lệnh. Một đồ thị như thế trong phút đầu tiên đã cứu nhiều người khỏi mất cả buổi chiều. Hãy nhìn các số đo trước khi tính toán với chúng.

## Một bức hình cũng là chữ {#sec:plt-picture}

Một chương trình chỉ biết viết chữ có làm ra được một bức hình thật không? Có, vì có một ngôn ngữ cho hình vẽ mà bản thân nó là chữ. Tên nó là *SVG*, và trình duyệt nào cũng đọc được. Một điểm là một dòng trong đó:

```text
<circle cx="220.0" cy="140.0" r="4"/>
```

Dòng này nói: một hình tròn đặc, tâm cách mép trái 220 điểm ảnh và cách mép trên 140 điểm ảnh, bán kính 4. Hai số `cx` và `cy` chính là thứ hai thang đo của ta cho ra. Vậy việc còn lại chỉ là viết những dòng như thế theo một thứ tự hợp lí.

Trước hết ta nói với chương trình đồ thị *là* gì. Nó là một cái hộp có nhiều phần, một `struct`, như ở Chương 2:

```go file=examples/F5/plot/write.go region=plot
// Plot is a set of points, the words at its axes, and the window through
// which you see them.
type Plot struct {
    X, Y           []float64
    XWords, YWords string  // the quantity and its unit
    Left, Right    float64 // the window along x
    Bottom, Top    float64 // the window along y
}
```

[Cửa sổ]{.idx} là khoảng số mà bạn nhìn thấy. Chữ ghi ở các trục có mặt trong hộp ngay từ đầu, vì một điểm không có lời thì chẳng có nghĩa gì.

Câu hỏi tiếp theo là đoạn chữ sẽ đi đâu: ra màn hình, vào một tệp, hay vào một bài kiểm thử để đọc? Ta không muốn quyết định điều đó bên trong hàm. Go có một kiểu cho "thứ nhận lấy những gì được viết ra", tên là `io.Writer`. Màn hình là một thứ như vậy, tệp cũng vậy. Hàm `fmt.Fprintf` làm việc như `fmt.Printf`, nhưng đối số đầu tiên của nó là một *writer* như thế:

```text
fmt.Fprintf(w, "%.1f mg\n", mass)
```

Vậy hàm vẽ nhận một writer `w` và một đồ thị `p`.

```go file=examples/F5/plot/write.go region=write
// Write sends the plot to w, as a text that a browser shows as a picture.
func Write(w io.Writer, p Plot) error {
    if err := p.fault(); err != nil {
        return err
    }
    x := Scale(p.Left, p.Right, 60, 460)
    y := Scale(p.Bottom, p.Top, 320, 20)
    text := head + paper + frame
    xticks, yticks := Ticks(p.Left, p.Right, 8), Ticks(p.Bottom, p.Top, 8)
    for _, v := range xticks {
        text = text + fmt.Sprintf(below, x(v), x(v), decimals(xticks), v)
    }
    for _, v := range yticks {
        text = text + fmt.Sprintf(side, y(v), y(v)+5, decimals(yticks), v)
    }
    text = text + fmt.Sprintf(names, safe(p.XWords), safe(p.YWords))
    for i := range p.X {
        text = text + fmt.Sprintf(point, x(p.X[i]), y(p.Y[i]))
    }
    _, err := fmt.Fprintf(w, "%s</svg>\n", text)
    return err
}
```

Trông thì dài, nhưng nó đi qua đồ thị đúng theo thứ tự bạn vẽ bằng tay: tờ giấy, vạch chia ở dưới, vạch chia ở bên cạnh, chữ, rồi các điểm. Những cái tên `head`, `below`, `point` và các tên tương tự là những mẩu SVG viết sẵn, có chừa chỗ trống cho các con số. Chẳng hạn `point` là dòng vẽ hình tròn. Hàm `Ticks` là chuyện của mục sau. Cuối cùng cả đoạn chữ được đưa cho writer trong một lần.

Bạn chạy nó bằng một dòng. Dấu `>` đưa những gì chương trình viết ra vào một tệp, rồi bạn mở tệp bằng trình duyệt:

```text
$ go run ./F5/cmd/04-fading picture > dye.svg
```

Tệp có 31 dòng. Ba điểm cuối và phần kết trông như sau:

```text
<circle cx="393.3" cy="201.2" r="4"/>
<circle cx="426.7" cy="213.2" r="4"/>
<circle cx="460.0" cy="219.2" r="4"/>
</svg>
```

Trước khi vẽ bất cứ thứ gì, phương thức `fault` xem lại đồ thị. Nó đòi mỗi x phải có một y, cả hai trục phải có chữ, cửa sổ không được rỗng, và mọi điểm phải nằm trong cửa sổ. Bỏ chữ đi thì không có hình:

```text
an axis has no words: name the quantity and its unit
```

Còn một điểm nằm ngoài cửa sổ thì không bị lặng lẽ bỏ rơi. Hãy cho cửa sổ kết thúc ở 50 s, và chương trình báo `point 11, x = 55 and y = 0.089, lies outside the window`: điểm thứ 11 nằm ngoài cửa sổ. Nhiều chương trình bỏ một điểm như thế mà không nói gì. Ta sẽ gặp lại chuyện này ở bài thực hành, nơi mười bốn năm bị thiếu.

## Cửa sổ là một lựa chọn {#sec:plt-window}

Chương trình không chọn cửa sổ. Bạn chọn, và lựa chọn ấy có hậu quả.

::: figure fig:plt-window {fig=f5-04-stretch-the-window width=1 interactive=stretch-the-window}
Phẩm màu từ 5 s đến 60 s, trong cửa sổ từ 0 đến 0,25. Đường cong đi xuống hết 48 phần trăm chiều cao. Trên trang mạng, bạn dời hai đầu của trục, và cùng một đường cong trở nên thoai thoải hay dốc đứng.
:::

Độ hấp thụ giảm 59 phần trăm từ 5 s đến 60 s. Đó là tính chất của phẩm màu và ngọn đèn. Còn *trên giấy* đường cong đi xuống bao xa là tính chất của cửa sổ. Với cửa sổ từ 0 đến 1, đường cong dùng 12 phần trăm chiều cao, và phẩm màu có vẻ kiên nhẫn. Với cửa sổ từ 0,08 đến 0,25, nó dùng 71 phần trăm, và phẩm màu như chết dần trước mắt bạn. Vì thế mấy chữ "giảm mạnh" trong một báo cáo là lời nói về cửa sổ. Hãy viết "giảm 59 phần trăm trong 55 giây".

Hình dạng của khung cũng có tác dụng như vậy (@fig:plt-shapes). Hình dạng tốt nhất là hình dạng cho mắt thấy những gì có để thấy: đường có thẳng không, có cong không, có bậc nào không? Trong một khung quá thấp, chỗ cong bị mất, vì đoạn nào cũng gần nằm ngang. Trong một khung quá hẹp nó lại mất, vì đoạn nào cũng gần thẳng đứng. Chỗ cong lộ ra rõ nhất khi đường lên hoặc xuống khoảng 45 độ. Bạn kiểm tra được bằng máy tính bỏ túi. Hãy làm cho một đường dốc thêm một phần mười. Ở 45 độ, nó quay đi 2,7 độ. Còn một đường thoải ở 6 độ, hay một đường dốc ở 84 độ, chỉ quay đi chừng nửa độ.

::: figure fig:plt-shapes {fig=f5-04-bank-to-45 width=1}
Oxygen trong không khí ở Mauna Loa, từ 1991 đến 2025, trong ba khung [@scripps2026]. Ở khung giữa bạn thấy được rằng sau những năm đầu, nó giảm nhanh hơn một chút.
:::

::: figure fig:plt-check-pixel {fig=f5-04-check-pixel width=1}
Dùng cho phần tự kiểm tra: một điểm, và các đầu mút của hai trục tính bằng con số và bằng điểm ảnh.
:::

::: check chk:from-a-number-to-a-place
1. Điểm trong @fig:plt-check-pixel ứng với thời gian nào và nồng độ nào?
2. Một người bạn viết `y := plot.Scale(0, 0.25, 20, 320)`. Đồ thị của phẩm màu đang phai sẽ trông ra sao?
3. Trong hình của ta, 60 s chiếm 400 điểm ảnh và 0,25 chiếm 300 điểm ảnh. Một điểm ảnh là bao nhiêu thời gian và bao nhiêu độ hấp thụ? Hình có cho thấy được khác biệt giữa 0,1500 và 0,1503 không?
4. Một báo cáo viết: "Đường cong ở trang 3 dốc hơn nhiều so với đường ở trang 7, vậy phản ứng thứ nhất nhanh hơn." Bạn nhìn vào đâu trước tiên?
:::
