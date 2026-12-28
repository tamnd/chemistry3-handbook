---
title: Trở lại với hydrogen iodide
source: content/P6-statistical-thermodynamics/14-rates-from-counting/04-hydrogen-iodide-again.md
source_hash: 115a6d60
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết chất khí này. Ở Chương 7, vài vạch ánh sáng đã cho cân bằng của $\ce{H2 + I2 <=> 2HI}$ (@ex:keq-hydrogen-iodide). Ở P4, hai hằng số của nó gặp nhau ở cân bằng (@lab:ste-the-iodide-of-1899). Bây giờ hãy lấy chiều vỡ ra, $\ce{2HI -> H2 + I2}$, và hỏi phép đếm xem cái đỉnh trông thế nào.

## Ngọn đồi từ chín hằng số {#sec:top-hill-from-nine}

::: example ex:top-hydrogen-iodide (Năm 1899 nói gì về cái đỉnh)
*Đơn vị.* Bodenstein đếm xem HI mất đi nhanh đến đâu, mà mỗi lượt của phương trình dùng hết hai phân tử. Vậy chúng ta lấy một nửa các hằng số của ông, và đổi đơn vị của ông sang L/(mol s). Ở 700 K, ta được $k_\mathrm{r} = 5{,}79\times10^{-4}$ L/(mol s).

*Đường thẳng.* Chín điểm của $\ln k_\mathrm{r}$ theo $1/T$ cho độ dốc 185,7 kJ/mol, với sai số chuẩn 1,8. Thừa số đứng trước hàm mũ là $A = 4{,}4\times10^{10}$ L/(mol s). Sai số của $\ln A$ là 0,33, nên $A$ đúng đến khoảng 1,4 lần.

*Các quả cầu.* Thừa số này lớn bao nhiêu nếu lần chạm nào cũng tốt như lần chạm nào? Chúng tôi chọn $d = 0{,}35$ nm cho hai phân tử HI. Đó là một ước đoán từ kích thước của các nguyên tử, không phải một số đo. Ở 700 K, @eq:top-hard-balls cho $1{,}12\times10^{11}$ L/(mol s) với khối lượng $\mu = 63{,}96$ u.

*Hai phần hiệu chỉnh.* Hai phân tử tham gia giống hệt nhau. Vậy cặp ấy trông như cũ sau nửa vòng quay, số đối xứng của nó là 2, và phép đếm phải chia đôi. (Trong bức tranh cũ, người ta nói: đừng đếm mỗi cặp hai lần.) Ngoài ra, độ dốc của một đường thẳng chứa nhiều hơn ngọn đồi một nửa $RT$, nên $A$ lớn hơn $\mathrm{e}^{1/2} = 1{,}65$ lần (@der:hit-slope-of-the-model). Gộp lại, các quả cầu có

$$ A_\text{quả cầu} = \tfrac12\times\mathrm{e}^{1/2}\times\qty{1.116e11}{L/(mol.s)} = \qty{9.2e10}{L/(mol.s)}. $$

*Tỉ số.* $4{,}4/9{,}2 = 0{,}48$.

*Nhìn lại.* Vậy trong những lần chạm có đủ năng lượng, cứ khoảng hai lần thì có một lần đúng kiểu. Với $d = 0{,}30$ nm, tỉ số là 0,65, còn với 0,40 nm, nó là 0,37. "Khoảng một nửa" là tất cả những gì ta được phép nói.
:::

::: figure fig:top-hill-from-bodenstein {fig=p6-14-hill-from-bodenstein width=1}
Lại là chín hằng số ấy, bây giờ với $1/T$ hướng sang phải. Độ dốc của đường thẳng là ngọn đồi, 185,7 kJ/mol. Đường gạch là phép đếm cho các quả cầu 0,35 nm với cùng độ dốc. Khe giữa hai đường là một thừa số hai. Chấm đầy: số đo [@bodenstein1899].
:::

::: figure fig:top-half-of-touches {fig=p6-14-half-of-the-touches width=1}
Các cặp HI chạm nhau theo đủ mọi kiểu. Nếu phép đếm của các quả cầu là toàn bộ sự thật thì cặp nào cũng được. Thừa số đo được nói rằng khoảng một nửa là đủ. Hình vẽ minh hoạ.
:::

Một nửa là một con số *lớn*. Để thấy điều đó, bạn phải biết một cái đỉnh thường tốn bao nhiêu.

## Mất một chuyển động quay thì tốn bao nhiêu {#sec:top-lost-turn}

Trước khi chạm nhau, một phân tử HI quay. Nó quay được theo hai hướng, và có 76 trạng thái mở ở 700 K. Một quả cầu không có gì như thế, nên các quả cầu đã không mất nó. Nhưng giả sử ở trên đỉnh, hai phân tử phải nằm cạnh nhau theo một cách cố định. Khi ấy sự quay bị mất. Nó đã trở thành một dao động cứng, qua lại quanh vị trí đúng (@fig:top-tight-loose).

::: figure fig:top-tight-loose {fig=p6-14-tight-top-loose-top width=1}
Hai đỉnh có cùng độ cao. Trái, chặt: hai phân tử phải đứng theo một cách, và chỉ có vài trạng thái mở. Phải, lỏng: một phân tử vẫn còn quay, và nhiều trạng thái mở. Hình vẽ minh hoạ.
:::

::: example ex:top-tight-and-loose (Cái giá của một chuyển động quay bị mất)
Ở 700 K, sự quay của HI theo *một* hướng mang lại bao nhiêu trạng thái, và dao động thế chỗ nó mang lại bao nhiêu? Cho dao động ấy có 500 cm⁻¹, một độ cứng do chúng tôi đặt ra.

*Quay.* Hai hướng gộp lại có $q = T/\theta_\mathrm{r} = 700/9{,}247 = 75{,}7$. Một hướng cho căn bậc hai của số này, 8,7.

*Dao động.* Một bậc là $500\times1{,}4388 = 719$ K. Cái tổng là $1/(1 - \mathrm{e}^{-719/700}) = 1{,}56$.

*Cái giá.* $8{,}7/1{,}56 = 5{,}6$. Đỉnh có ít trạng thái hơn 5,6 lần, và phản ứng chậm hơn 5,6 lần, với cùng ngọn đồi.

*Nhìn lại.* Với 300 cm⁻¹, cái giá là 4,0, còn với 2000 cm⁻¹, nó là 8,5. Nó không bao giờ vượt quá 8,7 được. Một dao động có ít nhất một trạng thái mở.
:::

Đây là câu trả lời cho điều bạn đoán ở đầu chương. Phản ứng chỉ có đúng một cách thì chậm hơn. Bạn thấy điều đó ở *tỉ phần*, chứ không ở ngọn đồi hay ở $kT/h$.

Hai phân tử có thể mất bao nhiêu chuyển động quay? Hãy đếm. Một nguyên tử riêng lẻ không có chuyển động quay nào, một phân tử thẳng có hai, và một phân tử gấp khúc có ba. Khi chúng chạm nhau như những quả cầu, hai chuyển động quay mới xuất hiện, của cả cặp. Các quả cầu đã tính sẵn hai chuyển động này. Một cái đỉnh cứng và gấp khúc có ba chuyển động quay, nhiều hơn cặp quả cầu một. Cái dư ra ấy bù cho một chuyển động quay của hai phân tử, và mọi chuyển động quay khác của chúng bị mất (@fig:top-lost-motions). Vậy một đỉnh gấp khúc làm mất ít hơn một so với số chuyển động quay mà hai phân tử có. Một đỉnh cứng nằm trên một đường thẳng có hai chuyển động quay và không bù được gì. Một nguyên tử và một phân tử thẳng, như H và $\ce{H2}$, mất một chuyển động quay ở đỉnh gấp khúc và mất hai ở đỉnh thẳng.

| Hai hạt tham gia | Số chuyển động quay trước đó | Số bị mất ở một đỉnh cứng |
| --- | ---: | ---: |
| nguyên tử + nguyên tử | 0 | 0 |
| nguyên tử + phân tử gấp khúc | 3 | 2 |
| thẳng + thẳng | 4 | 3 |
| thẳng + gấp khúc | 5 | 4 |
| gấp khúc + gấp khúc | 6 | 5 |

::: figure fig:top-lost-motions {fig=p6-14-what-each-lost-motion-costs width=1}
Từ quay sang dao động. Cho năm loại cặp: trước đó có bao nhiêu chuyển động quay, còn lại bao nhiêu ở một đỉnh cứng, và phần mất đi tốn bao nhiêu nếu mỗi chuyển động quay bị mất lấy đi một thừa số giữa 3 và 18.
:::

## Tám phản ứng {#sec:top-eight-reactions}

Điều này có thật không? P4 có bảy phản ứng của các chất khí nhỏ trong không khí, với các thừa số $A$ lấy từ một bản đánh giá mọi số đo [@atkinson2004] (@fig:hit-bars). @fig:top-factors đặt chúng lên một cái trục mới: số chuyển động quay mà một đỉnh cứng sẽ làm mất. Mỗi thừa số được chia cho thừa số của các quả cầu, với diện tích 0,35 nm² của P4 cho cả bảy.

::: figure fig:top-factors {fig=p6-14-a-factor-of-eight-reactions width=1}
Các thừa số đo được chia cho thừa số của các quả cầu, theo số chuyển động quay bị mất ở một đỉnh cứng. Chấm đầy: bảy phản ứng của không khí [@atkinson2004] và 2 HI [@bodenstein1899]. Dải màu ứng với một thừa số giữa 3 và 18 cho mỗi chuyển động quay bị mất.
:::

Cả bảy nằm thấp hơn các quả cầu rất nhiều. Phần mất cho một chuyển động quay nằm giữa 3,5 và 18. Đó là điều mà cái bảng nói về những chuyển động quay trở thành dao động. Vậy "thừa số không gian" của P4 bây giờ có một phần bên trong: *nó đếm những trạng thái mà cái đỉnh không có*.

Đừng đòi hỏi ở nó quá nhiều. Các sai số lớn, một thừa số hai ở phần lớn các giá trị $A$. Có đỉnh không cứng, và có đỉnh có nhiều hơn một chỗ để chạm. Số chuyển động quay bị mất đặt các điểm vào đúng vùng. Nó không tiên đoán được riêng điểm nào.

Còn hydrogen iodide? Một đỉnh cứng gồm bốn nguyên tử sẽ mất ba chuyển động quay. Với 5,6 cho mỗi chuyển động, thừa số sẽ nhỏ hơn của các quả cầu khoảng 170 lần. Số đo được là hai lần. Vậy cái đỉnh của phản ứng này *không thể* cứng. Hai phân tử, hoặc các mảnh của chúng, vẫn quay gần như tuỳ ý khi đi qua vạch.

## Tỉ số nói gì, và không nói gì {#sec:top-ratio-says}

P4 đã kể đoạn cuối của câu chuyện này (@sec:hit-hi). Năm 1967, John Sullivan báo cáo rằng $\ce{H2}$ và $\ce{I2}$ không phản ứng với nhau như hai phân tử nguyên vẹn [@sullivan1967]. Con đường đi qua hai nguyên tử iodine riêng lẻ và một phân tử hydrogen.

Bây giờ hãy nhớ lại @sec:top-way-back: chiều đi và chiều về dùng *cùng một* vạch. Nếu HI được tạo thành từ $\ce{H2}$ và hai nguyên tử iodine, thì 2 HI vỡ ra thành $\ce{H2}$ và hai nguyên tử iodine. Ở một cái đỉnh như thế, các nguyên tử iodine gần như tự do, và đó là một đỉnh lỏng. Thừa số lớn của năm 1899 khớp với câu chuyện này.

Nó có chứng minh câu chuyện không? Không. Chúng tôi đã tự chọn $d$. Thừa số $A$ nằm ở đầu xa của một đường thẳng dài. Và với chính phản ứng này, trước đây đã có một con số khớp làm người ta hiểu lầm. Hãy lấy câu nhỏ hơn và chắc hơn: *một thừa số một nửa loại trừ một đỉnh cứng*. Với kết luận ấy, các sai số không quan trọng, vì nó còn dư ra một thừa số 80.

::: check chk:top-read-the-top
@fig:top-read-the-top vẽ đường thẳng của ba phản ứng có cùng độ dốc. Đường gạch là phép đếm cho các quả cầu. *(a)* Phản ứng nào có đỉnh chặt nhất? *(b)* Một trong ba phản ứng nằm cao hơn các quả cầu. Hình dạng có giải thích được điều đó không? *(c)* Phản ứng nào trong ba phản ứng có ngọn đồi cao nhất?
:::

::: figure fig:top-read-the-top {fig=p6-14-check-read-the-top width=1}
Dành cho câu hỏi tự kiểm tra. Ba phản ứng do chúng tôi đặt ra, X, Y và Z, và phép đếm cho các quả cầu.
:::

Bây giờ bạn đọc được một thừa số $A$ như một phép đếm trạng thái. Nhưng @law:top-rate có hai điều kiện, và chúng ta đã dùng mà chưa nhìn đến. Bây giờ hãy nhìn.
