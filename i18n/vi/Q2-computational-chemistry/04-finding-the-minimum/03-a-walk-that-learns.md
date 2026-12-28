---
title: Một chuyến đi biết học
source: content/Q2-computational-chemistry/04-finding-the-minimum/03-a-walk-that-learns.md
source_hash: "4618aefa"
translator: agent:vi-2026-12
reviewed_by: ""
---

Độ dốc cho biết phía nào là phía xuống. Nó không cho biết phải đi bao xa. Mục này thêm vào con số còn thiếu, là độ cong, và nhờ nó một chuyến đi 160 bước rút lại còn chín bước. Điều bất ngờ là không ai phải tính độ cong ấy cả. Người đi bộ đã có sẵn nó trong sổ ghi chép của mình.

## Hai độ dốc cho biết một độ cong {#sec:min-bend}

Hãy chỉ lấy một hướng. Bạn đứng ở một chỗ, và độ dốc là $g$. Bạn đi một bước $s$, và ở đó độ dốc là $g'$. Độ cong là thay đổi của độ dốc trên mỗi đoạn đường:
$$ b = \frac{g' - g}{s}. $$ {#eq:min-two-slopes}
Một thung lũng mềm có $b$ nhỏ, và độ dốc của nó thay đổi chậm. Trong một thung lũng cứng, nó thay đổi nhanh.

Giờ bạn biết ba điều về vùng đất quanh mình: nó cao bao nhiêu, dốc bao nhiêu và cong bao nhiêu. Có đúng một parabol mang cả ba con số ấy. Chỗ thấp nhất của nó dễ tìm, và nếu may mắn thì chỗ thấp nhất của vùng đất nằm gần đó.

::: figure fig:min-parabola {fig=q2-04-parabola-that-fits width=1}
Năng lượng của nước khi một liên kết $\ce{O-H}$ bị kéo, và parabol có cùng độ cao, độ dốc và độ cong ở 100 pm. HF/cc-pVDZ, chúng tôi tự tính. Chỗ thấp nhất của parabol ở 93,5 pm, còn của đường cong ở 94,6 pm.
:::

::: example ex:min-two-slopes (Từ hai độ dốc đến đáy)
*Một liên kết $\ce{O-H}$ của nước bị kéo, phần còn lại của phân tử giữ nguyên. Chương trình in ra độ dốc ở hai độ dài. Chỗ thấp nhất ở đâu?*

*Hai độ dốc.* Chúng là −0,0641 $E_\mathrm{h}$/bohr ở 90 pm và +0,0527 $E_\mathrm{h}$/bohr ở 100 pm. Một cái đi xuống về bên phải, cái kia đi lên. Vậy đáy nằm giữa hai chỗ ấy.

*Độ cong.* Quãng đường là $10/52{,}918 = 0{,}1890$ bohr. Theo @eq:min-two-slopes:
$$ b = \frac{\qty{0.0527}{} - (\qty{-0.0641}{})}{\qty{0.1890}{}} = \qty{0.618}{}\,E_\mathrm{h}/\mathrm{bohr}^2. $$

*Đáy.* Độ dốc ở 100 pm phải giảm 0,0527 để thành không. Muốn thế cần $0{,}0527/0{,}618 = 0{,}0853$ bohr, tức là 4,5 pm. Vậy đáy phải ở 95,5 pm.

*So sánh.* Đường cong có chỗ thấp nhất ở 94,6 pm. Ta bắt đầu cách nó 5 pm, và bây giờ chỉ còn 0,9 pm, nhờ hai độ dốc và một phép chia.
:::

::: derivation der:min-newton (Bước của Newton)
*Theo một hướng.* Gần chỗ bạn đứng, độ cao là
$$ E(s) \approx E_0 + g\,s + \tfrac{1}{2} b\,s^2 . $$
Nó thấp nhất ở chỗ có độ dốc bằng không, nên $g + b s = 0$, và
$$ s = -\frac{g}{b}. $$ {#eq:min-newton-one}
Thừa số $t$ của @law:min-steepest không còn tự do nữa. Nó là $1/b$.

*Theo nhiều hướng.* Mỗi hướng có độ dốc riêng, và một bước theo $x$ cũng có thể làm đổi độ dốc theo $y$. Vì vậy các độ cong lập thành một bảng. Con số ở hàng $i$ và cột $k$ cho biết độ dốc $i$ thay đổi bao nhiêu khi đi một bước theo $k$. Gọi bảng ấy là $\mathsf B$. Độ dốc ở chỗ mới là $\mathbf g + \mathsf B\,\mathbf s$, và nó phải bằng không:
$$ \mathsf B\,\mathbf s = -\mathbf g, \qquad \mathbf s = -\mathsf B^{-1}\mathbf g. $$ {#eq:min-newton}
:::

::: definition def:min-hessian (Ma trận Hesse) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Ma trận Hesse** $\mathsf B$ của một năng lượng là bảng gồm mọi đạo hàm bậc hai của nó. Con số ở hàng $i$ và cột $k$ cho biết độ dốc theo $i$ thay đổi bao nhiêu khi đi một bước nhỏ theo $k$. Bảng này đối xứng, vì thứ tự của hai phép lấy đạo hàm không quan trọng (@thm:var-schwarz).
:::

Nó mang tên Ludwig Otto Hesse, người đã làm việc với những bảng như thế trong thế kỉ 19 [@wikipediahessian2026]. Một phân tử nước có chín toạ độ, nên ma trận Hesse của nó có 81 con số (@fig:min-matrix). Alanine có 13 nguyên tử và 1521 con số.

::: figure fig:min-matrix {fig=q2-04-curvature-matrix-of-water width=1}
Ma trận Hesse của nước ở hình dạng tốt nhất, vẽ thành các ô vuông màu. HF/cc-pVDZ, chúng tôi tự tính. Màu xanh là trên không, màu đỏ là dưới không, và màu trắng là không. H1 nằm trên trục $x$, nên ô đậm của nó là ô $x$ với $x$. Các hàng của $z$ màu trắng, vì khi dời một nguyên tử ra khỏi mặt phẳng thì lúc đầu chỉ là cả phân tử bắt đầu quay.
:::

::: example ex:min-newton (Một cú nhảy trong thung lũng bên trái)
*Bạn đứng ở (−0,60; 1,40) trên mặt thử. Các độ dốc là $g_x = -16{,}83$ và $g_y = -16{,}42$, còn các độ cong là $b_{xx} = 2202$, $b_{xy} = -1814$ và $b_{yy} = 2195$. Bước của Newton dẫn đến đâu?*

*Hai phương trình.* Theo @eq:min-newton:
$$ 2202\,s_x - 1814\,s_y = \qty{16.83}{}, \qquad -1814\,s_x + 2195\,s_y = \qty{16.42}{}. $$

*Giải chúng.* Cộng hai phương trình lại. Ta được $388\,s_x + 381\,s_y = 33{,}25$. Hai con số đứng trước gần bằng nhau, và hai phương trình cũng gần giống nhau, nên hãy thử $s_x = s_y$. Khi ấy $s = 33{,}25/769 = 0{,}0432$.

*Kiểm tra trong phương trình thứ nhất.* $(2202 - 1814) \times 0{,}0432 = 16{,}8$. Khớp.

*So sánh.* Chỗ mới là (−0,5568; 1,4432). Đáy nằm ở (−0,5582; 1,4417). Trước đó bạn cách đáy 0,059, bây giờ là 0,002. Một bước theo độ dốc với thừa số tốt nhất vẫn để lại hơn nửa quãng đường.
:::

::: figure fig:min-one-jump {fig=q2-04-one-jump-if-it-is-a-bowl width=1}
Hai bước từ (−0,60; 1,40) trong thung lũng bên trái. Bước màu xanh lá đi theo độ dốc với thừa số 0,0002, còn bước màu xanh dương là bước của Newton.
:::

## Một bước đi lên dốc {#sec:min-uphill}

Nghe như thể mọi rắc rối đã hết. Không phải thế. Hãy nhìn lại phần suy ra công thức. Ta đã hỏi chỗ có độ dốc *bằng không*, và chẳng ai nói rằng chỗ ấy phải thấp. Trên một sống núi, parabol cong xuống dưới, và chỗ bằng phẳng của nó là một cái đỉnh.

Hãy xuất phát ở (−0,75; 0,55) và theo Newton mà không hỏi gì (@fig:min-newton-wrong). Các độ cao là −43,52, −41,26, −40,69, −40,66, −40,66. Chuyến đi đi *lên*, và nó đứng yên trên con đèo cao, đúng đến bốn chữ số thập phân. Nó đã làm đúng điều được viết ra. Ở đó độ dốc bằng không.

::: figure fig:min-newton-wrong {fig=q2-04-where-newton-goes-wrong width=1}
Hai chuyến đi từ (−0,75; 0,55). Bước của Newton leo lên con đèo và ở lại đó. Chuyến đi biết học thì đi xuống thung lũng ở giữa.
:::

Vì thế các chương trình cho phân tử buộc bước đi bằng hai sợi dây cương.

- *Nó nhìn các độ cong trước.* Nếu theo một hướng nào đó parabol cong xuống, chương trình xử lí hướng ấy như thể parabol cong lên.
- *Nó giới hạn độ dài.* Parabol thì tốt ở gần bạn và vô dụng ở xa. Vì vậy chương trình chỉ tin nó bên trong một vòng tròn. Sau mỗi bước, nó so điều parabol đã hứa với điều năng lượng đã làm. Lời hứa đúng thì vòng tròn rộng ra, lời hứa sai thì vòng tròn hẹp lại. Chương trình geomeTRIC, mà chúng tôi dùng, lấy vòng tròn rộng hơn khi ít nhất ba phần tư lời hứa thành sự thật, và lấy nửa vòng tròn khi chưa được một phần tư [@geometricdocs2026].

## Ghi chép dọc đường {#sec:min-learned}

Còn lại một vấn đề, đó là giá. Bạn lập được bảng độ cong từ hiệu số của các độ dốc. Muốn thế, mỗi toạ độ cần hai lần tính độ dốc, một lần chệch sang trái và một lần chệch sang phải. Với một phân tử mười nguyên tử, đó là 60 lần tính, trong khi một bước của chuyến đi chỉ cần một lần. Vậy mà tính lại cả bảng ở mỗi bước thì thật kì cục.

Nhưng hãy nhìn lại @eq:min-two-slopes. Một người đi bộ đã đi một bước thì có hai độ dốc và quãng đường ở giữa. Vậy cô biết độ cong *theo hướng này*, và nó không tốn gì cả. Sau bước tiếp theo, cô biết độ cong theo một hướng khác. Nếu cô ghi lại hết, sau một thời gian cô sẽ có cả bảng.

::: law law:min-learned (Phỏng đoán phải giải thích được bước vừa rồi) {lean="none: một điều kiện mà người ta đòi hỏi ở một quy tắc"}
Gọi $\mathbf s$ là bước vừa rồi và $\Delta\mathbf g$ là thay đổi của độ dốc dọc theo bước ấy. Phỏng đoán mới về các độ cong phải thoả mãn
$$ \mathsf B\,\mathbf s = \Delta\mathbf g . $$ {#eq:min-secant}
Theo mọi hướng mà bước vừa rồi chưa thử, nó giữ gần phỏng đoán cũ hết mức có thể.
:::

::: definition def:min-quasi-newton (Phương pháp tựa Newton) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **phương pháp tựa Newton** đi xuống dốc bằng bước của Newton, nhưng với một bảng độ cong được *phỏng đoán*. Sau mỗi bước, nó sửa phỏng đoán ấy, sao cho phỏng đoán giải thích được độ dốc đã thay đổi ra sao.
:::

Có vài cách để sửa bảng. Một cách được dùng rộng rãi do bốn người tìm ra trong cùng năm 1970: Broyden, Fletcher, Goldfarb và Shanno [@wikipediabfgs2026]. Nó mang tên BFGS. Bằng lời thì thế này:

::: algorithm alg:min-learned (Xuống dốc với độ cong học được)
1. Bắt đầu bằng một phỏng đoán thô về các độ cong. Phỏng đoán đơn giản nhất nói rằng mọi hướng cứng như nhau.
2. Tính độ cao và độ dốc. Nếu độ dốc nhỏ hơn cái mốc, hãy dừng.
3. Đi bước của Newton với phỏng đoán ấy. Nếu bước dài hơn mức bạn tin, hãy rút ngắn. Nếu độ cao chưa giảm đủ, hãy lấy nửa bước.
4. Tính độ dốc ở chỗ mới. Sửa phỏng đoán theo @eq:min-secant.
5. Bắt đầu lại từ quy tắc 2.
:::

Đây là người đi bộ. `guess` giữ các độ cong ở dạng lộn ngược, là một chia cho độ cong, vì như thế không phải giải phương trình nào để có bước đi. Phỏng đoán đầu tiên, 0,001 theo cả hai hướng, ứng với độ cong 1000 ở khắp nơi.

```go file=examples/Q2/walk/walk.go region=learned
// Learned goes downhill with a guess of the curvature, and mends the guess at each step.
func Learned(p place, most int) (path []place, settled bool) {
    path = append(path, p)
    guess := Guess{XX: 0.001, YY: 0.001}
    height, slope := surface.At(p)
    for len(path) <= most {
        if slope.Long() < Small {
            return path, true
        }
        step := guess.Of(slope).Times(-1)
        if step.Long() > 0.2 {
            step = step.Times(0.2 / step.Long())
        }
        step = shorter(p, step, slope, height)
        p = p.Plus(step)
        path = append(path, p)

        before := slope
        height, slope = surface.At(p)
        guess = guess.Learn(step, slope.Plus(before.Times(-1)))
    }
    return path, false
}
```

Còn đây là chỗ sửa bảng. `Of` nhân bảng với một cặp số. Trong `Learn`, số `fall` cho biết độ dốc đã thay đổi bao nhiêu dọc theo bước. Nếu nó không lớn hơn không thì vùng đất ở đó cong xuống, và phỏng đoán được giữ nguyên như cũ. Ba dòng dài là quy tắc BFGS cho một bảng hai hàng. Hãy cứ nhận chúng như thế. Điều bạn kiểm tra được là lời hứa của chúng: sau ba dòng ấy, `Of(change)` trả lại đúng bước vừa rồi.

```go file=examples/Q2/walk/walk.go region=guess
// Guess is one divided by the curvature, as a table of two rows. XY stands in it twice.
type Guess struct{ XX, XY, YY float64 }

// Of multiplies the table with a pair.
func (g Guess) Of(p place) place {
    return place{X: g.XX*p.X + g.XY*p.Y, Y: g.XY*p.X + g.YY*p.Y}
}

// Learn mends the guess, so that the last step belongs to the last change of the slope.
func (g Guess) Learn(step, change place) Guess {
    fall := change.Dot(step)
    if fall <= 1e-12 {
        return g
    }
    w := g.Of(change)
    k := (1 + change.Dot(w)/fall) / fall
    return Guess{
        XX: g.XX + k*step.X*step.X - 2*w.X*step.X/fall,
        XY: g.XY + k*step.X*step.Y - (w.X*step.Y+w.Y*step.X)/fall,
        YY: g.YY + k*step.Y*step.Y - 2*w.Y*step.Y/fall,
    }
}
```

Hãy chạy nó, với năm chỗ xuất phát và cả ba quy tắc.

```text
Steps to the end, and the valley
start         fixed        search       learned
(-1.00, 0.80)  left    160  left     53  left      9
(-0.75, 0.55)  middle  278  middle   51  middle   10
( 0.00, 1.50)  left    141  left     86  left      7
( 0.50, 0.50)  middle  271  right    39  right    15
( 1.00, 1.00)  middle  268  middle   47  right    14
```

Hãy đọc các con số trước. Chuyến đi biết học cần 7 đến 15 bước, còn thừa số cố định cần 141 đến 278. Giờ hãy đọc các cái tên. Từ (0,50; 0,50), hai chuyến đi kết thúc trong thung lũng bên phải và một chuyến ở thung lũng giữa. Vẫn vùng đất ấy, vẫn chỗ xuất phát ấy, quy tắc khác thì chỗ kết thúc khác. Hãy nhớ điều này cho đến @sec:min-valley-of-the-start.

::: figure fig:min-race {fig=q2-04-three-walks-race width=1}
Độ cao tính từ đáy thung lũng bên trái theo số bước, cho ba chuyến đi từ (−1,00; 0,80). Mỗi đường của lưới là một thừa số 100.
:::

::: example ex:min-learned (Nó đã học được gì?)
*Sau bước thứ tám từ (−1,00; 0,80), người đi bộ tin rằng các độ cong là 2225,2 theo $x$, 2237,5 theo $y$, và −1826,8 cho số hạng chéo. Điều đó đúng đến đâu?*

*Hai hướng chính.* Với một bảng đối xứng có hai số gần bằng nhau $p$ trên đường chéo và $q$ ở hai góc còn lại, các hướng chính là hai đường chéo của mặt phẳng, và độ cong theo chúng là $p + q$ và $p - q$. Với trung bình $p = 2231{,}4$, ta được
$$ \qty{2231.4}{} - \qty{1826.8}{} = \qty{404.6}{}, \qquad \qty{2231.4}{} + \qty{1826.8}{} = \qty{4058.2}{}. $$

*So với sự thật.* Tính trực tiếp ở đáy thì được 410,5 và 4068,2. Phỏng đoán đúng đến chừng một phần trăm, trong khi nó bắt đầu với 1000 cho cả hai.

*Nó tốn bao nhiêu.* Cho đến lúc này là chín lần tính độ dốc. Người đi bộ biết hình dạng của thung lũng, mà chưa từng có ai tính một độ cong nào.
:::

::: figure fig:min-learn-the-bowl {fig=q2-04-learn-the-bowl width=1 interactive=learn-the-bowl}
Thung lũng phỏng đoán và thung lũng thật, vẽ thành hai hình elip, sau 1, 3, 5 và 8 bước của chuyến đi biết học. Trên màn hình, bạn xem được từng bước một.
:::

@fig:min-learn-the-bowl cho thấy bức hình trong cuốn sổ thành hình ra sao. Lúc đầu phỏng đoán là một hình tròn. Những bước đầu kéo nó dài ra theo hướng đi, rồi nó xoay cho đến khi nằm trọn trong thung lũng.

Phỏng đoán đầu tiên có thể tốt hơn một hình tròn. Chưa cần tính gì, một nhà hoá học đã biết rằng kéo một liên kết thì cứng còn xoắn nó thì mềm. Các chương trình dùng hiểu biết ấy, và mục sau cho thấy dùng thế nào.

::: check chk:min-learned
1. Trong @fig:min-check-two-slopes, bạn có hai độ dốc trên một đường. Độ cong là bao nhiêu, và chỗ thấp nhất của parabol ở đâu?
2. Vì sao từ một sống núi, bước của Newton lại đi lên? Sợi dây cương nào trong hai sợi ngăn được nó?
3. Một người đi bộ đã đi ba bước, bước nào cũng đúng theo $x$. Cô biết gì về độ cong theo $y$?
4. Trên máy tính của bạn, một lần tính độ dốc tốn bằng ba năng lượng. Chuyến đi với thừa số cố định mất 160 bước, còn chuyến đi biết học mất 9 bước, mỗi bước thử năng lượng một lần. Mỗi chuyến tốn bao nhiêu?
:::

::: figure fig:min-check-two-slopes {fig=q2-04-check-two-slopes-one-bend width=1}
Hai chỗ trên một đường và độ dốc ở mỗi chỗ.
:::
