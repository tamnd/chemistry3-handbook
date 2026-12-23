---
title: Khi không ai biết đáp án
source: content/F5-programming-and-data-for-chemists/02-tests/03-when-nobody-knows-the-answer.md
source_hash: 1e65f166
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bài kiểm thử cần một đáp án đã biết từ nơi khác. Với khối lượng của đường, bạn có thể dùng bút chì. Nhưng bạn viết chương trình chính là vì chưa ai biết đáp án. Khi ấy bạn so với cái gì?

Không bao giờ bạn hoàn toàn không biết gì. Bạn không biết con số, nhưng bạn biết nhiều điều *về* con số ấy. Bạn biết cái gì không được thay đổi, kết quả phải đi về đâu, và cái gì phải tăng gấp đôi khi một thứ khác tăng gấp đôi. Mỗi điều ấy là một bài kiểm thử.

## Bốn câu hỏi {#sec:tst-four-questions}

::: figure fig:tst-four {fig=f5-02-four-questions width=1}
Bốn câu hỏi cho một chương trình không có bảng đáp án. Mỗi câu cho ra những bài kiểm thử.
:::

Bạn có thể đặt bốn câu hỏi trong @fig:tst-four cho mọi chương trình của tập sách này, và chúng ta sẽ làm như vậy. Mục này đi qua từng câu. Những người kiểm thử chương trình cho sinh học cũng gặp khó khăn ấy, và họ đã viết về nó: họ không hỏi một câu trả lời có đúng không, mà hỏi hai câu trả lời có hợp nhau không [@chen2009].

## Cái gì phải giữ nguyên? {#sec:tst-same}

Không phản ứng nào tạo ra hay làm mất đi một nguyên tử (@law:eqp-conservation). Vậy dù chương trình làm gì với một phương trình, số nguyên tử trước và sau phải khớp. Bộ phân tích cú pháp của chúng ta đếm được cả hai vế. Nó không có danh sách các phương trình đúng, và cũng không cần.

Trước hết, chúng ta cần một cái hộp cho một chất cùng con số đứng trước nó. Rồi chúng ta cộng các nguyên tử của cả một vế:

```go file=examples/F5/equation/equation.go region=atoms
// Part is one substance of an equation, with the number that stands before it.
type Part struct {
    N    int
    Text string
}

// Atoms counts the atoms of all parts of one side.
func Atoms(parts []Part) (map[string]int, error) {
    total := map[string]int{}
    for _, part := range parts {
        atoms, err := formula.Parse(part.Text)
        if err != nil {
            return nil, err
        }
        for name, count := range atoms {
            total[name] = total[name] + part.N*count
        }
    }
    return total, nil
}
```

Bộ phân tích cú pháp của Chương 1 lo phần đọc. Vòng lặp bên trong lấy từng nguyên tố của một chất, nhân số đếm của nó với con số đứng trước, rồi cộng vào danh sách của cả vế.

::: example ex:tst-atoms-stay (Propane và bốn phân tử oxygen)
Trong bếp gas, propane (propan) cháy. Một danh sách phương trình do ai đó gõ lúc tối muộn có dòng này:

<!-- chb:allow Q002 the text shows an equation that is not balanced -->
$$\ce{C3H8 + 4 O2 -> 3 CO2 + 4 H2O}$$

Hãy làm bằng tay trước. Vế trái có 3 C, 8 H và $4 \times 2 = 8$ O. Vế phải có 3 C, $4 \times 2 = 8$ H và $3 \times 2 + 4 = 10$ O. Chương trình cũng nói như vậy:

```text
$ go run ./F5/cmd/02-atoms
before map[C:3 H:8 O:8]
after  map[C:3 H:8 O:10]
```

Có hai nguyên tử oxygen từ hư không mà ra (@fig:tst-atoms). Phương trình cần $\ce{5 O2}$. Không ai phải tra phương trình đúng, và cũng không ai cần biết rằng đây là chuyện của propane.
:::

::: figure fig:tst-atoms {fig=f5-02-atoms-in-atoms-out width=1}
Các nguyên tử của hai vế, xếp theo loại. Hai nguyên tử có vòng tròn không có bạn ghép đôi ở vế trái.
:::

Điện tích cũng phải giữ nguyên, và trong bảng cân bằng phương trình nó có một hàng riêng (@sec:bal-charge-row). Tỉ lệ của mọi dạng của một acid (axit) cộng lại phải bằng 1. Khi pha loãng một dung dịch, lượng chất tan không đổi. Trong bài toán nào, bạn cũng hãy tìm một tổng như thế (@def:bal-conserved). Nếu chương trình của bạn theo dõi một phản ứng qua một nghìn bước, hãy cho nó cộng lại số nguyên tử sau mỗi bước.

Còn một thứ nữa phải giữ nguyên: câu trả lời, khi bạn thay đổi một điều *đáng lẽ không quan trọng*. Các phần của một công thức không có phần nào đứng đầu hay đứng cuối. Vậy khối lượng của $\ce{Ca(OH)2}$ không được phụ thuộc vào chỗ bạn bắt đầu cộng.

::: figure fig:tst-order {fig=f5-02-order-does-not-matter width=1}
Vẫn năm nguyên tử ấy, cộng từ đầu và cộng từ cuối. Những chữ số cuối khác nhau, và chúng được phép khác.
:::

Có đúng thế không? @fig:tst-order có hai tổng, và chúng không bằng nhau. Chúng khác nhau ở chữ số thứ mười sáu. Bây giờ bạn biết đó là gì và phải làm gì: hỏi xem chúng có gần nhau không. Nếu chúng khác nhau ở chữ số thứ ba thì bạn đã tìm ra một lỗi.

## Cái gì phải thay đổi, và thay đổi thế nào? {#sec:tst-change}

Hãy đặt một công thức vào trong ngoặc và viết số 2 đằng sau. Dòng chữ `(C2H5OH)2` phải có số nguyên tử mỗi loại gấp đôi `C2H5OH`. Bạn không cần biết khối lượng của ethanol (etanol) để hỏi điều này. Bạn hỏi chương trình hai lần, rồi so hai câu trả lời của nó với nhau.

Cách này cho bạn hàng chục bài kiểm thử mà chẳng tốn gì. Lấy công thức nào cũng được, kể cả một công thức bạn chưa từng thấy. Gấp đôi phần trong ngoặc là gấp đôi khối lượng. Thêm `·H2O` ở cuối là thêm 18,015. Nếu có lần chương trình nói khác đi, thì một trong hai câu trả lời sai, dù bạn không biết là câu nào.

Trong một chương trình về chất khí, lượng khí gấp đôi ở cùng nhiệt độ và áp suất có thể tích gấp đôi. Trong một chương trình về ánh sáng, nồng độ gấp đôi có độ hấp thụ gấp đôi. Những quy tắc như thế là điều đầu tiên bạn học về một môn. Ở đây chúng làm việc cho bạn.

## Ở đâu tôi biết đáp án? {#sec:tst-limit}

Acetic acid (axit axetic), acid của giấm, có thể nhường một proton. Bao nhiêu phần của nó còn giữ proton? Với $\mathrm{p}K_\mathrm{a}$ của acid và pH, một dòng là đủ. Hàm `math.Pow(10, x)` là mười mũ $x$:

```go file=examples/F5/acid/acid.go region=share
// Share gives the share of a weak acid that still has its proton, from 0 to 1.
func Share(pH, pKa float64) float64 {
    return 1 / (1 + math.Pow(10, pH-pKa))
}
```

Nó có đúng không? Biết đâu dấu trừ phải đặt ngược lại? Bạn không có bảng nào cho pH 5,03. Nhưng hãy nhìn hai đầu. Trong một acid mạnh, chỗ nào cũng có proton, và phân tử nào cũng giữ được proton của mình. Tỉ lệ phải là 1. Trong một base mạnh, nó phải là 0. Và ở giữa có một chỗ bạn biết: nơi pH bằng $\mathrm{p}K_\mathrm{a}$, một nửa số phân tử có proton (@eq:buf-ratio). Đi thêm một đơn vị nữa thì cứ mười phần đã mất proton mới còn một phần giữ được, và đó là 1/11.

::: figure fig:tst-limit {fig=f5-02-limit-as-a-test width=1}
Tỉ lệ của acetic acid, với $\mathrm{p}K_\mathrm{a}$ = 4,76. Ở bốn vòng tròn, bạn biết đáp án mà không cần chương trình.
:::

Chương trình cho 0,500000 ở pH 4,76 và 0,090909 ở pH 5,76. Hãy đổi ngược dấu trừ trong đầu: chỗ ở giữa vẫn như cũ, cả hai trường hợp đều là 1/2. Hai đầu thì đổi chỗ cho nhau. Vậy bài kiểm thử ở giữa, trông đẹp đẽ như thế, lại không thấy một dấu sai. Các bài ở hai đầu thì thấy.

Một nơi mà ta biết đáp án gọi là *giới hạn*, khi ta đến đó bằng cách làm cho một thứ lớn nhất hoặc nhỏ nhất có thể. Hãy hỏi: nếu thời gian bằng không thì sao? Nếu không có muối thì sao? Nếu cái chai to khổng lồ thì sao?

## Có cách thứ hai không? {#sec:tst-second}

Một loại thuốc rời khỏi máu, và sau 5 giờ thì một nửa đã đi hết (@def:fas-half-life). Sau 12 giờ còn lại bao nhiêu? Bạn có thể đếm chu kì bán huỷ: 12 giờ là 2,4 chu kì, vậy còn lại $0{,}5^{2{,}4}$. Hoặc bạn đi qua hằng số tốc độ: $k = \ln 2/(5\ \mathrm{h})$, và còn lại $\mathrm{e}^{-kt}$. Các con số này là bịa ra. Đây là cả hai cách trong một vòng lặp:

```go file=examples/F5/cmd/02-limits/main.go region=ways
halfLife := 5.0 // hours
for _, time := range []float64{0, 5, 10, 12} {
    first := math.Pow(0.5, time/halfLife)
    second := math.Exp(-math.Log(2) * time / halfLife)
    fmt.Printf("%4.0f h  %.6f  %.6f  %v\n", time, first, second, near.Near(first, second, 1e-12))
}
```

```text
   0 h  1.000000  1.000000  true
   5 h  0.500000  0.500000  true
  10 h  0.250000  0.250000  true
  12 h  0.189465  0.189465  true
```

Ba dòng đầu thì không có chương trình bạn cũng biết: tất cả, một nửa, một phần tư. Dòng thứ tư thì bạn không biết. Nhưng hai cách chỉ chung nhau số 5 và số 12 lại cho cùng một kết quả (@fig:tst-two-ways).

::: figure fig:tst-two-ways {fig=f5-02-two-ways-one-number width=1}
Từ một câu hỏi đến một con số, theo hai lối. Trượt chân trên một lối thì sẽ lộ ra.
:::

Bài kiểm thử này tốt đến đâu? Nó tốt đúng bằng mức hai cách khác nhau. Nếu cả hai chương trình lấy chu kì bán huỷ từ cùng một dòng của cùng một tệp, mà số 5 ở đó đáng lẽ là 6, thì chúng sẽ hoàn toàn nhất trí về một con số sai. Hai học sinh chép bài của nhau không phải là hai nhân chứng.

::: figure fig:tst-check-same {fig=f5-02-check-invariant width=1}
Hình cho phần tự kiểm tra: một dung dịch được thêm nước, và bốn đại lượng mà một chương trình có thể so sánh.
:::

::: check chk:when-nobody-knows-the-answer
1. Trong @fig:tst-check-same, cái gì phải giữ nguyên? Từ đó hãy tính nồng độ mới.
2. Một chương trình tính tỉ lệ của acid chỉ được kiểm thử ở chỗ pH bằng $\mathrm{p}K_\mathrm{a}$. Lỗi nào có thể ẩn mình?
3. Hãy viết một bài kiểm thử thuộc loại thứ hai, "cái gì phải thay đổi, và thay đổi thế nào", cho một chương trình tính khối lượng mol của một muối ngậm nước.
4. Hai chương trình cho cùng một nhiệt độ sôi sai. Làm sao có chuyện đó?
:::
