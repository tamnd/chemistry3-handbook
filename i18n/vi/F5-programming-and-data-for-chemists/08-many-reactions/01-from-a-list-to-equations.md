---
title: Từ danh sách đến phương trình
source: content/F5-programming-and-data-for-chemists/08-many-reactions/01-from-a-list-to-equations.md
source_hash: 6dcee28b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cơ chế là một danh sách. "A thành B. Hai B gặp nhau, và một trong hai thành C." Bạn có thể đọc một danh sách như thế cho bạn mình qua điện thoại. Muốn tính với nó thì phải biến nó thành các phương trình tốc độ, và với ba giai đoạn thì bạn làm bằng tay. Với hai mươi bốn giai đoạn thì mất cả một buổi tối, mà thế nào bạn cũng quên một dấu trừ. Chương trình có tự làm được từ danh sách không?

## Ba dòng mà ta sẽ giữ {#sec:mny-three-lines}

Đây là danh sách dùng cho phần lớn chương này. A, B và C là bịa ra, và không biết có chất nào làm như thế. Ta tính mỗi chất theo tỉ lệ so với lượng A lúc đầu, nên cả ba đều không có đơn vị.

```text
A -> B ; 0.04
2 B -> B + C ; 3e7
B + C -> A + C ; 1e4
```

Sau mỗi giai đoạn là hằng số tốc độ của nó. `3e7` là cách chương trình viết $3 \times 10^7$. Giai đoạn đầu thì chậm: 0,04 mỗi giây, nên một phân tử A tiêu biểu đợi 25 giây. Hai giai đoạn kia thì nhanh.

Các nhà hoá học không chọn ba con số này vì chúng đẹp. Danh sách này là một bài thử có tiếng dành cho các chương trình, vì các hằng số của nó cách nhau rất xa. Thư viện SUNDIALS, viết ra để giải những phương trình loại này, có nó trong các ví dụ [@sundialsroberts2026]. Chương trình nào đi hết được danh sách này thì đã chứng tỏ được một điều.

## Vế trái nói nhanh bao nhiêu {#sec:mny-left-side}

Hãy lấy giai đoạn thứ hai, `2 B -> B + C`. Ta hỏi nó hai điều. Nó xảy ra bao nhiêu lần? Và nó làm thay đổi những gì?

::: figure fig:mny-left-side {fig=f5-08-order-from-the-left-side width=1}
Hãy đếm các vòng tròn ở bên trái. Mỗi vòng đưa một thừa số vào tốc độ.
:::

Xảy ra bao nhiêu lần là tuỳ ở chỗ ai phải gặp ai. Với giai đoạn đầu, một A là đủ, và có gấp đôi A thì số lần gấp đôi. Với giai đoạn thứ hai, hai B phải gặp nhau. Khi có gấp đôi B, mỗi B gặp B khác nhiều gấp đôi, mà số B làm việc đó cũng gấp đôi. Vậy là bốn lần. Vì thế tốc độ là $3 \times 10^7\, b\, b$, với $b$ viết hai lần, mỗi vòng tròn trong @fig:mny-left-side một lần. Giai đoạn thứ ba cần một B và một C, và tốc độ của nó là $10^4\, b\, c$.

Bạn đã biết quy tắc này: đó là định luật cho một giai đoạn đơn lẻ, xảy ra đúng như được viết (@law:fas-rate-law). Với phương trình tổng của cả một phản ứng thì nó sai. Danh sách các giai đoạn là chỗ nó đúng.

Còn giai đoạn ấy làm thay đổi những gì thì bạn biết được khi đếm cả hai vế. Hai B bị lấy đi và một B được trả lại, nên B thay đổi −1 chứ không phải −2. C thay đổi +1. A không bị đụng đến.

::: figure fig:mny-table {fig=f5-08-list-to-table width=1}
Mỗi dòng thành một hàng của bảng: cái cho ra trừ cái lấy vào. Dấu chấm thay cho số không.
:::

Bảng trong @fig:mny-table là tất cả những gì chương trình cần biết về hoá học. Trong sách, các số của nó được gọi là $\nu_{ij}$, phần thay đổi của chất $i$ trong giai đoạn $j$. Hãy để ý rằng hai câu trả lời đến từ hai chỗ khác nhau. Tốc độ chỉ nhìn vào vế trái. Phần thay đổi thì cần cả hai vế.

::: algorithm alg:mny-network (Từ danh sách các giai đoạn đến các độ dốc)
1. Viết một hàng cho mỗi giai đoạn: cái nó cho ra trừ cái nó lấy vào.
2. Tính tốc độ của mỗi giai đoạn: hằng số của nó, nhân với lượng của từng hạt ở vế trái.
3. Đặt độ dốc của mỗi chất bằng 0.
4. Đi qua các giai đoạn. Cộng vào mỗi độ dốc: phần thay đổi trong giai đoạn này nhân với tốc độ của giai đoạn này.
:::

Viết trong một dòng, với $r_j$ là tốc độ của giai đoạn $j$, đó là
$$ \frac{\mathrm{d}c_i}{\mathrm{d}t} = \sum_j \nu_{ij}\, r_j. $$ {#eq:mny-slopes}

Hãy nghĩ đến các bể và ống nước (@fig:mny-tanks). Mỗi chất là một cái bể, và mỗi giai đoạn là một ống có máy bơm. Tốc độ cho biết máy bơm chạy nhanh bao nhiêu. Bảng cho biết ống dẫn từ bể nào sang bể nào. Độ dốc của một bể là tất cả những gì chảy vào trừ tất cả những gì chảy ra.

::: figure fig:mny-tanks {fig=f5-08-tanks-and-pipes width=1}
Ba giai đoạn vẽ như ba máy bơm, vào đúng lúc của ví dụ bên dưới. Bể của B bé tí, vậy mà có nhiều thứ chảy qua nó.
:::

::: example ex:mny-three-by-hand (Một vòng qua danh sách)
Vào một lúc nào đó, $a = 0{,}9$, $b = 2 \times 10^{-5}$ và $c = 0{,}1$. Mỗi lượng thay đổi nhanh bao nhiêu?

*Các tốc độ.* $r_1 = 0{,}04 \times 0{,}9 = 0{,}036$. $r_2 = 3 \times 10^7 \times 2 \times 10^{-5} \times 2 \times 10^{-5} = 0{,}012$. $r_3 = 10^4 \times 2 \times 10^{-5} \times 0{,}1 = 0{,}020$. Tất cả đều là tỉ lệ mỗi giây.

*Các độ dốc.* A mất ở giai đoạn 1 và được thêm ở giai đoạn 3: $-0{,}036 + 0{,}020 = -0{,}016$. B được thêm ở giai đoạn 1 và mất ở hai giai đoạn kia: $0{,}036 - 0{,}012 - 0{,}020 = +0{,}004$. C được thêm ở giai đoạn 2: $+0{,}012$.

*Kiểm tra.* $-0{,}016 + 0{,}004 + 0{,}012 = 0$. A mất bao nhiêu thì B và C được bấy nhiêu.

Giờ hãy nhìn lại B. Độ dốc của nó là 0,004 mỗi giây, mà trong cốc chỉ có 0,00002. Cứ đà này thì B tăng gấp đôi trong 0,005 giây. Còn A thì gần một phút mới hết. Hãy nhớ lấy hai khoảng thời gian này.
:::

## Viết trong Go {#sec:mny-in-go}

Chương trình phải cất danh sách ở đâu đó. Đây là kiểu dành cho việc ấy:

```go file=examples/F5/network/network.go region=type
// A Network is a list of steps. Step j has place j in the last four tables.
type Network struct {
    Names  []string    // the substances
    Left   [][]int     // Left[j]: the particles that step j takes, as places in Names
    Change [][]float64 // Change[j][i]: how many of substance i one step j makes
    K      []float64   // the rate constants
    Sun    [][]float64 // Sun[j]: three numbers when step j needs light, or none
}
```

Cả chương trình nằm trong thư mục `examples/F5/network` của kho mã đi cùng sách này. Có một thứ mới. `[][]float64` là slice gồm các slice, và Go giữ một cái bảng theo cách ấy: một danh sách các hàng, mỗi hàng là một danh sách các số. `Change[1][2]` là số ở hàng 1 và cột 2, cả hai đều đếm từ 0. Với danh sách của ta, đó là +1 của C trong giai đoạn thứ hai. Tạm thời hãy quên `Sun`; nó dành cho phần cuối.

`Left` của giai đoạn thứ hai là `[1 1]`, vì B có vị trí 1 và đứng ở đó hai lần. Nhờ vậy các tốc độ không cần bảng số mũ nào. Chương trình đi qua từng hạt rồi nhân:

```go file=examples/F5/network/rate.go region=rates
// Rates gives the rate of each step for the concentrations c.
func (n Network) Rates(c []float64) []float64 {
    rates := make([]float64, len(n.K))
    for j, k := range n.K {
        rates[j] = k
        for _, i := range n.Left[j] {
            rates[j] = rates[j] * c[i]
        }
    }
    return rates
}
```

Và đây là trái tim của chương, bước 3 và bước 4 của @alg:mny-network:

```go file=examples/F5/network/rate.go region=slopes
// Slopes gives how fast each concentration changes.
func (n Network) Slopes(c []float64) []float64 {
    slopes := make([]float64, len(c))
    for j, rate := range n.Rates(c) {
        for i, change := range n.Change[j] {
            slopes[i] = slopes[i] + change*rate
        }
    }
    return slopes
}
```

::: figure fig:mny-loop {fig=f5-08-one-loop width=1}
Sáu dòng của `Slopes`, dừng lại trong vòng của giai đoạn thứ hai. Với chương trình thì đây là giai đoạn 1, vì nó đếm từ 0.
:::

Hãy vừa đọc vừa dò ngón tay theo @fig:mny-loop. Vòng ngoài lấy lần lượt từng giai đoạn. Vòng trong đi dọc theo hàng và cộng. Không dòng nào biết rằng có ba chất, và không dòng nào biết B là gì. Danh sách có hai mươi bốn giai đoạn cũng chạy qua chính những dòng này.

Ta hỏi chương trình về đúng lúc của ví dụ trên. Lệnh nằm trong một dòng, và bạn gõ nó từ thư mục `examples`:

```text
go run ./F5/cmd/08-list F5/data/08-robertson.txt A=0.9 B=2e-5 C=0.1
```

```text
step        A        B        C
   1       -1       +1        .   rate 0.036
   2        .       -1       +1   rate 0.012
   3       +1       -1        .   rate 0.02
slope  -0.016    0.004    0.012
```

Bảng và các độ dốc đúng là những gì ta đã tính tay. Đó là một bài kiểm thử nhỏ mà tốt, vì bạn làm nó mà không dùng đến chương trình (@sec:tst-which).

::: figure fig:mny-write-the-steps {fig=f5-08-write-the-steps width=1 interactive=write-the-steps}
Ba giai đoạn, bảng của chúng, và bốn mươi giây của A, B và C. Trên trang web, bạn tắt được từng giai đoạn. Không có giai đoạn thứ hai thì B sẽ ra sao?
:::

## Cái gì phải giữ nguyên {#sec:mny-must-stay}

Hãy nhìn dọc theo các hàng của bảng. Trong mỗi hàng, các số cộng lại bằng 0. Vậy dù một giai đoạn làm gì đi nữa, A + B + C không đổi. Giai đoạn ấy nhanh hay chậm cũng không quan trọng.

::: law law:mny-atoms-stay (Giai đoạn nào cũng giữ thì cả lượt chạy giữ) {lean="none: một dòng đại số, viết ở bên dưới"}
Hãy gán cho mỗi chất một trọng số, chẳng hạn số nguyên tử nitrogen của nó. Nếu trọng số này bằng nhau ở hai vế của mọi giai đoạn thì tổng các lượng nhân với trọng số giữ nguyên suốt lượt chạy. Điều này đúng với mọi hằng số tốc độ và với mọi tốc độ.
:::

Lí do nằm ở @eq:mny-slopes. Gọi các trọng số là $w_i$. Độ dốc của tổng là $\sum_i w_i \sum_j \nu_{ij} r_j = \sum_j r_j \sum_i w_i \nu_{ij}$. Tổng cuối cùng là điều mà một giai đoạn làm với trọng số, và nó bằng 0. Vì thế các tốc độ có là gì cũng được.

Định luật này là một món quà, và cũng là một cái bẫy. Nó là món quà, vì bạn có một bài kiểm thử không cần đáp án đúng: cộng lại rồi nhìn. Nó là cái bẫy, vì một tổng giữ nguyên không nói gì về các hằng số. Có người viết 0,4 thay cho 0,04, và A + B + C vẫn bằng 1.

**Làm hỏng nó.** Hãy đổi một kí tự trong danh sách. Dòng thứ hai thành `B -> B + C`, tức là mất số 2. Chương trình chạy mà không báo gì. Bây giờ cái gì sai? Giai đoạn này lấy một B rồi trả lại, nên B thay đổi 0. C sinh ra từ hư không, và tổng cứ tăng. Bài kiểm thử với tổng tìm ra điều đó ngay. Giờ hãy thử một thay đổi khác: `B -> C ; 3e7`. Hàng này cộng lại cũng bằng 0. Tốc độ chỉ còn một thừa số $b$, nên C sinh ra nhanh quá mức. Ở 40 giây, A còn 0,20 thay vì 0,72, mà tổng vẫn là 1 như phải thế. Với một lỗi như vậy, bạn cần bài kiểm thử loại thứ hai, chẳng hạn một tốc độ mà bạn đã tính tay.

::: figure fig:mny-check-table {fig=f5-08-check-table width=1}
Dùng cho phần tự kiểm tra: ba giai đoạn và bảng của chúng. Có một số sai.
:::

::: check chk:from-a-list-to-equations
1. Số nào trong bảng của @fig:mny-check-table sai? Ở đó phải là số gì?
2. Viết tốc độ của từng giai đoạn trong ba giai đoạn này, với $k_1$, $k_2$ và $k_3$.
3. Một giai đoạn được viết là `A + X -> B + X`. X thay đổi bao nhiêu, và X có mặt trong tốc độ không?
4. Trong danh sách ở @sec:mny-three-lines, mọi hằng số được nhân đôi. A + B + C có giữ nguyên không? Các đường cong có giữ nguyên không?
:::
