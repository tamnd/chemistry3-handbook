---
title: Chồng ngoặc đang mở
source: content/F5-programming-and-data-for-chemists/01-hello-water/03-the-pile-of-open-brackets.md
source_hash: 748f1fd8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy kéo lại dải giấy $\ce{Ca(OH)2}$ qua khe, lần này đặt thêm một tờ giấy bên cạnh. Gặp kí hiệu nào thì bạn ghi vào. Calcium, một. Rồi dấu ngoặc mở ra. Oxygen, một. Hydrogen, một. Dấu ngoặc đóng lại, và số 2 hiện ra. Bây giờ bạn phải gấp đôi oxygen và hydrogen, mà *không* gấp đôi calcium. Nhưng cả ba nằm trên cùng một tờ giấy, cái nọ dưới cái kia. Cái nào đã đến sau dấu ngoặc?

Bạn cần hai tờ giấy. Ý tưởng của mục này chỉ có vậy.

::: figure fig:hlo-two-looks {fig=f5-01-what-you-see width=1}
Bạn nhìn cái nhãn, và chương trình nhìn nó sau bốn kí tự. Chữ O đã nằm trong một danh sách riêng.
:::

## Mỗi dấu ngoặc một danh sách {#sec:hlo-pile}

Khi gặp dấu mở ngoặc, hãy lấy một tờ giấy mới và đặt lên trên tờ cũ. Chỉ ghi vào tờ trên cùng. Khi gặp dấu đóng ngoặc, nhấc tờ trên cùng ra, rồi cộng những gì ghi trên đó vào tờ bên dưới, bao nhiêu lần thì con số cho biết. @fig:hlo-pile-grows làm như vậy với $\ce{Al2(SO4)3}$. Chúng tôi vẽ các tờ giấy thành những cái đĩa nhỏ, vì trong bài thực hành bạn sẽ dùng đĩa thật.

::: figure fig:hlo-pile-grows {fig=f5-01-pile-grows width=1}
Chồng đĩa của $\ce{Al2(SO4)3}$ qua sáu hình. Dưới mỗi hình là phần vừa đọc. Dấu mở ngoặc đặt thêm một cái đĩa lên trên, dấu đóng ngoặc lấy nó đi.
:::

Hãy tự làm bước cuối trước khi đọc tiếp. Ở hình thứ năm, bên dưới có Al 2, bên trên có S 1 và O 4. Bây giờ đến `)3`. Danh sách trên cùng được nhấc ra, và ba lần S 1 và O 4 đi vào danh sách bên dưới: S 3 và O 12. Kết quả là Al 2, S 3, O 12.

::: definition def:hlo-stack (Ngăn xếp) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Ngăn xếp* (stack) là một chồng mà bạn chỉ đặt vào từ trên đỉnh và chỉ lấy ra từ trên đỉnh. Thứ đặt vào sau cùng được lấy ra trước tiên.
:::

Ý tưởng này già hơn hầu hết các máy tính. Alan Turing mô tả nó năm 1946 và dùng hai từ "bury" (chôn) và "unbury" (đào lên). Năm 1955, Klaus Samelson và Friedrich Bauer ở Munich cũng nghĩ ra nó, và gọi nó là cái hầm chứa [@wikipediastackdatatype2026]. Không ai trong số họ nghĩ đến hoá học. Nhưng ai cũng phải làm xong việc bên trong rồi mới làm tiếp được việc bên ngoài, và dấu ngoặc đòi hỏi đúng như thế.

Bây giờ là các quy tắc. Chúng dành cho một nhóm, tức là một công thức không có dấu chấm. Người không biết chút hoá học nào cũng làm theo được.

::: algorithm alg:hlo-parse (Từ công thức đến các nguyên tử)
1. Bắt đầu với một danh sách trống. Nó nằm dưới đáy chồng.
2. *Chữ hoa:* nếu sau nó có một chữ thường thì lấy luôn cả chữ ấy. Đó là một kí hiệu.
3. *Các chữ số sau một kí hiệu hoặc sau dấu đóng ngoặc:* đọc tất cả thành một số. Nếu không có chữ số nào thì số ấy là 1.
4. *Kí hiệu cùng với số của nó:* cộng vào danh sách trên cùng.
5. *Dấu mở ngoặc:* đặt một danh sách mới, còn trống, lên trên.
6. *Dấu đóng ngoặc:* nhấc danh sách trên cùng ra, và cộng nó vào danh sách bên dưới, bao nhiêu lần thì số của nó cho biết.
:::

Khi công thức đã hết, còn lại một danh sách, và danh sách ấy là câu trả lời. Một chương trình đọc văn bản theo những quy tắc như vậy, và nói các phần của nó gắn với nhau ra sao, gọi là **bộ phân tích cú pháp** (parser).

::: figure fig:hlo-railway {fig=f5-01-railway width=1}
Các quy tắc vẽ thành đường sắt. Mỗi kí tự bẻ ghi, và đường ray nào cũng dẫn trở lại kí tự tiếp theo.
:::

::: figure fig:hlo-run-the-pile {fig=f5-01-run-the-pile width=1 interactive=run-the-pile}
$\ce{Ca(OH)2}$ sau năm kí tự. Chương trình đã gặp H, và nó chưa biết rằng H được tính hai lần. Trên trang web, bạn đi tới và đi lui qua ba công thức.
:::

## Bảy kí tự, hai câu trả lời {#sec:hlo-two-answers}

::: example ex:hlo-calcium-hydroxide (Cái nhãn trên giá)
Hãy làm theo các quy tắc với $\ce{Ca(OH)2}$. Danh sách trên cùng đứng ở bên phải.

| Đọc | Quy tắc | Chồng, từ dưới lên trên |
| ---- | -- | ------------------------ |
| chưa đọc gì | 1 | trống |
| `Ca` | 2, 3, 4 | Ca 1 |
| `(` | 5 | Ca 1 / trống |
| `O` | 2, 3, 4 | Ca 1 / O 1 |
| `H` | 2, 3, 4 | Ca 1 / O 1, H 1 |
| `)2` | 3, 6 | Ca 1, O 2, H 2 |

Vậy khối lượng là $40{,}078 + 2 \times 15{,}999 + 2 \times 1{,}008 = \qty{74.092}{g/mol}$.
:::

Bây giờ hãy hình dung một người viết chương trình này trong lúc vội, không dùng chồng nào. Quy tắc của anh ấy là: con số đếm nguyên tử đứng trước nó. Điều đó đúng với $\ce{H2O}$, với $\ce{CO2}$ và với đường ăn. Anh ấy thử chương trình với ba chất ấy, và nó chạy đúng. Trong $\ce{Ca(OH)2}$, nguyên tử đứng trước số 2 là hydrogen. Chương trình của anh ấy tìm ra Ca 1, O 1, H 2 và in ra 58,093 g/mol.

::: figure fig:hlo-last-atom {fig=f5-01-last-atom-only width=1}
Hai quy tắc cho một con số. Khối lượng của hai câu trả lời vẽ theo cùng một tỉ lệ. Thanh sai thiếu mất một nguyên tử oxygen, tức 15,999 g cho mỗi mol.
:::

Hãy che hình đi và nhìn hai con số: 58,093 và 74,092. Cả hai đều có năm chữ số. Cả hai đều có đơn vị đúng. Trong con số sai không có gì trông sai cả.

::: misconception mis:hlo-it-runs (Chạy được nghĩa là đúng)
*Ý nghĩ:* chương trình chạy đến hết và in ra một con số. Nếu có lỗi thì máy tính đã tìm ra rồi.

*Sự thật:* trình biên dịch tìm ra những gì vi phạm quy tắc của ngôn ngữ. Quy tắc "con số đếm nguyên tử đứng trước nó" không vi phạm quy tắc nào của Go. Nó vi phạm một quy tắc của hoá học, và chỉ có con người, hoặc một bài kiểm thử do con người viết, mới tìm ra điều đó (@sec:hlo-two-answers). Lượng cân nào dựa vào con số 58,093 thì thiếu 22 phần trăm calcium hydroxide so với dự định. Chương 2 nói về những bài kiểm thử bắt được các con số như vậy.
:::

## Chồng danh sách trong Go {#sec:hlo-pile-in-go}

Trước hết, chúng ta cần một danh sách trong đó mỗi nguyên tố có số đếm của mình. Một dãy số thì không được, vì chúng ta muốn hỏi "có bao nhiêu O?" chứ không hỏi "ở vị trí 2 có gì?". Go có *map* cho việc này, một thứ giống như bảng tra: bên trái là tên, bên phải là số.

::: figure fig:hlo-map {fig=f5-01-map-of-counts width=0.8}
Một map có ba mục. Hỏi một cái tên không có trong đó thì câu trả lời là 0.
:::

Bạn viết `atoms["O"]` để hỏi số nguyên tử oxygen, và viết `atoms["O"] = 12` để ghi số ấy vào. Một cái tên chưa bao giờ được ghi vào cho ra 0, không báo lỗi [@gospec2026]. Để đếm nguyên tử thì như vậy rất vừa ý. Aluminium sulfate (nhôm sunfat) có không nguyên tử đồng, và oxygen đầu tiên cứ thế cộng vào số không, chẳng cần xét riêng. Lát nữa chúng ta sẽ gặp một chỗ mà chính sự dễ dãi ấy gây hại.

Hàm đầu tiên cộng một danh sách vào danh sách khác, `n` lần. Đó là nửa sau của quy tắc 6, và cũng là quy tắc 4 nếu danh sách chỉ có một kí hiệu.

```go file=examples/F5/formula/formula.go region=add
// add puts the atoms of one list into another one, n times.
func add(into, from map[string]int, n int) {
    for name, count := range from {
        into[name] = min(into[name]+n*count, tooMany)
    }
}
```

`for name, count := range from` đi qua mọi mục của một map. Nó không theo thứ tự cố định nào, và ở đây thứ tự không quan trọng. `min` lấy số nhỏ hơn trong hai số. Chúng ta cần nó vì có người có thể gõ $\ce{H999999}$ trong ngoặc nằm trong ngoặc, và đến một cỡ nào đó số nguyên hết chỗ chứa rồi nhảy xuống dưới không. Vì vậy phép đếm dừng ở một triệu triệu nguyên tử, và lát nữa chương trình sẽ báo điều đó.

Và đây là chính bộ phân tích cú pháp. Nó là đoạn mã dài nhất của chương. Khi đọc, hãy đặt hình đường sắt bên cạnh. Từ `case` đứng ở đầu mỗi đường ray.

```go file=examples/F5/formula/formula.go region=group
// group reads from place i to the next dot or to the end.
// It gives the atoms and the next place.
func group(signs []rune, i int) (map[string]int, int) {
    pile := []map[string]int{{}} // one list, and it is empty
    for i < len(signs) && !isDot(signs[i]) {
        top := pile[len(pile)-1]
        switch signs[i] {
        case '(': // a new list on the pile
            pile = append(pile, map[string]int{})
            i = i + 1
        case ')': // take the list off, n times into the one under it
            n, next := number(signs, i+1)
            pile = pile[:len(pile)-1]
            add(pile[len(pile)-1], top, n)
            i = next
        default: // a symbol and its number
            name, after := symbol(signs, i)
            n, next := number(signs, after)
            add(top, map[string]int{name: 1}, n)
            i = next
        }
    }
    return pile[0], i
}
```

Chồng ở đây (`pile`) là một slice gồm các map. Map ở cuối slice là đỉnh chồng (`top`). Có `len(pile)` danh sách, và danh sách đầu tiên mang số 0, nên đỉnh mang số `len(pile)-1`. Lại là chuyện lệch một, và lần này chúng ta làm đúng. `append` đặt một danh sách lên chồng. `pile[:len(pile)-1]` là chồng đã bỏ đi danh sách cuối. `default` là đường ray cho mọi thứ còn lại.

Hãy đi theo dòng của `)` với $\ce{Ca(OH)2}$. Danh sách trên cùng có O 1 và H 1, và hộp `top` vẫn giữ nó sau khi nó đã rời chồng. `number` đọc số 2. Rồi `add` cộng O 1 và H 1 hai lần vào danh sách bên dưới. Không dòng nào trong chương trình này nhắc đến hydroxide.

Một chương trình gọi tất cả những hàm này và in với ba chữ số thập phân cho ta:

```text
Ca(OH)2 74.092 g/mol map[Ca:1 H:2 O:2]
```

Khi in một map, các tên hiện ra theo thứ tự bảng chữ cái.

## Hộp trong hộp {#sec:hlo-nested}

Nếu trong ngoặc lại có ngoặc thì sao? $\ce{((CH3)3Si)2O}$ là công thức của một hợp chất silicon (silic) có hai nửa giống nhau. Chúng ta chưa viết quy tắc nào cho trường hợp này. Có cần không?

::: figure fig:hlo-nested {fig=f5-01-brackets-in-brackets width=1}
Ngoặc trong ngoặc là hộp trong hộp. Hộp trong được tính ba lần, hộp ngoài hai lần.
:::

Không cần. Dấu mở ngoặc thứ hai đặt danh sách thứ ba lên chồng. Dấu đóng ngoặc đầu tiên nhấc danh sách này ra và cộng nó ba lần vào danh sách bên dưới, nơi silicon sắp đến. Dấu đóng ngoặc tiếp theo làm như vậy với số 2. Cuối cùng có 6 C, 18 H, 2 Si và 1 O. Các quy tắc không hề nói chồng được cao đến đâu. Người cầm bút chì thì đến dấu ngoặc thứ ba đã mệt. Sáu quy tắc thì không.

Vì sao cách này đúng? Vì khối lượng cũng cộng lại theo cách ấy.

::: law law:hlo-sum-of-parts (Tổng của các phần) {lean="none: suy ra từ việc cộng theo từng nhóm, như lời văn đã chỉ ra"}
Khối lượng mol của một công thức bằng tổng khối lượng mol của các phần. Con số sau dấu ngoặc nhân khối lượng của mỗi phần trong ngoặc.
:::

Đó là quy tắc bạn đã biết trong đại số, $n\,(a + b) = n\,a + n\,b$, và dấu ngoặc trong công thức hoá học tuân theo nó. Vì vậy bạn có thể đi hai đường và phải đến cùng một con số: đếm hết nguyên tử rồi mới cân, hoặc cân cả nhóm rồi mới nhân. Với $\ce{Ca(OH)2}$, đường thứ hai cho $40{,}078 + 2 \times 17{,}007 = 74{,}092$. Khi hai đường có những bước khác nhau mà cho cùng một con số, một lỗi muốn trốn được thì phải xảy ra hai lần.

Định luật này nói về khối lượng, và không nói về tính chất nào khác. Thể tích của một muối không phải là tổng thể tích của các phần, và màu của nó cũng không phải là tổng của các màu.

::: figure fig:hlo-check-pile {fig=f5-01-check-pile width=1}
Dùng cho phần tự kiểm tra: bốn trạng thái của chồng danh sách với $\ce{Mg(OH)2}$. Có một trạng thái không thể sinh ra từ các quy tắc.
:::

::: check chk:the-pile-of-open-brackets
1. Trạng thái nào trong @fig:hlo-check-pile là sai? Quy tắc nào đã bị vi phạm?
2. Hãy làm $\ce{(NH4)2CO3}$ bằng bút chì. Khi đọc đến chữ C, trên chồng có mấy danh sách?
3. Chồng cao đến đâu với $\ce{((CH3)3Si)2O}$, và với một công thức không có ngoặc?
4. Quy tắc "con số đếm nguyên tử đứng trước nó" là sai. Hãy kể hai công thức của những chất trong bếp hoặc trên giá ở trường mà quy tắc ấy vẫn cho kết quả đúng.
:::
