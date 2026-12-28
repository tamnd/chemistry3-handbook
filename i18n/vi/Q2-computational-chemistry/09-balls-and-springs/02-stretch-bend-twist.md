---
title: Kéo giãn, uốn, xoắn
source: content/Q2-computational-chemistry/09-balls-and-springs/02-stretch-bend-twist.md
source_hash: "a6bdb89f"
translator: agent:vi-2026-12
reviewed_by: ""
---

Butane có 14 nguyên tử, nên năng lượng của nó phụ thuộc vào 36 con số. Không ai vẽ được một đường cong theo 36 con số. Nhưng nhà hoá học đâu nhìn vào 36 con số. Nhà hoá học nhìn các liên kết, các góc giữa những liên kết, và các liên kết quay được. Ta có thể cho mỗi thứ một đường cong nhỏ riêng rồi cộng lại không?

Đó là kế hoạch của gần như mọi trường lực (@fig:spr-terms-butane). Nó là một kế hoạch, không phải một định luật tự nhiên. Ta thử nó trên các phân tử nhỏ, từng số hạng một. Trong mục này ta lấy ba số hạng đầu, còn các cặp ở xa nhau thì đến ở mục sau.

::: figure fig:spr-terms-butane {fig=q2-09-terms-on-one-molecule width=1}
Bốn loại số hạng trong một hình dạng của butane: kéo giãn một liên kết, uốn một góc, xoắn quanh một liên kết, và một cặp nguyên tử không có liên kết chung. Hai nguyên tử hydrogen của cặp này cách nhau 232 pm. Hình dạng được tính bằng GFN2-xTB.
:::

## Một lò xo cho một liên kết {#sec:spr-stretch}

Hãy lấy ethane, giữ hai nguyên tử carbon ở một khoảng cách nào đó, và để chương trình tìm chỗ tốt nhất cho phần còn lại. Làm thế với nhiều khoảng cách. Kết quả là một đường cong có thung lũng ở 152 pm (@fig:spr-spring-under).

::: figure fig:spr-spring-under {fig=q2-09-spring-under-the-curve width=1}
Năng lượng của ethane theo độ dài liên kết CC. Vòng tròn rỗng: tính bằng GFN2-xTB. Đường: lò xo khớp tốt nhất bên trong dải đỏ, cách điểm thấp nhất không quá 6 pm.
:::

Mọi thung lũng trơn đều là một parabol ở gần đáy (@sec:apx-bond). Vậy ở gần đáy ta viết $k_r(r - r_0)^2$. Ở đây $r_0$ là độ dài lúc nghỉ, và $k_r$ cho biết liên kết cứng đến đâu. Phép khớp tốt nhất có $r_0 = 152{,}3$ pm và $k_r = 0{,}131$ kJ/mol cho mỗi picomet vuông.

Nó tốt đến đâu? Ở 158 pm bạn không thấy khác biệt. Ở 183 pm lò xo nói 123 kJ/mol, còn đường cong tính được là 82. *Lò xo được khớp với đáy của thung lũng, còn hai vách thì không tham gia vào đó.* Ta sẽ trở lại điều này ở Mục 4.

Với một góc cũng làm như thế. Cho góc của ba nguyên tử carbon trong propane, phép khớp tốt nhất có $\theta_0 = 111{,}8°$ và $k_\theta = 0{,}0935$ kJ/mol cho mỗi độ bình phương.

@fig:spr-scale đặt ba chuyển động cạnh nhau, mỗi thứ được tiêu cùng một năng lượng. Với 10 kJ/mol, một liên kết dài thêm 9 pm, tức là 6 % độ dài của nó. Một góc mở thêm 10°. Một phần xoắn đi được 49°, gần hết quãng lên đỉnh đồi của nó. Vậy liên kết thì cứng, góc mềm hơn, còn xoắn thì mềm. *Hình dạng của một phân tử phần lớn là chuyện của các góc xoắn.*

::: figure fig:spr-scale {fig=q2-09-stretch-bend-twist-scale width=1}
10 kJ/mol làm được gì. Bên trái: liên kết CC của ethane. Ở giữa: góc CCC của propane. Bên phải: phần xoắn của ethane. Các hằng số được khớp với những điểm của chúng tôi từ GFN2-xTB.
:::

::: remark rem:spr-half (Đằng trước có một nửa không?)
Có chương trình viết $k_r(r-r_0)^2$, có chương trình viết $\tfrac12k_r(r-r_0)^2$. $k_r$ thứ nhất bằng một nửa $k_r$ thứ hai. Nếu bạn chép một hằng số từ chương trình này sang chương trình kia, mọi liên kết sẽ cứng gấp đôi hoặc mềm gấp đôi, và không chương trình nào phàn nàn. Hãy nhìn công thức trước khi chép con số. Trong chương này không có một nửa đứng trước các lò xo.
:::

Trong Go, hai lò xo là hai dòng. Đơn vị của $k_r$ viết ở phần chú thích, vì một hàm không kiểm tra được nó.

```go file=examples/Q2/field/field.go region=spring
// Stretch gives the energy of a bond with the length r. The spring rests at r0,
// and k is in kJ/(mol pm²).
func Stretch(r, r0, k float64) float64 {
    return k * (r - r0) * (r - r0)
}

// Bend gives the energy of an angle. k is in kJ/(mol degree²).
func Bend(angle, angle0, k float64) float64 {
    return k * (angle - angle0) * (angle - angle0)
}
```

Toàn bộ chương trình nằm trong thư mục `examples/Q2/field` của kho mã nguồn của sách này. Bạn không cần đến nó để đọc tiếp. Mọi con số trong mục này đều tính được bằng máy tính bỏ túi.

## Ba cosin cho một góc xoắn {#sec:spr-twist}

Lò xo không dùng được cho phần xoắn. Nếu bạn quay một đầu của butane đi 360°, bạn lại ở chỗ ban đầu, và năng lượng phải như trước. Vậy đường cong phải lặp lại. Những đường cong lặp lại đơn giản nhất là các cosin.

Một cosin có một ngọn đồi trong cả vòng, một cosin có hai, một cosin có ba: mỗi cái nhận một chiều cao $V_1$, $V_2$ hoặc $V_3$. Ta viết $\varphi$ cho góc giữa hai đầu, như ở Tập O1. Nó bằng 180° ở dạng anti.

$$ E_\mathrm{twist} = \tfrac12V_1(1+\cos\varphi) + \tfrac12V_2(1-\cos2\varphi) + \tfrac12V_3(1+\cos3\varphi). $$ {#eq:spr-twist}

Các dấu được chọn để mỗi phần bằng không ở 180° (@fig:spr-three-cosines). Thừa số ½ làm cho mỗi $V$ đúng bằng chiều cao trọn vẹn của các ngọn đồi.

::: figure fig:spr-three-cosines {fig=q2-09-twist-from-three-cosines width=1}
Ba phần của @eq:spr-twist và tổng của chúng. Các chiều cao là những con số ta tìm được cho butane trong mục này.
:::

Ba chiều cao có theo được đường cong của một phân tử thật không? Hãy lấy butane và chương trình GFN2-xTB. Bạn làm phép khớp này bằng bút chì được.

::: example ex:spr-butane-by-terms (Ba chiều cao từ ba điểm)
GFN2-xTB cho các năng lượng sau, tính từ dạng anti: 20,69 kJ/mol ở 0°, 2,87 ở 60° và 10,74 ở 120°. Ba chiều cao nào khớp?

*Đặt các góc vào.* Ở 0° các cosin là 1, 1 và 1. Phần thứ hai biến mất, còn hai phần kia thì trọn vẹn. Ở 60° chúng là ½, −½ và −1. Ở 120° chúng là −½, −½ và 1. Vậy
<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
$$ V_1 + V_3 = \qty{20.69}{}, \qquad \tfrac34V_1 + \tfrac34V_2 = \qty{2.87}{}, \qquad \tfrac14V_1 + \tfrac34V_2 + V_3 = \qty{10.74}{} . $$

<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
*Giải.* Phương trình thứ hai cho $V_2 = 3{,}83 - V_1$, và phương trình thứ nhất cho $V_3 = 20{,}69 - V_1$. Đặt cả hai vào phương trình thứ ba: $\tfrac14V_1 + 2{,}87 - \tfrac34V_1 + 20{,}69 - V_1 = 10{,}74$. Vậy $1{,}5\,V_1 = 12{,}82$, và
<!-- chb:allow U003 the numbers are in kJ/mol, as the first line of the example says -->
$$ V_1 = \qty{8.55}{}, \qquad V_2 = \qty{-4.72}{}, \qquad V_3 = \qty{12.14}{} \text{ kJ/mol}. $$

*Nhìn lại.* Ba con số thì bao giờ cũng đi qua được ba điểm, nên đây chưa phải là phép thử. Hãy thử một góc mà ta chưa dùng. Ở 90° các cosin là 0, −1 và 0, và @eq:spr-twist cho $4{,}27 - 4{,}72 + 6{,}07 = 5{,}62$ kJ/mol. Chương trình cho 5,41. Sai số là 0,2 kJ/mol, và ta đã không đưa điểm này vào.
:::

Một máy tính lấy cả bảy điểm từ 0° đến 180°, cách nhau 30°, với cùng trọng số. Khi đó các chiều cao là 8,21, −4,72 và 12,17 kJ/mol, và căn của trung bình bình phương các sai số là 0,26 kJ/mol (@fig:spr-fit). Với những điểm ở góc khác, bạn được những chữ số cuối khác. Vậy một báo cáo phải nói đã đưa những điểm nào vào.

::: figure fig:spr-fit {fig=q2-09-fit-the-twist width=1 interactive=fit-the-twist}
Bảy điểm của butane, tính bằng GFN2-xTB, và ba cosin tốt nhất đi qua chúng. Trên trang web, bạn tự đặt ba chiều cao và nhìn phần dư.
:::

```go file=examples/Q2/field/field.go region=twist
// Twist gives the energy of a turn about a bond. V has the three heights in kJ/mol.
// The turn is 180 degrees when the two ends point away from each other.
func Twist(angle float64, V [3]float64) float64 {
    a := angle * math.Pi / 180
    return V[0]/2*(1+math.Cos(a)) +
        V[1]/2*(1-math.Cos(2*a)) +
        V[2]/2*(1+math.Cos(3*a))
}
```

Đoạn mã là @eq:spr-twist, đúng từng chữ. Dòng đầu đổi độ sang đơn vị mà `math.Cos` cần. Quên nó thì bạn được một đường cong trông rất ổn mà các ngọn đồi nằm sai chỗ.

## Cả tổng {#sec:spr-sum}

::: law law:spr-terms (Năng lượng của một trường lực) {lean="none: một dạng được chọn, không phải một phát biểu suy ra từ phát biểu khác"}
Với một mol của một phân tử,
<!-- chb:allow U004 the argument of the cosine ends before the bracket -->
$$ E = \sum_\text{liên kết}k_r(r-r_0)^2 + \sum_\text{góc}k_\theta(\theta-\theta_0)^2 + \sum_\text{góc xoắn}\sum_{n=1}^{3}\tfrac12V_n(1\pm\cos n\varphi) + N_\mathrm{A}\sum_{i<j}u_{ij}. $$ {#eq:spr-terms}
Tổng cuối đi qua các cặp nguyên tử không phải là láng giềng gần trong phân tử. Mục 3 nói $u_{ij}$ là gì và những cặp nào được tính. Mỗi loại liên kết, góc và góc xoắn có các hằng số riêng.
:::

Đây là dạng nhỏ nhất đang được dùng. MMFF94 có bảy tổng [@tosco2014]. Bốn tổng đầu cùng loại với của ta, vài tổng có thêm số hạng trong công thức. Một tổng nữa ghép phần kéo giãn của một liên kết với phần uốn bên cạnh nó, một tổng giữ cho các nguyên tử phẳng được phẳng, và tổng cuối dành cho các điện tích.

## Số hạng không phải là đồ vật {#sec:spr-left}

Trong @eq:spr-terms có một cái bẫy. Ở @ex:spr-butane-by-terms ta đã giao *cả* đường cong của butane cho ba cosin. Nhưng khi butane quay, các nhóm ở hai đầu đến gần nhau. Các cặp ở xa đẩy nhau, và các góc mở ra. Những số hạng này đã có năng lượng rồi. Nếu ta cộng trọn ba cosin vào, ta đếm cùng một lực đẩy hai lần.

Vì vậy những người làm trường lực đi theo cách khác. Trước hết họ cộng tất cả các số hạng khác ở từng góc. Rồi họ hỏi còn thiếu gì, và chỉ phần dư ấy được giao cho các cosin (@fig:spr-left).

::: figure fig:spr-left {fig=q2-09-what-is-left-for-the-twist width=1}
Butane. Vòng tròn rỗng: cả đường cong theo GFN2-xTB. Ô vuông: các lò xo và các cặp ở xa của MMFF94. Đường đỏ là hiệu số, phần mà số hạng xoắn phải góp vào.
:::

Phần dư là một đường cong khác, với những chiều cao khác. Ở 60° nó còn nằm dưới số không. *Vậy hằng số của một góc xoắn thuộc về trường lực của nó. Nó không phải là một tính chất của liên kết.* Lấy phần xoắn của trường lực này và các cặp của trường lực kia thì bạn có một tổng chưa ai thử bao giờ.

::: example ex:spr-read-terms (Butane, từng số hạng một)
Đây là tổng của MMFF94 cho butane, luôn trừ đi giá trị của dạng anti, tính bằng kJ/mol.

| góc | kéo giãn | uốn | ghép | xoắn | cặp ở xa | tổng |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0° | 0,4 | 9,8 | 0,4 | 6,9 | 4,2 | 21,8 |
| 60° | 0,1 | 3,1 | 0,2 | −0,3 | 0,4 | 3,5 |
| 120° | 0,3 | 1,1 | 0,1 | 12,0 | 3,1 | 16,6 |

Table: Ba hình dạng của butane theo MMFF94, cùng các phần của tổng.

Thứ gì trả tiền cho mỗi hình dạng? Ở 120° là phần xoắn. Ở 0° phần lớn nhất là *phần uốn*. Hai đầu vướng nhau, nên phân tử mở các góc của mình ra, và việc này tốn 9,8 kJ/mol. Lực đẩy còn lại chỉ tốn 4,2 (@fig:spr-by-terms).

*Nhìn lại.* Vậy ngọn đồi ở 0° *là* một phép uốn sao? Không. Một trường lực khác với những hằng số khác có thể chia cùng ngọn đồi ấy theo cách khác. Tổng thì so được với một phép đo. Một phần thì không.
:::

::: figure fig:spr-by-terms {fig=q2-09-energy-by-terms width=1}
Cùng những con số ấy, vẽ thành các cột chồng, tính bằng MMFF94. Ở 60° phần xoắn nằm dưới số không một chút.
:::

::: check chk:spr-which-term
1. @fig:spr-check-term có ba phân tử ở những hình dạng khác thường. Trong mỗi phân tử, số hạng nào của @eq:spr-terms lớn?
2. Các chiều cao của một góc xoắn là $V_1 = V_2 = 0$ và $V_3 = 12$ kJ/mol. Các thung lũng ở đâu, và đi từ thung lũng này sang thung lũng kế tiếp thì phải lên cao bao nhiêu?
3. Một cô bạn khớp $V_1$, $V_2$ và $V_3$ với đường cong của butane rồi thêm chúng vào một trường lực đã có sẵn các cặp ở xa. Cái gì sẽ sai?
:::

::: figure fig:spr-check-term {fig=q2-09-check-which-term width=1}
Ba phân tử, hình vẽ. A là ethane, B là propane và C là butane.
:::
