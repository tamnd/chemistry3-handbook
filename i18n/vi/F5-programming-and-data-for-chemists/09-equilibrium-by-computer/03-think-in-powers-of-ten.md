---
title: Nghĩ theo luỹ thừa của mười
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/03-think-in-powers-of-ten.md
source_hash: 04b7e7ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm phương trình có luỹ thừa bên trong thì không có công thức nào giải được. Vì vậy ta làm như đã làm với một ẩn số trong tập Toán cho nhà hoá học: đoán, xem còn lệch bao nhiêu, rồi đoán lại cho tốt hơn (@der:num-newton).

## Đoán, đếm, so {#sec:eqc-guess}

Một lần đoán là năm con số, mỗi viên gạch một số. Từ đó cái bảng cho ra 15 lượng. Ta đếm các viên gạch trong đó rồi so với các tổng. Tất cả chỉ có thế. Như vậy mỗi viên gạch có một *cuốn sổ*: đếm được bao nhiêu, trừ đi tổng. Nếu đếm được quá nhiều calcium thì số đoán cho calcium đã quá cao, hoặc số đoán cho carbonate, hoặc cả hai. Vậy là các cuốn sổ kéo lẫn nhau, và ta phải dời cả năm số cùng một lúc.

Dời bao xa? Với mỗi cuốn sổ, ta hỏi độ dốc: nếu một ẩn số tăng một chút thì tổng tăng bao nhiêu? Nếu các tổng là những đường thẳng thì một bước là xong. Chúng không thẳng, nên ta đi một bước rồi hỏi lại.

Nghe thì có vẻ chắc chắn được. Hãy thử với một cái chai đơn giản đến mức chỉ cần bút chì.

## Nhỏ hơn 0 {#sec:eqc-below-zero}

::: example ex:eqc-below-zero (Một chút base)
Cho 0,3 µmol $\ce{NaOH}$ vào một lít nước tinh khiết. Trong đó có bao nhiêu $\ce{H+}$?

Có một viên gạch, $\ce{H+}$, với lượng $h$. Có hai dạng: $\ce{H+}$ với lượng $h$ và $\ce{OH-}$ với lượng $10^{-14}/h$. Tổng của $\ce{H+}$ là $-3 \times 10^{-7}$ mol/L, nên
$$ h - \frac{10^{-14}}{h} = -3 \times 10^{-7}. $$
Hãy đoán $h = 10^{-7}$, như trong nước tinh khiết. Khi ấy vế trái là $10^{-7} - 10^{-7} = 0$. Nó cao hơn $3 \times 10^{-7}$ so với mức cần có. Độ dốc là $1 + 10^{-14}/h^2 = 1 + 1 = 2$. Vậy bước là $-3 \times 10^{-7}/2 = -1{,}5 \times 10^{-7}$, và số đoán mới là
$$ h = \qty{1.0}{} \times 10^{-7} - \qty{1.5}{} \times 10^{-7} = -\qty{0.5}{} \times 10^{-7}. $$
Trừ năm mươi phần tỉ của một mol. Ta tính không sai chỗ nào mà lại đến một lượng không hề có.
:::

::: figure fig:eqc-below-zero {fig=f5-09-below-zero width=0.9}
Bước đi của @ex:eqc-below-zero. Đường cong là cuốn sổ của H⁺, phía trên vạch là thừa và phía dưới là thiếu. Tiếp tuyến tại số đoán cắt mức 0 ở nhầm phía. Các giá trị được tính ra.
:::

Sai ở đâu? Không phải ở độ dốc. Tiếp tuyến không biết gì về hoá học. Với nó, các lượng cứ thế đi tiếp sang bên trái số không, như thể sau bức tường còn một căn phòng. Một chương trình không để ý điều này sẽ tính tiếp với dấu trừ. Trong ví dụ của ta, nó đi tiếp rồi dừng ở $h = -3{,}3 \times 10^{-7}$. Hãy thay số ấy vào cuốn sổ. Cuốn sổ khớp hoàn toàn, và kết quả thì vô nghĩa.

## Bước theo logarit {#sec:eqc-steps-in-logs}

Bây giờ vẫn cái chai ấy, vẫn độ dốc ấy. Nhưng lần này ta không hỏi lượng. Ta hỏi *luỹ thừa của mười* của nó. Hãy viết $h = 10^x$ và tìm $x$. Dù $x$ là gì, trừ bảy, trừ bốn trăm hay cộng ba, thì $10^x$ vẫn lớn hơn 0. Bức tường không còn nữa, vì nó đã lùi ra xa vô tận.

::: figure fig:eqc-ladder {fig=f5-09-powers-as-a-ladder width=0.8}
Các lượng đứng trên một chiếc thang. Mỗi nấc gấp mười lần nấc bên dưới. Bạn leo xuống bao lâu tuỳ thích, và không bao giờ tới số không. Đây là các lượng trong nước giếng.
:::

Bây giờ độ dốc là gì? Nếu logarit của một lượng tăng 0,01 thì lượng ấy được nhân với $10^{0{,}01} = 1{,}023$, tức là tăng 2,3 phần trăm. Con số 2,303 là $\ln 10$. Một lượng $c$ tăng $2{,}303\,c$ cho mỗi đơn vị của logarit của nó (@def:lgs-ln).

::: derivation der:eqc-step-in-logs (Độ dốc của mỗi cuốn sổ) {lean="none: quy tắc về độ dốc của một luỹ thừa của mười, dùng cho một tổng hữu hạn"}
Hãy lấy cuốn sổ của viên gạch $j$, tức là $f_j = \sum_i a_{ij} c_i - T_j$. Dời logarit $x_k$ của một viên gạch đi một chút, $\delta$, và giữ nguyên các viên khác.

Theo @eq:eqc-mass-action, logarit của lượng $c_i$ dời đi $a_{ik}\delta$. Vậy bản thân $c_i$ thay đổi $2{,}303\, c_i\, a_{ik}\, \delta$. Trong cuốn sổ, nó đứng với hệ số $a_{ij}$. Cộng lại trên mọi dạng:
$$ \frac{\text{thay đổi của } f_j}{\delta} = \qty{2.303}{} \sum_i a_{ij}\, a_{ik}\, c_i . $$ {#eq:eqc-slope}
Bước $d_1 \ldots d_5$ là bước sẽ đưa cả năm cuốn sổ về 0, nếu các độ dốc giữ nguyên như bây giờ:
$$ \qty{2.303}{} \sum_k \Big( \sum_i a_{ij} a_{ik} c_i \Big)\, d_k = -f_j, \qquad j = 1 \ldots 5. $$ {#eq:eqc-step}
Nói bằng lời: độ dốc được làm từ đúng cái bảng ấy và đúng những lượng ấy, như chính cuốn sổ. Không phải tra thêm thứ gì.
:::

::: figure fig:eqc-log-safe {fig=f5-09-log-is-safe width=0.9}
Vẫn cuốn sổ của @fig:eqc-below-zero, giờ vẽ theo logarit. Tiếp tuyến tại −7 dẫn đến −7,65, còn đáp án là −7,52. Trên trục này không có chỗ nào bị cấm. Các giá trị được tính ra.
:::

Trong ví dụ của ta, độ dốc tại $x = -7$ là $2{,}303 \times (10^{-7} + 10^{-7}) = 4{,}6 \times 10^{-7}$. Bước là $-3 \times 10^{-7}/(4{,}6 \times 10^{-7}) = -0{,}65$. Các số đoán tiếp theo là $-7{,}651$, $-7{,}535$ và $-7{,}519$, rồi đứng yên ở đó. pH là 7,52, và $h = 3{,}0 \times 10^{-8}$ mol/L.

Hãy nhìn xem hai cách có gì chung. Bước $d$ đến từ cùng những độ dốc. Khi tính với lượng thường, lượng mới là $c\,(1 + 2{,}303\,d)$, tức là đi theo tiếp tuyến. Khi tính với logarit, nó là $c \times 10^{d}$. Số thứ nhất thành âm ngay khi $d$ nhỏ hơn $-0{,}434$. Số thứ hai không bao giờ âm. *Đây chính là chỗ thay đổi duy nhất trong câu hỏi mở đầu.* Trong chương trình của ta, đó là một dòng ở phần cuối của một bước:

```go file=examples/F5/bottle/bottle.go region=first
    for _, d := range change {
        plain = append(plain, start*(1+math.Ln10*d)) // along the tangent
    }
    shorten(change, longest)
    for _, d := range change {
        logs = append(logs, start*math.Pow(10, d)) // along the ladder
    }
```

Đây là cả hai cách cho bước đầu tiên của nước giếng. Cả năm viên gạch bắt đầu từ $10^{-7}$ mol/L.

```text
$ go run ./F5/cmd/09-zero
one step from 1e-07 mol/L
stone   plain amounts  logarithms
H+           1.04e-07    1.00e-07
Ca+2         1.52e-04    1.00e-06
CO3-2        1.60e-06    1.02e-07
PO4-3       -9.03e-09    9.98e-08
NH3          1.11e-06    1.02e-07
```

Cột giữa (`plain amounts`) tính với lượng thường, cột phải (`logarithms`) tính với logarit. Phosphate nhỏ hơn 0 nằm ở kia, $-9{,}03 \times 10^{-9}$ mol/L. Và vì bốn dạng khác cũng có phosphate bên trong, chúng cùng tụt xuống dưới 0.

## Một acid, hai bước trên giấy {#sec:eqc-one-acid}

::: example ex:eqc-one-acid (Acetic acid, 0,10 mol/L)
Các viên gạch là $\ce{H+}$ và ion $\ce{Ac-}$. Acid là $\ce{HAc}$ với $\lg K = 4{,}757$ [@harveyacpka2026]. Ta cho vào 0,10 mol/L acid, nên cả hai tổng đều là 0,10.

Trong acid gần như không có $\ce{OH-}$. Khi ấy hai cuốn sổ nói cùng một điều, và $\ce{H+}$ bằng $\ce{Ac-}$: mỗi $\ce{HAc}$ tách ra thì cho mỗi thứ một ion. Vậy một ẩn số là đủ, $x = \lg[\ce{H+}]$, và
$$ f = 10^{x} + 10^{\,\qty{4.757}{} + 2x} - \qty{0.10}{}. $$
*Bước thứ nhất.* Đoán $x = -3$. Khi ấy $\ce{H+}$ là 0,00100 và $\ce{HAc}$ là $10^{-1{,}243} = 0{,}05715$. Tổng là 0,05815, thiếu 0,04185. Độ dốc là $2{,}303 \times (0{,}00100 + 2 \times 0{,}05715) = 0{,}2655$. Có số 2 vì $x$ đứng hai lần trong $\ce{HAc}$. Bước là $0{,}04185/0{,}2655 = +0{,}158$, và số đoán mới là $x = -2{,}842$.

*Bước thứ hai.* $\ce{H+}$ là 0,00144 và $\ce{HAc}$ là $10^{-0{,}927} = 0{,}1183$. Tổng là 0,1197, lần này thừa 0,0197. Độ dốc là 0,548, bước là $-0{,}036$, và $x = -2{,}878$.

pH là 2,88. Bước thứ ba chỉ làm nó đổi 0,003.
:::

::: figure fig:eqc-paper-step {fig=f5-09-one-step-on-paper width=1}
Hai bước ấy viết thành một bảng mà bạn điền được bằng bút chì. Mỗi hàng có một số đoán, những gì nó cho ra, phần còn lệch, độ dốc và bước.
:::

Chương trình làm y như vậy với cả hai viên gạch. Nó xuất phát thấp hơn nên cần nhiều bước hơn:

```text
$ go run ./F5/cmd/09-acid
pH 2.88 after 10 steps
H+     0.00131 mol/L
Ac-    0.00131 mol/L
OH-   7.61e-12 mol/L
HAc     0.0987 mol/L
```

## Không bao giờ quá một luỹ thừa của mười {#sec:eqc-one-power}

Với nước giếng, các độ dốc có một bất ngờ. Lúc bắt đầu chỉ có $10^{-7}$ mol/L calcium, mà cần đến 0,002. Tiếp tuyến ở đó nằm ngang đến nỗi nó đòi một bước dài 660. Không phải gấp 660 lần. Mà là sáu trăm sáu mươi *luỹ thừa của mười*. Không máy tính nào viết nổi con số ấy, và không cái chai nào chứa nổi.

Logarit đã cứu ta khỏi rơi xuống dưới 0. Nó không cứu ta khỏi vọt lên quá cao. Vì vậy ta cần quy tắc thứ hai, và đó là quy tắc của người đi bộ trong sương mù: đừng bước dài hơn khoảng mình nhìn thấy. Nếu bước dài nhất trong năm bước vượt quá một luỹ thừa của mười, ta rút ngắn cả năm theo cùng một tỉ lệ. Hướng đi giữ nguyên, chỉ độ dài thay đổi.

```go file=examples/F5/bottle/bottle.go region=shorten
// shorten makes all changes smaller by the same factor.
// The largest one is then not longer than most.
func shorten(change []float64, most float64) {
    largest := 0.0
    for _, d := range change {
        largest = math.Max(largest, math.Abs(d))
    }
    if largest <= most {
        return
    }
    for j := range change {
        change[j] = change[j] * most / largest
    }
}
```

::: figure fig:eqc-cap {fig=f5-09-cap-the-step interactive=cap-the-step width=1}
Sau mỗi bước, các tổng còn lệch bao nhiêu, với bốn quy tắc về bước dài nhất. Với một luỹ thừa của mười, cuộc đi đến nơi sau 14 bước. Không có quy tắc nào thì nó lạc ngay ở bước đầu. Trong bản web, bạn chọn quy tắc. Các giá trị được tính ra.
:::

Vì sao là một luỹ thừa của mười mà không phải hai? Đó là một lựa chọn. Với hai thì chỉ cần 13 bước, với một nửa thì 17. Với năm thì mất 16, vì các bước nhảy quá xa rồi phải quay lại.

Bây giờ là chương trình bằng lời, rồi đến trái tim của nó.

::: algorithm alg:eqc-walk (Tìm xem trong chai có gì)
1. Đoán logarit của mỗi viên gạch.
2. Tính mọi dạng từ cái bảng, và đếm các viên gạch.
3. So với các tổng. Nếu phần còn lệch đủ nhỏ thì dừng.
4. Hỏi các độ dốc xem mỗi logarit phải dời bao xa.
5. Nếu có bước dài hơn một luỹ thừa của mười, rút ngắn mọi bước theo cùng một tỉ lệ.
6. Dời đi, rồi quay lại bước 2.
:::

::: figure fig:eqc-code-balances {fig=f5-09-code-of-the-balances width=1}
Những dòng làm việc đếm, và ý nghĩa hoá học của chúng.
:::

```go file=examples/F5/bottle/table.go region=balances
// balances says for each stone how much there is too much of it,
// and how fast this grows when the lg of one of the stones grows.
func (t table) balances(x []float64) ([]float64, [][]float64) {
    tooMuch := make([]float64, len(x))
    slope := make([][]float64, len(x))
    for j, total := range t.totals {
        tooMuch[j] = -total
        slope[j] = make([]float64, len(x))
    }
    for i, c := range t.amounts(x) {
        row := t.counts[i]
        for j := range x {
            tooMuch[j] = tooMuch[j] + row[j]*c
            for k := range x {
                slope[j][k] = slope[j][k] + math.Ln10*row[j]*row[k]*c
            }
        }
    }
    return tooMuch, slope
}
```

Biến `tooMuch[j]` bắt đầu bằng trừ tổng, rồi gom các viên gạch của mọi dạng. Độ dốc cũng gom đúng những lượng ấy, nhân thêm một con số nữa của bảng. Đó là @eq:eqc-slope, đúng từng dấu một. Vòng lặp bao quanh nó đi theo @alg:eqc-walk:

```go file=examples/F5/bottle/bottle.go region=walk
    misses := []float64{}
    for step := 0; step <= 100; step++ {
        misses = append(misses, t.miss(x))
        if misses[step] < 1e-9 {
            return t.result(x, misses), nil
        }
        change, err := t.step(x)
        if err != nil {
            return Result{}, err
        }
        shorten(change, longest)
        for j := range x {
            x[j] = x[j] + change[j]
        }
    }
    return Result{}, fmt.Errorf("after 100 steps the totals miss by %.2g", misses[100])
```

Phương thức `t.step` giải năm phương trình của @eq:eqc-step. Chúng là những phương trình bậc nhất, nên việc này giống như cân bằng một phản ứng có vài ẩn số: khử từng ẩn một. Chúng tôi không in nó ở đây.

::: figure fig:eqc-steps {fig=f5-09-twelve-steps width=0.9}
Phần lệch lớn nhất trong năm tổng, tính theo tỉ lệ, sau mỗi bước với nước giếng. Suốt chín bước trông như chẳng có gì xảy ra. Rồi mỗi bước nhân đôi số chữ số đúng. Các giá trị được tính ra.
:::

Hãy nhìn những bước cuối trong @fig:eqc-steps. Phần còn lệch vào khoảng một phần mười, một phần trăm, một phần vạn, một phần trăm triệu. Đó là dấu hiệu của một bước tốt khi đã ở gần đáp án, như trong @sec:num-digits-double. Trong chín bước đầu, chương trình chỉ leo thang, từng nấc một, từ $10^{-7}$ lên một phần nghìn.

## Có phải chỉ một đáp án? {#sec:eqc-one-answer}

Giả sử một người bạn bắt đầu với số đoán khác. Liệu bạn ấy có tìm được một bộ 15 lượng thứ hai, mà mọi cuốn sổ cũng về 0? Nếu thế thì chương trình chỉ là trò may rủi.

::: theorem thm:eqc-one-answer (Một đáp án) {lean="none: phát biểu mà không chứng minh; phép chứng minh cần hàm nhiều ẩn số"}
Nếu các lượng lớn hơn 0, và nếu có những lượng lớn hơn 0 nào đó tạo ra được năm tổng đã cho, thì có đúng một bộ lượng thoả mãn @eq:eqc-mass-action và @eq:eqc-totals.
:::

Ở đây chúng tôi không chứng minh, nhưng bạn có thể thấy vì sao. Với một ẩn số, cuốn sổ chỉ có tăng theo $x$, nên nó cắt mức 0 đúng một lần (@sec:num-one-crossing). Với năm ẩn số, hãy nghĩ đến một cái bát. Năm cuốn sổ là các độ dốc của một mặt cong trên năm logarit, và @eq:eqc-slope nói rằng mặt này cong lên theo mọi hướng. Một cái bát như thế có nhiều nhất một điểm thấp nhất. Ở đó mọi độ dốc bằng 0, và đó là nước của chúng ta. Cái bát này có liên quan đến năng lượng tự do: khi mọi thứ cân bằng, năng lượng ấy thấp hết mức có thể. Năm 1958, White, Johnson và Dantzig đã dùng điều đó và tìm thẳng điểm thấp nhất, để biết trong những hỗn hợp phức tạp có gì [@white1958].

::: figure fig:eqc-check-step {fig=f5-09-check-step width=0.9}
Dùng cho phần tự kiểm tra: ba bước, vẽ trên một chiếc thang các luỹ thừa của mười.
:::

::: check chk:think-in-powers-of-ten
1. Trong ba bước ở @fig:eqc-check-step, chương trình của ta giữ nguyên bước nào, và làm gì với những bước kia?
2. Bước của một viên gạch là $d = -0{,}6$. Lượng của nó là $2 \times 10^{-5}$ mol/L. Lượng mới là bao nhiêu nếu tính với lượng thường, và là bao nhiêu nếu tính với logarit?
3. Một dạng có $a = 2$ đối với $\ce{H+}$ và có lượng 0,01 mol/L. Nó góp bao nhiêu vào độ dốc của cuốn sổ $\ce{H+}$ theo ẩn số $\ce{H+}$?
4. Vì sao chương trình rút ngắn cả năm bước chứ không chỉ bước dài nhất?
:::
