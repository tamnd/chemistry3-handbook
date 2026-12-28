---
title: Một trong chín mươi
source: content/O3-physical-organic-chemistry/08-isotopes-as-spies/05-one-in-ninety.md
source_hash: 86afabd0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phân tử đánh dấu thì phải điều chế, và với một nguyên tử carbon, đó là công việc lâu và tốn kém. Mỗi chỗ cần một phân tử khác. Trong mục này, không ai đánh dấu gì cả. Các nguyên tử nặng đã có sẵn ở đó.

## Những điệp viên sống ở đây {#sec:kie-natural}

Trong tất cả các nguyên tử carbon, 1,07 phần trăm là carbon-13 [@nistisotopes2015]. Tức là cứ 93 nguyên tử thì có một. Trong viên phấn, trong gỗ và trong bạn đều như vậy, chỉ sai khác chút ít. Vậy với một phân tử có năm nguyên tử carbon, cứ khoảng mười chín phân tử thì có một phân tử mang một nguyên tử nặng, và nguyên tử ấy có thể ngồi ở bất kì chỗ nào trong năm chỗ (@fig:kie-one-in-ninety).

::: figure fig:kie-one-in-ninety {fig=o3-08-one-in-ninety width=0.9}
Chín mươi ba nguyên tử carbon, một trong số đó là carbon-13. Trong tự nhiên nó không có màu gì đặc biệt. Máy đo phổ chỉ thấy nguyên tử này.
:::

::: definition def:kie-natural-abundance (Hiệu ứng đồng vị ở độ phổ biến tự nhiên) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu ứng đồng vị ở độ phổ biến tự nhiên (isotope effect at natural abundance)** được đo trên một hợp chất bình thường. Người ta so sánh xem mỗi chỗ có bao nhiêu đồng vị nặng trước phản ứng, và bao nhiêu trong phần còn lại, hoặc trong sản phẩm.
:::

Chiếc máy hợp nhất cho việc này là máy đo phổ NMR của carbon. Nó mù với carbon-12. Mỗi chỗ trong phân tử có một vạch riêng, và diện tích của vạch cho biết có bao nhiêu carbon-13 ngồi ở đó. Điều trông như một nhược điểm, tín hiệu chỉ đến từ một trong chín mươi nguyên tử, ở đây lại chính là điều ta cần: máy đọc các nguyên tử nặng, từng chỗ một.

## Nó có thể lớn đến đâu? {#sec:kie-carbon-size}

Từ carbon-12 sang carbon-13, khối lượng tăng 8 phần trăm, trong khi từ hydrogen sang deuterium nó tăng gấp đôi. Các khối lượng ấy chỉ dời dao động kéo dãn C−C từ 1000 xuống 981 cm⁻¹. Theo @eq:kie-zero-point, hiệu ứng lớn nhất là 1,048 ở 25 °C. Phần lớn các hiệu ứng đo được nằm giữa 0,98 và 1,10 [@kwan2017].

Vậy một chỗ có liên kết đang được tạo thành hoặc đang bị cắt thì có hiệu ứng từ 1,02 đến 1,05, và một chỗ không có gì xảy ra thì có 1,00. Muốn phân biệt hai loại, bạn phải đo một tỉ số với sai số vài phần nghìn. Chỉ một lần đo thì máy đo phổ khó mà làm được. Nhưng có một cách để làm cho hiệu ứng lớn lên.

## Phần còn lại giàu thêm {#sec:kie-rest}

Hãy để phản ứng chạy. Các phân tử nhẹ nhanh hơn một chút, nên chúng ra đi sớm hơn một chút, và các phân tử nặng ở lại phía sau. Trong phần còn lại, tỉ lệ các phân tử nặng tăng lên. Lúc đầu nó tăng chậm, và đến cuối, khi gần như tất cả đã đi hết, nó tăng nhanh (@fig:kie-rest).

::: figure fig:kie-rest {fig=o3-08-the-rest-gets-richer width=0.95 interactive=kie-run-to-the-end}
Phần còn lại giàu đồng vị nặng thêm bao nhiêu, theo phần đã phản ứng, với các hiệu ứng 1,022; 1,019 và 1,001. Trên trang web, bạn cho phản ứng chạy và nhìn vào những phân tử cuối cùng.
:::

::: law law:kie-what-is-left (Cái còn lại thì giàu thêm) {lean="none: một phép tính ngắn với hai tốc độ bậc một"}
Một hợp chất có một đồng vị nặng hiếm phản ứng với hiệu ứng đồng vị $\mathrm{KIE}$. Khi phần $f$ đã phản ứng, tỉ số $R$ của nặng so với nhẹ trong phần còn lại là
$$\frac{R}{R_0} = (1 - f)^{\,1/\mathrm{KIE}\; -\; 1},$$ {#eq:kie-what-is-left}
trong đó $R_0$ là tỉ số lúc đầu.
:::

::: derivation der:kie-what-is-left
*Hai chiếc đồng hồ.* Cả hai loại phân tử gặp cùng những chất tham gia, vào cùng những lúc. Vậy trong mỗi khoảng thời gian ngắn, loại nhẹ mất đi phần $k_\mathrm{L}\,x$ của số mình có, và loại nặng mất đi phần $k_\mathrm{S}\,x$, với cùng một $x$ cho cả hai. Khi ấy $\ln(L/L_0) = -k_\mathrm{L}X$ và $\ln(S/S_0) = -k_\mathrm{S}X$, trong đó $X$ là tổng của mọi $x$. Các chữ $L$ và $S$ là lượng của loại nhẹ và loại nặng.

*Bỏ thời gian ra.* Chia hai phương trình cho nhau: $\ln(S/S_0) = \dfrac{k_\mathrm{S}}{k_\mathrm{L}}\ln(L/L_0) = \dfrac{1}{\mathrm{KIE}}\ln(L/L_0)$. Chất tham gia kia hao đi theo cách nào, hay mất bao lâu, đều không quan trọng.

*Dùng điều kiện đồng vị nặng là hiếm.* Gần như mọi phân tử đều nhẹ, nên $L/L_0 = 1 - f$. Khi ấy
$$\frac{R}{R_0} = \frac{S/S_0}{L/L_0} = (1 - f)^{1/\mathrm{KIE}}\,(1 - f)^{-1}.$$

*Thử lại.* Với $\mathrm{KIE} = 1$, phần còn lại không bao giờ thay đổi. Với $f = 0$ thì chưa có gì xảy ra, và tỉ số bằng 1.
:::

::: example ex:kie-ninety-eight
**Hai phần trăm cuối cùng.** *Người ta dừng một phản ứng khi 98 phần trăm đã phản ứng. Ở một chỗ có hiệu ứng 1,022, phần còn lại giàu thêm bao nhiêu? Với 1,019 thì sao? Với 1,001 thì sao?*

*Lời giải.* Với 1,022, số mũ là $1/1{,}022 - 1 = -0{,}0215$, và $0{,}02^{-0{,}0215} = e^{0{,}0215 \times 3{,}91} = 1{,}088$. Phần còn lại giàu thêm 8,8 phần trăm. Với 1,019 là 7,6 phần trăm, và với 1,001 là 0,4 phần trăm.

*Kiểm tra.* Ở giữa đường, $f = 0{,}5$, con số thứ nhất chỉ là 1,5 phần trăm. Hiệu ứng không thay đổi. Ta chỉ để cho nó tác dụng lâu hơn.
:::

Một hiệu ứng 2 phần trăm đã thành khác biệt 9 phần trăm trong diện tích của một vạch, và điều đó thì thấy được. Thừa số là $\ln[1/(1 - f)]$, bằng 3,9 ở 98 phần trăm. Nó cũng làm sai số nhỏ đi đúng ngần ấy lần.

Người ta cần một vạch để so sánh, vì không có hai phổ nào có cùng độ cao. Vì thế người ta lấy một nguyên tử carbon trong cùng phân tử, ở chỗ không có gì xảy ra, chẳng hạn một nhóm methyl ở xa chỗ phản ứng, và đặt cho vạch của nó có cùng diện tích trong cả hai phổ.

## Isoprene, từng nguyên tử carbon một {#sec:kie-isoprene}

*Isoprene* là một phân tử nhỏ có năm nguyên tử carbon và hai liên kết đôi. Nó bắt lửa chỉ từ một tia lửa nhỏ nhất, và nó có thể gây ung thư. *Maleic anhydride* gây bỏng da và mắt, và bụi của nó có thể gây hen [@pubchem2026]. Ta chỉ dùng cả hai trên giấy. Cùng nhau, chúng tạo thành một vòng sáu: hai *đầu* của isoprene, C1 và C4, mỗi đầu tạo một liên kết mới với maleic anhydride.

Một nhóm ở Harvard đã đo các hiệu ứng ở 25 °C trong một mẫu bình thường [@kwan2017]. Các con số được tính so với nhóm methyl.

::: figure fig:kie-carbon {fig=o3-08-carbon-by-carbon width=1}
Isoprene với hiệu ứng đo được ở từng nguyên tử carbon, và hai nguyên tử carbon tham gia phản ứng của maleic anhydride. Không có con số nào cho C2, vốn không mang nguyên tử hydrogen nào.
:::

Cả hai đầu đều có hiệu ứng trong từng lần chạy của bốn lần: 1,019 đến 1,023 ở C1 và 1,017 đến 1,020 ở C4. C3, nằm giữa hai đầu ấy, có 0,998 đến 1,002. Vậy trên đèo có điều gì đó xảy ra ở C1 *và* ở C4.

## Một giai đoạn hay hai? {#sec:kie-one-or-two}

Các nhà hoá học đã tranh luận rất lâu về việc một cái vòng như thế khép lại ra sao. Nếu là *một giai đoạn*, trên đèo cả hai liên kết mới đều đã tạo thành một nửa. Nếu là *hai giai đoạn*, một liên kết được tạo thành trước, trên một ngọn đèo cao, và liên kết kia theo sau rất nhanh. Hãy viết ra điều mà mỗi câu chuyện dự đoán cho hai đầu, trước khi bạn nhìn @fig:kie-steps.

::: figure fig:kie-steps {fig=o3-08-one-step-or-two-steps width=1}
Điều mỗi cơ chế dự đoán cho C1, C3 và C4, và điều người ta đã tìm thấy.
:::

Nếu là hai giai đoạn, chỉ một đầu bận rộn trên ngọn đèo chậm, và đầu kia sẽ cho 1,00. Điều này không phù hợp với số đo. Nếu là một giai đoạn, cả hai đầu đều bận rộn, và cả hai đều lộ ra. Các tác giả viết rằng các con số của họ ủng hộ mạnh mẽ quan điểm kinh điển về một phản ứng cộng vòng đồng bộ (tiếng Anh: "strongly support the canonical view of a concerted cycloaddition") [@kwan2017]. Nói theo lời của ta: hai liên kết được tạo thành cùng nhau.

Nhưng có lẽ chúng không đi xa như nhau. C1 nhỉnh hơn C4 một chút trong ba của bốn lần chạy. Khác biệt vào khoảng 0,004, mà sai số của mỗi con số là 0,002 đến 0,005, nên hãy cẩn thận. Một phép tính bằng cơ học lượng tử cho cùng thứ tự ấy, 1,023 và 1,018. Đó là một gợi ý rằng trên đèo, liên kết ở C1 đã xong nhiều hơn một chút.

Không phương pháp nào khác trong tập này nói được nhiều đến thế về hai liên kết được tạo thành trong cùng một khoảnh khắc. Và không ai phải đánh dấu một phân tử nào.

::: check chk:kie-how-far
1. @fig:kie-check-how-far cho sai số của hiệu ứng theo phần đã phản ứng, khi mỗi diện tích có sai số 0,3 phần trăm. Vì sao người ta không dừng ở giữa đường?
2. Vì sao người ta không đi đến 99,99 phần trăm?
3. Bạn lấy nguyên tử carbon nào làm vạch để so sánh, và vì sao?
4. Trong một phản ứng, người ta nhìn vào *sản phẩm* sau vài phần trăm. Ở một chỗ bận rộn, sản phẩm giàu thêm hay nghèo đi về carbon-13?
:::

::: figure fig:kie-check-how-far {fig=o3-08-check-how-far-to-run width=0.85}
Sai số của hiệu ứng theo phần đã phản ứng, cho @chk:kie-how-far.
:::
