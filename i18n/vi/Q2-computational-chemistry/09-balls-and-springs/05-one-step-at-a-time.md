---
title: Từng bước một
source: content/Q2-computational-chemistry/09-balls-and-springs/05-one-step-at-a-time.md
source_hash: "288ed500"
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ chưa có gì chuyển động. Ta có một công thức cho năng lượng của mọi cách xếp. Nó làm một tinh thể nóng chảy thế nào?

## Từ độ dốc đến chuyển động {#sec:spr-loop}

Độ dốc của năng lượng cho lực lên từng quả cầu. Lực làm đổi vận tốc của quả cầu, và vận tốc làm đổi chỗ của nó. Ở chỗ mới, lực đã khác. Cả cơ học chỉ có thế, và đó là một vòng tròn: để biết lực ở khoảnh khắc sau, bạn cần biết chỗ ở khoảnh khắc sau, và để biết chỗ thì bạn cần lực.

Máy tính cắt vòng tròn ấy ra bằng một khoảng thời gian ngắn $\Delta t$. Trong khoảng thời gian ngắn ấy nó coi như đã biết lực (@fig:spr-loop).

::: figure fig:spr-loop {fig=q2-09-loop-of-a-run width=0.95}
Một vòng của một lần chạy. Lần chạy đầu tiên của chương này đi 1000 vòng.
:::

::: definition def:spr-molecular-dynamics (Động lực học phân tử) {concept=molecular-dynamics lean="none: một cái tên cho một cách tính"}
**Động lực học phân tử** cho các nguyên tử của một mô hình chuyển động theo các định luật cơ học. Từ các vị trí nó tính ra lực, từ lực nó tính ra vị trí một chút thời gian sau, và cứ thế. Danh sách vị trí ở nhiều khoảnh khắc gọi là *quỹ đạo*.
:::

::: definition def:spr-time-step (Bước thời gian) {concept=time-step lean="none: một cái tên"}
**Bước thời gian** $\Delta t$ là khoảng thời gian giữa một lần tính lực và lần kế tiếp.
:::

Đây là một bộ đơn vị làm cho các con số nhỏ lại: nanomet, picô giây, gam trên mol và kilôjun trên mol. Chúng khớp với nhau mà không cần thừa số nào, vì 1 g/mol nhân (1 nm/ps)² là 1 kJ/mol. Tốc độ 1 nm/ps là 1000 m/s.

## Hai quả cầu và một cây bút chì {#sec:spr-by-hand}

Hai nguyên tử argon đứng yên cách nhau 0,45 nm. Điểm thấp nhất của năng lượng của chúng ở 0,391 nm, nên chúng hút nhau. Sau hai bước dài 0,1 ps, chúng ở đâu?

::: example ex:spr-two-balls (Hai bước cho hai quả cầu)
Ta chỉ theo dõi khoảng cách $r$. Một lực đẩy hai quả cầu ra xa nhau được tính là dương. Từ độ dốc của @eq:spr-pair, lực đẩy là
<!-- chb:allow U003 F is a force here, and the energies are for one mole -->
$$ F(r) = \frac{24\varepsilon_\mathrm{LJ}}{r}\left[2\left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{6}\right]. $$ {#eq:spr-push}
<!-- chb:allow U003 F is a force and a the change of a speed in a time, with m in g/mol -->
Mỗi quả cầu đều chịu lực ấy, một quả về bên trái và một quả về bên phải. Vậy tốc độ của *khoảng cách* đổi đi $a = 2F/m$ trong mỗi picô giây, với $m = 39{,}95$ g/mol.

*Lúc đầu.* Ở 0,4500 nm lực đẩy là −6,42 kJ/mol cho mỗi nanomet, nên $a = -0{,}321$ nm/ps². Tốc độ bằng không.

*Bước thứ nhất.* Khoảng cách mới là $0{,}4500 + 0 - \tfrac12\times0{,}321\times0{,}1^2 = 0{,}4484$ nm. Ở đó lực đẩy là −6,47, và $a = -0{,}324$. Với tốc độ, ta lấy trung bình của $a$ cũ và $a$ mới: $0 - 0{,}323\times0{,}1 = -0{,}0323$ nm/ps.

*Bước thứ hai.* Khoảng cách là $0{,}4484 - 0{,}0323\times0{,}1 - \tfrac12\times0{,}324\times0{,}1^2 = 0{,}4435$ nm. Lực đẩy ở đó là −6,61, nên $a = -0{,}331$, và tốc độ thành $-0{,}0323 - 0{,}328\times0{,}1 = -0{,}0650$ nm/ps.

*Nhìn lại.* Hai quả cầu lại gần nhau, mỗi lúc một nhanh, đúng như phải thế. Sau hai bước, tốc độ của khoảng cách là 65 m/s. Năng lượng cho bạn biết các bước có tốt không: lúc đầu nó là −0,665 kJ/mol, và bây giờ vẫn như thế đến chữ số thập phân thứ ba. Trong bài thực hành trên giấy, bạn đi tiếp cho đến khi hai quả cầu gặp nhau và nảy ra.
:::

@fig:spr-by-hand chứa tất cả những gì một lần chạy từng ghi lại. Một chương trình lớn cũng làm y như thế, với nhiều quả cầu hơn.

::: figure fig:spr-by-hand {fig=q2-09-two-balls-by-hand width=1}
Hai bước của ví dụ, với mọi con số.
:::

## Vì sao lấy trung bình hai lực đẩy? {#sec:spr-mean}

Trong ví dụ, ta lấy *trung bình* của lực đẩy cũ và mới để tính tốc độ. Quy tắc đơn giản của Tập F1 (@sec:num-one-step) lấy lực đẩy cũ cho cả bước. Nó chẳng tiết kiệm được gì cho ta, vì đằng nào cũng cần lực đẩy mới cho bước sau. Nhưng ta được lợi gì?

Độ thay đổi của tốc độ là diện tích nằm dưới lực đẩy. Quy tắc đơn giản vẽ một khối chữ nhật, còn quy tắc tốt hơn vẽ một khối có mặt trên nghiêng (@fig:spr-mean-push). Diện tích thứ hai gần với diện tích thật hơn. Trong một bước ngắn duy nhất, chỗ khác nhau ấy nhỏ. Qua nhiều bước, nó là tất cả, như @fig:spr-valley cho thấy.

::: figure fig:spr-mean-push {fig=q2-09-leap-with-the-mean-force width=1}
Một quả cầu trong một thung lũng, với một bước dài quá nhiều. Đường đen là lực đẩy thật trong bước ấy. Vùng đỏ là thứ mà một quy tắc dùng thay cho nó.
:::

::: figure fig:spr-valley {fig=q2-09-ball-in-a-valley-energy width=1}
Một quả cầu đung đưa trong một thung lũng, tính với 40 bước cho mỗi lần đung đưa. Năng lượng phải giữ ở 1.
:::

Với quy tắc đơn giản, quả cầu được thêm năng lượng ở mỗi bước, chẳng vì lí do gì trên đời. Sau hai lần đung đưa nó có gấp bảy lần lúc đầu. Với quy tắc tốt hơn, năng lượng giữ nguyên trong phạm vi một phần trăm.

::: law law:spr-verlet (Bước đi của Verlet) {evidence=lab:spr-two-balls lean="none: một quy tắc cho một chương trình; điều nó giữ nguyên được suy ra cho một thung lũng"}
Với một quả cầu có khối lượng $m$, vị trí $x$, vận tốc $v$ và lực $F$, một bước dài $\Delta t$ là
<!-- chb:allow U003 x is a place, v a speed and F a force here -->
$$ x_\mathrm{new} = x + v\,\Delta t + \frac{F}{2m}\Delta t^2, \qquad v_\mathrm{new} = v + \frac{F + F_\mathrm{new}}{2m}\,\Delta t . $$ {#eq:spr-verlet}
$F_\mathrm{new}$ là lực ở các vị trí mới (chữ "new" nghĩa là mới). Mọi quả cầu nhận vị trí mới trước khi tính bất kì lực mới nào.
:::

Quy tắc này mang tên Verlet, người đã dùng một dạng của nó cho argon vào năm 1967 [@verlet1967].

::: derivation der:spr-second-order (Sai số đi theo bình phương của bước) {lean="none: hai dòng đại số cho một thung lũng"}
Lấy một quả cầu trong thung lũng $\tfrac12k_\mathrm{s}x^2$. Đo $x$ và $v$ sao cho năng lượng của nó là $x^2 + v^2$, và đo thời gian sao cho lực làm vận tốc đổi đi $-x$. Khi đó một lần đung đưa mất thời gian $2\pi$. Gọi bước là $h$.

<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
1. *Quy tắc đơn giản.* $x_\mathrm{new} = x + hv$ và $v_\mathrm{new} = v - hx$. Bình phương cả hai rồi cộng lại. Các số hạng chéo triệt tiêu nhau, và
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
$$ x_\mathrm{new}^2 + v_\mathrm{new}^2 = (1 + h^2)(x^2 + v^2). $$ {#eq:spr-simple-grows}
Mỗi bước làm năng lượng lớn lên cùng một số lần. Nó chỉ có thể tăng.

2. *Quy tắc tốt hơn.* Đặt lực $-x$ vào @eq:spr-verlet:
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
$$ x_\mathrm{new} = (1 - \tfrac12h^2)\,x + hv, \qquad v_\mathrm{new} = (1-\tfrac12h^2)\,v - h(1-\tfrac14h^2)\,x. $$
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
Bình phương cả hai, nhân bình phương thứ nhất với $(1-\tfrac14h^2)$, rồi cộng lại. Các số hạng chéo lại triệt tiêu nhau. Thừa số đứng trước cả hai bình phương là $(1-\tfrac12h^2)^2 + h^2(1-\tfrac14h^2) = 1$. Vậy
$$ v^2 + (1-\tfrac14h^2)\,x^2 \ \text{ giữ nguyên ở mỗi bước.} $$ {#eq:spr-kept}

3. Đây gần như là năng lượng, và chỗ khác nhau là $\tfrac14h^2x^2$. Vậy năng lượng lên xuống theo nhịp đung đưa, nhiều nhất bằng $h^2/4$ của chính nó, và nó trở lại. Bước dài gấp đôi làm sai số này lớn gấp bốn.
:::

Ý 1 giải thích con số 7 của @fig:spr-valley. Với 40 bước trong một lần đung đưa, $h = 2\pi/40 = 0{,}157$, và $(1 + 0{,}157^2)^{80} = 7{,}0$. Ý 3 giải thích đường nằm ngang: $h^2/4$ là 0,6 %.

@eq:spr-kept còn một lời nhắn nữa. Nếu $h$ bằng 2 hoặc lớn hơn, số trong ngoặc bằng không hoặc âm, và khi ấy $x$ có thể lớn lên không giới hạn. Tính ra thời gian thường thì đó là một bước dài bằng một phần ba lần đung đưa. Vậy có một cái mép, và quá cái mép ấy các quả cầu bay đi mất. Bạn đã biết loại mép này từ @der:mny-longest-step.

## Một cái hộp không có vách {#sec:spr-copies}

Bây giờ là 108 quả cầu. Nếu hộp có vách cứng, bốn trong năm quả cầu sẽ nằm sát vách, và ta sẽ học về các vách (@sec:spr-small). Có một mẹo để tránh điều đó. Hãy đặt các bản sao của hộp ở mọi phía, bản nào cũng có đúng những quả cầu ấy ở đúng những chỗ ấy (@fig:spr-copies). Khi một quả cầu đi ra ở bên phải, bản sao của nó đi vào ở bên trái.

::: figure fig:spr-copies {fig=q2-09-copies-at-the-walls width=1}
Một cái hộp phẳng và tám bản sao của nó, hình vẽ. Quả cầu đỏ đi qua vách bên phải. Trong mỗi bản sao cũng xảy ra đúng như thế, nên một quả cầu đỏ đi vào ở bên trái.
:::

::: definition def:spr-periodic (Điều kiện biên tuần hoàn) {concept=periodic-boundary-condition lean="none: một quy tắc cho mép của một cái hộp"}
Với **điều kiện biên tuần hoàn**, cái hộp được bao quanh bởi các bản sao của chính nó. Thứ gì đi ra ở một phía thì đi vào ở phía đối diện. Cái hộp không có vách và không có tâm.
:::

Bây giờ hai quả cầu cách nhau bao xa? Có một khoảng cách ở trong hộp, và có những khoảng cách khác đi xuyên qua vách (@fig:spr-nearest). Ta lấy khoảng ngắn nhất.

::: figure fig:spr-nearest {fig=q2-09-nearest-copy width=1}
Hai quả cầu, vẽ trong một cái hộp phẳng. Ở trong hộp, chúng cách nhau 0,7 cạnh. Đi xuyên qua vách thì chỉ còn 0,3.
:::

::: algorithm alg:spr-nearest-copy (Bản sao gần nhất)
1. Lấy hiệu của hai vị trí theo cạnh thứ nhất của hộp.
2. Chia nó cho cạnh rồi làm tròn đến số nguyên gần nhất.
3. Trừ khỏi hiệu ngần ấy cạnh.
4. Làm như thế cho hai cạnh còn lại.
:::

Hãy thử với @fig:spr-nearest. Hiệu của B và A là 0,7 cạnh. Số nguyên gần nhất là 1, và 0,7 − 1 là −0,3. Dấu trừ nói rằng bản sao gần nhất nằm ở phía bên kia.

Quy tắc có một giới hạn. Một quả cầu chỉ được gặp *một* bản sao của mỗi quả khác. Vậy tầm của cặp không được dài hơn nửa cạnh. Hộp của ta có cạnh 1,72 nm, và ta cắt cặp ở 0,8 nm.

## Chương trình {#sec:spr-program}

Chương trình cần một chỗ để giữ các quả cầu, một quy tắc cho khoảng cách, một vòng lặp qua các cặp, và bước đi. Toàn bộ nó nằm trong thư mục `examples/Q2/balls` của kho mã nguồn của sách này. Đây là bốn phần của nó.

```go file=examples/Q2/balls/balls.go region=box
// Box holds the balls: the places X in nm, the speeds V in nm/ps, and the forces F in
// kJ/(mol nm). Size and Depth are the two numbers of the pair, and Cut is its reach.
type Box struct {
    Side, Mass, Size, Depth, Cut float64
    X, V, F                      [][3]float64
}
```

Mỗi vị trí có ba con số, mỗi số cho một cạnh của hộp. Khoảng cách là @alg:spr-nearest-copy, và vòng lặp chạy qua ba cạnh.

```go file=examples/Q2/balls/balls.go region=gap
// Gap gives the arrow from the ball j to the nearest copy of the ball i, and its length.
func (b *Box) Gap(i, j int) (d [3]float64, r float64) {
    for c := range d {
        d[c] = b.X[i][c] - b.X[j][c]
        d[c] -= b.Side * math.Round(d[c]/b.Side)
    }
    return d, math.Sqrt(d[0]*d[0] + d[1]*d[1] + d[2]*d[2])
}
```

Các lực tốn nhiều thời gian nhất. Nói bằng lời: đặt mọi lực bằng không. Đi qua mọi cặp một lần. Nếu một cặp ở gần hơn tầm của nó, cộng lực đẩy của cặp vào quả cầu thứ nhất, và trừ đúng lực ấy khỏi quả thứ hai.

```go file=examples/Q2/balls/balls.go region=forces
// Forces sets the force on each ball and gives the energy of all pairs. A small
// straight term makes the energy and the push of a pair zero at the cut.
func (b *Box) Forces() float64 {
    energyAtCut, pushAtCut := b.pair(b.Cut)
    sum := 0.0
    for i := range b.F {
        b.F[i] = [3]float64{}
    }
    for i := range b.X {
        for j := 0; j < i; j++ {
            d, r := b.Gap(i, j)
            if r >= b.Cut {
                continue
            }
            energy, push := b.pair(r)
            sum += energy - energyAtCut + pushAtCut*(r-b.Cut)
            for c := range d {
                f := (push - pushAtCut) * d[c] / r
                b.F[i][c] += f
                b.F[j][c] -= f
            }
        }
    }
    return sum
}
```

Phần `j < i` đếm mỗi cặp một lần (@ex:spr-count-pairs). Hàm `b.pair` cho @eq:spr-pair và @eq:spr-push. Vì sao có số hạng thẳng nhỏ kia? Ở 0,8 nm năng lượng của một cặp chưa bằng không mà là −0,027 kJ/mol. Một quả cầu đi qua khoảng cách này sẽ mất hoặc được năng lượng ấy trong một khoảnh khắc, và năng lượng toàn phần sẽ nhảy. Số hạng ấy để cả hai đường cong kết thúc ở số không mà không nhảy. Nó làm mô hình đổi đi một chút, nên một báo cáo phải nói đến nó.

```go file=examples/Q2/balls/balls.go region=step
// Step moves all balls through the time dt and gives the new energy of the pairs.
// The forces of the old places must be there.
func (b *Box) Step(dt float64) float64 {
    old := append([][3]float64{}, b.F...)
    for i := range b.X {
        for c := range b.X[i] {
            b.X[i][c] += b.V[i][c]*dt + old[i][c]*dt*dt/(2*b.Mass)
        }
    }
    energy := b.Forces()
    for i := range b.V {
        for c := range b.V[i] {
            b.V[i][c] += (old[i][c] + b.F[i][c]) * dt / (2 * b.Mass)
        }
    }
    return energy
}
```

Đây là @eq:spr-verlet: vị trí, lực, vận tốc, theo thứ tự ấy. Dòng đầu giữ một bản sao của các lực cũ, vì `Forces` viết đè lên chúng.

## Lần chạy đầu tiên {#sec:spr-first-run}

Các quả cầu bắt đầu ở các chỗ của một tinh thể, với khối lượng riêng của argon lỏng ở 85 K. Mỗi quả nhận một cú đẩy ngẫu nhiên, từ một chương trình có hạt giống (@def:rnd-seed). Rồi mọi vận tốc được nhân với cùng một con số, để tất cả chúng cộng lại ứng với 400 K. (Mục 6 nói điều này nghĩa là gì.) Vòng lặp của lần chạy thì ngắn.

```go file=examples/Q2/cmd/09-first-run/main.go region=run
func run(seed uint64, fs float64) *balls.Box {
    b := balls.Argon()
    b.Push(400, seed)
    pairs := b.Forces()
    steps := int(math.Round(10000 / fs))
    fmt.Println("time/ps    pairs   motion    total  T/K  order")
    for k := 0; ; k++ {
        motion, kelvin := b.Motion()
        if k%(steps/10) == 0 {
            fmt.Printf("%7.1f %8.1f %8.1f %8.1f %4.0f %6.2f\n", float64(k)*fs/1000,
                pairs, motion, pairs+motion, kelvin, b.Order())
        }
        if !(math.Abs(pairs+motion) < 1e6) { // also true for NaN
            fmt.Printf("%d steps: the balls flew apart at %.2f ps\n", k, float64(k)*fs/1000)
            os.Exit(1)
        }
        if k == steps {
            return b
        }
        pairs = b.Step(fs / 1000)
    }
}
```

Hạt giống là 1 và bước là 10 fs:

```text
$ go run ./Q2/cmd/09-first-run 1 10
time/ps    pairs   motion    total  T/K  order
    0.0   -598.0    533.8    -64.2  400   1.00
    1.0   -329.5    265.4    -64.1  199   0.23
    2.0   -333.0    268.8    -64.2  201   0.15
    3.0   -348.1    283.8    -64.3  213   0.04
    4.0   -324.1    259.8    -64.3  195  -0.08
    5.0   -335.7    271.4    -64.3  203  -0.04
    6.0   -344.4    280.0    -64.3  210   0.02
    7.0   -349.0    284.8    -64.3  213  -0.02
    8.0   -325.0    260.9    -64.1  196  -0.01
    9.0   -344.5    280.4    -64.2  210   0.02
   10.0   -353.5    289.1    -64.4  217   0.01
```

Các năng lượng tính bằng kJ cho một mol hộp. Hãy đọc từng cột một. Năng lượng của các cặp đi *lên*, từ −598 đến khoảng −340, vì các chỗ tốt đã mất. Năng lượng chuyển động đi xuống đúng ngần ấy. Vậy cái hộp tự nguội từ 400 xuống khoảng 200 K. Còn tổng thì giữ ở −64, sai khác 0,2. Không ai bảo chương trình giữ nó. Đây là dấu hiệu tốt nhất mà ta có.

Cột cuối là trật tự. Nó bằng 1 khi mỗi quả cầu ngồi ở một chỗ của tinh thể, và gần bằng không khi các vị trí ở bất kì đâu. Sau ba picô giây thì không còn gì. @fig:spr-motion cho thấy cùng lần chạy ấy bằng hình.

::: figure fig:spr-motion {fig=q2-09-box-in-motion width=1 interactive=box-in-motion}
Cái hộp của lần chạy đầu tiên ở ba khoảnh khắc, do máy tính ra. Trên trang web, bạn xoay cái hộp và đi từ lúc đầu đến 10 ps.
:::

## Một bước được dài đến đâu? {#sec:spr-step}

Bước dài thì rẻ, vì bạn cần ít bước hơn. Bước ngắn thì an toàn. Chúng tôi cho cùng cái hộp chạy 10 ps với nhiều độ dài bước, và chỉ nhìn năng lượng toàn phần (@fig:spr-choose).

::: figure fig:spr-choose {fig=q2-09-choose-the-time-step width=1 interactive=choose-the-time-step}
Năng lượng toàn phần của 108 quả cầu, trừ đi giá trị lúc đầu, với bốn bước. Trên trang web, bạn chọn bước.
:::

Với 10 fs, đường nằm ngang. Với 40 fs, nó rung nhưng ở yên một mức. Với 60 fs, nó rung và đi lên. Với 80 fs, các quả cầu biến mất sau 1,2 ps.

::: example ex:spr-half-the-step (Bước còn một nửa, sai số còn một phần tư)
Độ rung lớn đến đâu? Hãy lấy độ phân tán của năng lượng toàn phần cho một quả cầu, trong 10 ps.

| bước, fs | 1,25 | 2,5 | 5 | 10 | 20 | 40 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| độ phân tán, J/mol | 0,0024 | 0,0099 | 0,039 | 0,15 | 0,71 | 2,8 | 18,5 |

Table: Sai số của năng lượng toàn phần theo bước của Verlet, từ các lần chạy của chúng tôi với 108 quả cầu.

Từ 2,5 đến 5 fs, sai số lớn lên 4,0 lần, và từ 5 đến 10 fs là 3,9 lần. Đây là câu trả lời cho câu hỏi ở đầu chương: *gấp bốn*.

*Nhìn lại.* Từ 40 đến 60 fs, bình phương sẽ cho thừa số 2,3, còn ta thấy 6,6. Vậy quy tắc bình phương hết hiệu lực ở đó. Đây là cách bạn chứng tỏ một bước đủ ngắn: làm nó ngắn còn một nửa, rồi xem sai số có giảm còn một phần tư không.
:::

@fig:spr-square có cả quy tắc đơn giản. Ở 1,25 fs nó tệ hơn quy tắc tốt hơn ở 40 fs. Hai quy tắc có giá như nhau.

::: figure fig:spr-square {fig=q2-09-error-falls-as-the-square width=1}
Sai số của năng lượng toàn phần theo bước, cả hai trục theo luỹ thừa của mười, từ các lần chạy của chúng tôi. Với quy tắc đơn giản, đó là mức tăng trong 1 ps, với quy tắc tốt hơn là độ phân tán trong 10 ps.
:::

Có phải thử các bước cho từng hệ mới không? Phỏng đoán đầu tiên đến từ chuyển động nhanh nhất trong hệ.

::: algorithm alg:spr-shortest-wave (Phỏng đoán đầu tiên cho bước)
1. Tìm dao động nhanh nhất của hệ, chẳng hạn từ một phổ đo được.
2. Tính chu kì của nó, bằng một chia cho tốc độ ánh sáng và chia cho số sóng.
3. Lấy một phần mười của chu kì, hoặc ít hơn.
4. Chạy một thời gian ngắn, rồi chạy lần nữa với bước còn một nửa. So sai số của năng lượng toàn phần.
:::

::: example ex:spr-fastest-wave (Ba sóng và chu kì của chúng)
Một liên kết OH kéo giãn ở khoảng 3700 cm⁻¹, một liên kết CC ở khoảng 1000, và một dao động xoắn ở khoảng 100. Các chu kì là bao nhiêu?

<!-- chb:allow U003, U008 the unit s stands after the number, and four digits are enough here -->
$1/(2{,}998\times10^{10}\ \mathrm{cm/s}\times3700\ \mathrm{cm^{-1}}) = 9{,}0\times10^{-15}$ s. Đó là 9,0 fs. Liên kết CC có 33 fs và dao động xoắn có 334 fs.

Vậy một phân tử có nguyên tử hydrogen cần một bước ngắn hơn 1 fs. Mọi góc xoắn chậm chạp phải chờ cái liên kết duy nhất rung nhanh nhất.

<!-- chb:allow U003 h is the step here, and not the constant of Planck -->
*Nhìn lại.* Một phần mười chu kì là $h = 0{,}63$ trong @der:spr-second-order. Khi ấy năng lượng của dao động này lên xuống đến 10 % của chính nó. Với một phần hai mươi thì là 2,5 %. Một phần mười là giới hạn trên, chứ không phải một chỗ thoải mái. Nếu các liên kết cứng, như trong TIP3P, sóng nhanh nhất không còn và bước có thể dài hơn.
:::

Với argon thì không có liên kết nào. Hai quả cầu đung đưa ở đáy thung lũng của chúng cần 1,3 ps. Một phần mười của nó là 130 fs, vậy mà các quả cầu của ta đã bay đi ở 80. Vì sao? Các quả cầu không chỉ đung đưa. Chúng va vào nhau, và bức tường của đường cong dốc hơn đáy của nó rất nhiều. *Thứ nhanh nhất trong argon là một cú va chạm.* Vậy phỏng đoán đầu tiên chỉ là phỏng đoán, và ý 4 của quy tắc mới quyết định.

## Hãy làm nó hỏng {#sec:spr-break}

Bây giờ một bước dài 100 fs, với cùng hạt giống:

```text
$ go run ./Q2/cmd/09-first-run 1 100
time/ps    pairs   motion    total  T/K  order
    0.0   -598.0    533.8    -64.2  400   1.00
3 steps: the balls flew apart at 0.30 ps
```

Trong 0,1 ps một quả cầu nhanh đi được 0,05 nm, lao thẳng vào láng giềng của nó. Ở đó bức tường dốc đến mức lực đẩy kế tiếp ném nó ra khỏi hộp. Bạn sẽ thấy đúng như thế với hai quả cầu trong bài thực hành trên giấy. Chương trình dừng lại vì chúng tôi đã bảo nó nhìn năng lượng toàn phần. Không có dòng ấy, nó sẽ chạy tiếp và cứ in ra các con số.

::: check chk:spr-step
1. @fig:spr-check-step có ba lần chạy của cùng cái hộp với ba bước khác nhau. Lần nào có bước dài nhất, và lần nào ngắn nhất?
2. Một chương trình cho một protein có bước 2 fs. Hẳn đã có chuyện gì với các liên kết OH và CH?
3. Năng lượng toàn phần của lần chạy của bạn nằm ngang. Vậy mô hình của chất lỏng có đúng không?
:::

::: figure fig:spr-check-step {fig=q2-09-check-too-long-a-step width=1}
Ba lần chạy của cái hộp 108 quả cầu. Năng lượng toàn phần tính bằng kJ/mol cho mỗi quả cầu, trừ đi giá trị lúc đầu.
:::
