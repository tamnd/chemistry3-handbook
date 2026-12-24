---
title: Một phân tử, hai lần
source: content/F5-programming-and-data-for-chemists/11-graphs/05-the-same-molecule-twice.md
source_hash: 22e96cec
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đồng nghiệp gửi cho bạn danh sách các chất mà anh ấy muốn đặt mua. Một dòng ghi `CCO`, và bốn mươi dòng bên dưới lại có `OCC`. Chương trình lập đơn hàng nhận cả hai, và hai chai của cùng một loại cồn được giao đến. Với máy tính, hai xâu kí tự ấy khác nhau, và điều đó đúng. Chỉ có câu hỏi là sai.

## Hai thứ tự của một danh sách {#sec:gph-two-orders}

Bạn tuỳ ý bắt đầu một dòng ở đâu cũng được, và ở mỗi ngã rẽ bạn tuỳ ý chọn hướng đi (@sec:smi-start). Vì vậy một phân tử có nhiều dòng. @fig:gph-four-lines có bốn dòng của ethanol.

::: figure fig:gph-four-lines {fig=f5-11-four-lines-one-molecule width=1}
Bốn dòng của ethanol, với các số mà mỗi dòng gán cho các nguyên tử. Phân tử thì chỉ có một, còn các danh sách thì khác nhau.
:::

Hãy so các danh sách của hai dòng đầu. Trong `CCO`, oxygen là nguyên tử 3. Trong `OCC`, nó là nguyên tử 1. Muốn chỉ cho ai đó thấy đây là một phân tử, bạn đưa cho người ấy một danh sách ghép cặp:

| Nguyên tử trong `CCO` | bạn cặp của nó trong `OCC` |
| -- | -- |
| C 1 | C 3 |
| C 2 | C 2 |
| O 3 | O 1 |

Người ấy kiểm tra được mà không cần tin bạn. Nguyên tử nào cũng có một bạn cặp cùng nguyên tố. Bây giờ lấy từng liên kết của danh sách thứ nhất: 1 và 2 nối với nhau, và hai bạn cặp của chúng, 3 và 2, cũng nối với nhau. 2 và 3 nối với nhau, và 2 với 1 cũng thế. Không phía nào còn thừa liên kết. Đó là một chứng minh. Hai đồ thị phân tử *là một* khi có một danh sách ghép cặp như vậy.

Kiểm tra danh sách thì dễ. Nhưng *tìm* ra nó bằng cách nào? Có một cách lúc nào cũng được: thử hết. Với ba nguyên tử, có $3 \times 2 \times 1 = 6$ danh sách. Với mười nguyên tử có 3 628 800 danh sách, và máy tính làm xong trong chốc lát. Sau đó thì mọi chuyện xấu đi rất nhanh.

::: figure fig:gph-work-grows {fig=f5-11-work-grows width=0.95}
Số cách ghép cặp các nguyên tử của hai phân tử, mỗi phân tử có $n$ nguyên tử. Mỗi vạch của thang bên trái lớn gấp một triệu triệu lần vạch ngay dưới nó.
:::

Cholesterol có 28 nguyên tử. Với nó có $3 \times 10^{29}$ danh sách ghép cặp. Một máy tính mỗi giây kiểm tra một nghìn triệu danh sách sẽ cần khoảng $10^{13}$ năm, mà vũ trụ mới có $1{,}4 \times 10^{10}$ năm tuổi. Vì thế không ai thử hết.

## Những con số lan ra {#sec:gph-refine}

Thường thì bạn không phải làm thế. Nếu một phân tử có hai nguyên tử mang ba láng giềng còn phân tử kia chỉ có một, thì chúng khác nhau, và để biết điều đó bạn chẳng cần danh sách ghép cặp nào. Vậy hãy cho mỗi nguyên tử một con số nói lên điều gì đó về chỗ đứng của nó. Nếu các con số của hai phân tử không khớp, hai phân tử khác nhau.

Số láng giềng là một khởi đầu tốt, nhưng còn yếu. Rồi đến ý hay: để mỗi nguyên tử hỏi các láng giềng của nó. Sau một lượt, con số của nó biết đôi điều về các láng giềng, sau hai lượt thì về láng giềng của các láng giềng. Năm 1965, H. L. Morgan công bố một phương pháp tìm những con số như thế, cho bộ sưu tập lớn của Chemical Abstracts Service [@morgan1965]. (Chúng tôi chỉ biết nhan đề của bài báo ấy. Các quy tắc ở đây là dạng ngắn của riêng chúng tôi.)

::: algorithm alg:gph-refine (Các lượt tính số)
1. Cho mỗi nguyên tử một con số là số láng giềng của nó.
2. Bên cạnh mỗi nguyên tử, viết tổng các con số của những láng giềng. Chỉ dùng các con số của lượt trước, không dùng con số mới nào.
3. Khi nguyên tử nào cũng có con số mới thì xong một lượt. Đặt các con số mới vào chỗ các con số cũ.
4. Sau mỗi lượt thì so: các kí hiệu kèm con số, xếp theo thứ tự, của cả hai phân tử. Nếu hai danh sách khác nhau, hai phân tử khác nhau.
5. Nếu chúng khớp nhau, quay lại quy tắc 2, hoặc dừng và nói "không tìm thấy chỗ khác nhau".
:::

::: figure fig:gph-numbers-spread {fig=f5-11-numbers-that-spread width=1 interactive=numbers-that-spread}
2-Methylbutane lúc đầu, rồi sau một, hai và ba lượt. Ở lượt nào, nguyên tử 1 và nguyên tử 3 cũng có con số như nhau.
:::

Hãy tính lượt đầu của @fig:gph-numbers-spread bằng tay. Nguyên tử 2 có các láng giềng 1, 3 và 4 với các con số 1, 1 và 2, nên con số mới của nó là 4. Nguyên tử 5 có một láng giềng là nguyên tử 4, mang con số 2. Vậy nó nhận số 2. Lúc đầu, nguyên tử 1 và nguyên tử 5 đều mang số 1. Giờ một cái mang 3, cái kia mang 2: chúng đã được tách ra. Nguyên tử 5 gắn vào một carbon có hai láng giềng, còn nguyên tử 1 gắn vào một carbon có ba.

Hãy nhìn cả nguyên tử 2 và nguyên tử 4. Lúc đầu chúng mang 3 và 2, và sau lượt thứ nhất cả hai mang 4. Vậy một chỗ khác nhau có thể mất đi, vì các tổng có thể tình cờ bằng nhau. Điều đó không hại gì nếu bạn so sau *mỗi* lượt. Cái gì đã khác nhau một lần thì khác nhau.

::: example ex:gph-refine (Năm nhóm methyl)
Cholesterol có năm nhóm methyl: các nguyên tử 1, 3 và 8 trên mạch, các nguyên tử 27 và 28 trên các vòng. Mỗi nguyên tử ấy có một láng giềng, nên cả năm bắt đầu với số 1. Các con số có phân biệt được chúng không?

| Lượt | nguyên tử 1 | nguyên tử 3 | nguyên tử 8 | nguyên tử 27 | nguyên tử 28 |
| -- | -- | -- | -- | -- | -- |
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 3 | 3 | 3 | 4 | 4 |
| 2 | 4 | 4 | 6 | 9 | 9 |
| 3 | 11 | 11 | 17 | 27 | 28 |

*Lượt 1.* Hai nhóm trên vòng gắn vào những carbon có bốn láng giềng, ba nhóm trên mạch gắn vào những carbon có ba. Một lượt là đủ tách chúng.

*Lượt 2.* Nguyên tử 8 rời nhóm của nó. Láng giềng của nó, nguyên tử 7, đứng cạnh một vòng, và vì thế các con số ở đó lớn hơn.

*Lượt 3.* Hai nhóm trên vòng tách nhau ra.

*Còn nguyên tử 1 và nguyên tử 3?* Lượt nào chúng cũng có con số như nhau, mãi mãi. Chúng là hai nhóm methyl ở cuối mạch, và nếu bạn đổi chỗ chúng thì vẫn được đồ thị ấy. Không quy tắc nào nhìn vào láng giềng mà tách được những thứ giống hệt nhau.
:::

## Các lượt trong Go {#sec:gph-rounds-in-go}

`First` và `Round` là hai quy tắc đầu. Các con số mới đi vào một slice riêng, `sums`, để không nguyên tử nào thấy một con số mới quá sớm.

```go file=examples/F5/graph/same.go region=degree
// First gives each atom the number of its neighbours.
func First(m Molecule) []int {
    numbers := []int{}
    for _, list := range Neighbours(m) {
        numbers = append(numbers, len(list))
    }
    return numbers
}

// Round gives each atom a new number: the sum of the numbers of its neighbours.
func Round(m Molecule, numbers []int) []int {
    sums := make([]int, len(numbers))
    for i, list := range Neighbours(m) {
        for _, j := range list {
            sums[i] = sums[i] + numbers[j]
        }
    }
    return sums
}
```

```text
go run ./F5/cmd/11-numbers

first the round, then the numbers of the atoms in the order of the line
ethanol CCO
0 [1 2 1]
1 [2 2 2]
2 [2 4 2]
dimethyl ether COC
0 [1 2 1]
1 [2 2 2]
2 [2 4 2]
2-methylbutane CC(C)CC
0 [1 3 1 2 1]
1 [3 4 3 4 2]
2 [4 10 4 6 4]
3 [10 14 10 14 6]
cholesterol CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C
0 [1 3 1 2 2 2 3 1 3 2 2 3 4 2 2 3 3 2 2 3 4 2 2 3 2 1 1 1]
1 [3 4 3 5 4 5 6 3 9 5 5 9 9 6 5 9 8 5 5 8 9 6 5 5 6 3 4 4]
2 [4 11 4 8 10 10 17 6 20 14 14 22 28 14 15 22 23 13 13 20 27 14 11 14 13 5 9 9]
3 [11 16 11 21 18 27 36 17 59 34 36 65 65 43 36 65 57 36 33 53 65 38 28 29 34 14 27 28]
```

Dòng đầu của kết quả nói cách đọc: trước hết là số của lượt, rồi đến các con số của những nguyên tử theo thứ tự trong dòng. Các con số đầu tiên của ethanol và của dimethyl ether như nhau, 1, 2, 1. Vậy chỉ con số thì chưa đủ, và quy tắc 4 nói: hãy so chúng *kèm theo kí hiệu*. `Labels` viết `C1`, `C2`, `O1` cho ethanol, và `C1`, `C1`, `O2` cho ether. `slices.Sort` xếp các xâu kí tự theo thứ tự chữ cái, nhờ thế thứ tự các nguyên tử trong dòng không còn vai trò gì.

```go file=examples/F5/graph/same.go region=differ
// Labels writes the letter of each atom with its number, and sorts them.
func Labels(m Molecule, numbers []int) []string {
    labels := []string{}
    for i, atom := range m.Atoms {
        labels = append(labels, fmt.Sprint(atom.Name, numbers[i]))
    }
    slices.Sort(labels)
    return labels
}

// Differ says true when the labels of a round do not agree: these are two molecules.
// False says only that so many rounds did not find a difference.
func Differ(a, b Molecule, rounds int) bool {
    x, y := First(a), First(b)
    for n := 0; n < rounds; n++ {
        if !slices.Equal(Labels(a, x), Labels(b, y)) {
            return true
        }
        x, y = Round(a, x), Round(b, y)
    }
    return !slices.Equal(Labels(a, x), Labels(b, y))
}
```

```text
do these two differ after ten rounds?
CCO COC true
CCO OCC false
C1CCC2CCCCC2C1 C1CCCC1C1CCCC1 false
```

**Làm hỏng nó.** Hãy ghi ngay con số mới vào slice cũ. Khi ấy nguyên tử 2 đã dùng con số mới của nguyên tử 1. Các con số bây giờ phụ thuộc vào thứ tự các nguyên tử trong dòng, và `CCO` với `OCC` nhận những con số khác nhau. Chương trình nói "khác nhau" cho cùng một phân tử. Hai cái chai ở đầu mục lại được giao đến.

## "Không tìm thấy chỗ khác nhau" {#sec:gph-no-difference}

`true` là một chứng minh: có một chỗ khác nhau, và bạn chỉ tay vào được. `false` thì yếu hơn nhiều. Nó nói rằng mười lượt chưa tìm thấy gì. Hãy nhìn cặp cuối cùng trong kết quả. Cả hai dòng đều có mười nguyên tử và mười một liên kết. Cả hai đều là $\ce{C10H18}$. Ở cả hai, hai nguyên tử có ba láng giềng và tám nguyên tử có hai. Các lượt không bao giờ tìm thấy chỗ khác nhau, vậy mà đây là hai phân tử.

::: figure fig:gph-same-numbers {fig=f5-11-same-numbers-other-molecule width=1}
Hai phân tử có các con số như nhau ở mọi lượt. Bên trái, cả mười một liên kết đều nằm trong vòng, còn bên phải chỉ có mười.
:::

Bên trái, hai vòng sáu có chung một cạnh. Bên phải, hai vòng năm nối với nhau bằng một liên kết. Con người nhìn là thấy ngay, và `InRing` cũng thấy: 11 liên kết trong vòng so với 10. Nhưng đối với các lượt, nguyên tử nào cũng có những láng giềng cùng loại, sau chúng lại là những láng giềng cùng loại, và cứ thế không dứt.

Các lượt còn mù với một điều nữa. Chúng không nhìn bậc của liên kết. Ethanal, `CC=O`, có các nhãn y như ethanol, và chỉ hydrogen mới phân biệt được hai chất. Vậy hãy so công thức trước đã.

::: figure fig:gph-same-formula {fig=f5-11-same-formula-other-graph width=1}
Ethanol và dimethyl ether. Công thức không tìm thấy chỗ khác nhau, các con số cũng không, còn kí hiệu kèm con số thì có.
:::

Để chứng minh hai đồ thị là một, bạn vẫn cần danh sách ghép cặp. Nhưng bây giờ việc tìm đã ngắn lại. Một nguyên tử mang nhãn `C4` chỉ có thể ghép với một nguyên tử mang nhãn `C4`. Với phần lớn các phân tử, chỉ còn vài lần thử. Một chương trình đầy đủ còn đi xa hơn. Nó dùng các con số để chọn lấy một dòng trong mọi dòng có thể có, và với cùng một phân tử thì lần nào cũng chọn đúng dòng ấy. Đó là dòng chính tắc (@sec:smi-many), và Tập F9 sẽ làm ra nó. Khi ấy hai phân tử là một khi hai xâu kí tự là một, và người đồng nghiệp chỉ nhận một chai.

::: misconception mis:gph-one-line (Dòng khác thì phân tử khác?)
*Ý nghĩ:* `CCO` và `OCC` là hai xâu kí tự khác nhau, vậy cơ sở dữ liệu có hai chất.

*Sự thật:* một dòng là một cách đi qua một đồ thị, và có nhiều cách đi (@sec:gph-two-orders). @mis:smi-one-line nói về cùng cái bẫy ấy cho người chấm bài tập. Với một chương trình thì còn tệ hơn, vì chương trình so các xâu kí tự quá dễ dàng. Trước khi so hai dòng, hãy biến cả hai thành đồ thị, hoặc đưa cả hai cho cùng một chương trình biết viết dòng chính tắc. Chúng tôi không tìm thấy nghiên cứu nào đếm xem ý nghĩ này hay gặp đến mức nào.
:::

::: figure fig:gph-one-line {fig=f5-11-error-one-line-one-molecule width=0.95}
Hai xâu kí tự khác nhau, và một đồ thị. Phép so phải đứng sau bước đọc, chứ không đứng trước.
:::

::: figure fig:gph-check-same {fig=f5-11-check-same width=0.95}
Dùng cho phần tự kiểm tra: ba cặp hình vẽ. Những cặp nào vẽ một phân tử?
:::

::: check chk:the-same-molecule-twice
1. Với mỗi cặp trong @fig:gph-check-same: có phải là một phân tử không? Hãy đưa ra danh sách ghép cặp, hoặc nêu một chỗ khác nhau.
2. Hãy làm hai lượt của @alg:gph-refine cho propan-2-ol, `CC(C)O`. Những nguyên tử nào nhận con số như nhau? Nhãn của chúng có như nhau không?
3. Sau năm lượt, một chương trình nói "không tìm thấy chỗ khác nhau". Bạn được viết gì vào báo cáo?
4. Có bao nhiêu danh sách ghép cặp cho hai phân tử, mỗi phân tử có năm nguyên tử?
:::
