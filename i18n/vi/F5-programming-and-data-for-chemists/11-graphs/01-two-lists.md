---
title: Hai danh sách
source: content/F5-programming-and-data-for-chemists/11-graphs/01-two-lists.md
source_hash: b86c261b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn vẽ ethanol lên một tờ giấy: hai carbon và một oxygen, nối bằng hai vạch. Một người bạn đang nghe điện thoại và muốn vẽ đúng phân tử ấy. Bạn ấy không thấy tờ giấy của bạn. Bạn nói gì đây?

"Carbon thứ nhất ở bên trái" thì không giúp được gì. Bạn ấy vẽ nó ở bên phải thì đó vẫn là ethanol. Góc vẽ trên giấy không quan trọng, các vạch dài hay ngắn cũng thế. Thử vài lần, cuối cùng bạn chỉ còn hai điều để nói. Bạn nói có những nguyên tử nào, và nói những nguyên tử nào nối với nhau. Để nói điều thứ hai, bạn cần đặt tên cho các nguyên tử, vì "cái carbon ấy" có thể là cái này hoặc cái kia. Tên đơn giản nhất là các con số.

## Đọc phân tử qua điện thoại {#sec:gph-telephone}

@fig:gph-drawing-graph-table làm việc này cho ethanol. Các hydrogen được bỏ đi, như trong mọi công thức khung. Chúng sẽ trở lại ở @sec:gph-missing-hands.

::: figure fig:gph-drawing-graph-table {fig=f5-11-drawing-graph-table width=1}
Ethanol ba lần: thành công thức khung, thành các điểm đánh số nối bằng vạch, và thành bảng. Bảng không có hình dạng, nhưng những gì hai hình kia nói về liên kết thì nó giữ đủ.
:::

Ở Tập F4 bạn đã gặp cách viết này dưới tên đồ thị phân tử (@def:smi-graph), kèm những hình tròn và vạch nối để nhìn. Chương trình thì không nhìn được gì. Vậy ta nói thật rõ nó giữ những gì.

::: definition def:gph-graph (Đồ thị là hai danh sách) {lean="none: một cách viết phân tử ra giấy"}
Một phân tử được viết thành hai danh sách. *Danh sách nguyên tử* cho mỗi nguyên tử một số thứ tự và kí hiệu nguyên tố của nó. *Danh sách liên kết* có một hàng cho mỗi liên kết: số của hai nguyên tử ở hai đầu, và *bậc* của liên kết, bằng 1 nếu là liên kết đơn, 2 nếu là liên kết đôi và 3 nếu là liên kết ba.
:::

Nguyên tử nào mang số 1? Bạn tuỳ ý chọn. Người bạn kia chỉ cần dùng đúng các số ấy trong cả hai danh sách. Bây giờ sự tự do này trông vô hại. Đến @sec:gph-two-orders, mọi rắc rối của chúng ta sẽ từ nó mà ra.

::: figure fig:gph-two-lists {fig=f5-11-two-lists-side-by-side width=1}
Hai danh sách của acetone. Nguyên tử 2 có mặt trong ba hàng của danh sách bên phải, vậy nó có ba láng giềng. Hàng có bậc 2 là liên kết đôi với oxygen.
:::

Bây giờ đi theo chiều ngược lại. Che hình vẽ trong @fig:gph-two-lists và chỉ dùng hai danh sách. Chấm bốn điểm ở đâu tuỳ ý trên giấy, ghi số và kí hiệu bên cạnh, rồi với mỗi hàng thì kẻ một vạch. Các vạch có thể cắt nhau và trông kì cục. Hãy kéo các điểm sang chỗ đẹp hơn, như thể các vạch là dây chun, và acetone hiện ra. Vậy hình vẽ nào bạn cũng viết được thành hai danh sách, và từ hai danh sách lại vẽ được hình.

## Láng giềng của tôi là ai? {#sec:gph-neighbours}

Danh sách liên kết thì ngắn, nhưng dùng thì chậm. Giả sử bạn đứng ở nguyên tử 2 và muốn biết mình đi được đến đâu. Bạn phải đọc cả danh sách, vì một liên kết của nguyên tử 2 có thể nằm ở bất cứ hàng nào, bên trái hay bên phải. Vì thế chương trình làm danh sách thứ ba từ danh sách thứ hai.

**Bảng láng giềng** có một hàng cho mỗi nguyên tử, và trong hàng là số của mọi nguyên tử nối với nó. @fig:gph-neighbours là bảng của acetone.

::: figure fig:gph-neighbours {fig=f5-11-neighbours-of-each width=0.95}
Bảng láng giềng của acetone. Mỗi liên kết có mặt hai lần, mỗi lần ở hàng của một đầu.
:::

Mỗi liên kết có hai đầu, nên nó cho hai mục. Ba liên kết cho sáu mục. Khi lập bảng bằng tay, đây là một phép thử tốt: đếm số mục, và một nửa số ấy phải bằng số liên kết. Nếu đếm ra số lẻ, bạn đã quên một phía của liên kết nào đó.

::: example ex:gph-ethanol (Cùng công thức, khác láng giềng)
Hai dòng SMILES, `CCO` và `COC`, đều là $\ce{C2H6O}$. Ta đánh số các chữ cái từ trái sang phải.

| Nguyên tử | trong `CCO` | láng giềng của nó | trong `COC` | láng giềng của nó |
| -- | -- | ------ | -- | ------ |
| 1 | C | 2 | C | 2 |
| 2 | C | 1, 3 | O | 1, 3 |
| 3 | O | 2 | C | 2 |

Các hàng có những con số y như nhau. Chỉ kí hiệu là khác: ở phân tử thứ nhất, nguyên tử đứng giữa là carbon, còn ở phân tử thứ hai là oxygen. Phân tử thứ nhất là ethanol, một chất lỏng. Phân tử thứ hai là dimethyl ether, ở trong phòng ấm là chất khí. Công thức không phân biệt được chúng, còn bảng thì được.
:::

## Hai danh sách trong Go {#sec:gph-lists-in-go}

Trong chương trình, mỗi danh sách là một slice, và mỗi hàng là một `struct` như ở Chương 2. Một nguyên tử có tên và thêm ba ngăn mà về sau ta mới cần. Một liên kết có hai con số và bậc của nó.

```go file=examples/F5/graph/graph.go region=molecule
// Atom is one atom of a molecule.
type Atom struct {
    Name      string // the symbol of its element
    Flat      bool   // true when the line has a small letter for it
    Hydrogens int    // the hydrogens that nobody wrote
    Place     int    // where it stands in the line, counted from 1
}

// Bond joins the atoms number A and B. Order is 1, 2 or 3.
type Bond struct {
    A, B, Order int
}

// Molecule is two lists: the atoms, and the bonds between them.
type Molecule struct {
    Atoms []Atom
    Bonds []Bond
}
```

Cả chương trình nằm trong thư mục `examples/F5/graph` thuộc kho mã của cuốn sách này. `Atoms []Atom` là một slice gồm các nguyên tử, `Bonds []Bond` là một slice gồm các liên kết. Hai dòng này là toàn bộ phân tử. Không có chỗ nào cho góc, độ dài hay hình vẽ.

Có một điều cần để ý. Trên giấy, ta đếm nguyên tử từ 1, như các nhà hoá học. Trong một slice, vị trí đầu tiên mang số 0. Vậy nguyên tử 2 của hình vẽ nằm ở vị trí 1 của slice. Chương trình giữ cách đếm riêng ở bên trong, và chỉ khi in ra mới cộng thêm 1.

Bây giờ đến bảng láng giềng. Hàm này đi qua các liên kết một lượt, và ghi mỗi liên kết vào cả hai phía.

```go file=examples/F5/graph/graph.go region=neighbours
// Neighbours gives for each atom the numbers of the atoms that it is joined to.
func Neighbours(m Molecule) [][]int {
    near := make([][]int, len(m.Atoms)) // one empty list for each atom
    for _, bond := range m.Bonds {
        near[bond.A] = append(near[bond.A], bond.B)
        near[bond.B] = append(near[bond.B], bond.A)
    }
    return near
}
```

`make([][]int, len(m.Atoms))` tạo ra một slice có số chỗ cho trước, ở đây là một danh sách trống cho mỗi nguyên tử. Rồi đến vòng lặp. Với liên kết giữa C 2 và O 3, dòng thứ nhất trong vòng lặp ghi oxygen vào hàng của carbon, và dòng thứ hai ghi carbon vào hàng của oxygen. @fig:gph-written-twice cho thấy bước này.

::: figure fig:gph-written-twice {fig=f5-11-bond-written-twice width=1}
Một liên kết, hai dòng của chương trình, hai mục trong bảng. Mỗi dòng lo cho một đầu của liên kết.
:::

Hãy chạy nó từ thư mục `examples`. Những dòng đầu của kết quả là hai phân tử trong @ex:gph-ethanol. Số vòng (`rings`) cũng đứng ở đó, và về sau ta mới hiểu nó từ đâu ra.

```text
go run ./F5/cmd/11-read

CCO C2H6O rings: 0
  1 C: 2
  2 C: 1 3
  3 O: 2
COC C2H6O rings: 0
  1 C: 2
  2 O: 1 3
  3 C: 2
```

**Làm hỏng nó.** Giả sử có người vội quá mà quên dòng thứ hai trong vòng lặp. Chương trình vẫn chạy. Với ethanol, nó in 2 sau nguyên tử 1, in 3 sau nguyên tử 2, và không in gì sau nguyên tử 3. Trông vẫn ra một cái bảng. Nhưng giờ oxygen không có láng giềng nào, trong khi carbon lại nhận oxygen làm láng giềng. Trên một bảng như thế, bạn đi được từ nguyên tử 1 đến nguyên tử 3 mà không bao giờ quay về được. Phép thử ở trên tìm ra lỗi này: hai liên kết phải cho bốn mục, mà ở đây chỉ có hai.

## Điều hai danh sách không nói {#sec:gph-not-said}

Một danh sách nguyên tử và một danh sách liên kết thì chẳng có bao nhiêu. Chúng không biết gì về góc ở oxygen, về tay trái và tay phải, về nhiệt độ sôi hay về mùi. Cần đến điều nào trong số ấy, bạn phải lấy nó từ chỗ khác, và Chương 12 chỉ cho bạn tìm ở đâu.

Nhưng những gì có trong đó đủ cho rất nhiều câu hỏi. Công thức phân tử là gì? Có những vòng nào? Có oxygen nào đứng cạnh một carbon mà carbon ấy có liên kết đôi với một oxygen khác không? Trong một cơ sở dữ liệu có một trăm triệu phân tử, không ai ngồi nhìn hình vẽ. Các chương trình đi qua những danh sách như thế này.

::: figure fig:gph-check-table {fig=f5-11-check-table width=0.8}
Dùng cho phần tự kiểm tra: một bảng láng giềng của bốn nguyên tử. Dấu = đứng trước một láng giềng ở đầu kia của một liên kết đôi.
:::

::: check chk:two-lists
1. Hãy vẽ phân tử của @fig:gph-check-table. Bếp nhà nào cũng có nó. Nó là chất gì?
2. Lập bảng láng giềng cho propan-2-ol, `CC(C)O`. Bảng phải có bao nhiêu mục?
3. Một bảng có 21 mục. Bạn biết ngay điều gì?
4. Bạn của bạn đánh số các nguyên tử của ethanol bắt đầu từ oxygen: O 1, C 2, C 3. Hãy viết bảng của bạn ấy. Bảng ấy có sai không?
:::
