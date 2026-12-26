---
title: Những hydrogen không ai viết ra
source: content/F5-programming-and-data-for-chemists/11-graphs/03-the-hydrogens-that-nobody-wrote.md
source_hash: 64be0979
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương trình đã đọc `CCO`. Nó giữ ba nguyên tử và hai liên kết. Bây giờ hỏi nó công thức phân tử, nó chỉ nói được $\ce{C2O}$. Thiếu sáu nguyên tử, tức là hai phần ba phân tử. Không ai viết chúng ra, vì ai cũng biết chúng ở đó. Làm sao nói cho một chương trình điều mà ai cũng biết?

## Đếm số tay {#sec:gph-missing-hands}

Khi đọc một công thức khung, bạn làm việc ấy trong đầu. Một đỉnh có hai vạch thì cần hai hydrogen, vì carbon có bốn liên kết. Tập F4 có quy tắc cho các dòng SMILES: người đọc thêm hydrogen vào một nguyên tử cho đến khi nó có đủ số liên kết thường gặp (@sec:smi-hydrogen). Để làm thế, chương trình cần hai thứ. Nó cần một bảng ghi các số thường gặp, và cần biết mỗi nguyên tử đã có bao nhiêu liên kết.

::: figure fig:gph-usual-bonds {fig=f5-11-usual-bonds width=0.95}
Số liên kết thường gặp trong chương này. Lưu huỳnh và phosphorus có hơn một số, và chương trình lấy số đầu tiên đủ lớn.
:::

Thứ hai thì lấy từ danh sách liên kết. Hãy đi qua danh sách một lượt, và cộng bậc của mỗi liên kết cho cả hai đầu của nó. @fig:gph-add-hydrogens làm việc này cho acetone.

::: figure fig:gph-add-hydrogens {fig=f5-11-add-the-hydrogens width=1}
Acetone trong ba bước: đếm số liên kết của mỗi nguyên tử, liên kết đôi tính là 2; thêm cho đủ số thường gặp; cộng tất cả thành công thức.
:::

::: algorithm alg:gph-fill (Hydrogen cho mỗi nguyên tử)
1. Cho mỗi nguyên tử một bộ đếm đang chỉ 0.
2. Với mỗi liên kết, cộng bậc của nó vào bộ đếm của cả hai nguyên tử.
3. Với mỗi nguyên tử, lấy số thường gặp nhỏ nhất mà không nhỏ hơn bộ đếm của nó.
4. Hiệu của hai số ấy là số hydrogen của nguyên tử.
5. Nếu không số thường gặp nào đủ lớn, dừng lại với một thông báo.
:::

Nguyên tử 2 của acetone có một liên kết đơn với nguyên tử 1, một liên kết đơn nữa với nguyên tử 3 và một liên kết đôi với oxygen. Bộ đếm của nó chỉ $1 + 1 + 2 = 4$, vậy không thiếu hydrogen nào. Nguyên tử 1 và nguyên tử 3 mỗi cái có một liên kết, nên mỗi cái được ba hydrogen. Oxygen có 2 và không được thêm gì. Công thức là $\ce{C3H6O}$.

## Những chữ cái nhỏ {#sec:gph-small-letters}

Trong một vòng phẳng như vòng benzene, không liên kết nào là đơn và không liên kết nào là đôi, nên dòng có chữ nhỏ và không có dấu (@sec:smi-small). Chương trình làm gì với chúng? Nếu nó coi liên kết giữa hai chữ nhỏ là liên kết đơn, thì một carbon của benzene có hai liên kết và có vẻ như thiếu hai hydrogen. Thật ra nó chỉ có một.

::: figure fig:gph-small-letters {fig=f5-11-flat-lines-small-letters width=1}
Sáu chữ lớn và sáu chữ nhỏ. Một carbon viết nhỏ dành một trong bốn liên kết của nó cho cả vòng, nên thiếu ít đi một hydrogen.
:::

Phần còn thiếu đã đi vào vòng. Mỗi carbon của benzene góp một electron vào đám mây chung của cả sáu. Vì vậy ta tính thêm một liên kết cho mỗi carbon viết nhỏ. Làm thế thì `c1ccccc1` cho $\ce{C6H6}$, còn `C1CCCCC1` cho $\ce{C6H12}$.

Với nitơ, oxygen và lưu huỳnh thì phải cẩn thận. Nitơ của pyridine, `c1ccncc1`, có hai liên kết và góp một electron vào đám mây, như carbon. Vậy là ba, và nó không mang hydrogen nào. Trong caffeine, một nitơ viết nhỏ có thể có ba láng giềng, và khi ấy ba liên kết của nó đã dùng hết. Oxygen trong một vòng phẳng có hai láng giềng và không cần thêm gì. Vì thế chương trình chỉ tính thêm một liên kết ở nơi nào còn chỗ cho nó.

::: example ex:gph-caffeine (Tính caffeine bằng tay)
Dòng `Cn1cnc2c1c(=O)n(C)c(=O)n2C` có 14 chữ cái, vậy có 14 nguyên tử không kể hydrogen. Mười ba liên kết đến từ các chữ cái sau chữ cái đầu, và hai liên kết từ các cặp chữ số. Tổng cộng là 15.

| Nguyên tử | Số liên kết đếm được | Hydrogen ở mỗi nguyên tử |
| ------------------ | -- | -- |
| C 1, C 10, C 14 | 1 | 3 |
| C 3 | 2, thêm 1 cho vòng | 1 |
| C 5, C 6 | 3, thêm 1 cho vòng | 0 |
| C 7, C 11 | 4, kể cả liên kết đôi với O | 0 |
| N 2, N 9, N 13 | 3 | 0 |
| N 4 | 2, thêm 1 cho vòng | 0 |
| O 8, O 12 | 2 | 0 |

Có $3 \times 3 + 1 = 10$ hydrogen. Các nguyên tử trong dòng là 8 C, 4 N và 2 O. Vậy công thức là $\ce{C8H10N4O2}$, đúng như trên nhãn lọ.
:::

## Điền và đếm bằng Go {#sec:gph-fill-in-go}

Bảng các số thường gặp là một map, với một slice cho mỗi nguyên tố. Hàm `missing` trả lời cho một nguyên tử.

```go file=examples/F5/graph/hydrogens.go region=usual
// usual has the numbers of bonds that an atom without a charge has in most molecules.
var usual = map[string][]int{
    "C": {4}, "N": {3}, "O": {2}, "S": {2, 4, 6}, "P": {3, 5},
    "F": {1}, "Cl": {1}, "Br": {1}, "I": {1},
}

// missing gives how many hydrogens an atom takes that has so many bonds already.
func missing(atom Atom, bonds int) (int, error) {
    for _, n := range usual[atom.Name] {
        if atom.Flat && n > bonds {
            return n - bonds - 1, nil // one more for its part in the flat ring
        }
        if n >= bonds {
            return n - bonds, nil
        }
    }
    return 0, fmt.Errorf(tooMany, atom.Place, atom.Name, bonds, atom.Name)
}
```

Dòng có `Flat` dành cho các chữ nhỏ. Nếu còn chỗ (`n > bonds`), số hydrogen còn thiếu bớt đi một.

Bây giờ hãy theo năm bước của @alg:gph-fill trong hàm `fill`. Nó nhận phân tử qua một con trỏ, vì nó ghi các hydrogen vào chính phân tử ấy.

```go file=examples/F5/graph/hydrogens.go region=fill
// fill gives each atom its hydrogens. It works on the molecule itself.
func fill(m *Molecule) error {
    if err := twice(m); err != nil {
        return err
    }
    bonds := make([]int, len(m.Atoms))
    for _, bond := range m.Bonds {
        bonds[bond.A] = bonds[bond.A] + bond.Order
        bonds[bond.B] = bonds[bond.B] + bond.Order
    }
    for i, atom := range m.Atoms {
        n, err := missing(atom, bonds[i])
        if err != nil {
            return err
        }
        m.Atoms[i].Hydrogens = n
    }
    return nil
}
```

Trước khi bắt đầu, nó gọi `twice`. Hàm này tìm xem có nguyên tử nào nối với chính mình không, và có hai nguyên tử nào nối với nhau hai lần không. Các chữ số làm cho chuyện đó có thể xảy ra: `C1C1` sẽ nối hai nguyên tử đã nối rồi thêm một lần nữa.

Công thức là một phép đếm tên, như ở Chương 1. Carbon đứng đầu, rồi đến hydrogen, rồi các nguyên tố khác theo thứ tự chữ cái (@def:sym-hill).

```go file=examples/F5/graph/hydrogens.go region=formula
// Formula writes the formula: carbon, hydrogen, and the others by the alphabet.
func Formula(m Molecule) string {
    count := map[string]int{}
    for _, atom := range m.Atoms {
        count[atom.Name]++
        count["H"] = count["H"] + atom.Hydrogens
    }
    text := ""
    for _, name := range []string{"C", "H", "Br", "Cl", "F", "I", "N", "O", "P", "S"} {
        if count[name] > 0 {
            text = text + name
        }
        if count[name] > 1 {
            text = text + strconv.Itoa(count[name])
        }
    }
    return text
}
```

`strconv.Itoa` đổi một số nguyên thành chữ. Chương trình bỏ số 1 đi, như bạn vẫn làm.

Hãy để ý chuyện vừa xảy ra ở đây. Ở Chương 1, một công thức đi vào và một danh sách nguyên tử đi ra. Bây giờ một danh sách nguyên tử đi vào và một công thức đi ra. Nếu bạn đưa công thức này cho bộ phân tích cú pháp của Chương 1, bạn được khối lượng mol. Bạn sẽ làm việc ấy trong @lab:gph-fifty-lines.

**Làm hỏng nó.** Hãy quên bậc liên kết đi, và với mỗi liên kết chỉ cộng 1 chứ không cộng `bond.Order`. Với ethanol thì không có gì thay đổi. Với acetone, chương trình giờ tìm ra $\ce{C3H8O}$, mà đó là công thức của propan-2-ol. Một công thức có thật, của một phân tử khác, là loại câu trả lời sai tệ nhất, vì không ai nhìn lại nó lần thứ hai.

## Quy tắc này dừng ở đâu {#sec:gph-rule-ends}

Bảng ấy có các con số cho nguyên tử *không mang điện tích*, và cho *phần lớn* các phân tử. Trong nhóm ammonium $\ce{-NH3+}$ của một amino acid ở trong nước, nitơ có bốn liên kết. Khi đó SMILES dùng ngoặc vuông, và trong ngoặc các hydrogen được viết ra: `[NH3+]CC(=O)[O-]`. Chương trình đọc nhỏ của ta từ chối dòng này ngay ở kí tự đầu. Như thế tốt hơn là đoán.

Nó cũng từ chối một nguyên tử có quá nhiều liên kết. Với `CC(C)(C)(C)C`, thông báo là:

```text
position 2: this C has 5 bonds, more than C has in most molecules
```

Nó nói: ở vị trí 2, chữ C này có 5 liên kết, nhiều hơn số mà C có trong phần lớn các phân tử. Nhưng nó không thấy được khi bạn quên một chữ cái. Bỏ sót một chữ `C` trong một mạch dài thì nguyên tử nào cũng vẫn nhận đủ hydrogen, và công thức trông sạch sẽ. Chỉ có điều đó là công thức của một phân tử khác. Đưa cho quy tắc cái gì, nó điền đầy cái ấy.

::: figure fig:gph-check-hydrogens {fig=f5-11-check-hydrogens width=0.95}
Dùng cho phần tự kiểm tra: paracetamol vẽ bằng điểm và vạch, với một con số ở mỗi nguyên tử. Các hydrogen được bỏ đi, và vòng tròn chỉ vòng phẳng.
:::

::: check chk:the-hydrogens-that-nobody-wrote
1. Các nguyên tử 1, 4, 5 và 6 trong @fig:gph-check-hydrogens có bao nhiêu hydrogen? Công thức của paracetamol là gì?
2. Chương trình tìm ra gì với dòng `N`, với dòng `S` và với dòng `Cl`?
3. Vì sao nitơ trong `c1ccncc1` không được hydrogen nào, còn nitơ trong `C1CCNCC1` được một?
4. Một người gõ `CC(C)(C)(C)C` và nhận được một thông báo. Một người khác gõ `CCCO` trong khi muốn có butan-1-ol. Ai gặp rắc rối lớn hơn?
:::
