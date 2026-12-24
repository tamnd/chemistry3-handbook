---
title: Những viên gạch
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/01-building-stones.md
source_hash: 590ad626
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngôn ngữ có hàng vạn từ mà chỉ có chừng 26 chữ cái. Nhờ vậy bạn tra được cả một từ mà bạn chưa từng gặp. Các hạt trong một chai nước cũng viết được theo cách ấy. Với 15 từ của chúng ta, năm chữ cái là đủ.

## Mười lăm cái tên {#sec:eqc-fifteen-names}

Hãy nhìn lại các tên trong @fig:eqc-opening. Vài tên là người quen cũ: $\ce{H+}$, $\ce{OH-}$, $\ce{Ca^{2+}}$, $\ce{NH4+}$. Rồi có một gia đình quanh carbon dioxide gồm $\ce{CO2}$, $\ce{HCO3-}$ và $\ce{CO3^{2-}}$, và một gia đình bốn thành viên quanh phosphate. Trong một gia đình, các thành viên chỉ khác nhau ở số $\ce{H+}$ mà chúng mang.

Còn ba tên có thể là mới. $\ce{CaHCO3+}$, $\ce{CaCO3}$ và $\ce{CaHPO4}$ là những *cặp*. Một ion calcium và một ion âm gặp nhau trong nước rồi đi cùng nhau một lúc. $\ce{CaCO3}$ trong danh sách này không phải là phấn. Đó là một cặp duy nhất, đã tan trong nước, xung quanh toàn là phân tử nước.

Mỗi tên trong một danh sách như vậy là một *dạng*, tức là một loại hạt. Ngoài thiên nhiên danh sách dài hơn nhiều. Nước giếng thật còn có magnesium, sodium, chloride, sulfate và cả trăm thứ khác. Chúng tôi chỉ lấy những gì câu hỏi này cần, và ở @sec:eqc-missing ta sẽ hỏi: nếu quên mất thứ gì thì sao?

## Những từ ghép từ năm chữ cái {#sec:eqc-words}

Hãy lấy $\ce{HCO3-}$. Bạn có thể coi nó là một $\ce{H+}$ với một $\ce{CO3^{2-}}$. Còn $\ce{CO2}$? Trong nước, nó là hai $\ce{H+}$ với một $\ce{CO3^{2-}}$, bớt đi một phân tử nước:

$$ \ce{2 H+ + CO3^{2-} <=> CO2 + H2O}. $$

Trong nước có nhiều nước đến nỗi chẳng ai phải đếm nó. Dù số carbonate ít ỏi kia làm gì, một lít vẫn có khoảng 55 mol nước. Vì vậy ta bỏ nước ra ngoài, và viết $\ce{CO2} = 2\,\ce{H+} + \ce{CO3^{2-}}$.

::: figure fig:eqc-letters {fig=f5-09-letters-and-words width=1}
Năm chữ cái và mười lăm từ. Dạng nào cũng được viết bằng đúng năm viên gạch ấy. Nước không được đếm.
:::

::: definition def:eqc-component (Cấu tử) {lean="none: chọn một cách viết, không có gì phải chứng minh"}
**Cấu tử** của một dung dịch là một trong vài dạng mà bạn chọn ra, sao cho mọi dạng của dung dịch đều viết được bằng chúng, và mỗi dạng chỉ có một cách viết. Trong chương này ta còn gọi cấu tử là *viên gạch*. Số lần viên gạch $j$ có mặt trong dạng $i$ là số $a_{ij}$. Số ấy có thể là số nguyên lớn hơn 0, bằng 0, hoặc nhỏ hơn 0.
:::

Từ này có một người anh em cùng tên. Trong khoa học về nóng chảy và sôi, người ta cũng đếm số cấu tử của một hệ, và hiểu đó là số chất ít nhất đủ để tạo ra mọi phần của hệ. Cùng một ý, nhưng dùng vào việc khác.

## Trừ một H⁺ {#sec:eqc-minus-one}

Khi $\ce{H+}$ là một chữ cái, bạn viết $\ce{OH-}$ thế nào? Nó đâu có $\ce{H+}$ nào thừa. Nhưng hãy nghĩ đến một phân tử nước đã mất một $\ce{H+}$: $\ce{H2O} - \ce{H+}$. Nước không được đếm, nên còn lại $-1$ của $\ce{H+}$.

::: figure fig:eqc-minus-one {fig=f5-09-minus-one-h width=0.95}
Ion OH⁻ là nước bị lấy đi một H⁺. Trong bảng, nó có số −1 ở cột H⁺.
:::

Trong một ngôn ngữ, một chữ cái có mặt trừ một lần thì thật lạ. Trong một cái bảng, đó chỉ là một con số. Và điện tích tự nó ra đúng: trừ một lần $+1$ là $-1$. Hàng nào của bảng cũng kiểm tra được như vậy. Bạn nhân số lần của mỗi viên gạch với điện tích của nó, cộng lại, và phải ra điện tích của dạng ấy. Với $\ce{HCO3-}$ là $1 \times (+1) + 1 \times (-2) = -1$.

::: example ex:eqc-rows (Ba hàng của bảng)
Hãy viết $\ce{H2PO4-}$, $\ce{CaHCO3+}$ và $\ce{NH4+}$ bằng các viên gạch $\ce{H+}$, $\ce{Ca^{2+}}$, $\ce{CO3^{2-}}$, $\ce{PO4^{3-}}$ và $\ce{NH3}$.

- $\ce{H2PO4-}$ có hai $\ce{H+}$ và một $\ce{PO4^{3-}}$. Điện tích là $2 - 3 = -1$. Đúng.
- $\ce{CaHCO3+}$ có một $\ce{Ca^{2+}}$, một $\ce{H+}$ và một $\ce{CO3^{2-}}$. Điện tích là $2 + 1 - 2 = +1$. Đúng.
- $\ce{NH4+}$ có một $\ce{NH3}$ và một $\ce{H+}$. Điện tích là $0 + 1 = +1$. Đúng.
:::

::: figure fig:eqc-table {fig=f5-09-table-of-the-bottle width=1}
Cả cái chai trong một bảng. Mỗi hàng là một dạng, mỗi cột là một viên gạch. Ô trống nghĩa là số không. Cột cuối là logarit của hằng số, ở 25 °C. Số liệu: các bảng của chương trình PHREEQC [@usgswateq4f2026; @parkhurst2013].
:::

## Mỗi từ một hằng số {#sec:eqc-constants}

Cột cuối của @fig:eqc-table là hoá học. Nó cho biết các viên gạch thích đến với nhau đến mức nào. Mỗi dạng có *một* phản ứng, và phản ứng ấy luôn đi theo một chiều: từ các viên gạch đến dạng đó. Với $\ce{HCO3-}$, định luật tác dụng khối lượng (@law:far-mass-action) nói

$$ K = \frac{[\ce{HCO3-}]}{[\ce{H+}]\,[\ce{CO3^{2-}}]} = 10^{\qty{10.329}{}}. $$

Trong những cuốn sách khác, bạn gặp hằng số của chiều ngược lại, $\ce{HCO3- <=> H+ + CO3^{2-}}$, với $\mathrm{p}K_\mathrm{a} = 10{,}329$. Đó vẫn là con số ấy. Còn hằng số của $\ce{CO2}$, dạng phải lấy hai $\ce{H+}$, thì tìm thế nào? Bạn đi hai bước và cộng các logarit.

::: example ex:eqc-two-steps (Từ hai hằng số thành một)
Một bảng ghi 10,329 cho $\ce{H+ + CO3^{2-} <=> HCO3-}$ và 6,352 cho $\ce{H+ + HCO3- <=> CO2 + H2O}$. Hằng số của $\ce{2 H+ + CO3^{2-} <=> CO2 + H2O}$ là bao nhiêu?

Khi các phản ứng nối tiếp nhau, các hằng số nhân với nhau, nên các logarit cộng lại: $10{,}329 + 6{,}352 = 16{,}681$. Đó chính là con số ở hàng của $\ce{CO2}$.
:::

Bây giờ hãy lấy logarit hai vế, cho một dạng bất kì. Tích thành tổng, và số mũ thành hệ số.

::: law law:eqc-mass-action (Lượng của một từ) {evidence=lab:eqc-phosphate-buffers lean="none: định luật thực nghiệm về tác dụng khối lượng, viết bằng logarit"}
Gọi $x_j$ là logarit của lượng viên gạch $j$, tính bằng mol/L. Khi ấy lượng $c_i$ của dạng $i$ là
$$ \lg c_i = \lg K_i + \sum_j a_{ij}\, x_j . $$ {#eq:eqc-mass-action}
Công thức đúng khi mọi thứ đã cân bằng, ở một nhiệt độ nhất định. Viết như thế này là đã lấy lượng thay cho hoạt độ, và điều đó ổn với nước ít muối (@sec:eqc-salt).
:::

Một viên gạch cũng là một dạng. Hàng của nó chỉ có một số 1, hằng số của nó là 1, và $\lg K = 0$.

::: example ex:eqc-one-amount (Có bao nhiêu HCO₃⁻?)
Có người cho bạn biết hai logarit của nước giếng: $x = -7{,}601$ cho $\ce{H+}$ và $-5{,}141$ cho $\ce{CO3^{2-}}$. Trong nước có bao nhiêu $\ce{HCO3-}$?

$\lg c = 10{,}329 - 7{,}601 - 5{,}141 = -2{,}413$, và $10^{-2{,}413} = 3{,}86 \times 10^{-3}$. Vậy là 3,86 mmol/L. Ta đã cộng ba con số và lấy một luỹ thừa của mười. Chương trình cũng chỉ làm có thế.
:::

Trong Go, một dạng có tên, hằng số, điện tích và các phần của nó:

```go file=examples/F5/bottle/bottle.go region=species
// Parts says how often each building stone stands in a species.
// A number below zero says that something was taken away.
type Parts map[string]int

// A Species is one kind of particle in the water.
type Species struct {
    Name   string
    LogK   float64 // for amounts in mol/L; a building stone has 0
    Charge int
    Parts  Parts
}
```

Còn bảng của cái chai là một slice gồm mười lăm dạng như vậy. Hãy so từng hàng với @fig:eqc-table:

```go file=examples/F5/bottle/lists.go region=well
// Well is the list for the water of the well: fifteen species from five stones.
// The constants are for 25 °C. They stand in the file wateq4f.dat of the program PHREEQC,
// and the one of H3PO4 in its file phreeqc.dat.
func Well() []Species {
    return []Species{
        {"H+", 0, 1, Parts{"H+": 1}},
        {"Ca+2", 0, 2, Parts{"Ca+2": 1}},
        {"CO3-2", 0, -2, Parts{"CO3-2": 1}},
        {"PO4-3", 0, -3, Parts{"PO4-3": 1}},
        {"NH3", 0, 0, Parts{"NH3": 1}},
        {"OH-", -14.000, -1, Parts{"H+": -1}},
        {"HCO3-", 10.329, -1, Parts{"H+": 1, "CO3-2": 1}},
        {"CO2", 16.681, 0, Parts{"H+": 2, "CO3-2": 1}},
        {"HPO4-2", 12.346, -2, Parts{"H+": 1, "PO4-3": 1}},
        {"H2PO4-", 19.553, -1, Parts{"H+": 2, "PO4-3": 1}},
        {"H3PO4", 21.721, 0, Parts{"H+": 3, "PO4-3": 1}},
        {"NH4+", 9.252, 1, Parts{"H+": 1, "NH3": 1}},
        {"CaHCO3+", 11.435, 1, Parts{"H+": 1, "Ca+2": 1, "CO3-2": 1}},
        {"CaCO3", 3.224, 0, Parts{"Ca+2": 1, "CO3-2": 1}},
        {"CaHPO4", 15.085, 0, Parts{"H+": 1, "Ca+2": 1, "PO4-3": 1}},
    }
}
```

Các tên viết theo kiểu quen dùng trong những chương trình về nước: trước là công thức, sau là điện tích. Toàn bộ chương trình nằm trong thư mục `examples/F5/bottle` của kho mã đi kèm cuốn sách này. Trước khi tính bất cứ thứ gì, chương trình kiểm tra từng hàng theo cách của @sec:eqc-minus-one. Nếu bạn lỡ tay cho $\ce{HPO4^{2-}}$ điện tích $-1$, chương trình dừng lại với câu này:

```text
row 9, HPO4-2: its charge is -1, and its parts together have -2
```

Câu ấy nói: ở hàng 9, HPO4-2 mang điện tích −1, trong khi các phần của nó cộng lại là −2.

## Gạch khác, nước vẫn thế {#sec:eqc-other-stones}

Ai bảo $\ce{CO3^{2-}}$ là viên gạch còn $\ce{HCO3-}$ là một từ? Chỉ có chúng ta thôi. Bạn có thể lấy $\ce{HCO3-}$ làm viên gạch. Khi ấy $\ce{CO3^{2-}}$ là một từ, tức là $\ce{HCO3-}$ cùng với $-1$ của $\ce{H+}$. Các hàng thay đổi, và các hằng số thay đổi theo. Nước thì không. Nước không biết chúng ta dùng những chữ cái nào.

::: figure fig:eqc-choose-stones {fig=f5-09-choose-the-stones interactive=choose-the-stones width=1}
Một chai nước có carbonate, viết bằng hai bộ gạch. Các hàng và các hằng số khác nhau, còn năm lượng ở bên dưới thì giống hệt. Trong bản web bạn chọn được bốn bộ gạch.
:::

Việc chọn có hai quy tắc. Bạn cần bao nhiêu tổng thì cần bấy nhiêu viên gạch. Và không viên gạch nào được là một từ ghép từ những viên kia, vì khi ấy có dạng viết được theo hai cách. Giữ hai quy tắc này rất dễ, nếu bạn lấy cho mỗi gia đình một viên gạch, cộng thêm $\ce{H+}$.

::: algorithm alg:eqc-table (Lập bảng của một cái chai)
1. Liệt kê mọi dạng mà bạn nghĩ phải có. Bỏ nước ra ngoài.
2. Chọn cho mỗi gia đình một viên gạch, và H⁺.
3. Với mỗi dạng, ghi mỗi viên gạch có mặt bao nhiêu lần. Viên gạch bị lấy đi thì đếm bằng số âm.
4. Kiểm tra điện tích của từng hàng.
5. Tra hằng số cho chiều đi từ các viên gạch đến dạng ấy. Nếu phải đi hai bước thì cộng các logarit.
:::

::: figure fig:eqc-check-stones {fig=f5-09-check-stones width=0.8}
Dùng cho phần tự kiểm tra: một bảng có hai hàng, một hàng còn trống.
:::

::: check chk:building-stones
1. Hãy điền hàng còn trống trong @fig:eqc-check-stones, và kiểm tra điện tích của nó.
2. Với một chai có $\ce{H+}$, $\ce{OH-}$, $\ce{NH3}$ và $\ce{NH4+}$, bộ nào dùng làm gạch được: ($\ce{H+}$, $\ce{NH4+}$), ($\ce{H+}$, $\ce{OH-}$), hay ($\ce{H+}$, $\ce{NH3}$, $\ce{NH4+}$)?
3. Lượng $\ce{H+}$ và $\ce{NH3}$ là $10^{-8}$ và $10^{-5}$ mol/L. Có bao nhiêu $\ce{NH4+}$? Hằng số của nó là $\lg K = 9{,}252$.
4. Vì sao ta được phép bỏ nước ra ngoài, dù nước tham gia gần như mọi phản ứng ở đây?
:::
