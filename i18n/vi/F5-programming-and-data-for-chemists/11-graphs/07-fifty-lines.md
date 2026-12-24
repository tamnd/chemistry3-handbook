---
title: Năm mươi dòng và hai lỗi
source: content/F5-programming-and-data-for-chemists/11-graphs/07-fifty-lines.md
source_hash: 97b9bfcc
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm mươi chất lấy từ bếp, phòng tắm và tủ thuốc đứng trong một tệp. Mỗi chất có một tên, một công thức và một dòng SMILES. Có người đã làm sai hai chỗ trong các dòng. Bạn sẽ tìm ra chúng bằng một cách không cần hình vẽ: hỏi hai nguồn cùng một câu, rồi xem chúng nói khác nhau ở đâu.

## Hai nhân chứng cho một phân tử {#sec:gph-fifty}

:::: lab lab:gph-fifty-lines (Năm mươi dòng và hai lỗi) {kind=data data="examples/F5/data/11-fifty-lines.txt, made for this book"}

**Câu hỏi.** Lỗi nằm ở hai dòng nào, và đó là loại lỗi gì?

**Bạn có gì.** Tệp `examples/F5/data/11-fifty-lines.txt` có 50 hàng. Tên, công thức và dòng lấy từ các bản ghi về chất của dự án này. Hai dòng đã được sửa bằng tay cho bài thực hành này. Mỗi hàng trông như sau:

```text
ethanol C2H6O CCO
```

**Chương trình làm gì.** Nó đọc dòng và tính công thức bằng các hàm của chương này. Rồi nó lấy khối lượng mol từ bộ phân tích cú pháp của Chương 1. Nó in công thức trong bản ghi, công thức của chính nó, số vòng, và khối lượng theo g/mol. Nó *không* nói hai công thức có khớp nhau hay không. Đó là việc của bạn.

```go file=examples/F5/cmd/11-fifty/main.go region=one
// one prints a row: the two formulas, the rings and the mass.
func one(name, record, line string) {
    m, err := graph.Read(line)
    if err != nil {
        fmt.Println(name+":", err)
        return
    }
    ours := graph.Formula(m)
    atoms, err := formula.Parse(ours)
    if err != nil {
        fmt.Println(name, "has a formula that cannot be read:", err)
        return
    }
    mass, err := formula.Mass(atoms)
    if err != nil {
        fmt.Println(name, "cannot be weighed:", err)
        return
    }
    row := "%-24s %-12s %-12s %d %8.3f\n"
    fmt.Printf(row, name, record, ours, graph.Rings(m), mass)
}
```

**Bắt tay vào làm.** Nếu có máy tính, hãy chạy `go run ./F5/cmd/11-fifty` từ thư mục `examples`. Nếu không, hãy dùng kết quả in ở đây.

```text
water                    H2O          H2O          0   18.015
carbon-dioxide           CO2          CO2          0   44.009
methane                  CH4          CH4          0   16.043
propane                  C3H8         C3H8         0   44.097
butane                   C4H10        C4H10        0   58.124
ethanol                  C2H6O        C2H6O        0   46.069
glycerol                 C3H8O3       C3H8O3       0   92.094
propane-1-2-diol         C3H8O2       C3H8O2       0   76.095
acetone                  C3H6O        C3H6O        0   58.080
acetic-acid              C2H4O2       C2H4O2       0   60.052
lactic-acid              C3H6O3       C3H6O3       0   90.078
malic-acid               C4H6O5       C4H6O5       0  134.087
citric-acid              C6H8O7       C6H8O7       0  192.123
ethanedioic-acid         C2H2O4       C2H2O4       0   90.034
benzoic-acid             C7H6O2       C7H6O2       1  122.123
salicylic-acid           C7H6O3       C7H6O3       1  138.122
stearic-acid             C18H36O2     C18H36O2     0  284.484
hexadecan-1-ol           C16H34O      C16H34O      0  242.447
tristearin               C57H110O6    C57H110O6    0  891.501
urea                     CH4N2O       CH4N2O       0   60.056
glycine                  C2H5NO2      C2H5NO2      0   75.067
cysteine                 C3H7NO2S     C3H7NO2S     0  121.154
edta                     C10H16N2O8   C10H16N2O8   0  292.244
nicotinic-acid           C6H5NO2      C6H5NO2      1  123.111
caffeine                 C8H10N4O2    C8H10N4O2    2  194.194
paracetamol              C8H9NO2      C8H9NO2      1  151.165
aspirin                  C9H8O4       C9H8O4       1  180.159
ibuprofen                C13H18O2     C12H16O2     1  192.258
diclofenac               C14H11Cl2NO2 C14H11Cl2NO2 2  296.147
vanillin                 C8H8O3       C8H8O3       1  152.149
maltol                   C6H6O3       C6H6O3       1  126.111
benzaldehyde             C7H6O        C7H6O        1  106.124
eugenol                  C10H12O2     C10H12O2     1  164.204
thymol                   C10H14O      C10H14O      1  150.221
menthol                  C10H20O      C10H20O      1  156.269
camphor                  C10H16O      C10H16O      2  152.237
limonene                 C10H16       C10H16       1  136.238
carvone: position 3: the ring number 1 waits here for a second 1, and none comes
eucalyptol               C10H18O      C10H18O      2  154.253
2-phenylethanol          C8H10O       C8H10O       1  122.167
methyl-salicylate        C8H8O3       C8H8O3       1  152.149
3-methylbutyl-ethanoate  C7H14O2      C7H14O2      0  130.187
ethyl-butanoate          C6H12O2      C6H12O2      0  116.160
ethyl-acetate            C4H8O2       C4H8O2       0   88.106
2-phenoxyethan-1-ol      C8H10O2      C8H10O2      1  138.166
methylparaben            C8H8O3       C8H8O3       1  152.149
bht                      C15H24O      C15H24O      1  220.356
avobenzone               C20H22O3     C20H22O3     2  310.393
octocrylene              C24H27NO2    C24H27NO2    2  361.485
tocopheryl-acetate       C31H52O3     C31H52O3     2  472.754
```

1. Đặt thước mà dò xuống danh sách và so hai công thức. Đánh dấu hàng có hai công thức khác nhau, và hàng không đọc được.
2. Với hàng không đọc được, hãy tìm dòng của nó trong tệp, viết ra giấy rồi dò bằng ngón tay. Chữ số nào không có bạn cặp? Bạn cặp ấy phải đứng ở đâu để ra được công thức trong bản ghi?
3. Với hàng có hai công thức, hãy viết hiệu của chúng theo từng loại nguyên tử. Thiếu mảnh nào?
4. Chọn năm hàng có vòng và đếm số vòng trong dòng, theo các cặp chữ số. Bạn có đồng ý với chương trình không?

| | Hàng | Sai ở đâu | Dòng đáng lẽ phải là |
| -- | ---------- | ---------------- | ---------------- |
| lỗi thứ nhất | | | |
| lỗi thứ hai | | | |

**Một lỗi vẫn có thể nấp ở đâu.** Bốn mươi tám hàng có hai công thức như nhau. Điều đó có chứng minh rằng 48 dòng ấy đúng không? Hãy viết ra câu trả lời của bạn, kèm một ví dụ, rồi mới đọc tiếp.

::::

**Bạn nên tìm thấy gì.** Dòng của carvone không đọc được. Một số `1` đứng ở vị trí 3 và chờ một bạn cặp không bao giờ đến. Dòng của ibuprofen cho $\ce{C12H16O2}$, còn bản ghi nói $\ce{C13H18O2}$. Hiệu là $\ce{CH2}$: thiếu một chữ `C`, và các hydrogen lặng lẽ mất theo. @exr:gph-two-faults yêu cầu bạn sửa.

Hai lỗi được tìm ra bằng hai cách khác nhau. Lỗi thứ nhất phạm một quy tắc của ngôn ngữ, và chương trình đọc tự tìm ra. Lỗi thứ hai không phạm quy tắc nào. Dòng ấy là một dòng viết đúng, và nó thuộc về một phân tử có thật. Chỉ nhân chứng thứ hai, là công thức trong bản ghi, mới làm lộ nó.

**Còn 48 dòng kia?** Chúng chưa được chứng minh. Thymol trong cỏ xạ hương có công thức $\ce{C10H14O}$, và dòng của nó là `Cc1ccc(C(C)C)c(O)c1`. Nếu ai đó gắn oxygen bên cạnh nhóm methyl chứ không phải bên cạnh nhánh ba carbon, thì công thức như cũ, số vòng như cũ, và khối lượng cũng như cũ. Chất ấy là carvacrol [@wikipediathymol2026]. So công thức thì tìm được một số đếm sai. Nó không bao giờ tìm được một láng giềng sai. Muốn thế, bạn cần nhân chứng thứ ba, chẳng hạn một dòng thứ hai lấy từ nguồn khác và các con số của @alg:gph-refine.
