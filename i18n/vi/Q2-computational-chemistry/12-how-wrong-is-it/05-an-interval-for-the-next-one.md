---
title: Một khoảng cho phân tử tiếp theo
source: content/Q2-computational-chemistry/12-how-wrong-is-it/05-an-interval-for-the-next-one.md
source_hash: "eb6929a8"
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi con số cho đến giờ đều nhìn về phía sau, về những phân tử mà ai đó đã đo. Nhưng bạn tính chính là vì chưa ai đo phân tử của bạn. Trong mục này bạn biến một danh sách sai số cũ thành một khoảng cho một phân tử mới, và bạn tìm xem một khoảng như thế thường đúng đến mức nào.

## Cái tiếp theo sẽ rơi vào đâu? {#sec:err-next-one}

Ngày nào bạn cũng đi cùng một chuyến xe buýt và ghi lại nó đến trễ bao nhiêu. Sau ba tuần, một người bạn hỏi: "Mai nó sẽ trễ bao nhiêu?" Bạn sẽ không trả lời bằng số trung bình rồi thôi. Bạn sẽ nói: "Tôi nghĩ là từ hai đến chín phút." Danh sách cho bạn biết điểm giữa ở đâu và khoảng phải rộng bao nhiêu.

Với một phương pháp, danh sách có các sai số $d_1 \dots d_n$. Hãy lấy trung bình và độ lệch chuẩn $s$ của chúng (@def:sca-standard-deviation). Sai số mới sẽ phân tán quanh điểm giữa, và chính điểm giữa cũng không được biết chính xác, vì nó chỉ đến từ $n$ trường hợp.

::: law law:err-next (Một khoảng cho sai số tiếp theo) {lean="none: một mệnh đề về một mô hình ngẫu nhiên, với một con số lấy từ bảng của Student"}
Cho $n$ sai số cũ và sai số mới được bốc từ cùng một cái túi, và cho cái túi ấy có dạng hình chuông. Khi đó trong 95 trên 100 trường hợp, sai số mới nằm trong
$$ \mathrm{ME} \;\pm\; t\, s\, \sqrt{1 + \frac1n} . $$ {#eq:err-next}
Thừa số $t$ là 2,6 khi $n = 6$; là 2,3 khi $n = 10$; là 2,1 khi $n = 15$ và là 2,0 khi có hơn 60 trường hợp.
:::

::: derivation der:err-next (Vì sao là một cộng một phần n) {lean="none: tổng của hai phương sai riêng rẽ, theo law:prp-squares"}
1. Sai số mới lệch khỏi điểm giữa của cái túi một bước ngẫu nhiên với phương sai $s^2$.
2. Trung bình của $n$ sai số cũ cũng lệch khỏi điểm giữa của cái túi. Phương sai của nó là $s^2/n$ (@law:sca-mean-of-many).
3. Hai bước này không liên quan gì đến nhau. Vậy phương sai của sai số mới, tính từ trung bình của các sai số cũ, là $s^2 + s^2/n = s^2(1 + 1/n)$.
4. Với một hình chuông, 95 trong 100 trường hợp nằm trong phạm vi hai độ lệch chuẩn. Thừa số $t$ lớn hơn một chút, vì $s$ cũng chỉ được biết từ $n$ trường hợp.
:::

Bây giờ hãy so sánh hai phần ở bước 3. Phần $s^2/n$ giảm khi danh sách dài ra. Phần $s^2$ thì ở lại. Một danh sách một triệu phân tử sẽ cho bạn biết sai số trung bình đến chữ số cuối cùng, và phân tử tiếp theo của bạn vẫn rơi vào chỗ của riêng nó.

::: example ex:err-next (Ethanol, như thể chưa ai đo nó)
*Chương trình cho −14,2 kJ/mol với ethanol. Chúng ta có sai số của 14 alcohol khác, với trung bình +5,98 và $s = 0{,}49$ kJ/mol. Chúng ta nói gì về ethanol?*

*Khoảng cho sai số.* Với 14 trường hợp, $t = 2{,}16$, nên $2{,}16 \times 0{,}49 \times \sqrt{1 + 1/14} = 1{,}10$. Sai số chắc sẽ là $+6{,}0 \pm 1{,}1$ kJ/mol.

*Khoảng cho năng lượng.* Sai số là số tính được trừ số đo được, nên ta trừ nó đi: $-14{,}2 - 6{,}0 = -20{,}2$, với $\pm 1{,}1$ kJ/mol.

*So sánh.* Bảng ghi −20,9 cho ethanol. Số ấy nằm bên trong. Không có danh sách thì chúng ta đã nói −14,2, và chẳng ai nhắc chúng ta.
:::

## Nó có đúng không? {#sec:err-does-it-hold}

Một khoảng là một lời hứa, và lời hứa thì kiểm tra được. Hãy lấy một phân tử ra khỏi danh sách, làm khoảng từ các phân tử còn lại, rồi xem phân tử vừa lấy ra có nằm bên trong không. Làm như vậy với từng phân tử rồi đếm.

```go file=examples/Q2/doubt/doubt.go region=leave
// Leave takes out one error after the other, makes the range from the others,
// and counts how often the range holds the one that was left out.
func Leave(d []float64, t float64) int {
    held := 0
    for i, e := range d {
        others := append(append([]float64{}, d[:i]...), d[i+1:]...)
        middle, half := Next(others, t)
        if math.Abs(e-middle) <= half {
            held++
        }
    }
    return held
}
```

::: figure fig:err-holds {fig=q2-12-interval-that-holds width=1}
Mỗi điểm là sai số của một phân tử. Thanh ở phía sau là khoảng mà các phân tử khác cùng loại cho nó. Bốn trong 74 phân tử nằm ngoài thanh của mình.
:::

Trong 74 khoảng có 70 khoảng đúng. Đó là 95 trong 100, đúng như đã hứa. Nếu dùng một khoảng chung cho cả danh sách, $+1{,}3 \pm 6{,}9$ kJ/mol, thì 73 trong 74 lần là đúng. Vậy cả hai đều trung thực. Nhưng với một alcohol, khoảng của riêng loại nó hẹp hơn sáu lần, và chỉ khoảng ấy mới có ích nhiều.

Hãy nhìn bốn phân tử rơi ra ngoài: pent-1-ene, hexylbenzene, decan-1-ol và decan-2-one. Ba phân tử trong số đó đứng ở cuối hay gần cuối dãy của mình, với những mạch dài nhất. Sai số trôi chậm theo chiều dài, và đến cuối dãy nó đã trôi ra khỏi thanh. Cái túi không còn là cái túi cũ nữa. Công thức không nhìn thấy điều đó. Đồ thị thì thấy.

Và bây giờ là lời cảnh báo. Hãy làm khoảng từ mười alkane, $+1{,}5 \pm 1{,}7$, rồi dùng nó cho các loại khác. Nó không đúng với alkene nào trong mười alkene và không đúng với alcohol nào trong 15 alcohol. Với các ester, nó đúng trong 3 trên 21 trường hợp. Công thức không làm gì sai. Chính chúng ta đã phá điều kiện đầu tiên của nó.

## Một thanh ngắn quá {#sec:err-short-bar}

Bạn sẽ thấy một thanh khác trong nhiều bài báo. Đó là $t\,s/\sqrt n$, độ không đảm bảo của sai số *trung bình*. Với danh sách của chúng ta, nó là ±0,8 kJ/mol, và "$1{,}3 \pm 0{,}8$" trông thật đẹp. Chuyện gì xảy ra nếu một người đọc coi đó là khoảng của phân tử tiếp theo?

::: figure fig:err-short-bar {fig=q2-12-error-mean-is-the-next width=1}
Một thanh sai, được vẽ có chủ ý. Dải hẹp là độ không đảm bảo của sai số trung bình, ±0,8 kJ/mol, và chỉ 17 trong 74 phân tử nằm trong đó. Dải rộng, ±6,9 kJ/mol, là dải đúng cho một phân tử mới. Ở đây nó chứa cả 74, vì phân tử nào cũng đã góp phần làm ra nó. Trong phép thử ở trên, từng phân tử lần lượt được bỏ ra, và ở đó 73 trong 74 lần là đúng.
:::

Khi đó người ấy sai ở 57 trong 74 phân tử. Thanh hẹp trong @fig:err-short-bar không phải là một lỗi tính toán. Nó trả lời một câu hỏi khác: "Chúng ta biết trung bình tốt đến đâu?" Vậy khi bạn đọc "x ± y", trước hết hãy hỏi y là gì.

::: figure fig:err-draw-again {fig=q2-12-draw-again width=1 interactive=draw-again}
Bốc lại: 1000 danh sách mới từ 74 sai số, và sai số tuyệt đối trung bình của mỗi danh sách. Thanh ngang chứa 950 danh sách ở giữa, từ 2,5 đến 3,5 kJ/mol. Trên màn hình, mỗi bước bốc thêm một danh sách.
:::

Việc bốc thăm ở @sec:err-how-many cũng vậy. Nếu bạn bốc các danh sách mới từ danh sách cũ (@def:cur-bootstrap), thì độ phân tán trong @fig:err-draw-again thuộc về *sai số tuyệt đối trung bình*. Nó nói rằng một danh sách 74 phân tử khác sẽ cho từ 2,5 đến 3,5 kJ/mol. Nó không nói rằng một phân tử sai nhiều nhất là 3,5. Khoảng cho phân tử tiếp theo đến từ hàm `Next`, và nó chỉ ngắn như thế này:

```go file=examples/Q2/doubt/doubt.go region=next
// Next gives the middle and the half width of a range for the error of a new molecule.
// The number t is Student's factor for len(d)-1 free distances.
func Next(d []float64, t float64) (middle, half float64) {
    mean, s := fit.Scatter(d)
    return mean, t * s * math.Sqrt(1+1/float64(len(d)))
}
```

## Thanh của một hiệu, thanh của một hằng số {#sec:err-bar-moves-on}

Năng lượng thường chỉ là một bước giữa chừng. Thanh sai số của nó sẽ thành gì?

*Trong một hiệu.* Bạn muốn biết một alcohol A ưa nước hơn một alcohol B bao nhiêu. Sai số trung bình của loại mất đi, vì cả hai đều có nó. Độ phân tán thì không. Theo @law:err-difference với $r = 0$ cho phần còn lại, nửa bề rộng của hiệu bằng $\sqrt2$ lần nửa bề rộng của một sai số riêng lẻ, $2{,}145 \times 0{,}512 \times \sqrt 2 = 1{,}55$ kJ/mol, tức là khoảng 1,6. Nếu hiệu tính được là 1,0 kJ/mol, bạn không nói được chất nào ưa nước hơn.

::: figure fig:err-difference-bar {fig=q2-12-error-bar-of-a-difference width=1}
Hai alcohol với thanh của chúng, và thanh của hiệu ở phía dưới. Thanh ấy vượt qua số không, nên thứ tự của hai chất còn bỏ ngỏ.
:::

*Trong một hằng số.* Hằng số cân bằng là $e^{-\Delta G/RT}$. Một sai số được cộng vào $\Delta G$ thì *nhân* vào hằng số. Ở 298 K, 4 kJ/mol là 5 lần, và 5,7 kJ/mol là mười lần.

::: figure fig:err-constant-bar {fig=q2-12-error-bar-in-a-constant width=1}
Sai số của một năng lượng Gibbs, viết thành số lần mà hằng số có thể sai, ở 298 K, với các luỹ thừa của mười. Ba điểm là ba con số bạn đã biết từ chương này.
:::

Người trong nghề thích nói rằng một phương pháp có "độ chính xác hoá học" nếu sai số của nó khoảng 1 kcal/mol, tức là 4,2 kJ/mol. Nghe tên thì tưởng như đến đó hoá học đã hài lòng. @fig:err-constant-bar cho thấy nó nghĩa là gì: hằng số có thể sai đến 5,4 lần.

## Một câu có năm phần {#sec:err-five-parts}

Bạn viết nó ra thế nào? Đây là một câu cho ethanol.

*Năng lượng Gibbs cho bước đi của ethanol từ pha khí vào nước là −20,2 ± 1,1 kJ/mol ở 298 K; khoảng này sẽ chứa giá trị đo được trong 95 trên 100 trường hợp; nó được tính bằng một trường lực và nước chuyển động; khoảng ấy đến từ sai số của 14 alcohol không phân nhánh khác, và trung bình +6,0 của chúng đã được trừ đi; và nó không nói gì về các loại phân tử khác.*

Câu này dài, và mỗi phần trả lời một câu hỏi của người đọc. *Bao nhiêu, với đơn vị và nhiệt độ nào? Dấu ± nghĩa là gì? Phương pháp nào? Từ danh sách nào? Nó dừng ở đâu?* Nếu bạn bỏ phần thứ hai, con số sau dấu ± chỉ còn là đồ trang trí.

::: check chk:err-interval
1. Trong @fig:err-what-is-y, năm bài báo viết "x ± y". Ở mỗi bài, y nghĩa là gì, và bạn dùng được cái nào cho một phân tử mới?
2. Một danh sách có sai số trung bình −2,0, $s = 1{,}5$ kJ/mol và $n = 10$. Một phân tử mới cùng loại có năng lượng tính được là −30,0 kJ/mol. Hãy viết ra khoảng.
3. Một đồng nghiệp mở rộng danh sách từ 10 lên 1000 phân tử cùng loại. Khoảng cho phân tử tiếp theo thay đổi thế nào?
4. Vì sao khoảng làm từ các alkane không đúng với các alcohol, dù mọi con số trong đó đều đúng?
:::

::: figure fig:err-what-is-y {fig=q2-12-check-what-does-y-mean width=1}
Năm lần "±", và năm ý nghĩa khác nhau.
:::
