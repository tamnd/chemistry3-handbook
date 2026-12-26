---
title: Liên kết trừ nguyên tử
source: content/F5-programming-and-data-for-chemists/11-graphs/04-bonds-minus-atoms.md
source_hash: 9fd1d2fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn naphthalene. Bạn thấy hai vòng, và thấy ngay lập tức. Bạn không nói được mình đã làm thế nào. Bây giờ nhắm mắt lại, và nhờ ai đó đọc cho bạn nghe cái bảng: "Nguyên tử 1 nối với 2 và với 10. Nguyên tử 2 nối với 1 và với 3." Sau ba hàng, bạn đã lạc đường. Chương trình ở đúng vào chỗ ấy. Nó phải tìm ra các vòng mà không nhìn thấy chúng.

## Đi khắp các nguyên tử {#sec:gph-walk}

Hãy hình dung phân tử là một ngôi nhà. Các nguyên tử là phòng, các liên kết là cửa. Bạn đứng trong một căn phòng tối, tay cầm một viên phấn, và muốn đi qua hết các phòng. Vào phòng mới nào, bạn đánh dấu lên sàn. Rồi bạn thử từng cửa, hết cửa này đến cửa kia. Nếu phía sau cửa đã có dấu, bạn không vào. Khi đã thử hết các cửa, bạn quay lại qua cái cửa mà mình đã bước vào.

::: algorithm alg:gph-walk (Đi khắp các nguyên tử)
1. Đánh dấu nguyên tử này.
2. Lấy lần lượt từng láng giềng của nó từ bảng.
3. Nếu một láng giềng chưa có dấu, đi sang đó và bắt đầu lại từ quy tắc 1. Khi quay về, đi tiếp với láng giềng kế sau.
4. Khi không còn láng giềng nào, quay lại nguyên tử mà bạn đã từ đó đến.
:::

@fig:gph-walk vẽ đường đi qua naphthalene. Những liên kết bạn đã đi qua có màu xanh. Có bao nhiêu? Nguyên tử nào cũng có dấu, và mỗi nguyên tử được bước vào lần đầu qua đúng một liên kết. Chỉ nguyên tử thứ nhất là không, vì bạn bắt đầu ngay ở đó. Vậy có mười nguyên tử và chín liên kết xanh.

::: figure fig:gph-walk {fig=f5-11-walk-over-all-atoms width=1}
Một đường đi qua naphthalene, bắt đầu từ nguyên tử 1. Chín liên kết xanh đã dẫn đến một nguyên tử mới. Hai liên kết cam, vẽ nét đứt, chỉ dẫn đến một nguyên tử đã có dấu.
:::

Naphthalene có mười một liên kết. Hai liên kết không dùng đến. Chúng có gì đặc biệt? Hãy lấy liên kết cam thứ nhất. Hai đầu của nó đều nằm trong phần màu xanh, nên bạn đã đi được từ đầu này sang đầu kia theo các liên kết xanh. Liên kết cam cho bạn đường *thứ hai*. Hai đường khác nhau giữa cùng hai nguyên tử làm thành một vòng.

Vậy mỗi liên kết còn thừa khép lại một vòng. Số liên kết trừ số liên kết xanh là $11 - 9 = 2$, và số liên kết xanh lúc nào cũng ít hơn số nguyên tử đúng một.

## Một hàm tự gọi chính mình {#sec:gph-recursion}

Quy tắc 3 thật lạ. Nó bảo: đi sang láng giềng rồi bắt đầu từ quy tắc 1. Các quy tắc dùng lại chính chúng. Một hàm cũng làm được như thế, và người ta gọi đó là *đệ quy*: bên trong `walk` có một lời gọi `walk`. Lời gọi chưa xong phải chờ đến khi lời gọi mới kết thúc, như một tờ giấy nằm trong chồng, và Go giữ cái chồng ấy giúp bạn.

```go file=examples/F5/graph/rings.go region=walk
// walk marks this atom, and then goes to each neighbour that has no mark yet.
func walk(near [][]int, atom int, seen []bool) {
    seen[atom] = true
    for _, next := range near[atom] {
        if !seen[next] {
            walk(near, next, seen)
        }
    }
}
```

`seen` có một ô cho mỗi nguyên tử, và `true` là dấu phấn. Hãy theo nó với ethanol. `walk` ở nguyên tử 1 đánh dấu nguyên tử ấy và thấy nguyên tử 2 chưa có dấu. Thế là `walk` bắt đầu ở nguyên tử 2, đánh dấu, và bỏ qua nguyên tử 1 vì nó đã có dấu. Nó sang nguyên tử 3, đánh dấu và không thấy gì mới. Rồi ba lời gọi kết thúc, lời gọi sau cùng xong trước.

Lần nào nó cũng đi đến hồi kết chứ? Có. Mỗi lời gọi đánh dấu một nguyên tử chưa có dấu, mà nguyên tử thì chỉ có chừng ấy. Nếu bạn bỏ dòng `seen[atom] = true`, chương trình đi từ nguyên tử 1 sang nguyên tử 2 rồi về nguyên tử 1, cứ thế mãi, cho đến khi bộ nhớ dành cho cái chồng bị đầy và Go bắt nó dừng.

Hàm thứ hai đếm số mảnh:

```go file=examples/F5/graph/rings.go region=pieces
// Pieces counts how often a walk must start until each atom has a mark.
func Pieces(m Molecule) int {
    near := Neighbours(m)
    seen := make([]bool, len(m.Atoms))
    pieces := 0
    for atom := range m.Atoms {
        if !seen[atom] {
            pieces++
            walk(near, atom, seen)
        }
    }
    return pieces
}
```

`Pieces` bắt đầu một đường đi, tìm một nguyên tử chưa có dấu, và lại bắt đầu từ đó. Nó đếm xem mình đã phải bắt đầu mấy lần. Với một phân tử thì một lần. Với một dòng có dấu chấm thì nhiều hơn.

## Lấy bớt liên kết đi {#sec:gph-take-away}

Đường đi bắt đầu ở nguyên tử 1 và lấy các láng giềng theo một thứ tự nào đó. Theo thứ tự khác, những liên kết khác sẽ thừa ra. Số liên kết thừa có còn như cũ không? Để chắc chắn, ta cần một lập luận không phụ thuộc vào đường đi. Đây là lập luận lấy từ câu hỏi ở đầu chương: lấy bớt liên kết đi.

::: figure fig:gph-take-away {fig=f5-11-take-bonds-away width=1 interactive=take-bonds-away}
Naphthalene, và những gì còn lại khi đã bỏ hai liên kết. Không có gì rời ra, và bây giờ liên kết nào cũng cần. Trên trang web, bạn tự chọn liên kết.
:::

Ta cần một cái tên cho con số này. **Số vòng** của một phân tử là số liên kết mà bạn lấy đi được, từng liên kết một, không làm sinh ra mảnh mới, cho đến khi không còn vòng nào.

::: theorem thm:gph-ring-count (Liên kết trừ nguyên tử) {lean="none: được chứng minh trong bài bằng cách lấy bớt liên kết"}
Một phân tử có $V$ nguyên tử, $E$ liên kết giữa chúng, và gồm $P$ mảnh. Khi đó số vòng của nó là
$$ R = E - V + P, $$ {#eq:gph-ring-count}
dù bạn lấy đi những liên kết nào, và theo thứ tự nào.
:::

::: proof
1. *Một liên kết trong vòng thì bỏ được.* Hãy lấy đi một liên kết của một vòng. Hai nguyên tử của nó vẫn giữ được nhau theo phía bên kia của vòng. Vậy không có mảnh mới. Bớt một liên kết, còn số nguyên tử giữ nguyên.
2. *Làm thế cho đến khi không còn vòng nào.* Gọi số liên kết đã lấy đi là $R$. Bây giờ còn $E - R$ liên kết, và vẫn có $P$ mảnh.
3. *Lúc này liên kết nào cũng cần.* Lấy một liên kết bất kì trong số còn lại, giữa hai nguyên tử $a$ và $b$. Nếu không có nó mà $a$ và $b$ vẫn nối được với nhau, thì có một đường thứ hai từ $a$ đến $b$, và đường ấy cùng với liên kết làm thành một vòng. Nhưng không còn vòng nào. Vậy mảnh ấy rời thành đúng hai: phần nối với $a$ và phần nối với $b$.
4. *Lấy đi tất cả.* Lúc đầu có $P$ mảnh, và mỗi liên kết bỏ đi thêm đúng một mảnh. Lúc cuối không nguyên tử nào còn nối với ai, tức là có $V$ mảnh. Vậy đã có $V - P$ liên kết còn lại ở bước 2.
5. *Ghép bước 2 với bước 4.* $E - R = V - P$, do đó $R = E - V + P$.

Không bước nào hỏi bạn đã mở vòng nào trước. Vế phải chỉ có những con số của phân tử lúc ban đầu.
:::

Hãy thử với câu hỏi ở đầu chương. Naphthalene có $11 - 10 + 1 = 2$. Bạn xoá được hai liên kết và không xoá được liên kết thứ ba, dù đi theo thứ tự nào. Hai chữ $V$ và $E$ đến từ toán học: trong tiếng Anh, đỉnh của đồ thị là "vertex", còn cạnh là "edge".

::: figure fig:gph-subtraction {fig=f5-11-one-subtraction width=0.95}
Số nguyên tử không kể hydrogen, số liên kết và số vòng của chín phân tử. Phân tử nào cũng là một mảnh, nên cột cuối là số liên kết trừ số nguyên tử, cộng 1.
:::

::: example ex:gph-rings (Tìm số vòng từ một dòng, không cần hình vẽ)
*Cholesterol.* Dòng có 28 chữ cái, vậy $V = 28$. Mỗi chữ cái sau chữ cái đầu cho một liên kết, được 27. Các chữ số làm thành bốn cặp, và mỗi cặp cho thêm một. Vậy $E = 31$ và $R = 31 - 28 + 1 = 4$. Đó là hai con số ở trang đầu.

*Menthol.* 11 chữ cái, 10 liên kết từ các chữ cái và một từ cặp số 1: $R = 11 - 11 + 1 = 1$.

*Vitamin C*, `C(C(C1C(=C(C(=O)O1)O)O)O)O`. Có 12 chữ cái và một cặp chữ số: 12 nguyên tử, 12 liên kết, một vòng.

*Đường ăn*, `OCC1OC(CO)(OC2OC(CO)C(O)C(O)C2O)C(O)C1O`. Có 23 chữ cái và hai cặp chữ số: 23 nguyên tử, 24 liên kết, hai vòng.
:::

Có lẽ bạn đã nhận ra: trong một dòng SMILES, số vòng là số cặp chữ số. Người viết dòng đã mở mỗi vòng một lần, như bạn làm với cục tẩy. Vậy còn trừ làm gì nữa? Vì phần lớn các phân tử không đến dưới dạng một dòng. Nhiều tệp chỉ có danh sách liên kết, không có chữ số nào. Phép trừ thì dùng được cho mọi danh sách.

Trong Go, phép trừ là một dòng. Hàm thứ hai đặt câu hỏi ấy cho từng liên kết một.

```go file=examples/F5/graph/rings.go region=rings
// Rings counts the bonds that are left over when each piece is held together.
func Rings(m Molecule) int {
    return len(m.Bonds) - len(m.Atoms) + Pieces(m)
}

// InRing says for each bond whether it is in a ring: without it no new piece appears.
func InRing(m Molecule) []bool {
    in := make([]bool, len(m.Bonds))
    for i := range m.Bonds {
        less := Molecule{Atoms: m.Atoms}
        less.Bonds = append(less.Bonds, m.Bonds[:i]...)
        less.Bonds = append(less.Bonds, m.Bonds[i+1:]...)
        in[i] = Pieces(less) == Pieces(m)
    }
    return in
}
```

## Hai mảnh {#sec:gph-two-pieces}

Chữ $P$ để làm gì, nếu nó luôn bằng 1? Nó không phải lúc nào cũng bằng 1. Sodium benzoate là một muối giữ cho nước ngọt lâu hỏng. Đồ thị của nó có một ion sodium không nối với gì cả, và một ion benzoate. Có 10 nguyên tử và 9 liên kết.

::: figure fig:gph-two-pieces {fig=f5-11-two-pieces width=0.85}
Sodium benzoate vẽ thành đồ thị. Mười nguyên tử và chín liên kết, nhưng vẫn có một vòng, vì đồ thị có hai mảnh.
:::

Hãy quên các mảnh đi và lúc nào cũng cộng 1. Khi ấy bạn được $9 - 10 + 1 = 0$, không có vòng nào. Con số trông ổn, và không có gì báo cho bạn. Với $P = 2$ thì $9 - 10 + 2 = 1$, đúng cái vòng mà bạn nhìn thấy. Vì vậy chương trình đếm các mảnh bằng cách đi, chứ không coi chuyện một mảnh là đương nhiên.

## Những liên kết nào nằm trong vòng? {#sec:gph-which-bonds}

Cholesterol có bốn vòng, nhưng chúng ở đâu? Số 4 không nói điều đó. Nhà hoá học muốn biết cho từng liên kết, vì một mạch xoay được quanh liên kết đơn còn một vòng thì không (@sec:ske-rings).

Câu trả lời nằm sẵn trong chứng minh. Nếu bỏ một liên kết mà không sinh ra mảnh mới, liên kết ấy nằm trong vòng. Nếu phân tử rời ra, đó là liên kết của mạch. Hàm `InRing` làm đúng như vậy. Nó làm một phân tử thứ hai không có liên kết ấy, đếm số mảnh của cả hai, rồi so.

::: figure fig:gph-ring-or-chain {fig=f5-11-ring-or-chain-bond width=1}
Bỏ đi một liên kết của menthol, lần đầu là một liên kết trong vòng, lần sau là một liên kết trong mạch. Hãy đếm số mảnh.
:::

```text
go run ./F5/cmd/11-rings
```

```text
ethanol      C2H6O       3 atoms  2 bonds 0 rings  0 bonds in rings
benzene      C6H6        6 atoms  6 bonds 1 rings  6 bonds in rings
menthol      C10H20O    11 atoms 11 bonds 1 rings  6 bonds in rings
vitamin C    C6H8O6     12 atoms 12 bonds 1 rings  5 bonds in rings
naphthalene  C10H8      10 atoms 11 bonds 2 rings 11 bonds in rings
caffeine     C8H10N4O2  14 atoms 15 bonds 2 rings 10 bonds in rings
sucrose      C12H22O11  23 atoms 24 bonds 2 rings 11 bonds in rings
adamantane   C10H16     10 atoms 12 bonds 3 rings 12 bonds in rings
cholesterol  C27H46O    28 atoms 31 bonds 4 rings 20 bonds in rings
```

Trong kết quả, `atoms` là số nguyên tử, `bonds` là số liên kết, `rings` là số vòng, và cột cuối là số liên kết nằm trong vòng. Với cholesterol, 20 trong 31 liên kết nằm trong vòng. Với naphthalene và adamantane thì là tất cả.

**Làm hỏng nó.** Có người nghĩ ra một quy tắc ngắn hơn cho các liên kết trong vòng: "một liên kết nằm trong vòng khi cả hai nguyên tử của nó đều là nguyên tử của vòng". Với menthol, naphthalene và cholesterol, quy tắc này cho câu trả lời y như cũ. Hai vòng nối với nhau bằng một liên kết đơn thì làm lộ chỗ sai, như trong biphenyl, `c1ccccc1c1ccccc1`. Cả hai đầu của liên kết ở giữa đều là nguyên tử của vòng, vậy mà liên kết ấy không nằm trong vòng nào. Cắt nó đi, bạn cầm trên tay hai mảnh.

## Mắt thấy bao nhiêu vòng? {#sec:gph-eye}

Phép trừ nói naphthalene có 2 vòng. Một em nhỏ nhìn hình vẽ có thể nói 3, vì đường viền ngoài cũng là một vòng, vòng mười. Em ấy có sai không?

::: figure fig:gph-three-rings {fig=f5-11-three-rings-in-the-eye width=1}
Ba đường khép kín trong naphthalene. Đường lớn ghép từ hai đường nhỏ, bỏ đi cạnh chung.
:::

Không. Có ba đường khép kín đi theo các liên kết. Nhưng đường thứ ba ghép từ hai đường đầu: đặt chúng cạnh nhau, bỏ cạnh chung đi, và bạn có đường viền ngoài. Số vòng cho biết bạn cần bao nhiêu vòng để ghép ra mọi vòng khác. Đó là số liên kết phải cắt, chứ không phải số hình tròn trĩnh mà bạn tìm thấy được.

Với một phân tử trong không gian, mắt còn gặp khó hơn. Trong @fig:gph-cage, mười nguyên tử carbon làm thành một cái lồng. Đó là adamantane, và mỗi mặt trong bốn mặt của nó là một vòng sáu.

::: figure fig:gph-cage {fig=f5-11-cage-counts-three width=0.95}
Adamantane không vẽ hydrogen. Mắt tìm thấy bốn vòng sáu. Phép trừ nói $12 - 10 + 1 = 3$.
:::

Vậy là ba, dù bạn chỉ tay vào được bốn. Cắt một liên kết ở mỗi vòng trong ba vòng thì vòng thứ tư cũng hở. Nó không có liên kết nào của riêng mình, vì liên kết nào của nó cũng thuộc về một vòng khác nữa. Trong tên của một cái lồng như thế, các nhà hoá học viết *tricyclo*, nghĩa là ba vòng, và họ muốn nói đến con số này.

Với cholesterol, mắt và phép trừ đồng ý với nhau. Bốn vòng của nó nằm cạnh nhau, và không có vòng nào khép lại ở phía bạn không nhìn tới. @fig:gph-turn cho thấy chúng trong không gian, và ở đó chúng không hề phẳng.

::: figure fig:gph-turn {fig=f5-11-turn-cholesterol width=1 interactive=turn-cholesterol}
Các vòng của cholesterol nhìn nghiêng, dọc theo mặt phẳng của vòng. Các liên kết trong vòng có màu xanh. Trên trang web, bạn xoay được phân tử. Nhìn từ phía nào, phép trừ cũng cho 4.
:::

::: misconception mis:gph-program-sees (Chương trình có nhìn thấy vòng không?)
*Ý nghĩ:* chương trình nhìn hình vẽ trên màn hình và thấy trong đó có một vòng, như tôi.

*Sự thật:* hình vẽ được làm ra sau cùng. Trước hết có hai danh sách, và số vòng lấy từ đó (@thm:gph-ring-count). Bạn thử được ý nghĩ này bằng phép trừ ở @sec:gph-take-away. Hãy kéo một nguyên tử của vòng sang tận đầu kia màn hình, đến mức không ai còn gọi đó là vòng. Chương trình vẫn nói 1. Hoặc vẽ một mạch có hai đầu nằm chồng lên nhau mà không có liên kết nào giữa chúng. Trông thì khép kín, còn chương trình nói 0. Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu người học nghĩ như vậy, và không tìm thấy.
:::

::: figure fig:gph-program-sees {fig=f5-11-error-program-sees-shape width=1}
Một vòng trông như hở và một mạch trông như kín. Cả hai lần chương trình đều đúng, vì nó đọc các danh sách.
:::

::: figure fig:gph-check-rings {fig=f5-11-check-rings width=0.95}
Dùng cho phần tự kiểm tra: ba đồ thị không có chữ cái. Hãy đếm điểm và đếm vạch trước khi đi tìm vòng.
:::

::: check chk:bonds-minus-atoms
1. Ba đồ thị trong @fig:gph-check-rings có bao nhiêu vòng? Hai đồ thị được vẽ với các vạch cắt nhau.
2. Một phân tử có 17 nguyên tử không kể hydrogen và 19 liên kết, gồm một mảnh. Có bao nhiêu vòng?
3. Một chương trình nói $R = -1$. Đã hỏng ở đâu?
4. Trong một phân tử có 23 nguyên tử và hai vòng, đường đi dùng bao nhiêu liên kết? Bao nhiêu liên kết thừa ra?
:::
