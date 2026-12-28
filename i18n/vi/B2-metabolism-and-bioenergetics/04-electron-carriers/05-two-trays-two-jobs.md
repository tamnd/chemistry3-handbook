---
title: Hai cái khay, hai công việc
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/05-two-trays-two-jobs.md
source_hash: 9e75d737
translator: agent:vi-2026-12
reviewed_by: ""
---

## Khác nhau một nhóm phosphate {#sec:nad-one-phosphate}

Có một chất mang thứ hai với cùng cái vòng ấy. Tên nó là *NADP⁺*, và dạng đầy của nó là NADPH. Chữ P là để chỉ thêm một nhóm phosphate. Nhóm này treo ở xa vòng làm việc, trên phân tử đường cạnh adenine (@fig:nad-two-trays) [@wikipedianadp2026].

::: figure fig:nad-two-trays {fig=b2-04-two-trays width=1}
NAD⁺ và NADP⁺ như hai bộ đồ xếp hình. Vòng làm việc ở bên trái là như nhau. Nhóm phosphate thêm vào nằm ở đầu kia.
:::

Nhóm phosphate này làm gì cho hoá học? Chẳng làm gì! Vòng nhận cùng một hydride ở cùng một nguyên tử carbon. Thế chuẩn cũng như nhau, −0,320 V. Cả ánh sáng cũng như nhau, nên máy đo không phân biệt được NADH với NADPH [@blacker2016].

*Vậy nó để làm gì?* Nó là một cái nhãn cho enzyme đọc. Enzyme nào có một điện tích dương ở đúng chỗ trong cái rãnh thì giữ NADP⁺ và để NAD⁺ đi. Enzyme khác có điện tích âm ở đó, như aspartate trong @fig:nad-pocket, và nó không cho nhóm phosphate vào. Chúng tôi đã đo: hai nguyên tử oxygen của aspartate này cách hai nhóm OH của phân tử đường 2,5 và 2,7 Å. Ở đó, nhóm phosphate vừa không có chỗ vừa không được đón mừng.

Hãy xem tế bào được lợi gì. Nó có hai đám đông khay không trộn lẫn nhau. Nó giữ được đám này rỗng và đám kia đầy, *trong cùng một thứ nước*.

## Tế bào dời các bậc thang {#sec:nad-real-potential}

"Đầy" nghĩa là gì khi tính bằng vôn? Trong P7, bạn đã thấy rằng thế phụ thuộc vào lượng của cả hai dạng (@law:nst-one-electrode). Với một chất mang, ta chỉ cần chừng này:

$$ E = E^{\circ\prime} + \frac{RT}{nF}\,\ln\frac{[\text{empty}]}{[\text{full}]} . $$ {#eq:nad-real-potential}

Nếu hai dạng nhiều như nhau thì logarit bằng không, và bậc thang đứng đúng chỗ như trong bảng. Khi có nhiều khay rỗng, con số $E$ tăng lên, còn trong hình của chúng ta thì bậc đi xuống: một đám đông như thế nhận electron rất sẵn lòng và hầu như không cho đi. Khi có nhiều khay đầy thì ngược lại.

Ở nhiệt độ cơ thể và với hai electron, mỗi hệ số mười dời thế đi $2{,}303\,RT/2F$ = 30,8 mV. Với một electron thì gấp đôi, 61,5 mV. (Nói cho chặt chẽ thì chính $E^{\circ\prime}$ là của 25 °C. Chúng tôi dùng nó cả ở 37 °C, và với hai chữ số thì điều này không hại gì.)

::: figure fig:nad-empty-full {fig=b2-04-empty-and-full width=1}
Thế thực của một chất mang có $E^{\circ\prime}$ = −0,320 V ở 37 °C, từ đầy ở bên trái đến rỗng ở bên phải. Một đường dùng chung cho cả hai chất mang. Các dấu là ba đám đông của mục này.
:::

::: example ex:nad-real-ratio (NAD trong hai căn phòng)
Trong bào tương, cứ mỗi NADH có khoảng 1000 NAD⁺, và trong ti thể thì khoảng 10 [@borst2020]. Hai đám đông này đứng ở đâu?

*Lời giải.* Với @eq:nad-real-potential:

- bào tương: $-0{,}320 + 3 \times 0{,}0308 = -0{,}228$ V;
- ti thể: $-0{,}320 + 1 \times 0{,}0308 = -0{,}289$ V.

*Kiểm tra.* Trong hình của chúng ta, cả hai đều thấp hơn chỗ mà bảng nói, vì ở cả hai căn phòng phần lớn các khay đều rỗng. Với ti thể, một bài tổng quan cũng cho rằng cứ khoảng mười khay thì một khay đầy [@mookerjee2021]. Nguồn khác có 700 trên 1 cho bào tương [@wikipedianad2026]. Với 700, kết quả là −0,232 V. Vậy một tỉ số lấy cẩu thả chỉ làm sai 5 mV: logarit tha thứ rất nhiều.
:::

::: example ex:nad-two-jobs (Một đám đông đầy khay)
Với NADPH, một bảng số cho thế thực là −0,370 V [@wikipediahalfreactions2026]. Cứ mỗi khay rỗng thì có bao nhiêu khay đầy?

*Lời giải.* Thế đã dời $-0{,}370 - (-0{,}320) = -0{,}050$ V. Xoay ngược @eq:nad-real-potential:
$$ \frac{[\text{NADPH}]}{[\text{NADP}^+]} = e^{\,2F \times \qty{0.050}{}/RT} = e^{\,2 \times \qty{96.485}{} \times \qty{0.050}{}/\qty{2.579}{}} = 42 . $$

*Kiểm tra.* Với 30,8 mV cho một hệ số mười, 50 mV là $10^{1{,}63} = 42$. Chính bảng ấy ghi "khoảng 50", và như thế thì là 52 mV. Hai số khớp nhau ở mức hai con số đã làm tròn có thể khớp.
:::

::: check chk:nad-real-potential
@fig:nad-check-real có đường của một chất mang **một** electron, ở 37 °C.

1. $E^{\circ\prime}$ của nó là bao nhiêu?
2. Đường ấy dốc bao nhiêu, tính bằng mV cho mỗi hệ số mười? Vì sao không phải là 30,8?
3. Trong tế bào, cứ mỗi chất mang đầy thì có 100 chất mang rỗng. $E$ là bao nhiêu?
:::

::: figure fig:nad-check-real {fig=b2-04-check-real-potential width=0.97}
Dành cho @chk:nad-real-potential. Thế của một chất mang theo số chất mang rỗng trên mỗi chất mang đầy.
:::

## Hai chiều cùng một lúc {#sec:nad-two-jobs}

Bây giờ hãy đặt hai đám đông cạnh nhau. Trong bào tương, NADPH đứng ở −0,370 V, còn NAD⁺ với số ít NADH của nó đứng ở −0,228 V. Khoảng cách là 0,142 V. Nếu một hydride đi từ NADPH sang NAD⁺ thì nó toả ra

$$ 2 \times \qty{96.485}{} \times \qty{0.142}{} = 27\ \mathrm{kJ/mol}. $$

Vậy mà trong bảng, hai chất mang có *cùng* một con số. Trọn 27 kJ/mol này đến từ các đám đông, và chẳng có gì đến từ cái vòng.

Tế bào làm gì với hai đám đông? Nó làm việc theo hai chiều cùng một lúc.

- **NAD⁺, phần lớn rỗng, đi thu.** Nó nhận electron từ các nhiên liệu. Một đám đông tay không khiến cả một bên cho bướng bỉnh cũng phải cho. Các khay đầy đi đến chuỗi hô hấp.
- **NADPH, phần lớn đầy, đi xây.** Để làm ra một chất béo từ những mẩu nhỏ hơn, phải ép electron *vào* các nguyên tử carbon. Việc này cần một bên cho có sức đẩy. Chương 13 làm đầy những khay này bằng electron từ đường, và Chương 12 làm đầy chúng bằng ánh sáng.

::: figure fig:nad-map {fig=b2-04-map-the-trays width=1}
Tấm bản đồ của tập này. Các dấu cho biết khay được làm đầy ở đâu, và là khay loại nào.
:::

Một tế bào chỉ có một loại khay thì phải chọn. Nếu giữ đám đông đầy, không nhiên liệu nào trút được electron của mình. Nếu giữ nó rỗng, chẳng xây được gì. Thêm một nhóm phosphate là tế bào khỏi phải chọn. Đó là một cái nhãn, và nhãn thì chỉ phải trả tiền một lần.

::: example ex:nad-malate (Một bên cho bướng bỉnh)
Malate phải cho NAD⁺ electron của nó (Chương 7 cần điều này). Malate đứng ở −0,17 V và NAD⁺ ở −0,32 V. Việc ấy có chạy được không?

*Lời giải.* Trong bảng thì không: bước −0,15 V tốn +28,9 kJ/mol. Bây giờ hãy lấy bào tương, với 1000 NAD⁺ cho mỗi NADH. Cân bằng đạt được khi hai cặp có cùng một thế thực. Với malate, đó là −0,2277 V, âm hơn trong bảng 0,0577 V. Theo @eq:nad-real-potential,
$$ \frac{[\text{oxaloacetate}]}{[\text{malate}]} = e^{-2 \times \qty{96.485}{} \times \qty{0.0577}{}/\qty{2.579}{}} = \qty{0.013}{} . $$

*Kiểm tra.* Vậy cứ 75 phân tử thì có một phân tử là oxaloacetate, và như thế là đủ, nếu enzyme kế tiếp lấy nó đi ngay. Nếu NADH nhiều bằng NAD⁺ thì cứ 75 000 mới có một. Đám đông rỗng làm nên chỗ khác nhau giữa một dòng chảy nhỏ và không có gì.
:::

Bây giờ bạn có hai công cụ. Cái thang cho biết một bước đáng giá bao nhiêu khi chưa ai làm đầy hay làm rỗng thứ gì. Tỉ số cho biết tế bào đã dời bậc thang đi bao xa. Ai dùng cái thứ nhất mà quên cái thứ hai thì sẽ thấy nhiều phản ứng của sự sống là "không thể có". Chúng đã chạy từ lâu lắm rồi.
