---
title: Một dấu chấm và hai byte
source: content/F5-programming-and-data-for-chemists/01-hello-water/04-a-dot-and-two-bytes.md
source_hash: 53d17a55
translator: agent:vi-2026-12
reviewed_by: ""
---

Phèn xanh là copper sulfate (đồng sunfat) có nước trong tinh thể, $\ce{CuSO4.5H2O}$. Giữa công thức có một dấu chấm, rồi đến một con số đứng *trước* một thứ gì đó chứ không đứng sau. Sáu quy tắc của chúng ta không biết cả hai. Dấu chấm còn giấu một bất ngờ thứ hai, và bất ngờ này chẳng liên quan gì đến hoá học.

## Con số đứng trước {#sec:hlo-number-in-front}

Trước hết hãy xem công thức đếm những gì. Một đơn vị của tinh thể có một ion đồng, một ion sulfate (sunfat) và năm phân tử nước (@sec:sal-dot). Dấu chấm chỉ ngăn hai nhóm với nhau. Nó không phải là dấu nhân. Bạn cộng nước vào muối.

::: figure fig:hlo-count-water {fig=f5-01-count-the-water width=1 interactive=count-the-water}
Phèn xanh nhìn theo ba cách. Năm phân tử nước đứng sau dấu chấm. Trên trang web, bạn thêm từng phân tử một và xem tổng lớn dần ra sao.
:::

Còn số 5 thì có tác dụng đến đâu? Con số đứng *sau* một kí hiệu chỉ đếm kí hiệu ấy. Con số đứng *trước* đếm cả nhóm, cho đến dấu chấm tiếp theo hoặc đến hết công thức. Vậy $\ce{5H2O}$ là mười nguyên tử hydrogen và năm nguyên tử oxygen.

::: figure fig:hlo-two-fives {fig=f5-01-two-readings-of-the-five width=1}
Hai cách đọc số 5. Nếu nó chỉ đếm hydrogen thì thiếu mất bốn nguyên tử oxygen.
:::

Nói bằng lời, quy tắc mới rất ngắn. *Cắt công thức tại các dấu chấm. Ở đầu mỗi phần, đọc con số, không có thì lấy 1. Xử lí phần ấy bằng chồng danh sách, rồi cộng danh sách của nó vào tổng, bao nhiêu lần thì con số cho biết.* Trong Go, việc này cần thêm một vòng lặp nữa, và vòng này đi từ dấu chấm đến dấu chấm:

```go file=examples/F5/formula/formula.go region=parse
// Parse reads a formula and gives how many atoms of each element it has.
func Parse(text string) (map[string]int, error) {
    signs := []rune(text)
    if err := fault(signs); err != nil {
        return nil, err
    }
    total := map[string]int{}
    i := 0
    for i < len(signs) {
        n, start := number(signs, i) // the 5 of 5H2O, or 1
        atoms, next := group(signs, start)
        add(total, atoms, n)
        i = next + 1 // over the dot
    }
```

Đoạn mã dừng ở chỗ bắt đầu phần kiểm tra xem có quá nhiều nguyên tử hay không. Những dòng có `fault` và `err` tìm lỗi trong công thức trước khi bắt đầu đọc. Chúng thuộc về mục sau, nên bây giờ bạn cứ coi chúng như người gác cửa.

::: example ex:hlo-blue-vitriol (Có số 5 và không có số 5)
Muối khi không có nước nặng $63{,}546 + 32{,}06 + 4 \times 15{,}999 = \qty{159.602}{g/mol}$. Năm phân tử nước nặng $5 \times 18{,}015 = \qty{90.075}{g/mol}$. Tổng là 249,677 g/mol, và chương trình in ra đúng như vậy:

```text
CuSO4·5H2O 249.677 g/mol map[Cu:1 H:10 O:9 S:1]
```

Một chương trình bỏ qua số 5 thì được $159{,}602 + 18{,}015 = \qty{177.617}{g/mol}$. Đó lại là đáp số đúng của một tinh thể khác, loại chỉ có một phân tử nước. Vậy là ở đây một chương trình sai cho ra con số đúng của một chất có thật. Khó mà tệ hơn thế.
:::

::: example ex:hlo-alum (Tất cả cùng một lúc)
Phèn chua là $\ce{KAl(SO4)2.12H2O}$. Nó có một cặp ngoặc, một dấu chấm, một số có hai chữ số và bốn nguyên tố đứng trước phần nước. Làm bằng tay, phần đầu cho K 1, Al 1, S 2, O 8, phần sau cho H 24, O 12. Cộng lại: K 1, Al 1, S 2, O 20, H 24. Khối lượng là
$$ \qty{39.098}{} + \qty{26.982}{} + 2 \times \qty{32.06}{} + 20 \times \qty{15.999}{} + 24 \times \qty{1.008}{} = \qty{474.372}{g/mol}. $$
Chương trình tìm ra đúng năm con số ấy và đúng khối lượng ấy. Chúng tôi có thể bịa ra một công thức dài hơn để thử. Nhưng công thức này có trên nhãn thật, và nó dùng đến mỗi quy tắc ít nhất một lần.
:::

## Mười kí tự, mười một byte {#sec:hlo-bytes}

Hãy đếm số kí tự của `CuSO4·5H2O`. Có mười. Bây giờ hãy hỏi máy tính xem dòng chữ này chiếm bao nhiêu chỗ trên đĩa.

```go file=examples/F5/cmd/01-bytes/main.go region=bytes
text := "CuSO4·5H2O"
fmt.Println(len([]rune(text)), "characters")
fmt.Println(len(text), "bytes")
fmt.Println([]byte(text))
```

```text
$ go run ./F5/cmd/01-bytes
10 characters
11 bytes
[67 117 83 79 52 194 183 53 72 50 79]
```

Chương trình in ra "10 kí tự" (characters) và "11 byte". Mỗi *byte* là một số từ 0 đến 255, và tệp cũng như bộ nhớ đều gồm các byte. Trong danh sách dài kia, chữ cái tiếng Anh, chữ số và một số dấu mang những số nhỏ, dưới 128, nên mỗi kí tự ấy nằm gọn trong một byte. Dấu chấm ở giữa mang số 183. Vậy mà nó chiếm hai byte, 194 và 183.

::: figure fig:hlo-dot-in-bytes {fig=f5-01-dot-in-bytes width=1}
Cùng một dòng chữ, viết hai lần. Ở trên, mỗi kí tự một ô. Ở dưới, mỗi byte một ô. Dấu chấm chiếm hai ô.
:::

Vì sao lại là hai? Trên thế giới có nhiều kí tự hơn con số 256 rất xa, nên phần lớn chúng cần hơn một byte. Cách viết mà hầu như mọi văn bản ngày nay đều dùng tên là UTF-8. Một văn bản tiếng Anh cũ vẫn giữ nguyên như trước, mỗi chữ cái một byte. Với mọi kí tự khác, byte đầu tiên là 194 hoặc lớn hơn, và nó cũng cho biết bao nhiêu byte đi liền với nhau. Ken Thompson nghĩ ra cách này trong một buổi tối tháng 9 năm 1992, trên tấm giấy lót đĩa ở một quán ăn tại New Jersey, và Rob Pike ngồi cùng bàn với ông [@wikipediautf82026]. Về sau, cả hai đều có mặt trong ba người thiết kế nên Go [@wikipediagolanguage2026].

Vậy Go có hai cách nhìn một dòng chữ. `len(text)` đếm byte. `len([]rune(text))` đếm kí tự [@pike2013]. Với `H2O`, cả hai đều cho 3, và bạn có thể làm việc nhiều năm mà không nhận ra chúng khác nhau. Rồi một hôm xuất hiện một dấu chấm, một chữ µ hay một dấu °. Người Việt thì gặp chuyện này từ ngày đầu tiên: chữ `ố` trong "số" là một kí tự và chiếm ba byte.

::: pitfall pit:hlo-bytes-for-characters (Một chữ lạ trước dấu chấm)
<!-- chb:allow S014 the strange letter is the subject of this pitfall -->
Hãy coi mỗi byte của phèn xanh là một kí tự, rồi in ra. Bạn được `CuSO4Â·5H2O`. Trước dấu chấm có chữ Â, và chẳng ai gõ nó cả. Đó là byte 194, bị đọc như thể nó là một kí tự. Chắc bạn đã từng thấy những chữ lạ như vậy trong thư điện tử hoặc trong một bảng số liệu lấy từ cân, chẳng hạn "25 Â°C". Tệp ấy không hỏng gì. Nó được viết theo UTF-8 và bị đọc từng byte một. Đừng xoá các chữ lạ bằng tay. Hãy cho chương trình biết phải đọc tệp như thế nào.
:::

Vì vậy `Parse` bắt đầu bằng `[]rune(text)`. Sau dòng này, vị trí 5 là dấu chấm và vị trí 6 là `5`, và không hàm nào phải nghĩ đến byte nữa.

## Những dấu trông giống nhau {#sec:hlo-many-dots}

Còn một cái bẫy nữa mà mắt bạn không thấy được. Danh sách của tất cả các kí tự có nhiều dấu chấm, và khi in ra, vài dấu trong đó trông y như nhau.

::: figure fig:hlo-many-dots {fig=f5-01-many-dots width=1}
Sáu dấu mà người ta gõ giữa muối và nước của nó. Với chương trình, đó là sáu con số khác nhau. Nó đọc được hai dấu đầu.
:::

Chương trình nên đọc những dấu nào? Chúng tôi chọn hai: dấu chấm giữa dòng, vì đó là dấu đúng, và dấu sao, vì nhiều bàn phím không có dấu chấm ấy. Còn những dấu khác? Chúng ta có thể đọc tất cả như cùng một dấu chấm. Với dấu chấm to đầu dòng thì chẳng hại gì. Nhưng dấu chấm câu đứng cạnh con số lại có nghĩa khác: trong `Fe0.95O`, nó là dấu ngăn phần thập phân. Một chương trình dễ dãi ở chỗ này thì có thể sai ở chỗ kia. Vì vậy chương trình của chúng ta nói nó đã gặp dấu gì, và xin một trong hai dấu mà nó biết.

Bạn có thể quyết định khác. Điều quan trọng là bạn có quyết định, ghi nó lại, và không để mặc cho may rủi.

::: figure fig:hlo-check-bytes {fig=f5-01-check-bytes width=0.8}
Dùng cho phần tự kiểm tra: bốn dòng chữ ngắn.
:::

::: check chk:a-dot-and-two-bytes
1. Mỗi dòng chữ trong @fig:hlo-check-bytes có bao nhiêu kí tự và bao nhiêu byte?
2. Soda giặt là $\ce{Na2CO3.10H2O}$. Công thức này đếm bao nhiêu nguyên tử hydrogen và bao nhiêu nguyên tử oxygen?
3. Một danh sách có 200 công thức, mỗi công thức có một dấu chấm. Một chương trình nói rằng danh sách dài hơn 200 kí tự so với số bạn đếm bằng tay. Nó đã đếm cái gì?
4. Vì sao một công thức viết bằng chữ số nhỏ, như `H₂O`, lại dài hơn `H2O` nếu tính bằng byte? (Mỗi chữ số trong mười chữ số nhỏ cần ba byte.) Nó có bao nhiêu byte?
:::
