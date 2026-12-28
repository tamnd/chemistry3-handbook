---
title: Những láng giềng ở xa
source: content/Q2-computational-chemistry/09-balls-and-springs/03-far-neighbours.md
source_hash: "475648d5"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử argon không có liên kết chung nào, vậy mà một cái hộp lạnh chứa chúng vẫn trở thành chất lỏng. Một mạch dài gập lại, và hai đầu của nó chạm nhau mà giữa chúng không có liên kết. Với những cặp như thế, trường lực cần một quy tắc chỉ hỏi một điều: hai nguyên tử cách nhau bao xa?

## Hai con số cho một cặp {#sec:spr-pair}

Tập P6 đã có quy tắc này cho argon, và ta dùng lại nó. Ở đó hai hằng số mang chỉ số p. Các chương trình và bài báo viết LJ, theo tên nhà vật lí Lennard-Jones, và từ đây ta cũng viết thế.

::: law law:spr-pair (Năng lượng của một cặp ở xa) {evidence=lab:spr-is-it-argon lean="none: một dạng được chọn, khớp với các giá trị đo được"}
Hai nguyên tử ở khoảng cách $r$, không có liên kết chung, có năng lượng
$$ u(r) = 4\varepsilon_\mathrm{LJ}\left[\left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{6}\right]. $$ {#eq:spr-pair}
*Cỡ* $\sigma_\mathrm{LJ}$ là khoảng cách mà ở đó năng lượng bằng không, và *độ sâu* $\varepsilon_\mathrm{LJ}$ cho biết điểm thấp nhất nằm dưới số không bao nhiêu. Nếu các nguyên tử mang điện tích, ta cộng thêm năng lượng của các điện tích.
:::

Với argon ta dùng các con số của Tập P6: cỡ là 0,3486 nm, và độ sâu là 118 K nhân $k_\mathrm{B}$, tức 0,981 kJ/mol cho một mol cặp. Chúng được khớp với áp suất của *chất khí* (@sec:vir-smooth). Điểm thấp nhất ở $\sqrt[6]2\,\sigma_\mathrm{LJ} = 0{,}391$ nm (@fig:spr-pair).

::: figure fig:spr-pair {fig=q2-09-pair-curve-with-names width=1}
Năng lượng của hai nguyên tử argon theo @eq:spr-pair, với hai con số của nó.
:::

Phía trong 0,35 nm đường cong là một bức tường. Phía ngoài nó là một sườn thoải, gần như hết ở 0,8 nm. Tại đó năng lượng chỉ còn 2,7 % của độ sâu. Vậy hai quả cầu chỉ cảm thấy nhau khi chúng ở gần.

```go file=examples/Q2/field/field.go region=pair
// Pair gives the energy of two atoms that share no bond. It is zero at r = size,
// and the lowest point is -depth.
func Pair(r, size, depth float64) float64 {
    s := math.Pow(size/r, 6)
    return 4 * depth * (s*s - s)
}
```

Đoạn mã lấy luỹ thừa sáu một lần rồi bình phương nó để có luỹ thừa mười hai. Phép bình phương ấy là lí do duy nhất cho con số 12. Luỹ thừa sáu của lực hút thì có một lí do trong vật lí, và Tập Q7 kể về nó. Với bức tường, đường cong dốc nào cũng dùng được.

## Những cặp nào được tính? {#sec:spr-which-pairs}

Trong argon, mọi cặp đều được tính. Trong một mạch thì làm thế là vô lí. Hai nguyên tử carbon liên kết với nhau cách nhau 0,15 nm, và @eq:spr-pair sẽ làm chúng bay khỏi nhau. Nhưng khoảng cách của chúng đã có một lò xo rồi. Hai đầu của một góc cũng vậy.

Vì thế trường lực bỏ qua những cặp có một hoặc hai liên kết ở giữa (@fig:spr-count-half). Có ba liên kết ở giữa thì hai nguyên tử là hai đầu của một góc xoắn, và các cosin đã giữ một phần năng lượng của chúng. Nhiều trường lực có tính một cặp như thế, nhưng chỉ tính một phần, chẳng hạn một nửa. Có từ bốn liên kết trở lên thì cặp được tính trọn vẹn.

::: figure fig:spr-count-half {fig=q2-09-one-two-three-four width=1}
Một mạch năm nguyên tử và các cặp của nguyên tử 1. Phần tính cho cặp 1 và 4 là lựa chọn của trường lực.
:::

Phần này là thêm một hằng số nữa thuộc về cái bảng. Các trường lực khác nhau chọn khác nhau. Đó là lí do thứ hai khiến bạn không được lấy phần xoắn từ trường lực này và các cặp từ trường lực kia.

## Đếm mỗi cặp một lần {#sec:spr-count}

::: example ex:spr-count-pairs (Một cái hộp có bao nhiêu cặp?)
Trong hộp có 108 quả cầu. Chúng có bao nhiêu cặp, và 10 000 nguyên tử có bao nhiêu?

Mỗi quả trong 108 quả cầu có thể ghép với 107 quả khác. Như thế được $108\times107 = 11\,556$. Nhưng bây giờ cặp gồm quả 3 và quả 8 bị đếm hai lần, một lần cho quả 3 và một lần cho quả 8. Vậy số cặp là một nửa của số ấy, 5778.

Với 10 000 nguyên tử là $10\,000\times9999/2 = 49\,995\,000$, khoảng 50 triệu.

*Nhìn lại.* Nhiều nguyên tử gấp một trăm thì nhiều cặp gấp mười nghìn. Vậy thời gian của một trường lực đơn giản, trường lực nhìn vào mọi cặp, tăng theo bình phương của số nguyên tử khi số ấy lớn. Nhưng phần lớn các cặp này ở rất xa nhau. Trong một chất lỏng có 21 nguyên tử trong 1 nm³, chỉ khoảng 46 nguyên tử nằm cách một nguyên tử cho trước không quá 0,8 nm. Một chương trình giữ danh sách những nguyên tử gần thì cần 230 000 cặp, chứ không phải 50 triệu.
:::

Trong một chương trình, việc đếm này là một dấu nhỏ. Vòng lặp chạy qua mọi $i$, và bên trong đó qua mọi $j$ *nhỏ hơn* $i$. Nếu nó chạy qua mọi $j$, mọi năng lượng lớn gấp đôi, và thoạt nhìn không có gì có vẻ sai.

## Các điện tích vươn xa {#sec:spr-charges}

Trong nước các nguyên tử không trung hoà. Nguyên tử oxygen giữ nhiều hơn phần electron của nó. Trường lực đặt một điện tích cố định lên mỗi nguyên tử, và hai điện tích có năng lượng Coulomb, $q_1q_2/(4\pi\varepsilon_0r)$. Với $r$ tính bằng pm và điện tích tính theo đơn vị của proton, nó bằng $138\,935\,q_1q_2/r$ kJ/mol.

@fig:spr-water có một mô hình nổi tiếng tên là TIP3P. Phân tử của nó cứng: không kéo giãn, không uốn. Nó chỉ có ba điện tích và một số hạng cặp, đặt ở nguyên tử oxygen. Bạn tính được moment lưỡng cực của nó. Theo trục giữa, hai nguyên tử hydrogen nằm trước nguyên tử oxygen $95{,}72\times\cos 52{,}26° = 58{,}6$ pm. Vậy moment là $2\times0{,}417\times58{,}6 = 48{,}9$ điện tích proton nhân pm, tức 2,35 D. Một phân tử tự do có 1,85 D.

::: figure fig:spr-water {fig=q2-09-charges-on-a-rigid-water width=1}
Bên trái: TIP3P, một phân tử nước gồm ba điện tích [@jorgensen1983] với các con số của [@lammpstip3p2026]. Bên phải: moment lưỡng cực mà các điện tích này tạo ra, và moment đo được của một phân tử trong pha khí [@cccbdb2022].
:::

Phép khớp này tồi sao? Không, nó được làm cho *chất lỏng*. Ở đó mỗi phân tử có những láng giềng kéo các electron của nó, và các điện tích của nó mạnh hơn trong pha khí. Một điện tích cố định không thể lớn lên khi láng giềng đến gần. Vì vậy những người làm mô hình đặt sẵn điện tích mạnh hơn ngay từ đầu. Cái giá là mô hình sai với một phân tử đứng một mình.

@fig:spr-far-pull cho thấy hai lực hút tắt dần khác nhau thế nào. Tăng khoảng cách lên gấp đôi thì phần hút của hai nguyên tử argon giảm còn một phần 64. Năng lượng của hai điện tích giảm còn một nửa. Ở 3,2 nm, hai điện tích 0,4 vẫn còn 7 kJ/mol. Các nguyên tử argon chỉ còn vài phần triệu. Vậy một chương trình được phép quên những nguyên tử argon cách 0,8 nm, nhưng *không* được làm thế với các điện tích. Các chương trình cho nước có những phép cộng đặc biệt cho việc này, và Tập Q5 giải thích chúng.

::: figure fig:spr-far-pull {fig=q2-09-far-pull-of-charges width=1}
Độ lớn của năng lượng theo khoảng cách: hai điện tích +0,4 và −0,4, và phần hút của hai nguyên tử argon. Cả hai trục đi theo luỹ thừa, nên mỗi bước sang phải tăng khoảng cách lên gấp đôi.
:::

```go file=examples/Q2/field/field.go region=charges
// Coulomb is the energy of two charges of a proton at 1 pm, in kJ/mol.
const Coulomb = 138935.458

// Charges gives the energy of two charges at the distance r.
func Charges(r, q1, q2 float64) float64 {
    return Coulomb * q1 * q2 / r
}
```

Nếu bạn đưa vào hàm này khoảng cách tính bằng nm, năng lượng ra lớn gấp một nghìn lần. Một lần nữa, không có gì trong công thức nói cho bạn biết điều đó.

::: check chk:spr-pairs
1. @fig:spr-check-pairs là butane với 14 nguyên tử của nó. Có bao nhiêu cặp nguyên tử? Bao nhiêu cặp bị bỏ qua vì có một hoặc hai liên kết ở giữa?
2. Ở khoảng cách nào một cặp nguyên tử argon không có lực, và ở khoảng cách nào nó không có năng lượng?
3. Hai nguyên tử mang điện tích +0,2 và −0,2 cách nhau 0,5 nm. Năng lượng của chúng lớn hơn hay nhỏ hơn độ sâu của cặp argon?
:::

::: figure fig:spr-check-pairs {fig=q2-09-check-count-the-pairs width=0.95}
Butane, vẽ phẳng, để đếm các cặp của nó.
:::
