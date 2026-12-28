---
title: Quá cao cùng một phần
source: content/Q2-computational-chemistry/10-spectra-from-a-file/02-too-high-by-the-same-part.md
source_hash: "4e34d974"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước Mục 1 bạn đã viết ra một phỏng đoán: quá cao hay quá thấp, và cùng một số cm⁻¹ hay cùng một phần? Bây giờ hãy đặt sáu vạch của formaldehyde cạnh sáu dải của chất khí.

## Mọi vạch đều lệch về cùng một phía {#sec:irn-too-high}

| đo trong chất khí | HF | B3LYP | PBE |
| ---: | ---: | ---: | ---: |
| 2843 | 3233 | 2968,2 | 2855 |
| 2782,5 | 3161 | 2917,0 | 2819 |
| 1746 | 2027 | 1851,6 | 1800 |
| 1500 | 1679 | 1561,7 | 1517 |
| 1249 | 1383 | 1277,7 | 1238 |
| 1167 | 1336 | 1197,7 | 1152 |

Table: Sáu sóng của formaldehyde tính bằng cm⁻¹. Các dải đo được lấy từ [@shimanouchi1972]. Các sóng với B3LYP là lần chạy của chính chúng tôi, các sóng với HF và PBE do người khác tính [@cccbdbwaves2022]. Tất cả đều dùng bộ 6-31G*, và mỗi sóng ứng với điểm thấp nhất của chính phương pháp ấy.

Trước hết hãy đi xuống theo cột B3LYP. Con số nào cũng quá cao. Độ lệch khoảng 30 cm⁻¹ ở hai dải thấp nhất và 135 ở một trong những dải cao nhất, nên nó không phải cùng một con số. Hãy thử chia: mỗi sóng tính được cao hơn từ 2,3 đến 6,0 %. Như thế gần với một con số duy nhất hơn nhiều, dù chưa phải là một con số.

Hartree-Fock có cùng quy luật, nhưng lớn hơn: cao hơn từ 134 đến 390 cm⁻¹, tức là từ 11 đến 16 %. PBE thì khác. Các sóng của nó lệch từ $-1{,}3$ đến $+3{,}1$ %, và hai sóng thấp nhất lại quá *thấp*. @fig:irn-over-measured cho thấy cả ba phương pháp.

::: figure fig:irn-over-measured {fig=q2-10-computed-over-measured width=1}
Sóng tính được theo dải đo được, cho sáu chuyển động của formaldehyde, với ba phương pháp và bộ 6-31G*. Trên đường nét đứt thì hai bên bằng nhau. Vòng tròn: lần chạy của chính chúng tôi. Tam giác: do người khác tính [@cccbdbwaves2022]. Mỗi đường liền đi qua số không và khớp tốt nhất với sáu điểm của nó.
:::

Các điểm của mỗi phương pháp nằm gần một đường thẳng đi qua số không. Đường của Hartree-Fock dốc nhất. Có phải chỉ formaldehyde mới thế không? Với nhiều phân tử, các sóng của Hartree-Fock với bộ này cao hơn khoảng 11 %, của B3LYP khoảng 4 %, và của PBE từ 1 đến 2 % [@cccbdbscale2022].

Có tin được các sóng của người khác không? Chúng tôi đã làm một phép thử. Cùng nguồn ấy cũng có formaldehyde với B3LYP/6-31G*, và sáu sóng của nó lệch khỏi sáu sóng của chúng tôi nhiều nhất là 2,3 cm⁻¹. Hai chương trình khác nhau, và hai chuyến đi xuống dốc cũng kết thúc ở hai điểm khác nhau.

## Một con số cho mọi vạch {#sec:irn-factor}

Nếu mọi vạch đều quá cao cùng một phần, thì một con số có thể kéo tất cả xuống.

::: definition def:irn-scale (Hệ số hiệu chỉnh) {concept=scale-factor lean="none: một quy tắc kinh nghiệm được khớp với các dải đo được"}
Một **hệ số hiệu chỉnh** $f$ thuộc về một phương pháp và một bộ hàm. Nó biến một sóng tính được $\omega$ thành một dự báo cho dải:
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ \tilde\nu_\mathrm{band} \approx f\,\omega . $$ {#eq:irn-scale}
:::

Số $f$ nào là tốt nhất? Mỗi dải $i$ có một độ lệch $\tilde\nu_i - f\omega_i$. Như trong @def:cur-sum-of-squares, ta muốn tổng các bình phương của độ lệch càng nhỏ càng tốt.

::: derivation der:irn-best-factor (Hệ số tốt nhất) {lean="none: điểm thấp nhất của một parabol, hai dòng đại số"}
Gọi tổng các bình phương là $S$. Nhân ra:
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ S(f) = \sum_i(\tilde\nu_i - f\omega_i)^2 = \sum_i\tilde\nu_i^2 - 2f\sum_i\tilde\nu_i\omega_i + f^2\sum_i\omega_i^2 . $$
Đây là một parabol theo $f$, mở lên trên. Độ dốc của nó là $-2\sum\tilde\nu_i\omega_i + 2f\sum\omega_i^2$. Ở điểm thấp nhất độ dốc bằng không, nên
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ f = \frac{\sum_i\tilde\nu_i\,\omega_i}{\sum_i\omega_i^2} . $$ {#eq:irn-best-factor}
:::

Ở đây một sóng cao có trọng lượng hơn một sóng thấp, vì độ lệch của nó tính bằng cm⁻¹ lớn hơn. Hãy nhớ điều này khi bạn quan tâm đến các sóng thấp.

::: example ex:irn-formaldehyde (Sáu dải, một hệ số)
Hệ số tốt nhất cho B3LYP/6-31G* và sáu dải trong bảng là bao nhiêu?

*Hai tổng.* Ở trên: $2843\times2968{,}2 + 2782{,}5\times2917{,}0 + \ldots = 25{,}124$ triệu. Ở dưới: $2968{,}2^2 + 2917{,}0^2 + \ldots = 26{,}253$ triệu. Vậy $f = 0{,}957$.

*Còn lại gì?* Nhân mỗi sóng với $f$ rồi so lại. Bây giờ các độ lệch là 2, $-9$, $-26$, 6, 26 và 21 cm⁻¹, từ dải cao nhất đến dải thấp nhất. Trước đó, độ lệch lớn nhất là 135.

*Nhìn lại.* Một con số đã sửa được sáu con số, nhưng không sửa đến tận cùng. Với Hartree-Fock, hai tổng như thế cho $f = 0{,}880$, và với PBE thì $f = 0{,}991$.
:::

```go file=examples/Q2/spectrum/spectrum.go region=factor
// BestFactor gives the factor f with the smallest sum of squares of band - f*computed.
func BestFactor(bands, computed []float64) float64 {
    var above, below float64
    for i, w := range computed {
        above += bands[i] * w
        below += w * w
    }
    return above / below
}
```

Trên trang web của sách, @fig:irn-one-factor có một con trượt cho $f$. Hãy kéo nó từ 1 xuống và xem cả sáu vạch đi sang phải, các vạch cao nhanh hơn các vạch thấp.

::: figure fig:irn-one-factor {fig=q2-10-one-factor-moves-all width=1 interactive=one-factor-moves-all}
Sáu dải đo được của formaldehyde, và các vạch của B3LYP/6-31G* trước và sau khi nhân với hệ số 0,957.
:::

## Hai sai số trong một con số {#sec:irn-two-gaps}

Vì sao chỉ một con số lại làm tốt đến thế? Hệ số giấu hai sai số, và chỉ một trong hai là của phương pháp.

*Phương pháp làm thung lũng quá hẹp.* Với Hartree-Fock, hai electron của một liên kết ngồi ở cùng một nguyên tử trong một nửa số lần nhìn, dù hai nguyên tử ở xa nhau đến đâu (@sec:pic-half-and-half). Khi liên kết dài ra, điều này tốn năng lượng ngày càng nhiều. Vì vậy sườn thung lũng của nó quá dốc, và độ cong quá lớn.

*Thung lũng không phải là cái bát.* Sóng tính được $\omega$ đến từ độ cong ở điểm thấp nhất. Dải đo được là một bậc từ mức thấp nhất đến mức kế tiếp. Trong một thung lũng thật, càng lên cao càng rộng, bậc này ngắn hơn (@sec:shk-shorter-steps). Dù có một phương pháp hoàn hảo thì vẫn thế.

Với hydrogen chloride, ta tách được hai phần, vì độ cong thật đã biết từ nhiều vạch đo được của nó (@fig:irn-two-gaps). (Chất khí này làm bỏng mắt, da và phổi [@pubchem2026].)

::: figure fig:irn-two-gaps {fig=q2-10-two-gaps-one-factor width=1}
Hydrogen chloride. Độ cong thật ở điểm thấp nhất cho 2991 cm⁻¹ [@huberherzberg2026], còn dải đứng ở 2886 [@exomolhcl]. HF/6-31G* cho 3186 và B3LYP/6-31G* cho 2935, cả hai do người khác tính [@cccbdbwaves2022].
:::

Trước hết là hình dạng của thung lũng. Tỉ số của 2886 và 2991 là 0,965. Vậy với liên kết này, ngay cả một độ cong hoàn hảo cũng cần hệ số 0,965. Bây giờ đến phương pháp. Hartree-Fock cho 3186, cao hơn độ cong thật 195 cm⁻¹. Thung lũng của nó quá hẹp, như đã nói. Hai sai số cộng lại thành 300 cm⁻¹.

B3LYP cho 2935. Số này *thấp hơn* độ cong thật 56, nên ở đây thung lũng của phương pháp hơi quá rộng. Nhưng nó vẫn cao hơn dải 49. Hai sai số ngược dấu nhau, và một phần của sai số này che đi sai số kia.

Vậy hệ số 1 không phải là dấu hiệu của một phương pháp hoàn hảo. Phương pháp hoàn hảo cho đúng độ cong, và các vạch của nó vẫn cao hơn các dải vài phần trăm. Khi một phương pháp rẻ có hệ số gần 1 thì hai sai số đang triệt tiêu nhau. PBE với 0,991 là một trường hợp như thế.

Giờ hãy trở lại sáu dải của formaldehyde. @fig:irn-misfit cho thấy điều mà không một hệ số nào sửa được.

::: figure fig:irn-misfit {fig=q2-10-misfit-after-the-factor width=1}
Phần còn lại sau hệ số tốt nhất cho formaldehyde, từng dải một: dải đo được trừ đi sóng đã nhân hệ số, cho ba phương pháp với bộ 6-31G*. Mỗi phương pháp có hệ số riêng.
:::

Với B3LYP, sóng của kéo giãn C=O quá cao 6,0 %, còn hai chuyển động thấp nhất chỉ quá cao 2,6 và 2,3 %. Một hệ số chung phải nằm ở giữa. Vì vậy nó lấy đi quá ít ở C=O và quá nhiều ở hai chuyển động kia. Không một hệ số nào sửa được điều này. Hai phương pháp còn lại có cùng chỗ yếu ấy: cả hai đều còn 37 cm⁻¹ ở C=O. Và hãy nhìn chiều cao của các cột. Trước khi có hệ số, Hartree-Fock sai gấp ba B3LYP. Sau đó, các độ lệch lớn nhất là 37, 26 và 37 cm⁻¹. *Một hệ số xấu không phải là dấu hiệu xấu. Điều đáng kể là phần còn lại.* Ở @exr:irn-high-and-low bạn thử với hai hệ số.

## Được dùng hệ số của ai? {#sec:irn-whose-factor}

Trong ví dụ, chúng tôi khớp hệ số với chính sáu dải mà sau đó chúng tôi đem so. Đó là một cách ngay thẳng để thấy quy luật, nhưng không phải là dự báo. Với một phân tử chưa biết thì bạn không có dải nào để khớp. Vì vậy bạn lấy một hệ số mà ai đó đã khớp với những phân tử *khác*, cùng phương pháp và cùng bộ hàm. @fig:irn-factors có tám hệ số như thế.

::: figure fig:irn-factors {fig=q2-10-factors-in-a-table width=1}
Hệ số cho tám cặp gồm một phương pháp và một bộ hàm [@cccbdbscale2022]. Với hệ số 1 (nét đứt) thì không có gì thay đổi.
:::

::: example ex:irn-factor (Một kéo giãn ở 2000)
Ba chương trình cho một sóng tính được là 2000 cm⁻¹, một với HF, một với B3LYP, một với PBE, tất cả với 6-31G*. Bạn chờ dải ở đâu?

Với các hệ số ở @fig:irn-factors: ở $0{,}899\times2000 = 1798$, ở $0{,}960\times2000 = 1920$, và ở $0{,}986\times2000 = 1972$ cm⁻¹.

*Nhìn lại.* Cùng một con số trong tệp có nghĩa là ba dải khác nhau. *Một sóng không kèm tên phương pháp thì chẳng có giá trị gì.*
:::

::: example ex:irn-spread (Dự báo chắc đến mức nào?)
Giả sử hệ số 0,960 có độ phân tán 2 %, tức là với phân tử của bạn nó cũng có thể là 0,98 hoặc 0,94. Một dải có thể cách dự báo của nó bao xa?

Ở 1700 cm⁻¹ thì hai phần trăm là 34 cm⁻¹. Ở 3000 là 60, và ở 700 chỉ là 14.

*Nhìn lại.* Đừng viết một sóng đã nhân hệ số kèm chữ số thập phân. Và đừng gọi độ lệch 30 cm⁻¹ ở 1700 là một sai lầm của cấu trúc.
:::

Bây giờ là một dự báo thật. Hệ số 0,960 đã được khớp với nhiều phân tử, và ta dùng nó cho một vạch. Sóng C=O của formaldehyde là 1851,6 cm⁻¹, nên dự báo là $0{,}960\times1851{,}6 = 1778$. Dải đứng ở 1746. Dự báo lệch 32 cm⁻¹, tức là 1,8 %. Không có hệ số thì độ lệch là 106.

::: check chk:irn-factor
Lấy cột B3LYP trong bảng ở đầu mục này.

1. Tính tỉ số giữa dải và sóng cho từng hàng. Hai hàng nào xa 0,960 nhất, và về phía nào?
2. Một tệp đã mất trang đầu. Các sóng của nó cần một hệ số khoảng 0,90. Nó có thể thuộc phương pháp nào trong @fig:irn-factors?
3. Một người bạn khớp một hệ số với hàng C=O, rồi chỉ dùng nó cho đúng hàng ấy. Anh ấy đã chứng tỏ được điều gì?
:::
