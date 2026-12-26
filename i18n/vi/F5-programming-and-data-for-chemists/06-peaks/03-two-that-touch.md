---
title: Hai pic chạm nhau
source: content/F5-programming-and-data-for-chemists/06-peaks/03-two-that-touch.md
source_hash: 1089ee1a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người đi qua cùng một bãi tuyết, người này theo sát người kia. Ở chỗ dấu chân của họ chồng lên nhau, không vết nào cho biết ban đầu nó là của ai. Các pic cũng thế. Giữa hai đỉnh đứng gần nhau, số đo nào cũng là tổng của cả hai chất, và máy dò không nói phần nào đến từ chất nào.

## Thẳng xuống từ thung lũng {#sec:pks-cut}

Cách gỡ lâu đời nhất chỉ cần một vạch.

::: definition def:pks-perpendicular-drop (Đường hạ thẳng đứng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đường hạ thẳng đứng** là vạch thẳng đứng đi từ số đo thấp nhất giữa hai pic xuống nền. Mọi thứ trước vạch được tính cho pic thứ nhất, và mọi thứ sau vạch được tính cho pic thứ hai.
:::

Ngày trước người ta kẻ vạch ấy bằng thước, rồi cắt giấy theo vạch và đem cân các mảnh. Các chương trình ngày nay làm đúng như vậy mà không cần kéo, và ở phần lớn chương trình, nếu bạn không chỉnh gì thì bạn nhận được kiểu cắt này [@forssen2026].

Muốn nói hai pic gần nhau đến đâu, hãy đo khoảng cách giữa hai đỉnh bằng đơn vị $4\sigma$. Các nhà hoá học gọi con số này là *độ phân giải* $R_\mathrm{s}$. Khi $R_\mathrm{s}$ = 1, hai đỉnh cách nhau $4\sigma$.

::: figure fig:pks-valley-cut {fig=f5-06-valley-cut width=1}
Hai pic với $R_\mathrm{s}$ = 1, pic thứ hai cao bằng một phần năm. Vạch cắt đứng ở thung lũng. Hai mảnh tô màu nằm nhầm bên.
:::

Giờ hãy xem lại dự đoán của bạn ở đầu chương. Vạch cắt sai ở cả hai bên. Phía sau vạch là phần chân cuối của pic lớn, và pic nhỏ được cho không phần ấy. Phía trước vạch là phần chân đầu của pic nhỏ, và phần này mất vào tay pic lớn. Phần nào lớn hơn?

Nếu hai pic như nhau, vạch đứng ngay chính giữa, và hai món quà bằng nhau. Nếu pic thứ hai nhỏ hơn, thung lũng dời chỗ. Nó dời *về phía* pic nhỏ, vì sườn của pic lớn vươn ra xa hơn. Vì thế vạch cắt đi của pic nhỏ nhiều hơn phần mà pic lớn trả lại. Với hai pic trong @fig:pks-valley-cut, pic nhỏ được cho thêm 2,8 phần trăm diện tích của chính nó, và mất 7,2 phần trăm. Cuối cùng nó còn 95,5 phần trăm. (Mỗi số ở đây được làm tròn từ nhiều chữ số hơn: 2,76; 7,23 và 95,53.)

::: figure fig:pks-who-gives {fig=f5-06-who-gives-to-whom width=1}
Sổ thu chi của pic nhỏ: được bao nhiêu, mất bao nhiêu, và còn lại bao nhiêu.
:::

Chương trình tìm thung lũng như bạn dò bằng ngón tay. Nó đi qua các số đo nằm giữa hai đỉnh và nhớ số đo thấp nhất.

```go file=examples/F5/peaks/cut.go region=valley
// Valley gives the time of the lowest reading between two tops.
// The times of the two tops go in.
func Valley(x, y []float64, first, second float64) (float64, error) {
    low := -1 // the number of the lowest reading; -1 says that there is none yet
    begin, end := -1, -1
    for i := range x {
        if x[i] < first || x[i] > second {
            continue
        }
        if begin < 0 {
            begin = i
        }
        end = i
        if low < 0 || y[i] < y[low] {
            low = i
        }
    }
    if low < 0 || low == begin || low == end {
        return 0, fmt.Errorf("no valley between %v and %v: the lowest reading is not inside",
            first, second)
    }
    return x[low], nil
}
```

Lệnh `if` cuối cùng là lệnh quan trọng. Nếu số đo thấp nhất là số đầu hoặc số cuối của quãng ấy, thì giữa hai đỉnh tín hiệu chỉ đi xuống hoặc chỉ đi lên. Khi đó không có thung lũng nào, và hàm nói ra điều ấy. Không có dòng này, nó sẽ trả lại một thời điểm, và sẽ có người cắt ở đó.

::: example ex:pks-drop (Nhát cắt làm mất bao nhiêu)
Pic thứ nhất cao 1. Pic thứ hai cao 1, một phần năm hoặc một phần hai mươi, và có cùng độ rộng. Ta cộng hai pic lại, cắt ở thung lũng, rồi so diện tích sau nhát cắt với diện tích thật. Chương trình in ra pic thứ hai nhận được bao nhiêu phần trăm.

```text
$ go run ./F5/cmd/06-cut
small/large   Rs   valley at   share of the small area
         1  0.75      1.50   100.0 %
         1  1.00      2.00   100.0 %
         1  1.25      2.50   100.0 %
         1  1.50      3.00   100.0 %
       0.2  0.75   no valley between 0 and 3: the lowest reading is not inside
       0.2  1.00      2.54   95.5 %
       0.2  1.25      2.88   99.3 %
       0.2  1.50      3.30   99.9 %
      0.05  0.75   no valley between 0 and 3: the lowest reading is not inside
      0.05  1.00      3.04   85.6 %
      0.05  1.25      3.22   97.6 %
      0.05  1.50      3.56   99.6 %
with a tail: valley at 6.60, share of the small area 176 %
```

Với khoảng cách $R_\mathrm{s}$ = 1,5, nhát cắt đúng đến nửa phần trăm ngay cả cho pic nhỏ nhất. Với 1,0, pic bằng một phần hai mươi mất một phần bảy diện tích.
:::

::: figure fig:pks-push {fig=f5-06-push-them-together width=1 interactive=push-them-together}
Hai pic cao 1 và 0,2, với vạch hạ từ thung lũng. Trong hình, $R_\mathrm{s}$ là 1,25, và pic nhỏ nhận được 99,3 phần trăm. Trên trang web, bạn đẩy hai pic lại gần nhau và chọn độ cao của pic nhỏ.
:::

Hai nhà nghiên cứu ở Karlstad đã thử điều này trên 40 000 cặp chuông tính bằng máy, hai cái chuông trong mỗi cặp rộng như nhau. Trong đó 35 465 cặp có thung lũng. Nhát cắt đúng đến 1 phần trăm trong 80 phần trăm số trường hợp, và sai hơn 5 phần trăm trong 7 phần trăm số trường hợp. Bên chịu thiệt là pic nhỏ. Còn nếu kẻ vạch thẳng từ chân đến thung lũng rồi từ thung lũng đến chân, thì hầu như lúc nào cũng sai hơn 5 phần trăm [@forssen2026].

Vậy với hai cái chuông, đáp án của phần Dự đoán là "quá ít". Nhưng hãy nhìn dòng cuối của kết quả in ra. Ở đó pic thứ nhất có một cái đuôi dài. Lần này pic nhỏ nhận 176 phần trăm diện tích của nó, vì cái đuôi vẫn chạy tiếp bên dưới nó, và tất cả đều được tính cho nó. Với những pic nhỏ đứng trên đuôi, một nghiên cứu khác cũng gặp sai số trên 100 phần trăm [@enmark2026]. Quy tắc cho hai cái chuông không phải là quy tắc cho một cái chuông đứng trên đuôi.

## Khi thung lũng biến mất {#sec:pks-valley-goes}

Hãy đẩy hai pic lại gần nhau hơn. Thung lũng nông dần, và đến một khoảng cách nào đó thì mất hẳn, dù vẫn có hai chất.

::: figure fig:pks-valley-disappears {fig=f5-06-valley-disappears width=1}
Một pic lớn và một pic nhỏ ở bốn khoảng cách. Pic nhỏ cao bằng một phần năm. Thung lũng biến mất khi $R_\mathrm{s}$ xuống dưới 0,78.
:::

Với hai pic bằng nhau, thung lũng còn cho đến $R_\mathrm{s}$ = 0,5. Một trong hai pic càng nhỏ thì thung lũng mất càng sớm: ở 0,78 với pic bằng một phần năm và ở 0,91 với pic bằng một phần hai mươi. Cái còn lại là một cái *vai*, chỗ mà sườn bớt dốc đi một quãng. Và dưới một đường tín hiệu chỉ có một đỉnh trơn vẫn có thể có hai chất. Bản ghi không thể bảo bạn rằng chỉ có một chất. Nó chỉ nói được rằng nó không cần đến chất thứ hai.

## Hai cái chuông cùng lúc {#sec:pks-two-bells}

Có một cách không cần thung lũng. Đổi lại, nó cần hiểu biết. Giả sử bạn đã cho từng chất chạy riêng, nên bạn biết đỉnh của nó đến lúc nào và nó rộng bao nhiêu. Khi đó chỉ còn thiếu hai con số, là hai độ cao.

Lấy hai cái chuông có cùng độ rộng, hai đỉnh cách nhau $2\sigma$. Tức là $R_\mathrm{s}$ = 0,5. Ở đỉnh của chuông thứ nhất, tín hiệu là 102,7, và ở đỉnh của chuông thứ hai là 33,5. Đi ra xa $2\sigma$ thì một cái chuông chỉ còn $\mathrm{e}^{-2}$ = 0,1353 độ cao của nó. Vậy ở mỗi đỉnh có độ cao của chính nó và 0,1353 độ cao của cái kia:

$$ h_1 + \qty{0.1353}{}\,h_2 = \qty{102.7}{}, \qquad \qty{0.1353}{}\,h_1 + h_2 = \qty{33.5}{}. $$

Lấy dòng thứ hai trừ đi 0,1353 lần dòng thứ nhất. Bên trái còn $(1 - 0{,}0183)\,h_2$, và bên phải còn $33{,}5 - 13{,}9 = 19{,}6$. Vậy $h_2$ = 20,0, và từ đó $h_1 = 102{,}7 - 2{,}7 = 100{,}0$. Nếu bạn đọc độ cao ở đỉnh thứ hai rồi tin luôn, bạn đã có 33,5 thay vì 20.

::: figure fig:pks-two-bells {fig=f5-06-two-bells-at-once width=1}
Một bản ghi có nhiễu, hai cái chuông khớp với nó, và bên dưới là phần dư. Chẳng còn lại gì ngoài nhiễu. Bản ghi này do máy tính tính ra.
:::

Hai số đo là đủ cho hai độ cao. Nhưng số đo nào cũng có nhiễu, mà ở đây có 29 số đo. Chương trình dùng tất cả. Nó tìm hai độ cao làm cho tổng bình phương của các phần dư nhỏ nhất có thể (@law:prp-squares).

```go file=examples/F5/peaks/cut.go region=two
// TwoHeights finds how often the shapes a and b must be taken so that their sum
// comes as close as possible to the signal y.
func TwoHeights(y, a, b []float64) (float64, float64, error) {
    aa, ab, bb, ay, by := 0.0, 0.0, 0.0, 0.0, 0.0
    for i := range y {
        aa = aa + a[i]*a[i]
        ab = ab + a[i]*b[i]
        bb = bb + b[i]*b[i]
        ay = ay + a[i]*y[i]
        by = by + b[i]*y[i]
    }
    apart := aa*bb - ab*ab
    if apart < 1e-9*aa*bb {
        return 0, 0, fmt.Errorf("the two shapes are the same, and no signal can tell them apart")
    }
    return (ay*bb - by*ab) / apart, (by*aa - ay*ab) / apart, nil
}
```

Năm cái tổng làm công việc của hai dòng ở trên. `ab` là phần chồng lên nhau, đóng vai của 0,1353. `apart` đóng vai của $1 - 0{,}0183$: nó bằng 0 khi hai hình dạng giống hệt nhau, và khi đó chẳng có gì để giải.

```text
$ go run ./F5/cmd/06-two
signal at the two tops: 102.71 and 33.53
no valley between 0 and 2: the lowest reading is not inside
heights 100.00 and 20.00
second shape 0.1 late: 100.82 and 19.68
second shape 0.2 late: 101.59 and 19.33
the two shapes are the same, and no signal can tell them apart
```

Không có thung lũng, mà cả hai độ cao đều đúng. Rồi ta làm hỏng nó. Ta bảo chương trình rằng chuông thứ hai đến muộn hơn 0,1 $\sigma$ so với sự thật. Nó không kêu ca gì. Nó cho 19,68, và với 0,2 $\sigma$ thì cho 19,33. Câu trả lời chỉ tốt bằng điều bạn biết về vị trí và hình dạng, và chương trình không thể biết thay bạn.

## Thêm một cái chuông thừa {#sec:pks-one-too-many}

Hai cái chuông làm được, vậy sao không lấy ba? Cứ thêm một cái chuông là phần dư nhỏ đi. Đó là số học chứ không phải hoá học, giống như những số hạng thêm vào đường cong ở Chương 5.

::: figure fig:pks-three-bells {fig=f5-06-three-bells-or-two width=1}
Cùng một bản ghi, khớp với hai cái chuông và với ba. Cái thứ ba nhỏ đến mức nó chỉ chạy theo nhiễu. Bản ghi này được tính từ hai cái chuông.
:::

Có hai câu hỏi che chở cho bạn. Phần dư của mô hình nhỏ hơn có giống nhiễu không, tức là dấu cộng và dấu trừ lẫn lộn không theo thứ tự nào (@def:fit-residual)? Nếu giống thì dừng. Và có lí do nào cho cái chuông tiếp theo mà không lấy từ bản ghi này không: một lần chạy chỉ có một chất, một máy dò khác, một cột khác? Một chất chỉ sống trong phép khớp thì chưa phải là đã tìm thấy.

## Thẳng xuống, hay đi theo cái đuôi {#sec:pks-skim}

Một pic nhỏ trên đuôi có thể cắt theo ba cách, và @fig:pks-skim cho thấy ba cách ấy với cặp pic ở cuối kết quả in ra. Cứ sau $2\sigma$ thì cái đuôi còn lại $1/\mathrm{e}$, và pic nhỏ có diện tích bằng một phần hai mươi.

::: figure fig:pks-skim {fig=f5-06-skim-the-shoulder width=1}
Một pic nhỏ trên cái đuôi, cắt theo ba cách. Thẳng xuống từ thung lũng thì nó nhận 176 phần trăm. Kéo dài cái đuôi từ thung lũng thì được 62 phần trăm, còn kéo dài cái đuôi từ một chỗ trước khi pic nhỏ bắt đầu thì được 100.
:::

Cắt thẳng xuống thì thừa 76 phần trăm. Kéo dài cái đuôi là ý đúng, nhưng kéo từ đâu? Ở thung lũng, tín hiệu không chỉ có đuôi. Hơn một phần tư đã là của pic nhỏ. Cái đuôi vẽ qua điểm ấy thì cao quá, và mất 38 phần trăm. Nếu cái đuôi bắt đầu từ chỗ cách đỉnh nhỏ $4\sigma$ về phía trước, nơi tín hiệu hoàn toàn là đuôi, thì đáp án đúng đến một phần mười của một phần trăm. Trong một bản ghi thật, bạn không biết hình dạng của cái đuôi rõ đến thế. Nhưng thứ tự của ba cách thì vẫn vậy: trước hết hãy tìm chỗ mà pic bên cạnh đứng một mình.

::: figure fig:pks-check-valley {fig=f5-06-check-valley width=1}
Dùng cho phần tự kiểm tra: bốn cặp pic, cặp nào cũng cắt ở thung lũng.
:::

::: check chk:two-that-touch
1. Trong @fig:pks-check-valley, pic nhỏ nào có sai số lớn nhất, và sai về phía nào?
2. Hai pic bằng nhau có $R_\mathrm{s}$ = 0,75. Hai diện tích có được từ nhát cắt có đúng không? Vì sao?
3. Chuông thứ hai đến sau chuông thứ nhất $2\sigma$. Tín hiệu ở hai chỗ ấy là 50,0 và 50,0. Hai độ cao là bao nhiêu?
4. Một người bạn khớp năm cái chuông vào một cái gò chỉ có một đỉnh, rồi nói rằng có năm chất. Bạn hỏi gì?
:::
