---
title: Hai hàng vạch
source: content/Q2-computational-chemistry/10-spectra-from-a-file/01-two-rows-of-lines.md
source_hash: "a6f91e26"
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương trình đã làm xong formaldehyde. (Chất khí này độc và có thể gây ung thư [@nciformaldehyde2024].) Ta chỉ cần nó dưới dạng sáu con số, vì nó nhỏ và đã được đo kĩ. Ở cuối tệp có một cái bảng ngắn, và nó chẳng giống thứ gì bạn từng thấy ở một máy đo hồng ngoại. Đường cong đâu rồi?

## Trong tệp có gì {#sec:irn-file}

Với mỗi chuyển động trong đó các nguyên tử đung đưa so với nhau, tệp có hai con số. Số thứ nhất là *sóng*: chuyển động ấy đung đưa bao nhiêu lần, viết thành một số sóng tính bằng cm⁻¹. Chương trình có được nó từ các độ cong ở điểm thấp nhất và từ các khối lượng, như với hai quả cầu trên một lò xo (@sec:ifr-spring). Số thứ hai là *cường độ*: chuyển động ấy nhận vào bao nhiêu ánh sáng hồng ngoại.

| chuyển động | sóng tính được, cm⁻¹ | cường độ tính được, km/mol | cường độ đo được |
| --- | ---: | ---: | ---: |
| hai liên kết CH, một dài một ngắn | 2968,2 | 165,3 | 87,6 |
| hai liên kết CH, cùng nhau | 2917,0 | 56,3 | 75,5 |
| kéo giãn C=O | 1851,6 | 99,3 | 74,0 |
| hai H khép mở như cái kéo | 1561,7 | 6,4 | 11,2 |
| hai H lắc trong mặt phẳng | 1277,7 | 12,8 | 9,9 |
| hai H rời mặt phẳng | 1197,7 | 1,4 | 6,5 |

Table: Formaldehyde với B3LYP/6-31G*, lần chạy của chính chúng tôi, và các cường độ đo được của chất khí (Nakanaga và các đồng tác giả, 1982, lấy từ [@cccbdbmethanal2022]).

Có $3\times4-6 = 6$ chuyển động, nên có sáu hàng. Cái bảng không có đỉnh nào và không có hình dạng nào. Nó là một danh sách gồm sáu *vạch*.

Điều gì làm một vạch mạnh? Ánh sáng kéo các điện tích. Một chuyển động nhận ánh sáng khi moment lưỡng cực của phân tử thay đổi trong lúc các nguyên tử đung đưa (@sec:ifr-silent). Chương trình dời các nguyên tử đi một chút theo chuyển động ấy, rồi tính xem moment lưỡng cực thay đổi bao nhiêu. Cường độ là bình phương của sự thay đổi này, trong những đơn vị hợp ý một nhà hoá học. @fig:irn-strength có hai trong sáu chuyển động.

::: figure fig:irn-strength {fig=q2-10-strength-from-a-dipole width=1}
Hai chuyển động của formaldehyde, tính bằng B3LYP/6-31G*. Các mũi tên cho thấy các nguyên tử đi về đâu, được phóng to lên nhiều. Trái: liên kết C=O ngắn lại, nửa lần đung đưa sau thì nó dài ra, và điện tích ở oxygen đi theo. Phải: các nguyên tử hydrogen nhô lên khỏi mặt phẳng trong khi nguyên tử carbon chìm xuống một chút.
:::

Hãy so hai cột cuối của bảng. Nhìn chung thứ tự là đúng: ba dải mạnh thì mạnh, ba dải kia thì không. Từng con số riêng lẻ thì kém. Vạch mạnh nhất có 165 km/mol thay vì 88, và vạch yếu nhất có 1,4 thay vì 6,5. Cường độ khó tính hơn sóng, và cũng khó đo hơn: bài báo ghi độ không đảm bảo từ 5 đến 8 km/mol cho ba dải mạnh. Vậy hãy dùng cường độ cho câu hỏi "mạnh, vừa hay yếu?", và đừng tranh cãi về mười phần trăm.

## Từ các vạch đến một đường cong {#sec:irn-curve}

Một dải thật thì có bề rộng. Các phân tử quay, gặp nhau và nằm trong những khung cảnh khác nhau, và P5, Chương 10 kể mỗi điều ấy làm một vạch rộng ra thế nào. Tệp không biết gì về chuyện đó, vì nó chứa một phân tử đứng yên trong khoảng không. Muốn có một đường cong thì chính *bạn* phải cho mỗi vạch một bề rộng.

Cách thường dùng là đặt quanh mỗi vạch một hình chuông có hai chân dài, tất cả với cùng một bề rộng:

<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ \varepsilon(\tilde\nu) = \sum_k \frac{100}{\ln 10}\,\frac{2S_k}{\pi w}\,\frac{1}{1+\left(\dfrac{\tilde\nu-\omega_k}{w/2}\right)^2}. $$ {#eq:irn-curve}

Ở đây $\omega_k$ là sóng tính được của chuyển động $k$, và $S_k$ là cường độ của nó tính bằng km/mol. Bề rộng $w$ là bề rộng của một dải ở nửa chiều cao của nó, tính bằng cm⁻¹. Kết quả $\varepsilon$ là độ hấp thụ mol tính bằng L/(mol cm), con số bạn đã biết từ định luật Beer-Lambert. Thừa số $100/\ln10 = 43{,}43$ đổi đơn vị của cường độ thành đơn vị của $\varepsilon$.

::: example ex:irn-height (Một dải cao bao nhiêu?)
Cường độ đo được của dải C=O ở formaldehyde là 74,0 km/mol. Dải cao bao nhiêu với bề rộng 20 cm⁻¹, và cao bao nhiêu với 40?

<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
*Thay số vào.* Ở đỉnh thì $\tilde\nu = \omega_k$, và phân số cuối cùng của @eq:irn-curve bằng 1. Vậy
<!-- chb:allow U003 43.43 carries the units, as the text says -->
$$ \varepsilon_\mathrm{top} = \qty{43.43}{}\times\frac{2\times\qty{74.0}{}}{\pi\times20} = 102 \text{ L/(mol cm)}. $$

*Với bề rộng gấp đôi* thì chiều cao còn một nửa, 51 L/(mol cm).

*Nhìn lại.* Diện tích dưới dải vẫn như cũ. Vậy cường độ là của phân tử, còn chiều cao là của bề rộng mà bạn đã chọn. *Đừng bao giờ so một chiều cao tính được với một chiều cao đo được khi chưa so các bề rộng.*
:::

```go file=examples/Q2/spectrum/spectrum.go region=curve
// Line is one computed motion: its wavenumber in 1/cm and its strength in km/mol.
type Line struct{ Wave, Strength float64 }

// Curve gives the molar absorption in L/(mol cm) at the places at. Each line gets the
// same shape, with the full width at half height in 1/cm. You choose the width.
func Curve(lines []Line, factor, width float64, at []float64) []float64 {
    y := make([]float64, len(at))
    for i, v := range at {
        for _, l := range lines {
            d := (v - factor*l.Wave) / (width / 2)
            top := 100 / math.Ln10 * l.Strength / (math.Pi * width / 2)
            y[i] += top / (1 + d*d)
        }
    }
    return y
}
```

Đoạn chương trình có mỗi bước một dòng lệnh: vạch ở cách bao xa, đỉnh của nó cao bao nhiêu, ở khoảng cách này còn lại bao nhiêu. Con số `factor` dời mọi vạch cùng một lúc. Lúc này hãy để nó bằng 1. Mục 2 cần đến nó.

@fig:irn-lines-to-curve cho thấy bề rộng làm gì. Với 10 cm⁻¹ mỗi vạch có dải riêng. Với 100 cm⁻¹ hai vạch cạnh nhau hoà thành một, và một con mắt vội vàng đếm được bốn dải ở chỗ có sáu vạch.

::: figure fig:irn-lines-to-curve {fig=q2-10-lines-to-curve width=1 interactive=lines-to-curve}
Sáu vạch tính được của formaldehyde (B3LYP/6-31G*) và đường cong có được từ chúng với bề rộng 10 và 100 cm⁻¹. Trên trang web, bạn tự chọn bề rộng.
:::

## Những gì đã được đặt vào bằng tay? {#sec:irn-by-hand}

Một đường cong tính được trong bài báo trông giống một đường cong đo được. Có khi nó còn cùng màu. Trước khi so hai đường, hãy hỏi phần nào của nó đến từ phép tính (@fig:irn-put-in).

::: figure fig:irn-put-in {fig=q2-10-what-was-put-in width=1}
Trong một đường cong tính được, cái gì được tính, cái gì có người đã chọn, và cái gì còn thiếu.
:::

Trong thực tế, cột thứ ba là cột dài nhất. Có một mục xứng đáng có tên riêng.

::: law law:irn-no-band (Những dải mà không tệp nào thuộc loại này có) {evidence=xp:irn-bands-without-a-line lean="none: nó nói mô hình bỏ qua những gì"}
Chương trình coi thung lũng năng lượng là một cái bát hoàn hảo. Trong cái bát ấy, mỗi chuyển động đung đưa một mình, và ánh sáng chỉ đưa được nó lên một bậc. Vì vậy tệp không bao giờ có một dải hoạ âm, một tổng của hai chuyển động, hay một cặp dải đã chia nhau cường độ.
:::

Bạn đã biết cả ba từ P5: dải hoạ âm (@def:shk-overtone), dải tổng, và cặp Fermi (@def:nmd-fermi-pair). *Vì thế, một dải đo được mà không có vạch tính được tương ứng không phải là bằng chứng của tạp chất.* Dải yếu của acetone gần 3400 cm⁻¹ là một dải hoạ âm. Nó đứng ở khoảng gấp đôi dải C=O.

::: experiment xp:irn-bands-without-a-line (Một dải ở chỗ gấp đôi sóng)
Hudson và các đồng tác giả đo một màng acetone rắn ở gần 10 K [@hudson2018acetone]. Dải C=O của nó đứng ở 1712 cm⁻¹, với chiều cao 0,548. Một dải yếu, gọn, đứng ở 3400 cm⁻¹, với chiều cao 0,0071, tức là 1/77 của dải kia. Hai lần 1712 là 3424, vậy dải yếu nằm dưới chỗ gấp đôi 24 cm⁻¹. (Chúng tôi đọc các con số từ tệp số liệu của các tác giả, Q2/frozen-films.)
:::

## Một phân tử chỉ có một mình {#sec:irn-alone}

Mẫu là nửa kia của phép so sánh. Phân tử được tính không có hàng xóm. Hàng xóm làm thay đổi bao nhiêu? @fig:irn-gas-liquid cho những câu trả lời đo được.

::: figure fig:irn-gas-liquid {fig=q2-10-gas-against-liquid width=1}
Bốn dải đo được trong chất khí và trong chất lỏng [@shimanouchi1972]. Ba dải phía trên dời đi vài cm⁻¹ hoặc vài chục. Dải của liên kết O-H dời đi 353.
:::

Dải C=O của acetone đứng ở 1731 cm⁻¹ trong chất khí và ở 1710,5 trong chất lỏng. Đó là một phần trăm. Dải O-H của methanol tụt từ 3681 xuống 3328 cm⁻¹, và rộng ra gấp mấy lần. Lí do là liên kết hydrogen: nó kéo proton và làm liên kết riêng của proton mềm đi (@sec:ifr-crowd). (Methanol là chất độc, có thể gây mù và gây chết người [@njmethanol2016].)

Vì vậy một dải O-H tính cho một phân tử riêng lẻ thế nào cũng lệch khỏi dải của chất lỏng vài trăm cm⁻¹. Không phương pháp nào tốt hơn sửa được điều này. Sai số không nằm ở phương pháp mà nằm ở câu hỏi: bạn đã hỏi về một phân tử, còn mẫu là cả một đám đông.

::: check chk:irn-which-lines
Ba hàng các dải, đo trong chất khí [@shimanouchi1972]. Mỗi hàng có các dải trên 1300 cm⁻¹ có nhận ánh sáng hồng ngoại.

| hàng | các dải, cm⁻¹ |
| :-: | --- |
| A | 3681, 3000, 2960, 2844, 1477, 1455, 1345 |
| B | 2843, 2783, 1746, 1500 |
| C | 2985, 2896, 1469, 1379 |

1. Hàng nào là của ethane, hàng nào của methanol và hàng nào của formaldehyde?
2. Giả sử bạn đo ba chất ở dạng chất lỏng lạnh. Ở hàng nào có một dải dời đi xa nhất, và đó là dải nào?
3. Một người bạn cho bạn xem một đường cong tính được có các dải rộng 15 cm⁻¹. Chương trình đã tìm ra bề rộng ấy bằng cách nào?
:::
