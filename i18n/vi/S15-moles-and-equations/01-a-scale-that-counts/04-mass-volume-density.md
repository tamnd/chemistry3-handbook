---
title: Khối lượng, thể tích và khối lượng riêng
source: content/S15-moles-and-equations/01-a-scale-that-counts/04-mass-volume-density.md
source_hash: f98b18c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Tấm giấy nhôm trong bếp nhà bạn dày bao nhiêu? Hãy áp thước vào mép giấy, và bạn chẳng thấy gì giữa hai vạch. Giấy nhôm mỏng hơn nhiều so với khoảng cách nhỏ nhất giữa hai vạch thước. Nhưng bạn cân được nó. Và từ khối lượng, bạn tìm được bề dày, nếu biết thêm một con số nữa.

## Một xentimét khối nặng bao nhiêu {#sec:gra-density}

Hãy lấy ba khối lập phương cùng cỡ, mỗi khối dài 1 cm, rộng 1 cm và cao 1 cm. Một khối là nước trong một cái hộp mỏng, một khối là nhôm, và một khối là vàng. @fig:gra-three-cubes đặt chúng lên ba cái cân [@robie1995].

::: figure fig:gra-three-cubes {fig=s15-01-three-cubes width=1}
Ba khối lập phương, mỗi khối 1 cm³. Chúng cùng cỡ mà không cùng khối lượng. Cái hộp quanh khối nước không tính vào đây.
:::

Kích thước như nhau, mà khối lượng cách nhau rất xa. Vậy khối lượng của 1 cm³ là một dấu hiệu của vật liệu. Kẻ gian có thể sơn khối nhôm thành màu vàng. Cái cân lật tẩy hắn trong một giây.

::: definition def:gra-density (Khối lượng riêng) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
Khối lượng riêng của một vật liệu là khối lượng của một xentimét khối vật liệu ấy. Bạn tìm nó bằng cách chia khối lượng của một mẩu cho thể tích của mẩu đó:
$$ \rho = \frac{m}{V}. $$ {#eq:gra-density}
Đơn vị là g/cm³, "gam trên xentimét khối". Kí hiệu $\rho$ là một chữ cái Hi Lạp, đọc là "rô".
:::

Khối lượng riêng còn cho biết vật nào nổi. Một mẩu đặc chìm trong nước khi khối lượng riêng của nó lớn hơn khối lượng riêng của nước, 1,00 g/cm³. @fig:gra-sink-or-float có ba khối lập phương trong một cái cốc.

::: figure fig:gra-sink-or-float {fig=s15-01-sink-or-float width=0.85}
Ba khối lập phương trong nước. Nước đá ở 0 °C có 0,92 g/cm³ [@iapws2009] nên nổi, và phần lớn khối đá nằm dưới mặt nước. Nhôm và vàng thì chìm.
:::

## Hãy để đơn vị dẫn đường {#sec:gra-units}

Có ba phép tính với khối lượng, thể tích và khối lượng riêng. Nhiều sách cho bạn một hình tam giác, để lấy ngón tay che bớt một góc. Bạn không cần nó, mà lại phải học thuộc nó. Hãy hỏi con số *nói gì*. Nhôm có 2,70 g trong mỗi xentimét khối. Vậy 10 cm³ có gấp mười, tức 27,0 g. Còn trong 27,0 g có bao nhiêu xentimét khối? 27,0 g chứa bao nhiêu lần 2,70 g thì có bấy nhiêu, và đó là 10.

Đơn vị cho biết khi nào bạn đúng, như trong @fig:gra-units-lead. Nếu bạn muốn có cm³ mà các đơn vị cho ra thứ khác, thì bạn đã lật ngược phép tính.

::: figure fig:gra-units-lead {fig=s15-01-units-lead width=1}
Hai phép tính, viết bằng lời, bằng số, và chỉ bằng đơn vị. Một đơn vị ở trên vạch và cũng đơn vị ấy ở dưới vạch thì triệt tiêu nhau.
:::

## Bề dày của tấm giấy nhôm {#sec:gra-foil}

::: example ex:gra-how-thick-is-foil (Giấy nhôm dày bao nhiêu?)
Một miếng giấy nhôm hình vuông dài 10,0 cm và rộng 10,0 cm. Khối lượng của nó là 0,43 g. Nó dày bao nhiêu?

*Đoán.* Nó dày hơn hay mỏng hơn sợi tóc? Một sợi tóc dày từ 0,06 mm đến 0,08 mm [@bionumbershair2026].

*Giải.* Từ khối lượng, hãy tìm thể tích. Một xentimét khối có 2,70 g:
$$ V = \frac{\qty{0.43}{}\ \text{g}}{\qty{2.70}{}\ \text{g/cm}^3} = \qty{0.16}{}\ \text{cm}^3. $$
Miếng giấy nhôm là một cái hộp dẹt. Thể tích của nó bằng diện tích nhân với bề dày, và diện tích là $10{,}0 \times 10{,}0 = 100$ cm². Vậy bề dày bằng thể tích chia cho diện tích:
$$ \frac{\qty{0.16}{}\ \text{cm}^3}{100\ \text{cm}^2} = \qty{0.0016}{}\ \text{cm} = \qty{1.6e-3}{}\ \text{cm}. $$

*Nhìn lại.* Đó là 0,016 mm, hay 16 µm. (Một micrômét, 1 µm, là một phần nghìn milimét.) Giấy nhôm dày bằng khoảng một phần tư sợi tóc. Nhà sản xuất cũng nói con số ấy: giấy nhôm dùng trong nhà thường dày 0,016 mm [@wikipediaaluminiumfoil2026].
:::

::: figure fig:gra-foil-from-mass {fig=s15-01-foil-from-mass width=1}
Từ khối lượng đến thể tích, và từ thể tích đến bề dày. Cái hộp bên phải vẽ dày hơn thật rất nhiều.
:::

Viết trong một dòng, với $d$ là bề dày và $A$ là diện tích, thì đó là $d = m / (\rho A)$. Bạn đã đo một chiều dài bằng cái cân. Không cái thước nào trong nhà làm được việc ấy.

Đó là bao nhiêu nguyên tử? @fig:gra-three-views-foil vẽ tấm giấy nhôm theo ba cách nhìn. Hãy cho mỗi nguyên tử nhôm một khối lập phương nhỏ của riêng nó. Từ khối lượng riêng và khối lượng của một nguyên tử, ta tính được cạnh của khối ấy là $2{,}55 \times 10^{-8}$ cm. (@exr:gra-atoms-in-the-foil chỉ cách tính.) Vậy có $(1{,}6 \times 10^{-3}) / (2{,}55 \times 10^{-8})$, tức khoảng 60 000 nguyên tử, xếp chồng lên nhau. Với một tấm giấy thì thế là mỏng, còn với một toà tháp thì thế là cao: nó có nhiều tầng hơn số hạt trong túi gạo của chúng ta.

::: figure fig:gra-three-views-foil {fig=s15-01-three-views-foil width=1}
Một tấm giấy nhôm theo ba cách nhìn. Hình chỉ vẽ vài lớp nguyên tử. Trong kim loại thật, các nguyên tử nằm sát nhau hơn so với hình đơn giản này.
:::

::: check chk:mass-volume-density
1. Một hòn đá có 54 g và thể tích 20 cm³. Khối lượng riêng của nó là bao nhiêu? Nó có chìm không?
2. 5,0 cm³ vàng có khối lượng bao nhiêu?
3. Bạn gấp đôi miếng giấy nhôm trong ví dụ. Khối lượng, bề dày và khối lượng riêng của nó thay đổi thế nào?
4. Hai khối lập phương có cùng khối lượng. Một khối là vàng, và một khối là nhôm. Khối nào to hơn, và thể tích của nó gấp mấy lần?
:::
