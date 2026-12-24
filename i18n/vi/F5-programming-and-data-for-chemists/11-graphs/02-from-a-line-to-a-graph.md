---
title: Từ một dòng đến một đồ thị
source: content/F5-programming-and-data-for-chemists/11-graphs/02-from-a-line-to-a-graph.md
source_hash: 99afb6c4
translator: agent:vi-2026-12
reviewed_by: ""
---

Menthol, vị mát của bạc hà, nằm trong cơ sở dữ liệu dưới dạng `CC(C)C1CCC(C)CC1O`. Hãy đọc nó bằng ngón tay, từng kí tự một. Hai chữ cái đầu thì đơn giản. Rồi một dấu ngoặc mở ra, và từ Chương 1 bạn đã biết điều đó nghĩa là gì: có một thứ phải chờ. Nhưng thứ phải chờ ở đây không phải là một danh sách các số đếm. Nó là một nguyên tử.

## Một ngón tay và một chồng {#sec:gph-finger}

Khi đọc một dòng như thế bằng tay, ngón tay của bạn lúc nào cũng đặt trên một nguyên tử. Đó là nguyên tử mà chữ cái tiếp theo sẽ nối vào. Sau phần lớn các chữ cái, ngón tay chuyển sang nguyên tử mới. Dấu ngoặc thì bảo: hãy nhớ nguyên tử này, vì ta sẽ quay lại.

@fig:gph-branch làm việc ấy cho acetone, `CC(C)=O`. Khi ngoặc mở ra, số của nguyên tử được đặt lên một chồng. Khi ngoặc đóng lại, ngón tay trở về nguyên tử nằm trên đỉnh chồng.

::: figure fig:gph-branch {fig=f5-11-branch-on-the-pile width=1}
Dòng `CC(C)=O` trong năm bước. Vòng tròn xanh là ngón tay, và chồng ở bên phải giữ nguyên tử đang chờ. Sau dấu đóng ngoặc, ngón tay trở về nguyên tử 2.
:::

Ở Chương 1, nằm trên chồng là một danh sách nguyên tử, còn ở đây là một con số. Nhưng lí do thì vẫn thế. Một dấu ngoặc mở ra bên trong một thứ chưa xong, và nhánh lại có thể có nhánh. Cái nào mở sau cùng thì phải xong trước tiên (@def:hlo-stack).

Chữ số thì khác. Nó không chờ trên một chồng, vì các vòng có thể cắt chéo nhau. Trong naphthalene, `c1ccc2ccccc2c1`, số 2 mở sau số 1 và đóng trước nó. Trong caffeine, số 2 cũng mở sau số 1, nhưng số 1 lại đóng trước. Vậy mỗi chữ số có một ngăn riêng, như ở tủ gửi đồ. Người thứ nhất cầm số 1 để lại một nguyên tử trong ngăn. Người thứ hai cầm số 1 đến lấy nó ra, và hai nguyên tử được nối với nhau.

::: figure fig:gph-digit-waits {fig=f5-11-digit-waits width=1}
Vòng của menthol khép lại. Số `1` thứ nhất để nguyên tử 4 vào ngăn số 1. Số `1` thứ hai đến khi ngón tay đang ở nguyên tử 10, và liên kết từ 10 đến 4 khép kín vòng.
:::

Bây giờ gom mọi quy tắc vào một tấm thẻ. Chúng dùng cho một phần nhỏ của SMILES, và @fig:gph-six-signs xếp các kí tự ấy thành bảng.

::: algorithm alg:gph-read (Từ một dòng ra hai danh sách)
1. *Chữ cái:* ghi một nguyên tử mới vào danh sách nguyên tử. Nếu ngón tay đang ở trên một nguyên tử, ghi một liên kết giữa hai nguyên tử. Đặt ngón tay lên nguyên tử mới.
2. *`=` hoặc `#`:* liên kết tiếp theo có bậc 2 hoặc 3. Mọi liên kết khác có bậc 1.
3. *`(`:* đặt số của nguyên tử dưới ngón tay lên chồng.
4. *`)`:* lấy con số trên đỉnh ra khỏi chồng, và đặt ngón tay lên nguyên tử ấy.
5. *Chữ số:* nếu ngăn của nó trống, để nguyên tử dưới ngón tay vào đó. Nếu trong ngăn đã có một nguyên tử, ghi một liên kết giữa nó và nguyên tử dưới ngón tay, rồi dọn trống ngăn.
6. *Dấu chấm:* nhấc ngón tay lên. Chữ cái tiếp theo bắt đầu một mảnh mới, không có liên kết.
:::

Đến cuối, chồng phải trống, và không ngăn nào của các chữ số còn giữ nguyên tử.

::: figure fig:gph-six-signs {fig=f5-11-six-signs width=1}
Sáu loại kí tự ngoài các chữ cái. Các chữ lớn là C, N, O, S, P, F, Cl, Br và I, các chữ nhỏ là c, n, o và s.
:::

Hãy cầm tấm thẻ mà đi qua menthol. @fig:gph-read-the-line cho thấy trạng thái sau mười kí tự. Trên trang web, bạn đi tới đi lui được.

::: figure fig:gph-read-the-line {fig=f5-11-read-the-line width=1 interactive=read-the-line}
Menthol sau mười trong 17 kí tự. Đã ghi được bảy nguyên tử và sáu liên kết, ngón tay ở nguyên tử 7, và nguyên tử 4 đang chờ số `1` thứ hai.
:::

Khi hết dòng, có 11 nguyên tử và 11 liên kết. Mười liên kết đến từ các chữ cái, một liên kết đến từ cặp số 1. Lúc nào cũng vậy. Mỗi chữ cái sau chữ cái đầu cho một liên kết, và mỗi cặp chữ số giống nhau cho thêm một liên kết nữa. Hãy nhớ điều này cho @sec:gph-walk.

## Vẫn tấm thẻ ấy, viết bằng Go {#sec:gph-card-in-go}

Trong lúc đọc, chương trình phải nhớ những gì? Đúng những thứ đang bày trên bàn của bạn: ngón tay, bậc của liên kết tiếp theo, cái chồng, và các ngăn của chữ số.

```go file=examples/F5/graph/read.go region=hand
// hand is what the program holds while it reads.
type hand struct {
    last    int          // the atom at which we stand
    order   int          // the bond that comes next: 1, 2 or 3
    pile    []int        // the atoms at which a bracket was opened
    waiting map[rune]end // the ring numbers that wait for their partner
}

// end is one end of a bond whose other end is still to come.
type end struct {
    atom, order int
}
```

`last` là ngón tay. `waiting` là một map: bên trái là chữ số, bên phải là nguyên tử nằm ở đó. Nếu dấu liên kết đứng trước chữ số, ta cũng phải giữ bậc của nó, vì thế `end` có hai con số.

Trước khi ghi được một liên kết, ta cần một điều mới. Khi một hàm nhận một phân tử, nó nhận một *bản sao* của hai danh sách. Nếu hàm thêm một liên kết, liên kết ấy nằm trên bản sao, và phân tử ban đầu không hề hay biết. Một *con trỏ* (pointer) cho biết phân tử ban đầu nằm ở đâu, nhờ thế hàm làm việc trên chính phân tử ấy chứ không trên bản sao. Khác nhau là ở dấu sao trong `*Molecule`:

```go file=examples/F5/graph/graph.go region=join
// join writes a new bond into the molecule.
func join(m *Molecule, a, b, order int) {
    m.Bonds = append(m.Bonds, Bond{A: a, B: b, Order: order})
}
```

Ai gọi hàm này thì viết `join(&m, 1, 2, 1)`, và dấu `&` nghĩa là "chính phân tử ấy". `append` đặt hàng mới vào cuối danh sách liên kết.

Bây giờ đến chính tấm thẻ. `step` đọc thứ đứng ở một vị trí rồi trả về vị trí tiếp theo. Mỗi `case` là một dòng của tấm thẻ, và dòng cuối, `default`, là chữ cái.

```go file=examples/F5/graph/read.go region=step
// step reads what stands at place i and gives the next place.
func step(m *Molecule, now *hand, signs []rune, i int) int {
    switch signs[i] {
    case '(': // this atom waits on the pile
        now.pile = append(now.pile, now.last)
    case ')': // back to the atom that waited
        now.last = now.pile[len(now.pile)-1]
        now.pile = now.pile[:len(now.pile)-1]
    case '=':
        now.order = 2
    case '#':
        now.order = 3
    case '.': // a new piece begins, with no bond
        now.last = nobody
    case '1', '2', '3', '4', '5', '6', '7', '8', '9':
        closeRing(m, now, signs[i])
    default:
        return addAtom(m, now, signs, i)
    }
    return i + 1
}
```

`now.last` là ngón tay, còn `nobody` là một con số không nguyên tử nào mang, −1. Cái chồng làm việc như ở Chương 1, với `append` để "đặt lên trên" và `len(now.pile)-1` cho đỉnh chồng.

Một chữ cái cần thêm vài dòng. Hàm `symbol` tìm xem kí hiệu dài bao nhiêu, vì `Cl` có hai chữ còn `C` có một chữ. Chúng tôi không in hàm ấy ở đây.

```go file=examples/F5/graph/read.go region=atom
// addAtom reads one atom, joins it to the last one, and gives the next place.
func addAtom(m *Molecule, now *hand, signs []rune, i int) int {
    name, flat, next := symbol(signs, i)
    m.Atoms = append(m.Atoms, Atom{Name: name, Flat: flat, Place: i + 1})
    newest := len(m.Atoms) - 1
    if now.last != nobody {
        join(m, now.last, newest, now.order)
    }
    now.last = newest
    now.order = 1
    return next
}
```

Còn đây là chữ số với ngăn tủ của nó:

```go file=examples/F5/graph/read.go region=ring
// closeRing meets a ring number. The first one waits, and the second one makes a bond.
func closeRing(m *Molecule, now *hand, number rune) {
    first, waits := now.waiting[number]
    if waits {
        join(m, first.atom, now.last, max(first.order, now.order))
        delete(now.waiting, number)
    } else {
        now.waiting[number] = end{atom: now.last, order: now.order}
    }
    now.order = 1
}
```

Khi hỏi một map về một cái tên, bạn được nhận thêm câu trả lời thứ hai. `waits` là `true` khi có thứ gì nằm ở đó. `delete` lấy nó đi, để chữ số ấy còn dùng lại được cho một vòng khác. `max` lấy số lớn hơn trong hai số: khi một đầu nói "đôi" còn đầu kia không nói gì, liên kết là liên kết đôi.

Hàm `Read` gọi `step` cho đến khi hết dòng. Với acetone, chương trình cho:

```text
CC(C)=O C3H6O rings: 0
  1 C: 2
  2 C: 1 3 4
  3 C: 2
  4 O: 2
```

Hãy so với @fig:gph-neighbours. Đó chính là cái bảng ấy.

**Làm hỏng nó.** Hãy nhìn dòng `now.order = 1` trong `addAtom`. Nó trông như chuyện vặt, và bạn có thể quên nó. Khi ấy ethanol, acetone và đường vẫn ra đúng, vì trong các dòng này không có gì đứng sau một liên kết đôi. Bây giờ lấy propene, `C=CC`. Dấu bằng làm cho liên kết thứ nhất thành liên kết đôi, rồi không ai đưa bậc về lại 1. Thế là liên kết thứ hai cũng thành liên kết đôi. Chương trình ghi hai liên kết đôi và công thức $\ce{C3H4}$, trong khi công thức đúng là $\ce{C3H6}$. Nó không báo một lời nào. Một chương trình đã thử với ba phân tử vẫn có thể sai ở phân tử thứ tư.

## Một dòng mà nó từ chối {#sec:gph-refuses}

Những dòng ngoài đời có nhiều kí tự hơn các dòng của ta. Ngoặc vuông giữ điện tích và tay trái, tay phải, `%10` là số khép vòng mười, và có những dấu cho hai phía của một liên kết đôi [@opensmiles2016]. Chương trình đọc của ta không biết chúng. Gặp một kí tự như thế, nó nên làm gì?

::: figure fig:gph-refuses {fig=f5-11-signs-it-refuses width=1}
Một dòng có ngoặc vuông, và câu trả lời của chương trình. Ngón tay đứng ở chỗ mà việc đọc dừng lại.
:::

Nó không được bỏ qua kí tự ấy. Nếu bỏ qua, nó sẽ đọc nốt phần còn lại và đưa cho bạn một phân tử, chỉ có điều không phải phân tử của bạn. Vì vậy nó dùng quy tắc của @alg:hlo-error: nói đã thấy gì, ở đâu, đáng lẽ phải là gì, và không đưa ra kết quả nào. Với `C1CC(C`, nó nói:

```text
C1CC(C cannot be read: position 5: this bracket is never closed
```

Tức là không đọc được: ở vị trí 5, dấu ngoặc này không bao giờ được đóng. Dòng ấy còn lỗi thứ hai, số `1` không có bạn cặp. Lúc đầu, một thông báo là đủ. Chữa xong lỗi thứ nhất thì chương trình cho bạn biết lỗi tiếp theo. Chương trình đầy đủ có 16 thông báo.

::: figure fig:gph-check-line {fig=f5-11-check-line width=1}
Dùng cho phần tự kiểm tra: bốn hình vẽ. Một hình là của dòng trong câu hỏi 1.
:::

::: check chk:from-a-line-to-a-graph
1. Hình nào trong @fig:gph-check-line là của `CC1CCC(O)C1`?
2. Hãy đọc `CC(C(C)O)C` bằng ngón tay. Khi đến chữ O, trên chồng có gì?
3. Một người bạn chỉ giữ *một* nguyên tử chờ chứ không dùng chồng. Dấu mở ngoặc mới ghi đè lên cái cũ. Với dòng nào trong các dòng này thì bạn ấy được một đồ thị sai: `CC(C)O`, `CC(C)C(C)C`, `CC(C(C)O)C`?
4. Chương trình làm gì với `C12CC1C2`? Mỗi chữ số nối những nguyên tử nào?
:::
