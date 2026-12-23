---
title: Những cực biết xoay
source: content/P1-general-chemistry-the-structure-of-matter/14-sticky-molecules/03-poles-that-turn.md
source_hash: 6859df86
translator: agent:vi-2026-12
reviewed_by: ""
---

Nitơ và carbon monoxide gần như là hai anh em sinh đôi. Cả hai phân tử đều có hai nguyên tử, 14 electron và khối lượng 28 u. Chỉ có một điều phân biệt chúng. $\ce{N2}$ có hai đầu giống nhau, còn $\ce{CO}$ có moment lưỡng cực, một moment nhỏ, 0,112 D [@nelson1967]. Carbon monoxide là một chất khí độc, nên phép so sánh này đến từ các phòng thí nghiệm. Khi làm lạnh hai khí, carbon monoxide thành chất lỏng ở 81,7 K và nitrogen ở 77,3 K. Lưỡng cực ấy đáng giá bốn độ.

Như thế không nhiều. Nhưng 0,112 D cũng không nhiều. Lưỡng cực lớn hơn thì có được lợi hơn không? @fig:sti-polar-or-not-pairs có bảy cặp phân tử. Trong mỗi cặp, hai khối lượng gần bằng nhau, và một phân tử có moment lưỡng cực lớn hơn phân tử kia.

::: figure fig:sti-polar-or-not-pairs {fig=p1-14-polar-or-not-pairs width=1}
Bảy cặp có khối lượng gần bằng nhau. Điểm rỗng: phân tử không có moment lưỡng cực, hoặc có ít hơn 0,1 D. Điểm đặc: bạn cặp phân cực của nó, kèm moment lưỡng cực tính bằng debye [@nelson1967]. Điểm sôi lấy từ [@rossini1952; @rossini1947], của acetone từ [@webbook2026].
:::

Ở cả bảy cặp, phân tử phân cực hơn đều sôi cao hơn. Vậy lưỡng cực có giúp. Nhưng hãy nhìn xem được lợi bao nhiêu, rồi so với các số debye. Arsane, $\ce{AsH3}$, chỉ có 0,20 D mà được 26 độ. Dimethyl ether có 1,30 D mà được 17 độ. Phần được lợi không đi theo lưỡng cực. Trong các cặp ấy phải có thêm một thứ khác tác dụng, và bạn đã biết nó: các đám mây cũng khác nhau.

Để tách hai tác dụng ấy ra, hãy tính lực hút của hai lưỡng cực.

## Bốn điện tích

Hãy đặt hai phân tử phân cực trên một đường thẳng, sao cho đầu dương của phân tử thứ nhất đối diện với đầu âm của phân tử thứ hai. Để tính tổng, ta coi mỗi phân tử chỉ là một cặp điện tích, như trong @def:sha-dipole. Năng lượng của hai điện tích bất kì có trong @eq:bon-coulomb. Có bốn cặp điện tích gồm một điện tích của mỗi phân tử, nên ta cộng bốn số hạng. @fig:sti-four-charges kể chúng ra.

::: figure fig:sti-four-charges {fig=p1-14-four-charges width=1}
Hai lưỡng cực trên một đường thẳng, và bốn cặp giữa chúng. Cặp trong là cặp gần nhất, và nó hút. Hai cặp đẩy nhau thì xa hơn một chút, còn cặp ngoài, lại là cặp hút, thì xa nhất.
:::

:::: derivation der:sti-two-dipoles (Hai lưỡng cực trên một đường thẳng) {lean="none: a sum of four terms and one limit"}
Mỗi phân tử có hai điện tích $-q$ và $+q$ cách nhau $d$. Phân tử thứ hai đứng cách phân tử thứ nhất một khoảng $r$. Ta viết $k = 1/(4\pi\varepsilon_0)$.

1. *Các vị trí.* Trên đường thẳng, điện tích của phân tử thứ nhất ở 0 (âm) và $d$ (dương). Điện tích của phân tử thứ hai ở $r$ (âm) và $r + d$ (dương).
2. *Điện tích cùng dấu đẩy nhau.* Âm và âm cách nhau $r$, dương và dương cũng thế. Cộng lại, chúng cho $+2kq^2/r$.
3. *Điện tích trái dấu hút nhau.* Hai điện tích trong cách nhau $r - d$, hai điện tích ngoài cách nhau $r + d$. Chúng cho
$$ -kq^2\left(\frac{1}{r-d} + \frac{1}{r+d}\right) = -kq^2\,\frac{2r}{r^2-d^2}. $$
4. *Tổng.* Quy đồng mẫu số:
$$ E = 2kq^2\left(\frac1r - \frac{r}{r^2-d^2}\right) = 2kq^2\,\frac{r^2 - d^2 - r^2}{r\,(r^2-d^2)} = -\frac{2kq^2d^2}{r\,(r^2-d^2)}. $$
5. *Khi ở xa nhau.* Khi $r$ lớn hơn $d$ rất nhiều, ta có thể bỏ $d^2$ bên cạnh $r^2$. Với $\mu = qd$, ta được
$$ E = -\frac{2k\mu^2}{r^3}. $$ {#eq:sti-two-dipoles}
6. *Một phép thử.* Nếu quay ngược phân tử thứ hai, cả bốn số hạng đều đổi dấu, và $E$ cũng đổi dấu. Bây giờ dương đối diện với dương, và năng lượng dương. Đúng như phải thế.
::::

Hãy xem còn lại gì. Bốn số hạng lớn gần như triệt tiêu nhau, và phần còn lại giảm theo luỹ thừa ba của khoảng cách. Hai ion ở khoảng cách gấp đôi vẫn còn một nửa năng lượng. Hai lưỡng cực còn một phần tám. Những đám mây ở @sec:clouds-that-lean còn giảm nhanh hơn nữa, như @fig:sti-how-far cho thấy.

::: figure fig:sti-how-far {fig=p1-14-how-far-a-pull-reaches width=1}
Phần còn lại của ba loại năng lượng khi hai hạt đi ra xa nhau. Chúng giảm theo luỹ thừa một, ba và sáu của khoảng cách. Đường nào cũng được đặt bằng 100 phần trăm lúc đầu, nên hình này so xem chúng giảm nhanh đến đâu, chứ không so xem chúng mạnh đến đâu.
:::

Vậy một ion được cảm thấy từ xa. Một lưỡng cực có giá trị với những láng giềng kề bên, còn một đám mây nghiêng chỉ có giá trị ở nơi các phân tử gần như chạm nhau.

::: example ex:sti-dipoles (Nước và hydrogen chloride)
Từ @ex:sha-hcl, bạn biết rằng 4,803 D là trọn một điện tích đi qua 100 pm. Và trong @sec:bon-what-pays, hai điện tích trọn vẹn ở 100 pm có 1389,4 kJ/mol. Vậy hãy đo $\mu$ bằng đơn vị 4,803 D và đo $r$ bằng đơn vị 100 pm.

Hai phân tử nước, mỗi phân tử 1,85 D, cách nhau 300 pm trên một đường thẳng:
$$ E = -2 \times \qty{1389.4}{kJ/mol} \times \frac{(\qty{1.85}{}/\qty{4.803}{})^2}{3^3} = \qty{-15.3}{kJ/mol}. $$
Hai phân tử hydrogen chloride, mỗi phân tử 1,08 D, cách nhau 400 pm:
$$ E = -2 \times \qty{1389.4}{kJ/mol} \times \frac{(\qty{1.08}{}/\qty{4.803}{})^2}{4^3} = \qty{-2.2}{kJ/mol}. $$
Ở nhiệt độ phòng, $RT$ là 2,48 kJ/mol. Các lưỡng cực của nước chống được những cú hích, còn các lưỡng cực của hydrogen chloride thì hầu như không.
:::

Lực hút giữa hai phân tử do lưỡng cực của chúng mà có gọi là **lực lưỡng cực-lưỡng cực**. Khác với lực phân tán, nó có hướng. Trong @fig:sti-two-dipoles-turn, phân tử bên trái đứng yên, còn bạn xoay phân tử bên phải.

::: figure fig:sti-two-dipoles-turn {fig=p1-14-two-dipoles-turn width=1 interactive=two-dipoles-turn}
Hai lưỡng cực 1,85 D cách nhau 300 pm. Mỗi mũi tên chỉ về đầu dương, như ở Chương 11. Năng lượng lấy từ công thức cho lưỡng cực nhỏ, @eq:sti-two-dipoles, nhân với cosin của góc.
:::

Khi thẳng hàng, chúng hút nhau với 15,3 kJ/mol. Xoay một phân tử đi 90° thì chẳng còn gì. Xoay cho ngược hẳn lại thì chúng đẩy nhau cũng với 15,3. Nếu các phân tử trong chất lỏng chỉ về mọi hướng hoàn toàn ngẫu nhiên, thì đẩy và hút sẽ triệt tiêu nhau, và các lưỡng cực sẽ chẳng thêm gì vào điểm sôi.

Công thức cho lưỡng cực nhỏ là một lối tắt. Máy tính không cần đến nó, mà có thể cộng cả bốn cặp điện tích, dương và âm của phân tử này với dương và âm của phân tử kia. Bằng ngôn ngữ Go:

```go file=examples/P1/two-dipoles/main.go region=energy
// energy adds up the four pairs of charges of two dipoles, in kJ/mol.
// Each has the moment mu (D) and a plus and a minus the length d (pm)
// apart. The middles are at the distance r (pm). The first points along
// the line to the second, and the second is turned by an angle.
func energy(mu, d, r, angle float64) float64 {
    q := mu / debye / d // in whole charges
    sum := 0.0
    for _, a := range []float64{-1, 1} { // minus and plus of the first
        for _, b := range []float64{-1, 1} { // and of the second
            along := r + b*d/2*math.Cos(angle) - a*d/2
            across := b * d / 2 * math.Sin(angle)
            sum += whole * (a * q) * (b * q) / math.Hypot(along, across)
        }
    }
    return sum
}
```

Toàn bộ chương trình nằm trong thư mục `examples/P1/two-dipoles` của kho mã của cuốn sách này. Với các điện tích chỉ cách nhau 1 pm, nó cho $-15{,}3$ kJ/mol như trong ví dụ, và không gì cả ở 90°. Điện tích của một phân tử thật không ở gần nhau đến thế. Với cùng moment lưỡng cực mà dương và âm cách nhau 100 pm, lực hút khi thẳng hàng là 17,2 kJ/mol. Vậy ở 300 pm, lối tắt cho kết quả thấp hơn khoảng một phần mười, và càng xa thì nó càng đúng.

## Hơi nóng làm xáo trộn trật tự

Chúng không chỉ hướng hoàn toàn ngẫu nhiên. Phân tử nào quay về phía thuận thì có ít năng lượng hơn, nên nó ở lại đó lâu hơn một chút. Lâu hơn bao nhiêu thì tuỳ nhiệt độ. @fig:sti-heat-shakes-the-order cho thấy cũng những phân tử hydrogen chloride ấy, trong một chiếc hộp lạnh và một chiếc hộp ấm.

::: figure fig:sti-heat-shakes-the-order {fig=p1-14-heat-shakes-the-order width=1}
Trái và giữa: hai mươi phân tử $\ce{HCl}$, mô phỏng bằng số ngẫu nhiên. Vị trí của chúng được giữ cố định, cách nhau 400 pm, và chỉ hướng của chúng thay đổi. Phải: năng lượng trung bình của hai phân tử như thế khi chúng xoay tự do, theo nhiệt độ. Đường nét đứt là năng lượng của trật tự tốt nhất.
:::

Trong hộp lạnh, đầu nối đuôi thành hàng. Trong hộp ấm, bạn phải tìm mới thấy trật tự. Đường cong bên phải có các con số. Ở 20 K, hai phân tử dùng được 1,8 trong số 2,2 kJ/mol mà chúng có thể có. Ở 188 K, nơi hydrogen chloride sôi, chúng dùng được 0,5, và ở nhiệt độ phòng là 0,3. Chất lỏng càng nóng thì các lưỡng cực của nó càng ít giá trị.

Hãy so với 16,2 kJ/mol cần để làm sôi một mol hydrogen chloride [@rossini1952, p. 549]. Lưỡng cực chỉ có thể là một phần của số ấy, và không phải phần lớn. Phần còn lại là lực hút của những đám mây nghiêng.

## Một dãy đi sai hướng

Đây là phép thử quyết định. Trong @ex:sha-chloromethanes, bạn đã thay từng nguyên tử hydrogen của methane bằng chlorine. Moment lưỡng cực tăng lên với chlorine đầu tiên rồi giảm dần về không. Nếu lưỡng cực quyết định điểm sôi, thì chloromethane phải sôi cao nhất, còn tetrachloromethane thì ở gần methane.

| Phân tử | Moment lưỡng cực (D) | Số electron | Điểm sôi (°C) |
| --- | --- | --- | --- |
| $\ce{CH4}$ | 0 | 10 | $-161{,}5$ |
| $\ce{CH3Cl}$ | 1,87 | 26 | $-24{,}2$ |
| $\ce{CH2Cl2}$ | 1,60 | 42 | 40 |
| $\ce{CHCl3}$ | 1,01 | 58 | 61,2 |
| $\ce{CCl4}$ | 0 | 74 | 76,7 |

Table: Methane với không đến bốn nguyên tử chlorine. Moment lưỡng cực lấy từ [@nelson1967], điểm sôi từ [@rossini1952, pp. 585 and 588].

Sự thật thì ngược lại, như bạn thấy trong @fig:sti-chloromethanes. Từ hàng thứ hai đến hàng cuối, lưỡng cực giảm về không, còn điểm sôi tăng thêm 101 độ. Mỗi chlorine thêm vào 16 electron và thêm bề mặt, và như thế có tác dụng mạnh hơn các cực. Chất không có moment lưỡng cực nào lại sôi cao nhất.

::: figure fig:sti-chloromethanes {fig=p1-14-chloromethanes width=1}
Methane với không đến bốn nguyên tử chlorine. (a) Moment lưỡng cực tăng lên rồi trở về không. (b) Điểm sôi tăng ở mỗi bước. Các giá trị là những giá trị trong bảng.
:::

Vậy đây là cách xếp thứ tự hai phân tử, và mức độ chắc chắn mà bạn được phép có:

1. So kích thước, tức là số electron và bề mặt chạm nhau. Nếu một phân tử lớn hơn hẳn thì nó sôi cao hơn. Đây là bước chắc chắn nhất.
2. Nếu kích thước bằng nhau thì so lưỡng cực. Phân tử phân cực sôi cao hơn, trong phần lớn trường hợp là vài chục độ.
3. Nếu một phân tử lớn hơn còn phân tử kia phân cực hơn, hãy nói rằng bạn không biết, rồi đi tra.

Bây giờ đến hai cái bình ở đầu chương. Ethanol có 1,69 D và dimethyl ether 1,30 D [@nelson1967]. Kích thước của chúng bằng nhau và lưỡng cực không cách nhau xa. Theo bảy cặp kia, bạn sẽ đoán ethanol sôi cao hơn mười hay ba mươi độ. Thực tế là 103. Còn formaldehyde, với 2,33 D, sôi ở $-19$ °C, trong khi nước chỉ có 1,85 D, phân tử lại nhỏ hơn, mà sôi ở 100 °C. Vẫn còn thiếu một thứ.

::: check chk:poles-that-turn
1. Hai lưỡng cực trên một đường thẳng được đưa từ 300 pm ra 600 pm. Còn lại bao nhiêu phần năng lượng? Nếu là hai ion thì còn lại bao nhiêu?
2. Phân tử $\ce{CO2}$ và phân tử $\ce{C3H8}$ có cùng khối lượng, 44 u. Giữa hai phân tử $\ce{CO2}$ có lực lưỡng cực-lưỡng cực không? Có lực hút nào không?
3. Bromine monochloride, $\ce{BrCl}$, có moment lưỡng cực nhỏ. Khối lượng của nó nằm giữa khối lượng của $\ce{Cl2}$ và $\ce{Br2}$. Bạn đoán điểm sôi của nó ở đâu, và vì sao?
4. Vì sao lực lưỡng cực-lưỡng cực yếu đi khi chất lỏng được đun nóng, ngay cả khi các khoảng cách không đổi?
5. Một học sinh nói: "$\ce{CHCl3}$ phân cực còn $\ce{CCl4}$ thì không, nên $\ce{CHCl3}$ sôi cao hơn." Bạn ấy đã quên điều gì?
:::
